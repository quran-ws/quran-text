"""One text per riwāyah, the layers of each muṣḥaf, and the two joined.

    data/texts/<riwayah>.json   the words, and the shared number of each
    data/layers/<id>.json       what one muṣḥaf prints around them
    data/mushafs/<id>.json      both in one ready file, format quran-mushaf 1.1
    data/mushafs.json           every muṣḥaf of the registry, and its files

A layer names a word by its shared number, not by its position, so correcting
the text does not move it.  :func:`assemble` makes the ready file from the other
two alone, which is what proves that the two are enough.
"""

from __future__ import annotations

import copy
import hashlib
import json

from . import layouts, paths, registry, signs, stamp, waqf
from .mushaf import _text_note, numbers_of
from .registry import RegistryError

TEXTS, LAYERS, MUSHAFS = (paths.DATA / n for n in ("texts", "layers", "mushafs"))
INDEX = paths.DATA / "mushafs.json"
SCHEMA = paths.SCHEMA / "mushaf-1.1.json"

STARTS = ("ayah_starts", "page_starts", "line_starts", "juz_starts",
          "hizb_starts", "rubu_al_hizb_starts", "thumn_starts")
SAKTAH = "ۜ"

STATUS = {
    "print": "read from this printed muṣḥaf, or held against its pages and corrected to them",
    "package": "taken from the KFGQPC text package; not read from this printed muṣḥaf",
    "absent": "not known, for the reason given",
}

#: Fields of a muṣḥaf document that belong to the text; the rest are layers.
TEXT_FIELDS = ("normalization", "font", "words", "rasm_imlai", "numbering",
               "mark_signs", "resegmentation")
NAMES = ("qiraah_en", "qiraah_ar")


def _kind(mark: dict) -> str:
    """The layer a mark belongs to.  The saktah sīn is written among the waqf
    signs in the packages, and a print's waqf layer does not hold it."""
    return "saktah" if mark["sign"] == SAKTAH else mark["kind"]


def text_document(doc: dict, entry: dict) -> dict:
    """The unified text of a riwāyah, out of its KFGQPC release."""
    key, runs = doc["mushaf"]["key"], numbers_of(doc)
    words, numbers = registry.words_sha256(doc["words"]), registry.numbers_sha256(runs)
    if numbers != entry["numbers_sha256"]:
        raise RegistryError(f"{key}: the word numbers changed; they are frozen")
    if words != entry["words_sha256"]:
        raise RegistryError(f"{key}: the words changed under version {entry['version']}; "
                            "raise the version and the SHA-256 in registry/mushafs.json")
    return {
        "format": "quran-text", "format_version": "1.0", "generated": stamp.generated(),
        "text": {"id": key, "riwayah": entry["riwayah"], "publisher": entry["publisher"],
                 "name_en": doc["mushaf"]["name_en"], "name_ar": doc["mushaf"]["name_ar"],
                 **{n: doc["mushaf"][n] for n in NAMES},
                 "version": entry["version"], "word_count": len(doc["words"]),
                 "words_sha256": words, "numbers_sha256": numbers},
        "provenance": {k: doc["provenance"][k] for k in ("text", "policy")},
        **{f: doc[f] for f in TEXT_FIELDS},
        "surah_starts": [runs[p][0] for p in doc["surah_starts"]],
    }


def scan(entry: dict, base: dict) -> dict | None:
    """The pages, lines and āyah ends of this print, if its scan was read."""
    key = entry["layers"].get("layout")
    return layouts.load(key, base) if key else None


def reg_lines(entry: dict) -> str | None:
    """The print whose lines the text of this muṣḥaf carries."""
    return registry.load()["texts"][entry["text"]]["lines_from"]


def layers_document(entry: dict, text: dict, base: dict, print_doc: dict | None) -> dict:
    """The layers of one muṣḥaf.

    What was read from the print is taken from ``print_doc``.  What was not is
    taken from the package and marked so: a sign nobody looked for in a print is
    not a sign the print lacks.
    """
    if entry["scope"] != "full":
        raise RegistryError(f"{entry['id']}: only a full muṣḥaf can be built so far")
    first = [a for a, _ in numbers_of(base)]
    package, status = f"package:{base['provenance']['text']['package']}", {}

    def mark(layer: str, state: str, source: str) -> None:
        status[layer] = {"status": state, "from": source}

    starts = {f: base[f] for f in STARTS if f in base}
    for f in STARTS:
        layer = f.removesuffix("_starts")
        if f in starts:
            mark(layer, "package", package)
        else:
            mark(layer, "absent", base["layers"]["absent"].get(layer, "not in the package"))
    for f in ("juz", "hizb", "rubu_al_hizb", "thumn"):
        if status[f]["status"] == "package" and "divisions" in base["provenance"]:
            status[f]["from"] = base["provenance"]["divisions"]["evidence"]

    compared = entry["layers"].get("compared")
    if compared:
        if reg_lines(entry) != entry["id"]:
            raise RegistryError(f"{entry['id']}: its line moves are applied to a text that follows it, and {entry['text']} does not")
        for layer in compared["layers"]:
            mark(layer, "print", f"artwork:{compared['artwork']}")

    read, count, surahs = scan(entry, base), base["counting"], base["surahs"]
    if read:
        for f in ("ayah_starts", "page_starts", "line_starts"):
            starts[f] = read[f]
            mark(f.removesuffix("_starts"), "print", f"scan:{read['info']['edition']['key']}")
        if "divisions" in read["info"]:
            for f in ("juz", "hizb", read["info"]["divisions"]["unit"]):
                mark(f, "print", f"scan:{read['info']['edition']['key']}")
        count, surahs = layouts.counting(base, read), layouts.surahs(base, read["ayah_starts"])
        extra = {"print": {**{k: read["info"][k] for k in ("scan", "ayah_count", "divisions", "method", "limits")},
                           "evidence": read["evidence"]}}
    else:
        extra = {"print": print_doc["provenance"]} if print_doc else {}
    # Lines of the print itself: how the package's were derived says nothing about them.
    own_lines = bool(read or print_doc or "line" in (compared or {}).get("layers", []))

    marks = [(p, base["mark_types"][t]) for p, t in base["marks"]]
    for kind in sorted({_kind(m) for _, m in marks}):
        mark(kind, "package", package)
    if print_doc:
        source = f"print:{print_doc['edition']['key']}"
        for f in ("page_starts", "line_starts"):
            starts[f] = print_doc[f]
            mark(f.removesuffix("_starts"), "print", source)
        mark("waqf", "print", source)
        # Several signs on one word stand in the order the package writes them:
        # ۞ before the word, then the saktah, the waqf sign, and the sajdah.
        def order(m: dict) -> int:
            return 0 if m["side"] == "before" else {"saktah": 1, "waqf": 2}.get(_kind(m), 3)

        kept = [(p, m) for p, m in marks if _kind(m) != "waqf"]
        printed = [(p, print_doc["mark_types"][t]) for p, t in print_doc["marks"]]
        marks = sorted(printed + kept, key=lambda x: (x[0], order(x[1])))
    signs_read = waqf.load(entry["layers"]["waqf"]) if "waqf" in entry["layers"] else None
    if signs_read:
        marks = waqf.apply(entry["id"], base, signs_read["rows"])
        for kind in {_kind(m) for _, m in marks if waqf.is_waqf(m)}:
            mark(kind, "print", signs_read["from"])
        extra = {**extra, "waqf": signs_read["provenance"]}
    own = signs.load(entry["id"])
    marks = signs.apply(entry["id"], base, marks, own)
    for kind in signs.KINDS:
        mark(kind, "print", own["from"])
    extra = {**extra, "signs": own["provenance"]}
    types: list[dict] = []
    for _, m in marks:
        if m not in types:
            types.append(m)

    numbers = text["text"]
    return {
        "format": "quran-mushaf-layers", "format_version": "1.0", "generated": stamp.generated(),
        "mushaf": {k: v for k, v in entry.items() if k not in ("layers", "text", "word_changes", "print_font")},
        "text": {"id": numbers["id"], "file": f"data/texts/{numbers['id']}.json", "version": numbers["version"],
                 "words_sha256": numbers["words_sha256"], "numbers_sha256": numbers["numbers_sha256"]},
        "fonts": {"text": base["font"]["file"], "print": entry.get("print_font")},
        "status_meaning": STATUS, "status": status,
        "word_changes": entry.get("word_changes", []),
        "counting": count, "surahs": surahs,
        **{f: [first[p] for p in v] for f, v in starts.items()},
        "marks": [[first[p], types.index(m)] for p, m in marks], "mark_types": types,
        "provenance": {**{k: v for k, v in base["provenance"].items() if k not in ("text", "policy")},
                       **extra,
                       **({"compared": compared} if compared else {})},
        "notes": {**{k: v for k, v in base["layers"]["notes"].items() if k != "page" or status["page"]["status"] == "package"},
                  "division": "the ۞ signs are those of this printed muṣḥaf, read from its pages (provenance.signs)",
                  "sajdah": "the ۩ signs and the words under the sajdah line are those of this printed muṣḥaf, read from its "
                            "pages (provenance.signs). They belong to this printing, not to the riwāyah"},
        "derived": {k: v for k, v in base["layers"].get("derived", {}).items() if k != "line" or not own_lines},
        "line_disagreements": [] if own_lines else base["line_disagreements"],
    }


def change_words(words: list[str], runs: list[tuple[int, int]], changes: list[dict]):
    """The words of a muṣḥaf that writes some of them otherwise than the text.

    A change names its words by number and gives what is printed for them:
    ``{"op": "replace", "numbers": [n], "words": [w]}``, ``"join"`` with several
    numbers and one word, ``"split"`` with the numbers of one joined word and a
    word for each.  Numbers are only ever regrouped, never made or dropped.
    """
    out = list(zip(words, runs))
    for c in changes:
        first, last = c["numbers"][0], c["numbers"][-1]
        at = [i for i, (_, (a, b)) in enumerate(out) if a >= first and b <= last]
        covered = [n for i in at for n in range(out[i][1][0], out[i][1][1] + 1)]
        if not at or covered != c["numbers"]:
            raise RegistryError(f"{c['op']}: numbers {c['numbers']} are not whole words of the text")
        if c["op"] == "split" and len(at) == 1 and len(c["words"]) == len(covered) > 1:
            new = [(w, (n, n)) for w, n in zip(c["words"], covered)]
        elif c["op"] == "join" and len(at) > 1 and len(c["words"]) == 1:
            new = [(c["words"][0], (first, last))]
        elif c["op"] == "replace" and len(at) == len(c["words"]) == 1:
            new = [(c["words"][0], out[at[0]][1])]
        else:
            raise RegistryError(f"{c['op']}: {len(at)} word(s) cannot become {len(c['words'])}")
        out[at[0]:at[-1] + 1] = new
    return [w for w, _ in out], [r for _, r in out]


def assemble(text: dict, layers: dict) -> dict:
    """The ready file of a muṣḥaf, from its text and its layers and nothing else."""
    t, m = text["text"], layers["mushaf"]
    if (t["id"], t["numbers_sha256"]) != (layers["text"]["id"], layers["text"]["numbers_sha256"]):
        raise RegistryError(f"{m['id']}: the layers are over another text")
    if len(text["words"]) != t["word_count"]:
        raise RegistryError(f"{t['id']}: word_count is not the number of words")
    runs = numbers_of({"mushaf": {"key": t["id"]}, "numbering": text["numbering"], "words": text["words"]})
    changes = layers["word_changes"]
    words, runs = change_words(text["words"], runs, changes)
    if changes and any(c["op"] != "replace" for c in changes) and (text["rasm_imlai"] or text["resegmentation"]):
        raise RegistryError(f"{m['id']}: joining or splitting a word of a text with parallel fields is not built yet")
    at = {n: i for i, (a, b) in enumerate(runs) for n in range(a, b + 1)}
    status = layers["status"]
    present = ["surahs", *(p for p in ("ayahs", "pages", "lines") if status[p[:-1]]["status"] != "absent"),
               "marks", *(p for p in ("juz", "hizb", "rubu_al_hizb", "thumn") if status[p]["status"] != "absent")]
    absent = {k: v["from"] for k, v in status.items() if v["status"] == "absent"}
    if text["rasm_imlai"]:
        present.append("rasm_imlai")
    else:
        absent["rasm_imlai"] = "column not present in this riwāyah's release"
    return {
        "format": "quran-mushaf", "format_version": "1.1", "generated": layers["generated"],
        "mushaf": {"key": m["id"], "name_en": m["name_en"], "name_ar": m["name_ar"], **{n: t[n] for n in NAMES},
                   "word_count": len(words),
                   **{k: m[k] for k in ("riwayah", "publisher", "year_hijri", "variant", "scope", "year_basis", "letters")},
                   "text": {k: t[k] for k in ("id", "version")}},
        "counting": layers["counting"],
        "normalization": text["normalization"],
        "provenance": {"text": text["provenance"]["text"], "policy": text["provenance"]["policy"], **layers["provenance"]},
        "font": text["font"], "print_font": layers["fonts"]["print"],
        "layers": {"present": present, "absent": absent, "text": _text_note(len(layers["marks"])),
                   "derived": layers["derived"], "notes": layers["notes"],
                   "status_meaning": layers["status_meaning"], "status": status},
        "words": words, "rasm_imlai": text["rasm_imlai"],
        "numbering": {"total": text["numbering"]["total"], "missing": text["numbering"]["missing"],
                      "written_joined": [{"position": i, "numbers": [a, b]} for i, (a, b) in enumerate(runs) if b > a]},
        "surah_starts": [at[n] for n in text["surah_starts"]],
        **{f: [at[n] for n in layers[f]] for f in STARTS if f in layers},
        "surahs": layers["surahs"],
        "marks": [[at[n], k] for n, k in layers["marks"]], "mark_types": layers["mark_types"],
        "mark_signs": text["mark_signs"], "resegmentation": text["resegmentation"],
        "line_disagreements": layers["line_disagreements"],
    }


def _write(path, doc: dict) -> dict:
    """One line per field: small, and a diff still says which layer changed."""
    raw = ("{\n" + ",\n".join(
        f"{json.dumps(k)}:{json.dumps(v, ensure_ascii=False, separators=(',', ':'))}" for k, v in doc.items())
        + "\n}\n").encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    return {"path": path.relative_to(paths.ROOT).as_posix(), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def write_all(docs: dict[str, dict], prints: dict[str, dict]) -> dict[str, dict]:
    """Write the texts, the layers, the ready files and their index."""
    reg = registry.load()
    for folder, keep in ((TEXTS, set(reg["texts"])), (LAYERS, None), (MUSHAFS, None)):
        keep = keep if keep is not None else {m["id"] for m in reg["mushafs"] if m["text"]}
        for old in folder.glob("*.json"):
            if old.stem not in keep:
                old.unlink()
    texts, rows, out = {}, [], {}
    for key, entry in reg["texts"].items():
        texts[key] = text_document(docs[key], entry)
        rows.append({**texts[key]["text"], "font": docs[key]["font"]["file"],
                     "file": _write(TEXTS / f"{key}.json", texts[key])})
    mushafs = []
    for entry in reg["mushafs"]:
        row = {k: v for k, v in entry.items() if k not in ("layers", "word_changes")}
        row["status"] = "published" if entry["text"] else "no_data"
        if entry["text"]:
            text, source = texts[entry["text"]], entry["layers"]
            printed = prints[source["print"]] if "print" in source else None
            layers = layers_document(entry, text, docs[source["package"]], printed)
            doc = out[entry["id"]] = assemble(text, layers)
            row.update(text_version=text["text"]["version"], page_count=len(doc["page_starts"]),
                       ayah_count=len(doc["ayah_starts"]), counting_system=doc["counting"]["system"],
                       font=text["font"]["file"], print_font=layers["fonts"]["print"],
                       layer_status={k: v["status"] for k, v in layers["status"].items()},
                       files={"layers": _write(LAYERS / f"{entry['id']}.json", layers),
                              "mushaf": _write(MUSHAFS / f"{entry['id']}.json", doc)})
        mushafs.append(row)
    INDEX.write_text(json.dumps({
        "format": "quran-mushafs", "format_version": "1.0", "generated": stamp.generated(),
        "texts": rows, "mushafs": mushafs}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return out


def check(ready: dict[str, dict], docs: dict[str, dict], prints: dict[str, dict]) -> list[dict]:
    """The registry is sound, and every ready file says what its sources say."""
    from .validate import check_positions, check_schema_fields
    reg, problems = registry.load(), []

    def bad(check: str, key: str, detail: str) -> None:
        problems.append({"check": check, "riwayah": key, "detail": detail})

    ids = [m["id"] for m in reg["mushafs"]]
    for i in sorted({i for i in ids if ids.count(i) > 1}):
        bad("registry_ids", i, "listed twice")
    problems += check_positions(ready) + check_schema_fields(ready, SCHEMA)
    entries = {m["id"]: m for m in reg["mushafs"]}
    for key, text in reg["texts"].items():
        for f in ("ayah_starts", "page_starts", "line_starts") if text["lines_from"] else ():
            if docs[key][f] != ready[text["lines_from"]][f]:
                bad("texts_print", key, f"{f} is not that of {text['lines_from']}, the print it follows")
    for key, doc in ready.items():
        entry = entries[key]
        base, printed = docs[entry["layers"]["package"]], prints.get(entry["layers"].get("print"))
        if doc["print_font"] and not (paths.ROOT / "data" / "print-fonts" / doc["print_font"]).is_file():
            bad("mushafs_font", key, f"{doc['print_font']} is not in data/print-fonts/")
        if not entry.get("word_changes") and (doc["words"], doc["numbering"]) != (base["words"], base["numbering"]):
            bad("mushafs_words", key, "the words or numbers are not the text's")
        read = scan(entry, base) or {}
        for f in STARTS:
            want = read.get(f) or (printed if printed and f in ("page_starts", "line_starts") else base).get(f)
            if doc.get(f) != want:
                bad("mushafs_layers", key, f"{f} is not its source's")
        if read and not set(read["info"]["ayah_ends_added"]) <= {k["number"] for k in doc["counting"]["khilaf"] if k["counted"]}:
            bad("mushafs_counting", key, "an āyah end of the print is not in the counting block")
        if sum(s["ayah_count"] for s in doc["surahs"]) != len(doc["ayah_starts"]):
            bad("mushafs_counting", key, "the sūrah rows do not add up to the āyāt")
        if not set(doc["page_starts"]) <= set(doc["line_starts"]):
            bad("mushafs_pages", key, "a page does not start a line")

        def waqf_signs(d: dict) -> list:
            return [(p, d["mark_types"][t]) for p, t in d["marks"] if waqf.is_waqf(d["mark_types"][t])]

        def others(d: dict) -> list:
            kinds = ((p, d["mark_types"][t]) for p, t in d["marks"])
            return [(p, m) for p, m in kinds if not waqf.is_waqf(m) and not signs.is_read(m)]

        want = waqf_signs(printed or base)
        if "waqf" in entry["layers"]:
            rows = waqf.load(entry["layers"]["waqf"])["rows"]
            want = [(p, m) for p, m in waqf.apply(key, base, rows) if waqf.is_waqf(m)]
        elif not printed:
            bad("mushafs_marks", key, "the waqf signs were not compared with the print")
        if waqf_signs(doc) != want:
            bad("mushafs_marks", key, "the waqf signs are not their source's")
        if others(doc) != others(base):
            bad("mushafs_marks", key, "a sign that was not read from the print was lost or changed")
        for detail in signs.problems(key, doc, base):
            bad("mushafs_signs", key, detail)
    return problems
