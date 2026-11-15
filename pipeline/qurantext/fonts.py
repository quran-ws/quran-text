"""The font each muṣḥaf needs, taken from the same KFGQPC package as its text.

Every v3.0 release ships one ``.ttf`` beside its ``.docx``, and the text uses
codepoints — Arabic Extended-B alefs, open tanwīn, the waqf signs — that only
that font is guaranteed to draw.  A muṣḥaf file therefore names its font, with
the family name read from the font's own ``name`` table, and the build copies
the file to ``data/fonts/`` so the link inside the JSON resolves.
"""

from __future__ import annotations

import hashlib
import struct
import zipfile
from pathlib import Path

from .build import DATA
from .sources import PACKAGES, SourceSpec

FONT_DIR = DATA / "fonts"

#: Where KFGQPC publishes the fonts themselves.
KFGQPC_FONTS = "https://fonts.qurancomplex.gov.sa/"


def family(ttf: bytes) -> str:
    """The font family name (``name`` table id 1, Windows/English)."""
    count = struct.unpack(">H", ttf[4:6])[0]
    for i in range(count):
        tag, _, off, _ = struct.unpack(">4sIII", ttf[12 + 16 * i:28 + 16 * i])
        if tag != b"name":
            continue
        _, records, strings = struct.unpack(">HHH", ttf[off:off + 6])
        for j in range(records):
            pid, _, lid, nid, ln, so = struct.unpack(
                ">HHHHHH", ttf[off + 6 + 12 * j:off + 18 + 12 * j])
            if pid == 3 and nid == 1 and lid == 0x409:
                start = off + strings + so
                return ttf[start:start + ln].decode("utf-16-be")
    raise ValueError("no family name in font")


def describe(spec: SourceSpec) -> dict:
    """The ``font`` block of a muṣḥaf file, and the font written to ``data/fonts/``.

    A tier-2 text was set in KFGQPC's 2005 symbol fonts, which are embedded in
    the islamweb PDFs as subsets and are not redistributable as fonts.  Its
    block names the Shuʿbah v3.0 font instead and says so with
    ``guaranteed: false``.  Which font was measured, not assumed: every
    distinct word of the nine decoded texts was shaped with each of the seven
    KFGQPC fonts.  The Ḥafṣ, Shuʿbah, Sūsī and Bazzī fonts have a glyph for
    every one; the Ḥafṣ and Bazzī fonts carry the imālah dot (U+06EA) but
    anchor it to almost no letter — Ḥafṣ prints it once — and leave it at the
    origin in some 880 words, where the Shuʿbah font places it.  No font has
    to be altered, which KFGQPC's licence forbids in any case.
    """
    if spec.primary_kind == "hqpb":
        from .sources import REGISTRY
        stand_in = next(s for s in REGISTRY if s.key == "shubah")
        block = describe(stand_in)
        block["guaranteed"] = False
        block["note"] = ("Not the font the document was set in: the islamweb PDFs embed subsets of "
                         "KFGQPC's 2005 HQPB symbol fonts, which cannot be shipped. The decoded text is "
                         "in the notation of the 2022 KFGQPC releases (U+0671 alef wasla, U+0652 sukun, "
                         "the Unicode 9 open tanwīn). This font has a glyph for every word of the text "
                         "and places the imālah dot (U+06EA), which the Ḥafṣ font leaves unplaced.")
        return block
    with zipfile.ZipFile(PACKAGES / f"{spec.primary_zip}.zip") as z:
        data = z.read(spec.font_member)
    FONT_DIR.mkdir(parents=True, exist_ok=True)
    name = Path(spec.font_member).name.replace(" ", "-")
    (FONT_DIR / name).write_bytes(data)
    return {
        "family": family(data),
        "file": name,
        "package": f"{spec.primary_zip}.zip",
        "member": spec.font_member,
        "sha256": hashlib.sha256(data).hexdigest(),
        "publisher": KFGQPC_FONTS,
        "guaranteed": True,
        "note": "The text uses codepoints only this font is guaranteed to draw "
                "(Arabic Extended-B alefs, open tanwīn, the waqf signs). Ship it "
                "with the text; a general Arabic font will show gaps.",
    }
