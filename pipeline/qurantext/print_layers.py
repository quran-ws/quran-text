"""Layers of another printed edition over the words of a muṣḥaf already published.

``data/print/<key>.json`` holds where one printed edition ends its āyāt, where
it breaks its pages and lines and which waqf signs it prints, as positions into
the ``words`` of a muṣḥaf file.  It holds no words, and it holds only the layers
that were read: an edition whose lines were not read has no ``line_starts``.  The word list is pinned by count and SHA-256:
if it ever changes, the build fails until the evidence is held against the new
list.

The evidence is ``sources/prints/<key>/``: ``print.json`` says which scans were
read, how, and what was used as a starting point; ``ayahs.csv``, ``lines.csv``
and ``waqf.csv`` give every āyah start, every line start and every sign with
the way it was proved.  Each of the three is optional, and a layer is published
only if its file is there; a file with no rows stops the build.  ``lines.csv``
carries two layers, the pages and the lines, and a document has both or
neither.  ``print.json`` may carry ``provisional``, the reason the edition is
not yet normative; the document repeats it and the manifest lists the file
apart.  An unproved waqf sign is not published: it is
listed in the document under ``unproved``.  An unproved āyah start or line
start stops the build, because the starts after it cannot be numbered.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
from bisect import bisect_right
from collections import Counter

from . import paths, stamp

FORMAT = "quran-print-layers"
FORMAT_VERSION = "1.0"

PRINTS = paths.SOURCES / "prints"
OUT = paths.DATA / "print"
REPORTS = paths.DATA / "reports"
SCHEMA = paths.SCHEMA / "print-layers-1.0.json"

UNPROVED = "unproved"
#: The waqf signs looked for.  The saktah seen is not one of them.
WAQF = "ۖۗۘۙۚۛ"
PAGES = 604
#: A table of what was counted on each page of the print.  It carries no layer:
#: it is the record behind a proof that rests on a page-by-page comparison, and
#: its SHA-256 is published with the other evidence.
PAGE_CHECK = "page-check.csv"
#: The evidence files, and the layers each one carries.
EVIDENCE = {"ayahs.csv": ("ayahs",), "lines.csv": ("pages", "lines"), "waqf.csv": ("waqf",)}


class PrintError(ValueError):
    """The evidence does not fit the words it points at."""


def words_sha256(words: list[str]) -> str:
    """SHA-256 of the words joined with a line feed, UTF-8, none trailing."""
    return hashlib.sha256("\n".join(words).encode("utf-8")).hexdigest()


def word_keys(doc: dict) -> list[str]:
    """``surah:ayah:word`` of every position, in the muṣḥaf's own count."""
    out, a = [], -1
    starts = doc["ayah_starts"]
    for position in range(len(doc["words"])):
        if a + 1 < len(starts) and starts[a + 1] == position:
            a += 1
        surah = bisect_right(doc["surah_starts"], position)
        if a < 0:
            # The words before the first numbered āyah: al-Fātiḥah's basmalah
            # in an edition that does not count it.  Āyah 0, by word.
            out.append(f"{surah}:0:{position + 1}")
            continue
        ayah = a - doc["surahs"][surah - 1]["first_ayah"] + 1
        out.append(f"{surah}:{ayah}:{position - starts[a] + 1}")
    return out


def _rows(raw: bytes) -> list[dict]:
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8"))))


def document(key: str, base: dict) -> dict:
    """The layer document of one printed edition over ``base``."""
    folder = PRINTS / key
    raw = {n: (folder / n).read_bytes() for n in ("print.json", "ayahs.csv", "lines.csv", "waqf.csv", PAGE_CHECK)
           if (folder / n).exists()}
    present = [layer for n, layers in EVIDENCE.items() if n in raw for layer in layers]
    if not present:
        raise PrintError(f"{key}: no layer was read")
    for n in EVIDENCE:
        if n in raw and not _rows(raw[n]):
            raise PrintError(f"{key}: {n} has no rows; a layer that was not read has no file")
    info = json.loads(raw["print.json"])
    words, refs = base["words"], word_keys(base)
    digest = words_sha256(words)
    if base["mushaf"]["key"] != info["base"]["mushaf"]:
        raise PrintError(f"{key}: evidence is over {info['base']['mushaf']}")
    if (len(words), digest) != (info["base"]["word_count"], info["base"]["words_sha256"]):
        raise PrintError(f"{key}: the words of {base['mushaf']['key']} are not the ones "
                         "the print was read against")
    if base["counting"]["ayah_count"] != info["base"]["ayah_count"]:
        raise PrintError(f"{key}: āyah count differs from the evidence")
    at = {r: i for i, r in enumerate(refs)}

    lines = _rows(raw.get("lines.csv", b""))
    line_starts, page_starts, proof = [], [], Counter()
    row_before, unproved_lines = (0, 0), []
    for r in lines:
        row = (int(r["page"]), int(r["line"]))
        position = at[r["word"]]
        if row <= row_before or (line_starts and position <= line_starts[-1]):
            raise PrintError(f"{key}: lines.csv is out of order at {r['word']}")
        proof[r["proof"]] += 1
        line_starts.append(position)
        if r["proof"] == UNPROVED:
            unproved_lines.append({"position": position, "word": r["word"], "page": row[0], "line": row[1]})
        if row[0] != row_before[0]:
            if row[0] != row_before[0] + 1:
                raise PrintError(f"{key}: page {row_before[0] + 1} has no line")
            page_starts.append(position)
        row_before = row
    if unproved_lines:
        raise PrintError(f"{key}: {len(unproved_lines)} line starts are unproved")
    pages = info.get("pages", PAGES)
    if lines and (line_starts[0] != 0 or len(page_starts) != pages):
        raise PrintError(f"{key}: {len(page_starts)} pages from position {line_starts[0]}")

    ayah_starts, surahs, ayah_proof = _ayahs(key, _rows(raw.get("ayahs.csv", b"")), base, at)

    marks, unproved_waqf, waqf_proof, by_sign = [], [], Counter(), Counter()
    types: list[dict] = []
    for r in _rows(raw.get("waqf.csv", b"")):
        position, sign = at[r["word"]], r["sign"]
        if len(sign) != 1 or sign not in WAQF:
            raise PrintError(f"{key}: {sign!r} at {r['word']} is not a waqf sign")
        waqf_proof[r["proof"]] += 1
        if r["proof"] == UNPROVED:
            unproved_waqf.append({"position": position, "word": r["word"], "candidate": sign, "note": r["note"]})
            continue
        if marks and marks[-1][0] >= position:
            raise PrintError(f"{key}: waqf.csv is out of order at {r['word']}")
        kind = {"kind": "waqf", "side": "after", "sign": sign}
        if kind not in types:
            types.append(kind)
        marks.append([position, types.index(kind)])
        by_sign[sign] += 1

    proofs = {"ayahs": ayah_proof, "lines": proof, "waqf": waqf_proof}
    doc = {
        "format": FORMAT,
        "format_version": FORMAT_VERSION,
        "generated": stamp.generated(),
        "edition": info["edition"],
        "base": {"mushaf": info["base"]["mushaf"], "file": f"data/mushaf/{info['base']['mushaf']}.json",
                 "word_count": len(words), "words_sha256": digest,
                 "words_sha256_of": "the words joined with one line feed (U+000A), UTF-8, no trailing line feed"},
        "provenance": {
            "evidence": [{"path": f"sources/prints/{key}/{n}", "sha256": hashlib.sha256(b).hexdigest()}
                         for n, b in raw.items()],
            "prints": info["prints"],
            "method": info["method"],
            "checked_against": info["checked_against"],
            "open_questions": info["open_questions"],
        },
        "layers": {
            "present": present,
            "absent": info["absent"],
            "proof_vocabulary": info["proof_vocabulary"],
            "proof": {k: dict(sorted(v.items())) for k, v in proofs.items() if k in present},
        },
    }
    if "provisional" in info:
        doc["provisional"] = info["provisional"]
    if "ayahs" in present:
        doc["ayah_starts"], doc["surahs"] = ayah_starts, surahs
    if "lines" in present:
        doc["page_starts"], doc["line_starts"] = page_starts, line_starts
    if "waqf" in present:
        doc["layers"]["waqf_by_sign"] = dict(sorted(by_sign.items()))
        doc["marks"], doc["mark_types"] = marks, types
    # What nothing proved is listed per layer, and only for a layer that was read.
    doc["unproved"] = {"waqf": unproved_waqf} if "waqf" in present else {}
    return doc


def _ayahs(key: str, rows: list[dict], base: dict, at: dict[str, int]):
    """The āyah starts of the print, and its sūrahs in the shape a muṣḥaf file has.

    A row names an āyah in the print's own count and the word it starts at in
    the base's.  The print may end an āyah where the base does not, and the
    reverse.  It may not move the first numbered āyah of a sūrah: that one
    starts at the word the base's starts at.  So a print that numbers
    al-Fātiḥah's basmalah cannot be laid over a base that does not, nor the
    reverse, and is refused here.
    """
    if not rows:
        return None, None, Counter()
    starts, counts, proof = [], Counter(), Counter()
    firsts = [base["ayah_starts"][s["first_ayah"]] for s in base["surahs"]]
    for r in rows:
        surah, ayah = map(int, r["ayah"].split(":"))
        position = at[r["word"]]
        if starts and position <= starts[-1]:
            raise PrintError(f"{key}: ayahs.csv is out of order at {r['ayah']}")
        if ayah != counts[surah] + 1 or bisect_right(base["surah_starts"], position) != surah:
            raise PrintError(f"{key}: āyah {r['ayah']} is not the next āyah of its sūrah at {r['word']}")
        if ayah == 1 and position != firsts[surah - 1]:
            raise PrintError(f"{key}: sūrah {surah} does not start its first āyah where the base does")
        if r["proof"] == UNPROVED:
            raise PrintError(f"{key}: āyah start {r['ayah']} is unproved")
        counts[surah] += 1
        proof[r["proof"]] += 1
        starts.append(position)
    if len(counts) != len(firsts):
        raise PrintError(f"{key}: {len(firsts) - len(counts)} sūrahs have no āyah")
    surahs, first = [], 0
    for s in base["surahs"]:
        surahs.append({"number": s["number"], "ayah_count": counts[s["number"]], "first_ayah": first})
        first += counts[s["number"]]
    return starts, surahs, proof


def differences(doc: dict, base: dict) -> dict:
    """What the print does differently from the base muṣḥaf, layer by layer.

    A layer the print does not have is not compared: its entries are empty.
    """
    refs, n = word_keys(base), len(base["words"])
    present = doc["layers"]["present"]

    def units(starts):
        return [bisect_right(starts, i) for i in range(n)]

    out = {"refs": refs, "pages": [], "page_starts_shared": 0, "lines_shared": 0,
           "lines_only_print": [], "lines_only_base": [], "waqf": [], "waqf_shared": 0,
           "ayahs_shared": 0, "ayahs_only_print": [], "ayahs_only_base": []}
    if "ayahs" in present:
        ours, theirs = set(doc["ayah_starts"]), set(base["ayah_starts"])
        out.update(ayahs_shared=len(ours & theirs), ayahs_only_print=sorted(ours - theirs),
                   ayahs_only_base=sorted(theirs - ours))
    if "pages" in present:
        out.update(
            pages=[(i, a, b) for i, (a, b) in enumerate(zip(units(base["page_starts"]), units(doc["page_starts"])))
                   if a != b],
            page_starts_shared=len(set(doc["page_starts"]) & set(base["page_starts"])))
    if "lines" in present:
        ours, theirs = set(doc["line_starts"]), set(base["line_starts"])
        out.update(
            lines_shared=len(ours & theirs),
            lines_only_print=sorted(ours - theirs), lines_only_base=sorted(theirs - ours))
    if "waqf" in present:
        def signs(d):
            found: dict[int, str] = {}
            for p, t in d["marks"]:
                m = d["mark_types"][t]
                if m["kind"] == "waqf" and m["sign"] in WAQF:
                    found[p] = found.get(p, "") + m["sign"]
            return found

        held = {x["position"] for x in doc["unproved"]["waqf"]}
        a, b = signs(base), signs(doc)
        out.update(waqf=[(i, a.get(i, ""), b.get(i, "")) for i in sorted(set(a) | set(b))
                         if a.get(i) != b.get(i) and i not in held],
                   waqf_shared=sum(a.get(i) == s for i, s in b.items()))
    return out


def ayah_keys(doc: dict) -> dict[int, str]:
    """``surah:ayah`` in the print's own count, for each position an āyah of it starts at."""
    out = {}
    for s in doc["surahs"]:
        for k in range(s["ayah_count"]):
            out[doc["ayah_starts"][s["first_ayah"] + k]] = f"{s['number']}:{k + 1}"
    return out


def write_differences(doc: dict, base: dict, info: dict) -> dict:
    """``data/reports/<key>-differences.{md,csv}``."""
    d, key = differences(doc, base), doc["edition"]["key"]
    present, name = doc["layers"]["present"], base["mushaf"]["name_en"]
    words, refs = base["words"], d["refs"]
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    # word_key is surah:ayah:word in the base's āyah count, in every row.
    w.writerow(["layer", "position", "word_key", "word", "base", "print"])
    for i in d["ayahs_only_base"]:
        w.writerow(["ayah_start", i, refs[i], words[i], "start", ""])
    for i in d["ayahs_only_print"]:
        w.writerow(["ayah_start", i, refs[i], words[i], "", "start"])
    for i, x, y in d["pages"]:
        w.writerow(["page", i, refs[i], words[i], x, y])
    for i in d["lines_only_base"]:
        w.writerow(["line_start", i, refs[i], words[i], "start", ""])
    for i in d["lines_only_print"]:
        w.writerow(["line_start", i, refs[i], words[i], "", "start"])
    for i, x, y in d["waqf"]:
        w.writerow(["waqf", i, refs[i], words[i], x, y])
    (REPORTS / f"{key}-differences.csv").write_text(buf.getvalue(), encoding="utf-8")

    proof = doc["layers"]["proof"]
    out = [f"# {doc['edition']['name_en']} against the current {name}",
           "",
           f"Generated by `pipeline/build.py` from `data/print/{key}.json` and "
           f"`{doc['base']['file']}`. Every row is in `{key}-differences.csv`.",
           "",
           "| | same | different |", "|---|---|---|",
           f"| words and their order | {len(words):,} | 0 (not a finding: the layers point at the same list) |"]
    if "ayahs" in present:
        out += [f"| āyah starts | {d['ayahs_shared']:,} of {len(doc['ayah_starts']):,} in the print | "
                f"{len(d['ayahs_only_print']):,} only in the print, {len(d['ayahs_only_base']):,} only in "
                f"the current {name} |"]
    if "pages" in present:
        out += [f"| word on the same page | {len(words) - len(d['pages']):,} | {len(d['pages']):,} |",
                f"| page starts | {d['page_starts_shared']:,} of {len(doc['page_starts']):,} | "
                f"{len(doc['page_starts']) - d['page_starts_shared']:,} |"]
    if "lines" in present:
        total = len(doc["line_starts"])
        out += [f"| line starts | {d['lines_shared']:,} of {total:,} | {len(d['lines_only_print']):,} |"]
    if "waqf" in present:
        out += [f"| waqf signs | {d['waqf_shared']:,} of {len(doc['marks']):,} in the print | {len(d['waqf']):,} words |"]
    absent = [layer for layer in ("ayahs", "pages", "lines", "waqf") if layer not in present]
    if absent:
        out += ["", f"Not read from this print, and so not compared: {', '.join(absent)}. "
                    "An absent layer is unknown. It is not the base's."]
    if "ayahs" in present:
        theirs = {base["ayah_starts"][s["first_ayah"] + k]: f"{s['number']}:{k + 1}"
                  for s in base["surahs"] for k in range(s["ayah_count"])}
        ours = ayah_keys(doc)
        out += ["", "## Āyāt", "",
                f"The print has {len(doc['ayah_starts']):,} āyāt and the current {name} "
                f"{len(base['ayah_starts']):,}. An āyah is named in the count of the edition that starts it.", "",
                "| word | | starts an āyah in | as |", "|---|---|---|---|"]
        out += [f"| {refs[i]} | {words[i]} | this print only | {ours[i]} |" if i in ours
                else f"| {refs[i]} | {words[i]} | the current {name} only | {theirs[i]} |"
                for i in sorted(d["ayahs_only_print"] + d["ayahs_only_base"])]
        moved = [(s["number"], b["ayah_count"], s["ayah_count"]) for s, b in zip(doc["surahs"], base["surahs"])
                 if s["ayah_count"] != b["ayah_count"]]
        if moved:
            out += ["", f"| sūrah | current {name} | this print |", "|---|---|---|"]
            out += [f"| {n} | {x} | {y} |" for n, x, y in moved]
    if "waqf" in present:
        kinds = Counter((x or "none", y or "none") for _, x, y in d["waqf"])
        out += ["", "## Waqf", "",
                "The signs the two print at the same word. «none» is no waqf sign. The saktah sīn "
                "is in neither count: it was not read from the print.", "",
                f"| current {name} | this print | words |", "|---|---|---|"]
        out += [f"| {x} | {y} | {c} |" for (x, y), c in sorted(kinds.items(), key=lambda z: (-z[1], z[0]))]
        out += ["", f"| word | | current {name} | this print |", "|---|---|---|---|"]
        out += [f"| {refs[i]} | {words[i]} | {x or 'none'} | {y or 'none'} |" for i, x, y in d["waqf"]]
    if "pages" in present:
        runs: list[list] = []
        for i, x, y in d["pages"]:
            if runs and runs[-1][1] == i - 1 and runs[-1][2:] == [x, y]:
                runs[-1][1] = i
            else:
                runs.append([i, i, x, y])
        out += ["", "## Words on another page", "", f"| words | count | current {name} | this print |",
                "|---|---|---|---|"]
        out += [f"| {refs[i]} to {refs[j]} | {j - i + 1} | {x} | {y} |" for i, j, x, y in runs]
    labels = {"ayahs": "Āyah starts", "lines": "Line starts", "waqf": "Waqf signs"}
    out += ["", "## How the print was read", "",
            " ".join(f"{labels[k]}: {', '.join(f'{v:,} {p}' for p, v in proof[k].items())}." for k in labels
                     if k in proof)
            + f" See `{info.get('doc', 'docs/print-' + key.rsplit('-', 1)[-1] + '.md')}`.", ""]
    (REPORTS / f"{key}-differences.md").write_text("\n".join(out), encoding="utf-8")
    return d


def write_prints(docs: dict[str, dict]) -> dict[str, dict]:
    """Write every printed edition that has evidence under ``sources/prints/``."""
    OUT.mkdir(parents=True, exist_ok=True)
    out = {}
    for folder in sorted(p for p in PRINTS.iterdir() if p.is_dir()):
        info = json.loads((folder / "print.json").read_text(encoding="utf-8"))
        base = docs[info["base"]["mushaf"]]
        doc = document(folder.name, base)
        if doc["edition"]["key"] != folder.name:
            raise PrintError(f"{folder.name}: print.json is for {doc['edition']['key']}")
        (OUT / f"{folder.name}.json").write_text(
            json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        write_differences(doc, base, info)
        out[folder.name] = doc
    return out


def summary(doc: dict) -> str:
    """One line for the build log: what this edition publishes."""
    parts = []
    if "ayahs" in doc["layers"]["present"]:
        parts.append(f"{len(doc['ayah_starts']):,} āyāt")
    if "pages" in doc["layers"]["present"]:
        parts.append(f"{len(doc['page_starts'])} pages")
    if "lines" in doc["layers"]["present"]:
        parts.append(f"{len(doc['line_starts']):,} lines")
    if "waqf" in doc["layers"]["present"]:
        parts.append(f"{len(doc['marks']):,} waqf signs, {len(doc['unproved']['waqf'])} unproved")
    if "provisional" in doc:
        parts.append("provisional")
    return ", ".join(parts)


#: The keys each layer publishes.  A document has a layer's keys if and only
#: if ``layers.present`` names the layer.
LAYER_KEYS = {"ayahs": ("ayah_starts", "surahs"), "pages": ("page_starts",), "lines": ("line_starts",),
              "waqf": ("marks", "mark_types")}


def check_prints(prints: dict[str, dict], docs: dict[str, dict]) -> list[dict]:
    """The layer documents fit their words, and their schema.

    The schema is compared by field name only (``check_schema_fields``), so the
    rules a validator would enforce from it are enforced here as well: which
    layers may be named, and that a document has a layer's keys if and only if
    it names the layer.
    """
    from .validate import check_schema_fields
    problems = list(check_schema_fields(prints, SCHEMA))

    def finding(check, key, detail):
        problems.append({"check": check, "riwayah": key, "detail": detail})

    for key, doc in prints.items():
        base = docs[doc["base"]["mushaf"]]
        n = len(base["words"])
        present = doc["layers"]["present"]
        if not present or len(set(present)) != len(present) or not set(present) <= set(LAYER_KEYS):
            finding("print_layers", key, f"layers.present is {present}: one or more of {sorted(LAYER_KEYS)}, each once")
        if ("pages" in present) != ("lines" in present):
            finding("print_layers", key, "pages and lines are read together: a document has both or neither")
        wrong = False
        for layer, keys in LAYER_KEYS.items():
            for k in keys:
                if (k in doc) != (layer in present) or (k in doc and not doc[k] and layer != "waqf"):
                    finding("print_layers", key, f"{layer}: {k} and layers.present disagree, or {k} is empty")
                    wrong = True
        if ("waqf" in doc["unproved"]) != ("waqf" in present) or \
                ("waqf_by_sign" in doc["layers"]) != ("waqf" in present):
            finding("print_layers", key, "waqf: unproved.waqf and layers.waqf_by_sign go with the waqf layer")
        if doc["base"]["words_sha256"] != words_sha256(base["words"]):
            finding("print_words", key, "words_sha256 does not match")
        if wrong:
            continue
        for layer in ("ayah_starts", "page_starts", "line_starts"):
            s = doc.get(layer)
            if s is None:
                continue
            if s != sorted(set(s)) or s[0] < 0 or s[-1] >= n:
                finding("print_positions", key, f"{layer} is not increasing, or is out of range")
            elif layer != "ayah_starts" and s[0] != 0:
                finding("print_positions", key, f"{layer} does not start at the first word")
        if "lines" in present and "pages" in present and not set(doc["page_starts"]) <= set(doc["line_starts"]):
            finding("print_pages", key, "a page does not start a line")
        if "ayahs" in present:
            counts = [s["ayah_count"] for s in doc["surahs"]]
            firsts = [s["first_ayah"] for s in doc["surahs"]]
            if sum(counts) != len(doc["ayah_starts"]) or firsts != [sum(counts[:i]) for i in range(len(counts))]:
                finding("print_ayahs", key, "surahs does not add up to ayah_starts")
            elif [doc["ayah_starts"][f] for f in firsts] != [
                    base["ayah_starts"][s["first_ayah"]] for s in base["surahs"]]:
                finding("print_ayahs", key, "a sūrah does not start its first āyah where the base does")
        for p, t in doc.get("marks", []):
            if not (0 <= p < n and 0 <= t < len(doc["mark_types"])):
                finding("print_marks", key, f"mark [{p}, {t}] out of range")
                break
    return problems
