"""The printed lines of a riwāyah's own file, from the print it follows.

The Word packages mark their pages and āyāt, and say nothing of the printed
line: :mod:`layout` infers it from the document's breaks.  ``lines_from`` of a
text in ``registry/mushafs.json`` names the printed muṣḥaf whose āyāt and pages
are the package's, every one of them, and the lines are taken from that print.
A text with no such print keeps the inferred lines, and its file says so.
"""

from __future__ import annotations

import json

from . import layouts, paths, print_layers, registry
from .mushaf import numbers_of
from .registry import RegistryError


def moved(entry: dict, doc: dict) -> list[int]:
    """The package's line starts, with those moved that the pages of the print
    put elsewhere.  ``line_moves`` in the registry names both words by number."""
    at = {a: i for i, (a, _) in enumerate(numbers_of(doc))}
    out = set(doc["line_starts"])
    for m in entry["layers"]["compared"]["line_moves"]:
        old, new = at[m["from"]], at[m["to"]]
        if old not in out or new in out or old in doc["page_starts"]:
            raise RegistryError(f"{entry['id']}: the line start {m['from']} cannot move to {m['to']}")
        out = out - {old} | {new}
    return sorted(out)


def _read(entry: dict, doc: dict) -> tuple[dict, str]:
    """What was read of this print, and where it was read."""
    source = entry["layers"]
    if "layout" in source:
        return layouts.load(source["layout"], doc), f"sources/layouts/{source['layout']}/lines.csv"
    if "print" in source:
        folder = (paths.SOURCES / "prints" / source["print"]).relative_to(paths.ROOT).as_posix()
        return print_layers.document(source["print"], doc), folder
    return {"line_starts": moved(entry, doc)}, f"the page artwork {source['compared']['artwork']}"


def apply(doc: dict) -> None:
    """Put the lines of the print in ``doc``, in place."""
    key, note = doc["mushaf"]["key"], doc["layers"]["derived"]["line"]
    text = registry.load()["texts"][key]
    if not text["lines_from"]:
        doc["layers"]["derived"]["line"] = {**note, "print": None, "print_reason": text["lines_note"]}
        return
    entry = next(m for m in registry.load()["mushafs"] if m["id"] == text["lines_from"])
    if (entry["text"], entry["layers"]["package"]) != (key, key):
        raise RegistryError(f"{key}: {entry['id']} is not a muṣḥaf of this text")
    read, where = _read(entry, doc)
    for f in ("ayah_starts", "page_starts"):
        if f in read and read[f] != doc[f]:
            raise RegistryError(f"{key}: the {f} of {entry['id']} are not the package's; it does not follow that print")
    ours, theirs = set(doc["line_starts"]), read["line_starts"]
    doc["layers"]["derived"]["line"] = {
        "how": "taken from the printed muṣḥaf the package follows, whose āyāt and pages are the package's; "
               "the release itself does not encode printed lines",
        "validated": True,
        "print": entry["id"],
        "read_from": where,
        "line_starts_corrected": len(set(theirs) - ours),
        "inferred_from_package": {k: note[k] for k in ("against", "ayahs_checked", "ayahs_agreeing") if k in note},
    }
    doc["line_starts"] = list(theirs)
    # The disagreements were those of the lines inferred from the package.
    doc["line_disagreements"] = []
