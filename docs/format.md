# The muṣḥaf format

`data/mushaf/<key>.json` publishes one muṣḥaf on its own. `data/word-index.json`
publishes the shared numbering that means the same word in all seven.
`data/print/<key>.json` publishes layers of another printed edition over the
words of one muṣḥaf; see *Print layers*.

This document is the specification. **Only `data/mushaf/<key>.json` and
`data/word-index.json` (with `data/word-index.csv`) are normative,** and
`data/print/<key>.json` for its own format, `quran-print-layers`. The nested,
CSV and SQLite forms are generated from them and are labelled views; a consumer
may read them, but a claim about "the format" refers to the files above.
[`files.md`](files.md) lists every file under `data/`, the views of these two
included, and what each answers.

## The shape

**A muṣḥaf is an ordered array of word strings. Everything else is a layer over
that array, addressed by position.**

```json
{
  "format": "quran-mushaf", "format_version": "1.0", "generated": "2026-09-08",

  "mushaf":   { "key": "warsh", "name_en": "Warsh", "name_ar": "ورش",
                "qiraah_en": "Nāfiʿ al-Madanī", "qiraah_ar": "نافع المدني", "word_count": 77431 },
  "counting": { "system": "madani-last", "system_printed": "madani-last", "system_associated_with_qari": "madani-last",
                "differs_from_association": false, "declared_by": null, "ayah_count": 6214,
                "basmalah_counted": false, "khilaf": [], "unexplained": [] },
  "provenance": { "text": { "package": "UthmanicWarsh-v-3.0.zip", "…": "…" }, "layout": { "…": "…" } },
  "layers":   { "present": ["surahs", "ayahs", "pages", "lines", "marks", "juz"], "absent": { "…": "…" },
                "text": { "words_exclude": ["marks"], "how": "…", "reattach": "…", "download_service": "…" } },

  "words":  ["بِسْمِ", "ࡴ۬للَّهِ", "ࡴ۬لرَّحْمَٰنِ", "ࡴ۬لرَّحِيمِ", "ࡴ۬لْحَمْدُ", "…"],
  "rasm_imlai": null,

  "numbering": { "total": 77434, "missing": [25685, 60522, 69720], "written_joined": [] },

  "surah_starts": [0, 29, 6146, "…"],
  "ayah_starts": [4, 8, 10, "…"],
  "page_starts": [0, 29, 65, "…"],
  "line_starts": [0, 4, 8, "…"],
  "juz_starts":  [0, 2522, "…"],
  "hizb_starts": [0, 1196, "…"],
  "rubu_al_hizb_starts": [0, 360, 662, 876, 1196, "…"],

  "surahs": [ { "number": 1, "name_ar": "الفَاتِحة", "name_en": "Al-Fātiḥah", "revelation": "makki",
               "has_basmalah": true, "ayah_count": 7, "first_ayah": 0 }, "…" ],

  "marks":      [[33, 0], [34, 0], "…"],
  "mark_types": [ { "kind": "waqf", "side": "after", "sign": "ۖ" }, "…" ],
  "mark_signs": { "ۖ": { "cp": "U+06D6", "unicode_name": "…" } },

  "resegmentation":     [ { "positions": [11633, 11634], "surah": 4, "ayah": 91, "kind": "joined_in_source",
                            "source_text": "مَا رُدُّوٓاْ", "emitted": ["مَا", "رُدُّوٓاْ"], "riwayahs_agree": true } ],
  "line_disagreements": [ { "surah": 1, "ayah": 1, "derived": 3, "source": 2 }, "…" ]
}
```

Why the file is shaped this way is in [`design.md`](design.md); the views
generated from it are in [`files.md`](files.md).

## Two kinds of integer, kept apart

| kind | where it appears | meaning |
|---|---|---|
| **position** | every `*_starts` array, `marks[][0]`, `numbering.written_joined[].position`, `resegmentation[].positions` | index into `words` of *this* muṣḥaf |
| **number** | `numbering.total`, `numbering.missing`, `numbering.written_joined[].numbers` | the shared numbering that means the same word in all seven |

No field holds both. A key that ends in `_starts` holds positions. Only the
`numbering` block holds numbers.

## The rules

- **`words[i]` is the *i*-th printed word of this muṣḥaf**, in ʿUthmānī
  spelling exactly as the release prints it, **without the mark layer**. That
  is a word's address inside its own file, and it does not depend on the
  numbering. Joining `words` with a single space is therefore *not* the text
  the muṣḥaf prints and not what the download service returns: the signs in
  `marks` are missing, and every character offset after the first one is a
  different number. `layers.text` says this in the file, and *Marks* below
  gives the two conventions that put them back.
- **Every `*_starts` array is a sorted list of positions**, one per unit, and
  unit *k* is `words.slice(starts[k], starts[k+1] ?? words.length)`. Slicing
  is correct in all seven files; there is nothing to filter.
- **`ayah_starts` is what this edition prints**, one entry per numbered āyah
  and nothing else. The basmalah of al-Fātiḥah is in it only where the edition
  counts it: Ḥafṣ, Shuʿbah and Bazzī number it `1:1` and their `ayah_starts[0]`
  is `0`; Warsh, Qālūn, Dūrī and Sūsī print the same four words unnumbered, so
  their `ayah_starts[0]` is `4` and positions `0…3` belong to no āyah.
  `counting.basmalah_counted` states this once instead of an āyah numbered 0.
- **The sūrah an āyah belongs to** is the last `surah_starts` entry at or before
  it. `surahs[k].ayah_count` is the edition's count for that sūrah and
  `surahs[k].first_ayah` the prefix sum, so `(sūrah, n)` → index into
  `ayah_starts` is `first_ayah + n − 1`. `surahs[k].has_basmalah` is false for
  Tawbah alone; whether the basmalah is *counted* is `counting.basmalah_counted`.
- **The basmalah heading over sūrahs 2–114 is not in `words`.** No position
  holds it: a sūrah's words start at its first āyah. `has_basmalah` says the
  sūrah is headed by one, so a reader rendering `words` in order draws the
  heading from that flag. Only al-Fātiḥah's basmalah is ever in `words` (the
  rule above).
- **`page_starts` is read** from the release's explicit page breaks;
  **`line_starts` is taken from the printed muṣḥaf the package follows**, named
  in `layers.derived.line.print`. That field is `null` for Sūsī and Bazzī, whose
  lines are inferred. A line is counted within the whole muṣḥaf; the views
  convert it to a line within the page. See *Page is read; line follows a print*.
- **`juz_starts`** is where the printed muṣḥaf starts each juz. It is absent for
  Bazzī, which has no print to read; `layers.absent` says why.
- **`hizb_starts`** holds the 60 ḥizbs, and beside it a file carries the
  subdivision its printed muṣḥaf uses: **`rubu_al_hizb_starts`**, 240 quarters,
  in Ḥafṣ and Shuʿbah, or **`thumn_starts`**, 480 eighths, in Warsh, Qālūn,
  Dūrī and Sūsī. Never both: these are two units, and the boundaries differ
  between the two groups as well as the density. `hizb_starts` is every 4th
  or every 8th entry of the subdivision. See *Divisions*.
- **`marks`** is a list of `[position, type]` with `mark_types` interned per
  file and `mark_signs` naming every sign's codepoint. See *Marks*.
- **`rasm_imlai`** is an array parallel to `words`, or `null` when the release
  carries no imlāʾī column. A `null` entry is a word the chain could not
  resolve. Ḥafṣ only, as before.
- **`resegmentation` and `line_disagreements`** are disclosures and are present
  even when empty.
- **The word count is `words.length`**; `mushaf.word_count` restates it so a
  consumer can check a truncated download.

## Numbering

The shared numbering counts the **finest division** of the text that any of
the seven muṣḥafs prints: every word anyone writes has a number, and where one
muṣḥaf writes two words as one, the two words are numbered separately. The
numbers run `1 … total` with no gap.

Every word in `words` covers a **contiguous run** of those numbers. Runs are in
order and do not overlap. A run has length one except where the muṣḥaf writes
joined what others write apart.

`numbering` is the complete description of how this muṣḥaf's positions map
onto the numbers:

```json
"numbering": {
  "total":          77434,
  "missing":        [25685],
  "written_joined": [ { "position": 73948, "numbers": [73950, 73951] } ]
}
```

| key | holds | means |
|---|---|---|
| `total` | a count | the size of the shared numbering, the same in all seven files |
| `missing` | numbers | this muṣḥaf **does not read** these words. A number appears here if and only if no word in `words` covers it |
| `written_joined[].position` | a position | the word in `words` that covers more than one number |
| `written_joined[].numbers` | numbers, `[first, last]` | the inclusive run it covers, always of length ≥ 2 |

The invariants, which the build checks on every file:

1. runs are strictly increasing and contiguous, so every number in
   `1 … total` is covered by exactly one word or listed in `missing`, never
   both, never neither;
2. `len(words) + Σ(len(run) − 1 for run in written_joined) + len(missing) == total`;
3. `total` is identical across the seven files;
4. every `written_joined` run is length ≥ 2, and every `missing` number is
   covered by at least one *other* muṣḥaf — otherwise it would not be in the
   numbering at all.

A word's number can be recovered from its position in one pass: walk `words`,
advance the counter by one per word, skip over `missing`, and advance by the
run length at a `written_joined` position. A consumer who never compares
recitations never needs to.

In the current sources the whole of it is five āyāt. Three words are read by
some muṣḥafs and not others — `مِن` at 9:101 (Bazzī alone), `أَوۡ` at 40:26
(Ḥafṣ and Shuʿbah, where the other five read `وَ`), `هُوَ` at 57:24 (all but
Warsh and Qālūn) — and two pairs of words are written joined: `وَأَلَّوِ` at
72:16 by Ḥafṣ, Shuʿbah and Bazzī, and `أَلَّن` at 73:20 by Dūrī and Sūsī. Which
places are joins is declared in `sources/alignment/written-joined.json`, because the
unwritten nūn changes the rasm and no rule can tell a join from a different
qiraah; the build asserts the list is exactly these.

**`missing` says "does not read this word", nothing finer.** At 40:26 Warsh's
`وَأَنْ` covers the number of `أَن` and `أَوۡ` is `missing`. That is true, but the
fuller truth is that Warsh reads `وَ` where Ḥafṣ reads `أَوۡ`. `numbering` does
not record substitutions; the word text does, and so does the word index.

**`written_joined` is not `resegmentation`.** `written_joined` records a
muṣḥaf that *really* prints two words as one — an orthographic fact about that
muṣḥaf. `resegmentation` records a source package that *lost a space* and was
split back by the build — a defect in the file, not a feature of the muṣḥaf.
They are separate keys.

The scheme is a property of the format, bound by `format_version`, not a field
a file may set. Numbers are stable across rebuilds of the same sources and are
*not* promised across a future KFGQPC release — see `docs/limitations.md`.

## The word index

Under this numbering the master is a division nobody prints, so it has a file
of its own, normative alongside the seven: `data/word-index.json`, and
`data/word-index.csv` with the same columns flattened. One record per number:

```json
{ "number": 73951, "surah": 72, "index": 153, "key": "72:لو#1",
  "rasm": "لو", "pointed": "لو", "rasm_uthmani": "لَّوِ", "plain": "لّو",
  "status": "word_boundary",
  "hafs": { "surah": 72, "ayah": 16, "position": 1 },
  "forms": { "hafs": "وَأَلَّوِ", "shubah": "وَأَلَّوِ", "bazzi": "وَأَلَّوِ",
             "qalun": "لَّوِ", "warsh": "لَّوِ", "duri": "لَّوِ", "susi": "لَّوِ" },
  "ayah":  { "hafs": 16, "shubah": 16, "bazzi": 16, "qalun": 16, "warsh": 16, "duri": 16, "susi": 16 },
  "written_joined": ["hafs", "shubah", "bazzi"] }
```

- `number` is the shared number, `1 … total`, dense.
- `rasm_uthmani`, `pointed`, `rasm`, `plain` describe *this one word*, taken from a
  muṣḥaf that writes it apart.
- `hafs` is the word's `surah`, `ayah` and `position` in the āyah in the Kūfī count,
  present on every number Ḥafṣ covers and `null` where it does not. This is the column that lets
  every existing word-level dataset — corpus.quran.com morphology, quran.com
  word audio segments, word by word translations — attach in one lookup. At
  72:16 two numbers carry the same coordinates, which is the honest statement
  that Ḥafṣ writes them as one word.
- `forms[key]` is absent where that muṣḥaf lacks the number. Where a muṣḥaf
  writes the number joined with its neighbour the form is the joined word,
  repeated on both numbers, and `written_joined` names those muṣḥafs.
- `ayah[key]` is absent in the same places; `0` is the unnumbered basmalah.
- `status` keeps the vocabulary of `docs/files.md`, which also lists the
  optional fields: `groups` (the distinct spellings and who uses each),
  `missing`, `resegmented`, `waqf`, `division`, `sajdah`, `sajdah_line`.

The word index is where a number gets a text. The muṣḥaf files are where a
text gets a position. Neither is derivable from the other alone, so both are
normative. `data/differences.json` is the same records filtered to the words
where the riwāyāt disagree, and `data/ayah-map.json` answers what a Kūfī āyah
reference is in each edition.

## Counting

The āyah count belongs to the printed edition, not to the riwāyah; the three
levels — counting system, transmission within it, edition — are explained in
[`design.md`](design.md). The `counting` block records what this edition does:

```json
"counting": {
  "system": "madani-first", "system_name_ar": "المدني الأول", "system_name_en": "First Madani Numbering",
  "system_printed": "madani-first",
  "measured_from": { "package": "UthmanicDouri_V20.zip", "release_year": 2022 },
  "system_associated_with_qari": "basri",
  "system_associated_with_qari_name_ar": "البصري", "system_associated_with_qari_name_en": "Basri Numbering",
  "differs_from_association": true,
  "declared_by": null,
  "ayah_count": 6217,
  "basmalah_counted": false,
  "khilaf": [
    { "surah": 67, "ayah": 9, "kufi": "67:9", "number": 72557, "anchor": "نذير", "counted": false,
      "follows": ["abu-jafar"], "against": ["shayba"],
      "source": { "work": "البيان في عدّ آي القرآن", "locator": "…" } }
  ],
  "unexplained": []
}
```

| field | meaning |
|---|---|
| `system` | the madhhab this edition follows. **Derived** by comparing the edition's `ayah_starts` to each system's boundaries and taking the one it matches once khilāf points are set aside; the distances are in `distance_to_systems` |
| `system_printed` | `system` again, under the name that says which of the two questions it answers. Same value always. [`qiraat-ayah-map`](https://github.com/quran-ws/qiraat-ayah-map) publishes the pair as `counting_system_printed` and `counting_system_associated_with_qari`, so a join can be written against either side without translating names |
| `measured_from` | the publisher package the printed count was measured from, and its year. A printed count is a statement about one release and never about a muṣḥaf in general: three KFGQPC Dūrī printings carry two different āyah divisions and three different colophons. **Dūrī here is measured from the 2022 `UthmanicDouri_V20.zip`** while the other six are on 2026 v3.0 releases, so a later release of it has to be measured again rather than assumed to carry the same count |
| `system_associated_with_qari` | the system this edition's **qāriʾ** is associated with, from `qiraat-ayah-map`'s `data/qiraat.json`, vendored beside the boundaries. A different question from `system`: that one is what this printing measures onto, this one is what «قراءة أبي عمرو البصري» leads a reader to expect. `_name_ar` / `_name_en` name it |
| `differs_from_association` | whether the two disagree. True for **Dūrī and Sūsī** — Abū ʿAmr is associated with the Baṣrī count, and both of his printed muṣḥafs measure onto First Madani. Publishing both means a consumer joining this repository to one that carries the association alone reads a value rather than discovering a contradiction |
| `declared_by` | what the edition states about itself, and where, or `null` if the source in `sources/` states nothing — which is the case for every KFGQPC `.docx`, since they carry the text without the printed colophon. A declaration that disagreed with the derived system would be kept and flagged `declared_disagrees`, not overwritten |
| `ayah_count` | what the edition prints: `ayah_starts.length` |
| `basmalah_counted` | whether the basmalah of al-Fātiḥah is a numbered āyah |
| `khilaf[]` | **every** point where the sources record a disagreement *inside* this system — not only the ones where this edition departs from the default — with what this edition does there (`counted`) and whose position that is (`follows`, `against`). `number` is the shared number the āyah ends after and `anchor` the word it follows; `surah`/`ayah` are this edition's own numbering; `kufi` is the Kūfī reference |
| `unexplained[]` | āyah ends where the edition differs from the system and no source records a khilāf. The build fails on any that is not listed in `sources/counting/open-findings.json`, and on any listed there that no longer occurs |

The seven editions today:

| edition | system printed | qāriʾ associated with | āyāt | khilāf | unexplained |
|---|---|---|---|---|---|
| Ḥafṣ, Shuʿbah | Kūfī | Kūfī | 6,236 | — | — |
| Warsh, Qālūn | Last Madani | Last Madani | 6,214 | — | — |
| Dūrī | First Madani | **Baṣrī** | 6,217 | six Abū Jaʿfar/Shayba points; 67:9 not counted, following Abū Jaʿfar | — |
| Sūsī | First Madani | **Baṣrī** | 6,218 | the same six; 67:9 counted, following Shayba | — |
| Bazzī | Makkī | Makkī | 6,220 | — | 78:40 ﴿قريبًا﴾ counted, until a source is cited |

The boundaries come from
[qiraat-ayah-map](https://github.com/quranpedia/qiraat-ayah-map), vendored at
a pinned commit under `sources/counting/` with its SHA-256 in the manifest and in
`counting.checked_against`. The disagreements *inside* a system, which that
repository does not yet model, are this repository's overlay
`sources/counting/khilaf.json`, cited point by point from al-Dānī's *al-Bayān*
(Ghānim Qaddūrī's edition, by page). Al-Dānī reports the six Abū Jaʿfar/Shayba
points in the Last Madani chain and gives his First Madani one position at each,
with 67:9 not counted; they are khilāf inside First Madani on its description as
Nāfiʿ's count from those two. The file's `_description` gives the pages.
Where an anchor word occurs twice in its Kūfī āyah (three of the 246 points),
the occurrence the editions actually end at is taken and listed under
`resolved_anchors` in `data/counting.json`.

`data/counting.json` is the same information keyed by system: every system's
boundaries as numbers, the editions that follow each, and their `khilaf`
resolutions alongside.

## Marks

```json
"marks":      [[33, 0], [51, 1]],
"mark_types": [ { "kind": "waqf",   "side": "after",  "sign": "ۖ" },
                { "kind": "division",   "side": "before", "sign": "۞" },
                { "kind": "sajdah", "side": "after",  "sign": "۩" },
                { "kind": "sajdah_line", "side": "after", "sign": "ۤ" } ]
```

`marks[i]` is `[position, index into mark_types]`. `mark_types` is interned per
file — the whole corpus has 4,517 marks of 9 types in Ḥafṣ, so restating
`{kind, side, sign}` on each would be waste. `side` is which side of the word
the sign is printed on. `mark_signs` at the top of every file
maps each sign to its codepoint and Unicode name, so no consumer has to
hard-code a table.

**The sajdah has two marks, not one.** `sajdah` is the ۩ sign, printed once at
the end of the passage; `sajdah_line` is the horizontal line — خط السجدة —
drawn over the words that make the sajdah due, so it falls on one, two or
three words a little earlier. The releases encode that line as
`ARABIC SMALL HIGH MADDA` (U+06E4), written as the last character of each word
it covers, which is not what the codepoint's name says: it is a line over a
phrase, not a maddah over a letter. So it is peeled off the word like a waqf
mark and published here as a mark of its own, and `words[i]` no longer carries
it. The corpus is what settles the reading: U+06E4 occurs 26 times in Ḥafṣ and
nowhere else in it, always word-final, and the 26 words are the sajdah phrases
of all 15 sajdah places and nothing else. Shuʿbah, Bazzī, Dūrī and Sūsī carry the same 26; Warsh
and Qālūn, whose typesetting draws no such line, carry none.

**The sajdah signs and ۞ belong to a printed muṣḥaf, not to a riwāyah.** The
files by riwāyah (`data/mushaf/`, and `sajdah`, `sajdah_line` and `division` in
`data/word-index.json`) copy them from the KFGQPC Word package. That is not a
ruling of the riwāyah, and the package does not always agree with the Complex's
own print: for Warsh it has 13 ۩ and the printed muṣḥaf 11. For the signs of a
printed muṣḥaf, use `data/mushafs/<id>.json`.

**`words` is the text without the marks; re-attaching them gives the printed
text exactly.** Two conventions, and both are needed:

- a mark whose `side` is `after` is **appended to its word with no space**, in
  the order `marks` lists them — ۤ inside ۩ where a word carries both;
- a mark whose `side` is `before` — in Ḥafṣ only ۞ — is written **before the
  word, separated by a space**.

With both, every rebuilt āyah is byte-identical to what the release prints and
to what `/download` returns. With the second one wrong, 199 āyāt in Ḥafṣ differ
and nothing complains, which is why the file states it beside the layer list
under `layers.text` rather than here alone. The client libraries under `lib/`
do the re-attaching: `Word.render()` and `Span.render(marks=…)`.

**The ṣaḥḥa is a mark too.** The Warsh release prints `U+08CC` (`ARABIC SMALL
HIGH WORD SAH`) after a word 9,950 times, and it is published as the kind `sah`
rather than deleted — kept out of `words[i]` and out of every comparison form.
`U+0888` (`ARABIC RAISED ROUND DOT`) is never word-final in these releases, so
it stays inside `words[i]`; the kind `raised_dot` is reserved for the day one
is. The packages do not say what either sign means, and neither does this
format. `docs/known-issues.md` §5.

**Waqf marks are not comparable across muṣḥafs.** Warsh and Qālūn print one
general waqf sign where Ḥafṣ, Dūrī and Sūsī print seven distinct ones. This is
a difference of publishing convention, not of qiraah, and nothing here
normalises it.

**`marks` records ink, not divisions.** The ۞ counts disagree between the
releases — 199 in Ḥafṣ, Shuʿbah and Bazzī against 433–437 in the others — and
the symbol is emitted exactly as each release prints it, reconciled to nothing.
Two things follow, and a consumer needs both:

- the 199-releases mark the **240 rubu_al_hizbs** and the others the **480 thumns**, so
  `marks` of the two groups are not counting the same division;
- **a division can be printed in the muṣḥaf and absent from `marks`.** Where a
  sūrah heading occupies the place the inline symbol would take, the printed
  muṣḥaf states the division in a margin medallion instead, and the `.docx`
  releases carry no marginal apparatus at all. Ḥafṣ prints 199 of its 239
  markable rubu_al_hizbs; the other 40 are in the margin.

So `marks` answers "what symbols does this edition print, and where", not "where
are this muṣḥaf's divisions". The division layers answer that: `juz_starts`,
`hizb_starts`, and `rubu_al_hizb_starts` or `thumn_starts`.

## Divisions

The releases cannot supply the ḥizb and its parts alone, because a division
that falls at a sūrah opening is printed in the margin and the `.docx` carries
no margin. So the layer is built from two things:

| part | source |
|---|---|
| the opening of the Qurʾān at 1:1 | no muṣḥaf marks it |
| every inline ۞ | the release, as `marks` |
| the divisions marked only in the margin | read from the printed muṣḥaf, recorded in `sources/divisions/<key>-<unit>.json` |

The build adds the three and **refuses to publish unless the grid closes**: 240
or 480 in all, every margin reading on a word that carries no ۞ and on the page
the evidence states. `layers.derived.divisions` gives the three counts, and
`provenance.divisions` names the evidence file and the print it was read from,
each with its SHA-256.

| muṣḥaf | layer | inline ۞ | margin | print |
|---|---|---|---|---|
| Ḥafṣ | `rubu_al_hizb_starts` | 199 | 40 | `standard39-2.pdf` |
| Shuʿbah | `rubu_al_hizb_starts` | 199 | 40 | `shuba-1.pdf` |
| Warsh | `thumn_starts` | 435 | 44 | `warsh39-1.pdf` |
| Qālūn | `thumn_starts` | 436 of 437 | 43 | `qaloun-1.pdf` |
| Dūrī | `thumn_starts` | 433 | 46 | `douri-1.pdf` |
| Sūsī | `thumn_starts` | 433 | 46 | `sousi-1.pdf` |
| Bazzī | none | 199 | not read | no print was available |

Three things a consumer needs:

- **A file carries one subdivision.** `layers.absent` names the other with the
  reason, and names all three for Bazzī.
- **`juz_starts` and `hizb_starts` follow the print.** A juz is two ḥizbs, so
  `juz_starts[k−1]` is `hizb_starts[2·(k−1)]`. The v2 CSV starts a juz at another
  āyah at juz 4 and 11 in Ḥafṣ, 20 and 22 in Qālūn, and 11 and 26 in Dūrī and
  Sūsī. `layers.derived.divisions.juz_differs_from_layout` lists them per file,
  and `docs/known-issues.md` §11 has the detail.
- **Divisions belong to the muṣḥaf, not to the text.** Each file in
  `data/layers/` has its own, and `status` says whether they were read from that
  print. They were in Dūrī 1429, 1436 and 1443 and in Sūsī 1437, and all four
  divide at the same words.
- **The same division is not the same word across muṣḥafs.** Ḥafṣ and Shuʿbah
  divide at the same 240 words, and Dūrī and Sūsī at the same 480, but only
  183 of Ḥafṣ's 240 fall on a Qālūn thumn.

*۞ is the **rubu_al_hizb** sign; the ḥizb proper is the marginal label these
files do not carry.*

## Print layers

A printed edition that sets the same words on other pages and lines does not
need a second copy of the words. `data/print/<key>.json` (`quran-print-layers
1.0`, `schema/print-layers-1.0.json`) holds only what was read from the print:

| key | holds |
|---|---|
| `edition` | which printed edition; `approved` is empty where the source states no decision |
| `base` | the muṣḥaf file whose `words` every position indexes, with their count and SHA-256 |
| `page_starts`, `line_starts` | positions, as in a muṣḥaf file |
| `marks`, `mark_types` | the waqf signs of the print, as in a muṣḥaf file. They replace the base's waqf marks and no other kind |
| `layers.present`, `layers.absent` | what was read and what was not. **An absent layer is unknown, not the base's** |
| `layers.proof` | how many readings were proved in which way |
| `provenance` | the evidence files with their SHA-256, the scans or vector pages read, the method, the lists it was checked against, the open questions |
| `unproved` | candidates no reading proved. They are in no layer |

`words_sha256` is of the words joined with one line feed. A reader checks it
before using a position, and the build fails if the words change.

## Muṣḥafs by id

`registry/mushafs.json` names every muṣḥaf: `<riwayah>-kfgqpc-<year>`, with a word
for the printing where one year has several, such as `hafs-kfgqpc-1441-pocket`.
The build makes three files from it:

| file | holds | names a word by |
|---|---|---|
| `data/texts/<riwayah>.json` | the words of the riwāyah and their numbers | position in `words`, and `numbering` |
| `data/layers/<id>.json` | āyāt, pages, lines, signs and divisions of one muṣḥaf | shared number |
| `data/mushafs/<id>.json` | both, joined | position, as in `data/mushaf/<key>.json` |

The ready file is `quran-mushaf 1.1` (`schema/mushaf-1.1.json`): everything of
1.0 with fields added, so a reader of 1.0 that ignores unknown fields reads it.

- **The text is the KFGQPC package's.** `mushaf.letters` is `compared` in Dūrī
  1443, whose letters and vowel signs were held against its scan with no
  difference found (`provenance.print.limits` says how far that reaches). It is
  `not_compared` in every other muṣḥaf.
- **The waqf signs are those of the print**, in every published muṣḥaf. The
  words where a print differs from the package are in `sources/waqf/<id>.csv`,
  and `provenance.waqf` says what was compared and how: Dūrī 1429 at 4 words,
  Dūrī 1436 at 232, Dūrī 1443 at 375, Sūsī 1437 at 445, Warsh 1442 and Qālūn 1443
  at 2 each (7:122 and 43:65), Shuʿbah 1443 at none. The files by riwāyah,
  `data/mushaf/` and `data/texts/`, keep the package as it is.
- **۩, the sajdah line and ۞ are those of the print**, in every published muṣḥaf.
  Each was read from its own pages into `sources/signs/<id>.csv`, and
  `provenance.signs` gives the counts and every difference from the package. The
  build checks each file against that record. The saktah is the package's.
- **`status` says where each layer came from.** `print`: read from this printed
  muṣḥaf, or held against its pages and corrected to them. `package`: taken from the text package, and not checked against the
  print. `absent`: not known. A sign that was not looked for in a print is never
  reported as missing from it.
- **`year_basis` says what the year in the id rests on.** For Shuʿbah, Warsh and
  Qālūn it is the Complex's page artwork of that year: the package's āyah ends, pages
  and lines were held against it (`provenance.compared`). Warsh agrees everywhere.
  Four line starts of the package differed and follow the artwork, one word each: Qālūn 4:90 and 24:35, Shuʿbah
  23:50 and 74:53. The three Dūrī muṣḥafs and Sūsī 1437 state their year in
  their closing pages, and their pages, lines and āyah ends were read from their
  scans (`sources/layouts/<id>/`, `provenance.print`).
- **Two muṣḥafs over one text can count āyāt differently.** 67:9 is counted in
  Dūrī 1429 and 1443 (6,218) and not in Dūrī 1436 and Sūsī 1437 (6,217).
  `counting.measured_from.print` names the print whose āyah marks were counted.
  `counting.declared_by` keeps what its closing pages say, which for 1429 and
  1443 is 6,214.
- **`word_changes`** lists the words a muṣḥaf writes otherwise than the text, by
  number, as `replace`, `join` or `split`. It is empty in every muṣḥaf now.
- **`font`** is the font the text was released with, which is the one that draws
  its codepoints. **`print_font`** names a font in `data/print-fonts/` that draws
  the signs as that print does, or is `null`. Ḥafṣ 1405 has one.
- **`sūrah:āyah:word` is an address in one muṣḥaf.** Two muṣḥafs can give one
  word different addresses, where they count āyāt or join words differently.
  Give the muṣḥaf id with it, and join data on the number.

A muṣḥaf with `status: no_data` in `data/mushafs.json` is only named so far. A
page count is not limited; a muṣḥaf that prints a part of the Qurʾān is listed
with its `scope`, and the build cannot make its files yet.

## The text is the release's, codepoint for codepoint

`words[i]` is what the package writes. Nothing is stripped and nothing is
normalised; every file says so in its `normalization` block:

```json
"normalization": { "applied": "none", "note": "…" }
```

One word is an exception: Qālūn 20:134, where the release types ۖ before the last
sign of the word and `marks` gives it after the word, as the print does
(`docs/known-issues.md`, 8b).

Two consequences a consumer needs.

**The kashida is usually a seat.** Where a hamzah, a small high yeh or a dagger
alif has no letter of its own to sit on, the releases write it on `U+0640`:
`يَطَـُٔونَ` at 9:120 is ṭāʾ with its fatḥah, then the kashida carrying the
hamzah, then the ḍammah that belongs to the hamzah. This is load-bearing,
because **mark order alone does not say which letter a mark belongs to** — it
is the order the release draws them in. Where the two marks fall on opposite
sides of the line the owner is recoverable (`بِـَٔايَٰتِ`: the kasrah below is
the bāʾ's, the fatḥah above the hamzah's); where both sit above it, only the
seat separates them, and what precedes it belongs to the letter before it while
what follows it belongs to the sign on it. Six words in Ḥafṣ turn on this —
9:120, 23:108, 30:10, 33:27, 48:25, 53:31. See `docs/known-issues.md` §4.

**The text is not NFC.** The releases write a shaddah before its vowel where
NFC writes it after, in 22,000 of Ḥafṣ's 84,000 tokens, and write `ا` + `ٓ`
where NFC composes `آ`, 2,946 times more. Both forms are canonically
equivalent, and normalising would make the published text differ from the
package it claims to be, so the package wins. **For text comparison across
datasets, normalise both strings to NFC before comparing.** If you record
character offsets, compose without reordering instead: NFC's re-sort of the
marks moves positions inside 22,114 Ḥafṣ words, and its compositions are
four adjacent pairs that can be replaced in place (`docs/known-issues.md` §5c).
The derived forms —
`rasm`, `pointed`, `plain` in the word index, and the search fold — are
computed from the NFC form already, so alignment, search and the word index are
unaffected either way.

**Normalise a copy to compare; display `words[i]` as it is.** The KFGQPC fonts
are built for the releases' encoding, not for NFC's. The Ḥafṣ and Shuʿbah fonts
have no glyph for `U+0622` `آ`, because their releases never write one, and NFC
composes 2,945 and 2,949 of them; the Warsh and Qālūn fonts have none for
`U+06D3` `ۓ`, which NFC composes 20 times in each. Chromium decomposes such a
letter again and draws it from the font. Safari on iOS draws it from a fallback
font instead, and the letter no longer joins the one before it. The Dūrī, Sūsī
and Bazzī fonts have every letter NFC produces. Text shown to a reader should be
the published string, untouched.

What one shaper does with a normalised word is measured, not assumed. Every
word of all seven muṣḥafs is shaped by HarfBuzz with its own font three times —
as published, after NFC, after NFD — and the glyphs and their positions are
compared: no word is drawn differently. `data/font-glyphs/<key>.json` records
the result under `normalization`, and `conformance/display_test.py` fails the
day one is. That is a statement about HarfBuzz at the version pinned in
`conformance/requirements.txt`, and about no other shaper; the Safari result
above is why the advice stands.

**Removing a codepoint is not normalising.** The kashida in particular must
stay: besides seating a sign, it is part of what the font matches when it
draws a stretch of a word as one glyph (see *Font*). Without it the glyph is
not chosen: the word of 17:7 in Ḥafṣ that holds a kashida is drawn with one
such glyph, and with none of the listed glyphs once the kashida is taken out
(`conformance/display_test.py` holds both).

The kashida, the editorial signs and the invisible controls are ink, not
letters: `rasm`, `pointed` and `plain` drop all three, the search fold drops
them, and two words that differ only by one of them are one word.

## Page is read; line follows a print

**Page** is read from the release. Every `.docx` marks its page turns
explicitly — 603 `<w:br w:type="page"/>` elements, giving 604 pages. Checked
against the v2 CSVs, the page of every āyah agrees. It is available for **all
seven muṣḥafs, Bazzī included**, which has no CSV at all.

**Line is not encoded in any release.** The Word document breaks its own lines,
and those are not the lines of a printed muṣḥaf. So the package is matched to a
print by what it does state, its āyah ends and its pages, and the lines are
taken from that print:

| text | print it follows | line starts corrected, of 8,820 |
|---|---|---|
| Ḥafṣ | `hafs-kfgqpc-1441` | 2 |
| Shuʿbah | `shubah-kfgqpc-1443` | 2 |
| Warsh | `warsh-kfgqpc-1442` | 0 |
| Qālūn | `qalun-kfgqpc-1443` | 2 |
| Dūrī | `duri-kfgqpc-1436` | 573 |
| Sūsī | none found | inferred lines kept |
| Bazzī | none found | inferred lines kept |

A text follows a print only where **every** āyah end and every page start is the
same. The build stops if one is not.

- `layers.derived.line` names the print in `print`, says where its lines were
  read in `read_from`, and counts the line starts it corrected. The score of the
  lines first inferred from the document is kept in `inferred_from_package`.
- Where `print` is `null`, `print_reason` says why, and `line_starts` is the
  inference from the document's breaks. Treat it as an aid to layout, not as a
  citable fact.
- `line_disagreements` lists every āyah where an inferred line differs from the
  v2 CSV. It is empty where the lines come from a print, and in Bazzī, which has
  no CSV to be scored against.

See `docs/known-issues.md` §6.

## Departures from the source

A shared numbering is only stable because the alignment sometimes overrides a
package's own spacing — splitting what one source printed joined. A file
claiming to *be* that muṣḥaf has to say where that happened, so every one is
listed, addressed by position:

```json
"resegmentation": [
  { "positions": [11633, 11634], "surah": 4, "ayah": 91,
    "kind": "joined_in_source",
    "source_text": "مَا رُدُّوٓاْ",
    "emitted": ["مَا", "رُدُّوٓاْ"],
    "riwayahs_agree": true }
]
```

`riwayahs_agree` of `true` means every muṣḥaf reads the run identically once
re-segmented — a source that lost a space, not a muṣḥaf that really prints the
words joined. The list is present even when empty, so silence is never
ambiguous. In the current sources: **Dūrī 5, Bazzī 3, Qālūn 1**, and none for
Ḥafṣ, Shuʿbah, Warsh or Sūsī.

## Imlāʾī

Published for **Ḥafṣ only**, because the Ḥafṣ v2 release is the only package with
an `aya_text_emlaey` column. It is **never generated**: deriving it by rule for
the other six would be this project asserting a spelling no source states.

The column is per āyah, so it is brought down to the word. 6,175 of 6,236 āyāt
hold exactly as many imlāʾī tokens as ʿUthmānī ones and map across directly. In
the other 61 the imlāʾī side always has *more* — it writes `أو لا` where the
ʿUthmānī line writes `أَوَلَا` — never fewer; those are matched on the skeleton
and joined, so an entry is always one string. A word the chain cannot resolve
is `null`. `layers.derived.rasm_imlai` reports the totals.

## Font

Every muṣḥaf file names the font its text is set in:

```json
"font": { "family": "KFGQPC Warsh Uthmanic Script", "file": "UthmanicWarsh-v-3.0.ttf",
          "package": "UthmanicWarsh-v-3.0.zip", "member": "UthmanicWarsh-v-3.0.ttf",
          "sha256": "…", "publisher": "https://fonts.qurancomplex.gov.sa/" }
```

It is the `.ttf` KFGQPC ships in the same package as the text, and it is
**required, not decorative**: the words use codepoints — the Arabic Extended-B
alefs of Warsh, Qālūn and Sūsī, the open tanwīn marks, the waqf signs — that
only this font is guaranteed to draw. A general Arabic font shows gaps where
those letters should be. `family` is read from the font's own name table so
a stylesheet or a `Typeface` can refer to it exactly; `file` is the copy under
`data/fonts/`, hashed like every other emitted file in `manifest.json`.

The `font` block also says which one to ship with which text, because each
muṣḥaf has its own: seven files, one per riwāyah, not one font for all seven.

### Where the font draws more than the codepoints say

The font does not draw every word sign by sign. For some stretches of two or
more letters with their marks it substitutes one glyph drawn for that stretch.
In the five muṣḥafs that print a sajdah line, every word under one is drawn
this way. What such a glyph shows is the font's drawing, and it need not be
the signs the codepoints name. The word of 17:7 in Ḥafṣ that holds a kashida
is the plain case: its glyph, `gly030` in `data/fonts/UthmanicHafs-v-3.0.ttf`,
shows a small wāw and a maddah when drawn — a reading by eye of the rendered
glyph, which no test here makes — and the word contains neither `U+06E5` nor
`U+0653`, which `conformance/display_test.py` does hold. The word is correct;
the two signs live in the font.

`data/font-glyphs/<key>.json` (`schema/font-glyphs-1.0.json`) lists, for each
muṣḥaf, every such glyph with the run of glyphs it replaces, the codepoints
that run was shaped from, and the positions in `words` of the words it draws.
It is derived by reading the font's GSUB table and shaping every word; nothing
in it is kept by hand, and the file states the rule it applies under
`definition`. Two uses:

- **Counting or classifying signs from codepoints.** In a listed word the
  codepoints are what the release writes, and the picture is the glyph's. A
  count taken from the string describes the string.
- **Substituting another font.** The replacement has no such glyph, so it
  draws a listed word from its codepoints alone.

The layer says *that* a word is drawn this way. *Which* signs the glyph shows
it can say only where the font does: a glyph the font assembles from other
glyphs carries `assembled_from`, naming them — the lām-alif with a maddah in
Warsh, Qālūn, Dūrī, Sūsī and Bazzī. Every other listed glyph is an outline of
its own, and reading its signs needs an eye or the printed page.

## Provenance

Every file names the KFGQPC release it came from, with a SHA-256 — in the file
itself, not only in the manifest, because a muṣḥaf file will be copied and
vendored on its own and a text whose edition cannot be named is not citable.

`data/manifest.json` carries the same hashes for every source package,
for the vendored qiraat-ayah-map data, and for every emitted file, and lists
the normative set.

`generated` is the **edition date of the dataset**, not the day the file
happened to be written. It is declared once in the pipeline and committed
alongside the data it describes, so that rebuilding an unchanged commit — today,
or in ten years — produces the same bytes and therefore the same hashes in the
manifest. A date read from the clock would move every checksum in the dataset on
a build that had changed nothing, which is the opposite of what a manifest is
for. A release pipeline that wants to stamp its own date can export
`SOURCE_DATE_EPOCH`, the reproducible-builds convention; the date is read from
it, in UTC, when it is set.

## What each file declares

`layers.present` and `layers.absent` say what a file carries and why it lacks
whatever it lacks, so a consumer can check before querying instead of
discovering a missing key at runtime. Bazzī:

```json
"absent": { "juz": "no v2 package released for this riwāyah",
            "rasm_imlai": "column not present in this riwāyah's release",
            "hizb": "no printed muṣḥaf of this riwāyah was read: …",
            "rubu_al_hizb": "…", "thumn": "…" }
```

Bazzī still has `page_starts`, because page comes from the `.docx` that every
muṣḥaf has.

## Known issues

Listed in full in [`known-issues.md`](known-issues.md): the lines of Sūsī
and Bazzī, which follow no print, the ۞ discrepancy, the incomparable waqf
conventions, Bazzī's missing layers, the imlāʾī residual, and the open counting finding at 78:40.

## The names

Every key here spells its concept the way the [Quran.ws terminology
standard](https://github.com/quranws/guidelines) does, so that a field in this
dataset means what the same field means in another Quranic one.
`.terminology.json` records how this repository is read against that standard —
which trees are vendored, which words are ordinary English here, and which
names belong to somebody else — and `audit_terminology.py --strict` passes with
no finding. Names this repository does not own are quoted, not chosen: the
KFGQPC package, member and font names, the columns of their CSVs (`sura_no`,
`aya_text_emlaey`) and the Unicode character names.
