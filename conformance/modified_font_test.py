"""The modified font may differ from the original only where it says it does.

data/print-fonts/ holds a modified copy of the KFGQPC Ḥafṣ font.  The README in
fonts/hafs-1405-modified/ lists the changes; this checks that the list is complete, that the text
is laid out with the same glyphs, and that the owner's notices are intact.

    pytest conformance/modified_font_test.py
"""
import importlib.util
import json
import pathlib

import pytest
import uharfbuzz as hb
from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
HERE = ROOT / "fonts" / "hafs-1405-modified"
CHANGES = json.loads((HERE / "changes.json").read_text(encoding="utf-8"))
ORIGINAL = ROOT / CHANGES["original"]["file"]
MODIFIED = ROOT / "data" / "print-fonts" / "Hafs1405Modified-v-0.1.ttf"
WIDER = {"uni06DE", "uni06E9"}
FOLLOWS = {"uni06DB.calt"}  # a composite of uni06DB


@pytest.fixture(scope="module")
def fonts():
    return TTFont(ORIGINAL), TTFont(MODIFIED)


def test_the_committed_font_is_what_the_script_builds(tmp_path):
    spec = importlib.util.spec_from_file_location("build_modified", HERE / "build.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.build(tmp_path / "f.ttf").read_bytes() == MODIFIED.read_bytes()


def test_only_the_listed_drawings_and_widths_differ(fonts):
    a, b = fonts
    assert a.getGlyphOrder() == b.getGlyphOrder()

    def drawing(font, name):
        points, ends, flags = font["glyf"][name].getCoordinates(font["glyf"])
        return list(points), list(ends), [f & 1 for f in flags]

    drawn = {n for n in a.getGlyphOrder() if drawing(a, n) != drawing(b, n)}
    assert drawn == set(CHANGES["glyphs"]) | FOLLOWS
    assert {n for n in a.getGlyphOrder()
            if a["hmtx"][n][0] != b["hmtx"][n][0]} == WIDER


def test_characters_and_layout_rules_are_the_originals(fonts):
    a, b = fonts
    assert a.getBestCmap() == b.getBestCmap()
    for tag in ("GSUB", "GPOS", "GDEF", "kern"):
        assert a.getTableData(tag) == b.getTableData(tag), tag


def test_the_owners_notices_are_intact_and_the_name_is_not_the_owners(fonts):
    a, b = ({(r.platformID, r.langID, r.nameID): r.toUnicode()
             for r in f["name"].names} for f in fonts)
    assert a.keys() == b.keys()
    assert {key[2] for key in a if a[key] != b[key]} == {1, 3, 4, 5, 6}
    assert all("odified" in b[key] for key in b if key[2] in (1, 4, 5, 6))


def test_every_word_has_the_same_glyphs_in_the_same_places(fonts):
    doc = json.loads((ROOT / "data/mushaf/hafs.json").read_text(encoding="utf-8"))
    layer = json.loads((ROOT / "data/print/hafs-1405.json").read_text(encoding="utf-8"))
    words = list(doc["words"])
    for position, kind in layer["marks"]:
        words[position] += layer["mark_types"][kind]["sign"]
    wider = {fonts[0].getGlyphID(n) for n in WIDER}
    shapers = [hb.Font(hb.Face(hb.Blob.from_file_path(str(p)))) for p in (ORIGINAL, MODIFIED)]

    def shape(font, text):
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(font, buffer)
        return [(i.codepoint, i.cluster, p.x_offset, p.y_offset,
                 None if i.codepoint in wider else p.x_advance)
                for i, p in zip(buffer.glyph_infos, buffer.glyph_positions)]

    for word in {*words, *doc["words"], "\u06de", "\u06e9"}:
        assert shape(shapers[0], word) == shape(shapers[1], word), word
