"""Decode an islamweb HQPB glyph stream into the paragraphs the loader reads.

The stream (``sources/islamweb/<slug>/glyphs.json.gz``) is what
``pipeline/tools/hqpb_extract.py`` recovered from the PDF: pages, lines and
tokens, each glyph addressed as ``(font family, glyph id)``.  The table
(``sources/islamweb/decoder/table-v1.json``) is what
``pipeline/tools/hqpb_calibrate.py`` learned by aligning the Qālūn, Shuʿbah
and Warsh streams against the KFGQPC texts of the same riwāyāt.  This module
puts the two together with no knowledge of its own: every codepoint it emits
is looked up, never inferred, and a glyph the table does not know is emitted
as U+FFFD and counted, so that the build can refuse to publish it.

Output shape: one paragraph per sūrah, words separated by spaces, each āyah
closed by ``NBSP + U+06DD + Arabic-Indic digits`` exactly as the v3.0 KFGQPC
documents do, so :func:`qurantext.sources.paragraphs_to_ayahs` segments both
kinds of source with one walk.  A basmalah ligature becomes its own paragraph
(the loader turns it into āyah 0); ۞ is its own word.

A sūrah begins at a header token, or — the 2017 files print no headers — at a
basmalah ligature, or where the printed āyah numbers restart at 1, 2, 3 (al-Tawbah
has neither).  A header followed by its basmalah opens one sūrah, not two.

Āyah numbers are assigned by position — the n-th medallion of a sūrah closes
āyah n — because the printed numbers carry typists' slips (the Qālūn file
prints ٢٠ for 5:30).  The printed numbers are kept and compared in
:func:`printed_number_slips`, and the muṣḥaf file lists every disagreement.
"""

from __future__ import annotations

import gzip
import json
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from . import chars, normalize

NBSP = " "
AYAH_SIGN = "۝"
UNKNOWN = "�"
HIZB = "۞"   # ۞
#: The kashida glyph: a word whose last glyph is one continues into the next word —
#: the Hishām file types «قِيلَ» as «ق» + a space + the ishmām sign + «ـيلَ».
KASHIDA = {("HQPB2", 164)}
TANWIN = set("\u064b\u064c\u064d\u08f0\u08f1\u08f2")
LONE_ALEF = set("\u0623\u0625\u0627\u0622\u0671")
#: What a sūrah header says, by rasm: «سورة …» and «مكية/مدنية وآياتها (n)».  A line of
#: up to three such words right under a header ornament is the header, not scripture
#: (24:1 «سُورَةٌ أَنزَلۡنَٰهَا …» is a full line and keeps its place).
def _skeleton(word: str) -> str:
    """The rasm without its alefs: «وَءَايَاتُهَا» and «وَءَايَٰتُهَا» agree here."""
    return "".join(c for c in normalize.rasm(word) if c not in "اٱأإآ")


#: The count line, as one skeleton: the Khalaf file runs its two words together.
HEADER_LINES = {_skeleton(a) + _skeleton(b) for a in ("مَكِّيَّةٌ", "مَدَنِيَّةٌ")
                for b in ("وَءَايَاتُهَا", "ءَايَاتُهَا", "وَآيَاتُهَا", "آيَاتُهَا")}


def _is_header_line(words: list[str]) -> bool:
    if not words or len(words) > 4:
        return False
    line = "".join(_skeleton(w) for w in words)
    return line.startswith(_skeleton("سُورَةُ")) or line in HEADER_LINES
#: Signs that are neither letters nor combining: the sajdah sign, the waqf signs, the small letters.
SIGNS = set("\u06d6\u06d7\u06d8\u06d9\u06da\u06db\u06dc\u06e9\u08cc\u06e5\u06e6")
#: The waqf signs.  They belong to the word, not to a letter of it: a glyph that reads as
#: one is set aside before a letter's marks are looked up (the composite mark of «لله»
#: is the same glyph with or without a ۖ after it) and written at the end of the word,
#: whichever letter the typist set it over («بِهِمَا» with the ۚ over the mīm).  A sign over
#: a word's first letter stands in the gap before it and closes the word before.
#: U+06DC is not among them: the small sīn is also the sign over the ṣād of بَصۜطَةࣰ.
WAQF = set("\u06d6\u06d7\u06d8\u06d9\u06da\u06db")
#: The waṣl sign, as the table writes it.  The documents draw ٱ as an alef and a sign
#: over it, two glyphs; Unicode has the pair only as one letter, U+0671.  The table
#: gives the sign glyph this private-use character and :func:`_notation` composes
#: alef + sign to U+0671, so the sign is read wherever it is printed — the Warsh and
#: Qālūn releases write a plain alef after a prefix (بِاللَّهِ) where the documents and
#: the other releases have ٱ, and counted by the word the sign "stood for nothing".
WASL = "\ue000"
_WASL_ON_ALEF = re.compile("\u0627([\u064b-\u065f\u0670\u06d6-\u06ed]*)" + WASL)
BASMALAH = "بِسۡمِ ٱللَّهِ ٱلرَّحۡمَٰنِ ٱلرَّحِيمِ"   # in the decoded notation: U+06E1, the sukūn the documents draw

Key = tuple[str, int]


def load_stream(path: Path) -> dict:
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        return json.load(fh)


def load_table(path: Path) -> "Table":
    return Table(json.loads(Path(path).read_text(encoding="utf-8")))


class Table:
    """The learned glyph → text table, in lookup form."""

    def __init__(self, doc: dict):
        self.doc = doc
        self.version = doc["version"]
        self.base: dict[Key, str] = {}
        self.ctx: dict[tuple, str] = {}
        self.mark: dict[Key, str] = {}
        self.lig: dict[tuple, str] = {}
        self.marklike: set[Key] = set()
        for e in doc["entries"]:
            k = (e["font"], e["gid"])
            if e["kind"] == "base":
                self.base[k] = e["text"]
            elif e["kind"] == "mark":
                self.mark[k] = e["text"]
            elif e["kind"] == "marklike":
                self.marklike.add(k)
        for e in doc.get("context", []):
            marks = tuple((f, g) for f, g in e["marks"])
            prev = tuple(e["prev"]) if e.get("prev") else None
            self.ctx[(prev, (e["font"], e["gid"]), marks)] = e["text"]
        for e in doc.get("ligatures", []):
            marks = tuple((f, g) for f, g in e["marks"])
            self.lig[((e["font"], e["gid"]), marks)] = e["text"]
        #: two consecutive letter glyphs that together are one letter (a tooth and a
        #: tail set as two glyphs): (first, second) -> the letter
        self.pairs: dict[tuple[Key, Key], str] = {}
        for e in doc.get("pairs", []):
            self.pairs[((e["prev"][0], e["prev"][1]), (e["font"], e["gid"]))] = e["text"]
        #: a mark glyph drawn for a ligature: the marks of each of its letters, in order
        self.spread: dict[Key, list[str]] = {(e["font"], e["gid"]): e["marks"] for e in doc.get("spread", [])}
        self.order: dict[str, int] = dict(doc.get("mark_order", {}))
        # the order was learned on folded targets, which have one sukūn: the head stands where it does
        if "\u0652" in self.order:
            self.order.setdefault("\u06e1", self.order["\u0652"])
        #: words read off the page where the glyphs alone mislead (a space typed inside a
        #: word, a letter typed twice): (file, page, the words as decoded) -> the words
        self.words: dict[tuple[str, int, tuple[str, ...]], list[str]] = {
            (e["file"], e["page"], tuple(_notation(w) for w in e["reads"].split())): [_notation(w) for w in e["text"].split()]
            for e in doc.get("words", [])}
        joins = doc.get("joins", {})
        self.never_final: set[Key] = {tuple(k) for k in joins.get("never_final", [])}
        self.never_initial: set[Key] = {tuple(k) for k in joins.get("never_initial", [])}

    def detached(self, mark: Key) -> bool:
        """True for a mark glyph that reads as a waqf sign."""
        t = self.mark.get(mark)
        return bool(t) and all(c in WAQF for c in t)

    def letters(self, prev: Key | None, base: Key, marks: tuple[Key, ...]) -> str | None:
        for key in ((prev, base, marks), (None, base, marks)):
            if key in self.ctx:
                return self.ctx[key]
        return self.base.get(base)


@dataclass
class Decoded:
    text: str
    unknown: list[Key] = field(default_factory=list)
    #: colour of each glyph, in reading order, as the stream's colour strings
    colors: list[str] = field(default_factory=list)
    #: per character of ``text``: the colour of the glyph that wrote it ("" for black),
    #: when the caller gave the glyphs' colours
    paint: list[str] = field(default_factory=list)
    #: waqf signs set over the word's first letter: they close the word before this one
    lead: str = ""


#: a glyph as the stream gives it: ``(key, is_mark)`` or ``(key, is_mark, dx)``, dx the
#: mark's position on its letter, 0 (right edge) to 9 (left edge), when the stream has it
Glyph = tuple


#: the letters a small alef can stand on: a sign typed on one of them is its own
_SEATS_A_SMALL_ALEF = ("\u064a", "\u0649", "\u0648", "\u0627", "\u0640")


def split_units(glyphs: list[Glyph], marklike: set[Key]) -> list[tuple[Key | None, list[tuple[Key, int | None]]]]:
    """Group a word's glyphs into letter units: a base and the marks on it (with their positions)."""
    return _split(glyphs, marklike)[0]


def _split(glyphs: list[Glyph], marklike: set[Key]):
    """:func:`split_units`, and beside it the index in ``glyphs`` of each unit's base
    (None without one) and of each of its marks."""
    units: list[tuple[Key | None, list[tuple[Key, int | None]]]] = []
    where: list[tuple[int | None, list[int]]] = []
    for n, g in enumerate(glyphs):
        k, is_mark = g[0], g[1]
        dx = g[2] if len(g) > 2 else None
        if is_mark or k in marklike:
            if k in marklike and units and units[-1][1] and units[-1][1][-1][0] == k:
                continue          # a sign in a letter font typed again on the same letter, to embolden it
            if units:
                units[-1][1].append((k, dx))
                where[-1][1].append(n)
            else:
                units.append((None, [(k, dx)]))
                where.append((None, [n]))
        else:
            units.append((k, []))
            where.append((n, []))
    return units, where


def carry_paint(src: str, paint: list[str], dst: str) -> list[str]:
    """The colours of ``src``'s characters on the characters of ``dst``, a respelling of it.

    A character the two share keeps its colour; one that replaces others takes
    theirs; one that is only in ``dst`` takes the colour of the character it was
    put in front of (the last one's, at the end)."""
    if src == dst:
        return list(paint)
    import difflib
    out = [""] * len(dst)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, src, dst, autojunk=False).get_opcodes():
        for j in range(j1, j2):
            if tag == "equal":
                out[j] = paint[i1 + j - j1]
            elif tag == "replace":
                out[j] = paint[min(i1 + j - j1, i2 - 1)]
            elif paint:
                out[j] = paint[min(i1, len(paint) - 1)]
    return out


def _paint_marks(marks: str, by_sign: dict[str, str], fallback: str) -> list[str]:
    return [by_sign.get(c, fallback) for c in marks]


#: The small alef HQPB2 165 has no width and its ink lies to the right of where it is set: it
#: is made to follow a stroke and stand over it.  Typed straight after a hamzah-alef it is
#: drawn inside the alef's own stem, in the alef's colour, and the page shows nothing
#: (أَءِنَّكَ in the Hishām and Ibn Dhakwān files, twelve places each: hesham p246, where
#: the alef of idkhāl that is seen is a second, magenta glyph; thakwaan p246, where none is).
_INSIDE_THE_ALEF = {("HQPB2", 165)}

#: the alefs of naql, written as the Warsh release writes them, and the vowel each one is drawn with
_ATTACHED_VOWEL = {"\u0870": "\u064e", "\u0873": "\u064f", "\u0874": "\u0650"}

#: the small wāw and yāʾ of ṣilah: set after their letter, and able to carry a vowel of their own
_SMALL_LETTERS = "\u06e5\u06e6"
#: signs a letter carries once: the same one drawn twice on a letter is the typist's bold
_ONCE = set("\u064b\u064c\u064d\u064e\u064f\u0650\u0651\u0652\u0653\u0670\u06e1\u08f0\u08f1\u08f2\u065c\u06ea\u06ec")


#: the signs of which a letter carries one: a short vowel, a tanwīn or the sukūn
_VOWELLING = set("\u064b\u064c\u064d\u064e\u064f\u0650\u0652\u06e1\u08f0\u08f1\u08f2")
#: letters that stand without a sign in the ordinary course (the letters of madd, the alef)
_NEVER_VOWELLED = set("\u0627\u0671\u0648\u064a\u0649\u0640")


def _sorted_marks(spans: list[str], order: dict[str, int]) -> str:
    """The marks of one letter as one string.

    Two things are read from the order the glyphs come in.  A sign drawn twice
    on the letter (the documents set a coloured vowel over the black one, or
    type one twice to embolden it) is written once.  And a vowel that follows
    the small wāw or yāʾ of ṣilah is that small letter's, not the letter's
    (ءَاتَىٰنِۦَ): it stays after it, where sorting would pull it in front."""
    text = "".join(spans)
    parts, cur = [], ""
    for c in text:
        if c in _SMALL_LETTERS:
            parts.append(cur)
            parts.append(c)
            cur = ""
        elif not (c in _ONCE and c in cur):
            cur += c
    parts.append(cur)
    return "".join(p if p in _SMALL_LETTERS and len(p) == 1 else "".join(sorted(p, key=lambda c: order.get(c, 99)))
                   for p in parts)


#: a tanwīn of fatḥah typed after its alef instead of before it
_TANWIN_AFTER_ALEF = re.compile("\u0627([\u064b\u08f0])")


def _notation(text: str) -> str:
    """The decoded text's normal form: NFC, with three spellings settled.

    NFC composes alef + madda to U+0622; the KFGQPC releases and the learned
    table write the madda as a mark, so the composed letter is undone.  And a
    yāʾ that carries a dagger alef is the seat of an alef, ى: the Ḥafṣ, Shuʿbah,
    Sūsī and Bazzī releases write it so everywhere, the Warsh, Qālūn and Dūrī
    releases write ي inside a word (هَدَيٰكُمْ).  One glyph, one spelling: the former.
    A tanwīn typed after the alef it sits on is written before it, as the documents
    type it nearly everywhere (رُحۡمࣰا; typed the other way in some 25 words).
    Applied to every word, and again wherever two pieces of a word are joined,
    since joining can bring an alef and its madda together."""
    text = unicodedata.normalize("NFC", text).replace("\u0622", "\u0627\u0653")
    text = _WASL_ON_ALEF.sub("\u0671\\1", text)
    text = _TANWIN_AFTER_ALEF.sub("\\1\u0627", text)
    return text.replace("\u064a\u0670", "\u0649\u0670")


def decode_word(glyphs: list[Glyph], table: Table, trace: list | None = None,
                colors: list[str] | None = None) -> Decoded:
    """One word of the stream as text.

    ``trace``, when given, receives ``(entry, text)`` for every table entry the
    word was read through, in reading order: ``entry`` is ``("base", key)``,
    ``("mark", key)``, ``("context", key)``, ``("ligature", key)`` or
    ``("spread", key)``.  The learner uses it to ask which entry wrote a sign.

    ``colors``, when given, is the colour of each glyph ("" for black); the
    result's ``paint`` then has the colour of each character of the text."""
    out = ""
    paint: list[str] = []      # per character of ``out``
    lead = ""          # waqf signs over the first letter
    close = ""         # waqf signs over any other letter
    unknown: list[Key] = []
    units, where = _split(glyphs, table.marklike)
    col = (lambda n: colors[n] if n is not None else "") if colors is not None else (lambda n: "")
    # a letter set as two glyphs: the first emits nothing, the second the letter
    paired: dict[int, str] = {}
    if table.pairs:
        for i in range(1, len(units)):
            a, b = units[i - 1][0], units[i][0]
            if a is not None and b is not None and (a, b) in table.pairs:
                paired[i - 1] = ""
                paired[i] = table.pairs[(a, b)]
    prev_bare = False      # the unit before is one letter with no sign on it
    ends_in_seat = False   # the unit before ends in a stroke that seats a sign
    for i, (base, marks) in enumerate(units):
        prev = units[i - 1][0] if i else None
        was_bare, prev_bare = prev_bare, False
        after_seat, ends_in_seat = ends_in_seat, False
        signs = "".join(table.mark[k] for k, _dx in marks if table.detached(k))
        if i == 0 and len(units) > 1:
            lead += signs
        else:
            close += signs
        mark_cols = [col(n) for (k, _dx), n in zip(marks, where[i][1]) if not table.detached(k)]
        marks = [(k, dx) for k, dx in marks if not table.detached(k)]
        mk = tuple(k for k, _dx in marks)
        base_col = col(where[i][0])
        if base is None and mark_cols:
            base_col = mark_cols[0]
        if i in paired:
            letters = paired[i]
        elif base is not None and (base, mk) in table.lig:
            out += table.lig[(base, mk)]
            one = mark_cols[0] if mark_cols and len(set(mark_cols)) == 1 else base_col
            paint += [one if unicodedata.combining(c) else base_col for c in table.lig[(base, mk)]]
            if trace is not None:
                trace.append((("ligature", (base, mk)), table.lig[(base, mk)]))
            continue
        else:
            letters = ""
            if base is not None:
                letters = table.letters(prev, base, mk)
                if trace is not None and letters:
                    ck = next((k for k in ((prev, base, mk), (None, base, mk)) if k in table.ctx), None)
                    trace.append((("context", ck) if ck else ("base", base), letters))
                if letters is None:
                    unknown.append(base)
                    letters = UNKNOWN
        letter_list = [c for c in letters if not unicodedata.combining(c)] or [""]
        n = len(letter_list)
        # the signs a glyph draws on each of its own letters (the fatḥah of «لَا»)
        own: list[str] = [""] * n
        for c in letters:
            if unicodedata.combining(c):
                k = sum(1 for x in letters[:letters.index(c) + 1] if not unicodedata.combining(x))
                own[max(k - 1, 0)] += c
        # each mark glyph as (text, position, the marks of each letter if the glyph is
        # one drawn for a whole ligature — the «َِّ» of لله, the «ُِ» of لِأُ)
        spans: list[tuple[str, int | None, list[str] | None]] = []
        by_sign: dict[str, str] = {}       # the colour a sign of this unit is drawn in; a coloured
        #                                    glyph over a black one of the same sign wins
        seated: int | None = None          # the first sign typed after a seat in this unit
        bold_alefs: list[int] = []
        for (m, dx), mc in zip(marks, mark_cols):
            if (m[0].split("~")[0], m[1]) in _INSIDE_THE_ALEF and letters[:1] == "\u0623" \
                    and all(k == m or k not in table.marklike or table.mark.get(k) for k, _dx in marks):
                continue
            parts = table.spread.get(m)
            if n >= 2 and parts is not None and len(parts) == n:
                spans.append(("", dx, parts))
                for c in "".join(parts):
                    by_sign[c] = by_sign.get(c) or mc
                if trace is not None:
                    trace.append((("spread", m), "".join(parts)))
                continue
            t = table.mark.get(m)
            if t is None and m in table.marklike:
                seated = len(spans)           # a glyph that stands for nothing (a seat, a stroke):
                continue                      # what follows it is placed against it, not the letter
            if t is None:
                unknown.append(m)
                t = UNKNOWN
            if t == "" and seated is None:
                seated = len(spans)           # a stroke read as nothing: the same
            if t == "\u0670" and m[0].startswith("MSH-Quraan1"):
                bold_alefs.append(len(spans))
            spans.append((t, dx, None))
            for c in t:
                by_sign[c] = by_sign.get(c) or mc
            if trace is not None:
                trace.append((("mark", m), t))
        ends_in_seat = bool(spans) and spans[-1][0] == "" and spans[-1][2] is None
        if n >= 2 and spans:
            # a ligature glyph (لا, لأ, لله …): a composite mark knows its letters; any
            # other mark goes on the letter it is printed over, read from its position
            # across the glyph (right to left); without positions (an older stream), one
            # mark glyph per letter in reading order, a lone mark at the end
            placed = all(dx is not None for _t, dx, parts in spans if parts is None)
            plain = [k for k, (_t, _dx, parts) in enumerate(spans) if parts is None]
            some_placed = any(dx is not None for _t, dx, parts in spans if parts is None)
            groups: list[list[str]] = [[] for _ in letter_list]
            for k, (t, dx, parts) in enumerate(spans):
                if parts is not None:
                    for g, part in zip(groups, parts):
                        g.append(part)
                elif placed or (dx is not None and some_placed):
                    groups[min(n - 1, dx * n // 10)].append(t)
                elif some_placed:
                    groups[-1].append(t)      # a sign set as a letter of its own (the hamzah of لَّأُ): the last letter's
                elif len(plain) >= 2:
                    groups[min(plain.index(k), n - 1)].append(t)
                else:
                    groups[-1].append(t)
            for letter, mine, g in zip(letter_list, own, groups):
                sm = _sorted_marks([c for c in mine if not any(c in t for t in g)] + g, table.order)
                out += letter + sm
                paint += [base_col] * len(letter) + _paint_marks(sm, by_sign, base_col)
        else:
            texts = [t for t, _dx, _p in spans]
            if was_bare and len(spans) >= 2:
                # two vowels cannot stand on one letter.  Where the letter before has none
                # and one of the two is printed off this letter's right edge, over that
                # letter (نُزِّلَ typed as ن ز ُ ِّ), it is that letter's
                held = [k for k, (t, _dx, _p) in enumerate(spans) if set(t) & _VOWELLING]
                off = [k for k in held if spans[k][1] == 0]
                rest = [k for k in held if spans[k][1] is not None and spans[k][1] >= 2]
                if len(held) >= 2 and len(off) == 1 and len(rest) == len(held) - 1:
                    moved = texts.pop(off[0])
                    out += moved
                    paint += _paint_marks(moved, by_sign, base_col)
            if was_bare and len(texts) == len(spans) and letters[:1] in ("\u064a", "\u0649") \
                    and ("\u0670" in letters or "\u0670" in texts):
                # the tooth that seats a small alef carries no vowel: one typed with it and
                # printed off its right edge is the bare letter's before it (إِنَىٰهُ typed as
                # ن ىٰ َ, أَنَّىٰ as ن ى َّ ٰ)
                off = [k for k, (t, dx, _p) in enumerate(spans)
                       if set(t) & (_VOWELLING | {"\u0651"}) and dx is not None and dx <= 1]
                if len(off) == 1:
                    moved = texts.pop(off[0])
                    out += moved
                    paint += _paint_marks(moved, by_sign, base_col)
            if out and letters not in ("", "\u0627") and len(texts) == len(spans):
                # a small alef or a madd sign printed off a letter's right edge is over what
                # stands before the letter: the stroke that seats the small alef (قَٰتَلُواْ typed
                # as ق َ ـ ت ٰ َ), the small alef itself (فَذَٰٓنِّكَ, طَٰٓئِرًا)
                ahead = [k for k, (t, dx, _p) in enumerate(spans) if dx == 0 and (seated is None or k < seated)
                         and (t == "\u0670" or (t == "\u0653" and out[-1] == "\u0670"))]
                if not ahead and after_seat:
                    # the bold small alef of the MSH font, a letter of its own in the stream (no
                    # position), is made for the seat: typed after the letter that follows the
                    # seat, it is still drawn on it (رِسَالَٰتِهِۦ typed as ل َ ـ ت ِ ٰ).  The small
                    # alef of the text font typed the same way stands after its letter (تَّزَّٰوَرُ)
                    ahead = [k for k in bold_alefs if spans[k][1] is None]
                if not ahead and len(spans) == 1 and spans[0][0] == "\u0670\u0653" and spans[0][1] == 0 \
                        and letters not in _SEATS_A_SMALL_ALEF:
                    # the small alef with its madd sign, one glyph, typed alone on a letter that
                    # cannot seat it and printed off its right edge: it stands before the letter,
                    # which is left bare (فَٱلزَّٰجِرَٰٓت, the tāʾ assimilated to the zāy that follows)
                    ahead = [0]
                if len(ahead) == 1 and (len(spans) >= 2 or spans[0][0] == "\u0670\u0653"):
                    moved = texts.pop(ahead[0])
                    out += moved
                    paint += _paint_marks(moved, by_sign, base_col)
            if letters == "\u0627" and was_bare and len(texts) == len(spans) == 1 and texts[0] in ("\u064e", "\u064f", "\u0650") \
                    and i == len(units) - 1:
                # an alef carries no vowel: one typed after a word's last alef is the bare
                # letter's before it (أَخَذتُّهَا typed as ه ا َ)
                out += texts.pop(0)
                paint += [by_sign.get(out[-1], base_col)]
            if letters == "\u0621" and out and out[-1] in "\u0627\u0648\u064a\u0649" and len(texts) == len(spans):
                # a madd sign typed with a hamzah on the line is over the long vowel before
                # it, where it is printed (زَكَرِيَّآءُ)
                madd = [k for k, t in enumerate(texts) if t == "\u0653"]
                if len(madd) == 1:
                    moved = texts.pop(madd[0])
                    out += moved
                    paint += _paint_marks(moved, by_sign, base_col)
            if letters == "\u0627" and len(texts) == len(spans):
                # a small alef printed off the alef's right edge stands before it, on the
                # line after the hamzah (ءَٰا۬نذَرۡتَهُمۡ: the alef of idkhāl, then the eased
                # hamzah); one printed over the alef or after it is the alef's own
                ahead = [k for k, (t, dx, _p) in enumerate(spans) if t == "\u0670" and dx == 0]
                if len(ahead) == 1:
                    moved = texts.pop(ahead[0])
                    out += moved
                    paint += _paint_marks(moved, by_sign, base_col)
            if letters == "\u0627" and out and len(texts) == len(spans):
                # the dot of imālah under an alef is the letter's before it, whose fatḥah it
                # colours (ٱلنّٜاسِ): the documents type it after the alef and draw it at the
                # alef's foot, and the KFGQPC Dūrī release writes it on the nūn
                under = [k for k, t in enumerate(texts) if t in ("\u065c", "\u06ea")]
                if len(under) == 1:
                    moved = texts.pop(under[0])
                    out += moved
                    paint += _paint_marks(moved, by_sign, base_col)
            sm = _sorted_marks(texts, table.order)
            if n == 1 and own[0]:
                # a sign the glyph already draws on its letter, typed over it again
                sm = "".join(c for c in sm if not (c in _ONCE and c in own[0]))
            if letters in _ATTACHED_VOWEL:
                # the same for the alef of naql, whose vowel is part of the letter (U+0870 …)
                sm = sm.replace(_ATTACHED_VOWEL[letters], "")
            out += letters + sm
            paint += [base_col] * len(letters) + _paint_marks(sm, by_sign, base_col)
            prev_bare = base is not None and not spans and len(letters) == 1 and letters not in _NEVER_VOWELLED
    text = _notation(out + close)
    if WASL in text:
        # a waṣl sign that is not on an alef is a glyph misread: say so, do not print it
        unknown.extend(k for k, *_rest in glyphs if table.mark.get(k) == WASL)
        text = text.replace(WASL, UNKNOWN)
    assert len(paint) == len(out), "one colour per decoded character"
    paint = carry_paint(out + close, paint + [""] * len(close), text) if colors is not None else []
    return Decoded(text, unknown, lead=lead, paint=paint)


@dataclass
class Surah:
    index: int
    #: decoded words in order; an āyah medallion is the string ``AYAH_SIGN``
    words: list[str]
    printed_numbers: list[int | None]
    basmalah: bool
    #: per word: the set of non-black colours on its glyphs
    colors: list[frozenset[str]]
    pages: list[int]
    lines: list[int]
    unknown: Counter
    #: per word: the word as its glyphs decode and the colour of each of its characters
    #: ("" for black).  Kept beside ``words``, not rewritten with them: a later respelling
    #: of a word takes its colours through :func:`carry_paint`
    painted: list[tuple[str, list[str]]] = field(default_factory=list)


def decode_stream(stream: dict, table: Table) -> list[Surah]:
    fonts, colors = stream["fonts"], stream["colors"]
    surahs: list[Surah] = []
    cur: Surah | None = None
    pending_basmalah = False
    line_no = 0

    def start(index: int) -> Surah:
        s = Surah(index, [], [], False, [], [], [], Counter())
        surahs.append(s)
        return s

    tokens = [(page["n"], li, tok) for page in stream["pages"] for li, line in enumerate(page["lines"]) for tok in line]
    join_next = False
    markers = [i for i, (_p, _l, t) in enumerate(tokens) if t["k"] == "m"]
    restart_at = set()
    for a, b, c in zip(markers, markers[1:], markers[2:]):
        if (tokens[a][2].get("n"), tokens[b][2].get("n"), tokens[c][2].get("n")) == (1, 2, 3):
            restart_at.add(a)
    # header lines: the two or three lines under a header ornament that name the sūrah
    # and give its āyah count; dropped by what they decode to, never by length
    skip: set[tuple[int, int]] = set()
    by_line: dict[tuple[int, int], list] = {}
    for pno, li, tok in tokens:
        by_line.setdefault((pno, li), []).append(tok)
    line_keys = list(by_line)
    for i, key in enumerate(line_keys):
        if any(t["k"] == "s" for t in by_line[key]):
            skip.add(key)                         # the ornament line carries the sūrah's name
            for nxt in line_keys[i + 1:i + 4]:
                toks = by_line[nxt]
                if any(t["k"] in ("m", "s") for t in toks):
                    break
                words = [decode_word([((fonts[f], gid), bool(m), *rest) for f, gid, _c, m, *rest in t["g"]], table).text
                         for t in toks if t["k"] == "w"]
                if _is_header_line(words):
                    skip.add(nxt)
                else:
                    break
                if any(t["k"] == "b" for t in toks):
                    break              # the basmalah set on the header's last line: the sūrah starts here
    last_page = None
    for idx, (pno, li, tok) in enumerate(tokens):
        if (pno, li) in skip and tok["k"] == "w":
            continue
        if (pno, li) != last_page:
            line_no += 1
            last_page = (pno, li)
        page = {"n": pno}
        if True:
            if True:
                k = tok["k"]
                if k == "s":
                    cur = start(len(surahs) + 1)
                    continue
                if k == "b":
                    if cur is None or cur.words:      # a basmalah opens a sūrah unless a header just did
                        cur = start(len(surahs) + 1)
                    cur.basmalah = True
                    continue
                if k == "m" and idx in restart_at and cur is not None and AYAH_SIGN in cur.words:
                    # the first marker of a sūrah without header or basmalah (al-Tawbah): the
                    # words since the last marker belong to the new sūrah
                    j = len(cur.words) - 1
                    while j >= 0 and cur.words[j] != AYAH_SIGN:
                        j -= 1
                    moved = cur.words[j + 1:], cur.colors[j + 1:], cur.pages[j + 1:], cur.lines[j + 1:], cur.painted[j + 1:]
                    del cur.words[j + 1:], cur.colors[j + 1:], cur.pages[j + 1:], cur.lines[j + 1:], cur.painted[j + 1:]
                    cur = start(len(surahs) + 1)
                    cur.words, cur.colors, cur.pages, cur.lines, cur.painted = [list(x) for x in moved]
                if cur is None:
                    cur = start(1)
                if k == "m":
                    cur.words.append(AYAH_SIGN)
                    cur.printed_numbers.append(tok.get("n"))
                    cur.colors.append(frozenset())
                    cur.painted.append(("", []))
                    cur.pages.append(page["n"]); cur.lines.append(line_no)
                    continue
                if k == "h":
                    cur.words.append(HIZB)
                    cur.colors.append(frozenset())
                    cur.painted.append(("", []))
                    cur.pages.append(page["n"]); cur.lines.append(line_no)
                    continue
                glyphs = [((fonts[f], gid), bool(is_mark), *rest) for f, gid, _c, is_mark, *rest in tok["g"]]
                d = decode_word(glyphs, table, colors=[
                    "" if colors[c] == "#000000" else colors[c] for _f, _g, c, _m, *_rest in tok["g"]])

                def extend(text: str, paint: list[str]) -> None:
                    """Add ``text`` to the last word, as typed and as painted."""
                    cur.words[-1] = _notation(cur.words[-1] + text)
                    src, was = cur.painted[-1]
                    cur.painted[-1] = (src + text, was + paint)

                if d.lead:
                    if cur.words and cur.words[-1] not in (AYAH_SIGN, HIZB):
                        extend(d.lead, [""] * len(d.lead))
                    else:
                        d.paint = carry_paint(d.text + d.lead, d.paint + [""] * len(d.lead), _notation(d.text + d.lead))
                        d.text = _notation(d.text + d.lead)     # nothing before it to close
                for u in d.unknown:
                    cur.unknown[u] += 1
                word_colors_ = frozenset(colors[c] for _f, _g, c, _m, *_rest in tok["g"] if colors[c] != "#000000")
                bases = [g[0] for g in glyphs if not g[1] and g[0] not in table.marklike]
                # the typist's spaces inside a word: a medial glyph form at the word's end, a
                # kashida at its end, a lone hamza-alef (never a word), a word opening with a
                # final glyph form or with a mark
                ends_in_stroke = bool(glyphs) and glyphs[-1][0] in KASHIDA
                ends_open = bool(bases) and bases[-1] in table.never_final
                lone_alef = bool(d.text) and d.text[0] in LONE_ALEF \
                    and all(unicodedata.combining(c) for c in d.text[1:])
                opens_closed = (bool(bases) and bases[0] in table.never_initial) \
                    or (bool(d.text) and unicodedata.combining(d.text[0]))
                if (join_next or opens_closed) and cur.words and cur.words[-1] not in (AYAH_SIGN, HIZB):
                    extend(d.text, d.paint)
                    cur.colors[-1] = cur.colors[-1] | word_colors_
                    join_next = ends_in_stroke or ends_open
                    continue
                join_next = ends_in_stroke or ends_open or lone_alef
                hamza_only = bool(d.text) and d.text[0] == "\u0621" \
                    and all(c == "\u0621" or unicodedata.combining(c) for c in d.text)
                if hamza_only and not (set(d.text) & TANWIN):
                    # a hamza typed apart from the word it opens (ءَأَمَنتُم → «ءَ» «مَنتُم»):
                    # the next word completes it
                    join_next = True
                elif hamza_only and cur.words and cur.words[-1] not in (AYAH_SIGN, HIZB):
                    # a hamza with tanwīn typed apart from the word it closes (دِفۡءٌ → «دِفۡ» «ءٌ»)
                    extend(d.text, d.paint)
                    cur.colors[-1] = cur.colors[-1] | word_colors_
                    continue
                if d.text and all(unicodedata.combining(c) for c in d.text) and len(cur.words) >= 2 \
                        and cur.words[-1] == AYAH_SIGN and cur.words[-2] not in (AYAH_SIGN, HIZB):
                    # a vowel typed after the āyah medallion its word ends at (تَعۡلَمُون ۝ َ, 26:49
                    # in the files that count an āyah there): it is that word's last vowel
                    src, was = cur.painted[-2]
                    cur.words[-2] = _notation(cur.words[-2] + d.text)
                    cur.painted[-2] = (src + d.text, was + d.paint)
                    cur.colors[-2] = cur.colors[-2] | word_colors_
                    continue
                if d.text and all(unicodedata.combining(c) or c in SIGNS for c in d.text) \
                        and cur.words and cur.words[-1] not in (AYAH_SIGN, HIZB):
                    # a sign set apart by a space (۩, a waqf sign) belongs to the word
                    # before it, which is where the KFGQPC releases write it
                    extend(d.text, d.paint)
                    cur.colors[-1] = cur.colors[-1] | word_colors_
                    continue
                if not d.text:
                    continue          # glyphs that stand for nothing (a blank set apart by spaces)
                cur.words.append(d.text)
                cur.painted.append((d.text, d.paint))
                cur.colors.append(word_colors_)
                cur.pages.append(page["n"]); cur.lines.append(line_no)
    _apply_word_readings(surahs, table, stream.get("source", {}).get("slug", ""))
    return surahs


def _apply_word_readings(surahs: list["Surah"], table: Table, slug: str) -> None:
    """Replace the runs of words the table's ``words`` section names, in place.

    A run is matched on its file, its page and the words exactly as the glyphs
    decode; the replacement may have more or fewer words.  The new words take
    the colours, page and line of the run's first word."""
    runs = [(page, reads, text) for (file, page, reads), text in table.words.items() if file == slug]
    if not runs:
        return
    for s in surahs:
        for page, reads, text in runs:
            i = 0
            while i + len(reads) <= len(s.words):
                if s.pages[i] == page and tuple(s.words[i:i + len(reads)]) == reads:
                    col = frozenset().union(*s.colors[i:i + len(reads)])
                    if s.painted:
                        was = s.painted[i:i + len(reads)]
                        src = " ".join(w for w, _p in was)
                        flat = [c for k, (_w, p) in enumerate(was) for c in ([""] if k else []) + list(p)]
                        flat = carry_paint(src, flat, " ".join(text))
                        new, at = [], 0
                        for w in text:
                            new.append((w, flat[at:at + len(w)]))
                            at += len(w) + 1
                        s.painted[i:i + len(reads)] = new
                    s.words[i:i + len(reads)] = text
                    s.colors[i:i + len(reads)] = [col] * len(text)
                    s.pages[i:i + len(reads)] = [page] * len(text)
                    s.lines[i:i + len(reads)] = [s.lines[i]] * len(text)
                    i += len(text)
                else:
                    i += 1


def _ayah_mark(n: int) -> str:
    digits = {v: k for k, v in chars.ARABIC_DIGITS.items()}
    return NBSP + AYAH_SIGN + "".join(digits[d] for d in str(n))


# --------------------------------------------------------------------------
# the one inference: ى or ي for the dotless final yāʾ
# --------------------------------------------------------------------------

YEH = "\u064a\u0649"


def yeh_pattern(word: str) -> str:
    """The ى/ي letters of a word, in order."""
    return "".join(c for c in word if c in YEH)


#: what the spelling key leaves out: signs the hands differ on (waqf, dagger alef, madda,
#: the small letters), so that «عَلَى» and «عَلَىٰۖ» are one spelling and «إِلَيَّ» another
_KEY_DROPS = WAQF | set("\u0670\u0653\u06e5\u06e6\u06e7\u08cc")


def yeh_key(word: str) -> str:
    """The word as it is vocalised, with every ى/ي read as ي and the signs the hands
    differ on removed: the finer of the two keys the lexicon is looked up by."""
    from .normalize import fold_notation
    key = "".join("\u064a" if c == "\u0649" else c for c in fold_notation(word) if c not in _KEY_DROPS)
    # the dot the documents draw under an alef that stands for an eased hamzah with a
    # kasrah (اِٜلَى, and اٜلَى where the kasrah is left to the dot): the releases write «إِلَى»
    key = re.sub("\u0627\u0650?[\u065c\u06ea]", "\u0627\u0650", key)
    return "=" + key


def letters_key(word: str) -> str:
    """The word's letters with their dots and none of its signs, every ى/ي read as ي: the
    key for a word the documents type without one of its vowels (ٱلۡأَشۡقى with a bare qāf)."""
    from .normalize import pointed
    return "~" + pointed(word).replace("\u0649", "\u064a")


def yeh_lexicon(words) -> dict[str, str]:
    """``key -> the ى/ي letters in order`` for every key the given texts spell one way.

    The documents' dotless final yāʾ is one glyph for two letters, ى and ي,
    which the KFGQPC releases distinguish by the word (تَجۡرِي, عَلَى). The
    releases are the only witness to that choice, so the lexicon is built from
    the tier-1 texts, under three keys.  The vocalised word (:func:`yeh_key`,
    stored with a leading ``=``) tells «إِلَى» from «إِلَيَّ», which share a rasm; the
    rasm alone covers a word whose vowels no tier-1 riwāyah reads, and the letters
    with their dots (:func:`letters_key`, a leading ``~``) one the documents type
    without a vowel.  A key whose
    every occurrence carries the same ى/ي letters, in the same order, maps to
    those letters; a key the texts spell two ways is left out and the glyph
    keeps the table's reading."""
    from collections import defaultdict
    from .normalize import fold_notation, rasm
    seen: dict[str, set[str]] = defaultdict(set)
    by_letters: dict[str, set[tuple[str, str]]] = defaultdict(set)
    for w in words:
        f = fold_notation(w)
        pat = yeh_pattern(f)
        if pat:
            seen[rasm(f)].add(pat)
            seen[yeh_key(w)].add(pat)
            by_letters[letters_key(f)].add((yeh_key(w), pat))
    out: dict = {k: next(iter(v)) for k, v in seen.items() if len(v) == 1}
    out[_BY_LETTERS] = {k: sorted(v) for k, v in by_letters.items()}
    return out


#: the lexicon's third table: dotted letters -> every (vocalised key, ى/ي letters) with them
_BY_LETTERS = "~"


def _typed_within(typed: str, full: str) -> bool:
    """True when ``typed`` is ``full`` with some of its signs left out."""
    it = iter(full)
    return all(c in it for c in typed)


def resolve_yeh(word: str, lexicon: dict[str, str]) -> str | None:
    """``word`` with its ى/ي letters as the lexicon spells it, or None when the
    lexicon has nothing to say (unknown word, or a different count of yāʾs).
    The vocalised key is asked first, the dotted letters second, the rasm last."""
    from .normalize import rasm
    pat = yeh_pattern(word)
    if not pat:
        return None
    def spelled(want: str) -> str | None:
        if want == pat:
            return None
        it = iter(want)
        return "".join(next(it) if c in YEH else c for c in word)

    key = yeh_key(word)
    want = lexicon.get(key)
    if want is not None and len(want) == len(pat):
        return spelled(want)
    # a word typed without one of its vowels (ٱلۡأَشۡقى with a bare qāf): the spellings of
    # the same letters that have every sign this one has, if they agree
    full = {p for k, p in lexicon.get(_BY_LETTERS, {}).get(letters_key(word), ()) if _typed_within(key, k)}
    if len(full) == 1 and len(next(iter(full))) == len(pat):
        return spelled(next(iter(full)))
    want = lexicon.get(rasm(word))
    if want is not None and len(want) == len(pat):
        return spelled(want)
    return None


def apply_yeh(surahs: list[Surah], lexicon: dict[str, str]) -> int:
    """Rewrite the ى/ي of every decoded word the lexicon settles; the number of words changed."""
    n = 0
    for s in surahs:
        for i, w in enumerate(s.words):
            if w in (AYAH_SIGN, HIZB):
                continue
            r = resolve_yeh(w, lexicon)
            # the seat of a dagger alef stays ى, whatever the lexicon says: the Warsh,
            # Qālūn and Dūrī releases write it ي inside a word, and :func:`_notation`
            # has already settled that spelling the other way
            if r is not None:
                r = _notation(r)
            if r is not None and r != w:
                s.words[i] = r
                n += 1
    return n


_CLUSTER = re.compile("[^\u064b-\u065f\u0670\u06d6-\u06ed\u08ca-\u08ff][\u064b-\u065f\u0670\u06d6-\u06ed\u08ca-\u08ff]*")
_SHORT_VOWELS = "\u064e\u064f\u0650"
_ANY_VOWELLING = set("\u064b\u064c\u064d\u064e\u064f\u0650\u0651\u0652\u06e1\u08f0\u08f1\u08f2\u0670\u0653")


def spelling_key(word: str) -> str:
    """A word with the notation of the hands taken out, to ask whether two texts spell it alike."""
    word = "".join(c for c in word if c not in WAQF and c not in "\u0640\u06df\u06e0")
    word = word.replace("\u06e1", "\u0652").replace("\u06ea", "\u065c").replace("\u0649", "\u064a")
    word = re.sub("[\u0870-\u0879]", "\u0671", word)
    return unicodedata.normalize("NFC", word)


def misplaced_vowel(word: str, known: set[str]) -> str | None:
    """``word`` with one vowel moved to the letter beside it, if exactly one such move is a known spelling.

    The documents place a vowel by eye: the glyph is typed after one letter and
    drawn over the next (the fatḥah of the nūn in مُؤْمِنَةٌ is typed on the mīm).
    Read in typing order that leaves one letter with two vowels and its
    neighbour with none.  Each of the two vowels is tried on each bare
    neighbour; the word is corrected only when one and only one of those
    spellings is a word of the KFGQPC texts."""
    cl = _CLUSTER.findall(word)
    if "".join(cl) != word:
        return None
    found = set()
    for i, c in enumerate(cl):
        vs = [ch for ch in c[1:] if ch in _SHORT_VOWELS or ch in "\u0652\u06e1"]
        if len(vs) < 2 or not any(ch in _SHORT_VOWELS for ch in vs):
            continue
        for v in vs:
            for j in (i - 1, i + 1):
                if 0 <= j < len(cl) and not (set(cl[j][1:]) & _ANY_VOWELLING):
                    alt = list(cl)
                    alt[i] = c.replace(v, "", 1)
                    alt[j] = cl[j][0] + v + cl[j][1:]
                    cand = _notation("".join(alt))
                    if spelling_key(cand) in known:
                        found.add(cand)
    return next(iter(found)) if len(found) == 1 else None


def doubled_vowel(word: str) -> str | None:
    """``word`` without a vowel that is typed on one letter and again on the next.

    The documents set a vowel twice, once after each of two letters, and draw it
    once (فَنِعْمَّا: the kasrah of the nūn is also typed on the fāʾ, which has its
    fatḥah).  A letter with two different short vowels, one of which the next
    letter carries too, keeps the other."""
    cl = _CLUSTER.findall(word)
    if "".join(cl) != word:
        return None
    changed = False
    for i in range(len(cl) - 1):
        vs = [ch for ch in cl[i][1:] if ch in _SHORT_VOWELS]
        if len(set(vs)) != 2:
            continue
        nxt = [ch for ch in cl[i + 1][1:] if ch in _SHORT_VOWELS]
        if cl[i][0] == "\u0647" and set(vs) == {"\u064f", "\u0650"} and i and "\u064e" in cl[i - 1]:
            # the hāʾ of a pronoun after a fatḥah has only the ḍammah (بِأَنَّهُمُۥ, Qunbul 17:98),
            # though the mīm of ṣilah after it has one too
            cl[i] = cl[i].replace("\u0650", "", 1)
            changed = True
            continue
        if len(nxt) == 1 and nxt[0] in vs:
            cl[i] = cl[i].replace(nxt[0], "", 1)
            changed = True
    return _notation("".join(cl)) if changed else None


def apply_misplaced_vowels(surahs: list[Surah], known: set[str]) -> list[tuple[str, str]]:
    """Correct the words :func:`misplaced_vowel` and :func:`doubled_vowel` settle;
    returns ``(as typed, as read)`` for each."""
    done = []
    for s in surahs:
        for i, w in enumerate(s.words):
            if w in (AYAH_SIGN, HIZB) or spelling_key(w) in known:
                continue
            fixed = misplaced_vowel(w, known) or doubled_vowel(w)
            if fixed:
                done.append((w, fixed))
                s.words[i] = fixed
    return done


_TRAILING = WAQF | set("\u06e9\u06dc\u06de\u0610\u0611\u0612\u0613\u0614")


def _core(word: str) -> str:
    """The word without the signs that trail it (waqf, sajdah, editorial), NFC."""
    import unicodedata
    return unicodedata.normalize("NFC", "".join(c for c in word if c not in _TRAILING))


def apply_corrections(surahs: list[Surah], corrections: list[dict]) -> list[dict]:
    """Apply the decided corrections (``sources/islamweb/corrections.json``) to the decoded words.

    A correction names the sūrah, the word as decoded (``printed``) and its neighbours
    (``prev``, ``next``).  It is applied only to a word that matches uniquely — by all
    three, else by the word and one neighbour, else by the word alone — and the signs
    that trail the word are kept.  Where all three are the same in two places, the
    correction's ``occurrence`` (``[1, 2]``: the first of two) says which.  Returns every correction with ``applied`` set and,
    when applied, the index of the word in its sūrah; an unapplied one is a finding."""
    by_surah = {s.index: s for s in surahs}
    dup = [n for n, k in __import__("collections").Counter(c["number"] for c in corrections if "number" in c).items() if k > 1]
    if dup:
        # two decisions on one word would publish the first one's result as the second's
        # "printed" form; a chain of fixes is one correction, printed → final
        raise ValueError(f"more than one correction for word(s) {sorted(dup)}: merge them into one")
    # identical corrections of identical places (the same word between the same
    # neighbours, corrected the same way — قُلَ ࡰرٰٓيۡتَكُمُۥٓ إِنَ at 6:40 and 6:47) are
    # applied together: as many places as corrections, so nothing is guessed
    same = __import__("collections").Counter((c["surah"], c["printed"], c.get("prev", ""), c.get("next", ""), c["corrected"]) for c in corrections)
    out = []
    done_groups = set()
    for c in corrections:
        s = by_surah.get(c["surah"])
        rec = dict(c, applied=False)
        gkey = (c["surah"], c["printed"], c.get("prev", ""), c.get("next", ""), c["corrected"])
        if gkey in done_groups:
            rec.update(applied=True, matched_by="applied with the identical places corrected alike")
            out.append(rec); continue
        if s is None:
            out.append(rec); continue
        idx = [i for i, w in enumerate(s.words) if w not in (AYAH_SIGN, HIZB)]
        cores = [_core(s.words[i]) for i in idx]
        want, prev, nxt = _core(c["printed"]), _core(c.get("prev", "")), _core(c.get("next", ""))
        hits = [k for k, w in enumerate(cores) if w == want]
        tests = [lambda k: (k > 0 and cores[k - 1] == prev) and (k + 1 < len(cores) and cores[k + 1] == nxt),
                 lambda k: k > 0 and cores[k - 1] == prev,
                 lambda k: k + 1 < len(cores) and cores[k + 1] == nxt,
                 lambda k: True]
        group = same[(c["surah"], c["printed"], c.get("prev", ""), c.get("next", ""), c["corrected"])]
        for how, t in zip(("word and both neighbours", "word and the word before", "word and the word after", "word alone"), tests):
            m = [k for k in hits if t(k)]
            if c.get("occurrence") and how == "word and both neighbours":
                # the same word between the same neighbours, of which one is corrected
                # (لَمۡ يَطۡمِثۡهُنَّ إِنسࣱ, 55:56 and not 55:74): the correction says which, of how many
                nth, of = c["occurrence"]
                m = [m[nth - 1]] if len(m) == of else []
                if not m:
                    break
            if len(m) > 1 and len(m) == group and how == "word and both neighbours":
                for k in m:
                    i = idx[k]
                    trailing = "".join(ch for ch in s.words[i] if ch in _TRAILING)
                    rec.setdefault("printed_raw", "".join(ch for ch in s.words[i] if ch not in _TRAILING))
                    s.words[i] = c["corrected"] + trailing
                rec.update(applied=True, matched_by=f"word and both neighbours, {len(m)} identical places corrected alike", index=m[0])
                done_groups.add(gkey)
                break
            if len(m) == 1:
                i = idx[m[0]]
                trailing = "".join(ch for ch in s.words[i] if ch in _TRAILING)
                rec.setdefault("printed_raw", "".join(ch for ch in s.words[i] if ch not in _TRAILING))
                s.words[i] = c["corrected"] + trailing
                rec.update(applied=True, matched_by=how, index=m[0])
                break
        if not rec["applied"]:
            # last resort: the consonant skeleton of the word and both neighbours, still unique
            sk = [normalize.rasm(w) for w in cores]
            want_s, prev_s, next_s = normalize.rasm(want), normalize.rasm(prev), normalize.rasm(nxt)
            m = [k for k, w in enumerate(sk) if w == want_s and k > 0 and sk[k - 1] == prev_s
                 and k + 1 < len(sk) and sk[k + 1] == next_s]
            if len(m) == 1:
                i = idx[m[0]]
                trailing = "".join(ch for ch in s.words[i] if ch in _TRAILING)
                rec.setdefault("printed_raw", "".join(ch for ch in s.words[i] if ch not in _TRAILING))
                s.words[i] = c["corrected"] + trailing
                rec.update(applied=True, matched_by="skeleton of the word and both neighbours", index=m[0])
        out.append(rec)
    return out


def paragraphs(surahs: list[Surah]) -> list[str]:
    """The paragraph list :func:`qurantext.sources.paragraphs_to_ayahs` expects."""
    out: list[str] = []
    for s in surahs:
        words = list(s.words)
        if s.basmalah:
            out.append(BASMALAH)
        elif s.index == 1 and len(words) > 5 and AYAH_SIGN not in words[:5] \
                and [normalize.rasm(w) for w in words[:4]] == [normalize.rasm(w) for w in BASMALAH.split()]:
            # Al-Fātiḥah's basmalah is spelled out in every file; where the count does
            # not number it there is no medallion after it, so it would fall into
            # āyah 1.  Give it its own paragraph, as the KFGQPC documents do.
            out.append(BASMALAH)
            words = words[4:]
        n = 0
        buf: list[str] = []
        for w in words:
            if w == AYAH_SIGN:
                n += 1
                if buf:
                    buf[-1] = buf[-1] + _ayah_mark(n)
                else:
                    buf.append(_ayah_mark(n).lstrip(NBSP))
            else:
                buf.append(w)
        out.append(" ".join(buf))
    return out


def printed_number_slips(surahs: list[Surah]) -> list[dict]:
    """Where the medallion's printed number is not the āyah's position."""
    slips = []
    for s in surahs:
        n = 0
        for w, printed in zip((w for w in s.words if w == AYAH_SIGN), s.printed_numbers):
            n += 1
            if printed != n:
                slips.append({"surah": s.index, "ayah": n, "printed": printed})
    return slips


def letter_colors(surahs: list[Surah]) -> dict[int, list[list[str]]]:
    """Per sūrah, for every word that is not an āyah mark: the colour of each of its
    characters as the word now stands ("" for black), or ``[]`` for a word with no colour."""
    out = {}
    for s in surahs:
        row = []
        for w, (src, paint) in zip(s.words, s.painted):
            if w == AYAH_SIGN:
                continue
            row.append(carry_paint(src, paint, w) if any(paint) else [])
        out[s.index] = row
    return out


def word_colors(surahs: list[Surah]) -> list[tuple[int, int, frozenset[str]]]:
    """``(surah, word position among non-mark words, colours)`` for every coloured word."""
    out = []
    for s in surahs:
        pos = 0
        for w, c in zip(s.words, s.colors):
            if w == AYAH_SIGN:
                continue
            pos += 1
            if c:
                out.append((s.index, pos, c))
    return out
