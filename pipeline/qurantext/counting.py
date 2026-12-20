"""Which counting system each edition follows, and what it does at points of khilāf.

An āyah count is not a property of the riwāyah.  It is a property of the
**edition**, and there is a level in between:

* a **counting system** — one of the six madhhabs of ʿadd al-āy, as the
  classical sources define it: المدني الأول, المدني الأخير, المكي, البصري,
  الدمشقي, الكوفي;
* a **transmission within the system** — the system reached us through more
  than one authority, and at some points they differ: Abū Jaʿfar and Shayba
  differ at 3:92, 3:97, 37:167, 67:9, 80:24 and 81:26 inside the First Madani;
* an **edition** — one printing declares a system and, at the points of khilāf
  inside it, follows one authority, a stated rule, or sets them aside.

Three KFGQPC printings of the Dūrī muṣḥaf carry two different āyah divisions
and three different colophons.  None of that is an error; it is the third level
doing its job, and a string cannot hold it.  So ``mushaf.counting`` is a block:
the system, **derived** by comparing the edition's own ``ayah_starts`` to each
system's boundaries; what the edition declares about itself; and every point
where the sources record a disagreement inside that system, with what this
edition does there and whose position that is.  Whatever is left over — an
āyah end where the edition differs from the system and no source records a
khilāf — is ``unexplained``, and the build fails on any that is not already an
acknowledged open finding.

The boundaries come from `qiraat-ayah-map <https://github.com/quranpedia/qiraat-ayah-map>`_,
vendored at a pinned commit under ``sources/counting/``; the khilāf inside a
system, which that repository does not yet model, is this repository's overlay
``sources/counting/khilaf.json``, cited point by point.

The derived system answers "what does this edition print".  It is not the
answer to "what count is this qāriʾ associated with" — Abū ʿAmr is Baṣrī, and
his two printed muṣḥafs here measure onto First Madani.  Both answers are in
the block, as ``system`` and ``system_associated_with_qari``, with
``differs_from_association`` saying when they part company, so joining this
repository to one that publishes the association alone cannot silently produce
a contradiction.  ``system_printed`` is the derived system again under the name
that says what it measures; qiraat-ayah-map publishes the same two questions
under the same two words, so a join can be written against either side.

A printed count is a statement about one package, never about a muṣḥaf in
general, so the block names the package and release year it was measured from in
``measured_from``.  Dūrī is measured from the 2022 ``UthmanicDouri_V20.zip``
while the other six are on 2026 v3.0 releases, and a later KFGQPC release of it
has to be measured again rather than assumed to print the same count.
"""

from __future__ import annotations

import hashlib
import json
import unicodedata
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

from . import paths, stamp
from .build import DATA, ORDER, Word, ayah_ends
from .sources import TIER1

COUNTING_DIR = paths.SOURCES / "counting"
PRIMITIVES = COUNTING_DIR / "book-boundary-primitives.json"
SYSTEMS = COUNTING_DIR / "counting-systems.json"
KHILAF = COUNTING_DIR / "khilaf.json"
QIRAAT = COUNTING_DIR / "qiraat.json"
OPEN_FINDINGS = COUNTING_DIR / "open-findings.json"
DECLARED = COUNTING_DIR / "declared.json"
UPSTREAM = {
    "repository": "https://github.com/quranpedia/qiraat-ayah-map",
    "commit": "076255281ec6f76241d7e901e27072733d02a18d",
}

#: The upstream build resolves an anchor that occurs twice in its āyah to the
#: first occurrence for an internal point and the last for an end, with this
#: one exception.  Mirrored so the two repositories place the same boundary.
OCCURRENCE_OVERRIDES = {(7, 38, "internal", "النار"): 2}


# --------------------------------------------------------------------------
# data
# --------------------------------------------------------------------------

def _load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


#: The English name of each system, from the Quran.ws terminology registry
#: ``registries/ayah_numbering.tsv``.  The vendored upstream file names the six
#: schools after their cities in English; those are the same schools under other
#: names, and this repository publishes the standard's.
SYSTEM_NAMES_EN = {
    "madani-first": "First Madani Numbering",
    "madani-last": "Last Madani Numbering",
    "makki": "Makki Numbering",
    "kufi": "Kufi Numbering",
    "basri": "Basri Numbering",
    "dimashqi": "Dimashqi Numbering",
}


@lru_cache(maxsize=None)
def systems() -> dict[str, dict]:
    raw = _load(SYSTEMS)
    return {k: {**v, "name_en": SYSTEM_NAMES_EN[k]}
            for k, v in raw.items() if isinstance(v, dict) and "name_ar" in v}


@lru_cache(maxsize=None)
def system_order() -> list[str]:
    return list(_load(PRIMITIVES)["_counting_system_order"])


def _anchor(rec: dict) -> tuple[int, int, str, str]:
    return rec["surah"], rec["ayah"], rec["kind"], rec["word"]


@lru_cache(maxsize=None)
def points() -> dict[tuple[int, int, str, str], dict]:
    """Every disputed boundary, keyed by anchor, with the vendored ``counted_by``
    and this repository's corrections and khilāf applied."""
    out: dict[tuple, dict] = {}
    prim = _load(PRIMITIVES)
    for surah, ayahs in prim["surahs"].items():
        for ayah, rec in ayahs.items():
            if "end" in rec:
                p = rec["end"]
                out[(int(surah), int(ayah), "end", p["word"])] = {
                    "counted_by": set(p["counted_by"]), "khilaf": {}}
            for p in rec.get("internal", []):
                out[(int(surah), int(ayah), "internal", p["word"])] = {
                    "counted_by": set(p["counted_by"]), "khilaf": {}}

    overlay = _load(KHILAF)
    for c in overlay["system_corrections"]:
        key = _anchor(c)
        if key not in out:
            raise ValueError(f"system_corrections names an unknown point {key}")
        (out[key]["counted_by"].add if c["counted"] else out[key]["counted_by"].discard)(c["system"])
    for k in overlay["khilaf"]:
        key = _anchor(k)
        if key not in out:
            raise ValueError(f"khilaf.json names an unknown point {key}")
        src = k.get("source", {})
        # ``source_default`` describes one book.  An entry that names its own
        # ``work`` is citing a different one, so it inherits nothing — otherwise
        # that book's editor would travel onto another author's title.
        base = {} if "work" in src else dict(overlay["source_default"])
        out[key]["khilaf"][k["system"]] = {
            "authorities": dict(k["authorities"]),
            "source": {**base, **src},
        }
    return out


@lru_cache(maxsize=None)
def authorities() -> dict[str, dict]:
    return dict(_load(KHILAF)["authorities"])


@lru_cache(maxsize=None)
def open_findings() -> list[dict]:
    return list(_load(OPEN_FINDINGS)["findings"])


@lru_cache(maxsize=None)
def declared() -> dict[str, dict | None]:
    return dict(_load(DECLARED)["declared"])


#: This repository's muṣḥaf keys are the rāwī keys of the vendored
#: ``qiraat.json``, but for one spelling.
RAWI_KEYS = {"shubah": "shuba"}


def attributed_system_id(qari: str, record: dict) -> str:
    """The counting system ``qiraat.json`` attributes to one qāriʾ.

    Upstream renamed ``counting_system`` to
    ``counting_system_associated_with_qari`` for exactly the reason this module
    exists: the old name could be read as the count a muṣḥaf prints, which it
    never was.  Either name is accepted so that re-vendoring across that rename
    changes nothing published here, and a record carrying neither fails loudly
    rather than silently losing an attribution.
    """
    for field in ("counting_system_associated_with_qari", "counting_system"):
        if field in record:
            return record[field]
    raise ValueError(
        f"{QIRAAT.name} gives {qari!r} no counting system under either "
        f"counting_system_associated_with_qari or counting_system")


@lru_cache(maxsize=None)
def association() -> dict[str, dict]:
    """muṣḥaf key -> the qāriʾ, and the counting system he is *associated with*.

    That association is a fact about the qāriʾ, not about any printing: it is
    what «قراءة أبي عمرو البصري» leads a reader to expect, and it is the only
    counting field `qiraat-ayah-map <https://github.com/quranpedia/qiraat-ayah-map>`_
    exposes.  It is **not** what :func:`derive` measures, which is the system
    the edition in ``sources/`` actually prints onto — the two answer different
    questions and for Dūrī and Sūsī they give different answers.  Both are
    published side by side so that difference is a value a consumer can read
    rather than a discrepancy they have to discover (issue #15).
    """
    by_rawi: dict[str, dict] = {}
    for qari, q in _load(QIRAAT).items():
        system = attributed_system_id(qari, q)
        for rawi in q["rawis"]:
            by_rawi[rawi] = {"qari": qari, "system": system}
    by_key = by_rawi | {key: by_rawi[rawi] for key, rawi in RAWI_KEYS.items()}
    # a second muṣḥaf of a rāwī (``<rāwī>-islamweb``) is his as much as the first
    from .sources import REGISTRY
    return by_key | {s.key: by_key[s.rawi] for s in REGISTRY if s.rawi}


def associated_system(key: str) -> dict:
    """The associated system for one muṣḥaf key, with its names."""
    assoc = association().get(key)
    if assoc is None:
        raise ValueError(f"{QIRAAT.name} names no rāwī for muṣḥaf key {key!r}")
    system = assoc["system"]
    return {"qari": assoc["qari"], "system": system,
            "name_ar": systems()[system]["name_ar"],
            "name_en": SYSTEM_NAMES_EN[system]}


def provenance() -> dict:
    return {
        **UPSTREAM,
        "files": {p.name: _sha256(p) for p in (PRIMITIVES, SYSTEMS, QIRAAT)},
        "overlay": {p.name: _sha256(p) for p in (KHILAF, OPEN_FINDINGS, DECLARED)},
    }


# --------------------------------------------------------------------------
# anchors -> numbers
# --------------------------------------------------------------------------

_FOLD = {"ٱ": "ا", "أ": "ا", "إ": "ا", "آ": "ا", "ى": "ي", "ة": "ه",
         "ء": "", "ـ": "", "۞": "", "۩": ""}
_SEATS = ({"ئ": "ي", "ؤ": "و"}, {"ئ": "", "ؤ": ""})
_TABLES = [str.maketrans({**_FOLD, **seat}) for seat in _SEATS]


def fold(text: str) -> set[str]:
    """The comparison keys an anchor word and a muṣḥaf word can both reach.

    Marks and formatting characters are dropped, the hamzah in all its seats is
    dropped and the alif forms unified — close to the treatment the upstream
    build applies to its plain text.  A seated hamzah is folded both to its
    seat and to nothing (``إسرائيل`` against ``إِسۡرَٰٓءِيلَ``).
    """
    text = unicodedata.normalize("NFC", text)
    text = "".join(c for c in text
                   if not unicodedata.category(c).startswith(("M", "C")))
    return {text.translate(table) for table in _TABLES}


def loose(keys: set[str]) -> set[str]:
    """The same keys without their alifs — a second tier, for ``plain``
    writing a superscript alif out on the line where the anchor does not
    (``موسى``).  Tried only when nothing matches exactly, since it would
    otherwise let ``كثير`` match ``كثيرا``."""
    return {k.replace("ا", "") for k in keys}


def _candidates(w: Word) -> set[str]:
    return fold(w.plain) | fold(w.pointed) | fold(w.rasm_uthmani)


def _last_covered(words: list[Word], w: Word) -> int:
    """The boundary follows the printed word, so it follows the *last* number
    that word covers."""
    last = w.id
    for nxt in words[w.id:]:
        if "hafs" in nxt.continuation:
            last = nxt.id
        else:
            break
    return last


_RESOLVED: dict[int, tuple[dict, list]] = {}


def _resolve(words: list[Word]) -> tuple[dict, list]:
    if id(words) in _RESOLVED:
        return _RESOLVED[id(words)]
    by_ayah: dict[tuple[int, int], list[Word]] = defaultdict(list)
    for w in words:
        if "hafs" in w.forms and "hafs" not in w.continuation:
            by_ayah[(w.surah, w.ayah["hafs"])].append(w)
    # Only the publisher's own editions vote: a decoded tier-2 text never moves
    # the resolution of an anchor.
    edition_ends = [set(ayah_ends(words, k)) for k in TIER1]

    resolved: dict[tuple, int] = {}
    ambiguous: list[dict] = []
    for key in points():
        surah, ayah, kind, word = key
        target = fold(word)
        ws = by_ayah[(surah, ayah)]
        hits = [w for w in ws if target & _candidates(w)]
        if not hits:
            hits = [w for w in ws if loose(target) & loose(_candidates(w))]
        if not hits:
            raise ValueError(f"anchor {surah}:{ayah} {kind} «{word}» not found in Ḥafṣ")
        # An end point is the Kūfī āyah's last word by definition; an internal
        # point cannot be, so an occurrence there is not a candidate.
        if kind == "end" and ws[-1] in hits:
            hits = [ws[-1]]
        elif kind == "internal" and len(hits) > 1:
            hits = [w for w in hits if w is not ws[-1]]
        numbers = [_last_covered(words, w) for w in hits]
        if len(hits) == 1:
            resolved[key] = numbers[0]
            continue
        # The anchor occurs more than once in its āyah.  qiraat-ayah-map anchors
        # by word text and resolves this in its build by a rule (first for an
        # internal point, last for an end, one override); their issue #11 is to
        # anchor by number instead.  Until then the occurrence is the one the
        # editions actually end at — the seven files are evidence the rule is
        # not — and the rule is the fallback when no edition ends at either.
        votes = [sum(n in ends for ends in edition_ends) for n in numbers]
        if max(votes):
            taken, by = votes.index(max(votes)) + 1, "editions"
        else:
            taken, by = OCCURRENCE_OVERRIDES.get(
                key, len(hits) if kind == "end" else 1), "upstream rule"
        resolved[key] = numbers[taken - 1]
        ambiguous.append({"anchor": f"{surah}:{ayah}:{kind}:{word}",
                          "occurrences": len(hits), "taken": taken,
                          "decided_by": by, "number": resolved[key]})
    _RESOLVED[id(words)] = (resolved, ambiguous)
    return resolved, ambiguous


def resolve_anchors(words: list[Word]) -> tuple[dict[tuple, int], list[dict]]:
    """anchor -> the number the boundary follows, in Ḥafṣ's āyah.

    Returns the map and a report of every anchor that occurred more than once
    in its āyah, with the occurrence taken and what decided it — so an
    ambiguity upstream is visible here rather than silently resolved.
    """
    resolved, ambiguous = _resolve(words)
    return dict(resolved), [dict(a) for a in ambiguous]


# --------------------------------------------------------------------------
# systems and editions
# --------------------------------------------------------------------------

def system_ends(words: list[Word], anchors: dict[tuple, int]) -> dict[str, set[int]]:
    """For every system, the set of numbers after which an āyah ends."""
    kufi = set(ayah_ends(words, "hafs"))
    out: dict[str, set[int]] = {}
    for system in system_order():
        ends = set(kufi)
        for key, p in points().items():
            n = anchors[key]
            if system in p["counted_by"]:
                ends.add(n)
            else:
                ends.discard(n)
        out[system] = ends
    return out


def _edition_ends(words: list[Word], key: str) -> set[int]:
    return set(ayah_ends(words, key))


def _ayah_of(words: list[Word], key: str, n: int) -> tuple[int, int]:
    w = words[n - 1]
    return w.surah, w.ayah.get(key, 0)


def _khilaf_entry(words: list[Word], key: str, anchor: tuple, n: int,
                  counted: bool, p: dict, system: str) -> dict:
    auth = p["khilaf"][system]["authorities"]
    surah, ayah = _ayah_of(words, key, n)
    return {
        "surah": surah, "ayah": ayah, "kufi": f"{anchor[0]}:{anchor[1]}",
        "number": n, "anchor": anchor[3],
        "counted": counted,
        # A source can attest a khilāf without naming who holds each side.  The
        # lists stay present and empty so the shape never varies, and this flag
        # says which of the two situations produced them.
        "authorities_named": bool(auth),
        "follows": [a for a, v in auth.items() if v == counted],
        "against": [a for a, v in auth.items() if v != counted],
        "source": p["khilaf"][system]["source"],
    }


def derive(doc: dict, words: list[Word]) -> dict:
    """The ``counting`` block of one edition's file, from its own āyah layer."""
    key = doc["mushaf"]["key"]
    anchors, ambiguous = resolve_anchors(words)
    per_system = system_ends(words, anchors)
    mine = _edition_ends(words, key)

    distance = {s: len(mine ^ ends) for s, ends in per_system.items()}
    system = min(system_order(), key=lambda s: (distance[s], system_order().index(s)))
    diff = mine ^ per_system[system]

    khilaf, unexplained = [], []
    for anchor, p in sorted(points().items(), key=lambda kv: anchors[kv[0]]):
        n = anchors[anchor]
        if system in p["khilaf"]:
            khilaf.append(_khilaf_entry(words, key, anchor, n, n in mine, p, system))
            diff.discard(n)
    for n in sorted(diff):
        anchor = next((a for a, m in anchors.items() if m == n), None)
        surah, ayah = _ayah_of(words, key, n)
        unexplained.append({
            "surah": surah, "ayah": ayah,
            "kufi": f"{anchor[0]}:{anchor[1]}" if anchor else None,
            "number": n, "anchor": anchor[3] if anchor else None,
            "counted": n in mine,
        })

    basmalah_counted = not any(w.ayah.get(key) == 0 for w in words if w.surah == 1)
    info = systems()[system]
    stated = declared().get(key)
    assoc = associated_system(key)
    text = doc["provenance"]["text"]
    block = {
        "system": system,
        "system_name_ar": info["name_ar"],
        "system_name_en": info["name_en"],
        # ``system`` under the name that says what it measures, so this
        # repository and qiraat-ayah-map spell the same two questions the same
        # way: system_printed against system_associated_with_qari.  Same value,
        # and ``system`` is kept because consumers already read it.
        "system_printed": system,
        # Which printing this was measured from.  Printings of one muṣḥaf
        # disagree with each other — three KFGQPC Dūrī printings carry two
        # different āyah divisions — so a printed count is only ever a statement
        # about the package named here, and a newer release has to be measured
        # again rather than assumed.
        "measured_from": {"package": text["package"],
                          "release_year": text["release_year"]},
        # What the qāriʾ is associated with, beside what this edition prints.
        # A consumer joining on a counting field gets both answers here rather
        # than one from each repository and no way to tell them apart.
        "system_associated_with_qari": assoc["system"],
        "system_associated_with_qari_name_ar": assoc["name_ar"],
        "system_associated_with_qari_name_en": assoc["name_en"],
        "differs_from_association": assoc["system"] != system,
        "declared_by": stated,
        "ayah_count": len(doc["ayah_starts"]),
        "basmalah_counted": basmalah_counted,
        "khilaf": khilaf,
        "unexplained": unexplained,
        "distance_to_systems": {s: distance[s] for s in system_order()},
        "checked_against": provenance(),
    }
    if stated and stated.get("system") and stated["system"] != system:
        block["declared_disagrees"] = True
    return block


def reference_total(system: str) -> int:
    """The system's classical total, with the overlay's corrections applied."""
    total = systems()[system]["total_ayahs"]
    for c in _load(KHILAF)["system_corrections"]:
        if c["system"] == system:
            total += 1 if c["counted"] else -1
    return total


def write_counting(words: list[Word], docs: dict[str, dict]) -> dict:
    """``data/counting.json``: every system's boundaries as numbers, and the
    editions that follow each, with their khilāf resolutions alongside."""
    anchors, ambiguous = resolve_anchors(words)
    per_system = system_ends(words, anchors)
    by_anchor = {n: a for a, n in anchors.items()}

    out_systems = {}
    for system in system_order():
        info = systems()[system]
        editions = [
            {"mushaf": k, "ayah_count": d["counting"]["ayah_count"],
             "basmalah_counted": d["counting"]["basmalah_counted"],
             "system_printed": d["counting"]["system_printed"],
             "system_associated_with_qari": d["counting"]["system_associated_with_qari"],
             "differs_from_association": d["counting"]["differs_from_association"],
             "measured_from": d["counting"]["measured_from"],
             "khilaf": d["counting"]["khilaf"],
             "unexplained": d["counting"]["unexplained"]}
            for k, d in docs.items() if d["counting"]["system"] == system]
        out_systems[system] = {
            "name_ar": info["name_ar"],
            "name_en": info["name_en"],
            "reference_total": reference_total(system),
            "editions": editions,
            "khilaf_points": [
                {"kufi": f"{a[0]}:{a[1]}", "anchor": a[3], "number": anchors[a],
                 "authorities": p["khilaf"][system]["authorities"],
                 "source": p["khilaf"][system]["source"]}
                for a, p in sorted(points().items(), key=lambda kv: anchors[kv[0]])
                if system in p["khilaf"]],
            "ayah_ends": sorted(per_system[system]),
        }

    doc = {
        "format": "quran-counting",
        "format_version": "1.0",
        "generated": stamp.generated(),
        "model": "Each system lists the shared number after which every one of "
                 "its āyāt ends. The count belongs to the edition, not the "
                 "riwāyah: an edition is listed under the system its own "
                 "ayah_starts match, with what it does at every point where "
                 "the system's own authorities disagree. "
                 "system_associated_with_qari is the other question — the "
                 "system the qāriʾ is associated with, from qiraat.json — and "
                 "differs_from_association says when the two do not agree.",
        "association": {
            "description": "The counting system each qāriʾ is associated with. "
                           "A fact about the qāriʾ, not about any printing: an "
                           "edition may measure onto another system, and some "
                           "of these do.",
            "source": "qiraat-ayah-map data/qiraat.json, vendored at the commit above",
            "by_mushaf": {k: {"qari": association()[k]["qari"],
                              "system": association()[k]["system"],
                              "system_printed": d["counting"]["system"],
                              "differs": d["counting"]["differs_from_association"],
                              "measured_from": d["counting"]["measured_from"]}
                          for k, d in docs.items()},
        },
        "source": provenance(),
        "disputed_points": [
            {"kufi": f"{a[0]}:{a[1]}", "kind": a[2], "anchor": a[3], "number": n,
             "counted_by": sorted(points()[a]["counted_by"], key=system_order().index)}
            for n, a in sorted(by_anchor.items())],
        "systems": out_systems,
        "open_findings": open_findings(),
        "resolved_anchors": ambiguous,
    }
    (DATA / "counting.json").write_text(
        json.dumps(doc, ensure_ascii=False, indent=1), encoding="utf-8")
    return doc


def check_unexplained(docs: dict[str, dict]) -> list[dict]:
    """Every ``unexplained`` point must be an acknowledged open finding, and
    every acknowledged finding must still occur — a stale allowlist fails too.

    Tier-2 files are exempt from failing the build: their āyah divisions are a
    typist's, not a publisher's, and their unexplained points stay listed in the
    file's ``counting.unexplained`` for a reader to weigh (``docs/sources.md``).
    """
    problems = []
    allowed = {(f["mushaf"], f["surah"], f["ayah"]) for f in open_findings()}
    seen = set()
    for key, doc in docs.items():
        if doc["provenance"].get("tier", 1) != 1:
            continue
        for u in doc["counting"]["unexplained"]:
            k = (key, u["surah"], u["ayah"])
            seen.add(k)
            if k not in allowed:
                problems.append({"check": "counting_unexplained", "riwayah": key,
                                 "detail": f"āyah end at {u['surah']}:{u['ayah']} "
                                           f"(after number {u['number']}) differs from "
                                           f"{doc['counting']['system']} and no "
                                           f"source records a khilāf there"})
    for k in allowed - seen:
        problems.append({"check": "counting_open_finding_stale",
                         "riwayah": k[0],
                         "detail": f"open finding {k[1]}:{k[2]} no longer occurs"})
    return problems
