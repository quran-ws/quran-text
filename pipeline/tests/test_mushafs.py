"""Texts, layers and ready muṣḥafs, and the frozen word numbers."""

import copy
import csv
import hashlib
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))

from qurantext import layouts, mushafs, print_lines, registry, signs, waqf  # noqa: E402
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
        self.assertEqual({k for k, v in status.items() if v["status"] == "print"}, {"page", "line", "waqf", "division", "sajdah", "sajdah_line"})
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
            self.assertEqual({k for k, v in status.items() if v == "print"}, {"ayah", "page", "line", "juz", "hizb", "thumn", "waqf", "division", "sajdah", "sajdah_line"})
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
            if waqf.is_waqf(m) is stops and not signs.is_read(m):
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


class SignsOfThePrint(unittest.TestCase):
    """۩, the sajdah line and ۞ of a muṣḥaf are those of its own print."""

    #: ۩, words under the sajdah line, ۞, as read in the print.
    COUNT = {"hafs-kfgqpc-1405": (15, 28, 199), "hafs-kfgqpc-1441": (15, 26, 199), "shubah-kfgqpc-1443": (15, 26, 199),
             "duri-kfgqpc-1429": (15, 28, 433), "duri-kfgqpc-1436": (15, 27, 433), "duri-kfgqpc-1443": (15, 26, 433),
             "susi-kfgqpc-1437": (15, 27, 433), "warsh-kfgqpc-1442": (11, 0, 435), "qalun-kfgqpc-1443": (11, 0, 441)}

    @classmethod
    def setUpClass(cls):
        cls.entries = {m["id"]: m for m in registry.load()["mushafs"] if m.get("layers")}
        cls.docs = {k: read(f"mushafs/{k}.json") for k in cls.entries}
        cls.bases = {k: read(f"mushaf/{e['layers']['package']}.json") for k, e in cls.entries.items()}

    def found(self, key, doc):
        return signs.problems(key, doc, self.bases[key])

    def test_every_published_mushaf_has_a_record(self):
        self.assertEqual(set(self.COUNT), set(self.entries))
        for key, doc in self.docs.items():
            mine = signs.of(doc)
            self.assertEqual(tuple(len(mine[k]) for k in ("sajdah", "sajdah_line", "division")), self.COUNT[key], key)
            self.assertEqual(self.found(key, doc), [], key)
            for layer in signs.KINDS:
                self.assertEqual(doc["layers"]["status"][layer]["status"], "print", (key, layer))

    def test_the_places_corrected(self):
        """By the āyah of each print: what the package has there, and what the print has."""
        want = {"qalun-kfgqpc-1443": [("sajdah", "53:61", False), ("division", "39:50", True), ("division", "39:51", False),
                                      ("division", "44:48", True), ("division", "80:33", True), ("division", "81:15", True),
                                      ("division", "83:7", True)],
                "warsh-kfgqpc-1442": [("sajdah", "84:21", False), ("sajdah", "96:20", False)],
                "hafs-kfgqpc-1405": [("sajdah_line", "27:25", True), ("sajdah_line", "84:21", True)],
                "duri-kfgqpc-1429": [("sajdah_line", "27:25", True), ("sajdah_line", "84:21", True)],
                "duri-kfgqpc-1436": [("sajdah_line", "84:21", True)], "susi-kfgqpc-1437": [("sajdah_line", "84:21", True)]}
        for key in self.entries:
            got = [(d["sign"], d["ayah"], d["print"]) for d in signs.load(key)["differences"]]
            self.assertEqual(got, want.get(key, []), key)

    def test_hafs_agrees_with_the_earlier_reading(self):
        """sources/prints/hafs-1441/ read both editions' drawings into words by other means."""
        hafs = self.docs["hafs-kfgqpc-1441"]
        first = [a for a, _ in numbers_of(hafs)]

        def number(word):
            s, a, w = map(int, word.split(":"))
            return first[hafs["ayah_starts"][hafs["surahs"][s - 1]["first_ayah"] + a - 1] + w - 1]

        for key, name in (("hafs-kfgqpc-1441", "marks.csv"), ("hafs-kfgqpc-1405", "marks-1405.csv")):
            with open(ROOT / "sources/prints/hafs-1441" / name, encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
            mine = signs.of(self.docs[key])
            self.assertEqual(mine["sajdah"], [number(r["after_word"]) for r in rows if r["kind"] == "sajdah_sign"], key)
            self.assertEqual(mine["sajdah_line"], [number(w) for r in rows if r["kind"] == "sajdah_line" for w in r["over"].split()], key)

    def test_a_planted_fault_is_found_in_every_mushaf(self):
        for key, doc in self.docs.items():
            kinds = [m["kind"] for m in doc["mark_types"]]
            for kind in signs.KINDS:
                if kind not in kinds:
                    continue
                places = [i for i, (_, t) in enumerate(doc["marks"]) if kinds[t] == kind]
                for i in (places[0], places[len(places) // 2], places[-1]):
                    p, t = doc["marks"][i]
                    removed = {**doc, "marks": doc["marks"][:i] + doc["marks"][i + 1:]}
                    moved = {**doc, "marks": doc["marks"][:i] + [[p + 1 if p + 1 < len(doc["words"]) else p - 1, t]] + doc["marks"][i + 1:]}
                    twice = {**doc, "marks": doc["marks"][:i + 1] + doc["marks"][i:]}
                    for name, bad in (("removed", removed), ("moved", moved), ("twice", twice)):
                        self.assertTrue(self.found(key, bad), (key, kind, name, p))
                added = {**doc, "marks": doc["marks"] + [[100, kinds.index(kind)]]}
                self.assertTrue(self.found(key, added), (key, kind, "added"))

    def test_the_signs_of_the_package_are_refused_where_the_print_differs(self):
        for key, doc in self.docs.items():
            package = self.bases[key]
            old = {**doc, "marks": package["marks"], "mark_types": package["mark_types"]}
            self.assertEqual(bool(self.found(key, old)), bool(signs.load(key)["differences"]), key)

    def test_a_fault_in_the_record_is_found(self):
        """The record is held against the pages, āyāt and divisions of the file and the listed differences."""
        for key, doc in self.docs.items():
            read_ = signs.load(key)
            rows = read_["rows"]
            i = next(i for i, r in enumerate(rows) if r[0] == "division")
            kind, page, ayah, number = rows[i]
            for name, row in (("page", (kind, page + 1, ayah, number)), ("ayah", (kind, page, "1:1", number)),
                              ("number", (kind, page, ayah, number + 1))):
                wrong = {**read_, "rows": rows[:i] + [row] + rows[i + 1:]}
                wrong["numbers"] = {k: [n for s, _, _, n in wrong["rows"] if s == k] for k in signs.KINDS}
                # The file is built from the same wrong record, so only the other evidence can object.
                with mock.patch.object(signs, "load", lambda _: wrong):
                    marks = [(p, doc["mark_types"][t]) for p, t in doc["marks"]]
                    made = signs.apply(key, doc, marks, wrong)
                    types = [m for j, (_, m) in enumerate(made) if m not in [x for _, x in made[:j]][-50:]]
                    types = [m for j, m in enumerate(types) if m not in types[:j]]
                    built = {**doc, "mark_types": types, "marks": [[p, types.index(m)] for p, m in made]}
                    self.assertTrue(self.found(key, built), (key, name))

    def test_a_division_missing_from_the_file_and_the_record_is_found(self):
        """Qālūn 44:48 was missing so: nothing but the divisions of the margins could tell."""
        for key, doc in self.docs.items():
            read_, first = signs.load(key), [a for a, _ in numbers_of(doc)]
            for number in (read_["numbers"]["division"][0], read_["numbers"]["division"][-1]):
                left = [r for r in read_["rows"] if r[0] != "division" or r[3] != number]
                wrong = {**read_, "rows": left, "numbers": {k: [n for s, _, _, n in left if s == k] for k in signs.KINDS},
                         "differences": [d for d in read_["differences"] if d["number"] != number]}
                bad = {**doc, "marks": [[p, t] for p, t in doc["marks"]
                                        if doc["mark_types"][t]["kind"] != "division" or first[p] != number]}
                with mock.patch.object(signs, "load", lambda _: wrong):
                    self.assertTrue(any(f.startswith("no ۞ at") for f in self.found(key, bad)), (key, number))

    def test_a_wrong_form_order_or_source_is_found(self):
        for key, doc in self.docs.items():
            for i, mark in enumerate(doc["mark_types"]):
                if signs.is_read(mark):
                    for wrong in ({**mark, "sign": "ۖ"}, {**mark, "side": "after" if mark["side"] == "before" else "before"}):
                        types = doc["mark_types"][:i] + [wrong] + doc["mark_types"][i + 1:]
                        self.assertTrue(self.found(key, {**doc, "mark_types": types}), (key, wrong))
            status = {**doc["layers"]["status"], "sajdah": {"status": "print", "from": "another print"}}
            self.assertTrue(self.found(key, {**doc, "layers": {**doc["layers"], "status": status}}), key)
            read_ = signs.load(key)
            for wrong in ([{**d, "ayah": "1:1"} for d in read_["differences"]], read_["differences"] * 2):
                if wrong:
                    with mock.patch.object(signs, "load", lambda _: {**read_, "differences": wrong}):
                        self.assertTrue(self.found(key, doc), key)
        doc = self.docs["hafs-kfgqpc-1441"]
        i = next(i for i, ((p, t), (q, u)) in enumerate(zip(doc["marks"], doc["marks"][1:]))
                 if p == q and doc["mark_types"][t]["kind"] == "sajdah_line" and doc["mark_types"][u]["kind"] == "sajdah")
        turned = doc["marks"][:i] + [doc["marks"][i + 1], doc["marks"][i]] + doc["marks"][i + 2:]
        self.assertTrue(self.found("hafs-kfgqpc-1441", {**doc, "marks": turned}))

    def test_a_mushaf_without_a_record_is_refused(self):
        with self.assertRaisesRegex(registry.RegistryError, "were not read from its print"):
            signs.load("hafs-kfgqpc-1414")

    def test_the_signs_on_one_word_stand_in_order(self):
        base = {"mushaf": {"key": "x"}, "words": ["a"], "numbering": {"missing": [], "written_joined": []}}
        stop = {"kind": "waqf", "side": "after", "sign": "ۖ"}
        with mock.patch.object(signs, "numbers_of", lambda _: [(1, 1)]):
            out = signs.apply("x", base, [(0, signs.KINDS["sajdah"]), (0, stop)], {"numbers": {k: [1] for k in signs.KINDS}})
        self.assertEqual([m["kind"] for _, m in out], ["division", "waqf", "sajdah_line", "sajdah"])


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
