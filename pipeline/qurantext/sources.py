"""Loaders for the KFGQPC packages shipped in ``sources/``.

None of the packages contain word-level data — every one of them is
āyah-level.  These loaders bring each release into one shape,
``list[Ayah]``, so the tokeniser downstream never has to care whether a
riwāyah arrived as a 2022 CSV or a 2026 Word document.
"""

from __future__ import annotations

import csv
import io
import re
import zipfile
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

from . import chars, paths
from .normalize import strip_controls

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

PACKAGES = paths.SOURCES / "kfgqpc"
WORK = paths.WORK / "raw"


@dataclass(frozen=True)
class Ayah:
    surah: int
    ayah: int
    text: str


@dataclass
class Riwayah:
    key: str
    name_en: str
    name_ar: str
    qiraah_en: str
    qiraah_ar: str
    #: No counting field: the āyah count belongs to the printed edition, not
    #: the riwāyah, and is derived from the package itself.  See
    #: :mod:`qurantext.counting` and ``counting`` in each muṣḥaf file.
    source: str              # provenance of ``ayahs``
    ayahs: list[Ayah] = field(default_factory=list)
    #: (surah, ayah) -> {jozz, page, line_start, line_end}, from the v2 CSVs.
    meta: dict[tuple[int, int], dict] = field(default_factory=dict)
    #: (surah, ayah) -> text, from the *other* release of the same riwāyah.
    crosscheck: dict[tuple[int, int], str] = field(default_factory=dict)
    crosscheck_source: str = ""
    release_year: int = 0
    crosscheck_year: int = 0
    #: One :class:`qurantext.layout.Place` per token of :attr:`ayahs`, flat and in
    #: document order.  Empty for a riwāyah whose primary release is a CSV,
    #: which carries no typesetting.
    places: list = field(default_factory=list)
    #: The registry entry this riwāyah was built from, for the provenance block.
    spec: object = None
    #: Tier 2 only: what the decoding found — the document record, the decoder
    #: table, unknown glyphs, printed-number slips and the colour of every word.
    decoded: dict = field(default_factory=dict)


# --------------------------------------------------------------------------
# .docx
# --------------------------------------------------------------------------

def docx_paragraphs(path: Path) -> list[str]:
    """Text of every non-empty paragraph, in document order."""
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    out = []
    for paragraph in root.iter(W + "p"):
        # Only <w:t> carries literal text; walking the element tree (rather
        # than regexing the XML) keeps <w:pPr> attribute noise out.
        text = "".join(node.text or "" for node in paragraph.iter(W + "t"))
        if text.strip():
            out.append(text)
    return out


_SURAH_HEAD = re.compile(r"^\s*سُ?ورَ?ةُ?\s")
_AR_NUM = "".join(chars.ARABIC_DIGITS)

# v3.0 marks an āyah with NBSP + U+06DD + digits; the 2022 Dūrī release omits
# the U+06DD and leaves only NBSP + digits.
_AYAH_MARK = re.compile(rf"[  ]?۝?([{_AR_NUM}]+)")

#: The basmalah as printed, from which the needle is derived at run time.
#: Deriving it rather than hard-coding a skeleton is deliberate: a literal
#: skeleton silently ceases to match the day the normalisation changes, and when
#: it did, 113 sūrahs quietly absorbed their opening basmalah into āyah 1.
_BASMALAH_REFERENCE = "بِسۡمِ ٱللَّهِ ٱلرَّحۡمَٰنِ ٱلرَّحِيمِ"


def _arabic_int(s: str) -> int:
    return int("".join(chars.ARABIC_DIGITS[c] for c in s))


def _is_heading(paragraph: str) -> bool:
    return bool(_SURAH_HEAD.match(paragraph)) and not re.search(rf"[{_AR_NUM}]", paragraph)


#: A sūrah heading stranded at the end of the previous sūrah's paragraph.
#: The v3.0 Qālūn document types "سُورَةُ البَقَرَةِ" after Al-Fātiḥah's last āyah
#: mark rather than in its own paragraph, which would otherwise prepend two
#: heading words to Baqarah 2:1.  Anchoring on "text after the final āyah
#: mark of a paragraph" keeps 24:1 ("سُورَةٌ أَنزَلۡنَٰهَا"), which is scripture,
#: safely out of reach.
_TRAILING_HEAD = re.compile(rf"(?<=[{_AR_NUM}])(\s*سُ?ورَ?ةُ\s+[^{_AR_NUM}۝]{{1,40}})$")


def _strip_trailing_heading(paragraph: str) -> str:
    return _TRAILING_HEAD.sub("", paragraph)


def _is_bare_basmalah(paragraph: str) -> bool:
    """A basmalah printed as a sūrah opening rather than counted as an āyah."""
    if re.search(rf"[{_AR_NUM}]", paragraph):
        return False          # numbered: it *is* āyah 1 (Kufi/Makki Al-Fātiḥah)
    from .normalize import pointed
    return pointed(paragraph).replace(" ", "") == _basmalah_needle()


@lru_cache(maxsize=1)
def _basmalah_needle() -> str:
    from .normalize import pointed
    return pointed(_BASMALAH_REFERENCE).replace(" ", "")


def load_docx(path: Path) -> list[Ayah]:
    """Split a KFGQPC Word mushaf into āyāt; see :func:`paragraphs_to_ayahs`."""
    return paragraphs_to_ayahs(docx_paragraphs(path), path.name)


def paragraphs_to_ayahs(paragraphs: list[str], name: str) -> list[Ayah]:
    """Split a muṣḥaf given as paragraphs into āyāt.

    Sūrah boundaries come from resets in the āyah numbering, not from the
    headings: the v3.0 Qālūn document is missing the heading for Baqarah, so
    heading-driven segmentation silently shifts every sūrah after it by one.
    Numbering resets are intrinsic to the text, and let us assert at the end
    that there are 114 sūrahs of contiguous 1..N āyāt.

    A basmalah that is printed above a sūrah without a number of its own is
    emitted as āyah ``0``.  Whether it counts as an āyah is a property of the
    counting tradition, not of the text: Ḥafṣ, Shuʿbah and Bazzī number the
    basmalah of Al-Fātiḥah as 1:1, the others print the same words unnumbered.
    Keeping it as āyah 0 lets the builder decide, rather than losing the words.

    The same walk serves the KFGQPC Word documents and the islamweb glyph
    streams, which :mod:`qurantext.hqpb` renders into this paragraph shape.
    """
    # A sentinel that cannot occur in Arabic text, used to remember where an
    # unnumbered basmalah sat once the paragraphs are joined into one stream.
    MARK = "\x00"

    parts = []
    for paragraph in paragraphs:
        if _is_heading(paragraph):
            continue
        if _is_bare_basmalah(paragraph):
            parts.append(MARK + strip_controls(paragraph).strip() + MARK)
            continue
        parts.append(_strip_trailing_heading(paragraph))
    body = strip_controls(" ".join(parts))

    # Walk the numbered āyāt, remembering any unnumbered basmalah seen first.
    chunks: list[tuple[int, str, str]] = []      # (number, text, opening)
    position = 0
    for m in _AYAH_MARK.finditer(body):
        raw = body[position:m.start()]
        position = m.end()
        opening = ""
        if MARK in raw:
            before, _, raw = raw.partition(MARK)[0], None, raw
            head, _, rest = raw.partition(MARK)
            opening, _, rest = rest.partition(MARK)
            raw = head + " " + rest
        chunks.append((_arabic_int(m.group(1)), raw.strip(), opening.strip()))
    tail = body[position:].strip().strip(MARK)
    if tail:
        raise ValueError(f"{name}: {len(tail)} chars trail the last āyah mark: {tail[:80]!r}")

    ayahs: list[Ayah] = []
    surah, prev = 0, 1 << 30      # force the first āyah to open sūrah 1
    for n, text, opening in chunks:
        if n <= prev:            # numbering restarted -> next sūrah
            surah += 1
            prev = 0
        if n != prev + 1:
            raise ValueError(f"{name}: sūrah {surah} jumps from āyah {prev} to {n}")
        if opening:
            ayahs.append(Ayah(surah, 0, opening))
        ayahs.append(Ayah(surah, n, text))
        prev = n
    if surah != 114:
        raise ValueError(f"{name}: found {surah} sūrahs, expected 114")
    return ayahs


# --------------------------------------------------------------------------
# v2 CSV
# --------------------------------------------------------------------------

def load_csv(path: Path) -> tuple[list[Ayah], dict[tuple[int, int], dict]]:
    """Read a ``*Data_v2-*.csv`` release.

    The v2 files encode the āyah number as a single Arabic Presentation
    Forms-A codepoint (U+FC00 + n - 1).  It is stripped here and, since the
    row already carries ``aya_no``, used only as a consistency check.
    """
    ayahs: list[Ayah] = []
    meta: dict[tuple[int, int], dict] = {}
    with path.open(encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            surah, ayah = int(row["sura_no"]), int(row["aya_no"])
            text = "".join(
                ch for ch in row["aya_text"]
                if chars.ayah_number_from_ligature(ch) is None
            )
            ayahs.append(Ayah(surah, ayah, strip_controls(text).strip()))
            meta[(surah, ayah)] = {
                "jozz": row.get("jozz", ""),
                "page": row.get("page", ""),
                "line_start": row.get("line_start", ""),
                "line_end": row.get("line_end", ""),
                "emlaey": row.get("aya_text_emlaey", ""),
            }
    return ayahs, meta


# --------------------------------------------------------------------------
# registry
# --------------------------------------------------------------------------

@dataclass(frozen=True)
class SourceSpec:
    key: str
    name_en: str
    name_ar: str
    qiraah_en: str
    qiraah_ar: str
    primary_zip: str
    primary_member: str
    primary_kind: str          # "docx" | "csv" | "hqpb"
    csv_zip: str | None = None
    csv_member: str | None = None
    #: Release years, used to decide which spelling wins when the two releases
    #: of one riwāyah disagree.  See ``RELEASE_POLICY``.
    primary_year: int = 2026
    csv_year: int = 2022
    #: The ``.ttf`` shipped beside the primary text, which is the only font
    #: guaranteed to draw it.  See :mod:`qurantext.fonts`.
    font_member: str = ""
    #: This package's slug in the KFGQPC archive, which is what makes its
    #: download URLs derivable.  Empty where the archive does not hold the
    #: package — which is the case for every primary ``.docx``.  See
    #: :data:`ARCHIVE` and ``docs/sources.md``.
    csv_slug: str = ""
    #: Provenance tier.  1: a data release by the muṣḥaf's publisher (KFGQPC),
    #: read as published.  2: a document by someone else, decoded here — the
    #: islamweb PDFs of the riwāyāt KFGQPC does not publish.  See ``TIER_POLICY``.
    tier: int = 1
    #: Who published the file the text was read from.
    authority: str = "KFGQPC"
    #: Tier 2 only: the islamweb slug under ``sources/islamweb/``.
    slug: str = ""
    #: The rāwī this text is a muṣḥaf of, where the key is not his id: a tier-2
    #: document of a riwāyah KFGQPC also publishes is keyed ``<rāwī>-islamweb``.
    rawi: str = ""

    @property
    def rawi_id(self) -> str:
        return self.rawi or self.key


#: **The one place this pipeline assumes anything about the sources.**
#:
#: When two files *for the same riwāyah* conflict, the later release is taken
#: as a correction of the earlier one, and the later one is the text.  The 2026
#: Ḥafṣ separates ``مَا لِيَ`` where the 2022 CSV joins it as ``مَالِيَ``; the
#: newer release is the publisher's own latest word on its own muṣḥaf, so it is
#: the one published here.
#:
#: The assumption is deliberately narrow and applies **only within a riwāyah**.
#: Nothing is inferred from one riwāyah about another, and no difference
#: between packages is treated as a mistake by either: fawāṣil, rasm and
#: spacing are editorial choices the publisher is entitled to make differently
#: in different muṣḥafs.  See the standing rule in ``docs/known-issues.md``.
#:
#: It also cannot discriminate for Dūrī, whose two packages are both from 2022.
#: There the differing word boundaries are recorded and left alone.
RELEASE_POLICY = ("within one riwāyah the later release is a correction; "
                  "across riwāyāt nothing is assumed")


#: What tier 2 is allowed to mean.
#:
#: A tier-2 text is read from a document the muṣḥaf's publisher did not issue —
#: here, PDFs of unnamed authorship hosted by islamweb, set in KFGQPC's 2005
#: fonts — and decoded with a table learned from the three riwāyāt both sources
#: carry.  Nothing in such a text is ever preferred over a tier-1 text for the
#: same riwāyah, no tier-2 riwāyah duplicates a tier-1 one, and every tier-2
#: file names its document, its checksum, the decoder table and the table's
#: measured accuracy, so a reader can weigh it.  See ``docs/sources.md``.
TIER_POLICY = ("a tier-2 text is never preferred over a tier-1 text for the same "
               "riwāyah, and never takes its key: where a riwāyah has both, the decoded "
               "document is a muṣḥaf of its own, keyed <rāwī>-islamweb, and mushaf.rawi "
               "names the rāwī the two share; a tier-2 text's differences from Ḥafṣ are "
               "reported with the decoder's score beside them")

#: islamweb hosts one PDF per riwāyah at this URL.  Recorded because, unlike the
#: KFGQPC host, it is fetchable from anywhere.
ISLAMWEB_URL = "https://dl2.islamweb.net/Audio_Path/quran_list/{slug}/quran.pdf"
ISLAMWEB = paths.SOURCES / "islamweb"


#: Where the packages come from, and why that needs saying.
#:
#: ``qurancomplex.gov.sa`` answers requests from inside Saudi Arabia only: from
#: anywhere else DNS resolves and the connection then times out or is refused.
#: So the publisher's own URL, which is the citable one, is not the fetchable
#: one, and both are recorded rather than choosing between them.
#:
#: The archive keeps each published file byte-for-byte and records its official
#: URL and checksums; ``ARCHIVE_COMMIT`` is the revision these URLs were read
#: at, so the provenance is pinned rather than merely plausible.
ARCHIVE = "https://github.com/quran-ws/kfgqpc-resources"
ARCHIVE_COMMIT = "925b94346c2bd6a82df92a5ba3cfbec0bc63c512"
OFFICIAL_URL = "https://download.qurancomplex.gov.sa/resources_dev/{file}"
MIRROR_URL = "https://cdn.quran.ws/KFGQPC/resources/quran-dev/{slug}/{file}"
GEO_NOTE = ("The official host serves Saudi Arabia only; from elsewhere it "
            "times out. Use the mirror, which is the same bytes.")

#: Where the seven primary packages came from, as far as it is known.  The
#: maintainer states that they were obtained from the publisher's site; the
#: URL of each file and the day it was fetched were not kept (#38).  Stated in
#: the data, not only in the prose, because a consumer reading the manifest is
#: exactly the person who needs to know a package cannot be re-fetched.
PRIMARY_PORTAL = "https://qurancomplex.gov.sa"
NO_ORIGIN_NOTE = (
    "Obtained from the publisher's site, qurancomplex.gov.sa, as the "
    "maintainer states. The URL of the file and the date it was fetched were "
    "not kept, and the KFGQPC archive does not hold it, so it is verifiable "
    "against the SHA-256 above but cannot be fetched again from a recorded "
    "address. On 2026-11-15 the site's fonts section offered no download "
    "(«قريباً»). No URL is guessed. See docs/sources.md."
)


def origin(slug: str, package: str) -> dict:
    """The download record for one package, or an honest blank.

    A package the archive does not hold gets ``recorded: false`` and the reason,
    never an inferred URL — a plausible-but-wrong source is worse than an
    admitted gap, because it looks checked.
    """
    if not slug:
        # ``recorded`` is about a URL, and none is: the portal is not one.
        return {"recorded": False, "portal": PRIMARY_PORTAL, "note": NO_ORIGIN_NOTE}
    return {
        "recorded": True,
        "url": OFFICIAL_URL.format(file=package),
        "mirror": MIRROR_URL.format(slug=slug, file=package),
        "geo_restricted": GEO_NOTE,
        "archive": ARCHIVE,
        "archive_commit": ARCHIVE_COMMIT,
    }


REGISTRY: list[SourceSpec] = [
    SourceSpec("hafs", "Ḥafṣ", "حفص", "ʿĀṣim al-Kūfī", "عاصم الكوفي",
               "UthmanicHafs-v-3.0", "UthmanicHafs-v-3.0.docx", "docx",
               "UthmanicHafs_v2-0", "UthmanicHafs_v2-0 data/hafsData_v2-0.csv",
               csv_slug="uthmanic-hafs",
               font_member="UthmanicHafs-v-3.0.ttf"),
    SourceSpec("shubah", "Shuʿbah", "شعبة", "ʿĀṣim al-Kūfī", "عاصم الكوفي",
               "UthmanicShubah-v-3.0", "UthmanicShubah-v-3.0.docx", "docx",
               "UthmanicShuba_v2-0", "UthmanicShuba_v2-0 data/shubaData_v2-0.csv",
               csv_slug="uthmanic-shuba",
               font_member="UthmanicShubah-v-3.0.ttf"),
    SourceSpec("warsh", "Warsh", "ورش", "Nāfiʿ al-Madanī", "نافع المدني",
               "UthmanicWarsh-v-3.0", "UthmanicWarsh-v-3.0.docx", "docx",
               "UthmanicWarsh_v2-1", "UthmanicWarsh_v2-1 data/warshData_v2-1.csv",
               csv_slug="uthmanic-warsh",
               font_member="UthmanicWarsh-v-3.0.ttf"),
    SourceSpec("qalun", "Qālūn", "قالون", "Nāfiʿ al-Madanī", "نافع المدني",
               "UthmanicQaloun-v-3.0", "UthmanicQaloun-v-3.0.docx", "docx",
               "UthmanicQaloun_v2-1", "UthmanicQaloun_v2-1 data/QalounData_v2-1.csv",
               csv_slug="uthmanic-qaloun",
               font_member="UthmanicQaloun-v-3.0.ttf"),
    SourceSpec("duri", "Dūrī", "الدوري", "Abū ʿAmr al-Baṣrī", "أبو عمرو البصري",
               "UthmanicDouri_V20", "UthmanicDouri V20.docx", "docx",
               "UthmanicDouri_v2-0", "UthmanicDouri_v2-0 data/DouriData_v2-0.csv",
               csv_slug="uthmanic-douri",
               primary_year=2022, csv_year=2022, font_member="UthmanicDouri V20.ttf"),
    SourceSpec("susi", "Sūsī", "السوسي", "Abū ʿAmr al-Baṣrī", "أبو عمرو البصري",
               "UthmanicSousi-v-3.0", "UthmanicSousi-v-3.0.docx", "docx",
               "UthmanicSousi_v2-0", "UthmanicSousi_v2-0 data/SousiData_v2-0.csv",
               csv_slug="uthmanic-sousi",
               font_member="UthmanicSousi-v-3.0.ttf"),
    SourceSpec("bazzi", "Bazzī", "البزي", "Ibn Kathīr al-Makkī", "ابن كثير المكي",
               "UthmanicBazzi-v-3.0", "UthmanicBazzi-v-3.0.docx", "docx",
               font_member="UthmanicBazzi-v-3.0.ttf"),
]


def _tier2(key, name_en, name_ar, qiraah_en, qiraah_ar, slug, rawi=""):
    return SourceSpec(key, name_en, name_ar, qiraah_en, qiraah_ar,
                      "", f"islamweb/{slug}/glyphs.json.gz", "hqpb",
                      primary_year=0, tier=2, authority="islamweb.net", slug=slug, rawi=rawi)


def _also(rawi, slug):
    """The islamweb document of a riwāyah KFGQPC publishes: a second muṣḥaf of that
    rāwī, under its own key, with the KFGQPC entry's names and a label saying which it is."""
    t1 = next(s for s in REGISTRY if s.key == rawi)
    return _tier2(f"{rawi}-islamweb", f"{t1.name_en} (islamweb document)", f"{t1.name_ar} (وثيقة إسلام ويب)",
                  t1.qiraah_en, t1.qiraah_ar, slug, rawi=rawi)


#: The islamweb documents, decoded: one for each of the twenty riwāyāt.  For the
#: thirteen KFGQPC has no package for in ``sources/``, the key is the rāwī id of
#: ``sources/counting/qiraat.json``.  For the seven it does publish, the document
#: is a second muṣḥaf of the same rāwī under ``<rāwī>-islamweb`` (``TIER_POLICY``);
#: three of those (Qālūn, Shuʿbah, Warsh) are also what the decoder was learned on.
#: Six documents (Ḥafṣ, Bazzī, both Dūrīs, Sūsī, Ibn Dhakwān) are no longer served
#: as text by islamweb and come from archive.org: ``sources/islamweb/ARCHIVE.json``.
REGISTRY += [
    _tier2("qunbul", "Qunbul", "قنبل", "Ibn Kathīr al-Makkī", "ابن كثير المكي", "qunbol"),
    _tier2("ibn-dhakwan", "Ibn Dhakwān", "ابن ذكوان", "Ibn ʿĀmir al-Shāmī", "ابن عامر الشامي", "thakwaan"),
    _tier2("duri-kisai", "al-Dūrī ʿan al-Kisāʾī", "الدوري عن الكسائي", "al-Kisāʾī al-Kūfī", "الكسائي الكوفي", "dori2"),
    _tier2("hisham", "Hishām", "هشام", "Ibn ʿĀmir al-Shāmī", "ابن عامر الشامي", "hesham"),
    _tier2("khalaf", "Khalaf", "خلف", "Ḥamzah al-Kūfī", "حمزة الكوفي", "khalaf"),
    _tier2("khallad", "Khallād", "خلاد", "Ḥamzah al-Kūfī", "حمزة الكوفي", "khallad"),
    _tier2("abu-al-harith", "Abū al-Ḥārith", "أبو الحارث", "al-Kisāʾī al-Kūfī", "الكسائي الكوفي", "alhareth"),
    _tier2("ibn-wardan", "Ibn Wardān", "ابن وردان", "Abū Jaʿfar al-Madanī", "أبو جعفر المدني", "wardan"),
    _tier2("ibn-jammaz", "Ibn Jammāz", "ابن جماز", "Abū Jaʿfar al-Madanī", "أبو جعفر المدني", "jammaz"),
    _tier2("ruways", "Ruways", "رويس", "Yaʿqūb al-Ḥaḍramī", "يعقوب الحضرمي", "ruwis"),
    _tier2("rawh", "Rawḥ", "روح", "Yaʿqūb al-Ḥaḍramī", "يعقوب الحضرمي", "rawh"),
    _tier2("ishaq", "Isḥāq", "إسحاق", "Khalaf al-ʿĀshir", "خلف العاشر", "eshaq"),
    # islamweb's ``edris`` document is glyph-for-glyph identical to ``eshaq``.  On the
    # Durra's ṭarīq the two rāwīs of Khalaf al-ʿĀshir read alike: Quranpedia's table gives
    # them the same reading at every disputed word, and nquran.com never lists them apart.
    # So the identical document is Idrīs's text, published under its own key.  See
    # docs/known-issues.md §17.
    _tier2("idris", "Idrīs", "إدريس", "Khalaf al-ʿĀshir", "خلف العاشر", "edris"),
    _also("hafs", "hafs"),
    _also("shubah", "shuaba"),
    _also("bazzi", "bazzi"),
    _also("qalun", "qaloon"),
    _also("warsh", "warsh"),
    _also("duri", "dori"),
    _also("susi", "alsosi"),
]

TIER1 = [spec.key for spec in REGISTRY if spec.tier == 1]
TIER2 = [spec.key for spec in REGISTRY if spec.tier == 2]


def _extract(zip_name: str, member: str) -> Path:
    """Pull one member out of a data zip into ``work/raw`` and return its path."""
    dest = WORK / zip_name / member
    if dest.exists():
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(PACKAGES / f"{zip_name}.zip") as z:
        with z.open(member) as src, dest.open("wb") as out:
            out.write(src.read())
    return dest


def load_hqpb(spec: SourceSpec, yeh_lexicon: dict | None = None, known_spellings: set | None = None) -> Riwayah:
    """A tier-2 riwāyah: decode its glyph stream with the shared table.

    ``yeh_lexicon`` (see :func:`hqpb.yeh_lexicon`) is built from the tier-1
    texts and settles ى against ي for the dotless final yāʾ; the words it
    changed are counted in ``decoded["yeh_resolved"]`` and declared under
    ``layers.derived.text``.  ``known_spellings`` (the tier-1 words under
    :func:`hqpb.spelling_key`) settles a vowel typed on the letter beside its
    own; those words are listed in ``decoded["vowels_moved"]``."""
    import json
    from . import hqpb
    from .layout import Place

    d = ISLAMWEB / spec.slug
    stream = hqpb.load_stream(d / "glyphs.json.gz")
    table_path = ISLAMWEB / "decoder" / "table-v1.json"
    table = hqpb.load_table(table_path)
    surahs = hqpb.decode_stream(stream, table)
    if len(surahs) != 114:
        raise ValueError(f"{spec.slug}: the stream decodes into {len(surahs)} sūrahs, expected 114")
    yeh_resolved = hqpb.apply_yeh(surahs, yeh_lexicon) if yeh_lexicon else 0
    vowels_moved = hqpb.apply_misplaced_vowels(surahs, known_spellings) if known_spellings else []
    corrections_file = ISLAMWEB / "corrections.json"
    corrections = (hqpb.apply_corrections(surahs, json.loads(corrections_file.read_text(encoding="utf-8"))["riwayahs"].get(spec.key, []))
                   if corrections_file.exists() else [])
    source_record = json.loads((d / "SOURCE.json").read_text(encoding="utf-8"))
    ayahs = paragraphs_to_ayahs(hqpb.paragraphs(surahs), spec.slug)
    r = Riwayah(spec.key, spec.name_en, spec.name_ar, spec.qiraah_en, spec.qiraah_ar,
                f"islamweb/{spec.slug}/quran.pdf :: glyphs.json.gz", ayahs)
    r.spec = spec
    r.release_year = int(source_record["pdf"].get("creationDate", "D:0000")[2:6] or 0)
    # one Place per word the paragraphs carry, in order: the bare basmalah's four
    # words take the page of the sūrah's first word
    places = []
    for s in surahs:
        first = next(((p, l) for w, p, l in zip(s.words, s.pages, s.lines) if w != hqpb.AYAH_SIGN), (0, 0))
        if s.basmalah:
            places.extend(Place(*first) for _ in range(4))
        # the spelled-out basmalah of Al-Fātiḥah keeps its own four places either way
        places.extend(Place(p, l) for w, p, l in zip(s.words, s.pages, s.lines) if w != hqpb.AYAH_SIGN)
    r.places = places
    r.decoded = {
        "source": source_record,
        "table": {"file": table_path.name, "version": table.version},
        "unknown": sum((s.unknown for s in surahs), start=__import__("collections").Counter()),
        "printed_number_slips": hqpb.printed_number_slips(surahs),
        "yeh_resolved": yeh_resolved,
        "vowels_moved": vowels_moved,
        "corrections": corrections,
        "known_spellings": known_spellings or set(),
        "yeh_lexicon": yeh_lexicon or {},
        "colors": hqpb.word_colors(surahs),
        "letters": hqpb.letter_colors(surahs),
        "words": {s.index: [w for w in s.words if w != hqpb.AYAH_SIGN] for s in surahs},
        "surahs_without_basmalah": [s.index for s in surahs if not s.basmalah],
    }
    return r


def load_all() -> list[Riwayah]:
    riwayahs = []
    yeh_lexicon = None
    for spec in REGISTRY:
        if spec.primary_kind == "hqpb":
            if yeh_lexicon is None:
                from . import hqpb
                tier1 = [r for r in riwayahs if r.spec.tier == 1]
                if not tier1:
                    raise RuntimeError("tier-2 riwāyāt are loaded after the tier-1 texts they borrow the ى/ي lexicon from")
                yeh_lexicon = hqpb.yeh_lexicon(w for r in tier1 for a in r.ayahs for w in a.text.split())
                known_spellings = {hqpb.spelling_key(w) for r in tier1 for a in r.ayahs for w in a.text.split()}
            riwayahs.append(load_hqpb(spec, yeh_lexicon, known_spellings))
            continue
        path = _extract(spec.primary_zip, spec.primary_member)
        if spec.primary_kind == "docx":
            ayahs = load_docx(path)
            source = f"{spec.primary_zip}.zip :: {spec.primary_member}"
        else:
            ayahs, _ = load_csv(path)
            source = f"{spec.primary_zip}.zip :: {spec.primary_member}"

        r = Riwayah(spec.key, spec.name_en, spec.name_ar, spec.qiraah_en,
                   spec.qiraah_ar, source, ayahs)
        r.release_year = spec.primary_year
        r.spec = spec
        if spec.primary_kind == "docx":
            from .layout import word_places
            r.places = word_places(path)

        if spec.csv_zip and spec.csv_member:
            csv_path = _extract(spec.csv_zip, spec.csv_member)
            csv_ayahs, meta = load_csv(csv_path)
            r.meta = meta
            r.crosscheck = {(a.surah, a.ayah): a.text for a in csv_ayahs}
            r.crosscheck_source = f"{spec.csv_zip}.zip :: {spec.csv_member}"
            r.crosscheck_year = spec.csv_year
        riwayahs.append(r)
    return riwayahs
