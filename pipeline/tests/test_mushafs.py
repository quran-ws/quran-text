"""Texts, layers and ready muṣḥafs, and the frozen word numbers."""

import copy
import hashlib
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))

from qurantext import layouts, mushafs, print_lines, registry, waqf  # noqa: E402
from qurantext.mushaf import numbers_of  # noqa: E402

DATA = ROOT / "data"


def read(path):
    return json.loads((DATA / path).read_text(encoding="utf-8"))


class FrozenNumbers(unittest.TestCase):
    KEYS = {"1:a#1": 1, "1:b#1": 2, "1:c#1": 3}

    def test_the_numbers_are_read_and_not_counted(self):
        self.assertEqual(registry.assign_numbers(["1:a#1", "1:b#1", "1:c#1"], self.KEYS), [1, 2, 3])

    def test_a_new_a_missing_and_a_moved_word_stop_the_build(self):
        for keys in (["1:a#1", "1:x#1", "1:b#1", "1:c#1"], ["1:a#1", "1:c#1"], ["1:b#1", "1:a#1", "1:c#1"]):
            with self.assertRaisesRegex(registry.RegistryError, "frozen"):
                registry.assign_numbers(keys, self.KEYS)

    def test_the_published_index_carries_the_frozen_numbers(self):
        frozen = registry.word_numbers()
        words = read("word-index.json")["words"]
        self.assertEqual(len(frozen), 77434)
        self.assertEqual([(w["key"], w["number"]) for w in words], list(frozen.items()))

    def test_every_riwayah_keeps_its_pinned_numbers(self):
        for key, entry in registry.load()["texts"].items():
            runs = numbers_of(read(f"mushaf/{key}.json"))
            self.assertEqual(registry.numbers_sha256(runs), entry["numbers_sha256"], key)


class Ready(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = read("mushafs.json")
        cls.ready = [m for m in cls.index["mushafs"] if m["status"] == "published"]

    def test_the_text_and_the_layers_alone_make_the_ready_file(self):
        for m in self.ready:
            text, layers = read(f"texts/{m['text']}.json"), read(f"layers/{m['id']}.json")
            self.assertEqual(mushafs.assemble(text, layers), read(f"mushafs/{m['id']}.json"), m["id"])

    def test_the_index_hashes_are_the_files(self):
        for f in [f for m in self.ready for f in m["files"].values()] + [t["file"] for t in self.index["texts"]]:
            self.assertEqual(hashlib.sha256((ROOT / f["path"]).read_bytes()).hexdigest(), f["sha256"])

    def test_the_text_holds_no_layer(self):
        for t in self.index["texts"]:
            self.assertFalse(set(read(f"texts/{t['id']}.json")) & {"marks", "surahs", "counting", *mushafs.STARTS})

    def test_1441_has_every_sign_of_the_package(self):
        """Its waqf signs are the package's, so nothing at all may be lost."""
        def signs(d):
            return [(p, d["mark_types"][t]) for p, t in d["marks"]]
        self.assertEqual(signs(read("mushafs/hafs-kfgqpc-1441.json")), signs(read("mushaf/hafs.json")))

    def test_a_layer_that_was_not_read_says_so(self):
        status = read("layers/hafs-kfgqpc-1405.json")["status"]
        self.assertEqual({k for k, v in status.items() if v["status"] == "print"}, {"page", "line", "waqf"})
        self.assertEqual(status["saktah"]["status"], "package")

    def test_a_text_carries_the_lines_of_the_print_it_follows(self):
        """Its āyāt and pages are that print's too: that is how the print was found."""
        corrected = {}
        for key, entry in registry.load()["texts"].items():
            doc = read(f"mushaf/{key}.json")
            line = doc["layers"]["derived"]["line"]
            self.assertEqual(line["print"], entry["lines_from"], key)
            if entry["lines_from"]:
                ready = read(f"mushafs/{entry['lines_from']}.json")
                for f in ("words", "ayah_starts", "page_starts", "line_starts"):
                    self.assertEqual(doc[f], ready[f], (key, f))
                corrected[key] = line["line_starts_corrected"]
                self.assertEqual(doc["line_disagreements"], [])
            else:
                self.assertTrue(line["print_reason"])
        self.assertEqual(corrected, {"hafs": 2, "shubah": 2, "warsh": 0, "qalun": 2, "duri": 573})

    def test_a_print_with_other_ayat_is_refused(self):
        """Dūrī 1443 counts 67:9 and the package does not."""
        reg = copy.deepcopy(registry.load())
        reg["texts"]["duri"]["lines_from"] = "duri-kfgqpc-1443"
        with mock.patch.object(registry, "load", lambda: reg):
            with self.assertRaisesRegex(registry.RegistryError, "ayah_starts"):
                print_lines.apply(copy.deepcopy(read("mushaf/duri.json")))

    def test_a_compared_mushaf_has_the_layers_of_its_text(self):
        for name, base in (("warsh-kfgqpc-1442", "warsh"), ("qalun-kfgqpc-1443", "qalun"),
                           ("shubah-kfgqpc-1443", "shubah")):
            new, old = read(f"mushafs/{name}.json"), read(f"mushaf/{base}.json")
            for field in ("words", "numbering", "ayah_starts", "page_starts", "line_starts"):
                self.assertEqual(new[field], old[field])
            self.assertEqual(new["layers"]["status"]["line"]["status"], "print")
            self.assertEqual(new["layers"]["status"]["ayah"]["status"], "print")

    def test_the_juz_source_is_the_evidence_and_not_the_layout_csv(self):
        for row in read("mushafs.json")["mushafs"]:
            if row["status"] == "published":
                juz = read(f"mushafs/{row['id']}.json")["layers"]["status"]["juz"]
                self.assertRegex(juz["from"], r"^(sources/divisions/|scan:)")

    def test_shubah_1443_breaks_lines_where_hafs_1441_does(self):
        """Two printings, read by different means."""
        self.assertEqual(read("layers/shubah-kfgqpc-1443.json")["line_starts"],
                         read("layers/hafs-kfgqpc-1441.json")["line_starts"])

    def test_every_mushaf_names_its_font(self):
        for m in self.ready:
            self.assertTrue((DATA / "fonts" / m["font"]).is_file())

    def test_correcting_the_text_does_not_move_a_layer(self):
        text, layers = read("texts/hafs.json"), read("layers/hafs-kfgqpc-1441.json")
        before = mushafs.assemble(text, layers)
        text = copy.deepcopy(text)
        text["words"][100] += "x"
        after = mushafs.assemble(text, layers)
        self.assertEqual(before["line_starts"], after["line_starts"])
        self.assertEqual(after["words"][100], before["words"][100] + "x")


class ReadFromAScan(unittest.TestCase):
    """The muṣḥafs whose pages, lines and āyah ends were read from a scan."""

    PRINTS = {"duri-kfgqpc-1429": ("duri", 521, 6218, True), "duri-kfgqpc-1436": ("duri", 604, 6217, False),
              "duri-kfgqpc-1443": ("duri", 604, 6218, True), "susi-kfgqpc-1437": ("susi", 604, 6217, False)}
    NADHIR = 72557  # the word that ends 67:9 where it is counted

    @classmethod
    def setUpClass(cls):
        cls.docs = {k: read(f"mushafs/{k}.json") for k in cls.PRINTS}

    def test_pages_and_ayat_are_those_counted_in_the_scan(self):
        for key, (base, pages, ayat, counted) in self.PRINTS.items():
            doc = self.docs[key]
            self.assertEqual((len(doc["page_starts"]), len(doc["ayah_starts"])), (pages, ayat), key)
            self.assertEqual((doc["counting"]["ayah_count"], sum(s["ayah_count"] for s in doc["surahs"])), (ayat, ayat))
            self.assertEqual(doc["surahs"][66]["ayah_count"], 31 if counted else 30)
            for row, start in zip(doc["surahs"], doc["surah_starts"]):
                # Al-Fātiḥah opens with a basmalah these prints do not count.
                self.assertEqual(doc["ayah_starts"][row["first_ayah"]], start or 4)
            point = next(p for p in doc["counting"]["khilaf"] if p["number"] == self.NADHIR)
            self.assertEqual((point["counted"], point["follows"]), (counted, ["shayba" if counted else "abu-jafar"]))

    def test_no_word_is_changed(self):
        for key, (base, *_) in self.PRINTS.items():
            package = read(f"mushaf/{base}.json")
            self.assertEqual(self.docs[key]["words"], package["words"])
            self.assertEqual(self.docs[key]["numbering"], package["numbering"])

    def test_the_same_division_is_as_far_from_every_system(self):
        """Counted or not, 67:9 gives the distances of the package that does the same."""
        for key, (*_, counted) in self.PRINTS.items():
            package = read("mushaf/susi.json" if counted else "mushaf/duri.json")
            self.assertEqual(self.docs[key]["counting"]["distance_to_systems"], package["counting"]["distance_to_systems"], key)

    def test_the_colophon_is_kept_beside_the_count(self):
        for key, said in (("duri-kfgqpc-1429", "6214"), ("duri-kfgqpc-1436", "6217"),
                          ("duri-kfgqpc-1443", "6214"), ("susi-kfgqpc-1437", "6217")):
            self.assertIn(said, self.docs[key]["counting"]["declared_by"]["quote"])

    def test_no_printed_line_is_missing(self):
        """604-page prints have 15 rows a page after the first two; a sūrah that
        opens takes two of them, and at-Tawbah, which has no basmalah, one."""
        for key in ("duri-kfgqpc-1436", "duri-kfgqpc-1443", "susi-kfgqpc-1437"):
            doc = self.docs[key]
            self.assertEqual(sum(p >= doc["page_starts"][2] for p in doc["line_starts"]), 602 * 15 - 112 * 2 + 1, key)

    def test_the_status_says_what_was_read(self):
        for doc in self.docs.values():
            status = {k: v["status"] for k, v in doc["layers"]["status"].items()}
            self.assertEqual({k for k, v in status.items() if v == "print"}, {"ayah", "page", "line", "juz", "hizb", "thumn", "waqf"})
            self.assertEqual(doc["line_disagreements"], [])

    def test_other_words_are_refused(self):
        base = copy.deepcopy(read("mushaf/duri.json"))
        base["words"][0] += "x"
        with self.assertRaisesRegex(registry.RegistryError, "not the ones the scan was read against"):
            layouts.load("duri-kfgqpc-1443", base)


class WaqfOfThePrint(unittest.TestCase):
    """The waqf signs of a muṣḥaf are those of its own print."""

    PRINTS = {"duri-kfgqpc-1429": ("duri", 4), "duri-kfgqpc-1436": ("duri", 232), "duri-kfgqpc-1443": ("duri", 375),
              "susi-kfgqpc-1437": ("susi", 445), "warsh-kfgqpc-1442": ("warsh", 2), "qalun-kfgqpc-1443": ("qalun", 2),
              "shubah-kfgqpc-1443": ("shubah", 0)}

    @staticmethod
    def signs(doc, stops=True):
        out = {}
        for p, t in doc["marks"]:
            m = doc["mark_types"][t]
            if waqf.is_waqf(m) is stops:
                out[p] = out.get(p, "") + m["sign"]
        return out

    def test_every_published_mushaf_was_compared(self):
        for m in read("mushafs.json")["mushafs"]:
            if m["status"] == "published":
                stop = "sah" if m["riwayah"] == "warsh" else "waqf"
                self.assertEqual(m["layer_status"][stop], "print", m["id"])

    def test_only_the_listed_words_differ_from_the_package(self):
        for key, (base, count) in self.PRINTS.items():
            doc, package = read(f"mushafs/{key}.json"), read(f"mushaf/{base}.json")
            new, old = self.signs(doc), self.signs(package)
            number = [a for a, _ in numbers_of(package)]
            differ = {number[p]: (old.get(p, ""), new.get(p, "")) for p in set(new) | set(old) if new.get(p) != old.get(p)}
            self.assertEqual(differ, {n: (a, b) for n, a, b in waqf.load(key)["rows"]}, key)
            self.assertEqual(len(differ), count, key)
            self.assertEqual(self.signs(doc, False), self.signs(package, False), key)
            self.assertEqual((doc["words"], doc["numbering"]), (package["words"], package["numbering"]), key)

    def test_the_three_duri_prints_sign_28_35_differently(self):
        """Read on the pages: one ج on the first word, one on the second, or ۛ on both."""
        want = {"duri-kfgqpc-1429": ("ۚ", ""), "duri-kfgqpc-1436": ("", "ۚ"), "duri-kfgqpc-1443": ("ۛ", "ۛ")}
        for key, pair in want.items():
            signs = self.signs(read(f"mushafs/{key}.json"))
            self.assertEqual((signs.get(50162, ""), signs.get(50163, "")), pair, key)

    def test_a_row_the_package_does_not_bear_out_is_refused(self):
        base = read("mushaf/duri.json")
        for rows in ([(1, "ۚ", "")], [(50164, "ۚ", "ۚ")], [(99999, "", "ۚ")], [(1, "", "x")]):
            with self.assertRaises(registry.RegistryError):
                waqf.apply("duri-kfgqpc-1443", base, rows)

    def test_a_sign_joins_the_others_on_its_word_in_order(self):
        base = {"mushaf": {"key": "x"}, "words": ["a", "b"], "numbering": {"missing": [], "written_joined": []},
                "mark_types": [{"kind": "division", "side": "before", "sign": "۞"}, {"kind": "waqf", "side": "after", "sign": "ۜ"},
                               {"kind": "waqf", "side": "after", "sign": "ۚ"}, {"kind": "sajdah", "side": "after", "sign": "۩"}],
                "marks": [[0, 2], [1, 0], [1, 1], [1, 3]]}
        with mock.patch.object(waqf, "numbers_of", lambda _: [(1, 1), (2, 2)]):
            out = waqf.apply("x", base, [(1, "ۚ", ""), (2, "", "ۚ")])
        self.assertEqual([(p, m["sign"]) for p, m in out], [(1, "۞"), (1, "ۜ"), (1, "ۚ"), (1, "۩")])


class WordChanges(unittest.TestCase):
    WORDS, RUNS = ["a", "bc", "d"], [(1, 1), (2, 3), (5, 5)]

    def change(self, *changes):
        return mushafs.change_words(self.WORDS, self.RUNS, list(changes))

    def test_replace_split_and_join(self):
        self.assertEqual(self.change({"op": "replace", "numbers": [1], "words": ["A"]}), (["A", "bc", "d"], self.RUNS))
        self.assertEqual(self.change({"op": "split", "numbers": [2, 3], "words": ["b", "c"]}),
                         (["a", "b", "c", "d"], [(1, 1), (2, 2), (3, 3), (5, 5)]))
        self.assertEqual(self.change({"op": "join", "numbers": [1, 2, 3], "words": ["abc"]}),
                         (["abc", "d"], [(1, 3), (5, 5)]))

    def test_a_change_never_makes_or_drops_a_number(self):
        for bad in ({"op": "replace", "numbers": [4], "words": ["x"]}, {"op": "split", "numbers": [1], "words": ["x", "y"]},
                    {"op": "replace", "numbers": [2], "words": ["x"]}, {"op": "drop", "numbers": [1], "words": []}):
            with self.assertRaises(registry.RegistryError):
                self.change(bad)


if __name__ == "__main__":
    unittest.main()
