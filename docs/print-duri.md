# The printings of the Dūrī muṣḥaf

KFGQPC has set the Dūrī muṣḥaf more than once, and its printings do not end
the same āyāt. `data/mushaf/duri.json` is one of them: the 2022 package
`UthmanicDouri V20.docx`. This page is about the others, published as layers
over the same words (`docs/format.md`, *Print layers*).

| file | what it is | āyāt | 67:9 «نذير» |
|---|---|---|---|
| `data/mushaf/duri.json` | the 2022 package | 6,217 | not an āyah end |
| `data/print/duri-1436.json` | the printing of 1436H, from a scan | 6,217 | not an āyah end |
| `data/print/duri-1443.json` | the printing of 1443H, from its artwork | 6,218 | an āyah end |

Each file holds one layer: `ayah_starts`, with `surahs`. The words are
`duri.json`'s and are pinned by count and SHA-256.

**Both files are provisional.** Each carries `provisional` with the reason,
and `manifest.json` lists them under `provisional`, not `normative`. See
*Limits*.

## Which printing is which

Each book prints its year in the medallion on its last page: «تم طبع هذا
المصحف الشريف في مجمع الملك فهد … عام ١٤٣٦هـ» in the scan, and «عام ١٤٤٣هـ» in
`douri-1.pdf`. Both carry the same decision of the review committee, dated
25/2/1434, so the year of printing is the only name that tells them apart.

The 1443H layer was read through the publisher's artwork bundle,
`Douri-1443.zip`, as [quran-svg](https://github.com/quran-ws/quran-svg) traces
it. The bundle has no colophon. That it is the printing whose colophon says
1443 rests on its name and on the pages compared with `douri-1.pdf`.

## What differs

A printing has to take a side at six words, and these two take the same side
at five:

| point (Kūfī number) | word | 1436H | 1443H |
|---|---|---|---|
| 3:92 | تحبون | counted | counted |
| 3:97 | مقام إبراهيم | not counted | not counted |
| 37:167 | ليقولون | counted | counted |
| 67:9 | نذير | **not counted** | **counted** |
| 80:24 | طعامه | counted | counted |
| 81:26 | تذهبون | counted | counted |

So the two differ at one word, and from there to the end of sūrah 67 the
1443H numbers are one higher. These are the six points at which Abū Jaʿfar
and Shayba differ. `docs/known-issues.md` §1 has what al-Dānī says of them,
and how the printings name their count. Neither printing says why it chose
as it did at 67:9.

The count a printing **states** is another matter. The 1443H introduction
states 6,214 and its pages carry 6,218. The 1436H introduction states 6,217
and its pages carry 6,217.

## How each was read

Neither was read word by word. The base's āyah starts were taken as the
candidate list, and each print was held against it in two ways.

**Every page.** `page-check.csv` in each evidence folder has one row per page.

- 1443H: the āyāt that quran-svg v1.1.1 lists with a marker on each page were
  compared with the āyāt the base ends on that page. 6,218 markers. The same,
  sūrah and number, on 601 pages; one more on page 562; the same count with
  sūrah 67 numbered one higher on pages 563 and 564.
- 1436H: the markers on each page of the scan were counted by matching the
  marker's ornament. The base's count on 598 of pages 3 to 604, and one fewer
  on four, where a printed marker was missed. Those four and pages 1 and 2
  were counted by eye. 6,217 markers.

**The six points.** Each was read on the page in both printings, and so were
pages 531 and 562 whole. For 1443H they were read in `douri-1.pdf` as well as
in the artwork, because quran-svg redraws the markers.

`ayahs.csv` says which of these proves each āyah: `number-on-page`,
`count-on-page`, `count-by-eye` or `eye`.

## Limits

- **«Read» means by a vision model, not by a person.** The six points were
  read by two separate runs, which agree. No person has checked these pages.
- **The page check does not fix a word.** It shows that a page ends the same
  āyāt as the base, by number (1443H) or by count (1436H). The word an āyah
  ends at was read at the six points and on two pages. For the other 6,173
  āyāt of each file it is the base's.
- **The 1443H page check rests on quran-svg's list of markers**, which is that
  project's reading of the artwork. It was not run on the pages of
  `douri-1.pdf`.
- **The 1436H counts cannot be rebuilt from here.** The scan and the matching
  script are not committed; the counts are, in `page-check.csv`.
- **No layout.** Page starts, line starts and waqf signs were not read, and
  the files do not have them. The lines are not the base's. The 1436H
  printing is another line setting altogether: of the pages read, 452, 531
  and 585 break elsewhere. The 1443H artwork breaks elsewhere on pages 531
  and 562.
- **The printing of 1429H is not here.** Its colophon says 1429, and it is set
  on other pages: al-Mulk opens on its page 477, not 562. Nothing above
  transfers to it. It counts 67:9.

These files become normative when a person has confirmed the six points and
the colophon in each print, and the 1443H page check has been run on the
print's own pages.
