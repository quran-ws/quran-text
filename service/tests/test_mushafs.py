"""The muṣḥafs in the service.  Run from service/:  .venv/bin/pytest"""

import json
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import app  # noqa: E402

client = TestClient(app)
DATA = Path(__file__).resolve().parents[2] / "data"


def rows(query):
    r = client.get(f"/download?format=json&{query}")
    assert r.status_code == 200, r.text[:300]
    return r.json()


def test_mushafs_lists_every_id_and_links_the_files():
    doc = client.get("/mushafs").json()
    by_id = {m["id"]: m for m in doc["mushafs"]}
    assert by_id["hafs-kfgqpc-1405"]["layer_status"]["line"] == "print"
    assert by_id["hafs-kfgqpc-1405"]["layer_status"]["saktah"] == "package"
    assert by_id["hafs-kfgqpc-1442-standard"]["status"] == "no_data"
    for m in by_id.values():
        for f in m.get("files", {}).values():
            r = client.get(f["url"])
            assert r.status_code == 200 and len(r.content) == f["bytes"]


def test_a_mushaf_brings_its_own_lines_over_the_same_words():
    a, b = (rows(f"mushaf=hafs-kfgqpc-{y}&page=5&by=word&fields=number,page,line") for y in (1405, 1441))
    a, b = ({w["number"]: w for w in d["words"]} for d in (a, b))
    both = a.keys() & b.keys()
    assert all(a[n]["text"] == b[n]["text"] for n in both)
    assert any(a[n]["line"] != b[n]["line"] for n in both)


def test_the_edition_link_is_unchanged_by_the_mushafs():
    meta = rows("edition=hafs&surah=112")["meta"]
    assert "layers" not in meta and "mushaf" not in meta["options"]


def test_the_saktah_survives_in_every_hafs_mushaf():
    for y in (1405, 1441):
        words = rows(f"mushaf=hafs-kfgqpc-{y}&ayah=75:27&by=word")["words"]
        assert "\u06dc" in "".join(w["waqf"] for w in words)


def test_the_header_says_what_was_read_from_the_print():
    text = client.get("/download?mushaf=hafs-kfgqpc-1405&surah=112").text
    assert "read from this print or checked against it: page, line, division, sajdah, sajdah_line, waqf" in text


def test_the_sajdah_signs_are_those_of_the_print_asked_for():
    """84:21: the Warsh package has ۩ there, and the 1442 print has none."""
    ayah = lambda q: client.get(f"/download?{q}&ayah=84:21&header=0").text
    assert "۩" in ayah("edition=warsh") and "۩" not in ayah("mushaf=warsh-kfgqpc-1442")


@pytest.mark.parametrize("query,fragment", [
    ("mushaf=hafs-kfgqpc-9999", "unknown mushaf"),
    ("mushaf=hafs-kfgqpc-1406", "no data yet"),
    ("mushaf=hafs-kfgqpc-1405&edition=warsh", "give one of the two"),
])
def test_bad_mushafs_are_refused(query, fragment):
    r = client.get(f"/download?{query}")
    assert r.status_code == 400 and fragment in r.json()["error"]


def test_the_hafs_reference_works_for_a_mushaf():
    out = rows("mushaf=warsh-kfgqpc-1442&ayah=2:253&fields=surah,ayah,hafs")
    assert out["ayahs"][0]["hafs"].startswith("2:255")


def test_the_hafs_reference_follows_the_count_of_the_mushaf():
    """Every word of an āyah lies in the Ḥafṣ āyāt the row names, in every muṣḥaf.
    Dūrī 1429 and 1443 and Sūsī 1437 count 67:9 otherwise than their packages."""
    hafs = {w["number"]: f"{w['surah']}:{w['ayah']}" for w in
            rows("edition=hafs&by=word&surah=67&fields=surah,ayah,number")["words"]}
    ids = [m["id"] for m in client.get("/mushafs").json()["mushafs"] if m["status"] == "published"]
    for id in ids:
        named, found = {}, {}
        for w in rows(f"mushaf={id}&by=word&surah=67&fields=surah,ayah,number,hafs")["words"]:
            first, _, last = w["hafs"].partition("-")
            sura, a = map(int, first.split(":"))
            named[w["ayah"]] = {f"{sura}:{n}" for n in range(a, int(last or a) + 1)}
            found.setdefault(w["ayah"], set()).add(hafs[w["number"]])
        assert named == found, id


def test_a_mushaf_that_counts_as_its_package_has_the_references_of_the_ayah_map():
    from app import data
    for id, key in (("duri-kfgqpc-1436", "duri"), ("warsh-kfgqpc-1442", "warsh"),
                    ("qalun-kfgqpc-1443", "qalun"), ("shubah-kfgqpc-1443", "shubah")):
        old = {(s, a): refs for (k, s, a), refs in data._kufi_refs.items() if k == key}
        assert data._mushaf_refs(id) == old


def test_version_names_every_ready_mushaf_with_its_hash():
    v = client.get("/version").json()
    index = json.loads((DATA / "mushafs.json").read_text(encoding="utf-8"))
    ready = [m for m in index["mushafs"] if m["status"] == "published"]
    assert set(v["mushafs"]) == {m["id"] for m in ready}
    assert set(v["editions"]) == {t["id"] for t in index["texts"]}
