#!/usr/bin/env python3
"""Turn the two poems of the ten readings, as Turath serves them, into sources/mutun/<key>.json.

    python3 pipeline/tools/mutun.py <folder with 7754.json and 7749.json>

The files come from https://files.turath.io/books-v3/<id>.json. The text is kept as the edition has it,
hemistich by hemistich; nothing is corrected. A verse number is the edition's own.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "sources" / "mutun"
BOOKS = {
    "shatibiyyah": (7754, 1173, "حرز الأماني ووجه التهاني (الشاطبية)", "القاسم بن فيره الشاطبي", 590,
                    ["نافع", "ابن كثير", "أبو عمرو", "ابن عامر", "عاصم", "حمزة", "الكسائي"]),
    "durrah": (7749, 241, "الدرة المضية في القراءات الثلاث المتممة للعشر", "محمد بن محمد ابن الجزري", 833,
               ["أبو جعفر", "يعقوب", "خلف العاشر"]),
}
# Turath's file has no separator between the two halves of these verses; the second half opens with this word.
UNSPLIT = {("shatibiyyah", 107): "فَلاَ", ("shatibiyyah", 444): "وَماَ"}
# The file numbers two verses in a row 238; the second is 239 (240 follows it).
TWICE = {("durrah", 238)}
WEST = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
VERSE = re.compile(r"^([٠-٩]+) - (.+?) \.\.\. (.+)$")
TITLE = re.compile(r"<span[^>]*data-type=\"title\"[^>]*>(.*?)</span>")


def parse(key, raw, count):
    """Every verse with its chapter and printed page; raises unless the numbers run 1..count."""
    pages = json.loads(raw)["pages"]
    verses, chapter = [], None
    for page in pages:
        for line in page["text"].split("\n"):
            title = TITLE.search(line)
            if title:
                chapter = re.sub(r"^[٠-٩]+ ?- ?", "", title.group(1).strip(" -")).strip()
            line = re.sub(r"<[^>]+>", "", line).strip()
            bare = re.match(r"^([٠-٩]+) - ", line)
            opens = bare and " ... " not in line and UNSPLIT.get((key, int(bare.group(1).translate(WEST))))
            if opens:
                line = line.replace(f" {opens} ", f" ... {opens} ", 1)
            m = VERSE.match(line)
            if m:
                n = int(m.group(1).translate(WEST))
                if (key, n) in TWICE and verses[-1]["n"] == n:
                    n += 1
                verses.append({"n": n, "page": page["page"], "chapter": chapter,
                               "sadr": m.group(2).strip(), "ajuz": m.group(3).strip()})
    numbers = [v["n"] for v in verses]
    if numbers != list(range(1, count + 1)):
        wrong = sorted(set(range(1, count + 1)) ^ set(numbers))
        raise SystemExit(f"verse numbers do not run 1..{count}: {len(numbers)} found, odd ones {wrong[:20]}")
    return verses


def main(folder):
    OUT.mkdir(parents=True, exist_ok=True)
    for key, (book, count, title, author, died, readers) in BOOKS.items():
        raw = (Path(folder) / f"{book}.json").read_bytes()
        doc = {
            "format": "quran-matn", "format_version": "1.0", "key": key, "title": title, "author": author,
            "author_died_hijri": died, "readers": readers,
            "source": {"url": f"https://app.turath.io/book/{book}", "file": f"https://files.turath.io/books-v3/{book}.json",
                       "sha256": hashlib.sha256(raw).hexdigest(), "fetched": "2026-12-23",
                       "edition": {"shatibiyyah": "تحقيق محمد تميم الزعبي، مكتبة دار الهدى ودار الغوثاني، ط4، 1426هـ/2005م",
                                   "durrah": "تحقيق محمد تميم الزعبي، دار الهدى، ط2، 1421هـ/2000م"}[key]},
            "verses": parse(key, raw, count),
        }
        head = json.dumps({k: v for k, v in doc.items() if k != "verses"}, ensure_ascii=False, indent=1)[:-2]
        rows = ",\n".join("  " + json.dumps(v, ensure_ascii=False) for v in doc["verses"])
        (OUT / f"{key}.json").write_text(f'{head},\n "verses": [\n{rows}\n ]\n}}\n', encoding="utf-8")
        print(key, len(doc["verses"]), "verses,", len({v["chapter"] for v in doc["verses"]}), "chapters")


if __name__ == "__main__":
    main(sys.argv[1])
