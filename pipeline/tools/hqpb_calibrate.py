#!/usr/bin/env python3
"""Learn the HQPB glyph → Unicode table and score it.

    python3 pipeline/tools/hqpb_calibrate.py            # learn, identify, score, write
    python3 pipeline/tools/hqpb_calibrate.py --holdout  # leave-one-out accuracy only

Writes ``sources/islamweb/decoder/table-v1.json`` and ``calibration.json``.
Needs only the standard library and the pipeline; the glyph streams must
already exist (``hqpb_extract.py``).

**How the table is learned, and why nothing in it is guessed.**

1. *Calibration pairs.*  Three islamweb files are riwāyāt KFGQPC also
   publishes — Qālūn, Shuʿbah, Warsh.  Inside every āyah whose word count the
   two agree on, the n-th glyph word is paired with the n-th KFGQPC word.
2. *Type-level evidence.*  Pairs are collapsed to distinct (glyph sequence,
   target word) types, so a word printed three hundred times is one vote: a
   wrong alignment of a frequent word cannot become "confirmed" by repetition.
3. *Anchored alignment.*  Within each pair, glyphs already known pin the
   letters they stand for; the letters left over go to the unknown glyphs,
   and the combining marks left over in each letter unit go to its unknown
   mark glyphs.  The first round has no anchors and uses the association
   between a glyph and the letters of the words it occurs in, which is a
   statement about the corpus, not a guess about a glyph.  Rounds repeat
   until nothing new is learned.
4. *Identification across riwāyāt.*  A glyph the three calibration files
   never use (Abū Jaʿfar's ṣila wāw, the imāla dot of Ḥamzah's readers, …)
   is identified the same way, against the KFGQPC riwāyāt that *do* print
   that sign: each target word containing it is paired with every KFGQPC
   word of the same rasm at the same position in the sūrah, across all
   seven KFGQPC texts, and the residual is counted per word type.  Every
   entry records which KFGQPC texts supported it.
5. *Shape.*  What survives both is compared, as an outline, with every
   glyph already known in all the fonts: a coloured duplicate of a known
   sign is its twin.  Such entries are marked ``method: "shape"``.
6. *One hand may settle what three do not.*  The three KFGQPC releases
   differ in notation (waqf signs, the waṣl alef after a prefix, the tanwīn
   of iqlāb).  Where the pooled votes read a mark glyph as nothing, or
   settle nothing, a single calibration file that settles it is followed
   (``witness``), the Shuʿbah file first: its notation is the documents'.
7. *Scored against the page's own notation.*  Agreement is reported three
   ways — rasm, sign for sign, and under the declared differences of hand
   (``CONVENTIONS``) — with every word outside the last listed, and with the
   glyphs each file's table reads as nothing (``silent_glyphs``).

The table also carries the notation decisions the targets were folded to
(``LIGHT``): one spelling of the waṣl alif, one sukūn, the Unicode 9 open
tanwīn, no yeh-barree.  They are a documented choice, listed in the table
file and in ``docs/method.md``, not a hidden normalisation.
"""

from __future__ import annotations

import gzip
import json
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "pipeline"))

from qurantext import chars, hqpb, normalize, sources   # noqa: E402

ISLAMWEB = ROOT / "sources" / "islamweb"
DECODER = ISLAMWEB / "decoder"
TABLE_VERSION = 1

#: islamweb slug -> KFGQPC registry key, for the three riwāyāt both publish.
CALIBRATION = {"qaloon": "qalun", "shuaba": "shubah", "warsh": "warsh"}
#: The files that become tier-2 muṣḥafs.
TARGETS = ["qunbol", "hesham", "thakwaan", "khalaf", "khallad", "alhareth", "dori2", "wardan", "jammaz", "ruwis",
           "rawh", "eshaq", "edris", "hafs", "bazzi", "dori", "alsosi"]
#: islamweb slug -> KFGQPC registry key, for the four riwāyāt both publish that the table
#: is *not* learned from: decoded as targets, then measured against the KFGQPC text.
COMPARED = {"hafs": "hafs", "bazzi": "bazzi", "dori": "duri", "alsosi": "susi"}

KNOWN = 0.8          # share of a glyph's votes its best reading must have (letters)
SETTLED = 0.45       # a plurality is enough when every contending reading has the same rasm (ى/ي, ا/ٱ):
                     # the letters on the line are not in doubt, only the hand's spelling
KNOWN_MARK = 0.6     # marks: the KFGQPC hands differ among themselves on shaddah and waqf
                     # conventions, so a mark glyph's votes split by riwāyah, not by error
MIN_TYPES = 3
INLINE = 0.9      # share of a letter glyph's mark-less types that must carry the same marks for them to be read as drawn into the glyph
WAQF = set("\u06d6\u06d7\u06d8\u06d9\u06da\u06db\u06dc\u08cc")
#: (glyph word, target word) -> the calibration files that pair them (filled by calibration_pairs)
SOURCE_OF: dict = defaultdict(set)
IMALAH_DOTS = {"\u06ea", "\u065c"}
PLAIN = set("\u064e\u064f\u0650\u0652\u0651\u06e1")   # fatha, damma, kasra, sukun, shadda
#: glyph keys seen in colour in the target documents while still unknown (filled by cross_pairs)
COLOURED: set = set()

# --------------------------------------------------------------------------
# notation the targets are folded to
# --------------------------------------------------------------------------

LIGHT = {k: v for k, v in chars.NOTATION_FOLD.items() if k not in "أإٱ۪۫"}
LIGHT.update({k: "ٱ" for k in chars.ATTACHED_ALEF_DECOMP})
LIGHT_NOTE = (
    "KFGQPC targets were folded before learning: Arabic Extended-B attached alefs and U+0671 all "
    "read as U+0671 ALEF WASLA, and the waṣl vowel cues on that alef (U+06EC, U+06EA, U+06EB, "
    "U+065C) are dropped; elsewhere U+06EA and U+065C are kept, since the Dūrī and Warsh releases "
    "use them as the imālah and taqlīl dots. U+06E1 (KFGQPC sukun head) reads as U+0652 while learning, and the two signs the documents draw are told apart afterwards "
    "(sukun_signs): the decoded text writes U+06E1 for the sukūn and U+0652 for the ring over a silent letter, as the "
    "Ḥafṣ and Shuʿbah releases do; the v2 "
    "open-tanwīn marks read as U+08F0–U+08F2; a tanwīn is written before the alef or alef maqṣūrah "
    "it sits on, as the documents and the 2022 releases write it; yeh barree U+06D2 reads as U+064A; "
    "alef madda U+0622 is decomposed so the madda stays a mark. Hamza seats (أ إ ؤ ئ) are kept. "
    "A yāʾ that carries a dagger alef is written U+0649, as the Ḥafṣ, Shuʿbah, Sūsī and Bazzī releases write it. "
    "In this table U+E000 stands for the waṣl sign, a glyph of its own in the documents: the decoder composes "
    "alef + U+E000 to U+0671 and never emits U+E000. Waqf signs (U+06D6–U+06DB) are written at the end of "
    "their word. The dot under a letter is written by its shape, filled U+065C and open U+06EA (dot_shapes). The decoded text is in this notation; compare across tiers through fold_notation."
)
_TANWIN_AFTER_SEAT = re.compile("([اى])([ًࣰٌࣱٍࣲ])")
_CUE_ON_WASL = re.compile("ٱ[\u06ec\u06ea\u06eb\u065c]+")


def light(word: str) -> str:
    w = "".join(LIGHT.get(c, c) for c in word if c != chars.TATWEEL and c not in chars.EDITORIAL and c != "\u200f")
    w = _CUE_ON_WASL.sub("ٱ", w)
    w = unicodedata.normalize("NFC", w)
    w = _TANWIN_AFTER_SEAT.sub(r"\2\1", w)
    return w.replace("آ", "آ")


def is_comb(cp: str) -> bool:
    o = ord(cp)
    return (cp == hqpb.WASL or unicodedata.combining(cp) != 0 or 0x064B <= o <= 0x065F or o == 0x0670
            or 0x06D6 <= o <= 0x06ED or 0x08D3 <= o <= 0x08FF or 0x0898 <= o <= 0x089F)


def split_u(u: str) -> list[list[str]]:
    out: list[list[str]] = []
    for cp in u:
        if cp == "\u0671":
            out.append(["\u0627", hqpb.WASL])     # the alef and its waṣl sign are two glyphs
        elif is_comb(cp) and out:
            out[-1][1] += cp
        elif is_comb(cp):
            out.append(["", cp])
        else:
            out.append([cp, ""])
    return out


# --------------------------------------------------------------------------
# streams and pairs
# --------------------------------------------------------------------------

Key = tuple[str, int]


def stream_words(slug: str) -> tuple[dict, list[dict]]:
    """The stream and its tokens flattened: dicts with glyphs [(key, is_mark)], kind, printed n."""
    st = hqpb.load_stream(ISLAMWEB / slug / "glyphs.json.gz")
    fonts = st["fonts"]
    toks = []
    for page in st["pages"]:
        for line in page["lines"]:
            for t in line:
                toks.append(dict(kind=t["k"], n=t.get("n"), page=page["n"],
                                 glyphs=[((fonts[f], gid), bool(m)) for f, gid, _c, m, *_rest in t["g"]]))
    return st, toks


def segments(toks: list[dict]) -> list[list[list]]:
    """Glyph words between consecutive markers (ignoring sūrah structure)."""
    segs, cur = [], []
    for t in toks:
        if t["kind"] == "m":
            segs.append(cur)
            cur = []
        elif t["kind"] in ("w", "h"):
            cur.append(t["glyphs"])
    return segs


def kfgqpc_texts() -> dict[str, list[tuple[int, int, str]]]:
    out = {}
    for spec in sources.REGISTRY:
        if spec.tier != 1:
            continue
        path = sources._extract(spec.primary_zip, spec.primary_member)
        out[spec.key] = [(a.surah, a.ayah, a.text) for a in sources.load_docx(path)]
    return out


def calibration_pairs(slug: str, kf: list[tuple[int, int, str]]) -> list[tuple[list, str]]:
    _st, toks = stream_words(slug)
    segs = segments(toks)
    numbered = [(s, a, light(t).split()) for s, a, t in kf if a > 0]
    pairs = []
    for seg, (_s, _a, words) in zip(segs, numbered):
        if len(seg) == len(words):
            pairs.extend(zip(seg, words))
            for G, U in zip(seg, words):
                SOURCE_OF[(tuple(G), U)].add(slug)
    return pairs


def word_types(pairs):
    seen = {}
    for G, U in pairs:
        key = (tuple(G), U)
        seen.setdefault(key, (G, U))
    return list(seen.values())


# --------------------------------------------------------------------------
# the learner
# --------------------------------------------------------------------------

class Tables:
    def __init__(self):
        self.base: dict[Key, dict] = {}
        self.ctx: dict[tuple, dict] = {}
        self.mark: dict[Key, dict] = {}
        self.lig: dict[tuple, dict] = {}
        self.marklike: set[Key] = set()
        self.order: dict[str, int] = {}
        self.method: dict = {}
        #: marks drawn into a letter glyph (no mark glyph carries them): glyph -> marks
        self.inline: dict[Key, str] = {}
        #: two consecutive letter glyphs that are one letter: (first, second) -> text
        self.pairs: dict[tuple[Key, Key], str] = {}
        #: a mark glyph drawn for a ligature: mark -> the marks of each letter, in order
        self.spread: dict[Key, dict] = {}
        #: glyphs whose reading was taken off the page (``inspected.json``)
        self.inspected: set[Key] = set()
        #: runs of words read off the page (``inspected.json``, kind ``word``)
        self.words: list[dict] = []

    def detached(self, mk) -> bool:
        """A mark glyph settled as a waqf sign: it belongs to the word, not to the letter."""
        v = self.mark.get(mk)
        return bool(v) and v["share"] >= KNOWN_MARK and bool(v["span"]) and set(v["span"]) <= hqpb.WAQF

    def core(self, marks) -> tuple:
        """The marks of a letter without the waqf signs set on it: the key of its
        context rules and ligature strings, as the decoder looks them up."""
        return tuple(m for m in marks if not self.detached(m))

    def letters(self, prev, bk, marks):
        marks = self.core(marks)
        for key in ((prev, bk, tuple(marks)), (None, bk, tuple(marks))):
            v = self.ctx.get(key)
            if v and accepted(v, KNOWN) and v["n"] >= MIN_TYPES:
                return v["span"], True
        v = self.base.get(bk)
        if v:
            return v["span"], accepted(v, KNOWN)
        return None, False

    def as_hqpb(self) -> hqpb.Table:
        return hqpb.Table(self.to_json())

    def to_json(self) -> dict:
        entries = []
        joins = getattr(self, "joins", {"never_final": [], "never_initial": []})
        for (f, g), v in sorted(self.base.items()):
            if accepted(v, KNOWN) or v.get("n") == 0:
                text = self._inlined((f, g), v["span"])
                entries.append(dict(font=f, gid=g, kind="base", text=text, types=v["n"], share=round(v["share"], 3),
                                    **({"inline_marks": self.inline[(f, g)]} if (f, g) in self.inline else {}),
                                    **({"contested": True} if v["share"] < KNOWN else {}),
                                    **self.method.get(("base", (f, g)), {"method": "aligned"})))
        for (f, g), v in sorted(self.mark.items()):
            if v["share"] >= KNOWN_MARK or v.get("n") == 0:
                entries.append(dict(font=f, gid=g, kind="mark", text=v["span"], types=v["n"], share=round(v["share"], 3),
                                    **({"witness": v["witness"]} if "witness" in v else {}),
                                    **self.method.get(("mark", (f, g)), {"method": "aligned"})))
        for f, g in sorted(self.marklike):
            entries.append(dict(font=f, gid=g, kind="marklike", text="", method="aligned"))
        context = []
        for (prev, bk, marks), v in sorted(self.ctx.items(), key=str):
            # every rule the learner aligns with is written, where it says something the
            # glyph's plain reading does not: a rule kept only for unsettled glyphs left
            # the decoder reading «ءَا» as two alefs once the alef itself was settled
            if bk in self.inspected and v["span"] == "" and v["alts"][0][1]:
                continue               # a glyph read off the page stands for something wherever it is set
            if accepted(v, KNOWN) and v["n"] >= MIN_TYPES and (bk not in self.base or v["span"] != self.base[bk]["span"]
                                                                or not accepted(self.base[bk], KNOWN) or v["alts"][0][1] == 0):
                # a context rule names the letters; the marks drawn into the glyph are still there
                context.append(dict(prev=list(prev) if prev else None, font=bk[0], gid=bk[1],
                                    marks=[list(m) for m in marks], text=self._inlined(bk, v["span"]), types=v["n"], share=round(v["share"], 3)))
        ligatures = []
        for (bk, marks), v in sorted(self.lig.items(), key=str):
            # a ligature read off the page may add a letter the stream does not carry (the
            # alef of ٱلۡعَٰلَمِينَ typed in a text font); a learned one may only place marks
            read = self.method.get(("ligature", bk), {}).get("method") == "inspected"
            if v["share"] >= KNOWN_MARK and v["n"] >= MIN_TYPES and (read or self._lig_consistent(bk, v["span"])):
                ligatures.append(dict(font=bk[0], gid=bk[1], marks=[list(m) for m in marks], text=v["span"],
                                      types=v["n"], share=round(v["share"], 3)))
        spread = [dict(font=g[0], gid=g[1], marks=list(v["span"]), types=v["n"], share=round(v["share"], 3))
                  for g, v in sorted(self.spread.items()) if v["share"] >= KNOWN_MARK and v["n"] >= MIN_TYPES]
        pairs = [dict(prev=list(a), font=b[0], gid=b[1], text=t, **self.method.get(("pair", (a, b)), {}))
                 for (a, b), t in sorted(self.pairs.items(), key=str)]
        return dict(format="hqpb-decoder", version=TABLE_VERSION, notation=LIGHT_NOTE,
                    entries=entries, context=context, ligatures=ligatures, spread=spread, pairs=pairs, mark_order=self.order,
                    joins=joins, words=self.words)

    def _inlined(self, g: Key, text: str) -> str:
        """``text`` with the marks drawn into glyph ``g``; they sit on its first letter (the لّ of لّا)."""
        if g not in self.inline or any(is_comb(c) for c in text):
            return text
        letters = [c for c in text if not unicodedata.combining(c)]
        return letters[0] + self.inline[g] + "".join(letters[1:]) if len(letters) > 1 else text + self.inline[g]

    def _lig_consistent(self, bk: Key, text: str) -> bool:
        """A ligature string places marks on the letters a glyph already stands
        for; it may not add a letter.  Eight words in which a typist dropped the
        alef of ـَآءِ taught the hamzah glyph «آءِ», and every ٱلسَّمَآءِ paid."""
        v = self.base.get(bk)
        if not v or not accepted(v, KNOWN):
            return True
        letters = lambda t: "".join(c for c in t if not unicodedata.combining(c) and c not in "\u06e5\u06e6" + hqpb.WASL).replace("ٱ", "ا")
        return letters(text) == letters(v["span"])


def split_g(G, marklike):
    out = []
    for k, is_mark in G:
        if is_mark or k in marklike:
            if out:
                out[-1][1].append(k)
            else:
                out.append([None, [k]])
        else:
            out.append([k, []])
    return out


def association(types, marklike):
    co_b, tot_b = defaultdict(Counter), Counter()
    for G, U in types:
        gs, us = split_g(G, marklike), split_u(U)
        letters = {l for l, _ in us if l}
        bases = {bk for bk, _ in gs if bk is not None}
        for b in bases:
            tot_b[b] += 1
            for l in letters:
                co_b[b][l] += 1
    return {g: {l: c / tot_b[g] for l, c in cs.items()} for g, cs in co_b.items()}


def prior_span(bk, span, a_b):
    assoc = a_b.get(bk, {})
    if not span:
        best = max(assoc.values(), default=0.0)
        return math.log(max(1e-3, 1.0 - best)) - 0.5
    lp = sum(math.log(max(1e-3, assoc.get(l, 0.0))) for l in span)
    return lp - 0.3 * (len(span) - 1)


def align(gs, us, T, a_b):
    n, m = len(gs), len(us)
    NEG = -1e9
    dp = [[NEG] * (m + 1) for _ in range(n + 1)]
    bp = [[0] * (m + 1) for _ in range(n + 1)]
    dp[0][0] = 0.0
    letters = [l for l, _ in us]
    for i in range(1, n + 1):
        bk, marks = gs[i - 1]
        prev = gs[i - 2][0] if i >= 2 else None
        exp, known = T.letters(prev, bk, marks) if bk is not None else (None, False)
        for j in range(m + 1):
            for k in (0, 1, 2, 3):
                if j - k < 0 or dp[i - 1][j - k] == NEG:
                    continue
                span = "".join(letters[j - k:j])
                if bk is None:
                    sc = 0.0 if k == 0 else -6.0
                elif known:
                    # ى and ي are one glyph at the end of a word: a reading of either fits both
                    sc = 0.0 if span.replace("\u0649", "\u064a") == exp.replace("\u0649", "\u064a") else -8.0 - k
                else:
                    sc = prior_span(bk, span, a_b)
                v = dp[i - 1][j - k] + sc
                if v > dp[i][j]:
                    dp[i][j], bp[i][j] = v, k
    if dp[n][m] <= -8.0:
        return None
    j, spans = m, []
    for i in range(n, 0, -1):
        k = bp[i][j]
        spans.append(list(range(j - k, j)))
        j -= k
    spans.reverse()
    return spans


def learn_round(types, T, a_b):
    bco, cco, mco, lco, ico = (defaultdict(Counter) for _ in range(5))
    sco: dict = defaultdict(lambda: defaultdict(Counter))    # mark glyph -> calibration file -> votes
    dco: dict = defaultdict(Counter)                         # mark glyph on a ligature -> marks per letter
    used = 0
    for G, U in types:
        gs, us = split_g(G, T.marklike), split_u(U)
        if not gs or not us:
            continue
        spans = align(gs, us, T, a_b)
        if spans is None:
            continue
        used += 1
        srcs = SOURCE_OF.get((tuple(G), U), ())

        def vote(mk, reading):
            mco[mk][reading] += 1
            for src in srcs:
                sco[mk][src][reading] += 1

        for i, ((bk, marks), idx) in enumerate(zip(gs, spans)):
            prev = gs[i - 1][0] if i else None
            letters = "".join(us[t][0] for t in idx)
            cmarks = "".join(us[t][1] for t in idx)
            core = T.core(marks)
            if bk is not None:
                bco[bk][letters] += 1
                cco[(None, bk, core)][letters] += 1
                cco[(prev, bk, core)][letters] += 1
                if len(idx) >= 2:
                    # the string a ligature glyph and its marks stand for, without the waqf
                    # signs: those are the word's, and the decoder writes them after it
                    lco[(bk, core)]["".join(us[t][0] + "".join(c for c in us[t][1] if c not in hqpb.WAQF) for t in idx)] += 1
                    if len(core) == 1:
                        # one mark glyph over a ligature: which of its signs is on which
                        # letter does not depend on the ligature, so the votes are pooled
                        dco[core[0]][tuple("".join(c for c in us[t][1] if c not in hqpb.WAQF) for t in idx)] += 1
                if not marks:
                    # a letter glyph with no mark glyph on it: the marks the target
                    # carries here are either omitted by this hand or drawn into the
                    # glyph itself (the لّا of إِلَّا, the ىٰ of فَسَوَّىٰهُنَّ); counted per type
                    ico[bk][cmarks] += 1
            residual = Counter(cmarks)
            unknown, misfit = [], []
            for mk in marks:
                kn = T.mark.get(mk)
                if not (kn and kn["share"] >= KNOWN_MARK):
                    unknown.append(mk)
                elif kn["span"] and all(residual[c] >= k for c, k in Counter(kn["span"]).items()):
                    residual.subtract(Counter(kn["span"]))
                else:
                    # a known reading that does not fit here (or an empty one): if marks
                    # are left over that nothing else explains, this glyph is a candidate
                    # for them.  Without this a reading learned from two early words
                    # locked itself in: every later word contradicting it was discarded
                    # as inconsistent, and «ّٜ» stood for a plain shadda in 2,900 words.
                    misfit.append(mk)
            res = "".join(sorted(residual.elements(), key=lambda c: unicodedata.combining(c)))
            if misfit and not res:
                # the hand omits the sign here: nothing to learn about a sign; but a glyph
                # read as nothing is confirmed, else its rare residuals would outvote it
                for mk in misfit:
                    if T.mark[mk]["span"] == "" and not unknown and len(misfit) == 1:
                        vote(mk, "")
                continue
            if len(unknown) + len(misfit) == 1:
                vote((unknown + misfit)[0], res)
            elif not unknown and not misfit and not res:
                for mk in marks:
                    vote(mk, T.mark[mk]["span"])
    return used, bco, cco, mco, lco, ico, sco, dco


def rasm_settled(v) -> bool:
    """True when every reading with real support shares one rasm."""
    tot = v["n"]
    # an empty reading is a hand that omits the sign, not a different letter
    skel = {normalize.rasm(sp) for sp, k in v["alts"] if k >= max(2, 0.05 * tot) and (sp or k >= 0.15 * tot)}
    return len(skel) == 1 and v["share"] >= SETTLED


def accepted(v, bar) -> bool:
    return v["share"] >= bar or rasm_settled(v)


#: the letters that never join the letter after them
_NO_JOIN_AFTER = set("\u0627\u0623\u0625\u0622\u0671\u062f\u0630\u0631\u0632\u0648\u0624\u0621\u0629\u0649")


def _last_letter(text: str) -> str:
    return next((c for c in reversed(text) if not is_comb(c)), "")


def word_edge_forms(slugs, text_of: dict | None = None) -> dict:
    """Base glyphs that never end, or never begin, a word in the calibration streams.

    The HQPB fonts are positional: a medial form cannot end a word and a final
    form cannot begin one.  A document that types a space inside a word (the
    Hishām file writes إِسۡرَٰٓءِيلَ as «إِ» + space + «سۡرَٰٓءِيلَ») leaves such a form
    at the edge, which is how the decoder knows to join the pieces again.

    ``text_of`` (glyph -> its reading) keeps out the lām-alef glyphs, whose place
    in the calibration words says nothing about their form.  A lām-alef joins
    nothing after it, so it is no medial form however rarely it ends a word; one
    seen after a letter that does not join (the «لَا» of ٱلَارۡضِ, after the alef)
    is no final form, though the three files never begin a word with it.
    Without this the «لَا» of naql glued أَنِّي لَا أُضِيعُ into one word."""
    text_of = text_of or {}
    first, last, total = Counter(), Counter(), Counter()
    after_no_join: set = set()
    for slug in slugs:
        _st, toks = stream_words(slug)
        for t in toks:
            if t["kind"] != "w":
                continue
            bases = [k for k, is_mark in t["glyphs"] if not is_mark]
            if not bases:
                continue
            for k in bases:
                total[k] += 1
            first[bases[0]] += 1
            last[bases[-1]] += 1
            for a, b in zip(bases, bases[1:]):
                if _last_letter(text_of.get(a, "")) in _NO_JOIN_AFTER and text_of.get(a):
                    after_no_join.add(b)
    def lam_alef(k) -> bool:
        t = [c for c in text_of.get(k, "") if not is_comb(c)]
        return len(t) >= 2 and t[0] == "\u0644" and t[-1] in _NO_JOIN_AFTER

    never_final = sorted([list(k) for k, n in total.items() if n >= 20 and last[k] == 0 and not lam_alef(k)])
    never_initial = sorted([list(k) for k, n in total.items() if n >= 20 and first[k] == 0
                            and not (lam_alef(k) and k in after_no_join)])
    return {"never_final": never_final, "never_initial": never_initial}


#: The calibration files in the order their word is taken when the three disagree.
#: The Shuʿbah document and release are in the notation of the documents to be
#: decoded (the Ḥafṣ family's: differentiated waqf signs, ٱ after a prefix, a
#: tanwīn of iqlāb written as a vowel and a small mīm); the Qālūn and Warsh
#: releases are in the Maghribī notation, which the documents are not.
WITNESS_ORDER = ["shuaba", "qaloon", "warsh"]


def witness(by_file: dict):
    """The sign a mark glyph stands for on the word of one calibration file.

    The three KFGQPC hands differ in notation: the Warsh release prints no waqf
    sign and the Qālūn release one sign for all of them, both write a plain
    alef for ٱ after a prefix, and each writes the tanwīn of iqlāb its own way.
    Counted together, a glyph two releases do not encode "stood for nothing"
    in two words out of three — the decoder dropped every waqf sign of every
    document — or stood for nothing settled.  A file whose release encodes the
    sign is the witness to it; a release that omits it says nothing about the
    glyph.  So a file in which the glyph pairs with one reading in at least
    KNOWN_MARK of that file's word types settles it, and where files settle it
    differently the first in WITNESS_ORDER is followed."""
    for src in WITNESS_ORDER + sorted(set(by_file) - set(WITNESS_ORDER)):
        c = by_file.get(src)
        if not c:
            continue
        tot = sum(c.values())
        sp, k = c.most_common(1)[0]
        if sp and k >= MIN_TYPES and k >= KNOWN_MARK * tot:
            return sp, k, tot, src
    return None


def table_from(co, marks=False, by_file=None):
    """Best reading per glyph with its share of the votes.

    For marks the votes are grouped with waqf signs removed: KFGQPC attaches an
    āyah-final ۖ to the last vowel, which is a fact about that hand, not about
    the vowel glyph.  A glyph whose only non-empty readings *are* waqf signs is a
    waqf glyph and is read as the commonest of them."""
    t = {}
    for g, c in co.items():
        tot = sum(c.values())
        if marks:
            nonempty = {sp for sp in c if sp}
            if nonempty and all(set(sp) <= WAQF for sp in nonempty):
                best, n = max(((sp, k) for sp, k in c.items() if sp), key=lambda kv: kv[1])
                t[g] = dict(span=best, share=n / sum(k for sp, k in c.items() if sp), n=tot, alts=c.most_common(4))
                continue
            grouped = Counter()
            for sp, k in c.items():
                grouped["".join(ch for ch in sp if ch not in WAQF)] += k
            if g in COLOURED:
                # a coloured glyph marks what the riwāyah does that Ḥafṣ does not; a plain
                # vowel is what Ḥafṣ has, so it cannot be this glyph's reading
                plain = [sp for sp in grouped if sp and set(sp) <= PLAIN]
                if len(plain) < len([sp for sp in grouped if sp]):
                    for sp in plain:
                        tot -= grouped.pop(sp)    # those votes say nothing about the sign
            best, n = grouped.most_common(1)[0]
            if best == "":
                # a drawn glyph stands for something; an empty reading only says that
                # hand omits the sign.  Prefer a sign with real support.
                signs = [(sp, k) for sp, k in grouped.most_common() if sp]
                if signs and signs[0][1] >= 0.3 * tot:
                    best, n = signs[0]
                    tot = tot - grouped[""]        # the empty votes say nothing about the sign
            if best in IMALAH_DOTS:
                # the imālah dot (Dūrī) against the taqlīl dot (Warsh): one family of
                # phenomena under two KFGQPC signs.  Which of the two a glyph is, is read
                # from its outline afterwards (``dot_shapes``): filled U+065C, open U+06EA
                best = "\u065c"; n = sum(k for sp, k in grouped.items() if sp in IMALAH_DOTS)
            t[g] = dict(span=best, share=n / tot, n=sum(c.values()), alts=c.most_common(4))
        else:
            (best, n) = c.most_common(1)[0]
            t[g] = dict(span=best, share=n / tot, n=tot, alts=c.most_common(4))
    if marks and by_file:
        for g, v in t.items():
            # where the pooled votes read the glyph as nothing, or settle nothing, one hand may
            if v["span"] == "" or v["share"] < KNOWN_MARK:
                w = witness(by_file.get(g, {}))
                if w:
                    w = ("\u065c" if w[0] in IMALAH_DOTS else w[0],) + w[1:]
                    t[g] = dict(span=w[0], share=w[1] / w[2], n=v["n"], alts=v["alts"], witness=w[3])
    return t


def learn_order(types):
    prec = Counter()
    for _G, U in types:
        for _, cm in split_u(U):
            cm = cm.replace(hqpb.WASL, "")
            for i in range(len(cm)):
                for j in range(i + 1, len(cm)):
                    if cm[i] != cm[j]:
                        prec[(cm[i], cm[j])] += 1
    cps = {c for p in prec for c in p}
    order = {c: sum(1 for d in cps if d != c and prec[(d, c)] > prec[(c, d)]) for c in cps}
    order[hqpb.WASL] = -1          # the waṣl sign is part of its alef: before every mark on it
    return order


def train(pairs, T=None, rounds=6, log=print, learn_inline=False, protect_known=False):
    types = word_types(pairs)
    T = T or Tables()
    if not T.order:
        T.order = learn_order(types)
    log(f"  {len(pairs)} pairs -> {len(types)} word types")
    before = None
    for r in range(rounds):
        a_b = association(types, T.marklike)
        used, bco, cco, mco, lco, ico, sco, dco = learn_round(types, T, a_b)
        for g, c in (ico.items() if learn_inline else ()):
            # marks drawn into a letter glyph: present in (nearly) every type that has
            # no mark glyph on it.  A hand that merely omits a sign is far from that.
            # Learned from the calibration pairs only: the cross-riwāyah pairs carry
            # another riwāyah's marks, which say nothing about this glyph's design.
            best, n = c.most_common(1)[0]
            total = T.base[g]["n"] if g in T.base else sum(c.values())
            # measured against every type the glyph occurs in, not only the mark-less
            # ones: a letter nearly always carries a vowel glyph, so its mark-less
            # types are few and skewed (for rāʾ they were Warsh's taqlīl words alone)
            if best and n >= MIN_TYPES and n >= INLINE * total:
                T.inline[g] = best
            else:
                T.inline.pop(g, None)
        for g, v in table_from(bco).items():
            if g in T.inspected:
                continue               # read off the page: an anchor for the alignment, not a vote
            if protect_known and g in T.base and accepted(T.base[g], KNOWN):
                continue               # cross-riwāyah pairs teach what is unknown; they do not revise
            if g not in T.base or v["n"] >= T.base[g]["n"] * 0.5:
                T.base[g] = v
        # context rules, ligature strings and composite marks are keyed on a letter's marks
        # without its waqf signs, and which glyphs are waqf signs is itself learned: the
        # keys of an earlier round are stale, so each round's tables replace the last
        # (the cross-riwāyah rounds only add to what the calibration files settled)
        if not protect_known:
            keep = {g: v for g, v in T.ctx.items() if v.get("n") == MIN_TYPES and v["alts"][0][1] == 0}   # inspected
            T.ctx, T.lig, T.spread = keep, {}, {}
        for g, v in table_from(cco).items():
            if protect_known and g in T.ctx and accepted(T.ctx[g], KNOWN):
                continue
            if g in T.ctx and T.ctx[g]["alts"][0][1] == 0:
                continue               # an inspected rule stands
            T.ctx[g] = v
        for g, v in table_from(mco, marks=True, by_file=sco).items():
            if g in T.inspected:
                continue
            old = T.mark.get(g)
            if protect_known and old is not None and accepted(old, KNOWN_MARK):
                continue
            # a reading changes only on more evidence than it had: the re-opened votes
            # of a hand that prints a sign the target lacks (a madda the Shuʿbah
            # release omits) must not pare a well-supported reading down to the subset
            if (old is None or not accepted(old, KNOWN_MARK) or v["span"] == old["span"] or v["n"] >= old["n"]
                    or (old["span"] == "" and v["span"] and v["share"] >= KNOWN_MARK) or "witness" in v):
                # … and a drawn glyph read as nothing yields to any settled sign
                T.mark[g] = v
        for g, v in table_from(lco).items():
            if not (protect_known and g in T.lig):
                T.lig[g] = v
        for g, v in table_from(dco).items():
            if not (protect_known and g in T.spread):
                T.spread[g] = v
        newly = {g for g, v in T.base.items() if v["span"] == "" and v["share"] >= KNOWN and v["n"] >= MIN_TYPES
                 and g not in T.marklike and g not in T.inspected}
        T.marklike |= newly
        for g in newly:
            T.base.pop(g, None)
        kb = sum(1 for v in T.base.values() if v["share"] >= KNOWN)
        km = sum(1 for v in T.mark.values() if v["share"] >= KNOWN_MARK)
        log(f"  round {r}: types used {used}/{len(types)}  bases {len(T.base)} ({kb} known)  marks {len(T.mark)} ({km} known)  marklike {len(T.marklike)}")
        if (used, kb, km) == before:
            break
        before = (used, kb, km)
    return T


# --------------------------------------------------------------------------
# identification of glyphs the calibration files never use
# --------------------------------------------------------------------------

def decode_tokens(toks, table: hqpb.Table):
    """Decoded word strings for the w/h tokens of a target, with the glyph lists and unknown flags."""
    out = []
    for t in toks:
        if t["kind"] == "w":
            d = hqpb.decode_word(t["glyphs"], table)
            out.append((t["glyphs"], d.text, bool(d.unknown)))
        elif t["kind"] == "h":
            out.append((t["glyphs"], hqpb.HIZB, False))
        elif t["kind"] == "m":
            out.append((None, hqpb.AYAH_SIGN, False))
    return out


def surah_chunks(decoded):
    """Split decoded tokens into sūrahs by the basmalah/number logic of hqpb.decode_stream is not
    available here, so use the marker numbers: a restart to 1 opens a sūrah."""
    # markers carry no number here; use hqpb.decode_stream on the stream instead (see identify()).
    raise NotImplementedError


def cross_pairs(slug: str, T: Tables, kf_all: dict) -> list[tuple[list, str]]:
    """Pairs for words with unknown glyphs: each paired with every KFGQPC word of equal rasm aligned
    at its position in the sūrah, across all seven KFGQPC texts."""
    import difflib
    st = hqpb.load_stream(ISLAMWEB / slug / "glyphs.json.gz")
    table = T.as_hqpb()
    surahs = hqpb.decode_stream(st, table)
    fonts = st["fonts"]
    # glyph lists per sūrah in word order (hqpb.Surah keeps only text; rebuild from the stream)
    toks = [t for page in st["pages"] for line in page["lines"] for t in line]
    glyph_words = iter([((fonts[f], gid), bool(m)) for f, gid, _c, m, *_rest in t["g"]] for t in toks if t["k"] == "w")
    known = set(table.base) | set(table.mark) | set(table.marklike)
    colors = st["colors"]
    for t in toks:
        if t["k"] == "w":
            COLOURED.update((fonts[f], gid) for f, gid, c, m, *_rest in t["g"] if colors[c] != "#000000" and (fonts[f], gid) not in known)
    coloured_unknown = iter(any(colors[c] != "#000000" and (fonts[f], gid) not in known for f, gid, c, m, *_rest in t["g"])
                            for t in toks if t["k"] == "w")
    pairs = []
    for s in surahs:
        words, glyphs, coloured = [], [], []
        for w in s.words:
            if w == hqpb.AYAH_SIGN:
                continue
            words.append(w)
            if w != hqpb.HIZB:
                glyphs.append(next(glyph_words)); coloured.append(next(coloured_unknown))
            else:
                glyphs.append(None); coloured.append(False)
        has_unknown = [hqpb.UNKNOWN in w for w in words]
        if not any(has_unknown):
            continue
        rasm_d = [normalize.rasm(w.replace(hqpb.UNKNOWN, "")) for w in words]

        def aligned(key):
            ref_words = [w for ss, a, t in kf_all[key] if ss == s.index and a > 0 for w in light(t).split()]
            rasm_r = [normalize.rasm(w) for w in ref_words]
            sm = difflib.SequenceMatcher(None, rasm_r, rasm_d, autojunk=False)
            out = {}
            for tag, i1, i2, j1, j2 in sm.get_opcodes():
                if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
                    for ri, di in zip(range(i1, i2), range(j1, j2)):
                        out[di] = ref_words[ri]
            return out

        hafs_at = aligned("hafs")
        for key in kf_all:
            for di, ref_word in aligned(key).items():
                if not has_unknown[di] or glyphs[di] is None:
                    continue
                # A coloured glyph marks what the riwāyah does differently from Ḥafṣ:
                # a reference that reads the word as Ḥafṣ does cannot name it.
                if coloured[di] and (key in ("hafs", "shubah") or hafs_at.get(di) == ref_word):
                    continue
                pairs.append((glyphs[di], ref_word))
    return pairs


def identify(T: Tables, kf_all: dict, log=print) -> Tables:
    """Learn the target-only glyphs from cross-riwāyah pairs; record the supporting texts."""
    for round_ in range(3):
        pairs = []
        for slug in TARGETS:
            pairs.extend(cross_pairs(slug, T, kf_all))
        if not pairs:
            break
        known_before = set(T.base) | set(T.mark) | set(T.marklike)
        log(f"identification round {round_}: {len(pairs)} cross-riwāyah pairs")
        T = train(pairs, T, rounds=3, log=log, protect_known=True)
        new = (set(T.base) | set(T.mark) | set(T.marklike)) - known_before
        for g in new:
            kind = "base" if g in T.base else "mark" if g in T.mark else "marklike"
            T.method[(kind, g)] = {"method": "aligned-cross"}
        log(f"  newly identified: {len(new)}")
        if not new:
            break
    return T


# --------------------------------------------------------------------------
# what alignment cannot settle: outline twins, then inspection
# --------------------------------------------------------------------------

def outlines() -> dict:
    """``(family, gid) -> design`` for every glyph the streams can name, from the
    registry the extractor keeps (``glyph-variants.json``): the family carries the
    variant suffix the stream uses, so two names compare equal only when the
    embedded fonts draw the same design."""
    reg_path = ISLAMWEB / "decoder" / "glyph-variants.json"
    if not reg_path.exists():
        return {}
    out = {}
    for key, designs in json.loads(reg_path.read_text(encoding="utf-8")).items():
        family, gid = key.rsplit(":", 1)
        for k, d in enumerate(designs):
            name = family if k == 0 else f"{family}~{k}"
            out[(name, int(gid))] = json.dumps(d["design"])
            if "box" in d:
                BOXES[(name, int(gid))] = d["box"]
    return out


#: (family, gid) -> the design's ink box in thousandths of an em (filled by ``outlines``)
BOXES: dict = {}


def same_side(a: Key, b: Key) -> bool:
    """Whether two glyphs sit on the same side of the line: both above it, both
    on it or both below.  The same stroke is a fatḥah above and a kasrah below,
    the same dot a tashīl above and an imālah below; a design's twin on the
    other side of the line is a different sign."""
    if a not in BOXES or b not in BOXES:
        return False
    def side(box):
        mid = (box[1] + box[3]) / 2
        return -1 if box[3] <= 150 or mid < 0 else (1 if box[1] >= 450 else 0)
    return side(BOXES[a]) == side(BOXES[b])


def same_design(a: str, b: str, tolerance: int = 1) -> bool:
    """Two registered designs are the same glyph when they have the same contours
    and points and no point lies more than ``tolerance`` grid steps apart: a
    font release that moved a side bearing shifts a rounded coordinate here and
    there, a different sign changes the point count or the shape."""
    if a == b:
        return True
    da, db = json.loads(a), json.loads(b)
    if da[0] == "composite" or db[0] == "composite" or da[:2] != db[:2]:
        return False
    return all(abs(x - u) <= tolerance and abs(y - v) <= tolerance for (x, y), (u, v) in zip(da[2], db[2]))


#: a reading from fewer word types than this yields to a same-design glyph read from ten times as many
THIN = 20
#: the fonts whose glyphs the stream marks as marks
MARK_FONTS = ("HQPB4", "HQPB5", "HQPB7")


def twins(T: Tables, candidates: set, log=print) -> int:
    """Give a glyph the reading of a glyph of the same design that is better attested.

    The design is the registered outline (see ``outlines``); the other glyph
    may be the same id under another variant name — the same sign in another
    release of the font — or a different id drawn alike: the mark fonts carry
    each sign several times over, at the heights and offsets different
    letters need.  An unknown glyph takes its twin's reading; a glyph read
    from fewer than THIN word types takes it when the twin was read from ten
    times as many — HQPB4 6 is the ۚ of HQPB4 22 set higher, and seven āyah
    ends of the Qālūn release had taught it ۖ."""
    sig = outlines()
    if not sig:
        log("  outline stage skipped: glyph-variants.json not found")
        return 0
    found = 0
    for g in sorted(candidates):
        if g not in sig:
            continue
        if g in T.inspected:
            continue                                   # a reading taken off the page stands
        own = T.mark.get(g) or T.base.get(g)
        if own is not None and not accepted(own, KNOWN_MARK if g in T.mark else KNOWN):
            own = None                                 # an unsettled reading is no reading
        own_n = own["n"] if own else 0
        best = None
        for twin in sig:
            if twin == g or not same_design(sig[g], sig[twin]) or not same_side(g, twin):
                continue
            for kind, tab, bar in (("base", T.base, KNOWN), ("mark", T.mark, KNOWN_MARK)):
                v = tab.get(twin)
                if v and accepted(v, bar) and "twin" not in v and (best is None or v["n"] > best[2]["n"]):
                    best = (kind, twin, v)
        if best is not None and best[2]["n"] >= max(1, 10 * own_n) and (own is None or own["span"] != best[2]["span"]):
            kind, twin, v = best
            (T.base if kind == "base" else T.mark)[g] = dict(v, twin=list(twin))
            if kind == "mark":
                T.base.pop(g, None)
                if not g[0].startswith(MARK_FONTS):
                    T.marklike.add(g)          # a sign in a letter font attaches to the letter before it
            T.method[(kind, g)] = {"method": "shape", "twin": list(twin)}
            found += 1
        elif best is None and own is None:
            for twin in sorted(sig):
                if twin != g and twin in T.marklike and twin not in T.mark and same_design(sig[g], sig[twin]) and same_side(g, twin):
                    T.marklike.add(g); T.method[("marklike", g)] = {"method": "shape", "twin": list(twin)}
                    found += 1
                    break
    log(f"  outline twins identified: {found}")
    return found


INSPECTED = DECODER / "inspected.json"


_VARIANT_REG: dict | None = None


def variant_name(font: str, gid: int, evidence: str) -> str:
    """The stream's name for the glyph an inspected entry describes.

    An entry names the font as the PDF does; the stream names a design that
    differs from the first registered one ``font~k``.  The entry's evidence
    begins with the slug of the file it was read from, and the registry
    (``glyph-variants.json``) says which design that file draws for the id."""
    global _VARIANT_REG
    if "~" in font:
        return font
    if _VARIANT_REG is None:
        path = ISLAMWEB / "decoder" / "glyph-variants.json"
        _VARIANT_REG = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    designs = _VARIANT_REG.get(f"{font}:{gid}", [])
    if len(designs) < 2:
        return font
    m = re.match(r"([a-z]+) p\d", evidence)
    if not m:
        return font
    for k, d in enumerate(designs):
        if m.group(1) in d["files"]:
            return font if k == 0 else f"{font}~{k}"
    return font


def inspected(T: Tables, log=print) -> int:
    """Entries read off rendered crops and recorded by hand in ``inspected.json``.

    Each entry names the glyph, its reading, who read it and from which page,
    so the one step that is not mechanical is at least on the record."""
    if not INSPECTED.exists():
        return 0
    n = 0
    T.words = []
    for e in json.loads(INSPECTED.read_text(encoding="utf-8"))["entries"]:
        if e["kind"] == "word":
            # a run of words as the glyphs decode on one page of one file, and what the page prints
            T.words.append({k: e[k] for k in ("file", "page", "reads", "text", "by", "evidence") if k in e})
            n += 1
            continue
        g = (variant_name(e["font"], e["gid"], e.get("evidence", "")), e["gid"])
        if e["kind"] == "spread":
            # one mark glyph over a two-letter ligature: the signs of each letter, in order
            T.spread[g] = dict(span=tuple(e["marks"]), share=1.0, n=MIN_TYPES, alts=[[tuple(e["marks"]), 0]])
            T.method[("spread", g)] = {"method": "inspected", "by": e.get("by", ""), "evidence": e.get("evidence", "")}
            n += 1
            continue
        if e["kind"] in ("base", "mark", "marklike"):
            T.inspected.add(g)
        v = dict(span=e["text"], share=1.0, n=MIN_TYPES, alts=[[e["text"], 0]])
        if e["kind"] == "ligature":
            # a ligature glyph with these marks, as one string: the marks are placed in it
            T.lig[(g, tuple((f, gg) for f, gg in e.get("marks", [])))] = v
        elif e["kind"] == "context":
            marks = tuple((f, gg) for f, gg in e.get("marks", []))
            prev = tuple(e["prev"]) if e.get("prev") else None
            T.ctx[(prev, g, marks)] = v
        elif e["kind"] == "pair":
            prev = (variant_name(e["prev"][0], e["prev"][1], e.get("evidence", "")), e["prev"][1])
            T.pairs[(prev, g)] = e["text"]
            T.method[("pair", (prev, g))] = {"method": "inspected", "by": e.get("by", ""), "evidence": e.get("evidence", "")}
            n += 1
            continue
        elif e["kind"] == "base":
            T.base[g] = v
        elif e["kind"] == "mark":
            T.mark[g] = v
            T.base.pop(g, None)
            if not g[0].startswith(MARK_FONTS):
                T.marklike.add(g)          # a sign in a letter font attaches to the letter before it
        else:
            T.marklike.add(g)
            T.mark.pop(g, None)
            T.base.pop(g, None)
        T.method[(e["kind"], g)] = {"method": "inspected", "by": e.get("by", ""), "evidence": e.get("evidence", "")}
        n += 1
    log(f"  inspected entries applied: {n}")
    return n


def _respan(v: dict, f) -> None:
    span = v["span"]
    v["span"] = tuple(f(p) for p in span) if isinstance(span, tuple) else f(span)


def dot_shapes(T: Tables, log=print) -> None:
    """The dot under a letter is drawn two ways: filled, and as an open ring.

    The documents' legends name two phenomena, imālah and taqlīl, and the
    glyphs differ in outline: one contour, or two (a ring).  The filled dot is
    written U+065C, as the Shuʿbah and Warsh releases write theirs; the open
    one U+06EA, as the Dūrī and Sūsī releases write theirs.  That a dot stands
    under the letter comes from the alignment or from ``inspected.json``; only
    its shape is read here, from the outline registry the extractor keeps."""
    reg_path = ISLAMWEB / "decoder" / "glyph-variants.json"
    reg = json.loads(reg_path.read_text(encoding="utf-8")) if reg_path.exists() else {}

    def contours(g: Key):
        family, _, k = g[0].partition("~")
        designs = reg.get(f"{family}:{g[1]}", [])
        k = int(k) if k else 0
        return designs[k]["design"][0] if k < len(designs) else None

    filled = ring = 0
    for tab in (T.mark, T.base):
        for g, v in tab.items():
            if isinstance(v["span"], str) and v["span"] and set(v["span"]) <= IMALAH_DOTS:
                n = contours(g)
                v["span"] = "۪" if n == 2 else "ٜ"
                ring += n == 2
                filled += n != 2
    log(f"  dots under a letter: {filled} filled glyphs (U+065C), {ring} open (U+06EA)")


def sukun_signs(T: Tables, kf_all: dict, log=print) -> None:
    """Tell the sukūn from the ring over a silent letter, entry by entry.

    The documents draw two signs — the head of a khāʾ over a letter that is
    not vowelled (تَعْلَمُونَ) and a ring over a letter that is not read
    (قَالُواْ) — and the table learns both as U+0652, because the targets are
    folded before learning (the Qālūn and Warsh releases have one codepoint for
    their sukūn).  The Ḥafṣ and Shuʿbah releases write the two as U+06E1 and
    U+0652.  Every word of every document that decodes to a word of those two
    releases is asked which of the two each of its sukūn-writing entries wrote;
    an entry writes the head when the votes say so, and stays U+0652 otherwise.

    An inspected entry marked ``"ring": true`` had its outline measured and is not
    voted on: the documents set the ring over the hāʾ of يَتَسَنَّهْ that falls in
    connected reading, where the two releases write a sukūn for their own reading."""
    measured = {("mark", (e["font"], e["gid"]))
                for e in json.loads((DECODER / "inspected.json").read_text(encoding="utf-8"))["entries"]
                if e.get("ring")}
    forms = defaultdict(set)
    for key in ("hafs", "shubah"):
        for _s, _a, t in kf_all[key]:
            for w in t.split():
                forms[light(w)].add(tuple(c for c in w if c in "ْۡ"))
    table = T.as_hqpb()
    votes: dict = defaultdict(Counter)
    seen = set()
    for slug in list(CALIBRATION) + list(TARGETS):
        _st, toks = stream_words(slug)
        for t in toks:
            if t["kind"] != "w":
                continue
            trace: list = []
            d = hqpb.decode_word(t["glyphs"], table, trace).text
            ents = [e for e, txt in trace for _ in range(txt.count("ْ"))]
            seen.update(ents)
            f = forms.get(light(d))
            if not f or len(f) != 1:
                continue
            form = next(iter(f))
            if len(form) != len(ents) or d.count("ْ") != len(ents):
                continue
            for e, c in zip(ents, form):
                votes[e][c] += 1
    where = {"mark": T.mark, "base": T.base, "ligature": T.lig, "context": T.ctx, "spread": T.spread}
    heads = rings = 0
    unvoted = []
    for e in sorted(seen, key=str):
        kind, key = e
        v = where[kind].get(key)
        if v is None:
            continue
        if e in measured:
            rings += 1
            continue
        c = votes.get(e)
        text = "".join(v["span"]) if isinstance(v["span"], tuple) else v["span"]
        if c:
            head = c["ۡ"] > c["ْ"]
        else:
            # no word of the two releases shows it: a sign drawn in one glyph with a vowel
            # is the sukūn of a ligature's letter, as every voted one is; a lone one is listed.
            # A reading that already writes the head beside a ring was read sign by sign
            # (a whole word in one glyph: لَأُاْقۡسِمُ) and keeps both as read
            head = len(text) > 1 and "ۡ" not in text
            unvoted.append([kind, str(key)])
        if head:
            _respan(v, lambda s: s.replace("ْ", "ۡ"))
            heads += 1
        else:
            rings += 1
    log(f"  sukūn: {heads} entries write the head (U+06E1), {rings} the ring (U+0652); {len(unvoted)} without a vote: {unvoted[:8]}")


# --------------------------------------------------------------------------
# scoring
# --------------------------------------------------------------------------

def held_out_lexicon(kf_all: dict, key: str) -> dict[str, str]:
    """The ى/ي lexicon the build applies, built here without the riwāyah being scored."""
    return hqpb.yeh_lexicon(w for k, ayahs in kf_all.items() if k != key
                            for _s, _a, t in ayahs for w in light(t).split())


# What a document and the release of the same riwāyah may differ in without either
# being misread.  The documents are one hand's typing in the Ḥafṣ family's notation;
# the Qālūn and Warsh releases are in the Maghribī notation, and no release was made
# from these documents.  Each rule below is one such difference, seen in the glyphs
# (the sign is drawn, or it is not) and not in the decoder; each is applied to both
# texts, and the calibration record counts the words every rule accounts for.
_STRIP_WAQF = str.maketrans("", "", "".join(hqpb.WAQF))
CONVENTIONS = [
    ("waqf",
     "Waqf signs. The documents print the Ḥafṣ set (ۖ ۗ ۚ ۛ ۘ) where their source placed them; the Warsh release "
     "prints none, the Qālūn release one sign (ۖ) for every pause and at every āyah end, and the Shuʿbah release "
     "places some of them differently.",
     lambda w: w.translate(_STRIP_WAQF)),
    ("wasl",
     "The waṣl alef. The documents draw the sign on every ٱ; the Warsh and Qālūn releases write a plain alef after "
     "a prefix (بِاللَّهِ) and add the vowel the word begins with (ٱَذْكُرُواْ).",
     lambda w: re.sub("\u0671[\u064e\u064f\u0650]?", "\u0627", w)),
    ("lam-shaddah",
     "The lām of ٱلَّذِي, ٱلَّتِي, ٱلَّيْل. The documents print its shaddah and fatḥah; the Warsh and Qālūn releases leave the lām bare.",
     lambda w: re.sub("([\u0671\u0627\u0644]\u0650?\u0651?\u0644)\u064e\u0651", "\\1", w)),
    ("idgham",
     "Nūn sākinah and tanwīn before the letters of idghām. The Warsh and Qālūn releases write the sukūn on the nūn "
     "and a shaddah on the next word's first letter (مَنْ يَّقُولُ); the documents write neither (مَن يَقُولُ).",
     lambda w: re.sub("^([^\u064b-\u0652]?[\u064b-\u0650]*)\u0651", "\\1", re.sub("(?<=[\u0646\u0645])\u0652$", "", w))),
    ("sajdah",
     "The word of a sajdah. The releases mark it with U+06E4; the documents draw a line over it, which is not a glyph.",
     lambda w: w.replace("\u06e4", "")),
    ("silent-alef",
     "The ring over a letter that falls in connected reading (أَنَا۠). The documents print it; the Warsh and Qālūn releases do not.",
     lambda w: w.replace("\u06e0", "")),
    ("yeh-under-dagger",
     "The yāʾ that seats a dagger alef. One dotless glyph in the documents, written ى here; the Warsh and Qālūn releases write ي inside a word (هَدَيٰكُمْ).",
     lambda w: w.replace("\u064a\u0670", "\u0649\u0670")),
    ("imalah-dot",
     "The dot under a letter. The documents draw two, a filled one written U+065C and an open one written U+06EA; "
     "the Warsh and Shuʿbah releases write U+065C for theirs, the Dūrī and Sūsī releases U+06EA.",
     lambda w: w.replace("\u06ea", "\u065c")),
    ("hamzah-below",
     "A hamzah that carries a kasrah on the line. The documents draw it above the stroke; the Warsh and Qālūn releases write U+0655, below.",
     lambda w: w.replace("\u0655", "\u0654")),
    ("dagger-alef",
     "Alef written in full or as a dagger. The documents and the releases choose differently in some words (ٱلْغَمَٰمَ / ٱلْغَمَامَ); the letter read is the same.",
     lambda w: re.sub("(?<![\u0649\u0648\u064a])\u0670", "\u0627", w)),
]


def conventions_folded(word: str, skip: str | None = None) -> str:
    for name, _why, f in CONVENTIONS:
        if name != skip:
            word = f(word)
    return unicodedata.normalize("NFC", word)


def explain(document: str, release: str) -> list[str] | None:
    """The conventions that account for a mismatch, or None when they do not.

    Every rule is applied to both words; if that makes them equal, the rules
    named are the ones without which they would still differ."""
    if conventions_folded(document) != conventions_folded(release):
        return None
    return [name for name, _why, _f in CONVENTIONS
            if conventions_folded(document, skip=name) != conventions_folded(release, skip=name)] or ["combined"]


def score(slug: str, key: str, T: Tables, kf: list, lexicon: dict | None = None) -> dict:
    """Agreement of a decoded calibration file with the KFGQPC release of its riwāyah.

    Three figures per file.  ``rasm_agreement``: the words whose skeleton is the
    release's.  ``exact_light_agreement``: the words identical to the release,
    sign for sign, in the table's notation.  ``conventions_agreement``: the words
    identical once the declared differences of hand (``CONVENTIONS``) are
    applied to both — and every word still different after that is listed, by
    sūrah and word, in ``residual``."""
    import difflib
    table = T.as_hqpb()
    st = hqpb.load_stream(ISLAMWEB / slug / "glyphs.json.gz")
    surahs = hqpb.decode_stream(st, table)
    if lexicon:
        hqpb.apply_yeh(surahs, lexicon)
    for s in surahs:
        # the decoded text keeps the documents' two sukūn signs; the releases are compared folded
        s.words = [w if w in (hqpb.AYAH_SIGN, hqpb.HIZB) else light(w) for w in s.words]
    ref = defaultdict(list)
    for s, a, t in kf:
        if a > 0:
            ref[s].extend(light(t).split())
    tot = eq_rasm = eq_light = eq_conv = 0
    unk_words = 0
    unknown = Counter()
    by_rule = Counter()
    residual = []
    for s in surahs:
        # ۞ is a sign, not a word; the documents set it where the line allows
        words = [w for w in s.words if w not in (hqpb.AYAH_SIGN, hqpb.HIZB)]
        unk_words += sum(hqpb.UNKNOWN in w for w in words)
        unknown.update(s.unknown)
        R = [w for w in ref.get(s.index, []) if w != hqpb.HIZB]
        sm = difflib.SequenceMatcher(None, [normalize.rasm(w) for w in R], [normalize.rasm(w) for w in words], autojunk=False)
        tot += len(R)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                eq_rasm += i2 - i1
            if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
                for n, (a, b) in enumerate(zip(R[i1:i2], words[j1:j2])):
                    if a == b:
                        eq_light += 1
                        eq_conv += 1
                        continue
                    why = explain(b, a)
                    if why is None:
                        residual.append({"surah": s.index, "word": i1 + n + 1, "release": a, "document": b})
                    else:
                        eq_conv += 1
                        for name in why:
                            by_rule[name] += 1
            else:
                # words one text has and the other has not, or runs of unequal length
                residual.append({"surah": s.index, "word": i1 + 1, "release": " ".join(R[i1:i2]), "document": " ".join(words[j1:j2])})
    return dict(slug=slug, against=key, words=tot, rasm_agreement=round(eq_rasm / tot, 4),
                exact_light_agreement=round(eq_light / tot, 4),
                conventions_agreement=round(eq_conv / tot, 4),
                words_explained_by_convention=dict(by_rule.most_common()),
                residual_words=len(residual), residual=residual,
                words_with_unknown_glyph=unk_words,
                unknown_glyphs=[{"font": f, "gid": g, "n": n} for (f, g), n in unknown.most_common()])


def silent_glyphs(slug: str, table: hqpb.Table) -> list[dict]:
    """The glyphs of a file the table reads as nothing, with how often each is drawn.

    A glyph read as nothing is a sign left out of the text, and nothing else
    reports it: the waqf signs of every document were dropped this way while
    every check passed.  Listed per file so that each omission is on the record
    and can be looked at — a space glyph, a kashida and a seat stroke belong
    here; a sign does not."""
    st = hqpb.load_stream(ISLAMWEB / slug / "glyphs.json.gz")
    fonts = st["fonts"]
    n = Counter()
    for page in st["pages"]:
        for line in page["lines"]:
            for t in line:
                if t["k"] != "w":
                    continue
                for f, gid, *_rest in t["g"]:
                    k = (fonts[f], gid)
                    if table.mark.get(k) == "" or (k in table.marklike and k not in table.mark):
                        n[k] += 1
    return [{"font": f, "gid": g, "n": c} for (f, g), c in n.most_common()]


def coverage(slug: str, T: Tables) -> dict:
    table = T.as_hqpb()
    st = hqpb.load_stream(ISLAMWEB / slug / "glyphs.json.gz")
    surahs = hqpb.decode_stream(st, table)
    unknown = Counter()
    words = unk_words = 0
    for s in surahs:
        for w in s.words:
            if w == hqpb.AYAH_SIGN:
                continue
            words += 1
            unk_words += hqpb.UNKNOWN in w
        unknown.update(s.unknown)
    return dict(slug=slug, surahs=len(surahs), ayahs=sum(w == hqpb.AYAH_SIGN for s in surahs for w in s.words),
                words=words, words_with_unknown_glyph=unk_words,
                unknown_glyphs=[{"font": f, "gid": g, "n": n} for (f, g), n in unknown.most_common()],
                printed_number_slips=len(hqpb.printed_number_slips(surahs)))


# --------------------------------------------------------------------------

def main(argv):
    log = lambda *a: print(*a, flush=True)
    kf_all = kfgqpc_texts()
    if "--holdout" in argv:
        for held in CALIBRATION:
            pairs = []
            for slug, key in CALIBRATION.items():
                if slug != held:
                    pairs.extend(calibration_pairs(slug, kf_all[key]))
            log(f"== hold out {held}")
            T = train(pairs, log=log)
            r = score(held, CALIBRATION[held], T, kf_all[CALIBRATION[held]])
            log(f"   rasm {r['rasm_agreement']}  exact {r['exact_light_agreement']}  unknown-words {r['words_with_unknown_glyph']}")
        return
    pairs = []
    for slug, key in CALIBRATION.items():
        pairs.extend(calibration_pairs(slug, kf_all[key]))
    log("== learning from Qālūn, Shuʿbah, Warsh")
    # what was read off the page is known from the first round: a sign the stream
    # counts as a letter (the bold imālah dot, the ṣilah wāw) otherwise takes the
    # letter beside it in the first alignment, and the letter's glyph is then
    # "read" as nothing in that company
    T = Tables()
    inspected(T, log=lambda *a: None)
    T = train(pairs, T, log=log, learn_inline=True)
    T.joins = word_edge_forms(CALIBRATION, {k: v for k, v in T.as_hqpb().base.items() if v})
    log(f"  word-edge forms: {len(T.joins['never_final'])} glyphs never end a word, {len(T.joins['never_initial'])} never begin one")
    log("== identifying target-only glyphs across the KFGQPC riwāyāt")
    T = identify(T, kf_all, log=log)
    log("== what alignment left: the inspected table, then outline twins of what is known")
    inspected(T, log=log)
    still = set()
    for slug in TARGETS:
        still.update((u["font"], u["gid"]) for u in coverage(slug, T)["unknown_glyphs"])
    # a design variant read from fewer than MIN_TYPES words is as good as unread: if
    # the same design is known under another name, that reading is the better evidence
    for tab in (T.base, T.mark):
        still.update(g for g, v in tab.items() if v["n"] < THIN)
    if still:
        twins(T, still, log=log)
    log("== signs told apart by what the glyph draws: the dot under a letter, the sukūn")
    dot_shapes(T, log=log)
    sukun_signs(T, kf_all, log=log)
    DECODER.mkdir(parents=True, exist_ok=True)
    table = T.to_json()
    (DECODER / f"table-v{TABLE_VERSION}.json").write_text(json.dumps(table, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    log(f"table: {len(table['entries'])} entries, {len(table['context'])} context rules, {len(table['ligatures'])} ligatures")
    cal = {"table": f"table-v{TABLE_VERSION}.json",
           "conventions": [{"name": name, "what": why} for name, why, _f in CONVENTIONS],
           "calibration": {}, "compared": {}, "targets": {},
           # glyphs the evidence does not settle: listed with their readings so the
           # next revision of the table can be argued from data
           "contested": sorted(
               [dict(font=g[0], gid=g[1], kind=kind, types=v["n"], share=round(v["share"], 3),
                     readings=[[sp, k] for sp, k in v["alts"]])
                for kind, tab, bar in (("base", T.base, KNOWN), ("mark", T.mark, KNOWN_MARK))
                for g, v in tab.items() if not accepted(v, bar) and v["n"] >= MIN_TYPES],
               key=lambda e: -e["types"])}
    for slug, key in CALIBRATION.items():
        # scored as the build publishes: with the ى/ي lexicon, built without this riwāyah's own text
        cal["calibration"][slug] = score(slug, key, T, kf_all[key], held_out_lexicon(kf_all, key))
        c = cal["calibration"][slug]
        c["glyphs_read_as_nothing"] = silent_glyphs(slug, T.as_hqpb())
        log(f"  {slug}: rasm {c['rasm_agreement']} exact {c['exact_light_agreement']} under conventions {c['conventions_agreement']} "
            f"residual {c['residual_words']} {c['words_explained_by_convention']}")
    for slug, key in COMPARED.items():
        # not learned from: the same measure, on a document the table never saw paired with its text
        c = cal["compared"][slug] = score(slug, key, T, kf_all[key], held_out_lexicon(kf_all, key))
        log(f"  {slug} (not learned from): rasm {c['rasm_agreement']} exact {c['exact_light_agreement']} under conventions "
            f"{c['conventions_agreement']} residual {c['residual_words']} {c['words_explained_by_convention']}")
    for slug in TARGETS:
        cal["targets"][slug] = coverage(slug, T)
        cal["targets"][slug]["glyphs_read_as_nothing"] = silent_glyphs(slug, T.as_hqpb())
        c = cal["targets"][slug]
        log(f"  {slug}: surahs {c['surahs']} ayahs {c['ayahs']} words {c['words']} words-with-unknown {c['words_with_unknown_glyph']} distinct-unknown {len(c['unknown_glyphs'])} slips {c['printed_number_slips']}")
    (DECODER / "calibration.json").write_text(json.dumps(cal, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
