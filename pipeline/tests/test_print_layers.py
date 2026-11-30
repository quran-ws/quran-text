"""The layers read from a printed edition: they point at the Ḥafṣ words, hold
none of their own, and publish nothing unproved.

Run with:  python3 -m unittest discover -s pipeline/tests
"""

import csv
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))

from qurantext import print_layers as pl  # noqa: E402

KEY = "hafs-1405"


class TestPrintLayers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = json.loads((ROOT / "data" / "mushaf" / "hafs.json").read_text(encoding="utf-8"))
        cls.doc = json.loads((ROOT / "data" / "print" / f"{KEY}.json").read_text(encoding="utf-8"))
        cls.refs = pl.word_keys(cls.base)

    def _rows(self, name):
        with (pl.PRINTS / KEY / name).open(encoding="utf-8", newline="") as fh:
            return list(csv.DictReader(fh))

    def test_committed_file_is_what_the_evidence_builds(self):
        self.assertEqual(pl.document(KEY, self.base), self.doc)

    def test_it_holds_no_words(self):
        self.assertNotIn("words", self.doc)
        self.assertEqual(self.doc["base"]["words_sha256"], pl.words_sha256(self.base["words"]))

    def test_13_37_is_two_words(self):
        self.assertIn("13:37:8", self.refs)
        self.assertIn("13:37:9", self.refs)

    def test_refs_are_unique_and_in_order(self):
        keys = [tuple(map(int, r.split(":"))) for r in self.refs]
        self.assertEqual(keys, sorted(set(keys)))

    def test_every_line_start_is_proved_and_no_row_is_lost(self):
        rows = self._rows("lines.csv")
        self.assertEqual(len(rows), len(self.doc["line_starts"]))
        self.assertTrue({r["proof"] for r in rows} <= set(self.doc["layers"]["proof_vocabulary"]) - {pl.UNPROVED})

    def test_marks_are_the_proved_rows(self):
        rows = self._rows("waqf.csv")
        self.assertTrue({r["proof"] for r in rows} <= set(self.doc["layers"]["proof_vocabulary"]))
        want = [(r["word"], r["sign"]) for r in rows if r["proof"] != pl.UNPROVED]
        got = [(self.refs[p], self.doc["mark_types"][t]["sign"]) for p, t in self.doc["marks"]]
        self.assertEqual(got, want)
        held = {x["word"] for x in self.doc["unproved"]["waqf"]}
        self.assertFalse(held & {w for w, _ in got})

    def test_no_more_than_fifteen_lines_on_a_page(self):
        self.assertTrue(all(1 <= int(r["line"]) <= 15 for r in self._rows("lines.csv")))

    def test_a_changed_word_list_is_refused(self):
        base = copy.deepcopy(self.base)
        base["words"][5] += "x"
        with self.assertRaises(pl.PrintError):
            pl.document(KEY, base)

    def test_waqf_al_muanaqah_signs_come_in_pairs(self):
        n = sum(self.doc["mark_types"][t]["sign"] == "ۛ" for _, t in self.doc["marks"])
        self.assertEqual(n % 2, 0)

    def test_the_schema_names_every_field(self):
        self.assertEqual(pl.check_prints({KEY: self.doc}, {"hafs": self.base}), [])


class TestAyahLayer(unittest.TestCase):
    """A print that ends its āyāt elsewhere, and whose lines were not read."""

    KEY = "made-up"

    @classmethod
    def setUpClass(cls):
        cls.bases = {k: json.loads((ROOT / "data" / "mushaf" / f"{k}.json").read_text(encoding="utf-8"))
                     for k in ("hafs", "duri")}
        cls.base = cls.bases["hafs"]
        cls.refs = pl.word_keys(cls.base)

    def _build(self, change=lambda rows: rows, mushaf="hafs", join=True, extra=None, files=None):
        """The document of a print that splits 2:2 after its first word and, unless told not to, joins 2:3 to it."""
        base = self.bases[mushaf]
        refs, starts = pl.word_keys(base), base["ayah_starts"]
        rows = [[refs[p], "read"] for p in starts]
        at = base["surahs"][1]["first_ayah"] + 1
        rows.insert(at + 1, [refs[starts[at] + 1], "read"])
        if join:
            rows = [r for r in rows if r[0] != "2:3:1"]
        count, out = {}, []
        for word, proof in change(rows):
            surah = int(word.split(":")[0])
            count[surah] = count.get(surah, 0) + 1
            out.append(f"{surah}:{count[surah]},{word},{proof},")
        info = {"edition": {"key": self.KEY, "name_en": "Made up", "name_ar": "", "riwayah": mushaf, "note": ""},
                "base": {"mushaf": mushaf, "word_count": len(base["words"]),
                         "ayah_count": base["counting"]["ayah_count"],
                         "words_sha256": pl.words_sha256(base["words"])},
                "prints": [], "method": {}, "checked_against": [], "open_questions": [],
                "absent": {"lines": "not read"}, "proof_vocabulary": {"read": "read", "unproved": "not proved"},
                **(extra or {})}
        written = {"ayahs.csv": "\n".join(["ayah,word,proof,note"] + out) + "\n", **(files or {})}
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / self.KEY
            folder.mkdir()
            (folder / "print.json").write_text(json.dumps(info), encoding="utf-8")
            for name, text in written.items():
                (folder / name).write_text(text, encoding="utf-8")
            prints, pl.PRINTS = pl.PRINTS, Path(tmp)
            try:
                return pl.document(self.KEY, base)
            finally:
                pl.PRINTS = prints

    def _checks(self, doc, mushaf="hafs"):
        return {p["check"] for p in pl.check_prints({self.KEY: doc}, {mushaf: self.bases[mushaf]})}

    def test_only_the_layer_that_was_read_is_published(self):
        doc = self._build()
        self.assertEqual(doc["layers"]["present"], ["ayahs"])
        for key in ("page_starts", "line_starts", "marks", "mark_types"):
            self.assertNotIn(key, doc)
        self.assertEqual(self._checks(doc), set())

    def test_a_print_whose_waqf_was_not_read_says_nothing_about_waqf(self):
        doc = self._build()
        self.assertEqual(doc["unproved"], {})
        self.assertNotIn("waqf_by_sign", doc["layers"])

    def test_a_split_and_a_join_leave_the_count_and_move_one_start(self):
        doc = self._build()
        self.assertEqual(len(doc["ayah_starts"]), self.base["counting"]["ayah_count"])
        second = doc["surahs"][1]
        self.assertEqual(doc["ayah_starts"][second["first_ayah"] + 2] - doc["ayah_starts"][second["first_ayah"] + 1], 1)

    def test_the_surahs_carry_the_prints_own_count(self):
        doc = self._build(join=False)
        ours, theirs = doc["surahs"], self.base["surahs"]
        self.assertEqual(len(doc["ayah_starts"]), self.base["counting"]["ayah_count"] + 1)
        self.assertEqual(ours[1]["ayah_count"], theirs[1]["ayah_count"] + 1)
        self.assertEqual(ours[1]["first_ayah"], theirs[1]["first_ayah"])
        for mine, base in zip(ours[2:], theirs[2:]):
            self.assertEqual((mine["ayah_count"], mine["first_ayah"]), (base["ayah_count"], base["first_ayah"] + 1))
        self.assertEqual(pl.ayah_keys(doc)[doc["ayah_starts"][-1]], f"114:{theirs[-1]['ayah_count']}")
        self.assertEqual(self._checks(doc), set())

    def test_surahs_that_do_not_add_up_are_a_finding(self):
        doc = self._build(join=False)
        doc["surahs"] = [{k: s[k] for k in ("number", "ayah_count", "first_ayah")} for s in self.base["surahs"]]
        self.assertIn("print_ayahs", self._checks(doc))

    def test_the_differences_name_both_sides(self):
        doc = self._build()
        d = pl.differences(doc, self.base)
        self.assertEqual([self.refs[i] for i in d["ayahs_only_print"]], ["2:2:2"])
        self.assertEqual([self.refs[i] for i in d["ayahs_only_base"]], ["2:3:1"])
        self.assertEqual(d["pages"], [])
        self.assertEqual(pl.ayah_keys(doc)[d["ayahs_only_print"][0]], "2:3")

    def test_the_report_lists_the_ayah_starts_and_what_was_not_read(self):
        doc = self._build(join=False)
        with tempfile.TemporaryDirectory() as tmp:
            reports, pl.REPORTS = pl.REPORTS, Path(tmp)
            try:
                pl.write_differences(doc, self.base, {"doc": "docs/made-up.md"})
            finally:
                pl.REPORTS = reports
            text = (Path(tmp) / f"{self.KEY}-differences.md").read_text(encoding="utf-8")
            rows = (Path(tmp) / f"{self.KEY}-differences.csv").read_text(encoding="utf-8").splitlines()
        self.assertIn("| 2:2:2 |", text)
        self.assertIn("this print only | 2:3 |", text)
        self.assertIn("not compared: pages, lines, waqf", text)
        self.assertIn("docs/made-up.md", text)
        self.assertEqual(len(rows), 2)
        self.assertTrue(rows[1].startswith("ayah_start,"))
        self.assertEqual(pl.summary(doc), f"{len(doc['ayah_starts']):,} āyāt")

    def test_the_words_before_the_first_ayah_have_keys(self):
        duri = self.bases["duri"]
        self.assertEqual(duri["ayah_starts"][0], 4)
        self.assertEqual(pl.word_keys(duri)[:5], ["1:0:1", "1:0:2", "1:0:3", "1:0:4", "1:1:1"])
        self.assertEqual(self.refs[0], "1:1:1")

    def test_it_builds_over_a_base_whose_basmalah_is_not_counted(self):
        doc = self._build(mushaf="duri")
        self.assertEqual(doc["ayah_starts"][0], 4)
        self.assertEqual(self._checks(doc, "duri"), set())

    def test_a_print_that_numbers_the_basmalah_is_refused_over_a_base_that_does_not(self):
        with self.assertRaises(pl.PrintError):
            self._build(lambda rows: [["1:0:1", "read"]] + rows, mushaf="duri")

    def test_a_surah_may_not_move(self):
        with self.assertRaises(pl.PrintError):
            self._build(lambda rows: [r for r in rows if r[0] != "3:1:1"])

    def test_an_ayah_start_out_of_order_is_refused(self):
        with self.assertRaises(pl.PrintError):
            self._build(lambda rows: rows[:5] + [rows[6], rows[5]] + rows[7:])

    def test_an_unproved_ayah_start_stops_the_build(self):
        with self.assertRaises(pl.PrintError):
            self._build(lambda rows: rows[:9] + [[rows[9][0], pl.UNPROVED]] + rows[10:])

    def test_an_evidence_file_with_no_rows_stops_the_build(self):
        with self.assertRaises(pl.PrintError):
            self._build(lambda rows: [])
        with self.assertRaises(pl.PrintError):
            self._build(files={"lines.csv": "page,line,word,proof\n"})

    def test_a_layer_whose_keys_are_missing_is_a_finding(self):
        doc = self._build()
        del doc["surahs"]
        self.assertEqual(self._checks(doc), {"print_layers"})

    def test_a_key_for_a_layer_that_is_not_named_is_a_finding(self):
        doc = self._build()
        doc["page_starts"] = [0]
        self.assertIn("print_layers", self._checks(doc))

    def test_layers_present_takes_only_the_four_names_each_once(self):
        for present in (["ayahs", "ayahs"], ["ayahs", "tajwid"], []):
            doc = self._build()
            doc["layers"]["present"] = present
            self.assertIn("print_layers", self._checks(doc))

    def test_pages_without_lines_is_a_finding_and_not_a_crash(self):
        for layer, key in (("pages", "page_starts"), ("lines", "line_starts")):
            doc = self._build()
            doc["layers"]["present"] = ["ayahs", layer]
            doc[key] = [0, 10]
            self.assertIn("print_layers", self._checks(doc))
            pl.differences(doc, self.base)
            pl.summary(doc)

    def test_a_provisional_edition_says_so_in_the_document(self):
        self.assertNotIn("provisional", self._build())
        self.assertEqual(self._build(extra={"provisional": "why"})["provisional"], "why")


class TestDuriPrintings(unittest.TestCase):
    """The two Dūrī printings: one āyah layer each, and one word between them."""

    @classmethod
    def setUpClass(cls):
        cls.base = json.loads((ROOT / "data" / "mushaf" / "duri.json").read_text(encoding="utf-8"))
        cls.refs = pl.word_keys(cls.base)
        cls.docs = {k: json.loads((ROOT / "data" / "print" / f"{k}.json").read_text(encoding="utf-8"))
                    for k in ("duri-1436", "duri-1443")}

    def test_committed_files_are_what_the_evidence_builds(self):
        for key, doc in self.docs.items():
            self.assertEqual(pl.document(key, self.base), doc)
        self.assertEqual(pl.check_prints(self.docs, {"duri": self.base}), [])

    def test_they_publish_the_ayah_layer_and_nothing_else(self):
        for doc in self.docs.values():
            self.assertEqual(doc["layers"]["present"], ["ayahs"])
            self.assertFalse({"words", "page_starts", "line_starts", "marks"} & set(doc))
            self.assertTrue({"pages", "lines", "waqf"} <= set(doc["layers"]["absent"]))

    def test_the_1436_printing_counts_as_the_package_does(self):
        self.assertEqual(self.docs["duri-1436"]["ayah_starts"], self.base["ayah_starts"])

    def test_the_1443_artwork_adds_one_ayah_end_at_67_9(self):
        doc = self.docs["duri-1443"]
        extra = sorted(set(doc["ayah_starts"]) - set(self.base["ayah_starts"]))
        self.assertEqual([self.refs[i] for i in extra], ["67:9:6"])
        self.assertTrue(set(self.base["ayah_starts"]) <= set(doc["ayah_starts"]))
        self.assertEqual(pl.ayah_keys(doc)[extra[0]], "67:10")
        counts = {s["number"]: s["ayah_count"] for s in doc["surahs"]}
        self.assertEqual((counts[67], sum(counts.values())), (31, 6218))

    def test_they_are_provisional_and_the_manifest_says_so(self):
        manifest = json.loads((ROOT / "data" / "manifest.json").read_text(encoding="utf-8"))
        for key, doc in self.docs.items():
            self.assertTrue(doc["provisional"])
            self.assertIn(f"data/print/{key}.json", manifest["provisional"])
            self.assertNotIn(f"data/print/{key}.json", manifest["normative"])
        self.assertIn("data/print/hafs-1405.json", manifest["normative"])

    def test_the_page_check_adds_up_to_the_ayahs(self):
        for key, column in (("duri-1436", "base_ayahs"), ("duri-1443", "print_ayahs")):
            with (pl.PRINTS / key / pl.PAGE_CHECK).open(encoding="utf-8", newline="") as fh:
                rows = list(csv.DictReader(fh))
            self.assertEqual([int(r["page"]) for r in rows], list(range(1, 605)))
            self.assertEqual(sum(int(r[column]) for r in rows), len(self.docs[key]["ayah_starts"]))
            paths = [e["path"] for e in self.docs[key]["provenance"]["evidence"]]
            self.assertIn(f"sources/prints/{key}/{pl.PAGE_CHECK}", paths)

    def test_every_ayah_names_its_proof(self):
        for key, doc in self.docs.items():
            with (pl.PRINTS / key / "ayahs.csv").open(encoding="utf-8", newline="") as fh:
                rows = list(csv.DictReader(fh))
            self.assertEqual(len(rows), len(doc["ayah_starts"]))
            self.assertTrue({r["proof"] for r in rows} <= set(doc["layers"]["proof_vocabulary"]) - {pl.UNPROVED})


if __name__ == "__main__":
    unittest.main()
