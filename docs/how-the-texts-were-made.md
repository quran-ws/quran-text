# How the twenty riwāyāt were made and audited

This dataset publishes the ten qirāʾāt by their twenty rāwīs, the readings of
the Shāṭibiyyah and the Durrah, as Unicode text on one shared word index. Seven
texts are KFGQPC's own data releases. The other thirteen are decoded from the
islamweb documents, corrected from the qirāʾāt sources, and every one of the
twenty was read page by page against a scanned printed muṣḥaf of its own
riwāyah.

This page explains how, step by step. The decisions themselves are in the
repository: `sources/islamweb/corrections.json` (every correction and its reason)
and `sources/scan-audit/` (every scanned page's result and every decision taken
on it). `docs/known-issues.md` §17 and §22 give the short form.

## The whole process

```mermaid
flowchart TD
    A[KFGQPC releases<br/>7 riwāyāt] --> D
    B[islamweb documents<br/>19 PDFs in HQPB fonts] --> C[Decode glyph by glyph]
    C --> D[Align every riwāyah<br/>on one word index<br/>77,434 words]
    D --> E[Explain each difference from Ḥafṣ<br/>uṣūl layer]
    E -->|unexplained| F[Candidate errors<br/>grouped into families]
    F --> G[Panel of qirāʾāt specialists<br/>+ your review]
    G --> H[corrections.json]
    H --> I[Build: apply, list, check]
    I --> J[Read every page<br/>of 12 scanned prints]
    I --> K[Sweep every word<br/>4 sweeps]
    J -->|slip found| H
    K -->|slip found| H
    J --> L[Decisions recorded<br/>sources/scan-audit/]
    K --> L
    I --> M[Tests: pipeline +<br/>6 library languages]
```

The loop matters: the scans and the sweeps found slips that the panel had not
seen, and each one went back into `corrections.json` and through the build
again, where the same checks applied to it.

## 1. The sources

| What | Role | Where |
|---|---|---|
| KFGQPC data releases | the seven tier-1 texts, published as released | `sources/` |
| islamweb documents | the thirteen decoded texts, and a second text of the other six | `sources/islamweb/<slug>/` |
| Quranpedia database | the qirāʾāt table (`ayah_qiraas`) and its books | local copy of the full database |
| nquran.com | every reading of every rāwī, all 6,236 āyāt | fetched pages |
| Difference tables | e.g. the Ḥafṣ–Dūrī table | adjudication only |
| KFGQPC introductions | what each sign means in each of KFGQPC's muṣḥafs | quranpedia.net, OCR |
| Scanned printed muṣḥafs | the page-by-page audit | archive.org, `sources/scan-audit/scans.json` |

The sources play different parts. A source that lists readings (Quranpedia,
nquran.com, a difference table) decides a word once it is flagged, but it does
not find the slip: measured on the six riwāyāt where both KFGQPC and islamweb
publish a text, the tables fired as often on KFGQPC's trusted text as on the
decoded one. A second text of the same riwāyah, and a printed page, find slips.
So the readings sources are the judge, and the texts and prints are the
detectors.

## 2. Decoding the documents

The islamweb documents are Word files printed to PDF with KFGQPC's HQPB fonts.
The PDF holds glyph numbers, not letters. The decoder reads the glyph stream
page by page and maps each glyph to Unicode through a table
(`sources/islamweb/decoder/table-v1.json`).

```mermaid
flowchart LR
    P[PDF page] --> G[glyph stream<br/>glyphs.json.gz] --> T{decoder table}
    T -->|known glyph| U[Unicode letters and marks]
    T -->|unknown glyph| R[read from a rendered crop<br/>inspected.json] --> T
    U --> W[words, āyāt, sūrahs]
```

The table is learned by aligning the decoded words against the KFGQPC text of
the same riwāyah. Glyphs that alignment cannot settle (about a hundred and
twenty) were read by eye from rendered crops, and each reading is recorded with
the page and word it came from. The decoder still made some mistakes, such as
an extra yāʾ seat in يَٰصَٰحِبَيِ and a doubled small yāʾ of ṣilah in غَيۡرِهِۦ. The
later stages found them, and they are corrected as `decoder_error`.

## 3. One word index

Every riwāyah is cut into words and aligned on one index, so the same number
names the same word in all twenty texts. The index follows the quran-text
segmentation. A word that one document prints as two (لَّوۡ مَا at 15:7) is joined
back, and a word printed joined to its neighbour (وَأَلَّوِ at 72:16) is split. Each
of these is listed in the file's `resegmentation`.

```mermaid
flowchart LR
    subgraph Ḥafṣ
      h1[قَالَ] --- h2[رَبُّكَ]
    end
    subgraph Qunbul
      q1[قَالَ] --- q2[رَبُّكَ]
    end
    subgraph Warsh
      w1[قَالَ] --- w2[رَبُّكَ]
    end
    n1((n = 1041)) -.-> h1 & q1 & w1
    n2((n = 1042)) -.-> h2 & q2 & w2
```

(Numbers here are illustrative.) The index has 77,434 numbers. A rāwī who does
not have a word at a number (where the codices differ) is listed as missing
there.

## 4. Explaining every difference from Ḥafṣ

Most of what makes one riwāyah differ from another is rule, not word: ṣilah of
the mīm al-jamʿ, imāla, idghām, the treatment of the hamzah, the yāʾāt. The
uṣūl layer takes each word where a rāwī differs from Ḥafṣ and asks what
explains it.

```mermaid
flowchart TD
    X[word differs from Ḥafṣ] --> R1{a rule of this rāwī?<br/>ṣilah, imāla, idghām,<br/>hamzah, yāʾāt …}
    R1 -->|yes| OK1[explained by rule]
    R1 -->|no| R2{the document's colour<br/>says 'differs from Ḥafṣ'?}
    R2 -->|yes| OK2[explained by the document]
    R2 -->|no| R3{a farsh table gives<br/>this rāwī a reading here?}
    R3 -->|yes| OK3[explained by farsh]
    R3 -->|no| C[candidate error]
    X --> D{a vowel or sukūn lost<br/>with nothing in its place?}
    D -->|yes| C
```

One guard matters: a vowel or sukūn that simply disappears is never explained by
a table or a colour, since no reading drops a vowel. A bare letter still counts
as a sākin in context: a nūn before an ikhfāʾ letter, a letter before a shaddah
in idghām, a madd letter.

The colours follow each document's own printed legend
(`docs/format.md`, *Colours*). The legends differ between documents, and a
colour a document's legend does not name says so.

## 5. The specialist panel

The candidates were grouped into families, one kind of change, such as "kasra
dropped under the hamzah of إِلَّا", across all the documents. Each family went to a
specialist agent for its qirāʾah, with the sources in hand: the Quranpedia
database and its books, nquran.com, the KFGQPC release of a rāwī who reads
alike, and the printed page. Contested families went to a chair. You reviewed
families on a shared review page, and your verdicts were taken in.

Each decision is one of:

| Verdict | Meaning | What happens |
|---|---|---|
| `document_slip` | the page prints it wrong | corrected |
| `decoder_error` | the page is right, the decoder read it wrong | corrected |
| `dabt_only` | the document's own notation for the same reading | left as printed |
| `wajh` | one of the rāwī's accepted wujūh | left as printed |
| `correct` | the reading is right | left as printed |

The panel decided 505 corrections.

## 6. Applying corrections in the build

Corrections live in `sources/islamweb/corrections.json`, one list per
document. The build applies a correction only to a unique word: the word with
both neighbours, else with one, else alone. A decision that matches nothing, or
two decisions on one word, fails the build. Each muṣḥaf file lists its
corrections with the document's printed form kept, and the printed-text check
still compares every other word with the document character for character.

```json
{ "position": 15061, "number": 15062, "ref_hafs": "5:68:30",
  "printed": "ٱلۡكَفِرِينَ", "corrected": "ٱلۡكَٰفِرِينَ",
  "kind": "document_slip", "layer": "text" }
```

Only the text is corrected. The five layers of a printed muṣḥaf are kept
apart, and four of them belong to the print:

```mermaid
flowchart LR
    T[Text<br/>letters and vowels<br/>of the reading] --- W[Waqf<br/>stop signs] --- D[Ḍabṭ<br/>how a reading is marked] --- C[Counting<br/>where āyāt end] --- A[Wujūh al-adāʾ<br/>and their symbols]
    style T stroke-width:3px
```

Two prints of the same riwāyah legitimately differ in waqf, ḍabṭ, counting and
adāʾ. A difference there is recorded and not corrected.

## 7. Reading every page of a scanned print

Each riwāyah was read against a printed muṣḥaf of its own riwāyah, found on
archive.org. Reading a page means comparing the image with the published words,
one word at a time.

```mermaid
flowchart TD
    S[scanned PDF] --> O[OCR every page<br/>Waraqa] --> M[match pages to words<br/>voting on runs of 4 words]
    M --> P[page image + our words<br/>+ the next and previous page]
    P --> V[vision agent reads the page<br/>crops and enlarges each doubtful word]
    V --> L{difference?}
    L -->|text| E[text error → decide]
    L -->|waqf, ḍabṭ,<br/>counting, adāʾ| N[counted, not an error]
    V --> MG[margin notes held against<br/>the second rāwī]
```

The OCR is used only to find which words are on which page; it normalises the
ʿUthmānī spelling too much to compare letters. The comparison itself is
visual, at 200 dpi with crops enlarged further.

Twelve prints cover the twenty rāwīs. Where a print has the second rāwī of the
reader in its margin, that rāwī is checked against the margin notes, and where
the margin is silent, against the main text.

| Print | Main text | Margin | Pages |
|---|---|---|---:|
| Dār al-Muhājir (Ḍamra), al-Bazzī | al-Bazzī | Qunbul | 604 |
| Dār al-Muhājir (Ḍamra), Hishām | Hishām | Ibn Dhakwān | 602 |
| Dār al-Muhājir (Ḍamra), Abū al-Ḥārith | Abū al-Ḥārith | al-Dūrī ʿan al-Kisāʾī | 602 |
| Dār al-Muhājir (Ḍamra), Khalaf | Khalaf | Khallād | 602 |
| Dār al-Muhājir (Ḍamra), Rawḥ | Rawḥ | Ruways | 602 |
| Rājiḥ's muṣḥaf of the ten | Ḥafṣ | Ibn Wardān, Ibn Jammāz, Isḥāq, Idrīs | 559 |
| Ḥafṣ with Khalaf al-ʿĀshir in the margin | Ḥafṣ | Isḥāq, Idrīs | 604 |
| KFGQPC, Qālūn | Qālūn | | 604 |
| KFGQPC, Warsh | Warsh | | 559 |
| KFGQPC, al-Dūrī | al-Dūrī | | 603 |
| KFGQPC, al-Sūsī | al-Sūsī | | 602 |
| KFGQPC, Shuʿbah | Shuʿbah | | 602 |
| **All** | | | **7,145** |

The read covered 974,751 words of main text and about 5,300 margin notes.

### Deciding what a reader reports

A reading agent can be wrong, and a print can be wrong. So nothing an agent
reports goes into the text on its word alone. Every reported difference was
settled against the sources and recorded in `adjudications.json` as one of:

```mermaid
flowchart TD
    R[agent reports a difference] --> Q1{does our text already<br/>have what the page shows?}
    Q1 -->|yes| N1[no error<br/>the agent misread or assumed]
    Q1 -->|no| Q2{what do nquran.com and<br/>the other sources say?}
    Q2 -->|our text is the reading| N2[kept<br/>slip of the print]
    Q2 -->|the page is the reading| Q3{tier-1 KFGQPC text?}
    Q3 -->|no| FIX[corrected<br/>corrections.json]
    Q3 -->|yes| DOC[kept as released<br/>noted in known-issues §22]
    Q2 -->|both are wujūh| N3[kept<br/>one of the rāwī's wujūh]
    R --> Q4{only notation, waqf,<br/>counting or adāʾ?}
    Q4 -->|yes| N4[kept<br/>convention of the print]
```

The agents' most common mistake was on the margin. Where our text already had
the margin's reading, the word was not in the agent's list of differences, and
the agent assumed our text read like the main text. Checking each such report
against the data showed that our text followed the margin in every case.

## 8. Sweeping every word

The scans read every page, and four sweeps then looked at every word of the
text, each built on a fact the sources state.

```mermaid
flowchart LR
    subgraph consistency
      c1[a rāwī reads this word<br/>one way in 37 places] --> c2[and another way in 1]
    end
    subgraph pairs
      p1[Khalaf applies a rule<br/>that Ḥamzah's uṣūl<br/>give both rāwīs] --> p2[Khallād does not]
    end
    subgraph groups
      g1[five Kūfī rāwīs agree] --> g2[the sixth differs,<br/>and his fellow rāwī<br/>sides with the five]
    end
    subgraph one-document
      i1[Isḥāq and Idrīs<br/>share one document] --> i2[checked together against<br/>the Kūfī four]
    end
```

Each candidate was settled against nquran.com or a KFGQPC text that reads
alike. A candidate that turned out to be the rāwī's own reading was left alone;
for example, Hishām's iẓhār at «هل تستوي» in al-Raʿd is his known exception, and
Sūsī's bare lām in قِيل لَّهُمۡ is his idghām kabīr. The sweeps produced 58
corrections.

## 9. What came out

| Source of the correction | Count |
|---|---:|
| Specialist panel | 505 |
| Carried to identical words in other documents | 66 |
| Scans (first pass and full read) | 38 |
| Sweeps | 58 |
| Checks after the recall test (yāʾ/tāʾ table check, hidden margin places) | 3 |
| Review of the open cases | 78 |
| Check against the two poems | 118 |
| Withdrawn in that check | −5 |
| **All** | **861** |

726 are slips of the documents and 135 are decoder errors.

A blind test then measured the scan read: 48 errors planted on 24 pages, 38
reported. It missed every yāʾ/tāʾ swap, which led to the two checks in the
table; see `docs/known-issues.md` §22. A correction carried
from one document to another was applied only where it restores a mark every
reader has. A ṣilah, a yāʾ al-iḍāfah or an idghām kabīr is the rāwī's own, and
is never carried.

The seven KFGQPC texts are not corrected, because the format promises each is
its release codepoint for codepoint. Where a release departs from its own print
(eight places, such as قَالْ at 17:62 in Qālūn), the departure is listed in
`docs/known-issues.md` §22.

## 10. How it is checked

- The build runs its own checks: every word round-trips to its source, every
  published file spells its document exactly (corrected words compared as
  printed), every decided correction is applied once, and no codepoint the
  source wrote is dropped. The current build has 0 findings.
- The pipeline's tests (149) and the reader libraries' tests in Python,
  JavaScript, Dart, PHP, Kotlin and Swift pass.

## Reproducing a decision

Every decision can be traced from the text back to its reason:

1. Find the word's number in `data/word-index.json`; the muṣḥaf file's `numbering`
   says which of its words that is.
2. Look it up in the muṣḥaf file's `corrections` for the printed form and the
   reason.
3. For scan findings, look up the page in `sources/scan-audit/results.json` and
   the decision in `adjudications.json`. The scan itself is named, with its
   archive.org identifier and checksum, in `scans.json`.
