"""The CDN release: every muṣḥaf named in full, every file in the manifest."""

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))
import release  # noqa: E402


class Release(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name)
        cls.folder = release.release("9.9.9", ROOT, cls.out, "0" * 40)
        cls.manifest = json.loads((cls.folder / "manifest.json").read_text(encoding="utf-8"))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_every_file_is_listed_with_its_digest(self):
        listed = {f["name"]: f["sha256"] for f in self.manifest["files"]}
        found = {p.relative_to(self.folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                 for p in self.folder.rglob("*") if p.is_file() and p.name != "manifest.json"}
        self.assertEqual(listed, found)

    def test_every_mushaf_says_which_print_it_is(self):
        self.assertTrue(self.manifest["mushafs"])
        for m in self.manifest["mushafs"]:
            for key in ("id", "name_en", "name_ar", "riwayah", "publisher", "year_hijri", "year_basis",
                        "qiraah_en", "qiraah_ar",
                        "page_count", "ayah_count", "counting_system", "text_version"):
                self.assertTrue(m[key], f"{m['id']}: {key}")
            self.assertEqual(m["id"], f"{m['riwayah']}-{m['publisher']}-{m['year_hijri']}"
                             + (f"-{m['variant']}" if m["variant"] else ""))
            self.assertTrue(self.manifest["publishers"][m["publisher"]]["name_ar"])
            for path in m["files"].values():
                body = json.loads((self.folder / path).read_text(encoding="utf-8"))
                self.assertIn(m["id"], (body["mushaf"].get("id"), body["mushaf"].get("key")))
                self.assertEqual(body["mushaf"]["year_hijri"], m["year_hijri"])

    def test_the_index_points_inside_the_folder(self):
        index = json.loads((self.folder / "mushafs.json").read_text(encoding="utf-8"))
        for entry in index["texts"]:
            self.assertTrue((self.folder / entry["file"]["path"]).is_file())

    def test_latest_names_the_manifest(self):
        latest = json.loads((self.out / "text" / "latest.json").read_text(encoding="utf-8"))
        self.assertEqual(latest["version"], "v9.9.9")
        self.assertTrue(latest["manifest"].endswith("/text/v9.9.9/manifest.json"))

    def test_a_published_version_is_refused(self):
        with self.assertRaises(SystemExit):
            release.release("9.9.9", ROOT, self.out, "0" * 40)


class Packages(unittest.TestCase):
    HAFS = {"js": "data/hafs.json", "python": "quran_text_data/hafs.json", "dart": "assets/hafs.json",
            "kotlin": "src/main/resources/hafs.json", "php": "data/hafs.json",
            "swift": "Sources/QuranText/Resources/hafs.json"}

    def test_it_carries_the_licence_of_the_repository(self):
        for lib in self.HAFS:
            for name in ("LICENSE", "NOTICE.md", "LICENSES/CC-BY-4.0.txt"):
                self.assertEqual((ROOT / "lib" / lib / name).read_bytes(), (ROOT / name).read_bytes(), (lib, name))

    def test_it_carries_the_current_hafs(self):
        current = json.loads((ROOT / "data/mushaf/hafs.json").read_text(encoding="utf-8"))
        for lib, path in self.HAFS.items():
            self.assertEqual(json.loads((ROOT / "lib" / lib / path).read_text(encoding="utf-8")), current, lib)


if __name__ == "__main__":
    unittest.main()
