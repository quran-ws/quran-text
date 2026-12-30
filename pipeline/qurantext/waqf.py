"""The waqf signs of one printed muṣḥaf, as its differences from the package.

``sources/waqf/<id>.csv`` has one row for every word whose waqf sign in the print
is not the package's: the shared number of the word, the sign of the package and
the sign of the print, either of them empty where there is none.  Every other
word was compared too and carries the package's sign.  ``sources/waqf/readings.json``
says what each muṣḥaf was compared with, and how.
"""

from __future__ import annotations

import csv
import hashlib
import json

from . import paths
from .mushaf import numbers_of
from .registry import RegistryError

FOLDER = paths.SOURCES / "waqf"

#: The signs a reading compares.  A saktah and a vowel cue are not among them.
SIGNS = "ۖۗۘۙۚۛ࣌"


def is_waqf(mark: dict) -> bool:
    return mark["side"] == "after" and mark["sign"] in SIGNS


def load(key: str) -> dict:
    """What was read for one muṣḥaf: its rows, its source and its evidence."""
    readings = (FOLDER / "readings.json").read_bytes()
    doc = json.loads(readings)
    info, evidence = doc["mushafs"][key], [("readings.json", readings)]
    rows: list[tuple[int, str, str]] = []
    if info["differences"]:
        raw = (FOLDER / f"{key}.csv").read_bytes()
        evidence.append((f"{key}.csv", raw))
        rows = [(int(r["number"]), r["package"], r["print"]) for r in csv.DictReader(raw.decode("utf-8").splitlines())]
    if len(rows) != info["differences"]:
        raise RegistryError(f"{key}: {len(rows)} waqf rows, {info['differences']} expected")
    if [n for n, _, _ in rows] != sorted({n for n, _, _ in rows}):
        raise RegistryError(f"{key}: the waqf rows are out of order")
    return {"rows": rows, "from": info["from"],
            "provenance": {**info, "method": doc["methods"][info["method"]], "limits": doc["limits"],
                           "evidence": [{"path": f"sources/waqf/{n}", "sha256": hashlib.sha256(b).hexdigest()}
                                        for n, b in evidence]}}


def apply(key: str, base: dict, rows: list[tuple[int, str, str]]) -> list[tuple[int, dict]]:
    """The marks of ``base`` with the waqf signs of the print in their places."""
    at = {a: i for i, (a, _) in enumerate(numbers_of(base))}
    marks = [(p, base["mark_types"][t]) for p, t in base["marks"]]
    kinds = {m["sign"]: m for _, m in marks if is_waqf(m)}
    signs: dict[int, str] = {}
    for p, m in marks:
        if is_waqf(m):
            signs[p] = signs.get(p, "") + m["sign"]
    new: dict[int, str] = {}
    for number, package, printed in rows:
        p = at.get(number)
        if p is None or signs.get(p, "") != package or package == printed:
            raise RegistryError(f"{key}: the package does not have {package or 'no sign'} on word {number}")
        if not set(printed) <= set(kinds):
            raise RegistryError(f"{key}: {printed} on word {number} is not a waqf sign of the package")
        new[p] = printed
    # Signs on one word keep the package's order: ۞ before the word, then the
    # saktah, the waqf sign, and the sajdah.
    def order(m: dict) -> int:
        if m["side"] == "before":
            return 0
        return 2 if is_waqf(m) else 1 if m["kind"] in ("waqf", "sah") else 3

    kept = [(p, m) for p, m in marks if not (p in new and is_waqf(m))]
    added = [(p, kinds[s]) for p, printed in new.items() for s in printed]
    touched = {p for p, _ in added}
    return sorted(kept + added, key=lambda x: (x[0], order(x[1]) if x[0] in touched else 0))
