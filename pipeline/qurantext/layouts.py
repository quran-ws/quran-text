"""The pages, lines and āyah ends of one printed muṣḥaf, read from its scan.

``sources/layouts/<id>/layout.json`` says which scan was read and how, and
``lines.csv`` gives every printed line that carries words: its page, its row
among those lines, and the shared number of its first word.  A muṣḥaf that ends
an āyah where the package does not names the word in ``ayah_ends_added`` (or
``ayah_ends_removed``).  The count its colophon states is kept beside the count
its pages carry; the pages decide.
"""

from __future__ import annotations

import copy
import csv
import hashlib
import json
from bisect import bisect_right

from . import counting as systems
from . import paths
from .mushaf import numbers_of
from .registry import RegistryError, words_sha256

LAYOUTS = paths.SOURCES / "layouts"


def load(key: str, base: dict) -> dict:
    """The starts of one print, as positions in the words of ``base``."""
    folder = LAYOUTS / key
    raw = {n: (folder / n).read_bytes() for n in ("layout.json", "lines.csv")}
    info = json.loads(raw["layout.json"])
    if words_sha256(base["words"]) != info["base"]["words_sha256"]:
        raise RegistryError(f"{key}: the words are not the ones the scan was read against")
    at = {n: i for i, (a, b) in enumerate(numbers_of(base)) for n in range(a, b + 1)}
    pages, lines, before = [], [], (0, 0)
    for r in csv.DictReader(raw["lines.csv"].decode("utf-8").splitlines()):
        row, position = (int(r["page"]), int(r["line"])), at[int(r["number"])]
        follows = (before[0], before[1] + 1), (before[0] + 1, 1)
        if row not in follows or (lines and position <= lines[-1]):
            raise RegistryError(f"{key}: lines.csv is out of order at page {row[0]} line {row[1]}")
        if row[1] == 1:
            pages.append(position)
        lines.append(position)
        before = row
    if len(pages) != info["page_count"] or lines[0] != 0:
        raise RegistryError(f"{key}: {len(pages)} pages, {info['page_count']} expected")

    ayahs = set(base["ayah_starts"])
    for number in info["ayah_ends_added"]:
        if at[number] + 1 in ayahs:
            raise RegistryError(f"{key}: the package already ends an āyah at {number}")
        ayahs.add(at[number] + 1)
    for number in info["ayah_ends_removed"]:
        ayahs.remove(at[number] + 1)
    if len(ayahs) != info["ayah_count"]["on_the_pages"]:
        raise RegistryError(f"{key}: {len(ayahs)} āyāt, {info['ayah_count']['on_the_pages']} counted on the pages")
    return {"info": info, "page_starts": pages, "line_starts": lines, "ayah_starts": sorted(ayahs),
            "evidence": [{"path": f"sources/layouts/{key}/{n}", "sha256": hashlib.sha256(b).hexdigest()}
                         for n, b in raw.items()]}


def surahs(base: dict, ayah_starts: list[int]) -> list[dict]:
    """The sūrah rows, with the āyah counts of this print."""
    out, first = copy.deepcopy(base["surahs"]), 0
    count = [0] * len(out)
    for p in ayah_starts:
        count[bisect_right(base["surah_starts"], p) - 1] += 1
    for row, n in zip(out, count):
        row["ayah_count"], row["first_ayah"] = n, first
        first += n
    return out


def counting(base: dict, read: dict) -> dict:
    """The counting block, with this print's own count and disputed points."""
    out, info = copy.deepcopy(base["counting"]), read["info"]
    out["ayah_count"] = len(read["ayah_starts"])
    if out.get("measured_from"):
        out["measured_from"] = {"print": info["edition"]["key"]}
    changed = {**{n: True for n in info["ayah_ends_added"]}, **{n: False for n in info["ayah_ends_removed"]}}
    known = {(f"{s}:{a}", word): p["counted_by"] for (s, a, _, word), p in systems.points().items()}
    for point in out.get("khilaf", []):
        if point["number"] in changed and point["counted"] is not changed[point["number"]]:
            point["counted"] = changed.pop(point["number"])
            point["follows"], point["against"] = point["against"], point["follows"]
            counted_by = known[(point["kufi"], point["anchor"])]
            for system in out["distance_to_systems"]:
                out["distance_to_systems"][system] += -1 if (system in counted_by) is point["counted"] else 1
    if changed:
        raise RegistryError(f"{info['edition']['key']}: {sorted(changed)} is not a known point of difference")
    out["declared_by"] = info["ayah_count"]["colophon"]
    return out
