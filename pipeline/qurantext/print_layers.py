"""Layers of another printed edition over the words of a muṣḥaf already published.

``data/print/<key>.json`` holds where one printed edition breaks its pages and
lines and which waqf signs it prints, as positions into the ``words`` of a
muṣḥaf file.  It holds no words.  The word list is pinned by count and SHA-256:
if it ever changes, the build fails until the evidence is held against the new
list.

The evidence is ``sources/prints/<key>/``: ``print.json`` says which scans were
read (scans of a print, or the publisher's vector pages of it), how, and what was
used as a starting point; ``lines.csv`` and
``waqf.csv`` give every line start and every sign with the way it was proved.
A row whose ``proof`` is ``unproved`` is not published.  It is listed in
the document under ``unproved``.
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
#: Pages of a print whose ``print.json`` does not state ``page_count``.
PAGES = 604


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
        ayah = a - doc["surahs"][surah - 1]["first_ayah"] + 1
        out.append(f"{surah}:{ayah}:{position - starts[a] + 1}")
    return out


def _rows(raw: bytes) -> list[dict]:
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8"))))


def document(key: str, base: dict) -> dict:
    """The layer document of one printed edition over ``base``."""
    folder = PRINTS / key
    raw = {n: (folder / n).read_bytes() for n in ("print.json", "lines.csv", "waqf.csv")}
    info = json.loads(raw["print.json"])
    # Files that are evidence for a report and not for a layer are pinned too.
    raw.update({n: (folder / n).read_bytes() for n in info.get("more_evidence", [])})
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

    lines = _rows(raw["lines.csv"])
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
    if line_starts[0] != 0 or len(page_starts) != info.get("page_count", PAGES):
        raise PrintError(f"{key}: {len(page_starts)} pages from position {line_starts[0]}")

    marks, unproved_waqf, waqf_proof, by_sign = [], [], Counter(), Counter()
    types: list[dict] = []
    for r in _rows(raw["waqf.csv"]):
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

    return {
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
            "present": ["pages", "lines", "waqf"],
            "absent": info["absent"],
            "proof_vocabulary": info["proof_vocabulary"],
            "proof": {"lines": dict(sorted(proof.items())), "waqf": dict(sorted(waqf_proof.items()))},
            "waqf_by_sign": dict(sorted(by_sign.items())),
        },
        "page_starts": page_starts,
        "line_starts": line_starts,
        "marks": marks,
        "mark_types": types,
        "unproved": {"waqf": unproved_waqf},
    }


def differences(doc: dict, base: dict) -> dict:
    """What the print does differently from the base muṣḥaf, layer by layer."""
    refs, n = word_keys(base), len(base["words"])

    def units(starts):
        return [bisect_right(starts, i) for i in range(n)]

    pages = [(i, a, b) for i, (a, b) in enumerate(zip(units(base["page_starts"]), units(doc["page_starts"])))
             if a != b]
    ours, theirs = set(doc["line_starts"]), set(base["line_starts"])

    def signs(d):
        out: dict[int, str] = {}
        for p, t in d["marks"]:
            m = d["mark_types"][t]
            if m["kind"] == "waqf" and m["sign"] in WAQF:
                out[p] = out.get(p, "") + m["sign"]
        return out

    held = {x["position"] for x in doc["unproved"]["waqf"]}
    a, b = signs(base), signs(doc)
    waqf = [(i, a.get(i, ""), b.get(i, "")) for i in sorted(set(a) | set(b))
            if a.get(i) != b.get(i) and i not in held]
    return {"refs": refs, "pages": pages,
            "page_starts_shared": len(set(doc["page_starts"]) & set(base["page_starts"])),
            "lines_shared": len(ours & theirs),
            "lines_only_print": sorted(ours - theirs), "lines_only_base": sorted(theirs - ours),
            "waqf": waqf, "waqf_shared": sum(a.get(i) == s for i, s in b.items())}


def write_differences(doc: dict, base: dict) -> dict:
    """``data/reports/<key>-differences.{md,csv}``."""
    d, key = differences(doc, base), doc["edition"]["key"]
    words, refs = base["words"], d["refs"]
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["layer", "position", "word_key", "word", "base", "print"])
    for i, x, y in d["pages"]:
        w.writerow(["page", i, refs[i], words[i], x, y])
    for i in d["lines_only_base"]:
        w.writerow(["line_start", i, refs[i], words[i], "start", ""])
    for i in d["lines_only_print"]:
        w.writerow(["line_start", i, refs[i], words[i], "", "start"])
    for i, x, y in d["waqf"]:
        w.writerow(["waqf", i, refs[i], words[i], x, y])
    (REPORTS / f"{key}-differences.csv").write_text(buf.getvalue(), encoding="utf-8")

    kinds = Counter((x or "none", y or "none") for _, x, y in d["waqf"])
    runs: list[list] = []
    for i, x, y in d["pages"]:
        if runs and runs[-1][1] == i - 1 and runs[-1][2:] == [x, y]:
            runs[-1][1] = i
        else:
            runs.append([i, i, x, y])
    total, proof = len(doc["line_starts"]), doc["layers"]["proof"]
    info = json.loads((PRINTS / key / "print.json").read_text(encoding="utf-8"))
    saktah = info.get("report_saktah",
                      "The saktah sīn is in neither count: it was not read from the print.")
    out = [f"# {doc['edition']['name_en']} against the current Ḥafṣ",
           "",
           f"Generated by `pipeline/build.py` from `data/print/{key}.json` and "
           f"`{doc['base']['file']}`. Every row is in `{key}-differences.csv`.",
           "",
           "| | same | different |", "|---|---|---|",
           f"| words and their order | {len(words):,} | 0 (not a finding: the layers point at the same list) |",
           f"| word on the same page | {len(words) - len(d['pages']):,} | {len(d['pages']):,} |",
           f"| page starts | {d['page_starts_shared']:,} of {len(doc['page_starts']):,} | "
           f"{len(doc['page_starts']) - d['page_starts_shared']:,} |",
           f"| line starts | {d['lines_shared']:,} of {total:,} | {len(d['lines_only_print']):,} |",
           f"| waqf signs | {d['waqf_shared']:,} of {len(doc['marks']):,} in the print | {len(d['waqf']):,} words |",
           "", "## Waqf", "",
           f"The signs the two print at the same word. «none» is no waqf sign. {saktah}", "",
           "| current Ḥafṣ | this print | words |", "|---|---|---|"]
    out += [f"| {x} | {y} | {c} |" for (x, y), c in sorted(kinds.items(), key=lambda z: (-z[1], z[0]))]
    out += ["", "| word | | current Ḥafṣ | this print |", "|---|---|---|---|"]
    out += [f"| {refs[i]} | {words[i]} | {x or 'none'} | {y or 'none'} |" for i, x, y in d["waqf"]]
    out += ["", "## Words on another page", "", "| words | count | current Ḥafṣ | this print |", "|---|---|---|---|"]
    out += [f"| {refs[i]} to {refs[j]} | {j - i + 1} | {x} | {y} |" for i, j, x, y in runs]
    out += ["", "## How the print was read", "",
            f"Line starts: {', '.join(f'{v:,} {k}' for k, v in proof['lines'].items())}. "
            f"Waqf signs: {', '.join(f'{v:,} {k}' for k, v in proof['waqf'].items())}. "
            f"See `docs/print-{key.rsplit('-', 1)[-1]}.md`.", ""]
    (REPORTS / f"{key}-differences.md").write_text("\n".join(out), encoding="utf-8")
    return d


def _word_places(key: str, doc: dict) -> list[tuple[int, int]]:
    """``(page, row)`` of every word of a published layer."""
    rows = [(int(r["page"]), int(r["line"])) for r in _rows((PRINTS / key / "lines.csv").read_bytes())]
    return [rows[bisect_right(doc["line_starts"], i) - 1] for i in range(doc["base"]["word_count"])]


def heading_rows(places: list[tuple[int, int]], surah_starts: list[int]) -> dict:
    """``(kind, surah) -> (page, row)`` of every sūrah name and basmalah row.

    They are not words, so they are the rows left free before a sūrah's first
    line: the basmalah (not for sūrahs 1 and 9) and above it the name.
    """
    taken = set(places)

    def before(page, row):
        place = (page, row - 1) if row > 1 else (page - 1, 15)
        if place in taken or place[0] < 1:
            raise PrintError(f"no free row before page {page} line {row}")
        return place

    out = {}
    for surah, position in enumerate(surah_starts, 1):
        place = places[position]
        for kind in (("surah_name",) if surah in (1, 9) else ("basmalah", "surah_name")):
            place = out[(kind, surah)] = before(*place)
    return out


def compare_prints(a: str, b: str, docs: dict[str, dict], base: dict, marks: tuple[str, str]) -> list[list]:
    """Every difference of layout between two printed editions over the same words."""
    refs, words = word_keys(base), base["words"]
    one, two = docs[a], docs[b]
    pa, pb = _word_places(a, one), _word_places(b, two)
    out = []

    def row(layer, ref, word, x, y):
        out.append([layer, ref, word, x, y])

    def at(place):
        return f"page {place[0]} line {place[1]}"

    for i, (x, y) in enumerate(zip(pa, pb)):
        if x != y:
            row("word_on_another_page" if x[0] != y[0] else "word_on_another_line", refs[i], words[i], at(x), at(y))
    for layer, name in (("page_starts", "page_start"), ("line_starts", "line_start")):
        x, y = set(one[layer]), set(two[layer])
        for i in sorted(x ^ y):
            row(name, refs[i], words[i], "start" if i in x else "", "start" if i in y else "")
    ha, hb = heading_rows(pa, base["surah_starts"]), heading_rows(pb, base["surah_starts"])
    for k in sorted(ha, key=lambda k: (k[1], k[0] != "surah_name")):
        if ha[k] != hb[k]:
            row(f"{k[0]}_row", f"surah {k[1]}", "", at(ha[k]), at(hb[k]))

    def signs(doc):
        out: dict[int, str] = {}
        for p, t in doc["marks"]:
            out[p] = out.get(p, "") + doc["mark_types"][t]["sign"]
        return out

    x, y = signs(one), signs(two)
    for i in sorted(set(x) | set(y)):
        if x.get(i) != y.get(i):
            row("waqf", refs[i], words[i], x.get(i, ""), y.get(i, ""))

    def table(key, name):
        got = {}
        for r in _rows((PRINTS / key / name).read_bytes()):
            k = (r["kind"], r["name"])
            if k in got:
                raise PrintError(f"{name}: {k} twice")
            got[k] = r
        return got

    x, y = table(a, marks[0]), table(a, marks[1])
    at = {r: i for i, r in enumerate(refs)}

    def said(r, other, places):
        if r is None:
            # A table lists a numeral only where it left its last word's row.
            if other["kind"] != "ayah_numeral":
                return ""
            page, line = places[at[other["after_word"]]]
            return f"page {page} line {line}, after {other['after_word']}"
        return f"page {r['page']} line {r['line']}, " + (
            f"over {r['over']}" if r["over"] else f"after {r['after_word']}")

    for k in sorted(set(x) | set(y), key=lambda k: (k[0], [int(n) for n in k[1].split(":")])):
        one_said, two_said = said(x.get(k), y.get(k), pa), said(y.get(k), x.get(k), pb)
        if one_said != two_said or k[0] == "ayah_numeral":
            row(k[0], k[1], "", one_said, two_said)
    return out


def write_comparison(a: str, b: str, docs: dict[str, dict], base: dict, info: dict) -> None:
    """``data/reports/<a>-vs-<b>.{csv,md}``."""
    rows = compare_prints(a, b, docs, base, (info["marks"], info["other_marks"]))
    ya, yb = a.rsplit("-", 1)[-1], b.rsplit("-", 1)[-1]
    stem = f"{a}-vs-{yb}"
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["difference", "word_key", "word", f"in_{ya}", f"in_{yb}"])
    w.writerows(rows)
    (REPORTS / f"{stem}.csv").write_text(buf.getvalue(), encoding="utf-8")

    n = Counter(r[0] for r in rows)
    one, two = docs[a], docs[b]
    out = [f"# The layout of the {ya} muṣḥaf against the {yb}",
           "",
           f"Generated by `pipeline/build.py` from `data/print/{a}.json`, `data/print/{b}.json` and the "
           f"evidence of both. Both point at the words of `{one['base']['file']}`, so the words and their "
           f"order are the same list. Every difference is one row of `{stem}.csv`.",
           "", "| difference | count |", "|---|---|",
           f"| words on another page | {n['word_on_another_page']:,} |",
           f"| words on the same page number, on another line | {n['word_on_another_line']:,} |",
           f"| page starts of the {ya} that the {yb} does not have | "
           f"{len(set(one['page_starts']) - set(two['page_starts'])):,} |",
           f"| line starts of the {ya} that the {yb} does not have | "
           f"{len(set(one['line_starts']) - set(two['line_starts'])):,} of {len(one['line_starts']):,} |",
           f"| sūrah name rows that moved | {n['surah_name_row']:,} of 114 |",
           f"| basmalah rows that moved | {n['basmalah_row']:,} of 112 |",
           f"| words with another waqf sign | {n['waqf']:,} |",
           f"| saktah at another place | {n['saktah']:,} |",
           f"| sajdah signs at another place | {n['sajdah_sign']:,} |",
           f"| sajdah lines at another place or over other words | {n['sajdah_line']:,} |",
           f"| division signs (۞) at another place | {n['division']:,} |",
           f"| āyah numerals that one edition sets on the row after their last word | {n['ayah_numeral']:,} |",
           "",
           "A sign is at another place when its page, its line or the word it follows differs.",
           "", "## Waqf", "", f"| {ya} | {yb} | words |", "|---|---|---|"]
    kinds = Counter((r[3] or "none", r[4] or "none") for r in rows if r[0] == "waqf")
    out += [f"| {x} | {y} | {c} |" for (x, y), c in sorted(kinds.items(), key=lambda z: (-z[1], z[0]))]
    out += ["", "## Saktah, sajdah and division signs", "", f"| sign | name | {ya} | {yb} |", "|---|---|---|---|"]
    out += [f"| {r[0].replace('_', ' ')} | {r[1]} | {r[3]} | {r[4]} |" for r in rows
            if r[0] in ("saktah", "sajdah_sign", "sajdah_line", "division")]
    wrapped = [r for r in rows if r[0] == "ayah_numeral"]
    out += ["", "## Āyah numerals", "",
            f"In the {yb} an āyah numeral can open a line, after its last word ended the line before; "
            f"the {ya} does not do so. The places where the two differ in this are the rows "
            f"`ayah_numeral` of `{stem}.csv` ({len(wrapped):,})."]
    out += ["", "## Sūrah name and basmalah rows", "", f"| row | sūrah | {ya} | {yb} |", "|---|---|---|---|"]
    out += [f"| {r[0][:-4].replace('_', ' ')} | {r[1][6:]} | {r[3]} | {r[4]} |" for r in rows
            if r[0] in ("surah_name_row", "basmalah_row")]
    moved = [r for r in rows if r[0] == "word_on_another_page"]
    at = {k: i for i, k in enumerate(word_keys(base))}
    runs: list[list] = []
    for r in moved:
        i, x, y = at[r[1]], r[3].split()[1], r[4].split()[1]
        if runs and runs[-1][1] == i - 1 and runs[-1][2:] == [x, y]:
            runs[-1][1] = i
        else:
            runs.append([i, i, x, y])
    refs = word_keys(base)
    out += ["", "## Words on another page", "", f"| words | count | {ya} page | {yb} page |", "|---|---|---|---|"]
    out += [f"| {refs[i]} to {refs[j]} | {j - i + 1} | {x} | {y} |" for i, j, x, y in runs]
    out += ["", f"The {yb} signs beside the waqf signs are read from its drawings in quran-svg-elements, "
            f"not from its scans. See `docs/print-{ya}.md`.", ""]
    (REPORTS / f"{stem}.md").write_text("\n".join(out), encoding="utf-8")


def write_prints(docs: dict[str, dict]) -> dict[str, dict]:
    """Write every printed edition that has evidence under ``sources/prints/``."""
    OUT.mkdir(parents=True, exist_ok=True)
    out = {}
    for folder in sorted(p for p in PRINTS.iterdir() if p.is_dir()):
        base = docs[json.loads((folder / "print.json").read_text(encoding="utf-8"))["base"]["mushaf"]]
        doc = document(folder.name, base)
        if doc["edition"]["key"] != folder.name:
            raise PrintError(f"{folder.name}: print.json is for {doc['edition']['key']}")
        (OUT / f"{folder.name}.json").write_text(
            json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        write_differences(doc, base)
        out[folder.name] = doc
    for key, doc in out.items():
        info = json.loads((PRINTS / key / "print.json").read_text(encoding="utf-8")).get("compare")
        if info:
            write_comparison(key, info["with"], out, docs[doc["base"]["mushaf"]], info)
    return out


def check_prints(prints: dict[str, dict], docs: dict[str, dict]) -> list[dict]:
    """The layer documents fit their words, and their schema."""
    from .validate import check_schema_fields
    problems = list(check_schema_fields(prints, SCHEMA))
    for key, doc in prints.items():
        base = docs[doc["base"]["mushaf"]]
        n = len(base["words"])
        for layer in ("page_starts", "line_starts"):
            s = doc[layer]
            if s != sorted(set(s)) or s[0] != 0 or s[-1] >= n:
                problems.append({"check": "print_positions", "riwayah": key, "detail": f"{layer} is not increasing"})
        if not set(doc["page_starts"]) <= set(doc["line_starts"]):
            problems.append({"check": "print_pages", "riwayah": key, "detail": "a page does not start a line"})
        for p, t in doc["marks"]:
            if not (0 <= p < n and 0 <= t < len(doc["mark_types"])):
                problems.append({"check": "print_marks", "riwayah": key, "detail": f"mark [{p}, {t}] out of range"})
                break
        if doc["base"]["words_sha256"] != words_sha256(base["words"]):
            problems.append({"check": "print_words", "riwayah": key, "detail": "words_sha256 does not match"})
    return problems
