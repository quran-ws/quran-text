# The printings of the Dūrī muṣḥaf

KFGQPC has set the Dūrī muṣḥaf more than once, and its printings do not end
the same āyāt. `data/mushaf/duri.json` is one of them: the 2022 package
`UthmanicDouri V20.docx`. This page is about the others, published as layers
over the same words (`docs/format.md`, *Print layers*).

| file | what it is | āyāt | 67:9 «نذير» |
|---|---|---|---|
| `data/mushaf/duri.json` | the 2022 package | 6,217 | not an āyah end |
| `data/print/duri-1436.json` | the 1436H printing, from a scan | 6,217 | not an āyah end |
| `data/print/duri-1443.json` | the 1443H artwork, `Douri-1443.zip` | 6,218 | an āyah end |

Each file holds one layer: `ayah_starts`, with `surahs`. The words are
`duri.json`'s and are pinned by count and SHA-256.

## What differs, and why

All of these follow First Madani (المدني الأول). That count reaches us through
two men, Abū Jaʿfar and Shayba, who differ at six points, and a printing takes
a side at each:

| point (Kūfī number) | word | 1436H | 1443H |
|---|---|---|---|
| 3:92 | تحبون | counted | counted |
| 3:97 | مقام إبراهيم | not counted | not counted |
| 37:167 | ليقولون | counted | counted |
| 67:9 | نذير | **not counted** | **counted** |
| 80:24 | طعامه | counted | counted |
| 81:26 | تذهبون | counted | counted |

So the two printings differ at one word, and from there to the end of sūrah 67
the 1443H numbers are one higher. Neither printing says why it chose as it
did. `docs/known-issues.md` §1 has the classical sources.

The count a printing **states** is another matter. The 1443H introduction
states 6,214 and its pages carry 6,218.

## How each was read

Neither was read word by word. The base's āyah starts were taken as the
candidate list, and each print was held against it in two ways.

**Every page.** For the 1443H artwork, the āyah numbers that
[quran-svg](https://github.com/quran-ws/quran-svg) v1.1.1 lists on each page
were compared with the āyāt the base ends on that page: the same on 603 pages,
and one more on page 562. For the 1436H scan, the markers on each page were
counted by matching the marker's ornament: the base's count on 598 of 602
pages, and one fewer on four, where a printed marker was missed. Those four
and pages 1 and 2 were looked at.

**The six points.** Each was read on the page, in both printings. So were
pages 531 and 562 whole.

`ayahs.csv` says which of these proves each āyah: `number-on-page`,
`count-on-page` or `eye`.

## Limits

- **«Read» means by a vision model, not by a person.** No person has checked
  these pages.
- **The page check does not fix a word.** It shows that a page ends the same
  āyāt as the base, by number (1443H) or by count (1436H). The word an āyah
  ends at was read at the six points and on two pages. Everywhere else it is
  the base's.
- **The years are not from the books.** No page read prints a year of
  printing. 1443 is the name of the publisher's bundle; 1436 is the year the
  scan is cited under in
  [qiraat-ayah-map#10](https://github.com/quranpedia/qiraat-ayah-map/pull/10).
  Both carry the same review decision, dated 25/2/1434.
- **No layout.** Page starts, line starts and waqf signs were not read, and
  the files do not have them. The lines are known to differ from the base's:
  page 562 in the 1443H artwork, page 531 in both.
- **The 1429H printing is not here.** It is set on other pages (al-Mulk opens
  on its page 477), so nothing above transfers to it. It counts 67:9.
