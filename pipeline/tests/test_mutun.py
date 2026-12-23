"""The two poems are whole, and what the rulings quote from them is there."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline" / "tools"))
import check_matn_citations as citations  # noqa: E402


class Mutun(unittest.TestCase):
    def test_every_verse_is_there_once_and_in_order(self):
        for key, count in (("shatibiyyah", 1173), ("durrah", 241)):
            verses = json.loads((ROOT / "sources/mutun" / f"{key}.json").read_text(encoding="utf-8"))["verses"]
            self.assertEqual([v["n"] for v in verses], list(range(1, count + 1)))
            self.assertTrue(all(v["sadr"] and v["ajuz"] and v["chapter"] and v["page"] for v in verses))

    def test_the_checker_tells_a_wrong_verse_number(self):
        poems = citations.load()
        quote = "«وحمزة منهم والكسائي بعده ... أمالا ذوات الياء حيث تأصلا»"
        self.assertEqual(next(citations.check(f"الشاطبية البيت 291: {quote}", poems))[3], "ok")
        wrong = next(citations.check(f"الشاطبية البيت 290: {quote}", poems))
        self.assertEqual((wrong[3], wrong[4]), ("not in the verse", [291]))

    def test_every_numbered_quotation_is_in_its_verse(self):
        self.assertEqual(citations.main(), 0)


if __name__ == "__main__":
    unittest.main()
