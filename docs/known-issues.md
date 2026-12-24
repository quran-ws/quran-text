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

**The Dūrī package and the 1443 artwork are two different divisions (#70).**
[quran-svg](https://github.com/quranpedia/quran-svg)'s `douri/kfqc` pages are
traced from `Douri-1443.zip`, and they differ from `data/mushaf/duri.json` on
page 562. That is the 67:9 split again, seen from the page:

| page 562 | «قد جاءنا نذير» | page ends | line 10 opens |
|---|---|---|---|
| `UthmanicDouri V20.docx`, `DouriData_v2-0.csv` | not counted | ۝12 | قالوا بلى |
| 1436 AH printing | not counted | ۝12 | قالوا بلى |
| `Douri-1443.zip`, `douri-1.pdf` | counted, ۝9 | ۝13 | بلى |

The package agrees with the 1436 printing word for word on that page, lines 8
to 10 included, and the 1443 artwork starts lines 9 and 10 one word later. So the
two are not one edition, though both are dated 2022, and neither is wrong.
**`douri-1.pdf` is on the 1443 side**: the print read for Dūrī's thumns (§7)
counts 67:9, and the text it is laid over does not. The only division it marks
in sūrah 67 is at 67:1, before the split, so no thumn moves.

At the other five Abū Jaʿfar/Shayba points the package, the 1436 printing and
the 1443 artwork agree: 3:92, 37:167, 80:24 and 81:26 counted, 3:97 not. So the
1443 artwork follows Shayba at all six, as Sūsī's 2026 release does, and holds
**6,218** āyāt; the 6,214 in the table above is what its colophon states, not
what its pages carry. The 1429 scan counts 67:9 too, but it is another setting
altogether — al-Mulk opens on its page 477, not 562 — so it is the page source
of neither.

Page 531 is not the same case. The package ends line 3 at «ونهر في» (54:55,
word 1), and so does its CSV, which puts 54:54 wholly on line 3. The 1436
printing ends that line at «المتقين» and the 1443 artwork at «المتقين في».
There the package's line follows no Dūrī printing that was checked; Sūsī's
package breaks at the same word. `line_disagreements` does not list either
page, and cannot: it scores the document against the package's own CSV, and
the two agree. It says nothing about a print.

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
alignment and the published differences are unchanged, and the search fold
drops it, so a query typed without one still matches.

The invisible controls are kept on the same principle: 14 right-to-left marks
`U+200F` in Warsh, and one zero-width joiner `U+200D` each in Dūrī and Sūsī.
Both joiners are in the same word, 17:7 `لِيَسُ‍ُٔواْ`, at the place where Ḥafṣ,
Warsh, Qālūn and Bazzī write a kashida. Like the kashida they are not letters:
the rasm, pointed, plain and folded forms drop them, so they reach neither the
alignment nor the differences. A consumer comparing strings should fold them
out too; `docs/SEARCH-FOLD.md` already does.

For two months they did reach the comparison. When the build stopped deleting
them, the derived forms were taught to skip the kashida and the editorial signs
but not the controls, and each of the 15 words became a `rasm_variant` of its
own: the published count read 75 and 292 where it is 60 and 277 (#34).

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
annotator deciding whether a yāʾ before a hamzah is a madd letter, say — has to
**compose** first, or 35:43 will read as a yāʾ standing before a hamzah when it
is a seat.

**If you record character offsets into `words`, compose but do not reorder.**
NFC does two separable things: it composes a letter with the mark after it, and
it re-sorts the marks on a letter by combining class. The composition is what
resolves the spellings above. The re-sort is what breaks an offset map: it
reorders the marks in 22,114 of Ḥafṣ's 77,432 words — almost all of them a
shaddah written before its vowel — so a span recorded against the
published text points somewhere else afterwards, and nothing errors.
`quran-ws/quran-tajweed` measured it: 12,484 of 147,255 spans moved (#24).

Composing alone keeps the order, so an offset map can follow it. In these seven
files every composition NFC makes is of two adjacent characters, four pairs in
all: `ا` + `ٓ` → `آ` (16,584 across the seven), `ي` + `ٔ` → `ئ` (46),
`ے` + `ٔ` → `ۓ` (40), `ا` + `ٔ` → `أ` (1). Replace those, leave every other
character where it is, and the result differs from NFC only in mark order.
To compare two strings, NFC both: order does not matter there. To show the text,
do neither (`docs/format.md`, *The text is the release's*).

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

**The divisions of six muṣḥafs are now assembled and published.** Each print
was read in full: every page was rendered, every label in the outer margin was
located by its position, and its page and row were matched to the data. In all
six, every label fell on an inline ۞ or on a sūrah opening (in Qālūn, also on
the five places below), and none was left over.

| muṣḥaf | inline ۞ | margin only | total | print |
|---|---|---|---|---|
| Ḥafṣ | 199 | 40 | 240 | `standard39-2.pdf` |
| Shuʿbah | 199 | 40 | 240 | `shuba-1.pdf` |
| Warsh | 435 | 44 | 480 | `warsh39-1.pdf` |
| Qālūn | 436 | 43 | 480 | `qaloun-1.pdf` |
| Dūrī | 433 | 46 | 480 | `douri-1.pdf` |
| Sūsī | 433 | 46 | 480 | `sousi-1.pdf` |

Each total counts the opening at 1:1, which no muṣḥaf marks. The margin
readings are recorded in `sources/divisions/`, one file per muṣḥaf, keyed by
āyah, with the label as printed. The build adds them to the inline ۞ and
publishes `hizb_starts` with `rubu_al_hizb_starts` or `thumn_starts`
(`docs/format.md`, *Divisions*); it fails unless each grid closes.

What reading all six showed:

- **Ḥafṣ and Shuʿbah divide at the same 240 words**, and **Dūrī and Sūsī at
  the same 480**. Warsh shares 337 of its 480 with Qālūn and 295 with Dūrī.
- **The prints word their labels differently.** Ḥafṣ and Shuʿbah print «الحزب
  N» and «ربع / نصف / ثلاثة أرباع الحزب N». Dūrī and Sūsī print «الحزب N» and
  «ثمن ٢» to «ثمن ٨». Warsh prints «حزب», «ثمن», «ربع», «نصف الحزب», and Qālūn
  the same without numbers anywhere. All but Qālūn print «الجزء N الحزب M»
  where a juz starts. In Warsh and Qālūn the third quarter reads «ربع».
- **Not every margin label is a division.** The sajdah has a smaller label of
  its own, and Ḥafṣ and Shuʿbah print a note at each saktah. One of those, at
  18:1 in Ḥafṣ, stands beside a sūrah opening and is not a rubu_al_hizb.
- **The Sūsī print puts a sūrah heading at the foot of the preceding page** in
  at least seventeen places, with the basmalah at the top of the next. The
  line reconstruction (§6) assumes the heading and the basmalah share a page,
  so on those pages its rows are one off the print's.

**Bazzī is not assembled.** No printed Bazzī muṣḥaf was available, and the
release prints 199 of the 240. Its ۞ stand at the same 199 words as Ḥafṣ's, so
the Ḥafṣ grid is the likely answer, but it is not published as one.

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

**Qālūn: five inline ۞ the docx does not carry where the print does.** Found
by haythemgataa (#53) and checked here against the docx data and against the
KFGQPC 1440 AH Qālūn print, `qaloun-1.pdf` (SHA-256 `57386a90…06cc`, as listed
by the Quran.ws mirror of KFGQPC files; the PDF page is the muṣḥaf page + 3):

| āyah (Qālūn) | `qalun.json` | the print | page |
|---|---|---|---|
| 39:50 | ۞ on 39:51 instead | ۞ before قُلۡ يَٰعِبَادِيَ, «ربع» | 464 |
| 44:48 | none | ۞ before إِنَّ ٱلۡمُتَّقِينَ, «ثمن» | 498 |
| 80:33 | none | ۞ before فَإِذَا جَآءَتِ, «ثمن» | 585 |
| 81:15 | none | ۞ before فَلَآ أُقۡسِمُ, «نصف» | 586 |
| 83:7 | none | ۞ before كَلَّآ إِنَّ كِتَٰبَ, «ثمن» | 588 |

Recorded, not corrected: `marks` holds the docx's ۞. `thumn_starts` follows
the print: it has these five, and not the ۞ at 39:51.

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

The column is per āyah and is brought down to the word: 6,175 āyāt have as many
imlāʾī words as ʿUthmānī ones, and in 61 the imlāʾī writes one word as two
(أو لم for أَوَلَمۡ). Six of those 61 had no imlāʾī until 2026-12-22, because the
glyph of the āyah number was counted as a word and the totals looked equal. A
word that cannot be paired would get a `null` entry: an absent spelling is
recoverable; a guessed one is not.

**Not derived for the other six either** (#19). Two ways of borrowing Ḥafṣ's
imlāʾī were weighed and neither is published. Inheriting it wherever the
skeleton matches is wrong as a rule: 1:4 is `مَٰلِكِ` in Ḥafṣ, imlāʾī مالك,
and `مَلِكِ` in Warsh, Qālūn, Dūrī, Sūsī and Bazzī — one skeleton, `ملك`, read
two ways, which is exactly where the qirāʾāt differ, so the borrowed spelling
would be the other reading's. Inheriting it only where the vowelled ʿUthmānī
form is identical is far safer, but it is still a spelling made by rule rather
than given by a release, and the rule here is that imlāʾī is published only
where a release supplies it. A publisher's imlāʾī for any of the six would
replace this gap outright.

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

**Qālūn has the same disagreement, at juz 20 and 22.** Its v2 CSV starts them
at 27:58 and 33:31; the docx prints its ۞ at **27:61** and **33:35**, and the
KFGQPC Qālūn print (`qaloun-1.pdf`, §7) has the ۞ there with «حزب» in the
margin, on pages 382 and 422. At 27:58 and 33:31 the print has no mark. Found by
haythemgataa (#53), checked here against both. `juz_starts` is still read from
the CSV, as for Ḥafṣ.

**Dūrī and Sūsī have it too, at juz 11 and 26.** Their v2 CSVs start those
juz at 9:93 and 45:32. The prints (`douri-1.pdf`, `sousi-1.pdf`) carry the
label «الجزء ١١ الحزب ٢١» at **9:95**, on a ۞ the docx also prints, and
«الجزء ٢٦ الحزب ٥١» at **46:1**, the opening of al-Aḥqāf. At 9:93 and 45:32
neither print has a label. This settles the question §9 left open about juz
26: the Dūrī and Sūsī prints start it at 46:1, with the other editions, and
only their CSVs say 45:32.

**Shuʿbah and Warsh have no such disagreement**: all thirty juz starts in their
CSVs are where their prints put «الجزء N».

| muṣḥaf | juz | the CSV's `jozz` | the print |
|---|---|---|---|
| Ḥafṣ | 4, 11 | 3:92, 9:94 | 3:93, 9:93 |
| Qālūn | 20, 22 | 27:58, 33:31 | 27:61, 33:35 |
| Dūrī, Sūsī | 11, 26 | 9:93, 45:32 | 9:95, 46:1 |

`juz_starts` still follows the CSV in every file. `hizb_starts` follows the
print, so `hizb_starts[2·(k−1)]` is where the print starts juz *k*, and each
file lists its differences under `layers.derived.divisions.juz_differs_from_layout`.

*These are recorded here rather than in `open-findings.json`, which holds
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

### 17. The Isḥāq and Idrīs files are one document — and one text

The two documents for Khalaf al-ʿĀshir's readers differ as PDF files but their
glyph streams are identical token for token — 84,059 tokens, colours included.
The older pair on archive.org (two files distilled a day apart in October 2015)
decodes to the same 77,433 words as well.

An earlier note took this for a mislabelled file, on the belief that Isḥāq and
Idrīs differ in a handful of words. The sources do not bear that out on the
ṭarīq these documents follow, the Durra: Quranpedia's qirāʾāt table gives the
two rāwīs the same reading at every one of its disputed words (rāwī 19 and 20,
no row where they differ), and nquran.com (Shāṭibiyya/Durra) never lists them
apart — every entry names Khalaf al-ʿĀshir, never Isḥāq or Idrīs alone, across
all 6,236 āyāt. So the identical document is what the Durra's ṭarīq leads to,
and Idrīs is published under its own key, `idris`, decoded from islamweb's own
`edris` file. Any difference between the two rāwīs belongs to other ṭuruq (the
Ṭayyibah's) and is outside this dataset.

### 18. Glyphs read by sight, and the signs left unread

Some hundred and twenty glyphs occur only in the tier-2 documents and in too few
distinct words for alignment to settle them. They were read by the model from
rendered crops with the glyph boxed, and where a crop left doubt from the
glyph's outline drawn out of the embedded font — Qunbul's small sīn over ṣād
(U+06DC), the small high nūn of فَنُـۨجِي (U+06E8), the coloured fatḥa variants
of the HQPB7 font, the iqlāb tanwīn forms, the rounded zero of أَنَا۠, the
coloured ṣilah wāws — and each is recorded in
`sources/islamweb/decoder/inspected.json` with the slug, page and word it was
read from. The small ẓāʾ that the Abū al-Ḥārith and Ruways files draw over the
ض of 81:24 is written as the page draws it, the ḍād and U+08CD ARABIC SMALL
HIGH ZAH over it (بِضَ࣍نِينࣲ), as the small sīn over a ṣād is U+06DC; the KFGQPC
Bazzī, Dūrī and Sūsī releases write the same reading as a plain ظ.

The Abū Jaʿfar files have a notation of their own for his ibdāl of a sākin
hamzah (ٱئۡتِنَا, ٱئۡذَن, ٱؤۡتُمِنَ, تُـٔوِيٓ): Ḥafṣ's seat is kept, a green dot gives
the vowel of the alef waṣl at a start, and the letter the hamzah becomes in
waṣl — wāw after a ḍammah, alef after a fatḥah, yāʾ after a kasrah or a yāʾ —
is set above the seat as a small coloured letter. The decoding writes the seat
as the yāʾ the Warsh release writes there, the small letters as U+06E5, U+0670
and U+06E6, and the green dots as dots on the ٱ (below); no KFGQPC release prints an Abū Jaʿfar text to compare with. The same
files set the ṣilah of mīm al-jamʿ as one glyph carrying the ḍammah and the
small wāw, read as U+064F U+06E5 after the Warsh release's spelling; and the
Ruways file marks his imālah of كَٰفِرِينَ with a filled red dot under the kāf,
written U+065C.

Every glyph the table reads as nothing is listed per file, with how often it
is drawn, in `calibration.json` (`glyphs_read_as_nothing`), because nothing
else reports a sign left out of the text: the first table read the waqf signs
of every document, the red imālah dot of the Khallād file (670 words) and the
small yāʾ of إِبْرَٰهِۧمَ as nothing, and every check passed.

The glyphs entered as emitting nothing are these, and none of them is a sign
of the text: the fonts' space glyph where a file types it inside a word; an
eight-pointed star between words (Abū al-Ḥārith, p. 553); strokes drawn over
وَلَأَدۡرَىٰكُم (Qunbul's file, p. 210); an empty glyph after عِظَٰمࣰا (Khallād,
p. 583); the coloured mark inside the final kāf of مَلَكُ, which is part of the
letter (Khalaf, p. 222); a red bar that is the kashida of تُـٔوِيٓ (Abū Jaʿfar);
a second, smaller dot printed on the spot of the tashīl dot (Hishām); and the
two green dots of the Abū Jaʿfar files, which are read with their alef (below).

An earlier table entered seventeen, and most of them were not signs at all.
Drawn from the embedded fonts, the "stroke under لِبَعْضٍ" is its ḍād, drawn out
to fill the line; the "sign after نَّقۡضِيَ" is its nūn and the "sign before
نِعۡمَةࣰ" its tāʾ marbūṭah; the "stroke inside كُلًّا" is its kāf; the signs over
وَأَذِّن and ٱللَّهُ are their shaddahs, the sign after ٱلۡمُخۡلِصِينَ its last
fatḥah, the sign after وَلِتَصۡغَىٰ its dagger alef, the sign after طَآئِفَةُۢ the
small mīm of its tanwīn. Those words were published without those letters and
marks; they are read now.

**Ishmām and tashīl** are one sign in the documents, a filled dot: over the
alef of ءَا۬نتُمۡ and over or after the qāf of قِ۬يلَ. It is written U+06EC, the
character the KFGQPC Bazzī and Sūsī releases use for both (هَٰا۬نتُمۡ,
تَأۡمَ۬نَّا). Where the document sets the dot on the stroke after the qāf it is
written on the qāf: Unicode's spacing dot (U+0888) would break the join to the
yāʾ. **The green dots of the Abū Jaʿfar files**, which give the vowel a word
begins with after an ibdāl, are written on the ٱ: U+065C for the dot under the
alef (a kasrah), U+06EC for the dot beside it (a ḍammah), there being no
mid-height dot among the combining marks. A reader who reads any of these
otherwise should correct `inspected.json`; the table is rebuilt from it.

Two conventions of the decoded text follow from the same reading. The dotless
final yāʾ glyph is ى under a dagger alef and ي otherwise. And the dot under a
letter is written by what the glyph draws, which the outline registry records:
a filled dot is U+065C, the character the KFGQPC Shuʿbah and Warsh releases
use for theirs, and an open ring is U+06EA, the character of the Dūrī and Sūsī
releases. The documents' legends name two things, imālah and taqlīl, and the
two shapes follow them (the ring stands under ٱلتَّوْرَىٰةِ and ٱلْأَبْرَارِ in the
Khalaf and Khallād files); an earlier table wrote both as U+06EA, which drew
every filled dot as a ring.

### 19. What the table read wrong until the text was checked against itself

The calibration figures are measured on three documents whose riwāyah a KFGQPC
release prints. They say nothing about a glyph that only the other documents
use, and those were where the errors sat. A second check asks a different
question of every decoded text: which of its word forms does no KFGQPC text
have, letter for letter and then sign for sign, and which carry a sequence of
signs no word can (two vowels on one letter, a vowel on a sukūn, a word that
begins with a mark)? A reading of a riwāyah answers with words like
عَلَيْهُمْ; a misread glyph answers with بِهِه. What that list held:

- **A second design of the small yāʾ** (the Hishām and Isḥāq files) was read as
  a hāʾ: بِهِۦ was published بِهِه, some 1,060 words in each file.
- **The sukūn and the ring over a silent letter** are two glyphs in the
  documents and were one codepoint in the text, U+0652, because the Qālūn and
  Warsh releases have one. Each sukūn-writing entry of the table is now asked,
  through every word that decodes to a word of the Ḥafṣ or Shuʿbah release,
  which of the two it wrote there; the votes are unanimous, and the text
  writes U+06E1 and U+0652 as those releases do.
- **The hamzah on a stroke of the line** (شَيْـًٔا, بِـَٔايَٰتِنَا, شَنَـَٔانُ) was read
  as the hamzah alone. Without the stroke, U+0640, normalisation composed it
  with a yāʾ before it (ٱلسَّيِّـَٔاتِ became ٱلسَّئَِّاتِ) and a font draws it on the
  letter before. The same holds for the small yāʾ of يُحْـِۧيَ.
- **Two pause signs** of the four files set in the later fonts — the small mīm
  and the three dots — were learned from the Qālūn release, which prints one
  sign for every pause, as that sign.
- **Glyphs of the fonts made for these documents** (Hamd2, MSH-Quraan1): the
  ṣād with a small sīn over it of the Ruways file was read as the sīn alone
  and lost the letter in 45 words; a coloured maddah as an alef, a coloured
  fatḥah as a dāl, the waṣl sign as a sīn, the small mīm of iqlāb as a tāʾ
  marbūṭah, the lām-alef as an alef.
- **The ḍammah of ṣilat al-mīm** in the Abū Jaʿfar files was written after the
  small wāw (عَلَيْهِمۥُ), which draws it over the wāw; it is the mīm's.
- **A composite mark on a lām-alef** of the later fonts gave both its signs to
  the alef (لأََ); each is split as the KFGQPC spelling of the same words bears
  out, and the split is recorded with the words it was read from.
- **The eased hamzah** that the Abū Jaʿfar and Ruways files print as a dot on
  the line (إِسْرَآ•يلَ) was read as a hamzah; it is U+0887, as the Qālūn release
  writes it.

Three things the documents do are now read through rather than copied. A sign
drawn twice on a letter (a coloured vowel over the black one) is written once.
A vowel typed on one letter and drawn over its neighbour — the page shows
مُؤْمِنَةٌ, the glyph order says مُؤْمَِنةٌ — is moved, either because its glyph
sits off the letter's edge or because exactly one such move gives a spelling
the KFGQPC texts have; every word so changed is listed in the file
(`layers.derived.text.vowels_moved`). And a run of words that the glyphs alone
get wrong — a space typed inside a word, two words set without one, a letter
typed twice — is read off the page and recorded in `inspected.json` as a
`word` entry with its file and page: some twenty of them.

What is left as the documents print it, because the page shows it so:
مُتَّكًا with a fatḥah typed on the upper stroke of its tanwīn and مَرَجَ with a ḍammah and shaddah
beside its fatḥah (Abū Jaʿfar, pp. 239 and 532); يَٰصَىٰحِبَيِ, which every
document sets with the tooth-and-dagger glyph of هَدَىٰكُمْ where the releases
have a dagger on the line; and a black dot between the hamzah-alef and the kāf
of four words of the Khalaf file, which is read as nothing.

### 20. The audit, and what it has and has not settled

`pipeline/tools/hqpb_audit.py` reads the published tier-2 files and lists every
word that fails one of three tests, none of which knows what a riwāyah reads.
*Uncoloured*: the documents colour what differs from Ḥafṣ, so a word with no
colour on it should be the Ḥafṣ word. *Release*: the document of a riwāyah
KFGQPC also publishes should be the release's word once the two hands'
conventions are set aside. *Signs*: no word carries two vowels on a letter. A
flagged word is reduced to what differs (`ۭ→ۢ`), and the report
(`sources/islamweb/decoder/audit.json`) is by that pattern: one wrong table
entry is one pattern in every file that uses the glyph, so it is looked at on
the page once. A word that differs in two places has a two-part pattern and is
accounted for when each part is.

The release test sets aside, by name, what one release writes its own way
(`RELEASE_HANDS` in the tool, repeated in the report): the Dūrī release's open
tanwīn codepoints and its imālah sign, the waṣl alef written as an alef with
its vowel, the Arabic Extended-B alefs of the 2022 releases, the small yāʾ
written U+06D1, the iqlāb mīm under a kasrah. The vowel of an alef that stands
for an eased hamzah is *kept* in the comparison: folding it away is what hid,
for a while, three Warsh glyphs read without the vowel they draw.

What the runs found were glyphs the alignment had read wrong, all now entered
in `inspected.json` with the page they were read from:

- the eased hamzah's dot read as a waṣl sign (اَ۬لَا had been ٱَلَا); the alef of
  Warsh's naql, which carries its vowel joined to the stem (ࡰلِيمٌ, ࡴلَىٰ, ࡳوْلَٰٓئِكَ),
  read as ٱ and then as a bare alef — some two thousand words. It is published as the
  Warsh release writes it: U+0870, U+0874, U+0873;
- the tooth with a dot under it (أَىٜمَّةَ, أَىٜنَّكُمۡ) and the dot on the line
  (اَࢇشۡهِدُواْ) read as a hamzah; the alef with a dot under it (اٜذۡ, اِٜلَىٰ) read bare;
- the small mīm of iqlāb under a kasrah read as the one set above (كَافِرِۭ),
  some 860 words in ten files;
- lām-alef glyphs that carry their signs in the outline read bare (إِلࣰّا, كُلَّۢا,
  كَلَّا, وَلَآ, ٱلُّاولَىٰ), and signs placed after the alef that stand on the lām;
- the ḍammah and small wāw of the hāʾ of ṣilah as one glyph (مِنۡهُۥ), read as the
  wāw alone; the small alef and hamzah of فَٱدَّٰرَٰءۡتُمۡ as one glyph, read as the
  hamzah alone, in seventeen files;
- the hamzah under a yāʾ or wāw (شَٰطِيِٕ, ٱللُّؤۡلُوِٕ), the small nūn of نُـۨجِي, the
  small sīn of وَيَبۡصُۜطُ and ٱلۡمُصَۣيۡطِرُونَ, the wāw with a dot of أَو۬نَبِّئُكُم.

The tanwīn on a lām-alef is two glyphs, with the strokes one over the other or
the upper set off; which is which was settled by measuring the strokes in the
rendered glyphs, after two readings by eye had disagreed.

The decoder also places a few signs where the page prints them and not where
they are typed: a small alef typed after the letter that follows its stroke
(قَٰتَلُواْ, رِسَالَٰتِهِۦ), a madd sign typed with a hamzah on the line (زَكَرِيَّآءُ), a
vowel typed with the tooth that seats a small alef (أَنَّىٰ), a vowel typed after
a word's last alef (أَخَذتُّهَا). One glyph is not printed at all where it is
typed: the small alef HQPB2 165 set straight after a hamzah-alef is drawn
inside the alef's stem (أَءِنَّكَ in the Hishām and Ibn Dhakwān files).

What the audit also shows is what the documents themselves lack, which the
text keeps. Words were retyped without a vowel (ما, إلَّا, وَلَكمُۥ, سِقَايَة), with
the other form of the tanwīn than Ḥafṣ has, or with a slip (فَقَدۡرۡنَا, دُونَ for
دُونِ). `audit-accepted.json` records each pattern with what was found, and says
how it was checked: **on the page**, from a rendered crop, or **in the glyph
stream**, where every glyph of the word is one read the same way in fifteen or
more other word forms and the difference is therefore in what was typed. Each
entry is accepted for a number of words (`at_most`); more than that and the
pattern is open again. As of this build every pattern is accounted for: 209
patterns, about 32,000 flagged words read on the page (nearly all of them the
madd the shortening readers do not print) and 360 traced in the stream. "Read on the page" means the examples named in the entry
were read, not every word of the pattern. Nobody but the decoder's author has
read any of it: these are a model's readings of crops, not a muṣḥaf reader's.

Two words are added to those left as printed: مِرۡفَقࣰا (18:16) with a kasrah
under its fāʾ beside the fatḥah in the two Ibn Kathīr files, and a stray ḍammah
after ٱلدَّارِ (13:42) in the Qunbul file.

### 21. What a second decoding and the single-sūrah files showed

Three further sources were set against the published tier-2 words: a second,
independent decoding of the same PDFs; islamweb's one-file-per-sūrah PDFs of
fifteen of the riwāyāt; and the KFGQPC texts. Every disagreement was settled
on the page, by the glyph outline in the file's own embedded font, the place
of the ink against the letters, and renders at 20× or more with the ink
components counted. No reading was changed on a crop read by eye: two rounds of
that had both readers confidently wrong in six groups. Each change was then
measured again by a second pass that was given both readings unlabelled.

What the table had read wrong:

- **لِلَّهِ was published لِلهِ** in ten files (about 1,350 words, with
  وَلِلَّهِ, لِّلَّهِ and فَلِلَّهِ). The mark over the لله glyph has a shaddah and
  a fatḥah over the second lām in every file. The reading was learned from the
  Qālūn and Warsh releases, which spell the word without them; the same
  outline under its number in the later font release was read correctly.
- **The waṣl sign on a lām-alef** (لَٱنفَضُّواْ, لَّٱتَّبَعۡنَٰكُمۡ, لِٱبۡنِهِۦ: eighteen
  words in each file) was dropped. An inspected entry said the alef was bare
  on the evidence of a page where the glyph is not typed.
- **لِّأُوْلِي** lacked the shaddah of its lām in eleven files (65 words).
- **A small alef with a madd sign** (Hamd2 78: أَرَٰٓيۡتَ, هَٰذَٰٓنِّ) was read as
  the letter آ, 39 words, most of them in Warsh.
- **The small alef of Hishām's أَٰءِذَا** (27 words) is typed after the second
  hamzah and drawn before it. That it is read before the hamzah is a reading
  of where the ink stands, not a measurement.
- **The hamzah of ٱلنَّبِيٓـِٔـۧنَ in the Qālūn file** (24 words) stands on a
  stroke of the line after the yāʾ and was decoded onto the yāʾ.
- **A whole word**, وَلَأَاْدۡرَىٰكُمُۥ (10:16), is one glyph in the Bazzī and
  Qunbul files and had been entered as an ornament.
- The ishmām sign of تَأۡمَ۬نَّا, the dots of يَه۬دِّي, تَع۬دُّواْ and ءَا۬عۡجَمِيࣱّ,
  the second kasrah of فَلِإِمِّهِ, the shaddah of Qunbul's ٱلصِّۜرَٰطَ, the fatḥah
  of لِيَ۬لَّا and of the final لَا۠, and some twenty single words.

`hqpb_audit.py` could not have found the first three: its notation folds
equate the forms. The folds are the comparison's blind spot and are listed in
the scratch notes of this check, not yet narrowed in the tool.

What the page prints and the text keeps, though a reader would call it a slip
(a file's name is its islamweb name):

- **A sign left off.** A wāw or another letter with no fatḥah (ونُكَفِّرُ 2:271
  in four files; ولَا, وأَنَّ, مَثلًا and some seventy more across the Qālūn,
  Warsh, Bazzī and Qunbul files; طُوى 79:16 in Dūrī and Sūsī); a missing sukūn
  (eleven words of Qunbul, قَولࣰا in Bazzī, فَٱهۡدُوهُم in Shuʿbah p446,
  تَذكُرُونَ in Warsh p577); a missing kasrah (سَلَٰسلࣰا 76:4 in Shuʿbah, Warsh,
  Abū al-Ḥārith and Dūrī ʿan al-Kisāʾī; ٱلرَّحۡمَٰن 1:3 in Qālūn); ٱللّهُ with no
  fatḥah (Hishām p450); دَكࣰا with no shaddah (18:98, Ruways and Rawḥ).
- **A sign too many.** شَٰهِدࣰًا with two tanwīn glyphs, four strokes (Qunbul
  p574); a second shaddah in مُفَصَّلࣰّا (Warsh p142); a sukūn kept from Ḥafṣ in
  عَسِيۡتُمۡ and ءَاتُوۡهُ (Qālūn pp. 40, 384); a madd sign on seven يَٰٓأَيُّهَا
  of Bazzī and on ٱلَّذِيٓ (Qālūn p50); a fatḥah hidden behind the dot of
  ءَٰاَ۬رۡبَابࣱ in six of 26 such words of Dūrī; a sukūn standing alone after
  وَتُقۡسِطُواْ (60:8, Ruways and Rawḥ), published on the alef.
- **A sign in the wrong place.** The ḍammah of يَقُولُ printed at the end of the
  page before it (Sūsī pp. 593–594: ٱلذِّكۡرٜىُٰ, then يَقُول); the dagger alef of
  لِلۡكِٰتَبِ one letter early (Warsh 21:104); the imālah dot one letter to the
  left in 23 words of Khallād; a kasrah under the small yāʾ and not under its
  letter in nine words (ٱتَّبَعَنۦِ).
- **The other form of the tanwīn.** Twelve words of Bazzī set the closed or
  the open lām-alef where the next letter calls for the other.
- **A different word.** أَيۡدِيهِمۡ with a hamzah where Warsh has the alef of
  naql (5:64); عَلَيۡهُۥ and مُبۡدِيهُۥ in Qunbul (12:104, 33:37) and ظَّهُورُهَا
  in Dūrī (6:138), where the single-sūrah file and the release agree against
  the full file.

Where the text does **not** follow the page, and a decision is open: a letter
on which the page draws two different vowels keeps one (عَلَيۡهُِمُۥ and its
like in Warsh, Qunbul, Ibn Wardān and Ibn Jammāz, فَِنِعۡمَّا; the rule is
`hqpb.doubled_vowel`, whose premise that the vowel is drawn once does not hold
for these); وَ تُصۡلِحُواْ is joined across a typed space (Khalaf p35); and the
second ـَنتُمۡ the Qālūn file prints after ءَٰا۬نتُمۡ at 56:69 and 56:72 is left
out.

The single-sūrah files are not an independent witness: they share typing
slips with the full files and are an earlier state of the same typing. The
older ones number one font's glyphs one lower than the full files do, which
accounts for nearly all of the 1,676 places where the Warsh comparison first
showed a difference. The folder kept as al-Dūrī ʿan al-Kisāʾī holds al-Dūrī ʿan Abī ʿAmr,
by its own page header; al-Kisāʾī's Dūrī has no single-sūrah files. The Rawḥ
file for sūrah 29 is sūrah 28 again.

None of this was read by a muṣḥaf reader. The judges and the second pass were
models measuring glyphs; they agree with each other and with the outlines, and
that is all that is claimed.

### 22. Each text checked against a scanned print

Every one of the twenty riwāyāt was read against a scanned printed muṣḥaf of
that riwāyah, page image against published words, by vision agents that crop
and enlarge each word they judge. Sixteen are checked against the print's main
text and four through its margin notes:

| Print (archive.org) | Main text | Margin |
|---|---|---|
| KFGQPC, HD scans of its own prints | Qālūn, Warsh, Dūrī, Sūsī, Shuʿbah | — |
| Dār al-Muhājir (Ḍamra) | Bazzī, Hishām, Abū al-Ḥārith, Khalaf, Rawḥ | Qunbul, Ibn Dhakwān, Dūrī ʿan al-Kisāʾī, Khallād, Ruways |
| Rājiḥ's muṣḥaf with the ten in the margin | Ḥafṣ | Ibn Wardān, Ibn Jammāz, Isḥāq, Idrīs |
| A Ḥafṣ muṣḥaf with Khalaf al-ʿĀshir in the margin (archive.org, 2015) | Ḥafṣ | Isḥāq, Idrīs |

Pages are matched to words by OCR (Waraqa) and voting on runs of four words;
each page is audited with its neighbours, so a page boundary that is off by a
few lines loses nothing. A first pass read, on each print, the pages holding a word the specialist
panel flagged or corrected and a spread sample of twelve to twenty more; the
full read below then took every page. Each difference is placed in one of the five layers — text,
waqf, ḍabṭ, counting, wujūh al-adāʾ — and only the first is an error: prints
of one riwāyah legitimately differ in the other four.

What it found in the text: the dagger alif dropped from ٱلۡكَٰفِرِينَ at 5:68
(Abū al-Ḥārith, Isḥāq, Idrīs), the wāw dropped from وَٱلۡيَتَٰمَىٰ at 4:8 (Khalaf),
the dagger alif misplaced in ءَأَٰمَنتُمۡ at 26:49 (five documents), and the
extra yāʾ seat the decoder read in يَٰصَٰحِبَيِ at 12:39 and 12:41 (twelve more
documents than the panel had seen). All are corrected. It also showed that a
correction decided for one document had not reached the same printed word in
another; those were carried over where the change restores a mark every reader
has, and not where it is the riwāyah's own (a ṣilah, a yāʾ al-iḍāfah, Sūsī's
idghām kabīr in قِيل لَّهُمۡ).

Where the print and our text disagree and the text was kept, the reason is in
`sources/scan-audit/adjudications.json`: a slip of the print (the madd of
لَّأٓتَيۡنَٰهُم at 4:67 in one print), the sources against the print (Hishām's
fatḥ of أَهۡلَكَنِيَ and مَعِيَ at 67:28, nquran), or a convention of the
document (اَ۬ for a changed hamzah, the yāʾ seat of Hishām's إِبۡرَٰهَىٰمَ outside
al-Baqarah, ishmām of the ṣād carried by the legend colour). One finding is in
a KFGQPC release itself: the Warsh text writes جَدَلاَ at 43:58 without the iqlāb
mīm its print has (72 of 73 such places carry it), and the Qālūn text writes
قَالْ at 17:62 with a sukūn where its print, and the Warsh release, have قَالَ;
the Warsh text drops the fatḥa and small alif of the rāʾ in فَادَّٰرَٰءْتُمْ at 2:72
and the small yāʾ its print sets over the alif of لِيَهَبَ at 19:19; the Dūrī
text omits the small wāw of Abū ʿAmr's وَأَكُونَ at 63:10, which is in its print;
the Sūsī text omits the same wāw at 63:10. It also has no imāla mark on ٱلۡكُبۡرَىٰ
at 20:23 and أَرَى at 27:20, where its print has one and the text marks the other 28
such words; that is an omission, not a wrong reading, because fatḥ in waṣl is
also a sound way for al-Sūsī (Shāṭibiyyah 335; al-Nashr 2/78). (The imāla mark of الٓر at 10:1 was listed here as a Dūrī slip.
The release has it: our tokenizer took the U+06EA at the end of a word for a
waqf sign, there and in 11:1, 12:1, 13:1, 14:1, 15:1 and 20:1. Fixed.)
A tier-1 text is published as released, so these are left, and noted here.

The scans, with identifier and checksum, are listed in
`sources/scan-audit/scans.json`; every page's result is in `results.json`.

Every page of the six prints that check the fourteen decoded texts was then
read in full: the five Dār al-Muhājir muṣḥafs and Rājiḥ's, 3,571 pages and
499,091 words of main text, with some 4,000 margin notes held against the
margin rāwī. The five KFGQPC prints, which check KFGQPC's own releases, were
then read in full as well, and a twelfth print given to Khalaf al-ʿĀshir alone
checks Isḥāq and Idrīs a second time — every page of all twelve prints,
7,145 pages and 974,751 words in all. The full read found 38 more slips: Khalaf's and Khallād's texts had each
other's reading of وَإِذ زَيَّنَ at 8:48; وَعَلَيۡهُمۡ lost its wāw at 42:16
(Khalaf); Ruways read فَسَنُؤۡتِيهِ where he reads with yāʾ at 48:10; the imāla
of بِٱلۡحُسۡنَىٰ at 53:31 was missing from all six Kūfī texts. Most of what the
agents reported was not an error in the text: a margin note our text already
follows, which the agent had assumed it did not; one of a rāwī's two wujūh; a
slip of the print, settled against nquran (Yaʿqūb's خَلۡقَهُۥ at 32:7, Hishām's
madd in لَأٓتَوۡهَا at 33:14); or the document's own spelling.

Every word was also
put through four sweeps over the whole text, each built on a fact the sources
state, and each candidate was settled against nquran.com or the KFGQPC text of
a rāwī who reads alike:

- *Consistency*: a rāwī who reads a word one way in nearly all its like places
  and another way in one or two (Rawḥ's عَلَيۡهِمۡ at 47:10 among 37 ḍamms).
- *Pairs*: one rāwī of a reader applies a rule the uṣūl give to both, the other
  does not (Qunbul's ṣilah of the mīm at 7:161, 22:49, 39:73; Khallād's imāla at
  2:194, 4:170, 20:60, 79:34, and none at 48:27, where Ḥamzah has none).
- *Groups*: one rāwī against the five others who share Ḥamzah's, al-Kisāʾī's
  and Khalaf al-ʿĀshir's rules, the fellow rāwī siding with the five (Khallād's
  dropped shaddahs, Khalaf's vowel on the yāʾ at 9:56, 10:31, 66:5, the imāla dot
  set on the alif instead of the letter in twenty-two of Khallād's words).
- *Isḥāq and Idrīs* (one document) against the Kūfī four: nothing; every
  candidate is a place where Khalaf al-ʿĀshir follows Ḥafṣ (nquran names him
  out of the idghām of لبثتم, هل, بل, and of the yāʾ of تكن and تأمرنا).

Fifty-eight corrections came from the sweeps. A candidate the sources do not
settle is left as printed: Khallād's وَيَتَّقِهۡ and his idghām kabīr at 77:5 are
each one of his two wujūh, Ibn Wardān's yāʾ in ٱلتَّلَٰقِ and ٱلتَّنَادِ is in waṣl
as KFGQPC's Warsh keeps it. The candidates and their outcome are in
`sources/scan-audit/sweep-*.json`.

How much the read misses was then measured. Two errors were planted in our
text on each of 24 pages, two pages of each print, and the pages were audited
blind with the same prompt: 38 of the 48 were reported (25 of 28 on the prints
that check the decoded texts, 13 of 20 on the KFGQPC prints). A dropped letter
is almost always caught (13 of 14), a changed vowel mostly (22 of 26), a dropped
shaddah less often (3 of 5), and a yāʾ read for a tāʾ at the start of a verb
not at all (0 of 3). The record is `sources/scan-audit/recall-test.json`.

Two checks followed from that. Every reading Quranpedia's qirāʾāt table gives
as بالياء, بالتاء or بالنون (4,284 rows) was held against the rāwī's word in our
text: 24 disagree, and one is a slip — Qunbul's تَعۡقِلُونَ at 6:32, where both
rāwīs of Ibn Kathīr read with yāʾ; the rest are one of a rāwī's two ways, or
rows of the table that contradict themselves (`yaa-taa-check.json`). That slip
had also passed the margin check: the margin list was filtered by comparing
the margin rāwī with Ḥafṣ, so a margin word whose text had slipped to Ḥafṣ's
form never reached the agents. The 101 places where the margin rāwī's letters
equal Ḥafṣ and differ from the main rāwī were then read against the margin:
99 agree with the print, and two are slips of the Qunbul document, 6:32 and
مِّنۡهُ at 22:55, which lacks Ibn Kathīr's ṣilah before حَتَّىٰ
(`hidden-margin.json`). The same filter hides 3,701 places that differ only in
signs. They were not read against the margin, which does not note most uṣūl;
each was sorted by the rule that separates the two rāwīs instead
(`hidden-vowels.json`). All but 200 follow one, 3,058 of them Khalaf's idghām
without ghunnah into wāw and yāʾ. The 200 are 144 pairs of words, and
Quranpedia's table has a row for 125: it agrees with our form in all but two,
Ruways at 2:20 (لَذَهَب بِّسَمۡعِهِمۡ) and 27:37 (قِبَل لَّهُم), where the table gives
iẓhār alone and the print's margin gives both ways, idghām first, as we have
it. The 19 without a row are mostly spellings of the tanwīn or the final yāʾ.
The check found one slip, a bare alef for ٱ in Khallād's ٱلۡأَنۡهَٰرُ at 2:25, and the
ring read wrong described next.

**Two rings.** The documents draw two rings: a slanted one with a tail over a
letter never read (قَالُواْ, U+0652) and an upright oval over an alef read only in
pause (أَنَا۠, U+06E0). Three glyphs that draw the first (HQPB4 24, MSH-Quraan1 49
and 50) had been read as the second. Told apart by outline, they now read
U+0652: Khallād's ٱلرَّسُولَاْ (33:66) and قَوَارِيرَاْ (76:15), which Ḥamzah reads without
the alef in both cases, and سَلَٰسِلَاْ (76:4) in nine documents, as the KFGQPC Ḥafṣ and Bazzī
releases have it. The documents are not consistent themselves. They set the
tailed ring over the hāʾ of يَتَسَنَّهْ (2:259) and ٱقۡتَدِهْ (6:90) in some files and
the oval in others for one reading, and Dūrī's and Khallād's have one of each at
33:66 and 33:67. The sign is a convention of the ḍabṭ, so the text keeps what each prints.

**The open cases.** The 168 questions prepared for reviewers, and the questions
these docs had left open, were each decided on 2026-12-22 from the books of the
ṭarīq, the tables and the page (`open-cases.json`). The rulings are by AI
agents; no scholar has confirmed them, and the review site still asks. All 40
sampled panel decisions held. One earlier correction was wrong and is
withdrawn in six texts: the imālah dot on بِٱلۡحُسۡنَى at 53:31, before ٱلَّذِينَ, where
the alef drops and imālah is for pause only. The review and the sweeps that
followed it added 78 corrections: a madd sign left on the separated madd in 40
words of readers who only shorten it, a fatḥah left beside the imālah dot, a
dot one letter late, and single words such as أَرَهۡطِيٓ for Hishām (11:92),
يَطۡمُثۡهُنَّ for Dūrī ʿan al-Kisāʾī (55:56) and لَّأٓتَيۡنَٰهُمُۥ in four texts (4:67). It
also found that the decoder's rule for a doubled vowel gave Qunbul بِأَنَّهِمُۥ at
17:98, which no one reads; that is fixed in the rule.

On 2026-12-24 the texts were checked against the Shāṭibiyyah and the Durrah:
where a verse asked for a change that a text lacks, or a text had one that no
verse supports, the page was looked at. One AI agent proposed 118 changes and a
second judged each from the page and the books before it read the proposal. They
are marks the typist forgot (the shaddah of Khalaf's idghām, the dot of
ٱلدُّنۡيٜا at 59:3), marks left from the Ḥafṣ text (the madd sign on a separated
madd, the shaddah of مَّرِيضًا at Warsh 2:185), and Warsh's naql at 13 places. Five
earlier corrections are withdrawn: كَلِمَةُ at 7:137 is what the pages of Warsh,
Ibn Wardān and Ibn Jammāz print, and at 40:26 the correction left the wāw twice
in Dūrī and Sūsī, where the space typed after it is now joined by the decoder's
table. No scholar has confirmed these changes. Left as printed: 24 words of
Qālūn and Dūrī that have the rāwī's less common way.

In all, `corrections.json` holds 861 corrections over the twenty documents —
505 decided by the panel, 66 carried to identical words in other documents, 38
from the scans (6 in the first pass, 32 in the full read), 58 from the sweeps,
3 from the checks above, 78 from the open cases and 118 from the check against
the poems, less the five withdrawn; 726 slips of the documents and 135 decoder
errors.

