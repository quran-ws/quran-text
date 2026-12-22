"""quran-text — read the muṣḥaf files of the quran-text dataset.

    from quran_text import Mushaf
    m = Mushaf.hafs()                         # bundled; or Mushaf.load("data/mushaf/warsh.json")
    m.ayah(2, 255).text                       # plain words
    m.ayah(2, 255).render(marks=True, ayah_marks=True)
    m.page(3).lines                           # the printed lines
    m.juz(30).first_ayah.key                  # "78:1"
    m.hizb(60).first_ayah.key                 # "87:1"; m.rubu_al_hizb(n) or m.thumn(n) for its parts

Everything is a slice of one ``words`` array.  A :class:`Span` is a slice with
``text`` and ``render``; :class:`Surah`, :class:`Ayah`, :class:`Page`,
:class:`Line`, :class:`Juz`, :class:`Hizb`, :class:`RubuAlHizb` and
:class:`Thumn` are spans that know their place.  Positions are
0-based indices into ``words``; sūrah, āyah, page, line and juz numbers are
1-based, as printed.  Āyah numbers are in *this edition's own count*; use
:class:`AyahMap` to convert between editions.

No dependencies.  Python 3.9+.
"""

from __future__ import annotations

import json
from pathlib import Path
import unicodedata
from bisect import bisect_right
from dataclasses import dataclass
from typing import Iterable, Optional, Union

__all__ = ["Mushaf", "Surah", "Ayah", "Page", "Line", "Juz", "Hizb", "RubuAlHizb", "Thumn", "Word", "Mark", "Font", "AyahMatch",
           "Span", "AyahMap", "MappedAyah", "WordIndex", "IndexedWord",
           "ayah_mark", "fold", "Layer", "Style", "Segment"]

AYAH_MARK = "۝"
Layer = str  # "surahs" | "ayahs" | "pages" | "lines" | "juz" | "hizb" | "rubu_al_hizb" | "thumn" | "marks" | "rasm_imlai"


# --- text helpers ------------------------------------------------------------

_ARABIC_INDIC = "٠١٢٣٤٥٦٧٨٩"


def ayah_mark(number: int) -> str:
    """The end-of-āyah sign with its number, as the muṣḥaf prints it: ``۝٢٥٥``."""
    return AYAH_MARK + "".join(_ARABIC_INDIC[int(d)] for d in str(number))


# --- the search fold ---------------------------------------------------------
# Implements docs/SEARCH-FOLD.md.  Three functions, and the order of operations
# inside each is load-bearing.

#: Marks, tatweel, Quranic annotation signs, joiners — everything that is not a
#: letter.  A category test, not a codepoint list: nothing to keep in sync when
#: Unicode adds a Quranic mark, and the letters are disjoint from these six.
_DROP_CATEGORIES = frozenset(("Mn", "Me", "Lm", "Sk", "So", "Cf"))

_FOLD_LETTERS = {
    "\u0671": "\u0627", "\u0623": "\u0627", "\u0625": "\u0627", "\u0622": "\u0627",
    "\u0649": "\u064A", "\u0626": "\u064A",
    "\u0624": "\u0648",
    "\u0629": "\u0647",
}
_FOLD_LETTERS.update({chr(0x0660 + d): str(d) for d in range(10)})
_FOLD_LETTERS.update({chr(0x06F0 + d): str(d) for d in range(10)})


def _strip(text: str) -> str:
    return "".join(c for c in text
                   if unicodedata.category(c) not in _DROP_CATEGORIES)


def search_key(text: str) -> str:
    """The stored key: letters only, nothing folded.

    Feed it the imlāʾī spelling, never the ʿUthmānī — the ʿUthmānī writes long
    vowels as combining marks, so stripping it deletes them outright
    (``ٱلۡعَٰلَمِينَ`` -> ``العلمين``, which nobody types).
    """
    return " ".join(_strip(unicodedata.normalize("NFC", text)).split())


def match_fold(text: str) -> str:
    """Applied to BOTH the query and the stored key at match time.

    Strips marks, then unifies the letter forms a user types inconsistently.
    Stripping comes first: a mark between a bearer and its hamzah would
    otherwise block the mapping.
    """
    stripped = _strip(unicodedata.normalize("NFKC", text))
    return " ".join("".join(_FOLD_LETTERS.get(c, c) for c in stripped).split())


def loose_key(text: str) -> str:
    """Fallback only, and only when the strict pass found nothing.

    Deliberately lossy — it merges كاتب, كتاب and كتب — so results matched this
    way are flagged ``loose`` and a UI should say so.
    """
    return "".join(c for c in match_fold(text) if c not in "\u0627\u0621")


def search_variants(text: str) -> list[str]:
    """Every spelling a word might reasonably be typed as, for sources with no
    imlāʾī column — the cross-riwāyah word index, and the six riwāyāt other than
    Ḥafṣ.

    The ʿUthmānī alone cannot say whether a dagger alif is written out in modern
    spelling (``مَٰلِكِ`` -> ``مالك``) or not (``ٱلرَّحۡمَٰنِ`` -> ``الرحمن``), so index
    both, and both hamzah conventions with them.  Measured against Ḥafṣ, where
    the true imlāʾī spelling is known, this set contains it for 97.83% of the
    77,356 words; the rest differ orthographically in ways no codepoint rule
    reaches (``ٱلصَّلَوٰةَ`` -> ``الصلاة``).  See docs/SEARCH-FOLD.md §6.
    """
    out: list[str] = []
    for dagger in (text, text.replace("\u0670", "\u0627")):
        base = match_fold(dagger)
        for cand in (base, base.replace("\u0621", ""), base.replace("\u0621", "\u064A")):
            if cand and cand not in out:
                out.append(cand)
    return out


def fold(text: str) -> str:
    """Deprecated alias for :func:`match_fold`.

    Kept so existing callers keep working.  It no longer expands the dagger alif
    into a full alif, which is the bug this replaces: ``search("الرحمن")``
    returned no results at all.
    """
    return match_fold(text)


def _index_of(starts: list, position: int) -> int:
    """Index of the unit that contains ``position`` (-1 before the first)."""
    return bisect_right(starts, position) - 1


# --- records -----------------------------------------------------------------

@dataclass(frozen=True)
class Font:
    """The KFGQPC font this muṣḥaf's text is set in — the only one guaranteed
    to draw every codepoint the words use.  ``path`` is the file when the
    library has it (bundled for Ḥafṣ, or ``data/fonts/`` next to a loaded
    file); ``None`` otherwise."""
    family: str
    file: str
    sha256: str
    publisher: str
    path: Optional[Path] = None


# --- ḍabṭ styles ---------------------------------------------------------------

@dataclass(frozen=True)
class Segment:
    """A run of a word drawn one way: ``color`` is ``None`` for the default ink;
    ``types`` are the ḍabṭ types it carries."""
    text: str
    color: Optional[str] = None
    types: tuple = ()


class Style:
    """How a print presents the ḍabṭ layer: as the document's own colours, or as
    signs and colours by type (``data/styles/<key>.json``).  :attr:`PLAIN` draws
    nothing.  The text itself never changes; a style only adds signs and colour."""

    def __init__(self, doc: dict):
        if doc.get("format") != "quran-dabt-style":
            raise ValueError("not a quran-dabt-style file")
        self._doc = doc
        self.key: str = doc["key"]
        self.name_ar: str = doc.get("name_ar", "")
        self.name_en: str = doc.get("name_en", "")
        self.document_colors: bool = bool(doc.get("document_colors"))
        self.rules: dict = doc.get("rules", {})

    @classmethod
    def load(cls, path: Union[str, Path]) -> "Style":
        return cls(json.loads(Path(path).read_text(encoding="utf-8")))

    def __repr__(self) -> str:
        return f"Style({self.key!r})"


Style.PLAIN = Style({"format": "quran-dabt-style", "key": "plain", "rules": {}})  # type: ignore[attr-defined]


def _segments(word: str, spans: list, runs: list, style: "Style") -> list[Segment]:
    """Split ``word`` into segments for ``style``; signs are inserted after their span."""
    n = len(word)
    color: list[Optional[str]] = [None] * n
    types: list[set] = [set() for _ in range(n)]
    inserts: dict[int, list[tuple[str, Optional[str]]]] = {}
    for start, end, t in spans:
        for i in range(start, min(end, n)):
            types[i].add(t)
    if style.document_colors:
        for start, end, c in runs:
            for i in range(start, min(end, n)):
                color[i] = c
    else:
        word_color = None
        for start, end, t in spans:
            rule = style.rules.get(t)
            if not rule:
                continue
            if "word_color" in rule:
                word_color = word_color or rule["word_color"]
            if "color" in rule:
                chars = rule.get("color_chars")
                for i in range(start, min(end, n)):
                    if chars is None or word[i] in chars:
                        color[i] = rule["color"]
            if "sign" in rule:
                k = _sign_place(word, start, end, rule.get("on"))
                at_end = _silent_tail(word[k:])
                c = rule.get("sign_color_at_word_end", rule.get("sign_color")) if at_end else rule.get("sign_color")
                if all(sign != rule["sign"] for sign, _ in inserts.get(k, ())):
                    inserts.setdefault(k, []).append((rule["sign"], c))
        if word_color:
            color = [c or word_color for c in color]
    out: list[Segment] = []
    def push(text: str, c: Optional[str], ty: tuple) -> None:
        if out and out[-1].color == c and out[-1].types == ty:
            out[-1] = Segment(out[-1].text + text, c, ty)
        else:
            out.append(Segment(text, c, ty))
    for i, ch in enumerate(word):
        push(ch, color[i], tuple(sorted(types[i])))
        for sign, c in inserts.get(i + 1, ()):
            push(sign, c or color[i], tuple(sorted(types[i])))
    return out


_SAKIN = set("\u06e1\u064b\u064c\u064d\u08f0\u08f1\u08f2")   # U+0652 is the ring over a silent letter here


def _silent_tail(rest: str) -> bool:
    """True when nothing pronounced follows: only the alif after a tanwīn, a silent letter
    (U+0652, U+06DF), alif maqṣūrah or their marks — the sākin is then the word's last sound."""
    return all(c in "\u0627\u0649\u0652\u06df\u0670\u0653" for c in rest)


def _sign_place(word: str, start: int, end: int, on: Optional[str]) -> int:
    """Where a sign goes: after every mark of its letter, never between two marks.  With
    ``on == "sakin"`` the letter is the one in or just before the span that carries a sukūn
    or a tanwīn (the document may colour the hamzah after it too)."""
    n = len(word)
    comb = lambda i: i < n and unicodedata.combining(word[i]) > 0 or (i < n and unicodedata.category(word[i]) == "Mn")
    def cluster_end(i: int) -> int:
        while i < n and comb(i):
            i += 1
        return i
    if on == "sakin":
        best = None
        i = 0
        while i < n:
            j = i + 1
            while j < n and comb(j):
                j += 1
            if i < end and j > start - 1 and any(c in _SAKIN for c in word[i + 1:j]):
                best = j
            if i >= end:
                break
            i = j
        if best is not None:
            return best
    return cluster_end(min(end, n))


def _html_escape(t: str) -> str:
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def segments_html(segs: list[Segment]) -> str:
    return "".join(f'<span style="color:{s.color}">{_html_escape(s.text)}</span>' if s.color else _html_escape(s.text)
                   for s in segs)


@dataclass(frozen=True)
class Mark:
    """A sign printed against a word: ``kind`` is waqf, division, sajdah,
    sajdah_line; ``side`` is where it is printed."""
    kind: str
    side: str
    sign: str


class Word:
    """One printed word and everything the muṣḥaf says about it."""

    __slots__ = ("_m", "position")

    def __init__(self, mushaf: "Mushaf", position: int):
        if not 0 <= position < len(mushaf.words):
            raise IndexError(f"position {position} is outside the muṣḥaf")
        self._m = mushaf
        self.position = position

    @property
    def text(self) -> str:
        return self._m.words[self.position]

    @property
    def rasm_imlai(self) -> Optional[str]:
        """Plain modern spelling, Ḥafṣ only; ``None`` elsewhere."""
        col = self._m._doc["rasm_imlai"]
        return col[self.position] if col else None

    @property
    def surah(self) -> "Surah":
        return self._m.surahs[_index_of(self._m._doc["surah_starts"], self.position)]

    @property
    def ayah(self) -> Optional["Ayah"]:
        """The āyah this word is in; ``None`` for the unnumbered basmalah."""
        return self._m.ayah_at(self.position)

    @property
    def index(self) -> Optional[int]:
        """1-based position within the āyah; ``None`` when unnumbered."""
        a = self.ayah
        return None if a is None else self.position - a.start + 1

    @property
    def page(self) -> "Page":
        return self._m.page_at(self.position)

    @property
    def line(self) -> Optional["Line"]:
        return self._m.line_at(self.position)

    @property
    def juz(self) -> Optional["Juz"]:
        return self._m.juz_at(self.position)

    @property
    def hizb(self) -> Optional["Hizb"]:
        return self._m.hizb_at(self.position)

    @property
    def rubu_al_hizb(self) -> Optional["RubuAlHizb"]:
        return self._m.rubu_al_hizb_at(self.position)

    @property
    def thumn(self) -> Optional["Thumn"]:
        return self._m.thumn_at(self.position)

    @property
    def number(self) -> int:
        """The shared number: the same word in every riwāyah."""
        return self._m._numbers[self.position][0]

    @property
    def number_last(self) -> int:
        """Equal to ``number`` except where this muṣḥaf writes two numbers as one word."""
        return self._m._numbers[self.position][1]

    @property
    def marks(self) -> list[Mark]:
        return self._m._marks_at.get(self.position, [])

    def has_mark(self, kind: str) -> bool:
        return any(mk.kind == kind for mk in self.marks)

    @property
    def dabt(self) -> list[tuple[int, int, str]]:
        """The ḍabṭ annotations on this word: ``(start, end, type)`` over its code points."""
        return [tuple(x) for x in self._m._dabt_at.get(self.position, ())]

    def segments(self, style: "Style") -> list[Segment]:
        """The word cut into runs drawn the way ``style`` draws them."""
        return _segments(self.text, self._m._dabt_at.get(self.position, ()),
                         self._m._runs_at.get(self.position, ()), style)

    def styled(self, style: "Style") -> str:
        """The word with the style's signs inserted (colour dropped)."""
        return "".join(s.text for s in self.segments(style))

    def html(self, style: "Style") -> str:
        """The word as HTML, with the style's signs and colours."""
        return segments_html(self.segments(style))

    def to(self, other: "Mushaf") -> Optional["Word"]:
        """The same word in another riwāyah, by the shared number; ``None``
        where that riwāyah does not read it."""
        return other.word_by_number(self.number)

    def render(self, marks: Union[bool, Iterable[str]] = True) -> str:
        """The word with its signs: ``۞`` before, waqf, the sajdah line and
        ``۩`` after."""
        kinds = _mark_kinds(marks)
        before = "".join(mk.sign + " " for mk in self.marks
                         if mk.side == "before" and mk.kind in kinds)
        after = "".join(mk.sign for mk in self.marks
                        if mk.side == "after" and mk.kind in kinds)
        return before + self.text + after

    def __repr__(self) -> str:
        return f"Word({self.position}, {self.text!r})"

    def __str__(self) -> str:
        return self.text


_ALL_KINDS = frozenset({"waqf", "division", "sajdah", "sajdah_line",
                        "sah", "raised_dot"})


def _mark_kinds(marks: Union[bool, Iterable[str]]) -> frozenset:
    if marks is True:
        return _ALL_KINDS
    if not marks:
        return frozenset()
    return frozenset(marks)


class Span:
    """A run of positions ``start … end-1`` of one muṣḥaf."""

    def __init__(self, mushaf: "Mushaf", start: int, end: int):
        self._m = mushaf
        self.start = start
        self.end = end

    @property
    def mushaf(self) -> "Mushaf":
        return self._m

    @property
    def words(self) -> list[str]:
        return self._m.words[self.start:self.end]

    @property
    def word_list(self) -> list[Word]:
        return [Word(self._m, p) for p in range(self.start, self.end)]

    @property
    def text(self) -> str:
        """The words joined with spaces, without any sign."""
        return " ".join(self.words)

    def render(self, marks: Union[bool, Iterable[str]] = False,
               ayah_marks: bool = False, lines: bool = False) -> str:
        """The text as the muṣḥaf prints it, with what you ask for.

        ``marks``: ``True`` for every sign, or a set of kinds among
        ``"waqf"``, ``"division"``, ``"sajdah"``, ``"sajdah_line"``.
        ``ayah_marks`` appends
        ``۝`` with the āyah number after each āyah that ends inside the span.
        ``lines`` breaks the text where the printed lines break.
        """
        m = self._m
        kinds = _mark_kinds(marks)
        ayah_ends = m._ayah_ends if ayah_marks else None
        line_starts = set(m._doc.get("line_starts") or []) if lines else None
        out: list[str] = []
        for position in range(self.start, self.end):
            if line_starts is not None and position in line_starts and position != self.start:
                out.append("\n")
            elif out:
                out.append(" ")
            token = m.words[position]
            for mk in m._marks_at.get(position, ()):
                if mk.kind not in kinds:
                    continue
                if mk.side == "before":
                    token = mk.sign + " " + token
                else:
                    token = token + mk.sign
            out.append(token)
            if ayah_ends is not None:
                k = ayah_ends.get(position)
                if k is not None:
                    out.append(" " + ayah_mark(m._ayah_number(k)))
        return "".join(out)

    def html(self, style: "Style", ayah_marks: bool = False) -> str:
        """The span as HTML in ``style``: words separated by spaces, signs and colours
        from the ḍabṭ layer, and ``۝`` with the number after each āyah if asked."""
        m = self._m
        out: list[str] = []
        for position in range(self.start, self.end):
            out.append(Word(m, position).html(style))
            k = m._ayah_ends.get(position) if ayah_marks else None
            if k is not None:
                out.append(ayah_mark(m._ayah_number(k)))
        return " ".join(out)

    @property
    def ayahs(self) -> list["Ayah"]:
        """Every numbered āyah with at least one word in the span."""
        m = self._m
        first = _index_of(m._doc["ayah_starts"], self.start)
        last = _index_of(m._doc["ayah_starts"], self.end - 1)
        return [Ayah._from_index(m, k) for k in range(max(first, 0), last + 1)]

    @property
    def first_ayah(self) -> Optional["Ayah"]:
        a = self.ayahs
        return a[0] if a else None

    @property
    def last_ayah(self) -> Optional["Ayah"]:
        a = self.ayahs
        return a[-1] if a else None

    @property
    def surahs(self) -> list["Surah"]:
        s = self._m.surahs
        first = _index_of(self._m._doc["surah_starts"], self.start)
        last = _index_of(self._m._doc["surah_starts"], self.end - 1)
        return s[first:last + 1]

    @property
    def pages(self) -> list["Page"]:
        m = self._m
        first = _index_of(m._doc["page_starts"], self.start)
        last = _index_of(m._doc["page_starts"], self.end - 1)
        return [Page(m, n + 1) for n in range(first, last + 1)]

    @property
    def page(self) -> "Page":
        """The page the span starts on."""
        return self._m.page_at(self.start)

    @property
    def juz(self) -> Optional["Juz"]:
        return self._m.juz_at(self.start)

    @property
    def hizb(self) -> Optional["Hizb"]:
        """The ḥizb the span starts in, as the printed muṣḥaf marks it."""
        return self._m.hizb_at(self.start)

    @property
    def rubu_al_hizb(self) -> Optional["RubuAlHizb"]:
        return self._m.rubu_al_hizb_at(self.start)

    @property
    def thumn(self) -> Optional["Thumn"]:
        return self._m.thumn_at(self.start)

    @property
    def marks(self) -> list[tuple[Word, Mark]]:
        """Every sign inside the span, with the word it is printed on."""
        m = self._m
        return [(Word(m, p), mk) for p in range(self.start, self.end)
                for mk in m._marks_at.get(p, ())]

    def word(self, index: int) -> Word:
        """The ``index``-th word of the span, 1-based."""
        if not 1 <= index <= len(self):
            raise IndexError(f"word {index} of {self!r}: it has {len(self)} words")
        return Word(self._m, self.start + index - 1)

    def __len__(self) -> int:
        return self.end - self.start

    def __iter__(self):
        return iter(self.word_list)

    def __repr__(self) -> str:
        return f"Span({self.start}, {self.end})"


@dataclass(frozen=True)
class AyahMatch:
    """Where an āyah falls in another riwāyah.  ``relation``: ``same`` (one
    āyah, the same words), ``merged`` (one āyah holding more), ``split``
    (several āyāt), ``shifted`` (one āyah, boundaries crossing), ``unnumbered``
    (the basmalah printed without a number), ``missing`` (no word of it)."""
    ayahs: tuple
    relation: str

    @property
    def first(self) -> Optional["Ayah"]:
        return self.ayahs[0] if self.ayahs else None

    @property
    def last(self) -> Optional["Ayah"]:
        return self.ayahs[-1] if self.ayahs else None

    @property
    def key(self) -> str:
        """``"2:253-254"``."""
        if not self.ayahs:
            return ""
        a, b = self.ayahs[0], self.ayahs[-1]
        return a.key if a is b or a == b else f"{a.key}-{b.number}"

    def __repr__(self) -> str:
        return f"AyahMatch({self.key or '-'}, {self.relation})"


class Ayah(Span):
    """One numbered āyah, in this edition's own count."""

    def __init__(self, mushaf: "Mushaf", surah: int, number: int):
        s = mushaf.surah(surah)
        if not 1 <= number <= s.ayah_count:
            raise IndexError(f"{s.name_en} has {s.ayah_count} āyāt in "
                             f"{mushaf.name_en}, not {number}")
        self.surah = s
        self.number = number
        self._k = s._first_ayah + number - 1
        starts = mushaf._doc["ayah_starts"]
        end = starts[self._k + 1] if self._k + 1 < len(starts) else len(mushaf.words)
        super().__init__(mushaf, starts[self._k], end)

    @classmethod
    def _from_index(cls, mushaf: "Mushaf", k: int) -> "Ayah":
        s = mushaf.surahs[mushaf._surah_of_ayah_index(k)]
        return cls(mushaf, s.number, k - s._first_ayah + 1)

    @property
    def key(self) -> str:
        """``"2:255"``."""
        return f"{self.surah.number}:{self.number}"

    @property
    def index(self) -> int:
        """0-based index into ``ayah_starts``: the āyah's ordinal in the muṣḥaf."""
        return self._k

    @property
    def line(self) -> Optional[Line]:
        """The printed line the āyah starts on."""
        return self._m.line_at(self.start)

    @property
    def lines(self) -> list[Line]:
        """Every printed line the āyah touches."""
        m = self._m
        if not m.has("lines"):
            return []
        starts = m._doc["line_starts"]
        first = _index_of(starts, self.start)
        last = _index_of(starts, self.end - 1)
        return [Line._from_index(m, i) for i in range(first, last + 1)]

    @property
    def rasm_imlai(self) -> Optional[list[Optional[str]]]:
        col = self._m._doc["rasm_imlai"]
        return col[self.start:self.end] if col else None

    @property
    def has_sajdah(self) -> bool:
        return any(mk.kind == "sajdah" for _, mk in self.marks)

    @property
    def marker(self) -> str:
        """``۝٢٥٥``."""
        return ayah_mark(self.number)

    @property
    def numbers(self) -> frozenset:
        """The shared numbers of this āyah's words."""
        m = self._m
        first, last = m._numbers[self.start][0], m._numbers[self.end - 1][1]
        return frozenset(range(first, last + 1)) - m.missing_numbers

    def to(self, other: "Mushaf") -> AyahMatch:
        """This āyah in another riwāyah: ``hafs.ayah(2, 255).to(warsh)`` →
        ``AyahMatch(2:253-254, split)``.  Computed from the shared numbering,
        so it works between any two riwāyāt and agrees with ``ayah-map.json``."""
        mine = self.numbers
        hits: list = []
        unnumbered = False
        for n in sorted(mine):
            w = other.word_by_number(n)
            if w is None:
                continue
            a = w.ayah
            if a is None:
                unnumbered = True
            elif not hits or hits[-1] != a:
                hits.append(a)
        if unnumbered and not hits:
            return AyahMatch((), "unnumbered")
        if not hits:
            return AyahMatch((), "missing")
        if len(hits) > 1:
            return AyahMatch(tuple(hits), "split")
        theirs = hits[0].numbers
        relation = "same" if theirs == mine else "merged" if theirs > mine else "shifted"
        return AyahMatch(tuple(hits), relation)

    def next(self) -> Optional["Ayah"]:
        k = self._k + 1
        return Ayah._from_index(self._m, k) if k < self._m.ayah_count else None

    def previous(self) -> Optional["Ayah"]:
        k = self._k - 1
        return Ayah._from_index(self._m, k) if k >= 0 else None

    def __eq__(self, other) -> bool:
        return (isinstance(other, Ayah) and other._m is self._m
                and other._k == self._k)

    def __hash__(self) -> int:
        return hash((id(self._m), self._k))

    def __repr__(self) -> str:
        return f"Ayah({self.key})"


class Surah(Span):
    def __init__(self, mushaf: "Mushaf", number: int):
        if not 1 <= number <= 114:
            raise IndexError(f"sūrah {number}: there are 114")
        info = mushaf._doc["surahs"][number - 1]
        starts = mushaf._doc["surah_starts"]
        end = starts[number] if number < len(starts) else len(mushaf.words)
        super().__init__(mushaf, starts[number - 1], end)
        self.number = number
        self.name_ar: str = info["name_ar"]
        self.name_en: str = info["name_en"]
        self.revelation: str = info["revelation"]
        # Printed under a basmalah: all but Tawbah.  Over sūrahs 2–114 that
        # heading is not one of ``words``; ``basmalah`` covers only a basmalah
        # the file carries as words.
        self.has_basmalah: bool = info["has_basmalah"]
        self.ayah_count: int = info["ayah_count"]
        self._first_ayah: int = info["first_ayah"]

    @property
    def ayahs(self) -> list[Ayah]:
        return [Ayah(self._m, self.number, n) for n in range(1, self.ayah_count + 1)]

    def ayah(self, number: int) -> Ayah:
        return Ayah(self._m, self.number, number)

    @property
    def basmalah(self) -> Optional[Span]:
        """The basmalah words printed unnumbered before āyah 1: al-Fātiḥah in
        Warsh, Qālūn, Dūrī and Sūsī.  ``None`` everywhere else: Ḥafṣ, Shuʿbah
        and Bazzī number it as āyah 1:1, and the basmalah heading over sūrahs
        2–114 is not in ``words`` (see ``has_basmalah``)."""
        first = self._m._doc["ayah_starts"][self._first_ayah]
        return Span(self._m, self.start, first) if first > self.start else None

    @property
    def first_page(self) -> Page:
        return self.page

    @property
    def last_page(self) -> Page:
        return self._m.page_at(self.end - 1)

    def __repr__(self) -> str:
        return f"Surah({self.number}, {self.name_en})"


class Page(Span):
    def __init__(self, mushaf: "Mushaf", number: int):
        starts = mushaf._doc["page_starts"]
        if not 1 <= number <= len(starts):
            raise IndexError(f"page {number}: {mushaf.name_en} has {len(starts)} pages")
        end = starts[number] if number < len(starts) else len(mushaf.words)
        super().__init__(mushaf, starts[number - 1], end)
        self.number = number

    @property
    def lines(self) -> list[Line]:
        m = self._m
        if not m.has("lines"):
            return []
        starts = m._doc["line_starts"]
        first = _index_of(starts, self.start)
        last = _index_of(starts, self.end - 1)
        return [Line._from_index(m, i) for i in range(first, last + 1)]

    def line(self, number: int) -> Line:
        lines = self.lines
        if not 1 <= number <= len(lines):
            raise IndexError(f"line {number}: page {self.number} has {len(lines)} lines")
        return lines[number - 1]

    def next(self) -> Optional["Page"]:
        n = self.number + 1
        return Page(self._m, n) if n <= self._m.page_count else None

    def previous(self) -> Optional["Page"]:
        n = self.number - 1
        return Page(self._m, n) if n >= 1 else None

    def __repr__(self) -> str:
        return f"Page({self.number})"


class Line(Span):
    """One printed line.  Reconstructed, not read: see ``layers.derived.line``."""

    def __init__(self, mushaf: "Mushaf", page: Page, number: int, index: int):
        starts = mushaf._doc["line_starts"]
        end = starts[index + 1] if index + 1 < len(starts) else len(mushaf.words)
        super().__init__(mushaf, starts[index], end)
        self._page = page
        self.number = number          # within the page, 1-based
        self.index = index            # within the muṣḥaf, 0-based

    @property
    def page(self) -> Page:
        return self._page

    @classmethod
    def _from_index(cls, mushaf: "Mushaf", index: int) -> "Line":
        starts = mushaf._doc["line_starts"]
        page = mushaf.page_at(starts[index])
        first = _index_of(starts, page.start)
        return cls(mushaf, page, index - first + 1, index)

    def __repr__(self) -> str:
        return f"Line(page {self.page.number}, line {self.number})"


class Juz(Span):
    def __init__(self, mushaf: "Mushaf", number: int):
        starts = mushaf._doc.get("juz_starts")
        if not starts:
            raise KeyError(mushaf._absent("juz"))
        if not 1 <= number <= len(starts):
            raise IndexError(f"juz {number}: there are {len(starts)}")
        end = starts[number] if number < len(starts) else len(mushaf.words)
        super().__init__(mushaf, starts[number - 1], end)
        self.number = number

    def __repr__(self) -> str:
        return f"Juz({self.number})"


class _Division(Span):
    """One unit of a division layer the printed muṣḥaf marks: a ḥizb or a part of one.

    The layer is read from the margin of the print, not from the release
    (``layers.derived.divisions``).  A muṣḥaf divides the ḥizb into four
    rubu_al_hizbs or into eight thumns, never both, and one whose print was
    not read carries none of the three.
    """

    _layer = ""

    def __init__(self, mushaf: "Mushaf", number: int):
        starts = mushaf._doc.get(f"{self._layer}_starts")
        if not starts:
            raise KeyError(mushaf._absent(self._layer))
        if not 1 <= number <= len(starts):
            raise IndexError(f"{self._layer} {number}: there are {len(starts)}")
        end = starts[number] if number < len(starts) else len(mushaf.words)
        super().__init__(mushaf, starts[number - 1], end)
        self.number = number

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.number})"


class Hizb(_Division):
    """One of the 60 ḥizbs.  ``Hizb(2k-1)`` starts where the print starts juz ``k``,
    which is not always where ``juz_starts`` does (docs/known-issues.md §11)."""

    _layer = "hizb"


class _HizbPart(_Division):
    @property
    def hizb(self) -> Hizb:
        return self._m.hizb_at(self.start)

    @property
    def number_in_hizb(self) -> int:
        """1-based place inside its ḥizb: 1–4 for a rubu_al_hizb, 1–8 for a thumn."""
        per = len(self._m._doc[f"{self._layer}_starts"]) // 60
        return (self.number - 1) % per + 1


class RubuAlHizb(_HizbPart):
    """One of the 240 quarters of a muṣḥaf that divides the ḥizb into four."""

    _layer = "rubu_al_hizb"


class Thumn(_HizbPart):
    """One of the 480 eighths of a muṣḥaf that divides the ḥizb into eight."""

    _layer = "thumn"


# --- the muṣḥaf ---------------------------------------------------------------

class Mushaf:
    """One muṣḥaf file, ``data/mushaf/<key>.json``."""

    def __init__(self, doc: dict):
        if doc.get("format") != "quran-mushaf":
            raise ValueError("not a quran-mushaf file")
        self._doc = doc
        self.words: list[str] = doc["words"]
        info = doc["mushaf"]
        self.key: str = info["key"]
        self.name_en: str = info["name_en"]
        self.name_ar: str = info["name_ar"]
        self.qiraah_en: Optional[str] = info.get("qiraah_en")
        self.qiraah_ar: Optional[str] = info.get("qiraah_ar")
        self.counting_system: str = doc["counting"]["system"]
        #: The counting system this muṣḥaf's qāriʾ is associated with. Compare
        #: with :attr:`counting_system`, which is the system this edition
        #: measures onto: for Dūrī and Sūsī the two differ.
        self.counting_system_associated_with_qari: str = \
            doc["counting"]["system_associated_with_qari"]
        self.basmalah_counted: bool = doc["counting"]["basmalah_counted"]
        self.surahs: list[Surah] = [Surah(self, n) for n in range(1, 115)]
        self._surah_first_ayah = [s._first_ayah for s in self.surahs]
        self._ayah_ends = {}
        starts = doc["ayah_starts"]
        for k, st in enumerate(starts):
            end = starts[k + 1] if k + 1 < len(starts) else len(self.words)
            self._ayah_ends[end - 1] = k
        types = [Mark(t["kind"], t["side"], t["sign"]) for t in doc["mark_types"]]
        self._marks_at: dict[int, list[Mark]] = {}
        for position, t in doc["marks"]:
            self._marks_at.setdefault(position, []).append(types[t])
        self._numbers_cache: Optional[list[tuple[int, int]]] = None
        self._dabt_at: dict[int, list] = {}
        for position, start, end, t in (doc.get("dabt") or {}).get("spans", []):
            self._dabt_at.setdefault(position, []).append((start, end, t))
        self._runs_at: dict[int, list] = {}
        for position, start, end, c in doc.get("color_runs") or []:
            self._runs_at.setdefault(position, []).append((start, end, c))

    # -- loading --

    @classmethod
    def hafs(cls) -> "Mushaf":
        """Ḥafṣ, the riwāyah nearly every app uses, bundled with the library
        together with its font."""
        return cls.load(Path(__file__).parent / "quran_text_data" / "hafs.json")

    @classmethod
    def load(cls, path) -> "Mushaf":
        """Any of the seven riwāyāt: ``data/mushaf/<key>.json``."""
        with open(path, encoding="utf-8") as f:
            m = cls(json.load(f))
        m._dir = Path(path).resolve().parent
        return m

    _dir: Optional[Path] = None

    @property
    def font(self) -> Font:
        """The font to ship with this text; see :class:`Font`."""
        f = self._doc["font"]
        name = f["file"].rsplit("/", 1)[-1]
        path = None
        if self._dir is not None:
            for candidate in (self._dir / name, self._dir.parent / "fonts" / name):
                if candidate.exists():
                    path = candidate
                    break
        return Font(f["family"], f["file"], f["sha256"], f["publisher"], path)

    @classmethod
    def from_json(cls, data: Union[str, bytes, dict]) -> "Mushaf":
        if isinstance(data, (str, bytes)):
            data = json.loads(data)
        return cls(data)

    # -- what the file carries --

    @property
    def layers(self) -> list[str]:
        return list(self._doc["layers"]["present"])

    def has(self, layer: Layer) -> bool:
        """``has("juz")``, ``has("rasm_imlai")``, ``has("lines")`` …"""
        return layer in self._doc["layers"]["present"]

    def _absent(self, layer: str) -> str:
        why = self._doc["layers"]["absent"].get(layer, "not in this file")
        return f"{self.name_en} has no {layer} layer: {why}"

    @property
    def counting(self) -> dict:
        return self._doc["counting"]

    @property
    def provenance(self) -> dict:
        return self._doc["provenance"]

    @property
    def word_count(self) -> int:
        return len(self.words)

    @property
    def ayah_count(self) -> int:
        return len(self._doc["ayah_starts"])

    @property
    def page_count(self) -> int:
        return len(self._doc["page_starts"])

    @property
    def line_count(self) -> int:
        return len(self._doc.get("line_starts") or [])

    @property
    def juz_count(self) -> int:
        return len(self._doc.get("juz_starts") or [])

    @property
    def hizb_count(self) -> int:
        return len(self._doc.get("hizb_starts") or [])

    @property
    def rubu_al_hizb_count(self) -> int:
        return len(self._doc.get("rubu_al_hizb_starts") or [])

    @property
    def thumn_count(self) -> int:
        return len(self._doc.get("thumn_starts") or [])

    # -- units by number --

    def surah(self, number: int) -> Surah:
        if not 1 <= number <= 114:
            raise IndexError(f"sūrah {number}: there are 114")
        return self.surahs[number - 1]

    def ayah(self, surah: int, number: int) -> Ayah:
        """Āyah ``number`` of ``surah`` in this edition's own count."""
        return Ayah(self, surah, number)

    def page(self, number: int) -> Page:
        return Page(self, number)

    def juz(self, number: int) -> Juz:
        return Juz(self, number)

    def hizb(self, number: int) -> Hizb:
        return Hizb(self, number)

    def rubu_al_hizb(self, number: int) -> RubuAlHizb:
        return RubuAlHizb(self, number)

    def thumn(self, number: int) -> Thumn:
        return Thumn(self, number)

    def line(self, page: int, number: int) -> Line:
        return Page(self, page).line(number)

    def word(self, surah: int, ayah: int, index: int) -> Word:
        """Word ``index`` (1-based) of an āyah."""
        return Ayah(self, surah, ayah).word(index)

    def span(self, start: int, end: int) -> Span:
        """Any run of positions, e.g. to render a selection."""
        if not 0 <= start < end <= len(self.words):
            raise IndexError(f"span {start}:{end} is outside the muṣḥaf")
        return Span(self, start, end)

    @property
    def all(self) -> Span:
        return Span(self, 0, len(self.words))

    @property
    def ayahs(self) -> list[Ayah]:
        return [Ayah._from_index(self, k) for k in range(self.ayah_count)]

    @property
    def pages(self) -> list[Page]:
        return [Page(self, n) for n in range(1, self.page_count + 1)]

    @property
    def ajza(self) -> list[Juz]:
        return [Juz(self, n) for n in range(1, self.juz_count + 1)]

    @property
    def hizbs(self) -> list[Hizb]:
        return [Hizb(self, n) for n in range(1, self.hizb_count + 1)]

    @property
    def rubu_al_hizbs(self) -> list[RubuAlHizb]:
        return [RubuAlHizb(self, n) for n in range(1, self.rubu_al_hizb_count + 1)]

    @property
    def thumns(self) -> list[Thumn]:
        return [Thumn(self, n) for n in range(1, self.thumn_count + 1)]

    # -- units by position --

    def word_at(self, position: int) -> Word:
        return Word(self, position)

    def ayah_at(self, position: int) -> Optional[Ayah]:
        k = _index_of(self._doc["ayah_starts"], position)
        return Ayah._from_index(self, k) if k >= 0 else None

    def surah_at(self, position: int) -> Surah:
        return self.surahs[_index_of(self._doc["surah_starts"], position)]

    def page_at(self, position: int) -> Page:
        return Page(self, _index_of(self._doc["page_starts"], position) + 1)

    def line_at(self, position: int) -> Optional[Line]:
        starts = self._doc.get("line_starts")
        return Line._from_index(self, _index_of(starts, position)) if starts else None

    def juz_at(self, position: int) -> Optional[Juz]:
        starts = self._doc.get("juz_starts")
        return Juz(self, _index_of(starts, position) + 1) if starts else None

    def hizb_at(self, position: int) -> Optional[Hizb]:
        starts = self._doc.get("hizb_starts")
        return Hizb(self, _index_of(starts, position) + 1) if starts else None

    def rubu_al_hizb_at(self, position: int) -> Optional[RubuAlHizb]:
        starts = self._doc.get("rubu_al_hizb_starts")
        return RubuAlHizb(self, _index_of(starts, position) + 1) if starts else None

    def thumn_at(self, position: int) -> Optional[Thumn]:
        starts = self._doc.get("thumn_starts")
        return Thumn(self, _index_of(starts, position) + 1) if starts else None

    # -- the shared numbering --

    @property
    def _numbers(self) -> list[tuple[int, int]]:
        if self._numbers_cache is None:
            block = self._doc["numbering"]
            missing = set(block["missing"])
            joined = {j["position"]: tuple(j["numbers"]) for j in block["written_joined"]}
            runs, n = [], 1
            for position in range(len(self.words)):
                while n in missing:
                    n += 1
                first, last = joined.get(position, (n, n))
                runs.append((first, last))
                n = last + 1
            self._numbers_cache = runs
        return self._numbers_cache

    @property
    def numbering_total(self) -> int:
        """How many shared numbers there are; the same in all seven files."""
        return self._doc["numbering"]["total"]

    @property
    def missing_numbers(self) -> frozenset:
        """The shared numbers this riwāyah does not read."""
        return frozenset(self._doc["numbering"]["missing"])

    def number_at(self, position: int) -> int:
        """The shared number of the word at ``position``."""
        return self._numbers[position][0]

    def word_by_number(self, number: int) -> Optional[Word]:
        """The printed word carrying a shared number; ``None`` where this
        muṣḥaf does not read it."""
        runs = self._numbers
        i = bisect_right(runs, (number, float("inf"))) - 1
        if i >= 0 and runs[i][0] <= number <= runs[i][1]:
            return Word(self, i)
        return None

    # -- signs and search --

    def sajdat(self) -> list[Ayah]:
        """Every āyah printed with ``۩``."""
        return [Word(self, p).ayah for p, ms in sorted(self._marks_at.items())
                if any(mk.kind == "sajdah" for mk in ms)]

    def division_marks(self) -> list[Word]:
        """Every word printed with ``۞`` before it, as the release prints them."""
        return [Word(self, p) for p, ms in sorted(self._marks_at.items())
                if any(mk.kind == "division" for mk in ms)]

    def search(self, text: str, loose: bool = True) -> list[Span]:
        """Every place the words of ``text`` occur in sequence.

        Matched on :func:`match_fold` against the imlāʾī spelling where the
        muṣḥaf has one, so ``الرحمن`` — what a phone keyboard produces — finds
        ``ٱلرَّحۡمَٰنِ``.  When the strict pass finds nothing and ``loose`` is set,
        retries on :func:`loose_key` and marks every span it returns
        ``loose = True``.
        """
        query = match_fold(text).split()
        if not query:
            return []
        if self._key_cache is None:
            imlai = self._doc.get("rasm_imlai")
            # An absent imlāʾī spelling falls back to the ʿUthmānī, which is an
            # approximation for that word — see docs/SEARCH-FOLD.md §6.
            self._key_cache = [match_fold((imlai[i] if imlai and imlai[i] else w))
                               for i, w in enumerate(self.words)]

        def run(q: list, keys: list, is_loose: bool) -> list:
            n = len(q)
            out = []
            for i in range(len(keys) - n + 1):
                if keys[i:i + n] == q:
                    span = Span(self, i, i + n)
                    span.loose = is_loose
                    out.append(span)
            return out

        hits = run(query, self._key_cache, False)
        if hits or not loose:
            return hits
        lq = loose_key(text).split()
        if not lq:
            return hits
        if self._loose_cache is None:
            self._loose_cache = [loose_key(k) for k in self._key_cache]
        return run(lq, self._loose_cache, True)

    _key_cache: Optional[list[str]] = None
    _loose_cache: Optional[list[str]] = None

    # -- internals --

    def _surah_of_ayah_index(self, k: int) -> int:
        return bisect_right(self._surah_first_ayah, k) - 1

    def _ayah_number(self, k: int) -> int:
        return k - self._surah_first_ayah[self._surah_of_ayah_index(k)] + 1

    def __repr__(self) -> str:
        return f"Mushaf({self.key})"


# --- āyah map ----------------------------------------------------------------

@dataclass(frozen=True)
class MappedAyah:
    """Where a Kūfī āyah falls in one edition.  ``relation`` is ``same``,
    ``merged``, ``split`` (then ``ayah_last`` is set), ``shifted`` or
    ``unnumbered`` (``ayah`` is 0)."""
    surah: int
    ayah: int
    relation: str
    ayah_last: Optional[int] = None

    @property
    def key(self) -> str:
        if self.ayah_last:
            return f"{self.surah}:{self.ayah}-{self.ayah_last}"
        return f"{self.surah}:{self.ayah}"


class AyahMap:
    """``data/ayah-map.json``: what a Ḥafṣ (Kūfī) reference is in every edition."""

    def __init__(self, doc: dict):
        if doc.get("format") != "quran-ayah-map":
            raise ValueError("not a quran-ayah-map file")
        self.editions: list[str] = doc["editions"]
        self._rows = {(r["surah"], r["ayah"]): r for r in doc["ayahs"]}

    @classmethod
    def load(cls, path) -> "AyahMap":
        with open(path, encoding="utf-8") as f:
            return cls(json.load(f))

    @classmethod
    def from_json(cls, data: Union[str, bytes, dict]) -> "AyahMap":
        if isinstance(data, (str, bytes)):
            data = json.loads(data)
        return cls(data)

    def convert(self, surah: int, ayah: int, to: str) -> MappedAyah:
        """``convert(2, 255, "warsh")`` → ``MappedAyah(2, 253, "split", 254)``."""
        row = self._rows.get((surah, ayah))
        if row is None:
            raise KeyError(f"{surah}:{ayah} is not a Kūfī āyah")
        if to not in row:
            raise KeyError(f"no edition {to!r}; editions are {self.editions}")
        r = row[to]
        return MappedAyah(r["surah"], r["ayah"], r["relation"], r.get("ayah_last"))

    def all(self, surah: int, ayah: int) -> dict[str, MappedAyah]:
        """The reference in every edition."""
        return {e: self.convert(surah, ayah, e) for e in self.editions}


# --- word index --------------------------------------------------------------

class IndexedWord:
    """One record of ``data/word-index.json``: a shared number and what it is."""

    __slots__ = ("_r", "_x")

    def __init__(self, record: dict, index: Optional["WordIndex"] = None):
        self._r = record
        self._x = index

    number = property(lambda s: s._r["number"])
    surah = property(lambda s: s._r["surah"])
    index = property(lambda s: s._r["index"])
    key = property(lambda s: s._r["key"])
    rasm_uthmani = property(lambda s: s._r["rasm_uthmani"])
    plain = property(lambda s: s._r["plain"])
    rasm = property(lambda s: s._r["rasm"])
    pointed = property(lambda s: s._r["pointed"])
    status = property(lambda s: s._r["status"])
    hafs = property(lambda s: s._r["hafs"])
    missing = property(lambda s: s._r.get("missing", []))
    written_joined = property(lambda s: s._r.get("written_joined", []))

    @property
    def differs(self) -> bool:
        """Whether the muṣḥafs do not all spell it alike, vowelling included."""
        return self._r.get("differs", False) or "groups" in self._r

    def _printed(self) -> dict:
        """The printed word in each attached muṣḥaf that reads it."""
        attached = self._x._attached if self._x else {}
        words = {k: m.word_by_number(self.number) for k, m in attached.items()}
        return {k: w for k, w in words.items() if w is not None}

    @property
    def ayah(self) -> dict:
        """Āyah number in each attached muṣḥaf; 0 for the unnumbered basmalah."""
        if "ayah" in self._r:
            return self._r["ayah"]
        return {k: w.ayah.number if w.ayah else 0 for k, w in self._printed().items()}

    @property
    def forms(self) -> dict:
        """The spelling in each attached muṣḥaf; absent where it does not read the word."""
        if "forms" in self._r:
            return self._r["forms"]
        return {k: w.text for k, w in self._printed().items()}

    @property
    def groups(self) -> list:
        """The distinct spellings of the attached muṣḥafs, each with who uses it;
        empty where they all spell it alike."""
        if "forms" in self._r:
            return self._r.get("groups", [])
        by: dict = {}
        for k, t in self.forms.items():
            by.setdefault(t, []).append(k)
        return [{"text": t, "riwayahs": ks} for t, ks in by.items()] if len(by) > 1 else []

    def form(self, riwayah: str) -> Optional[str]:
        """How one riwāyah spells it; ``None`` where it does not read the word.

        The spelling is in the muṣḥaf's own file: ``attach`` it to the index first."""
        if "forms" in self._r:
            return self._r["forms"].get(riwayah)
        if riwayah in self.missing:
            return None
        if not self._x or riwayah not in self._x._attached:
            raise KeyError(f"{riwayah!r} is not attached: WordIndex.attach(Mushaf.load("
                           f"'data/mushaf/{riwayah}.json'))")
        w = self._x._attached[riwayah].word_by_number(self.number)
        return w.text if w else None

    @property
    def raw(self) -> dict:
        return self._r

    def __repr__(self) -> str:
        return f"IndexedWord({self.number}, {self.rasm_uthmani!r})"


class WordIndex:
    """``data/word-index.json``: the numbering shared by all the muṣḥafs.

    A muṣḥaf's spellings are in its own file; attach the ones to compare::

        idx = WordIndex.load("data/word-index.json").attach(hafs, warsh)
        idx.word(11).forms          # {"hafs": "مَٰلِكِ", "warsh": "مَلِكِ"}
    """

    def __init__(self, doc: dict):
        if doc.get("format") != "quran-word-index":
            raise ValueError("not a quran-word-index file")
        self.mushafs: list[str] = doc["mushafs"]
        self.total: int = doc["total"]
        self._words = doc["words"]
        self._attached: dict = {}
        self._by_hafs: Optional[dict] = None
        self._by_plain: Optional[dict] = None

    @classmethod
    def load(cls, path) -> "WordIndex":
        with open(path, encoding="utf-8") as f:
            return cls(json.load(f))

    @classmethod
    def from_json(cls, data: Union[str, bytes, dict]) -> "WordIndex":
        if isinstance(data, (str, bytes)):
            data = json.loads(data)
        return cls(data)

    def attach(self, *mushafs: "Mushaf") -> "WordIndex":
        """Give the index the muṣḥafs whose spellings and āyāt it should answer for."""
        for m in mushafs:
            if m.key not in self.mushafs:
                raise ValueError(f"{m.key!r} is not in this index")
            self._attached[m.key] = m
        return self

    def word(self, number: int) -> IndexedWord:
        if not 1 <= number <= self.total:
            raise IndexError(f"number {number}: the numbering is 1 … {self.total}")
        return IndexedWord(self._words[number - 1], self)

    def find(self, surah: int, ayah: int, index: int) -> Optional[IndexedWord]:
        """By Ḥafṣ coordinates: sūrah, āyah in the Kūfī count, 1-based word."""
        if self._by_hafs is None:
            self._by_hafs = {}
            for r in self._words:
                h = r["hafs"]
                if h:
                    self._by_hafs.setdefault((h["surah"], h["ayah"], h["position"]), r)
        r = self._by_hafs.get((surah, ayah, index))
        return IndexedWord(r, self) if r else None

    def search(self, text: str) -> list[IndexedWord]:
        """Every number whose spelling matches ``text`` under the search fold."""
        q = match_fold(text)
        if self._by_plain is None:
            self._by_plain = {}
            for r in self._words:
                # No imlāʾī here — this index is cross-riwāyah — so every
                # plausible spelling of the word is a key.
                for k in search_variants(r["rasm_uthmani"]):
                    bucket = self._by_plain.setdefault(k, [])
                    if not bucket or bucket[-1] is not r:
                        bucket.append(r)
        return [IndexedWord(r, self) for r in self._by_plain.get(q, [])]

    def differing(self) -> list[IndexedWord]:
        """Every number whose spellings differ in any way, vowelling and
        pointing included.  This is not the set in ``data/differences.json``. That
        file is chosen by status (rasm_variant, alif_variant, word_boundary, partial),
        and a few of its words are spelt alike wherever they are read, so they are not
        here: filter the whole index on ``status`` for that set."""
        return [IndexedWord(r, self) for r in self._words if r.get("differs") or "groups" in r]

    def __len__(self) -> int:
        return self.total

    def __iter__(self):
        return (IndexedWord(r, self) for r in self._words)
