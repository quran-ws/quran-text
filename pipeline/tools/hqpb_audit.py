#!/usr/bin/env python3
"""Audit the decoded (tier-2) muṣḥafs for words the decoder may have read wrong.

    python3 pipeline/tools/hqpb_audit.py            # every tier-2 file in data/mushaf
    python3 pipeline/tools/hqpb_audit.py qunbul ... # some of them
    python3 pipeline/tools/hqpb_audit.py --strict   # exit 1 if anything is unaccounted for

Reads what the build published (``data/mushaf/*.json``) and writes
``sources/islamweb/decoder/audit.json``.  It never changes a text: it lists
words to look at on the page.  Run it after ``pipeline/build.py``.

**What it tests.**  Nothing here knows what a riwāyah reads.  Each test sets
the decoded word against something the sources themselves supply:

``uncoloured``
    The documents colour what differs from Ḥafṣ.  So a word with no colour on
    it should be the Ḥafṣ word, and one that is not is either a glyph read
    wrong, a slip of the typist's, or a difference the documents leave
    uncoloured.  This test reaches every decoded file.

``release``
    A document of a riwāyah that KFGQPC also publishes (``<rāwī>-islamweb``)
    should be the release's word once the two hands' conventions are set
    aside (``hqpb_calibrate.CONVENTIONS``, and ``RELEASE_HANDS`` here for what
    one release writes its own way).  This is the calibration residual, taken
    from the published files.

``signs``
    A word carrying a sequence of signs no word can carry: two vowels on a
    letter, a vowel on a sukūn, a word opening with a mark, an unread glyph.

**How to read the result.**  Every flagged word is reduced to *what differs*
(``آ→ا``, ``ۭ→ۢ``), and the report is by that pattern, with the files and the
count.  One wrong table entry produces one pattern, in every file that uses
the glyph, so a pattern with many words in many files is a glyph to look at
once, not many words to look at.  A pattern that has been looked at is entered
in ``sources/islamweb/decoder/audit-accepted.json`` with what was found on the
page; the report then separates what is accounted for from what is new.  A
word that differs in two places has a two-part pattern (``آ→ا | َ→∅``), and is
accounted for when each part is.  An entry may carry ``at_most``: the number
of words it was accepted for, above which the pattern is open again — for
the patterns one wrong glyph would also produce (a vowel that is not there).
An entry with ``"checked": "stream"`` was not read on the page: its words were
traced in the glyph stream and are typed with the ordinary letter and sign
glyphs, each read the same way in thousands of other words, so the difference
is the typist's.  The report counts the two kinds apart.
"""
from __future__ import annotations

import bisect
import difflib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))
sys.path.insert(0, str(ROOT / "pipeline" / "tools"))

import hqpb_calibrate as C                      # noqa: E402
from qurantext.mushaf import numbers_of         # noqa: E402

MUSHAF = Path(__import__("os").environ.get("HQPB_AUDIT_DIR", ROOT / "data" / "mushaf"))
DECODER = ROOT / "sources" / "islamweb" / "decoder"
ACCEPTED = DECODER / "audit-accepted.json"
OUT = DECODER / "audit.json"

_V = "ً-ࣰِ-ࣲ"
IMPOSSIBLE = re.compile(
    f"[َ-ِ]ّ?[{_V}]|[{_V}]ّ?[َ-ِ]|[ْۡ][{_V}ّ]|[{_V}][ْۡ]"
    "|^[ً-ٰٟۖ-ۭ࣊-ࣿ]|�")


#: What one release writes its own way, beyond ``hqpb_calibrate.CONVENTIONS``: applied to the
#: release's word only, before the two are compared.  ``None`` means every release.
RELEASE_HANDS = [
    (None, "tanwin-before-alef",
     "Fatḥah and iqlāb mīm on the letter before a final alef: the Warsh and Qālūn releases write them after the "
     "alef (أَبَداَۢ), the documents before it (أَبَدَۢا).",
     lambda w: re.sub("\u0627(\u064e\u06e2)", "\\1\u0627", w)),
    ("duri", "open-tanwin",
     "The Dūrī release (2010 font) writes the open fatḥatān U+0657 and the open ḍammatān U+065E; the other "
     "releases and the documents' notation have them the other way round.",
     lambda w: w.translate({0x0657: 0x065E, 0x065E: 0x0657})),
    (None, "wasl-vowel",
     "A waṣl alef written as a plain alef with the vowel the reading begins with: the Dūrī release with a cue "
     "(اَ۬لَّذِينَ, اُ۪هۡدِنَا, اِ۟قۡتُلُوٓاْ), the Dūrī and Sūsī releases without one after a prefix (وَاَلَّذِينَ, فَاَتَّقُواْ), "
     "the Qālūn and Warsh releases at the head of a word (اَذْكُرُواْ); the documents write ٱ.",
     lambda w: re.sub("\u0627[\u064e\u064f\u0650][\u06ec\u06ea\u06df]?(?!\u06e2)", "\u0671", w)),
    ("duri", "imalah-sign",
     "The Dūrī release marks imālah with U+06ED under the letter; the documents draw a dot, written U+065C.",
     lambda w: w.replace("\u06ed", "\u065c")),
    (None, "attached-sign-alef",
     "An alef that stands for an eased or dropped hamzah and carries its vowel.  The 2022 releases write one of "
     "the Arabic Extended-B alefs: with the vowel attached (U+0870, U+0873, U+0874: ࡰلِيمٌ for اَلِيمٌ), or with a round dot "
     "attached and the vowel after it (U+0876–U+0879: ࡶَلَا for اَ۬لَا).  The documents write an alef, the vowel "
     "and the dot.  The vowel is kept, so that a document that lacks it is seen.  The same letters followed by "
     "a cue (U+06EC, U+065C, U+0888) are the release's waṣl alef and are left to the waṣl rule.",
     lambda w: _attached(w)),
    (None, "small-yeh",
     "The small yāʾ of ٱلنَّبِيِّـۧنَ: the Warsh and Qālūn releases write U+06D1, a letter; the documents draw the "
     "small sign U+06E7 on the stroke.",
     lambda w: w.replace("\u06d1", "\u06e7")),
    (None, "iqlab-under-kasrah",
     "The small mīm of iqlāb with a kasrah (مِنۢ / كَافِرِۭ): the releases write U+06E2 after the kasrah, the "
     "documents draw the mīm low, written U+06ED.",
     lambda w: w.replace("\u0650\u06e2", "\u0650\u06ed")),
]


#: the three the Warsh and Qālūn releases write for the alef of naql; the «right» forms
#: (U+0871, U+0872, U+0875) are every release's waṣl alef
_ATTACHED_VOWEL = {"\u0870": "\u064e", "\u0873": "\u064f", "\u0874": "\u0650"}


def _attached(word: str) -> str:
    word = re.sub("[\u0870\u0873\u0874](?![\u06ec\u065c\u0888\u064e\u064f\u0650])",
                  lambda m: "\u0627" + _ATTACHED_VOWEL[m.group(0)], word)
    return re.sub("[\u0876-\u0882]([\u064e\u064f\u0650])", "\u0627\\1", word)


def release_hand(key: str, word: str) -> str:
    """A release's word with what that release writes its own way set in the documents' way."""
    for only, _name, _why, f in RELEASE_HANDS:
        if only in (None, key):
            word = f(word)
    return word


#: The dot the documents draw under an alef that stands for an eased hamzah (اِٜلَىٰ); the
#: releases have it inside the letter they write there (U+0879), so it is not compared.
_DOT_UNDER_ALEF = re.compile("(\u0627[\u064e\u064f\u0650]?)[\u065c\u06ea]")


def fold(word: str) -> str:
    """A word with the differences of hand taken out: what two texts are compared in."""
    # the documents' own alef of naql is written with the same Extended-B letters
    return C.conventions_folded(_DOT_UNDER_ALEF.sub("\\1", C.light(_attached(word))))


def pattern(a: str, b: str) -> str:
    """What differs between two folded words, as ``was→is`` joined by `` | ``."""
    ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
    return " | ".join(f"{a[i1:i2] or '∅'}→{b[j1:j2] or '∅'}" for t, i1, i2, j1, j2 in ops if t != "equal")


def by_number(doc: dict, hand: str | None = None) -> dict[int, tuple[int, str]]:
    """``shared word number -> (position, word)`` for the words that stand alone at a number."""
    runs = numbers_of(doc)
    return {runs[p][0]: (p, release_hand(hand, w) if hand else w)
            for p, w in enumerate(doc["words"]) if runs[p][0] == runs[p][1]}


def how_checked(test: str, pat: str, known: dict) -> str:
    """``page`` when every part of an accounted pattern was read on the page, else ``stream``."""
    parts = [pat] if (test, pat) in known else pat.split(" | ")
    return "stream" if any(known[test, p].get("checked") == "stream" for p in parts) else "page"


def accounted(test: str, pat: str, known: dict) -> list[str] | None:
    """What was found for a pattern, or None when some part of it was not looked at.

    A word's pattern joins every place it differs.  Each place is a difference of
    its own, so a pattern is accounted for when it is listed whole or when each
    of its parts is."""
    if (test, pat) in known:
        return [known[test, pat]["found"]]
    parts = pat.split(" | ")
    if len(parts) > 1 and all((test, p) in known for p in parts):
        return list(dict.fromkeys(known[test, p]["found"] for p in parts))
    return None


def audit(doc: dict, hafs: dict[int, tuple[int, str]], release: dict[int, tuple[int, str]] | None,
          twin: dict[int, tuple[int, str]] | None = None) -> dict:
    """The differences of one document's words, by test and pattern.

    Two kinds of word are left out, each accounted for elsewhere: one that a decided
    correction changed (its reason is in ``corrections.json`` and in the file's
    ``corrections``), and, for Idrīs, one that Isḥāq's file has too (``twin``: the two
    documents are glyph for glyph one, so the word is tested there).  The ``signs`` test
    leaves nothing out."""
    words, pages = doc["words"], doc.get("page_starts") or [0]
    coloured = {p for p, _t in doc.get("colors", [])}
    corrected = {c["position"] for c in doc.get("corrections", [])}
    mine = {n: (p, w) for n, (p, w) in by_number(doc).items()
            if p not in corrected and not (twin and n in twin and twin[n][1] == w)}
    found: dict[str, dict[str, list]] = {"uncoloured": defaultdict(list), "release": defaultdict(list), "signs": defaultdict(list)}

    def note(test: str, key: str, position: int, other: str) -> None:
        found[test][key].append([bisect.bisect_right(pages, position), other, words[position]])

    for number, (p, w) in mine.items():
        if p not in coloured and number in hafs:
            a, b = fold(hafs[number][1]), fold(w)
            if a != b:
                note("uncoloured", pattern(a, b), p, hafs[number][1])
        if release is not None and number in release:
            a, b = fold(release[number][1]), fold(w)
            if a != b:
                note("release", pattern(a, b), p, release[number][1])
    for p, w in enumerate(words):
        m = IMPOSSIBLE.search(w)
        if m:
            note("signs", m.group(0), p, "")
    return {t: dict(v) for t, v in found.items()}


def main(argv: list[str]) -> int:
    strict = "--strict" in argv
    keys = [a for a in argv if not a.startswith("--")]
    docs = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted(MUSHAF.glob("*.json"))}
    hafs = by_number(docs["hafs"])
    accepted = json.loads(ACCEPTED.read_text(encoding="utf-8"))["patterns"] if ACCEPTED.exists() else []
    known = {(a["test"], a["pattern"]): a for a in accepted}

    report: dict = {"_": "Written by pipeline/tools/hqpb_audit.py from data/mushaf. Each pattern is what differs between "
                         "a decoded word and the word it is tested against (was→is). `accepted` patterns were looked at "
                         "on the page and are explained in audit-accepted.json; `open` ones were not.",
                    "release_hands": [{"release": only or "all", "name": name, "why": why} for only, name, why, _f in RELEASE_HANDS],
                    "files": {}, "patterns": []}
    total: dict[tuple[str, str], dict] = {}
    for key, doc in docs.items():
        if doc["provenance"].get("tier", 1) != 2 or (keys and key not in keys):
            continue
        rawi = doc["mushaf"].get("rawi", key)
        release = by_number(docs[rawi], hand=rawi) if rawi != key and rawi in docs else None
        found = audit(doc, hafs, release, by_number(docs["ishaq"]) if key == "idris" and "ishaq" in docs else None)
        counts = {}
        for test, pats in found.items():
            n_open = sum(len(v) for p, v in pats.items() if accounted(test, p, known) is None)
            counts[test] = {"words": sum(len(v) for v in pats.values()), "open": n_open, "patterns": len(pats)}
            for pat, hits in pats.items():
                e = total.setdefault((test, pat), {"test": test, "pattern": pat, "words": 0, "files": {}, "examples": []})
                e["words"] += len(hits)
                e["files"][key] = len(hits)
                if len(e["examples"]) < 4:
                    e["examples"].append({"file": key, "page": hits[0][0], "tested_against": hits[0][1], "decoded": hits[0][2]})
        report["files"][key] = counts
        print(f"{key:18s} " + "  ".join(f"{t} {c['open']}/{c['words']}" for t, c in counts.items()), flush=True)

    # a pattern entered with ``at_most`` was accepted for that many words: more of them is news
    for a in accepted:
        e = total.get((a["test"], a["pattern"]))
        if e and "at_most" in a and e["words"] > a["at_most"]:
            print(f"  {a['test']} {a['pattern']}: {e['words']} words, accepted for {a['at_most']} — open again")
            del known[a["test"], a["pattern"]]
    opened = 0
    by_check = Counter()
    for (test, pat), e in sorted(total.items(), key=lambda kv: (-len(kv[1]["files"]), -kv[1]["words"])):
        a = accounted(test, pat, known)
        e["status"] = "accepted" if a else "open"
        if a:
            e["found"] = "; ".join(a)
            e["checked"] = how_checked(test, pat, known)
            by_check[e["checked"]] += e["words"]
        else:
            opened += e["words"]
        report["patterns"].append(e)
    report["summary"] = {"patterns": len(total), "open_patterns": sum(1 for e in report["patterns"] if e["status"] == "open"),
                         "open_words": opened, "accepted_on_the_page": by_check["page"],
                         "accepted_in_the_glyph_stream": by_check["stream"]}
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    s = report["summary"]
    print(f"\n{s['patterns']} patterns, {s['open_patterns']} not yet looked at ({s['open_words']} words); accepted: "
          f"{s['accepted_on_the_page']} words read on the page, {s['accepted_in_the_glyph_stream']} traced in the glyph stream "
          f"-> {OUT.relative_to(ROOT)}")
    for e in [e for e in report["patterns"] if e["status"] == "open"][:40]:
        x = e["examples"][0]
        print(f"  {e['test']:10s} {e['words']:6d} words {len(e['files']):2d} files  {e['pattern']:22s} "
              f"{x['file']} p{x['page']}: {x['tested_against']} / {x['decoded']}")
    return 1 if strict and opened else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
