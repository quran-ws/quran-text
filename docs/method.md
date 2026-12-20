# Method

Four stages: parse each riwāyah into āyāt, cut āyāt into words, reduce each word
to comparable forms, then align the seven word streams into one word index.

## 0. Choosing the release

Six of the seven riwāyāt ship two releases: a 2026 `.docx` (v3.0) and a 2022
CSV/HTML package (v2). **Where two files of the same riwāyah disagree, the later
release is taken as a correction and is the text.** That assumption is scoped
strictly to a single riwāyah — nothing is inferred from one riwāyah about
another, and no difference *between* packages is treated as a mistake by either.

This matters most for word boundaries, because KFGQPC revises them on purpose.
The 2026 Ḥafṣ document separates `مَا لِيَ` at 27:20 and 36:22, where Ḥafṣ's own
2022 CSV joins it as the traditional `مَالِيَ`. Neither is an error; the second is
a deliberate change of convention, and the newer convention is the one published
here.

The earlier release is never merged into the text. It is loaded only as a
cross-check, and every difference between the two is counted and reported in
`data/reports/COMPARISON.md` under *Source integrity*.

The rule is asserted rather than assumed: `check_release_policy` fails the build
if a riwāyah's text is ever loaded from the older of its two packages. Loading
them the wrong way round would publish a superseded convention while passing
every structural check.

**Dūrī is the exception the rule cannot help.** Both its packages are from 2022,
so "later" does not discriminate, and its three dropped spaces are recorded as
boundary events rather than silently resolved from the other package.

## 1. Parsing

Each `.docx` is read through its XML (`word/document.xml`), walking `<w:t>`
elements rather than regexing the markup — attribute text inside `<w:pPr>`
otherwise leaks into the text, which is how the first attempt acquired a
paragraph of tab-stop definitions.

**Sūrah boundaries come from resets in the āyah numbering, not from headings.**
The v3.0 Qālūn document is missing the heading for Baqarah, and typed it at
the end of the previous paragraph instead. Heading-driven segmentation
therefore shifted every sūrah after Al-Fātiḥah by one, silently. Numbering
resets are intrinsic to the text and let the parser assert, at the end, that it
found 114 sūrahs of contiguous 1..N āyāt.

The basmalah printed above a sūrah without a number of its own is kept as āyah
`0` rather than discarded, because whether it counts as an āyah is a property of
the counting tradition rather than of the text.

## 2. Tokenising

A word is a whitespace-delimited run of letters and their marks. Everything else
is peeled off and kept:

- **āyah numbers** (`U+06DD` + digits, or the presentation-form ligatures
  `U+FC00 + n − 1` that the v2 CSVs use) become the word's `ayah` attribute;
- **waqf marks** (`ۖ ۗ ۘ ۙ ۚ ۛ`) trail a word with no space; they are recitation
  annotation, not rasm, so they move to a `waqf` field;
- the **۞** and **۩** signs become flags on the neighbouring word.

Nothing is dropped silently: a token with no consonantal content at all is
folded into its predecessor with a note.

## 3. Normalising

Five forms are derived from every word, each answering a different question.

| form | question | example |
|---|---|---|
| `rasm_uthmani` | how is it printed? | `ٱلرَّحۡمَٰنِ` |
| `folded` | what does it say, ignoring which codepoints the release used? | `الرَّحْمَٰنِ` |
| `pointed` | which letters, dots and all, as the word is *read*? | `الرحمان` |
| `rasm` | what is on the line in the codex? | `الرحمں` |
| `plain` | how would you type it plainly? | `الرّحمان` |

`pointed` and `rasm` part company over the dagger alif: the ā of `ٱلرَّحۡمَٰنِ` is
read, so `pointed` writes it, and it is not on the line, so `rasm` does not.

**`folded` exists because the packages spell the same qiraah differently.** It
neutralises three things:

- **release notation** — the 2022 files write the KFGQPC sukūn head `U+06E1` and
  reuse `U+0656/0657/065E` for open tanwīn; the 2026 files write `U+0652` and the
  dedicated `U+08F0–08F2`;
- **the attached-alef letters** `U+0870–U+0882`, one codepoint for what other
  releases write as an alef plus a vowel, decomposed back again. The mapping was
  not guessed: each codepoint was aligned against the other riwāyāt's spelling of
  the same word across the whole corpus, and every entry is the majority
  correspondence with ≥5,800 confirmations;
- **the editorial signs** — `U+08CC`, the *ṣaḥḥa*, occurs 9,950 times in the
  v3.0 Warsh document and in no other package. It was the single largest source
  of spurious differences in the corpus. It is published as a mark and kept out
  of every comparison form; the packages do not say what it means
  (`docs/known-issues.md` §5).

**`rasm` is the alignment key and the identity of a word.** It is the bare
ʿUthmānic skeleton: undotted, unvowelled, and without hamzah.

That is not a convenience. The codices were written that way, and a skeleton
that keeps what was added later is not a rasm:

- **hamzah** was devised by al-Khalīl in the 8th century, two centuries after the
  codices. It is dropped, and every carrier reduces to its seat — which is what
  makes `يَسۡتَهۡزِئُ` and `يَسْتَهْزِۓُ` one word, and `هَٰٓؤُلَآءِ` and `هَٰؤُلَآࢇ` one word.
- **the dots** came later still. One skeleton carries several qiraahs by design:
  `تَعۡمَلُونَ` and `يَعۡمَلُونَ` are `ٮعملوں` twice over. Letters merge only where
  their shapes merge, which depends on position — `ب ت ث ن ي` share one tooth
  medially but part company at the end of a word, where `ب ت ث` keep the bowl,
  `ن` takes its own curve and `ي` its own tail.
- **the dagger alif** is, by definition, an alef the scribe did *not* write on
  the line. It is the reader's cue for ḥadhf al-alif, and it is the mechanism by
  which one skeleton carries two qiraahs: `ملك` is what every codex has at 1:4,
  and it is written that way so as to be read both `مَٰلِكِ` and `مَلِكِ`. The same
  goes for `دفع` (`دِفَٰعُ`/`دَفۡعُ`), `الريح` (`ٱلرِّيَٰحَ`/`ٱلرِّيحَ`), `كلمٮ`
  (`كَلِمَٰتُ`/`كَلِمَتُ`) and `طٮرا` (`طَٰٓئِراً`/`طَيۡرًا`). Counting the dagger as a
  letter reports all of those as disagreements between codices that agree, and
  it is what the build used to do: 170 of the 232 rasm disagreements it reported
  were this and nothing else. The ā is not lost — it is read, so `pointed` keeps
  it, and 1:4 is a `dotting_variant`: one rasm, two qiraahs.

  A dagger riding on a final `ى` was also emitted as a *second* letter, so
  `عَلَىٰٓ` came out `علٮا` and 34:17 `يُجَٰزَىٰ` came out six letters long. 3,071
  word positions carried an inflated skeleton for this reason.

  `pointed` still counts the dagger, since it spells the qiraah, and there it
  needs the one rule that looks further than a character and its neighbour: `ٰٓ`
  is a madd *over* something, and what it is over decides. Over a hamzah
  (`إِسۡرَٰٓءِيلَ`), over a doubled letter (`تَتَّبِعَٰٓنِّ`, madd lāzim), or at the end
  of a word (`عَلَىٰٓ`), the dagger is a real ā. Over a plain undoubled letter
  there is no hamzah for the madd to be over, because the qiraah suppressed it —
  Warsh's `ࡰرَٰٓيْتَ` against Ḥafṣ's `أَرَءَيۡتَ` — so the dagger *is* the hamzah, and
  hamzah is not one of the qiraah's letters either.

An alef that *is* on the line stays, whichever hand wrote it, so a difference in
one is a difference in the rasm — 260 words. But **the bare rasm cannot settle
on its own which ā a codex put there**, because the two typesettings disagree
about that in both directions: the Warsh/Qālūn set prints `هَارُوتَ` where the
Kūfī set prints `هَٰرُوتَ`, and `مُبَٰرَك` where it prints `مُبَارَك`. A sixth form,
`rasm_plene`, spells every ā out and so makes the two hands comparable. The 198
words whose skeletons agree once it is applied get their own status,
`alif_variant`; the 62 that remain are `rasm_variant`.

That split is drawn by the corpus, not chosen. **All 198 plene/defective words
divide the seven riwāyāt along exactly one line — Warsh+Qālūn against the other
five — in both directions and without a single exception. The 62 divide them
fourteen different ways**: Bazzī alone seven times, Ḥafṣ+Shuʿbah alone six,
Qālūn alone five, Sūsī alone once. Ḥadhf and ithbāt al-alif genuinely do vary
between the codices of the amṣār — but a khilāf of the amṣār would sometimes put
Makkah with Madinah, and this one never does, 198 times out of 198. What
partitions by publisher is the publisher's hand. `validate.check_alif_splits`
asserts the one-partition fact so that a future package cannot quietly break the
ground the status stands on.

The bare `rasm` keeps the distinction all the same, because inside one muṣḥaf it
is that muṣḥaf's own ḥadhf and it is kept faithfully: Ḥafṣ writes قال plene 412
times and defective 4, سبحان defective 12 and plene once, and 175 of the 198
words show the identical split at every occurrence in the corpus. Each book is
consistent with itself. What no font can say is which of the two hands is the
codex's.

The 62 `rasm_variant` words are the received list, and the report tables them by
what the difference is. 56 are one skeleton with one letter more —
`ووصى`/`وأوصى` at 2:132, `ٮرٮد`/`ٮرٮدد` (يَرۡتَدَّ/يَرۡتَدِدۡ) at 5:54,
`ٮسٮهى`/`ٮسٮهٮه` (تَشۡتَهِي/تَشۡتَهِيهِ) at 43:71, `قال`/`قل` at 21:4 and 23:112,
`لله`/`الله` at 23:87. 6 are one letter exchanged for another:
`كلمت`/`كلمة` at 7:137, `ولا`/`فلا` at 91:15.

Telling those two apart needs one more fold. The rasm keeps the final letter
shapes, because the codices did — a nūn ending a word has its own curve, `ں`,
where medially it is a tooth, `ٮ` — so appending a hāʾ to `ٮسٮهى` moves the yāʾ
off the end of the word and changes its shape too, and a plain character diff
reads the added letter as a substitution as well. `normalize.unpositioned` folds
the final shapes back into their class for the comparison, and only for it.

`pointed` keeps the dots and is otherwise the same. The gap between the two is
itself a category of variation, and it gets its own status, `dotting_variant`.

The ṣilah waw and yeh `ۥ ۦ` are *not* folded to letters: they stand for a vowel
that is pronounced but never written, which is what lets Bazzī's `عَلَيۡهِمُۥ` align
with `عَلَيۡهِمۡ` as one word read two ways. The small high yeh `ۧ` is the opposite
case and *is* a letter — the second yāʾ of `ٱلنَّبِيِّۧنَ`, which Warsh prints on the
line as `ۑ`.

## 4. Aligning

The riwāyāt share a rasm that is identical 99.5 %+ of the time, so a progressive
alignment suffices. Ḥafṣ's words are the initial columns; each remaining riwāyah is
folded in with a `difflib` diff over rasm sequences, per sūrah.

Each diff opcode has one meaning:

- `equal` — the riwāyah joins the existing columns;
- `insert` — the riwāyah has a word the columns lack, so a new column is created
  (this is how Bazzī's `مِن` at 9:101 gets an ID that the others simply do not use);
- `delete` — the riwāyah has no word at that column;
- `replace` — the same slot, spelled differently.

`replace` blocks of unequal length are the interesting case, and are almost
always a **word-boundary disagreement** rather than a different qiraah. When
the letters on both sides agree, the block is re-segmented: a word one source
printed joined (`كَانُواْيَعۡمَلُونَ`) is split back apart at the right offset, with
marks staying on the letter they sit on. Without this, the next word is falsely
reported absent from that riwāyah.

When the letters do *not* agree, two things can be going on, and they are told
apart in this order:

1. **A declared written-joined word.** At 72:16 Ḥafṣ prints `وَأَلَّوِ` for
   `وَأَن لَّوِ`, and at 73:20 Dūrī prints `أَلَّن` for `أَن لَّن`: the nūn
   assimilates and is not written, so the rasm differs, but nothing is added
   or dropped. These places are declared in `sources/alignment/written-joined.json` — no
   rule can tell an unwritten nūn from a different word — and the one token is
   placed in the first column and recorded as *covering* the second
   (`Column.covers`). Both words keep their numbers; the muṣḥaf's
   `numbering.written_joined` says its one printed word covers both.
2. **A real difference of wording.** The block is paired by shared letters,
   order-preserving, with the shorter side fully paired. Left-to-right pairing
   used to put Warsh's `وَأَنْ` at 40:26 against Ḥafṣ's `أَوۡ` (one shared letter)
   when the `أَن` beside it shares all of them; now `وَأَنْ` takes the number of
   `أَن` and `أَوۡ` is the word Warsh does not read.

The result is one `Column` per canonical word, holding at most one token from
each riwāyah. Its position is the word's number.

## 4b. Decoding (tier 2 only)

The nine tier-2 riwāyāt do not arrive as text. Their documents (see
`docs/sources.md`, *Tier 2*) are set in symbol fonts, so a word in the PDF is a
sequence of glyph ids and the pipeline has to say, for every glyph, which
codepoints it stands for. Three rules govern how that table was made, and they
are what keep the method honest:

1. **Nothing in the table is guessed.** Each entry comes from aligning a glyph
   word of the document against the KFGQPC word at the same position — in the
   Qālūn, Shuʿbah and Warsh documents, which KFGQPC also publishes. Inside
   every āyah whose word count the two agree on, the n-th glyph word is paired
   with the n-th KFGQPC word; glyphs already known pin the letters they stand
   for, the letters left over go to the glyphs not yet known, and the combining
   marks left over in each letter unit go to its unknown mark glyphs. A mark
   that the target carries on a letter whose glyph has no mark glyph at all,
   in nine tenths of all that glyph's words, is drawn into the glyph (the
   لّا of إِلَّا, the ىٰ of فَسَوَّىٰهُنَّ) and becomes part of its reading; a
   ligature string may place marks on the glyph's letters but never add a
   letter. A reading already learned is re-opened wherever it fails to fit a
   word that has marks left unexplained, so two early words cannot lock in a
   wrong sign (a shadda once read as «ّٜ» stood in 2,900 words until this
   rule). Rounds repeat until nothing new is learned. The first round, with nothing known
   yet, is steered by the association between a glyph and the letters of the
   words it occurs in — a statement about the corpus, not about any glyph.
   Three refinements keep the three calibration hands from outvoting the page.
   *A sign two releases do not encode is read on the word of the one that
   does.* The Warsh release prints no waqf sign and the Qālūn release one sign
   for all of them; both write a plain alef for ٱ after a prefix. Counted
   together, the ۚ glyph "stood for nothing" in three words out of four, and
   the first table dropped every waqf sign of every document. So where the
   pooled votes read a mark glyph as nothing, or settle nothing, a single
   calibration file that pairs it with one reading in six tenths of its own
   words settles it; where files settle it differently the Shuʿbah file is
   followed, whose notation is the documents' own (the entry records its
   `witness`). *The waṣl sign is a glyph of its own.* The documents draw ٱ as an
   alef and a sign over it; the learner splits U+0671 the same way, the sign
   glyph is read wherever it is printed, and the decoder composes the pair.
   *A mark glyph drawn for a ligature knows its letters.* The «َِّ» over لله and
   the «َِ» over لِأَ are single glyphs; which of their signs sits on which
   letter is learned once per mark glyph, pooled over every ligature it is set
   on (`spread` in the table), not once per ligature.
2. **Evidence is counted per distinct word, not per occurrence.** A word
   printed three hundred times is one vote. This is what stopped frequent words
   from "confirming" a wrong alignment by repetition, and it is why every entry
   carries the number of distinct words that support it.
3. **A glyph the calibration riwāyāt never print is identified the same way,
   against the riwāyāt that do.** Abū Jaʿfar's ṣilah wāw, the imālah dot of
   Ḥamzah's readers and the like occur in the target documents only; each word
   containing one is paired with every KFGQPC word of the same rasm at its
   position in the sūrah, across all seven KFGQPC texts, and the residual is
   counted as above. Such entries are marked `method: "aligned-cross"`. This
   stage teaches only what is still unknown: a reading the calibration
   riwāyāt settled is not revised by the noisier cross-riwāyah votes (they
   once pared the ḍammatān glyph from a settled reading to an unsettled one).

4. **What alignment cannot settle is settled by shape, then by sight, and
   both are on the record.** A glyph still unknown after step 3 is compared,
   as a contour outline read from the embedded fonts, with every glyph the
   table knows; an identical outline on the same side of the line is the same
   sign and takes its reading (`method: "shape"`) — the same side, because the
   same stroke is a fatḥah above the line and a kasrah below it, and the same
   dot a tashīl over a letter and an imālah under one; the registry records
   where each design sits. A reading learned from fewer than twenty words also
   yields to a twin read from ten times as many: HQPB4 6 is the ۚ of HQPB4 22
   set higher, and seven āyah ends of the Qālūn release had taught it ۖ. What remains — some hundred and twenty glyphs, most
   with a few dozen occurrences — was read by the model from rendered crops
   of the documents with the glyph boxed, and recorded in
   `sources/islamweb/decoder/inspected.json` with the reader, the page and the
   word (`method: "inspected"`). These readings are applied before the first
   round as well as after the last: a sign the stream counts as a letter (the
   bold imālah dot, the ṣilah wāw) otherwise takes the letter beside it in the
   first alignment, and that letter's glyph is then "read" as nothing in its
   company. Eight of those glyphs stand for nothing — a space, an ornament, a
   kashida, a mark that is part of its letter — and
   `docs/known-issues.md` §18 lists them. No human read any glyph.

5. **A glyph is a design, not a name.** The files were set with more than one
   release of each HQPB font, and in a few ids the releases draw different
   signs. The extractor compares every glyph with the outline in the embedded
   font and gives a design that differs from the one first registered for its
   id a name of its own (`HQPB5~1`), so that the table never has to read one
   id as two things; the registry is `sources/islamweb/decoder/glyph-variants.json`.
   Two designs that differ by no more than one step of the comparison grid
   are the same sign set with other metrics, and a variant read from fewer
   than three words defers to the reading of such a twin.

What the decoder then does is a lookup and nothing more (`qurantext/hqpb.py`):
letters from the base glyphs, marks from the mark glyphs on each letter in the
order the KFGQPC texts use, ligature glyphs (لله, لا, لأ) from their learned
strings or, failing one, with each mark on the letter it is printed over (the
stream records where on the glyph a mark sits), a letter set as two glyphs
(a tooth and a coloured tail) from its recorded pair, NFC at the end with the
alef-madda kept decomposed as the releases write it. A waqf sign is the
word's, not a letter's: it is set aside before a letter's marks are looked up
and written at the end of the word, whichever letter the typist set it over;
over a word's first letter it stands in the gap and closes the word before.
A yāʾ that carries a dagger alef is written ى, as the Ḥafṣ, Shuʿbah, Sūsī and
Bazzī releases write it everywhere (the Warsh, Qālūn and Dūrī releases write
ي inside a word).

**One inference follows the lookup, and it is declared.** The documents'
dotless final yāʾ is one glyph for two letters: ى in عَلَى, ي in تَجۡرِي.
Nothing in the glyph tells them apart; the KFGQPC releases do, word by word.
So every word that the seven tier-1 texts spell with one and the same
pattern of ى/ي letters is written that way in the decoded text. The word is
looked up twice: first as it is vocalised, without the signs the hands differ
on (so that إِلَى and إِلَيَّ, one rasm, are two entries), then by its rasm
alone, for a word whose vowels no tier-1 riwāyah reads. A word they spell two
ways under both keys keeps the table's reading. The lexicon is built from the
tier-1 texts at build time, never from a document; the number of words it
changed is `layers.derived.text.yeh_resolved` in every tier-2 file. The
calibration figures are measured with the same lexicon built *without* the
riwāyah being scored, so the figure is what a reader of a tier-2 file gets. A glyph with no entry
becomes U+FFFD and is counted; the build refuses to publish a file with any
(`check_decoder`), as it refuses a decoded word longer than any word a
package prints — the sign of a line the extractor failed to split.

**Notation.** The KFGQPC texts the table was learned from spell the same
things differently between releases — the waṣl alef as U+0671 or as the
Arabic Extended-B attached alefs, the sukūn as U+0652 or U+06E1 — so they were
folded to one notation before learning: U+0671 for the waṣl alef, U+0652
sukūn, the Unicode 9 open tanwīn, U+064A for the dotless final yāʾ, hamza
seats kept. Two signs the fold makes one are told apart again afterwards,
from what the documents draw. The sukūn and the ring over a silent letter are
two glyphs; each entry of the table that writes one is asked, through every
word of every document that decodes to a word of the Ḥafṣ or Shuʿbah release,
which of the two that release has there, and the decoded text writes U+06E1
and U+0652 as those releases do. The dot under a letter is drawn filled or as
a ring; the outline says which, and the text writes U+065C or U+06EA.
`layers.derived.text.notation` states the notation in every tier-2 file and
the table file carries the full list.

**A second inference, also declared.** The documents place a vowel by eye. Its
glyph is typed after one letter and may be drawn over the next, so that read in
typing order one letter has two vowels and its neighbour none. Where the glyph
sits off its letter's edge, over a bare letter before it, it is that letter's.
Otherwise each of the two vowels is tried on each bare neighbour, and the word
is changed only when exactly one of those spellings is a word of the tier-1
texts; a vowel that the next letter carries too is the next letter's, typed
twice. The words changed are listed in `layers.derived.text.vowels_moved`.

**Structure.** Āyah ends are the document's medallions, recognised by glyph
id, and numbered by position within the sūrah; the medallion's printed number
is compared and every disagreement listed (typists' slips, such as ٢٠ printed
for 5:30 in the Qālūn file). Sūrahs begin at the printed header, or — the 2017
files print none — at the basmalah ligature, or where the printed numbers
restart at 1, 2, 3 (al-Tawbah). Lines are read, not reconstructed: each line
is one typeset line of the document. Colours are carried per glyph and
published per word (`colors`, `color_types`).

**Measured, not asserted.** `sources/islamweb/decoder/calibration.json` holds,
for each calibration riwāyah, three figures: the share of words whose rasm
agrees with the KFGQPC text word for word, the share that agree exactly, sign
for sign, and the share that agree once the *declared differences of hand*
are applied to both texts. Those differences are listed in the same file
(`conventions`), each with what the document prints and what the release
writes — the waqf signs, the waṣl alef after a prefix, the shaddah on the lām
of ٱلَّذِي, the sukūn and shaddah of idghām, the sajdah line, and a few more —
and the record counts the words each accounts for. They are differences
between two editions, seen in the glyphs, not corrections: no release was
made from these documents. Every word still different after them is listed by
sūrah and word (`residual`), so the figure can be checked against the page.
For every file the record also lists the glyphs the table reads as nothing,
with how often each is drawn (`glyphs_read_as_nothing`): a sign left out of
the text shows up there and nowhere else, which is how the dropped waqf signs
went unnoticed. And for each target it gives the number of glyph occurrences
the table did not know. Every tier-2 file repeats the calibration figures in
`provenance.decoder`.

## Identifiers

- **`number`** — the shared number, a running integer over the whole corpus,
  `1 … 77434`, counting the finest division any muṣḥaf prints; the same key in
  the word index, the muṣḥaf views and SQLite. The scheme is specified
  in `docs/format.md`, *Numbering*.
- **`index`** — the word's 1-based position within its sūrah.
- **`key`** — `sūrah:pointed#occurrence`, e.g. `1:مالك#1`. This is rebuild-stable
  and does not shift if a future release adds or removes a word earlier in the
  sūrah, so it is the safer join key for long-lived references. It is built from
  the *pointed* skeleton rather than the bare rasm because `1:مالك#1` is legible
  where `1:مالك#1`'s undotted counterpart would not be, and one canonical
  spelling makes it just as stable.

## 5. Fawāṣil

The āyah boundaries are a layer *over* the word index: each muṣḥaf file's
`ayah_starts`, and `data/counting.json` keyed by counting system. **The count
belongs to the edition, not the riwāyah.** Each edition's system is derived by
comparing its own āyah ends to the six systems' boundaries, taken from
[qiraat-ayah-map](https://github.com/quranpedia/qiraat-ayah-map) (vendored
under `sources/counting/`, anchors resolved to shared numbers); the points where a
system's own authorities disagree are this repository's overlay
`sources/counting/khilaf.json`, cited from al-Dānī. Dūrī and Sūsī are both First
Madani and part company at exactly one such point, 67:9, where Dūrī follows
Abū Jaʿfar and Sūsī follows Shayba — the whole of the 6217/6218 difference.
See `docs/format.md`, *Counting*.

## Verification

`python3 pipeline/build.py` runs three families of check and prints what it finds.

1. **Structural** — numbers contiguous, `key` unique, `index` contiguous per sūrah.
2. **Round-trip** — for each riwāyah, the concatenated rasm of every form in the
   index must equal the concatenated rasm of tokenising that riwāyah's source
   directly. Comparing letters rather than word counts makes the check
   indifferent to re-segmentation while still catching a genuinely lost or
   duplicated word. This passes for all seven.
3. **Release policy** — the text of each riwāyah must come from its latest
   package, since that is the only correction this pipeline assumes.
4. **Numbering** — over the seven published files: the runs and `missing` tile
   `1 … total` exactly, the sum invariant holds, `total` agrees, every
   `written_joined` run is length ≥ 2, and no number is read by nobody.
5. **Positions** — every `*_starts` layer is strictly increasing inside
   `words`, `ayah_starts` has `counting.ayah_count` entries, and the sūrah
   header's `first_ayah` is the prefix sum of its `ayahs`.
6. **Counting** — every `unexplained` point in a `counting` block is an
   acknowledged entry in `sources/counting/open-findings.json`, and every entry
   there still occurs.
7. **Schema** — the field set of every file matches `schema/mushaf-1.1.json`.
8. **Tier 2** — no tier-2 riwāyah duplicates a tier-1 one (`check_tier_precedence`);
   no tier-2 file contains a glyph the table does not know (`check_decoder`);
   a word the document colours as differing from Ḥafṣ does differ from Ḥafṣ
   (`check_colors`). The round trip of `check_printed_text` runs for tier 2
   against a fresh decoding of the stream.

There is deliberately **no** check of āyah totals *per riwāyah*. An earlier
version had one, and it was measuring an assumption: the riwāyah does not
determine the count. What is checked instead is that each edition's division
matches a counting system once the documented khilāf is set aside — see
`docs/known-issues.md`.

Plus 76 unit tests over the normalisation, splitting and alignment primitives,
the numbering block, the generated stamp, and the committed `data/` files.

## Reproducibility

The build reads only what is committed, so a fresh clone must reproduce `data/`
exactly. That is checkable: build, take `find data -type f | sort | xargs shasum
-a 256`, build again, and the two lists must be identical.

Holding it true means the build may take nothing from the machine it runs on.
Two things used to. gzip wrote the current time into the header of each of the
nine `.gz` files; the timestamp is now zeroed at every write site. And nine
sites stamped `date.today()` into `generated`, so every checksum in
`manifest.json` churned overnight even when not a byte of the data had moved;
the date now comes from `pipeline/qurantext/stamp.py`, which declares it as a
committed constant and honours `SOURCE_DATE_EPOCH` when a release pipeline sets
one. Nothing else varies: the manifest walks `data/` in sorted order and records
paths relative to the repository root, and no output depends on the working
directory, the locale or the clock.
