#!/usr/bin/env python3
"""Check every line of the Shāṭibiyyah or the Durrah that a ruling cites against sources/mutun/.

    python3 pipeline/tools/check_matn_citations.py

A citation is a verse number («البيت 291») with, usually, a quotation. The quotation, without its vowels, must be
in the verse it is given for. Exits 1 if one is not.
"""
import json
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / "sources"
POEMS = {"shatibiyyah": r"الشاطبية|حرز الأماني|Shāṭibiyya", "durrah": r"الدر[ةه]|Durra"}
WEST = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


SPLIT = r"\.\.\.|…|/"


def bare(text):
    text = re.sub(r"[\u0640\u064b-\u065f\u0670]", "", text)
    text = re.sub("[أإآٱ]", "ا", text).replace("ى", "ي").replace("ة", "ه")
    text = re.sub("[ءؤئ]", "", text)      # editions seat the hamzah differently (ورؤياي, ورءياي)
    return re.sub(r"[^\u0621-\u064a]", "", text)


def load():
    out = {}
    for key in POEMS:
        verses = json.loads((SRC / "mutun" / f"{key}.json").read_text(encoding="utf-8"))["verses"]
        out[key] = {v["n"]: bare(v["sadr"] + v["ajuz"]) for v in verses}
    return out


def strings(node, path=""):
    if isinstance(node, dict):
        here = node.get("id") or node.get("ref") or path
        for value in node.values():
            yield from strings(value, here)
    elif isinstance(node, list):
        for value in node:
            yield from strings(value, path)
    elif isinstance(node, str):
        yield path, node


def check(text, poems):
    """(poem, verse numbers, quotation, verdict, verses that do have it) for each citation in a string."""
    named = [(m.start(), key) for key, name in POEMS.items() for m in re.finditer(name, text)]
    text = text.translate(WEST)
    cites = list(re.finditer(r"(?:البيت(?:ان|ين)?|الأبيات|بيت|verses?|line)\s*(\d+)(?:\s*(?:[-–،,]|و)\s*(\d+))?", text))
    for i, cite in enumerate(cites):
        before = [key for at, key in sorted(named) if at < cite.start()]
        if not before:
            continue
        key, first = before[-1], int(cite.group(1))
        last = int(cite.group(2)) if cite.group(2) and first < int(cite.group(2)) <= first + 12 else first
        until = cites[i + 1].start() if i + 1 < len(cites) else len(text)
        quote = re.search("«([^»]+)»", text[cite.end():until])
        numbers = range(first, last + 1)
        if any(n not in poems[key] for n in numbers):
            yield key, (first, last), quote and quote.group(1), "no such verse", []
            continue
        if not quote:
            yield key, (first, last), None, "no quotation", []
            continue
        verse = "".join(poems[key][n] for n in numbers)
        parts = [bare(x) for x in re.split(SPLIT, quote.group(1)) if bare(x)]
        good = all(x in verse for x in parts)
        found = [] if good else [n for n, v in poems[key].items() if all(x in v for x in parts)]
        yield key, (first, last), quote.group(1), "ok" if good else "not in the verse", found


def unnumbered(text, poems):
    """Quotations of a poem given without a verse number: (poem, quotation, the verses that have it)."""
    if re.search(r"(?:البيت(?:ان|ين)?|الأبيات|بيت|verses?|line)\s*[0-9٠-٩]", text) or re.search("الوافي|شرح|إبراز|الإيضاح", text):
        return
    for key, name in POEMS.items():
        if re.search(name, text):
            for quote in re.findall("«([^»]+)»", text):
                if len(quote.split()) < 3:      # a word being discussed, not a line of verse
                    continue
                parts = [bare(x) for x in re.split(SPLIT, quote) if bare(x)]
                yield key, quote, [n for n, v in poems[key].items() if parts and all(x in v for x in parts)]


def main():
    poems, tally, bad, loose = load(), {}, [], {}
    for name in ("scan-audit/open-cases.json", "islamweb/corrections.json"):
        for where, text in strings(json.loads((SRC / name).read_text(encoding="utf-8"))):
            for key, verses, quote, verdict, found in check(text, poems):
                tally[key, verdict] = tally.get((key, verdict), 0) + 1
                if verdict in ("not in the verse", "no such verse"):
                    bad.append(f"  {name} {where}: {key} {verses[0]}-{verses[1]} «{quote}» {verdict}; found in {found}")
            for key, quote, found in unnumbered(text, poems):
                verdict = "quoted without a number, found" if found else "quoted without a number, not found"
                tally[key, verdict] = tally.get((key, verdict), 0) + 1
                loose.setdefault((key, quote, tuple(found)), []).append(where)
    for (key, verdict), n in sorted(tally.items()):
        print(f"{key}: {verdict}: {n}")
    print("\n".join(bad))
    for (key, quote, found), where in loose.items():
        print(f"  without a number: {key} «{quote}» is in {list(found)} ({len(where)}: {where[0]})")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
