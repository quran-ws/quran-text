"""۩, the sajdah line and ۞ of one printed muṣḥaf, as read from its own pages.

Where a muṣḥaf prints these signs is a fact about that printing, not about its
riwāyah: the Complex's Word package of Warsh has 13 ۩ and its printed muṣḥaf 11.
So a muṣḥaf has the signs seen on its own pages, and none takes them from another.

``sources/signs/<id>.csv`` has one row for every sign the print has: its kind,
the page, the āyah as this print counts it, and the shared number of the word.
``sources/signs/readings.json`` says what was read and how, how many signs of
each kind there are, and every word where the print and the package differ.
"""

from __future__ import annotations

import csv
import hashlib
import json

from . import paths
from .mushaf import numbers_of
from .registry import RegistryError

FOLDER = paths.SOURCES / "signs"

#: The kinds read, with the sign each is published as.
KINDS = {
    "division": {"kind": "division", "side": "before", "sign": "۞"},
    "sajdah_line": {"kind": "sajdah_line", "side": "after", "sign": "\u06e4"},
    "sajdah": {"kind": "sajdah", "side": "after", "sign": "۩"},
}


def is_read(mark: dict) -> bool:
    return mark["kind"] in KINDS


def load(key: str) -> dict:
    """The record of one print: the signs by kind, the source and the evidence."""
    readings = (FOLDER / "readings.json").read_bytes()
    doc = json.loads(readings)
    if key not in doc["mushafs"]:
        raise RegistryError(f"{key}: its sajdah signs and ۞ were not read from its print")
    info, raw = doc["mushafs"][key], (FOLDER / f"{key}.csv").read_bytes()
    rows = [(r["sign"], int(r["page"]), r["ayah"], int(r["number"]))
            for r in csv.DictReader(raw.decode("utf-8").splitlines())]
    found: dict[str, list[int]] = {k: [n for s, _, _, n in rows if s == k] for k in KINDS}
    if sum(map(len, found.values())) != len(rows):
        raise RegistryError(f"{key}: a sign of an unknown kind")
    for kind, numbers in found.items():
        if numbers != sorted(set(numbers)):
            raise RegistryError(f"{key}: the {kind} rows are out of order")
        if len(numbers) != info["count"][kind]:
            raise RegistryError(f"{key}: {len(numbers)} {kind} rows, {info['count'][kind]} expected")
    return {"rows": rows, "numbers": found, "from": info["from"], "differences": info["differences"],
            "provenance": {**info, "method": doc["methods"][info["method"]], "limits": doc["limits"],
                           "evidence": [{"path": f"sources/signs/{n}", "sha256": hashlib.sha256(b).hexdigest()}
                                        for n, b in (("readings.json", readings), (f"{key}.csv", raw))]}}


def order(mark: dict) -> int:
    """On one word: ۞ before it, then the waqf signs as they stand, then the sajdah line and ۩."""
    return {"division": 0, "sajdah_line": 2, "sajdah": 3}.get(mark["kind"], 1)


def apply(key: str, base: dict, marks: list[tuple[int, dict]], read: dict) -> list[tuple[int, dict]]:
    """``marks`` with these signs taken out and the print's put in."""
    at = {a: i for i, (a, _) in enumerate(numbers_of(base))}
    added = []
    for kind, numbers in read["numbers"].items():
        for n in numbers:
            if n not in at:
                raise RegistryError(f"{key}: {kind} on word {n}, which the text does not have")
            added.append((at[n], KINDS[kind]))

    return sorted([x for x in marks if not is_read(x[1])] + added, key=lambda x: (x[0], order(x[1])))


def of(doc: dict) -> dict[str, list[int]]:
    """The signs a muṣḥaf file publishes, by kind, as shared word numbers."""
    first = [a for a, _ in numbers_of(doc)]
    out: dict[str, list[int]] = {k: [] for k in KINDS}
    for p, t in doc["marks"]:
        mark = doc["mark_types"][t]
        if is_read(mark):
            out[mark["kind"]].append(first[p])
    return out


def problems(key: str, doc: dict, base: dict) -> list[str]:
    """Where a muṣḥaf file is not its print.

    The file is held against the record of its own print.  The record is then
    held against what does not come from it: the pages and āyāt of the file, the
    divisions read from the margins, and the listed differences from the package.
    So a ۞ missing from the file and the record alike is found too.
    """
    out, read = [], load(key)
    mine, package = of(doc), of(base)
    for kind, want in read["numbers"].items():
        for n in sorted(set(mine[kind]) - set(want)):
            out.append(f"{kind} on word {n}, and the print has none there")
        for n in sorted(set(want) - set(mine[kind])):
            out.append(f"no {kind} on word {n}, and the print has one")
        if len(mine[kind]) != len(set(mine[kind])):
            out.append(f"{kind} twice on one word")
    at = {a: i for i, (a, _) in enumerate(numbers_of(doc))}
    for (p, t), (q, u) in zip(doc["marks"], doc["marks"][1:]):
        a, b = doc["mark_types"][t], doc["mark_types"][u]
        if p == q and order(a) > order(b):
            out.append(f"{b['kind']} after {a['kind']} on one word, at {p}")
    for mark in doc["mark_types"]:
        if is_read(mark) and mark != KINDS[mark["kind"]]:
            out.append(f"{mark['kind']} is published as {mark}")
    surah_of = [s for s, (a, b) in enumerate(zip(doc["surah_starts"], doc["surah_starts"][1:] + [len(doc["words"])]), 1)
                for _ in range(a, b)]
    ayah_at = {p: i for i, p in enumerate(doc["ayah_starts"])}
    pages = doc["page_starts"] + [len(doc["words"])]

    def place(w: int) -> str | None:
        start = next((i for i in range(w, -1, -1) if i in ayah_at), None)
        return start if start is None else f"{surah_of[w]}:{ayah_at[start] - doc['surahs'][surah_of[w] - 1]['first_ayah'] + 1}"

    for kind, p, ayah, n in read["rows"]:
        if n not in at:
            out.append(f"the record has {kind} on word {n}, which the file does not have")
            continue
        w = at[n]
        if not pages[p - 1] <= w < pages[p] or place(w) != ayah:
            out.append(f"the record places {kind} on word {n} at page {p}, {ayah}, and the file does not")
    divisions = set(doc.get("thumn_starts") or doc["rubu_al_hizb_starts"])
    for n in mine["division"]:
        if at[n] not in divisions:
            out.append(f"۞ on word {n}, where no division of this muṣḥaf starts")
    # A division that opens a sūrah has the sūrah's heading in place of the sign.
    for w in sorted(divisions - set(doc["surah_starts"]) - {at[n] for n in mine["division"]}):
        out.append(f"no ۞ at {place(w)}, where a division of this muṣḥaf starts")
    ends = {p - 1 for p in doc["ayah_starts"]} | {len(doc["words"]) - 1}
    for n in mine["sajdah"]:
        if at[n] not in ends:
            out.append(f"۩ on word {n}, which does not end an āyah")
    changed = sorted((k, n, place(at[n]) if n in at else None, n in package[k], n in read["numbers"][k])
                     for k in KINDS for n in set(package[k]) ^ set(read["numbers"][k]))
    listed = sorted((d["sign"], d["number"], d["ayah"], d["package"], d["print"]) for d in read["differences"])
    if changed != listed:
        out.append(f"the differences from the package are {changed}, and the record lists {listed}")
    for kind in KINDS:
        if doc["layers"]["status"][kind] != {"status": "print", "from": read["from"]}:
            out.append(f"the status of {kind} does not name the print the signs were read from")
    return out
