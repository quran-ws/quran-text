# Changelog

Notable changes to the published format and the data. The format is
`quran-mushaf 1.0`, declared in every file and specified in `docs/format.md`.

This project has not had a tagged release yet; everything below is unreleased.

## Unreleased

### Word index 2.0

- **`data/word-index.json` no longer repeats every muṣḥaf's text.** `forms`, `groups`
  and `ayah` are gone, and the file is 20 MB where it would have been 144 MB. A
  muṣḥaf's spelling and āyah are in its own file, joined by its `numbering` block;
  `data/word-index.csv`, `data/differences.json` and the SQLite file still carry them.
  A new field `differs` is `true` where the muṣḥafs do not all spell the word alike.
  **This breaks code that reads `forms` from the JSON.** Schema:
  `schema/word-index-2.0.json`.
- The six libraries take the muṣḥafs to compare: `index.attach(hafs, warsh)`, then
  `forms`, `form(key)`, `groups` and `ayah` answer for those. `form` of a muṣḥaf that
  is not attached is an error, not a null. They still read a 1.0 file.

### Decoded texts

- **The audit of the decoded muṣḥafs is accounted for.** `pipeline/tools/hqpb_audit.py`
  tests every tier-2 word against the Ḥafṣ word where the document leaves it
  uncoloured, and against the KFGQPC release of the same rāwī where there is
  one. It found glyphs read wrong (the alef of Warsh's naql read without its
  vowel in some two thousand words, the eased hamzah's dot, lām-alef glyphs
  with built-in signs, the hāʾ of ṣilah) and signs placed where they are typed
  and not where they are printed; all are fixed, each from the page it was
  read on (`inspected.json`). What is left is what the documents print, entered
  pattern by pattern in `sources/islamweb/decoder/audit-accepted.json` with how
  it was checked. See `docs/known-issues.md` §20.
- A word the build cuts differently from the typist keeps its colour
  (قَد جَّآءَكُم typed as one word had lost it).
- **Every text is checked against a scanned print.** All twenty riwāyāt were
  read against a scanned muṣḥaf of the same riwāyah (KFGQPC, Dār al-Muhājir,
  Rājiḥ's margin muṣḥaf) — every page of all twelve prints, 7,145 pages in all; the record is in `sources/scan-audit/`.
  It found four more slips and one decoder pattern in more documents, now
  corrected. Four sweeps over every word (consistency within a rāwī, between the
  two rāwīs of a reader, and across the Kūfī readers) found 58 more, each settled
  against nquran.com, and the full read 38 more. A blind recall test (38 of 48 planted errors found), a check of every yāʾ/tāʾ/nūn reading against Quranpedia's table and a margin check of 101 places the filter had hidden found two more Qunbul slips (6:32, 22:55); Sorting the 3,701 places that differ only in signs found one Khallād slip (2:25). See `docs/known-issues.md` §22.
- **The tailed ring is no longer read as the oval.** Three glyphs the documents
  draw over a letter that is never read were decoded U+06E0 (read in pause) and
  are now U+0652: Khallād at 22:23, 33:66, 35:33 and 76:15, Dūrī at 33:10 and 33:66, سَلَٰسِلَاْ (76:4) in
  nine documents, and the hāʾ of 2:259 and 6:90 in five. See
  `docs/known-issues.md` §22.
- A tanwīn some documents type after its alef (رُحۡماࣰ, 18:81) is written before it,
  as in the rest of the text.
- **The open cases are decided.** The 168 questions prepared for reviewers and the
  questions left open in the docs were ruled on by AI agents from the books of
  the ṭarīq (no scholar has confirmed them): 78 new corrections, and one
  withdrawn in six texts (the imālah dot of بِٱلۡحُسۡنَى at 53:31, where it is for
  pause only). See `docs/known-issues.md` §22 and
  `sources/scan-audit/open-cases.json`.
- **The texts are checked against the two poems.** 118 new corrections of the
  documents' slips, two amended (لِّيُنذِرَ, 36:70 in Dūrī and Sūsī) and five
  withdrawn (كَلِمَةُ at 7:137 in three texts; the doubled wāw at 40:26 in Dūrī and
  Sūsī). 861 corrections in all, decided by AI agents; no scholar has confirmed
  them. 24 corrected words that held U+0622 are written U+0627 U+0653, as in the
  rest of the text.
- Qunbul 17:98 reads بِأَنَّهُمُۥ; the decoder had kept the wrong one of two vowels.
- The Dūrī release keeps its imālah mark at the end of a word (الٓر۪, طه۪: seven
  words); it had been listed as a waqf sign.
- Imlāʾī covers all of Ḥafṣ: six āyāt had none.
- The strict decoder audit leaves out words a decided correction changed, and
  Idrīs's words that are Isḥāq's.
- **Decided corrections are applied, and listed.** The panel's places across the
  documents, decided by a panel
  of qirāʾāt specialists from the tables, the books of each riwāyah, the KFGQPC
  release and the printed page, are corrected in the published text. Each file
  lists its own in `corrections` with the printed form kept; see
  `docs/format.md`, *Corrections*.
- **Idrīs is published** (`idris`), the twentieth riwāyah. islamweb's `edris`
  document is glyph for glyph the `eshaq` one, which had been read as a
  mislabelled file; the sources say otherwise: on the Durra's ṭarīq the two
  rāwīs of Khalaf al-ʿĀshir read alike at every disputed word (Quranpedia's
  table, nquran.com). See `docs/known-issues.md` §17.
- **Each document's colours carry its own legend.** The meanings had been
  taken from one legend for all; they are now read from each document's
  printed legend, and a colour it does not name says so.
- The open imālah dot under the final letter of طه۪ (Warsh, 20:1) is a mark on
  the letter, kept on the word; it had been peeled off as a waqf sign.
- **The quran-text segmentation decides where a word ends.** A document that
  prints one quran-text word as two (لَّوۡ مَا at 15:7 in all nineteen
  documents; أَوۡ أَمِنَ at 7:98; أَوۡ ءَابَآؤُنَا at 37:17 and 56:48) is
  joined back into that word, as a word printed joined was already split.
  Each join is listed in the file's `resegmentation` with kind
  `split_in_source`, its `source_text` keeping the document's space. The four
  extra numbers these splits had made are gone: the shared numbering runs
  `1 … 77434` (was 77,438), so every number after 7:98 moves down by one to
  four. Word keys (`surah:pointed#occurrence`) are unchanged except for the
  occurrence counters of مَا in sūrah 15, أَمِنَ in sūrah 7 and ءَابَآؤُنَا in
  sūrahs 37 and 56.

### Libraries

- **All six libraries draw ḍabṭ styles.** Dart, PHP, Kotlin and Swift now render
  a word or a span in any `data/styles/` file, as Python and JavaScript did
  (`segments`, `styled`, `html`). The six give the same HTML for whole muṣḥafs.
- Python's `Span.html(style, ayah_marks=True)` put two spaces before the āyah mark.

### Format

- **Every islamweb document, nineteen riwāyāt.** Three more tier-2 muṣḥafs —
  `qunbul`, `ibn-dhakwan`, `duri-kisai` — and the islamweb document of each
  riwāyah KFGQPC publishes, as a second muṣḥaf of the same rāwī under its own
  key: `hafs-islamweb`, `shubah-islamweb`, `bazzi-islamweb`, `qalun-islamweb`,
  `warsh-islamweb`, `duri-islamweb`, `susi-islamweb`. Every muṣḥaf file gains
  `mushaf.rawi` (equal to the key except for these seven) and the catalog
  `rawi`. Six documents islamweb no longer serves as text are taken from
  archive.org (`sources/islamweb/ARCHIVE.json`; `provenance.text.origin.host`).
  `calibration.json` gains `compared`: the decoder's agreement with the KFGQPC
  text on four documents it was not learned from.
- **Format 1.1: a second provenance tier, and nine more riwāyāt.** Every muṣḥaf
  file now states `provenance.tier` (1: a KFGQPC data release, read as
  published; 2: a document by someone else, decoded here) and
  `provenance.authority`. Nine tier-2 muṣḥafs are added — `hisham`, `khalaf`,
  `khallad`, `abu-al-harith`, `ibn-wardan`, `ibn-jammaz`, `ruways`, `rawh`,
  `ishaq` — decoded from the islamweb PDFs of those riwāyāt with a
  glyph table learned on Qālūn, Shuʿbah and Warsh (`docs/sources.md`, *Tier 2*;
  `docs/method.md`, *Decoding*). A tier-2 file carries `provenance.decoder`
  (the table, its checksum, its measured accuracy), `normalization.applied:
  "decoded"`, a stand-in `font` with `guaranteed: false`, `layers.derived.text`
  (notation, unknown glyphs, printed-number slips), and a `colors` /
  `color_types` / `color_runs` layer for the documents' colouring, by word and
  by character. `mushaf.key` may now
  contain hyphens (the rāwī ids of `qiraat.json`). `data/word-index.json`
  gains `tiers`; `data/catalog.json` gains `tier` and `authority` per riwāyah.
  Additive for tier-1 files apart from `format_version`, `provenance.tier`,
  `provenance.authority` and `font.guaranteed: true`. The schema is
  `schema/mushaf-1.1.json`; `mushaf-1.0.json` is kept as published.
  Tier 2 is never preferred over tier 1: only tier-1 editions vote on
  counting anchors, the plene/defective ā warrant is tested on tier 1 alone,
  and a tier-2 file's unexplained āyah ends are listed, not failed. The shared
  numbering grows from 77,434 to 77,438 — four words only tier-2 files
  carry; tier-1 files are otherwise unchanged in content. The decoder's one
  inference — ى or ي for the dotless final yāʾ, as the tier-1 texts spell the
  word — is declared per file as `layers.derived.text.yeh_resolved`.
  The decoder was then held to the page, glyph by glyph. The first table
  read as nothing every waqf sign of every document (the Warsh and Qālūn
  releases do not encode them, and outvoted the Shuʿbah release), the waṣl
  sign after a prefix, the red imālah dot of the Khallād file, the small yāʾ
  of إِبْرَٰهِۧمَ and a dozen rarer signs; it read the HQPB7 font — a mark font —
  as letters, which put two one-letter "words" into the Abū Jaʿfar files; and
  it set the marks of لله and لِأَ on the wrong letters. All of that is
  corrected (`docs/method.md`, *Decoding*), the tier-2 files carry their waqf
  signs, and against the Shuʿbah release the decoded Shuʿbah document now
  agrees in 99.98% of words by rasm and 99.4% sign for sign.
  `calibration.json` gains the declared differences of hand between the
  documents and the releases, the list of every word outside them, and for
  every file the glyphs read as nothing. The stand-in font of a tier-2 file is
  the Sūsī v3.0 font: the Ḥafṣ and Shuʿbah fonts map the imālah dot (U+06EA)
  to a placeholder glyph, and the Sūsī font draws every character the nine
  texts use.
  A second pass then asked each decoded text which of its word forms no KFGQPC
  text has, and which carry signs no word can (`docs/known-issues.md` §19).
  It found what the calibration files could not show, because only the other
  documents use the glyphs: a second design of the small yāʾ read as a hāʾ
  (بِهِۦ published as بِهِه, some 1,060 words each in the Hishām and Isḥāq
  files); the ṣād under a small sīn of the Ruways file read without its ṣād;
  the lāzim mīm and the three dots of four files read as the ṣād-lām-yāʾ pause
  sign; the hamzah on a stroke of the line written without the stroke, which
  joined it to the letter before (ٱلسَّيِّـَٔاتِ); the ḍammah of ṣilat al-mīm
  written after its small wāw; and some thirty rarer glyphs. The notation
  changes with it: the sukūn is U+06E1 and the ring over a silent letter
  U+0652, as the Ḥafṣ and Shuʿbah releases write the two signs the documents
  draw (they were both U+0652); a filled dot under a letter is U+065C and an
  open one U+06EA, by the glyph's outline (they were both U+06EA); an eased
  hamzah printed as a dot on the line is U+0887; a small ẓāʾ over a ḍād is
  U+08CD. Two things are new in the method and declared in the file: a vowel
  the document types on the letter beside its own is moved to it
  (`layers.derived.text.vowels_moved`), and a run of words the glyphs alone
  get wrong is read off the page as a `word` entry of `inspected.json`.

- **What the font draws beyond the codepoints is published, and normalisation
  is measured.** New `data/font-glyphs/<key>.json`, one per muṣḥaf
  (`quran-font-glyphs 1.0`, `schema/font-glyphs-1.0.json`). It lists every
  glyph the muṣḥaf's own font substitutes for two or more letters with their
  marks, and the words it draws: 29 glyphs and 469 words in Ḥafṣ. In such a
  word the picture is the glyph's and need not be the signs the codepoints
  name; the word of 17:7 in Ḥafṣ that holds a kashida is drawn with a small
  wāw and a maddah it does not contain. The same pass shapes every word as
  published, after NFC and after NFD: HarfBuzz draws no word of any of the
  seven muṣḥafs differently. Both are derived from the font and the text by
  `pipeline/font_glyphs.py`, and `conformance/display_test.py` holds them in
  CI, the layer against a second implementation of its rule. The build itself
  still needs only the standard library; shaping has its own pinned
  `conformance/requirements.txt`. Additive: no existing file or key changes.
- **The ḥizb and its parts are published as layers.** A muṣḥaf file gains
  `hizb_starts`, the 60 ḥizbs, and the subdivision its printed muṣḥaf uses:
  `rubu_al_hizb_starts` (240) in Ḥafṣ and Shuʿbah, `thumn_starts` (480) in
  Warsh, Qālūn, Dūrī and Sūsī. A file carries one subdivision, never both, and
  `layers.absent` names the other with the reason. The releases alone cannot
  supply the layer, because a division at a sūrah opening is printed in the
  margin and the `.docx` has no margin, so the margin of each printed muṣḥaf
  was read and recorded in `sources/divisions/`, keyed by āyah. The build adds
  those readings to the inline ۞ and fails unless each grid closes.
  `provenance.divisions` names the evidence file and the print, each with its
  SHA-256, and `layers.derived.divisions` gives the counts. **Bazzī has none of
  the three**: no printed Bazzī muṣḥaf was available. `juz_starts` is unchanged
  and still follows the v2 CSV; it differs from the print at six juz starts,
  which each file lists under
  `layers.derived.divisions.juz_differs_from_layout` (#53, #61, #63). The six
  client libraries expose `hizb`, `rubu_al_hizb` and `thumn` beside `juz`, and
  `/download` takes a `hizb` scope and field. Additive: no existing key
  changes.
- **The two counting questions are spelled the same way in both repositories,
  and a printed count names the release it was measured from.** The `counting`
  block gains `system_printed` — `system` again, under the name that says which
  of the two questions it answers — so that it sits opposite
  `system_associated_with_qari` as an obvious pair rather than one named field
  and one unnamed default. `qiraat-ayah-map` now publishes the same two words,
  as `counting_system_printed` in its new `data/printed-editions.json` and
  `counting_system_associated_with_qari` in `data/qiraat.json`, so a join can be
  written against either side without translating names.
  `counting.measured_from` names the publisher package and year the printed
  count was measured from: printings of one muṣḥaf disagree with each other, so
  a printed count is a statement about one release and never about a muṣḥaf in
  general. **Dūrī is measured from the 2022 `UthmanicDouri_V20.zip`** while the
  other six are on 2026 v3.0 releases, and that is now visible in the counting
  block instead of only in `provenance`. `data/catalog.json` gains
  `counting_system_printed` and `counting_measured_from`, and `data/counting.json`
  carries both on every edition row and in the `association` block. Additive
  throughout: `counting.system` and `catalog.counting_system` keep their names,
  their values and their meaning.
- **The upstream attribution is read under either of its names.** `qiraat.json`
  is being renamed upstream from `counting_system` to
  `counting_system_associated_with_qari`, for the same reason the field was
  split here. `attributed_system_id` accepts either and fails loudly on
  neither, so refreshing the vendored copy across that rename changes nothing
  published (qiraat-ayah-map#12).
- **A muṣḥaf file says what `words` is not.** `layers` gains a `text` block
  stating that `words[i]` carries no mark, that joining `words` with a space is
  neither the text the muṣḥaf prints nor what `/download` returns, and the two
  conventions that rebuild the printed text exactly: a mark whose `side` is
  `after` is appended to its word with no space, one whose `side` is `before` —
  ۞ — is written before it separated by a space. Both were true before and
  neither was written down where a consumer reading `words` would meet it;
  getting the second one wrong changes 199 āyāt in Ḥafṣ silently (#21).
- **The text is the release's, codepoint for codepoint.** The build no longer
  strips anything and no longer normalises. Three classes had been deleted on
  the reading that they are not text, and the reading did not survive the
  corpus:
  - **the kashida** `U+0640` is usually a *seat* — 535 of Ḥafṣ's 536 carry a
    hamzah, a small high yeh or a dagger alif that has no letter of its own.
    Deleting it left two marks in one run with nothing to say which belonged to
    the letter and which to the hamzah (9:120, 23:108, 30:10, 33:27, 48:25,
    53:31), let NFC compose `سَيِّـَٔاتِ` into `سَئَِّاتِ`, a spelling no muṣḥaf
    prints, and changed what the font draws;
  - **the invisible controls** — 14 in Warsh, one each in Dūrī and Sūsī — are
    kept for the same reason: they are in the package;
  - **NFC** is no longer applied. The releases write a shaddah before its
    vowel where NFC writes it after (22,000 of Ḥafṣ's 84,000 tokens) and write
    `ا` + `ٓ` where NFC composes `آ` (2,946 more). Every file now carries a
    `normalization` block saying `"applied": "none"` — **compare text across
    datasets by normalising both sides to NFC first**. The derived forms
    (`rasm`, `pointed`, `plain`, the search fold) are computed from the NFC
    form, so alignment, search and the word index are unchanged.

  **This changes 22,000–24,600 word strings per muṣḥaf**, every one of them
  back towards the package. `rasm` and `pointed` are unchanged in all 77,434
  words, the 277 published differences are unchanged, and 40 `plain` forms are
  corrected.
- **The ṣaḥḥa is a mark, not a deletion.** `U+08CC`, printed 9,950 times in the
  v3.0 Warsh document, was stripped because it reached the alignment key. It is
  now peeled like a waqf mark and published in `marks` as the kind **`sah`**
  (9,946 of them; the other four sit on basmalah words no edition publishes),
  with `raised_dot` for `U+0888`. Both are dropped by every
  comparison form, which is where the problem actually was. The word index
  gains an optional `editorial` field, the six client libraries and the
  download service gain the two kinds, and `mark_signs` names both codepoints.
- **`build.py` now checks that nothing is dropped.** `check_nothing_dropped`
  compares every codepoint in each release against the codepoints in that
  muṣḥaf's published `words` and `marks`; anything in the package and in
  neither field fails the build unless it is declared — the āyah mark, its
  digits, and the space. Both deletions above were invisible to every existing
  check, because both sides of each comparison had been through the same
  stripping.
- Every name now follows the [Quran.ws terminology standard](https://github.com/quran-ws/guidelines):
  `sura`/`suras`/`sura_starts` are `surah`/`surahs`/`surah_starts`, the āyah <!-- terminology: ignore -->
  map's `ayat` is `ayahs`, the muṣḥaf's `imlaei` is `rasm_imlai`, the word <!-- terminology: ignore -->
  index's `uthmani` is `rasm_uthmani` and its `simple` is `plain`, `qari_en`/ <!-- terminology: ignore -->
  `qari_ar` are `qiraah_en`/`qiraah_ar`, `riwayat` is `riwayahs`, `pos` is <!-- terminology: ignore -->
  `position`, and the ۞ mark's kind is `division`.
- The riwāyah keys are `shubah`, `qalun`, `duri` and `susi`, so the muṣḥaf files
  are named for them.
- `counting.khilaf[]` entries carry `authorities_named`. `follows` and `against`
  are still always present; the flag says whether they are empty because the
  source does not name the two sides, rather than because there is no
  disagreement.
- The schema `$id` values resolve. They pointed at a GitHub path that serves
  nothing.
- **The sajdah line is a mark, not a letter.** The horizontal line drawn over
  the words that make the sajdah due — خط السجدة — is encoded by the releases
  as U+06E4 ARABIC SMALL HIGH MADDA at the end of each word it covers. It was
  published inside `words[i]`, where it read as a maddah the word does not
  have. It is now peeled off like a waqf mark and published in `marks` as the
  kind `sajdah_line`, with U+06E4 added to `mark_signs`. **This changes 26
  word strings** in each of Ḥafṣ, Shuʿbah, Bazzī, Dūrī and Sūsī (Warsh and
  Qālūn draw no such line and had none), and the word index gains an optional
  `sajdah_line` field beside `sajdah`. A consumer reading `words[i]` alone now
  gets the word without the line; re-attaching a word's `after` marks in the
  order `marks` lists them reproduces the printed token exactly. See
  `docs/format.md`, *Marks*.

### Data

- **Dūrī's open tanwīn folds the right way round.** The 2022 (V20) file writes
  open tanwīn al-fatḥ as `U+0657` and al-ḍamm as `U+065E`; `NOTATION_FOLD` had
  the two swapped, so `folded` turned هُدٗى into هُدࣱى, a spelling no riwāyah
  has. Against the other six riwāyāt on the same words, `U+0657` stands where
  they write `U+08F0` 17,389 times, and `U+065E` where they write `U+08F1`
  10,791 times. **4,252 words move from `diacritic_variant` to `identical`**
  (40,626 → 44,878). Same-qiraah agreement rises by about six points for every
  pair that includes Dūrī, and the cross-release check now finds 2 āyāt of
  Ḥafṣ with a difference in marks or vowels, down from 2,819. Changed: `folded`
  and `status` in the word index, `variants.csv`, the reports and
  `quran.sqlite.gz`. The muṣḥaf files and `words` are untouched (#67, reported
  by a contributor aligning the seven riwāyāt for a speech dataset).
- **Warsh's 13 sajdah words re-attach to what the release prints.** The release
  writes the ṣaḥḥa before ۩ (`يَسْجُدُونَ࣌۩`); `marks` listed ۩ first, so
  following the file's own re-attaching rule gave a token the release never
  prints. `marks` now keeps the order the release wrote the trailing signs in.
  Only the order of those 13 pairs changes; no word, sign or position does
  (`docs/known-issues.md` §5).
- **`quran.sqlite.gz` gains `mark.seq`**, a mark's place among its word's
  marks, so the order the release prints them in is a column rather than an
  accident of row order. Additive: no existing column moves.
- **Printed lines are exact for Ḥafṣ and Shuʿbah** — 6,236 of 6,236, up from
  6,131. A sūrah heading was being charged two lines rather than one; the error
  cancelled against the page-break reset for a page's first heading, so only
  pages carrying two or more headings were wrong. Warsh, Qālūn, Dūrī and Sūsī
  improve correspondingly. What remains is not reconstruction error
  (`docs/known-issues.md` §6).
- **No edition has an unexplained āyah end.** Bazzī counting 78:40 ﴿قريبًا﴾ is
  cited to al-Qāḍī's *al-Farāʾid al-Ḥisān*, which records khilāf inside the
  Makkī count at that word, and moves from `open-findings.json` to
  `khilaf.json`. `open-findings.json` is now empty (§1b).
- The 6,218 āyah total that this repository could not reconcile belongs to
  **Sūsī**, not Dūrī: KFGQPC moved the Sūsī division at 67:9 between its 2022
  and 2026 releases (§1).

### Documentation

- `docs/known-issues.md` §5c records that the releases do not agree with
  themselves about composing `ئ`: Ḥafṣ writes it as `ي` + `U+0654` once in
  909 (35:43, composed in the 2022 release and decomposed in the 2026 one),
  Shuʿbah once, Dūrī and Sūsī 22 times each, and the other three never. The
  two spellings are canonically equivalent and no comparison form sees the
  difference; it surfaced only once the text stopped being NFC-normalised.
- `docs/known-issues.md` §7 explains the ۞ counts rather than leaving them
  unreconciled: two conventions (240 rubu_al_hizbs and 480 thumns), 1:1 never
  markable, and every other absence at a sūrah opening, where the printed muṣḥaf
  states the division in a margin medallion the releases do not carry.
- §11 records that the Ḥafṣ v2 CSV's juz column disagrees with the muṣḥaf's own
  printed marks at juz 4 and juz 11. Recorded, not corrected.
- `docs/verify-in-print.md` lists what is still unknown and the page to look at.
- `docs/sources.md` adds a printed muṣḥaf, the only source here that is not a
  KFGQPC package, used for the marginal apparatus the packages omit.

### Project

- Moved to `quran-ws/quran-text`.
- **CC BY 4.0** over everything, including the six client libraries, which each
  bundle the dataset. `NOTICE.md` states what the licence cannot cover.
- CI runs the build, the tests, the service suite, the client library on the
  Python version it claims, and the terminology audit.
- `build.py` exits non-zero when its checks find anything.
- **`check_printed_text`** re-attaches every published file's marks by the
  file's own rule and requires the package's exact text, character by character
  and in order. The reference is reread from the package, not taken from the
  loader, so a deletion in the loader — where the kashida and the controls used
  to go — fails it too. The existing checks compare kinds of codepoint and
  skeletons, so none of them fails on NFC re-applied, on a kashida dropped from
  some words but not all, on the `يَـُٔودُهُۥ` → `ئَُودُهُۥ` composition, or on
  the Warsh mark order above. This one fails on all of them.
- A kashida, an editorial sign or a control no longer counts as a letter when
  the build splits two words a release printed joined, so a kashida's hamzah
  stays with the word it belongs to. No current word is affected.
