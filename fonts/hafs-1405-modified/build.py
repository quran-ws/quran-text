#!/usr/bin/env python3
"""Build the modified font from the original one and changes.json.

    pip install -r conformance/requirements.txt
    python3 fonts/hafs-1405-modified/build.py

The original in data/fonts/ is only read.  Everything that differs in the
result is written in changes.json (the drawings and widths) or in NAMES below
(the font's own name).  The result is the same, byte for byte, on every run.
"""

import hashlib
import json
from pathlib import Path

from fontTools.pens.ttGlyphPen import TTGlyphPointPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "data" / "print-fonts" / "Hafs1405Modified-v-0.1.ttf"

#: The ``name`` records that change.  The copyright, manufacturer, designer and
#: licence records of the owner are not in this list and stay as they are.
NAMES = {
    1: "Hafs 1405 Modified",
    3: "quran-ws: Hafs 1405 Modified 0.1",
    4: "Hafs 1405 Modified",
    5: "Version 0.1; modified by quran-ws from KFGQPC HAFS Uthmanic Script 3.0",
    6: "Hafs1405Modified",
}


def contours(glyph, table):
    points, ends, flags = glyph.getCoordinates(table)
    start = 0
    for end in ends:
        yield [(*points[i], flags[i] & 1) for i in range(start, end + 1)]
        start = end + 1


def build(out: Path = OUT) -> Path:
    changes = json.loads((HERE / "changes.json").read_text(encoding="utf-8"))
    source = ROOT / changes["original"]["file"]
    if hashlib.sha256(source.read_bytes()).hexdigest() != changes["original"]["sha256"]:
        raise SystemExit(f"{source} is not the font these changes were made for")
    font = TTFont(source, recalcTimestamp=False)
    glyf, hmtx = font["glyf"], font["hmtx"]
    for name, change in changes["glyphs"].items():
        kept = [c for i, c in enumerate(contours(glyf[name], glyf))
                if i not in change["removed_contours"]]
        pen = TTGlyphPointPen(None)
        for contour in kept + change["added_contours"]:
            pen.beginPath()
            for x, y, on in contour:
                pen.addPoint((x, y), "line" if on else None)
            pen.endPath()
        glyf[name] = pen.glyph()
        glyf[name].recalcBounds(glyf)
        hmtx[name] = (change["advance"]["modified"], glyf[name].xMin)
    for record in font["name"].names:
        if record.nameID in NAMES:
            record.string = NAMES[record.nameID]
    # The owner's digital signature vouches for the original file only.
    del font["DSIG"]
    font.save(out)
    return out


if __name__ == "__main__":
    print(build().relative_to(ROOT))
