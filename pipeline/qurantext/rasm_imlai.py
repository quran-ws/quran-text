"""Word-level imlāʾī, for the one release that supplies it.

The Ḥafṣ v2 release carries an ``aya_text_emlaey`` column — the same āyāt in
plain modern spelling.  No other package has it.  So imlāʾī is published for
Ḥafṣ and for nobody else, and it is never generated: deriving it by rule for the
other six would be this project asserting a spelling no source states.

The column is per āyah, so it has to be brought down to the word.  That is not
a re-export and it has not been attempted here before, so it is done
conservatively and every step is checked:

* Strip the āyah-number glyph and the standalone ۞ / ۩ from the ʿUthmānī side,
  since neither is a word.  **6,175 of 6,236 āyāt** then hold exactly as many
  imlāʾī tokens as ʿUthmānī ones, and map across position for position.
* In the remaining **61**, imlāʾī always has *more* tokens, never fewer, because
  it writes as two words what the ʿUthmānī line writes as one — ``أَوَلَا`` for
  ``أو لا``.  Those are matched on the dotted skeleton and the extra tokens are
  joined with a space, so ``e`` is always one string per word.
* The Ḥafṣ text of record is the 2026 ``.docx``, not this 2022 CSV, and the two
  tokenise differently in a few places.  The last hop aligns the CSV's tokens
  onto the word index on the rasm, the same key the muṣḥafs themselves are aligned
  on.

A word the chain cannot resolve gets no ``e`` field at all, and the count of
those is reported by the build.  An absent spelling is recoverable; a guessed
one is not.
"""

from __future__ import annotations

import difflib
import re
from collections import defaultdict

from . import chars
from .build import Word
from .normalize import pointed, rasm
from .sources import Riwayah
from .tokenize import tokenize_ayah

#: Symbols that stand between words rather than being part of one.
_STANDALONE = (chars.RUBU_AL_HIZB, chars.SAJDAH)

#: The āyah number that closes each āyah of the CSV: one glyph of the Arabic
#: presentation forms.  Counted as a word it makes an āyah whose imlāʾī writes one
#: word as two (أو لم for أَوَلَمۡ) look paired, and shifts every word after it.
_AYAH_NUMBER = re.compile("[\ufb50-\ufdff]+")


def _rasm_uthmani_tokens(text: str) -> list[str]:
    for sym in _STANDALONE:
        text = text.replace(sym, " ")
    return [t for t in text.split() if not _AYAH_NUMBER.fullmatch(t)]


def _pair(uth: list[str], iml: list[str]) -> list[str] | None:
    """One imlāʾī string per ʿUthmānī token, or ``None`` if they cannot be paired.

    Equal counts pair by position.  Where imlāʾī has more tokens, the extra ones
    are attached to the ʿUthmānī word whose skeleton they continue, which is
    decided by matching skeletons rather than by counting.
    """
    if len(uth) == len(iml):
        return iml
    if len(iml) < len(uth):
        return None

    matcher = difflib.SequenceMatcher(
        a=[_skeleton(t) for t in uth], b=[_skeleton(t) for t in iml],
        autojunk=False)
    out: list[str | None] = [None] * len(uth)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            for off in range(i2 - i1):
                out[i1 + off] = iml[j1 + off]
        elif tag == "replace" and i2 - i1 == 1:
            # One ʿUthmānī word written as several imlāʾī ones.
            out[i1] = " ".join(iml[j1:j2])
        elif tag == "replace" and i2 - i1 == j2 - j1:
            for off in range(i2 - i1):
                out[i1 + off] = iml[j1 + off]
        else:
            return _pair_one_split(uth, iml)
    return _pair_one_split(uth, iml) if any(x is None for x in out) else out


def _pair_one_split(uth: list[str], iml: list[str]) -> list[str] | None:
    """The pairing when imlāʾī has one token too many and exactly one ʿUthmānī word is
    the join of two of its tokens (هَٰٓأَنتُمۡ, «ها أنتم»), compared without alifs, which the
    two spellings differ on.  ``None`` unless a single place fits."""
    if len(iml) != len(uth) + 1:
        return None

    def bare(token: str) -> str:
        return _skeleton(token).replace("ا", "")

    fits = [k for k in range(len(uth)) if bare(uth[k]) == bare(iml[k] + iml[k + 1])
            and all(bare(u)[:1] == bare(t)[:1] for u, t in zip(uth, iml[:k] + [""] + iml[k + 2:]) if t)]
    if len(fits) != 1:
        return None
    k = fits[0]
    return iml[:k] + [iml[k] + " " + iml[k + 1]] + iml[k + 2:]


def _skeleton(token: str) -> str:
    """A comparison key both spellings can reach: dots kept, vowels dropped."""
    return pointed(token).replace("ٱ", "ا").replace("أ", "ا").replace("إ", "ا")


def derive(words: list[Word], riwayah: Riwayah) -> tuple[dict[int, str], dict]:
    """``word id -> imlāʾī``, with a report of what could not be mapped.

    Asked of every riwāyah and answered for the one that can answer.  Having a
    v2 release is not enough — Warsh, Qālūn, Dūrī and Sūsī all have one, and
    none of them carries the column — so the test is whether the column holds
    anything, not whether it exists.
    """
    if not any((m.get("emlaey") or "").strip() for m in riwayah.meta.values()):
        return {}, {"available": False,
                    "reason": "release carries no imlāʾī column"}

    key = riwayah.key
    by_ayah: dict[tuple[int, int], list[Word]] = defaultdict(list)
    for w in words:
        if key in w.forms and key not in w.continuation:
            by_ayah[(w.surah, w.ayah[key])].append(w)

    out: dict[int, str] = {}
    unpaired = unaligned = 0
    joined = 0
    for (surah, ayah), meta in riwayah.meta.items():
        emlaey = (meta.get("emlaey") or "").split()
        source = riwayah.crosscheck.get((surah, ayah))
        target = by_ayah.get((surah, ayah))
        if not emlaey or not source or not target:
            continue

        uth = _rasm_uthmani_tokens(source)
        paired = _pair(uth, emlaey)
        if paired is None:
            unpaired += 1
            continue
        if len(emlaey) != len(uth):
            joined += 1

        # The CSV is a different release from the text of record; align on rasm.
        csv_toks = tokenize_ayah(surah, ayah, " ".join(uth))
        if len(csv_toks) != len(paired):
            unaligned += 1
            continue
        matcher = difflib.SequenceMatcher(
            a=[t.rasm for t in csv_toks], b=[rasm(w.forms[key]) for w in target],
            autojunk=False)
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag != "equal":
                # the CSV joins what the text of record writes as two words (مَالِيَ for
                # مَا لِيَ), and the imlāʾī has the two
                parts = paired[i1].split() if i2 - i1 == 1 else []
                if len(parts) == j2 - j1 and csv_toks[i1].rasm == "".join(
                        rasm(w.forms[key]) for w in target[j1:j2]):
                    for off, part in enumerate(parts):
                        out[target[j1 + off].id] = part
                    continue
                unaligned += 1
                continue
            for off in range(i2 - i1):
                out[target[j1 + off].id] = paired[i1 + off]

    return out, {
        "available": True,
        "source": riwayah.crosscheck_source,
        "column": "aya_text_emlaey",
        "words_mapped": len(out),
        "ayahs_needing_join": joined,
        "ayahs_unpaired": unpaired,
        "ayahs_unaligned": unaligned,
        "note": "imlāʾī is published only where a release supplies it; it is "
                "never derived by rule",
    }
