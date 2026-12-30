"""The layers read from a printed edition: they point at the Ḥafṣ words, hold
none of their own, and publish nothing unproved.

Run with:  python3 -m unittest discover -s pipeline/tests
"""

import csv
import copy
import json
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))

from qurantext import print_layers as pl  # noqa: E402

KEY = "hafs-1405"


class TestPrintLayers(unittest.TestCase):
    KEY = KEY

    @classmethod
    def setUpClass(cls):
        cls.base = json.loads((ROOT / "data" / "mushaf" / "hafs.json").read_text(encoding="utf-8"))
        cls.doc = json.loads((ROOT / "data" / "print" / f"{cls.KEY}.json").read_text(encoding="utf-8"))
        cls.refs = pl.word_keys(cls.base)

    def _rows(self, name):
        with (pl.PRINTS / self.KEY / name).open(encoding="utf-8", newline="") as fh:
            return list(csv.DictReader(fh))

    def test_committed_file_is_what_the_evidence_builds(self):
        self.assertEqual(pl.document(self.KEY, self.base), self.doc)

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
            pl.document(self.KEY, base)

    def test_waqf_al_muanaqah_signs_come_in_pairs(self):
        n = sum(self.doc["mark_types"][t]["sign"] == "ۛ" for _, t in self.doc["marks"])
        self.assertEqual(n % 2, 0)

    def test_the_schema_names_every_field(self):
        self.assertEqual(pl.check_prints({self.KEY: self.doc}, {"hafs": self.base}), [])


class TestPrintLayers1441(TestPrintLayers):
    """The same promises for the layer read from the vector pages."""
    KEY = "hafs-1441"

    def test_hafs_breaks_its_lines_where_this_print_does(self):
        """Ḥafṣ follows this print; the package had these two lines a word later."""
        d = pl.differences(self.doc, self.base)
        self.assertEqual((d["lines_only_print"], d["lines_only_base"]), ([], []))
        starts = {self.refs[i] for i in self.base["line_starts"]}
        self.assertLessEqual({"23:50:2", "74:53:3"}, starts)
        self.assertFalse({"23:50:3", "74:53:4"} & starts)
        self.assertEqual((d["pages"], d["waqf"]), ([], []))


class TestComparison(unittest.TestCase):
    """The 1441H against the 1405H."""

    @classmethod
    def setUpClass(cls):
        cls.base = json.loads((ROOT / "data" / "mushaf" / "hafs.json").read_text(encoding="utf-8"))
        cls.docs = {k: json.loads((ROOT / "data" / "print" / f"{k}.json").read_text(encoding="utf-8"))
                    for k in ("hafs-1405", "hafs-1441")}
        cls.rows = pl.compare_prints("hafs-1441", "hafs-1405", cls.docs, cls.base,
                                     ("marks.csv", "marks-1405.csv"))

    def test_the_committed_report_is_what_the_evidence_builds(self):
        with (pl.REPORTS / "hafs-1441-vs-1405.csv").open(encoding="utf-8", newline="") as fh:
            got = list(csv.reader(fh))[1:]
        self.assertEqual(got, [[str(v) for v in r] for r in self.rows])

    def test_the_counts(self):
        n = Counter(r[0] for r in self.rows)
        self.assertEqual(n["word_on_another_page"], 305)
        self.assertEqual(sum(r[0] == "line_start" and r[3] == "start" for r in self.rows), 3547)
        self.assertEqual(n["waqf"], 352)
        self.assertEqual(n["surah_name_row"] + n["basmalah_row"], 86)
        self.assertEqual((n["division"], n["sajdah_sign"], n["sajdah_line"], n["saktah"]), (15, 4, 4, 2))
        self.assertEqual(n["ayah_numeral"], 566)

    def test_every_surah_has_its_rows_before_its_first_word(self):
        rows = pl.heading_rows(pl._word_places("hafs-1441", self.docs["hafs-1441"]), self.base["surah_starts"])
        self.assertEqual(sum(k == "surah_name" for k, _ in rows), 114)
        self.assertEqual(sum(k == "basmalah" for k, _ in rows), 112)
        self.assertEqual(len(set(rows.values())), 226)


if __name__ == "__main__":
    unittest.main()
