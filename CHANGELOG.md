# Changelog

Notable changes to the published format and the data. The format is
`quran-mushaf 1.0`, declared in every file and specified in `docs/format.md`.

`1.0.0` is the first tagged release of the data. The packages in the registries have
versions of their own.

## 1.0.1

The `generated` date stays 2026-12-31: the files by riwāyah do not change, and that date
tells the JavaScript package whether its copy is stale.

- **Each muṣḥaf has the sajdah signs and ۞ of its own print.** They were copied
  from the KFGQPC Word package, which does not always agree with the print
  (`docs/known-issues.md` §7b). In `data/mushafs/` and `data/layers/`:
  - Qālūn 1443: ۩ removed at 53:61. ۞ moved from 39:51 to 39:50, and added at 44:48,
    80:33, 81:15 and 83:7. It now has 11 ۩ and 441 ۞.
  - Warsh 1442: ۩ removed at 84:21 and 96:20. It now has 11.
  - The sajdah line covers one more word at 84:21 in Ḥafṣ 1405, Dūrī 1429, Dūrī 1436
    and Sūsī 1437, and one more at 27:25 in Ḥafṣ 1405 and Dūrī 1429.
  - Ḥafṣ 1441, Shuʿbah 1443 and Dūrī 1443 agree with their prints and keep their signs.
- **New `provenance.signs`** in those files, and `sources/signs/` with every sign read.
  `layers.status` of `division`, `sajdah` and `sajdah_line` is now `print`.
- **The build checks every muṣḥaf against the record of its own print.**
- No word, word number, āyah, page or line changes. The files by riwāyah
  (`data/mushaf/`, `data/texts/`, `data/word-index.json`) do not change. Their
  descriptions now say that these signs are the package's.

## Python, Dart, Kotlin, PHP and Swift packages 1.0.0

They carry the same Ḥafṣ data as `@quran.ws/text` 1.0.0. Against 0.1.0 no word or sign
changes. Two line starts and the starts of juz 4 and 11 are corrected, and the starts of the
ḥizbs and their quarters are new, with `hizb`, `rubuAlHizb` and `thumn` in every library. Each
package now has the full `LICENSE`, with the Complex's terms, and `NOTICE.md`.

## JavaScript package 1.0.0

`@quran.ws/text` 1.0.0 carries the data of `v1.0.0`. The words of Ḥafṣ do not change from
0.1.1. Two line starts, the starts of juz 4 and 11 and
`checkForUpdate()` are the corrected ones listed below. The TypeScript declarations now have
`searchKey`, `matchFold`, `looseKey`, `searchVariants`, the `loose` option of `search()` and
`Span.loose`. The package now has the full `LICENSE`, with the Complex's terms, and `NOTICE.md`.

## 1.0.0 (2026-12-31)

### Format

- **The texts are on the CDN**, under `https://cdn.quran.ws/text/v1.0.0/`: the texts, the
  layers, the ready muṣḥafs and the fonts. `manifest.json` names every muṣḥaf with its
  riwāyah, publisher, year and what that year rests on, and gives the SHA-256 of every file.
- **A Ḥafṣ font shows the signs of the 1405H print.** New
  `data/print-fonts/Hafs1405Modified-v-0.1.ttf`: the Complex's Ḥafṣ font with five
  signs changed (imālah, ishmām, the three waqf dots, the ḥizb star, the sajdah
  sign). Every modified sign is taken from the printed muṣḥaf approved in
  1405H, published by the Complex. `print_font` of `hafs-kfgqpc-1405` names it. The text and the
  original font are unchanged. See `fonts/hafs-1405-modified/README.md`.
- **`Mushaf.checkForUpdate()` sees a rebuild (JavaScript).** It compared only the
  source package, so a corrected file from the same package was reported as
  current. It now compares the build dates first, answers for the ready muṣḥafs, and
  returns `localDataset` (#60). Two builds of one day still look the same.
- **Muṣḥafs have ids, and a riwāyah has one text.** New `data/texts/` (the words
  of each riwāyah), `data/layers/` (what one muṣḥaf prints around them) and
  `data/mushafs/` (both in one ready file, `quran-mushaf 1.1`), listed in
  `data/mushafs.json`. Nine muṣḥafs are ready: `hafs-kfgqpc-1405`,
  `hafs-kfgqpc-1441`, `shubah-kfgqpc-1443`, `warsh-kfgqpc-1442`, `qalun-kfgqpc-1443`,
  `duri-kfgqpc-1429`, `duri-kfgqpc-1436`, `duri-kfgqpc-1443`, `susi-kfgqpc-1437`.
  See `docs/format.md`, *Muṣḥafs by id*. Additive: every earlier file stays.
- **Shuʿbah 1443, Warsh 1442 and Qālūn 1443 were held against their page
  artwork.** Every page and line start agrees but four line starts, which follow
  the artwork, with no word changed: Qālūn 4:90 and 24:35, Shuʿbah 23:50 and 74:53.
- **Three Dūrī printings and Sūsī 1437 were read from their scans.** Pages,
  printed lines and āyah ends are each print's own (`sources/layouts/`), with no
  word changed. Dūrī 1429 has 521 pages and 6,218 āyāt, 1436 has 6,217, 1443 has
  6,218, and Sūsī 1437 has 6,217. The Dūrī package ends
  every āyah where the 1436 print does.
- **The lines of each riwāyah's file now come from the print its package
  follows.** The print is the one whose āyah ends and pages are all the
  package's: Ḥafṣ 1441, Shuʿbah 1443, Warsh 1442, Qālūn 1443, Dūrī 1436. This
  moves `line_starts` in `data/mushaf/` and the line in the nested, CSV and
  SQLite views: 573 line starts in Dūrī, 2 each in Ḥafṣ, Shuʿbah and Qālūn, none
  in Warsh. `layers.derived.line` names the print, and `line_disagreements` is
  empty in those files. Sūsī and Bazzī have no such print and keep their lines.
  No word, number, page or āyah changes.
- **`juz_starts` follows the printed muṣḥaf.** Eight values change: juz 4 and 11 in
  Ḥafṣ (3:93, 9:93), 20 and 22 in Qālūn (27:61, 33:35), and 11 and 26 in Dūrī and
  Sūsī (9:95, 46:1). The v2 CSV's values stay listed in
  `layers.derived.divisions.juz_differs_from_layout`. The juz, ḥizb and thumn
  starts of Dūrī 1429, 1436 and 1443 and Sūsī 1437 were held against the margin
  labels of each scan, and all agree.
- **The waqf signs of every muṣḥaf are those of its own print.** They were
  compared sign by sign with seven prints (`sources/waqf/`). The print differs
  from its package at 4 words in Dūrī 1429, 232 in Dūrī 1436, 375 in Dūrī 1443,
  445 in Sūsī 1437, 2 in Warsh 1442 and 2 in Qālūn 1443; Shuʿbah 1443 agrees
  everywhere. Only the files of those muṣḥafs carry the changes: `data/mushaf/`
  and `data/texts/` stay as the packages have them. No word or number changes.
- **Eight words have a sign on its right side.** The ۖ of Qālūn 20:134 moved from the
  word to `marks`, and the imālah dot of the words that open sūrahs 10–15 and 20 in
  Dūrī moved from `marks` to the word. See `docs/known-issues.md`, 8b.
- **The shared word numbers are frozen.** The build reads them from
  `registry/word-numbers.csv` and stops if a word would get another number.
- **The service serves a muṣḥaf by id.** `/download?mushaf=hafs-kfgqpc-1405` and
  `/mushafs`. An `edition=` link keeps
  its options and follows the text of its riwāyah, so the line, juz and word
  corrections above reach it.
- **The 1441H edition is published as layers too.** New
  `data/print/hafs-1441.json`: page starts, line starts and waqf signs, read from
  the Complex's vector artwork, with `data/reports/hafs-1441-differences.md`
  and, against the 1405H edition, `data/reports/hafs-1441-vs-1405.md` and
  `.csv`. See `docs/print-1441.md`. Additive: no existing key changes.
- **A printed edition can be published as layers without its words.** New
  `data/print/hafs-1405.json` (`quran-print-layers 1.0`,
  `schema/print-layers-1.0.json`): the page starts, line starts and waqf signs
  of the Madinah muṣḥaf approved in 1405H, read from two scans, as positions
  into the unchanged Ḥafṣ words. The evidence is `sources/prints/hafs-1405/`,
  the method and limits are in `docs/print-1405.md`, and the differences from
  the current Ḥafṣ are in `data/reports/hafs-1405-differences.md`. Additive: no
  existing key changes.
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
  the three**: no printed Bazzī muṣḥaf was available. `juz_starts` followed the
  v2 CSV until it was corrected (above); where the two differ, each file lists it
  under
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
