# Known issues: what the sources contain

Two kinds: things **the KFGQPC packages do** that the pipeline has to handle,
and mistakes made **in building this** that are worth recording because they
were not obvious.

## A standing rule about the sources

**The KFGQPC packages are the authority. Nothing in them is called an error
here.**

Where a package differs from another package, from an earlier printing of
itself, or from what a counting tradition would lead you to expect, that is
recorded as a difference and left alone. It is not corrected, and it is not
labelled a defect. The publisher makes editorial choices — among fawāṣil that
are مختلف فيها, among orthographic conventions, between its own releases — and
does not always document them. An apparent mistake is far more often a choice
whose reasoning has not been published.

This rule was learned the hard way; entry 1 below is the correction that
prompted it, and it had been wired into the build as a check that failed on
every run.

---

## What the sources contain

### 1. ~~Sūsī v3.0 splits Mulk 67:9 into two āyāt~~ — not a defect

**This entry was wrong and is kept as a correction.** It claimed Mulk has 30
āyāt "in every counting tradition" and reported Sūsī's 31 as an error. Both
halves are false, and the second was refutable from this repository's own
output:

| | āyāt in sūrah 67 |
|---|---|
| Ḥafṣ, Shuʿbah, Dūrī | 30 |
| **Warsh, Qālūn, Sūsī, Bazzī** | **31** |

Four of the seven packages count 67:9. Sūsī is counted here as its **2026**
release has it; its 2022 release does not count the position, and that change is
taken up at the end of this entry. Al-Dānī records this exact position —
«قد جاءنا نذير» — as **مختلف فيها**: *عدها المدني الأخير والمكي ولم يعدها
الباقون، وعدها شيبة ولم يعدها أبو جعفر*. The Madanī (Warsh, Qālūn) and Makkī
(Bazzī) packages counting it is precisely what that says should happen.

**The riwāyah does not determine the count.** KFGQPC's own printings of the
Dūrī muṣḥaf settle it — all three state they follow **المدني الأول**, and all
three disagree:

| printing | āyāt |
|---|---|
| 1429 AH | 6,218 |
| 1436 AH | 6,217 |
| 1443 AH | 6,214 |

The 1429 colophon states 6,214 *«مَا عَدَا الآيَاتِ المُخْتَلَفَ فِيهَا بَيْنَ أَبِي
جَعْفَرٍ وَشَيْبَةَ»* without saying where those positions are or how many; there
are four, which is how that printing reaches 6,218. None of the three explains
the editorial choices behind its division.

*(Evidence assembled by @quranpedia in
[qiraat-ayah-map#10](https://github.com/quranpedia/qiraat-ayah-map/pull/10),
which also found the riwāyah→system mapping wrong in the other direction: the
Dūrī muṣḥaf measures onto First Madani in 113 of 114 sūrahs, not Baṣrī.)*

**What changed here as a result.** The build no longer asserts a total per
tradition. `COUNTING_TOTALS = {"kufi": 6236, "madani": 6214, "basri": 6217}` is
gone: it measured an assumption rather than the data, and produced a false
positive on every run.

**And then changed again.** The `counting` string that survived as a "display
label" was itself wrong for two of the seven: Dūrī and Sūsī were labelled
`basri`, and Baṣrī is 6,204 — no printed Abū ʿAmr muṣḥaf follows it. Comparing
each edition's āyah ends against the six systems' boundaries from
[qiraat-ayah-map](https://github.com/quranpedia/qiraat-ayah-map) puts both on
**First Madani** at distance zero once al-Dānī's six Abū Jaʿfar/Shayba points
are set aside, differing from each other only at 67:9. So `mushaf.counting` is
now a block that names the *derived* system and what the edition does at every
point of khilāf inside it (`docs/format.md`, *Counting*), and
`data/counting.json` is keyed by system with the editions under each.

**The 6,218 belongs to Sūsī, not to Dūrī.** This entry previously recorded a
one-āyah gap it could not close: a forum write-up gives the digital Dūrī muṣḥaf
**6,218** āyāt, and parsing `UthmanicDouri V20.docx` here yields **6,217**. The
gap was read as either a different package or a parse defect. It is neither —
the figure was attached to the wrong riwāyah.

Dūrī has no v3.0 release, so both of its packages date from 2022, and they
agree: `DouriData_v2-0.csv` has **6,217 rows** and the document parses to
**6,217**, with **no difference in any of the 114 sūrahs**. Nothing in the Dūrī
release carries 6,218.

Sūsī does, and only since 2026:

| Sūsī release | sūrah 67 | total |
|---|---|---|
| `SousiData_v2-0.csv` (2022) | 30 | 6,217 |
| `UthmanicSousi-v-3.0.docx` (2026) | **31** | **6,218** |

Those two differ in exactly one sūrah, and it is sūrah 67 — the 67:9 split this
entry is about. **KFGQPC moved the Sūsī division at 67:9 between its 2022 and
its 2026 release**, which is the same kind of change between printings that §3
records for `مَا لِيَ`, and it is what puts a 6,218 in the packages for a
narrator of Abū ʿAmr. Per the standing rule it is a difference, not a defect.

What is settled is where 6,218 is attested in `sources/`: in Sūsī's 2026 release
and nowhere else. What the forum write-up was itself describing is not settled,
and no figure has been adjusted on either side to make them agree.

### 1b. ~~Bazzī counts 78:40 ﴿قريبًا﴾, and no source yet says the Makkī count does~~ — cited

**This is now closed.** The entry recorded that the Bazzī edition counts an āyah
end after ﴿قريبًا﴾ at 78:40 and totals 6,220 where the classical Makkī total is
6,219, that upstream gave the point to Baṣrī alone, and that no source was known
to place it inside the Makkī count. One does.

**al-Dānī, *al-Bayān*, sūrah 78 (Naba)** puts it in Baṣrī and nowhere else:

> وهي إحدى وأربعون آية في البصري، وأربعون في عدد الباقين.
> اختلافها آية: ﴿عذابًا قريبًا﴾ [٤٠] **عدها البصري ولم يعدها الباقون**.

On its own that leaves the edition unexplained — «الباقون» includes the Makkī.

**al-Qāḍī, *al-Farāʾid al-Ḥisān*, at the same word, records khilāf *within* the
Makkī count:**

> قَرِيبًا الْبَصْرِى **وَخُلْفٌ مَكِّهِمْ**
> … عده البصري **والمكي يُخْلَف عنه** وتركه الباقون

So the edition is not anomalous and is not borrowing from Baṣrī. It is a Makkī
muṣḥaf resolving a documented Makkī khilāf in favour of counting — the same
shape as §1, where Warsh, Qālūn and Bazzī count a position al-Dānī marks
مختلف فيها. Its own numbers say the same thing: measured against the six
systems, Bazzī is **1** āyah end from Makkī and **106** from Baṣrī.

| system | āyah ends that differ from Bazzī |
|---|---|
| **Makkī** | **1** |
| Madanī First | 39 |
| Madanī Last | 48 |
| **Baṣrī** | **106** |

**What changed here.** The point moved from `open-findings.json` to
`khilaf.json`, which is what that file says should happen once a source is
cited, and it now appears under `counting.khilaf` in `data/mushaf/bazzi.json`
rather than `counting.unexplained`. **No edition has an unexplained āyah end
any more.**

*al-Farāʾid al-Ḥisān attests the khilāf without naming who holds each side, so
the entry carries an empty `authorities` map and the emitted point says
`"authorities_named": false`. `follows` and `against` stay present and empty:
the shape does not vary, and the flag says why they are empty rather than
letting an absent attribution read as an absent disagreement.*

### 2. Qālūn v3.0 carries the Baqarah heading inside the previous paragraph

`UthmanicQaloun-v-3.0.docx` has 113 sūrah headings in their own paragraphs
instead of 114. The text `سُورَةُ البَقَرَةِ` sits at the **end of the Al-Fātiḥah
paragraph**, after āyah 7's number. This is a fact about the document's
paragraph structure, not about its text — every word of scripture is present
and in order.

Two consequences for anything that parses the file, both handled here:

- heading-driven sūrah segmentation shifts every sūrah after Al-Fātiḥah by one.
  Segmenting on āyah-numbering resets instead removes the dependency entirely,
  and is the more robust rule regardless.
- the stranded heading was landing as two words at the head of Baqarah 2:1.
  Text after the final āyah mark of a paragraph is now stripped when it matches
  the heading pattern. That anchor is deliberately narrow: sūrah 24 opens with
  `سُورَةٌ أَنزَلۡنَٰهَا`, which *is* scripture, and a looser rule would eat it.

### 3. Word boundaries differ between packages

Six word pairs are printed joined in one package and separated in another. The
pipeline re-segments them so the index keeps one column per word, records
`boundary: {"<riwayah>": "joined_in_source"}`, and **does not judge which
spacing is correct**. Left alone, each join would falsely report the following
word absent from that riwāyah.

Three are cases where a riwāyah's two releases disagree with each other:

| āyah | `UthmanicDouri V20.docx` | Dūrī's own 2022 CSV |
|---|---|---|
| 4:90 | `مَارُدُّوٓاْ` | `مَا رُدُّوٓاْ` |
| 10:26 | `قَتَرٞوَلَا` | `قَتَرٞ وَلَا` |
| 11:77 | `كَانُواْيَعۡمَلُونَ` | `كَانُواْ يَعۡمَلُونَ` |

Three are cases where packages differ from each other:

- Bazzī `لَأُاْقۡسِمُ` (75:1) — Ibn Kathīr's qiraah, written as one word;
- Bazzī and Dūrī `مَالِيَ` / `وَمَالِيَ` (27:20, 36:22) — the traditional muṣḥaf
  spelling. The 2026 Ḥafṣ document moved the other way and separated
  `مَا لِيَ`, where Ḥafṣ's own 2022 CSV joins it: a change of convention
  between releases.

`data/reports/resegmentation.csv` carries a `riwayahs_agree` column saying whether the riwāyāt
read the run identically once re-segmented. That is a statement about agreement,
not about correctness.

### 4. The kashida is not typography here, and nothing is stripped any more

The build used to delete three classes of character on the reading that none of
them is text: the kashida `U+0640`, the invisible controls, and the editorial
signs of §5. Two of those readings were wrong, and the third was not ours to
make. **A character the release prints is now published**, either inside
`words[i]` or in `marks`; the only edit left is that a no-break space is folded
to a plain space, because a word-separated format cannot keep it.

The kashida is the instructive one. In the v3.0 documents it is almost always a
**seat**: of Ḥafṣ's 536, 535 are followed by a combining mark — 495 by a hamzah
`U+0654`, 38 by a small high yeh, one by a kasrah — and the same holds in the
other six, where Warsh and Sūsī additionally seat 144 and 136 dagger alifs on
one. Where a hamzah has no letter of its own, that is how KFGQPC writes it.

Deleting the seat did three things, and all three were happening:

1. **It made a stacked mark's owner unrecoverable.** `يَطَـُٔونَ` (9:120) is
   ṭāʾ + fatḥah, then the seat carrying the hamzah, then the ḍammah that
   belongs to the hamzah. Without the seat the sequence is ṭāʾ + fatḥah +
   ḍammah + hamzah, and nothing says the fatḥah is the ṭāʾ's; the reverse
   assignment is just as well-formed and is read differently. Six words in
   Ḥafṣ turned on this — 9:120, 23:108, 30:10, 33:27, 48:25, 53:31 — and the
   other 449 of the 455 unborne hamzahs resolve from the order alone, because
   their two marks fall on opposite sides of the line.
2. **It let NFC compose a letter the release never wrote.** With the seat gone,
   the yāʾ of `سَيِّـَٔاتِ` and its now-adjacent hamzah normalised into `ئ`, and
   the published word became `سَئَِّاتِ` — a spelling no muṣḥaf prints. 40 words
   in the index had a plain form built from it.
3. **It changed what the font draws**, since the hamzah then attaches to the
   preceding letter rather than standing on its own stroke.

The handful that carry nothing are printed inside a word too — `لِّـجِبۡرِيلَ`
(2:97), `إِبۡرَٰهِـيمَ`, `يُّحۡـۑِيَ` — so they stay as well. The kashida is ink,
not a letter: `rasm` and `pointed` are unchanged in all 77,434 words, the
alignment and the 277 published differences are unchanged, and the search fold
drops it, so a query typed without one still matches.

The invisible controls are kept on the same principle: 14 right-to-left marks
`U+200F` in Warsh, and one zero-width joiner `U+200D` each in Dūrī and Sūsī.
Both joiners are in the same word, 17:7 `لِيَسُ‍ُٔواْ`, at the place where Ḥafṣ,
Warsh, Qālūn and Bazzī write a kashida. A consumer comparing strings should
fold the controls out; `docs/SEARCH-FOLD.md` already does.

One dotless beh `U+066E` in Bazzī and one small low seen `U+06E3` in Ḥafṣ v3.0
occur exactly once each; both are published and neither affects the rasm.

**What stops this recurring.** `validate.check_nothing_dropped` compares every
codepoint in each release against the codepoints in that muṣḥaf's published
`words` and `marks`. Anything present in the package and absent from both fails
the build unless it is in `DECLARED_ABSENT` — the āyah mark, its digits, and
the space. The old round-trip check could not see any of this, because both
sides of its comparison had been through the same stripping.

### 5. `U+08CC` — a sign only Warsh prints, published as a mark

`ARABIC SMALL HIGH WORD SAH` — the *ṣaḥḥa* in this repository's names —
occurs **9,950 times** in the v3.0 Warsh document and in no other package;
`ARABIC RAISED ROUND DOT` `U+0888` occurs 91 times there, 91 in Qālūn and 138
in Sūsī. Until the ṣaḥḥa was classified it was the single largest source of
spurious differences in the corpus, larger than every genuine variant combined.
It was therefore stripped. That was the right answer to the wrong question: the
problem was that it reached the **alignment key**, and the fix belongs there.
The ṣaḥḥa is word-final in all but four places, so it is now peeled off like a
waqf mark and published in `marks` as the kind **`sah`** — 9,946 of them in
Warsh, the other four sitting on basmalah words no edition publishes. No
comparison form sees it: `rasm`, `pointed`, `plain` and the folded form all
drop it, which is what keeps the spurious differences away.

`U+0888` is never word-final in these releases, so it stays inside `words[i]`
where the release writes it. The kind `raised_dot` exists for the day a release
prints one at the end of a word.

Nothing in the packages says what either sign means, so this project does not
say either. "ṣaḥḥa", "editorial" (the field `editorial`, the constant
`chars.EDITORIAL`) and "raised dot" are names for the codepoints, not claims
about their function.

Peeling the ṣaḥḥa put it in the wrong place at first. Warsh writes it *before*
۩ at all 13 of its sajdah words — `يَسْجُدُونَ࣌۩` — but `marks` was collected
one kind at a time, ۩ before the editorial signs, so re-attaching the marks as
every file says to gave `يَسْجُدُونَ۩࣌`: a token the release never prints. No
check saw it, because every sign was still present and the rasm was untouched.
The tokeniser now records the signs that trail a word in the order the release
wrote them, and `marks` follows that order. `check_printed_text` re-attaches
every file's marks by its own stated rule and compares the result with the
package — reread from the package, not from the loader — character by
character, which is what would have caught this.

### 5b. `U+06E4` is not a maddah — it is the sajdah line

`ARABIC SMALL HIGH MADDA` is the codepoint the releases use for خط السجدة, the
horizontal line drawn over the words that make the sajdah due. Nothing in the
codepoint says so; the corpus does. In Ḥafṣ it occurs **26 times and nowhere
else**, is the last character of its word in all 26, and the 26 words are the
sajdah phrases of all 15 sajdah places — ﴾يَسۡجُدُونَ﴿, ﴾خَرُّواْ سُجَّدࣰا﴿,
﴾وَلِلَّهِ يَسۡجُدُ﴿ — and nothing else. Shuʿbah, Bazzī, Dūrī and Sūsī carry the same
26; Warsh and Qālūn, whose typesetting draws no such line, carry none. A maddah
would not distribute that way, and would not sit after a final nūn that already
carries its fatḥah.

It was published inside the word until it was classified, where it read as a
maddah those 26 words do not have. It is now peeled off like a waqf mark and
published as the mark kind `sajdah_line` (`docs/format.md`, *Marks*). Where a
word carries both it and ۩ — 7:206 and 84:21 — the release writes the line
inside the sign, and the marks are emitted in that order so that re-attaching
them reproduces the printed token.

---

### 5c. The releases do not agree with themselves about composing ئ

`ئ` has two spellings in Unicode — the single codepoint `U+0626`, and `U+064A`
followed by `U+0654` — and they are canonically equivalent. The v3.0 packages
use both:

| release | composed `U+0626` | decomposed `ي` + `U+0654` |
|---|---|---|
| Ḥafṣ | 908 | **1** — 35:43 ﴾ٱلسَّيِّئُ﴿ |
| Shuʿbah | 911 | **1** — 33:51 ﴾تُرۡجِئُ﴿ |
| Dūrī | 873 | **22** |
| Sūsī | 760 | **22** |
| Warsh, Qālūn, Bazzī | 835 / 901 / 902 | none |

The Ḥafṣ case is a change between releases, not a constant of the text: the
2022 v2 CSV writes 35:43 composed, and the 2026 v3.0 document writes it
decomposed. Dūrī and Sūsī decompose 22 words each, which is a convention rather
than a slip.

Recorded, not corrected. This is what `normalization: {"applied": "none"}` means
in practice — the file holds what the package holds, including where the package
is inconsistent with itself. It was invisible while the build applied NFC, which
composed all 909 of Ḥafṣ's into one spelling and made the published text differ
from the release without saying so.

**Nothing downstream should read the difference as textual.** The two spellings
are one word: `fold_notation` normalises before comparing, so the cross-release
report does not see it; `rasm`, `pointed` and `plain` are identical either way;
and the search fold strips the hamzah. A consumer analysing letters — a tajwīd
annotator deciding whether a yāʾ before a hamzah is a madd letter, say — should
**normalise to NFC first**, exactly as every muṣḥaf file's `normalization` block
says, or 35:43 will read as a yāʾ standing before a hamzah when it is a seat.

---

### 6. Printed lines are not encoded in any release, and were reconstructed wrong

The `.docx` releases mark their **page** turns explicitly — 603
`<w:br w:type="page"/>` elements, giving 604 pages — so a word's page is read
from the file. Its **line** is not there. What the document has is line breaks,
paragraph boundaries and headings, from which the printed line is inferred.

For a long time that inference sat at about **98%**, and this entry recorded the
2% as something the documents could not express. It was a defect here:

| edition | before | after |
|---|---|---|
| **Ḥafṣ** | 6,131 / 6,236 | **6,236 / 6,236** |
| **Shuʿbah** | 6,131 / 6,236 | **6,236 / 6,236** |
| Warsh | 6,106 / 6,214 | 6,210 / 6,214 |
| Qālūn | 6,102 / 6,214 | 6,210 / 6,214 |
| Dūrī | 6,108 / 6,217 | 6,212 / 6,217 |
| Sūsī | 6,089 / 6,217 | 6,193 / 6,217 |

**What was wrong.** A sūrah heading was charged **two** lines: once by the rule
that every paragraph begins a new line, and once again by a `HEADING_LINES = 1`
added on top. The double count stayed invisible because these releases put the
page break *inside* the heading paragraph, so the break's "first paragraph on
this page" flag suppressed the *next* paragraph's increment — two errors
cancelling. That cancellation only covers a page's **first** heading. Every
heading after the first on the same page pushed the rest of that page down one
line, which is exactly why only multi-sūrah pages ever disagreed: 85 pages with
one sūrah start were all correct, and all 12 pages with two or three were not.

**How it was found.** By reading a printed page against the CSV rather than
reasoning about the document. Page 587 sets سُورَةُ الانفِطَارِ, its basmalah,
nine lines of text, سُورَةُ المُطَفِّفِينَ, its basmalah, and two more lines —
**15 rows, with the heading and the basmalah each taking a ruled line of their
own**. The CSV agrees exactly (82:1 on line 3, 83:1 on line 14, and no line
anywhere in the file above 15); the reconstruction said 15 and 16, and a 16th
line on a fifteen-line page is impossible.

An earlier attempt had rejected the right answer for the wrong reason: treating
a heading at the top of a page as sitting in an ornamental band "fixed the 105
and broke 1,001". It broke them because page-top headings were the one case
already coming out right.

**`first` now means "nothing has been printed on this page yet"** and is cleared
when a glyph is placed rather than when a paragraph opens, and `HEADING_LINES`
is `0`.

**What is left is not reconstruction error.** Ḥafṣ and Shuʿbah are exact. The
rest divide into two kinds:

- **five to seven āyāt per edition** that begin on the last ruled line of a page
  and run onto the next. The reconstruction records where the āyah *begins*; the
  CSV records where it *continues*. The packages' own read.me notes they mark
  two-page āyāt with a `–` in the `page` column. Bookkeeping, not typesetting.
- **seventeen more in Sūsī, all inside sūrah 67.** Its 2026 document counts 67:9
  and its 2022 CSV does not (§1), so from that point the two number the sūrah's
  āyāt differently and the comparison is misaligned rather than wrong.

**The editions check each other.** Mapped through the shared numbering, `pg` is
identical for all 77,432 words in all seven editions, and `ln` splits into two
layout families, identical within each:

| family | editions | same line as each other |
|---|---|---|
| A | Ḥafṣ, Shuʿbah, Dūrī, Sūsī, Bazzī | 100.00% |
| B | Warsh, Qālūn | 100.00% |

Across the two families it is 96.66% — Warsh and Qālūn distribute words over the
lines of a page differently, on the same pages.

`ln` is still declared under `layers.derived` and still scored against the
release that states it, and `line_disagreements` still lists every āyah that
differs. **Bazzī has no v2 release to score against, but it is not therefore
unknown**: its lines are identical, word for word, to Ḥafṣ's, which are now
exact. Its file still says `"validated": false`, which understates what the
other six establish about it.

Per the standing rule, nothing here is a defect in the packages. The releases
were not made to answer this question; the defect was in reading them.

### 7. ۞ marks two different divisions, and the releases carry no marginal apparatus at all

| release | ۞ | division marked | markable | not printed |
|---|---|---|---|---|
| Ḥafṣ, Shuʿbah, Bazzī | 199 | 240 rubu_al_hizbs | 239 | 40 |
| Dūrī, Sūsī | 433 | 480 thumns | 479 | 46 |
| Warsh | 435 | 480 thumns | 479 | 44 |
| Qālūn | 437 | 480 thumns | 479 | 42 |

This entry used to say only that "the conventional division is 240 rubu_al_hizbs, and no
release prints that many", and left it unreconciled. Every part of that needed
work.

**There are two conventions, not four.** Ḥafṣ, Shuʿbah and Bazzī mark the 240
**rubu_al_hizbs** — and at the same 199 words, identically. The other four mark the 480
**thumns** (60 ḥizb × 8), at exactly double the density: median gap 164–166
words against 334.

**One division is never markable.** The Qurʾān opens at 1:1, the start of the
first rubu_al_hizb, ḥizb and juz, and no release prints a ۞ there. So the markable
positions are 239 and 479. Ḥafṣ's first mark stands at 2:26, one full rubu_al_hizb in;
its last at 100:9, one rubu_al_hizb before the end.

**The rest are not absent from the muṣḥaf — they are marked in the margin.**
The printed muṣḥaf carries a medallion in the outer margin at **every one of the
240 rubu_al_hizbs**, reading «الحِزْبُ N» at a ḥizb start and «رُبْعُ / نِصْفُ /
ثَلَاثَةُ أَرْبَاعِ الحِزْبِ N» at the quarters between. Where a sūrah heading
occupies the place the inline symbol would take, the medallion alone states the
division. At **7:1** the print shows «الحِزْبُ ١٦» in the margin and no ۞.

**The releases encode none of it.** `الحزب`, `حزب`, `الجزء`, `جزء` and `ربع`
appear **nowhere** in any part of the `.docx` — not in `document.xml`, not in
the headers or footers, and there are no text boxes. The releases carry the
inline symbol and nothing else. So a division can be plainly marked in the
printed muṣḥaf and wholly absent from these files, and `marks` is **not a
complete record of the muṣḥaf's divisions**: it is a complete record of its
inline ۞.

**The full division can nonetheless be recovered, and closes exactly.** Each juz
holds 8 rubu_al_hizbs, so the grid is countable rather than estimated. For Ḥafṣ:

| source | positions |
|---|---|
| printed ۞ | 199 |
| juz starts from the v2 CSV (less the two its own marks contradict — §11) | 28 |
| sūrah openings in a juz that is short, each medallion-confirmed | 19 |
| medallions read from the printed muṣḥaf | 13 |
| **total** | **240**, and every juz holds exactly 8 |

**The assembled 240 are recorded** in `sources/divisions/hafs-rubu-al-hizb.json`, each with the source that fixes it — a printed ۞, a juz start, a count that leaves one candidate, or a margin medallion read from the print. It is evidence, not a published layer: `data/` still carries no `rubu_al_hizb_starts`.

The absences concentrate where sūrahs are short: juz 28 is missing 4 of 8, juz
29 5, and juz 30 prints **one** mark for its eight divisions.

**Checked against the print at both ends of the claim:**

| page | the print | this repository |
|---|---|---|
| 413 | a ۞ at 31:22 | the same ۞ at 31:22 |
| 151 | سورة الأعراف opens; «الحِزْبُ ١٦» in the margin, no ۞ | no ۞ — and juz 8 is one short, at 7:1 |

A medallion marks *every* rubu_al_hizb, including the 199 that also carry a ۞, so a
medallion on a page does not by itself mean the division sits at that page's
sūrah opening. Two readings had to be corrected on exactly that point: p554's
«رُبْعُ الحِزْبِ ٥٦» is the ۞ at 63:4, not 63:1, and p575's «رُبْعُ الحِزْبِ
٥٨» is the ۞ at 73:20, not 74:1.

**Nothing is added and nothing is lost.** Every ۞ in every document is emitted —
199, 199, 199, 433, 433, 435, 437 — matching each `.docx` exactly, so no mark is
dropped in parsing. Per the standing rule, a publisher that shows a division in
the margin rather than beside a heading has made a typographic choice, not an
error — but a consumer who reads `marks` as "every division in this muṣḥaf" will
be wrong, and that is what this entry exists to say.

*A naming note: `mark_types` calls the ۞ kind `hizb`. The symbol is the
**rubu_al_hizb** sign, and the ḥizb proper is the marginal label these files do
not carry. The name is imprecise and predates this entry.*

### 8. Waqf-mark conventions are not comparable between muṣḥafs

Warsh and Qālūn print one general waqf sign 9,948 times. Ḥafṣ, Dūrī and Sūsī
print seven distinct ones — ۖ ۗ ۘ ۚ ۛ ۜ and ۩ — totalling far fewer. A consumer
diffing the `waqf` layers of Ḥafṣ and Warsh is comparing publishing conventions,
not qiraahs.

Nothing here normalises them. There is no mapping in the sources from Warsh's
general sign to the Ḥafṣ set, and any mapping this project supplied would be its
own claim about where a reciter may make waqf.

### 9. Bazzī has no v2 release, so it has no juz layer

`sources/` has `UthmanicBazzi-v-3.0.zip` and no `BazziData` package. The juz number
comes from the v2 CSVs, so Bazzī has none, and its file names the absence in
`layers.absent` rather than emitting nulls. Its **pages are unaffected** — those
come from the `.docx`, which every muṣḥaf has. The Bazzī document names no juz
anywhere: it contains no occurrence of جزء, حزب or ربع.

**How much of it is nonetheless determined.** Two independent things narrow the
gap to a single position, and both are readings of the sources rather than
inferences of this project's own:

- **26 of the 30 starts are the same word in all six editions that have juz.**
  The raw CSVs appear to disagree far more widely than that, but most of the
  difference is āyah-*numbering*, not division: mapped through the shared word
  numbering it resolves to four genuine disagreements — juz 4, 7, 11 and 26.
- **The majority is clear at three of those four.** At juz 7 and 26 the only
  dissenters are Dūrī and Sūsī, both rāwīs of Abū ʿAmr; at juz 4 Shuʿbah stands
  alone and at juz 11 Ḥafṣ does. Bazzī is Ibn Kathīr's, so on each point it sits
  with the majority.

**Juz 26 is the one that is not determined.** Neither edition family agrees and
no mark is printed there, since 46:1 is a sūrah opening:

| | juz 26 begins at |
|---|---|
| Ḥafṣ, Shuʿbah, Warsh, Qālūn | 46:1 |
| Dūrī, Sūsī | 45:32 |
| top of page 502, where 28 of 30 juz begin | 45:32 |

The layout argument and the majority of the editions point opposite ways, so it
is left open rather than decided here. See `docs/verify-in-print.md`, Q2.

**The ۞ marks do not decide this.** A ۞ marks the rubu_al_hizb, not the juz, and
a juz start landing on one is the rubu_al_hizb falling there. Of the four disputed juz
only juz 7 has a mark standing on the boundary; at juz 4 and 11 the nearest are
15 and 19 words away — neighbouring rubu_al_hizbs — and at juz 26 no edition prints one
at all, since 46:1 is a sūrah opening and §7 shows marks are never printed
there.

### 10. Imlāʾī exists for one release only

Only `hafsData_v2-0.csv` carries an `aya_text_emlaey` column. Warsh, Qālūn, Dūrī
and Sūsī all have a v2 release and none of them has the column, so having a v2
package is not the test — having something in the column is.

Bringing it down from the āyah to the word is new work, and it does not fully
close: 77,356 of Ḥafṣ's 77,432 words are mapped, 4 āyāt cannot be paired and 2
cannot be aligned to the word index. Those words get a `null` entry. An absent
spelling is recoverable; a guessed one is not.

### 11. The Ḥafṣ v2 CSV's juz column disagrees with the muṣḥaf's own printed marks

Two of the thirty juz starts in `hafsData_v2-0.csv` do not fall where the
printed Ḥafṣ muṣḥaf puts its ۞:

| juz | the CSV's `jozz` column | the printed ۞ | the other editions |
|---|---|---|---|
| **4** | 3:92 | **3:93** | Shuʿbah 3:93; Warsh, Qālūn, Dūrī, Sūsī 3:91 |
| **11** | 9:94 | **9:93** | Shuʿbah, Warsh, Qālūn 9:93; Dūrī, Sūsī 9:91 |

At both points the printed mark agrees with other editions and the CSV stands
alone. These are also two of the four juz where the seven editions disagree at
all (§9), so the conflict is not incidental — it is the reason two of those four
looked unresolved.

**How it surfaced.** Not by comparing editions, but by counting. Every juz holds
exactly 8 rubu_al_hizbs, so once the 240 rubu_al_hizb positions are assembled the total must be
240 and every juz must hold 8. Taking the CSV's juz starts gives **242**, with
juz 4 and juz 10 holding 9 apiece — because the CSV's juz start and the muṣḥaf's
own mark, 15 and 19 words apart, were being counted as two divisions rather than
one. Taking the printed mark instead closes both: **240, every juz exactly 8.**

**Nothing is corrected.** `juz_starts` is still read from the CSV, because that
is what the package states and the standing rule holds. This entry records that
at these two positions the same publisher's document and data file disagree, and
that the document is the one consistent with the division it prints. A consumer
computing rubu_al_hizbs from `juz_starts` will be one out in juz 4 and juz 11; one
reading `marks` will not.

*The two are recorded here rather than in `open-findings.json`, which holds
disagreements about **āyah** counting. This is a disagreement about division.*

---

---

## What the islamweb documents contain (tier 2)

The standing rule applies here too, with one difference of weight: these
documents are not a publisher's releases, so a difference between them and a
KFGQPC package is recorded as the document's reading, and the KFGQPC package is
never adjusted to it. See `docs/sources.md`, *Tier 2*.

### 12. The text layer of the PDFs is not text

The documents are set in KFGQPC's 2005 HQPB symbol fonts. Their ToUnicode map
is missing in whole sections (the Warsh file from page 585) and maps two
different glyphs — final nūn and the small yāʾ of ṣilah — to one character.
`pdftotext` and `pdftohtml` therefore cannot be used; the extractor keys every
glyph on *font family + glyph id* through PyMuPDF, and the decoder table is
keyed the same way. The same map turns some letter glyphs into blanks — the
sīn of إِسۡرَٰٓءِيلَ maps to a non-breaking space — so a blank is a word
separator only when it comes from a text font, never from the HQPB fonts. A
font name does not always name one glyph set: the files were set with two or
three releases of each HQPB font, and in a few ids the releases differ in
design — HQPB5 139 is a sign under the letter in the Shuʿbah file and a
cluster of signs above it in the Qālūn file; HQPB5 150 is a madda in one and
empty in the other — while most ids are the same design with slightly
different metrics. Read by name alone, one id carried two meanings and the
table learned nonsense for both (`ٱللهِۭ` for ٱللَّهَ). The extractor therefore
checks every glyph against the outline in the embedded font and names a
design that differs from the first one registered for that id `HQPB5~1`;
the registry is `sources/islamweb/decoder/glyph-variants.json`. The two
files produced by Ghostscript rather than Distiller spell the sign font
«MshQuraan1», a name the extractor folds to the others' spelling so that the
imālah dots of the Isḥāq file are not dropped with it. Four files
(Abū Jaʿfar's two, Yaʿqūb's two) reach for a second sign family, Hamdy2/4/5,
for about a hundred glyphs in all — a dagger alef, a hamzah seat, a sign after
ٱئۡتِنَا; its ids are not Hamd2's, so it is kept under its own name and read
through the inspected table.

Lines are what the typist made them. The last line of page 566 of the Isḥāq
file is set one point smaller to fit the page, and page 483 of the Khalaf
file squeezes one word the same way; a sign set a little above its line (the
HQPB7 signs sit nine pixels up) must not open a line of its own, or it takes
the word spaces with it and leaves the line unsplit. Both happened to an
earlier extractor and were caught only by the published text: a word longer
than any tier-1 word is now a build failure (`decoder_unsplit_words`).

### 13. Sūrah headers, basmalah and medallions are set three different ways

The 2005–2007 and 2018 files print a header of two or three lines («﴿ سورة
… ﴾», sometimes with the ornaments on a line of their own, then «مكية/مدنية
وآياتها (n)» with the count in Latin digits, sometimes on a line of its own) and
the basmalah as a three-glyph ligature in HQPB3; the Khalaf and Khallād files
frame the name with an HQPB2 bracket pair and set the basmalah ligature in
Hamd2; the 2017 files (Abū Jaʿfar, Yaʿqūb, Khalaf al-ʿĀshir) print no header
at all. The extractor marks only the ornament line; the name and count lines
under it are dropped by what they decode to (a line of up to four words that
begins «سورة» or says «مكية/مدنية وآياتها»), never by their length — an earlier
length rule swallowed the spelled-out basmalah of Al-Fātiḥah in the Hishām
file. Sūrah starts are taken from whichever signal is present, with a
numbering restart to 1, 2, 3 as the signal for al-Tawbah. The Hishām file doubles the halves of 63 āyah medallions
(«∪∪٦∩∩»); a repeated half is absorbed into the medallion it repeats. The
Khalaf, Khallād and Abū al-Ḥārith files overprint a coloured sign up to six
times on one spot to make it bold — six imālah dots on one letter — and some
files repeat a vowel or a stroke the same way; a glyph printed again on the
same spot is read once. Signs set apart from their word by a space (۩, a waqf
sign) are attached to the word before them, as the KFGQPC releases write them;
a hamza typed apart from its word joins the word before it when it carries a
tanwīn (دِفۡ ءٌ) and the word after it otherwise (ءَ مَنتُم); and a word ending in
a connecting stroke continues into the next (the Hishām file types قِيلَ as «ق»,
a space, the ishmām sign and «ـيلَ»).

### 14. Printed āyah numbers carry slips

The medallions' printed numbers are not always the āyah's position: the Qālūn
file prints ٢٠ for 5:30, a stray ١ in Maryam, and so on. Āyāt are numbered by
position within the sūrah, and every disagreement is listed in the file's
`layers.derived.text.printed_ayah_number_slips`. The Hishām file's count,
6,226, is the Shāmī count; the Qālūn file ends al-Muzzammil at 20 where the
KFGQPC Qālūn release ends it at 18, and the two Yaʿqūb files differ from each
other by two āyāt (6,204 and 6,206). None of this is corrected.

### 15. The KFGQPC 2026 hand and the 2005 documents disagree on marks

Compared word for word on the three riwāyāt both carry, the documents and the
2026 KFGQPC releases agree on the rasm almost everywhere and differ
systematically in notation. Each difference was checked in the glyphs — the
sign is drawn, or it is not — and is declared, with the number of words it
accounts for, in `sources/islamweb/decoder/calibration.json` (`conventions`):

- **Waqf signs.** The documents print the Ḥafṣ set (ۖ ۗ ۚ ۛ ۘ, and the «لا» sign
  U+06D9, which no release prints) where their source placed them. The Warsh
  release prints none; the Qālūn release prints one sign, ۖ, for every pause
  and at every āyah end; the Shuʿbah release places a few hundred of them
  differently.
- **The waṣl alef.** The documents draw the sign on every ٱ. The Warsh and
  Qālūn releases write a plain alef after a prefix (بِاللَّهِ) and add the vowel
  the word begins with (ٱَذْكُرُواْ).
- **The lām of ٱلَّذِي, ٱلَّتِي, ٱلَّيْل.** The documents print its shaddah and
  fatḥah; the Warsh and Qālūn releases leave it bare.
- **Idghām.** The Warsh and Qālūn releases write the sukūn of the nūn and a
  shaddah on the next word's first letter (مَنْ يَّقُولُ); the documents write
  neither.
- **Smaller ones**: the line over a sajdah's words (U+06E4 in the releases, a
  drawn line in the documents); the ring over an alef that falls in connected
  reading; ى or ي under a dagger alef; U+065C or U+06EA for the dot under a
  letter; a hamzah with kasrah above or below the stroke; an alef written in
  full or as a dagger.

The decoded text keeps what the documents print. The exact-agreement figure is
low for the Qālūn and Warsh files for this reason and high for the Shuʿbah
file, whose release shares the documents' notation; the figure under the
declared conventions is the one that measures the decoding, and every word
outside it is listed in the calibration record by sūrah and word. What is
left there is of four kinds: marks on a lām-alef ligature set on the wrong one
of its two letters, a handful of glyphs still misread, the Maghribī spelling
of a tanwīn of iqlāb and of the small yāʾ of ٱلنَّبِيِّۧنَ, and the typists'
own slips (a dropped vowel, a space inside a word).

### 16. Colours are an annotation of the riwāyah's uṣūl, not a diff

The documents colour the letter that differs from Ḥafṣ (magenta in every
file) and the uṣūl of the riwāyah — idghām, imālah or taqlīl, madd al-badal,
tarqīq al-rāʾ, taghlīẓ al-lām, ṣilat mīm al-jamʿ, madd al-līn — in further
colours; the Warsh and Hishām files print a legend, the others use the same
palette without one. Colour is per glyph: a single hamza can be coloured. The
layer is published as the document's annotation (`colors`, `color_types`), and
one claim is tested — a word coloured as differing from Ḥafṣ must differ from
Ḥafṣ. The blue of the Warsh legend (taghlīẓ al-lām) is the blue of idghām in
the Qālūn and Hishām files, so a colour's meaning is read per file.

### 17. The Isḥāq and Idrīs files are one document

The two documents for Khalaf al-ʿĀshir's readers differ as PDF files but their
glyph streams are identical token for token — 84,059 tokens, colours included.
Isḥāq and Idrīs do differ in a handful of words, so one of the two files is
mislabelled, and nothing in either says which. The text is published once, as
`ishaq`, from the file whose running header names Isḥāq; **Idrīs is not
published**, and the `edris` stream is kept under `sources/islamweb/` only as
the record of what was checked.

### 18. Glyphs read by sight, and the signs left unread

Some hundred and twenty glyphs occur only in the tier-2 documents and in too few
distinct words for alignment to settle them. They were read by the model from
rendered crops with the glyph boxed, and where a crop left doubt from the
glyph's outline drawn out of the embedded font — Qunbul's small sīn over ṣād
(U+06DC), the small high nūn of فَنُـۨجِي (U+06E8), the coloured fatḥa variants
of the HQPB7 font, the iqlāb tanwīn forms, the rounded zero of أَنَا۠, the
coloured ṣilah wāws — and each is recorded in
`sources/islamweb/decoder/inspected.json` with the slug, page and word it was
read from. One of them follows a KFGQPC convention rather than the glyph's own
shape: the small ẓāʾ above ض in 81:24 is written as an inline ظ, because that
is how the KFGQPC Bazzī, Dūrī and Sūsī releases write the same reading.

The Abū Jaʿfar files have a notation of their own for his ibdāl of a sākin
hamzah (ٱئۡتِنَا, ٱئۡذَن, ٱؤۡتُمِنَ, تُـٔوِيٓ): Ḥafṣ's seat is kept, a green dot gives
the vowel of the alef waṣl at a start, and the letter the hamzah becomes in
waṣl — wāw after a ḍammah, alef after a fatḥah, yāʾ after a kasrah or a yāʾ —
is set above the seat as a small coloured letter. The decoding writes the seat
as the yāʾ the Warsh release writes there, the small letters as U+06E5, U+0670
and U+06E6, and drops the green dots as it drops the Warsh release's own waṣl
cues; no KFGQPC release prints an Abū Jaʿfar text to compare with. The same
files set the ṣilah of mīm al-jamʿ as one glyph carrying the ḍammah and the
small wāw, read as U+064F U+06E5 after the Warsh release's spelling; and the
Ruways file marks his imālah of كَٰفِرِينَ with a red dot under the kāf, read as
U+06EA after the Dūrī release.

Every glyph the table reads as nothing is listed per file, with how often it
is drawn, in `calibration.json` (`glyphs_read_as_nothing`), because nothing
else reports a sign left out of the text: the first table read the waqf signs
of every document, the red imālah dot of the Khallād file (670 words) and the
small yāʾ of إِبْرَٰهِۧمَ as nothing, and every check passed. Apart from the
fonts' space glyph and the kashida, what is on that list now is this.

Seventeen signs are entered as emitting nothing. Two are understood but have no
codepoint: the **ishmām sign** (and its outline twins) that the Hishām and Abū
al-Ḥārith files set over قِيلَ, غِيضَ, سِيءَ and the like, and the dot the
Ruways file sets over the qāf of قِيلَ at 75:27 (p. 578) — no KFGQPC release
prints one, Unicode has none, and the word is coloured, so the colour layer
carries the reading. The same dot, in the bold sign font, stands on the stroke
after the qāf of قِيلَ in the Abū al-Ḥārith and Ruways files and over the alef
of ءَانتُمْ in the Hishām file, where a second small sign is printed on the
same spot; both are left unread with it. Two are ornaments: an eight-pointed star between words
(Abū al-Ḥārith, p. 553) and strokes drawn over وَلَأَدۡرَىٰكُم (Qunbul's file,
p. 210). The rest could not be read from the crops: signs after the final
letter of وَلِتَصۡغَىٰ (Ibn Jammāz, p. 142),
نَّقۡضِىَ (Rawḥ, p. 320), عِظَٰمࣰا (Khallād, p. 583), طَآئِفَةࣱ (Rawḥ and Khallād, p. 197),
ٱللَّهُ (Hishām, p. 450) and ٱلۡمُخۡلَصِينَ (Hishām, pp. 447, 452); signs before نِعۡمَةࣰ (Rawḥ, p. 413) and
مَلَكُ (Khalaf, p. 222); a sign over the dhāl of وَأَذِّن (Khallād, p. 335); and a
connecting stroke (Khalaf, p. 156). The words are published without them. A
reader who can name those signs should correct `inspected.json`; the table is
rebuilt from it.

Two conventions of the decoded text follow from the same reading: the dotless
final yāʾ glyph is ى under a dagger alef and ي otherwise, and every imālah or
taqlīl dot of Ḥamzah's and al-Kisāʾī's readers — filled or hollow, under alef,
yāʾ or rāʾ — is written U+06EA, the sign the KFGQPC Dūrī release uses for Abū
ʿAmr's imālah.
