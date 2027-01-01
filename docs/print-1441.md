# The 1441H Madinah muṣḥaf (KFGQPC V4): page starts, line starts, waqf signs

`data/print/hafs-1441.json` says where this edition starts its pages and lines,
and which waqf signs it prints. It holds **no words**. Its positions point into
the 77,432 words of `data/mushaf/hafs.json`, which are unchanged. It has the
same form as the [1405H layer](print-1405.md).

- Against the current Ḥafṣ: `data/reports/hafs-1441-differences.md`.
- Against the 1405H edition: `data/reports/hafs-1441-vs-1405.md` and `.csv`.

## What was read

Not scans. The pages are the King Fahd Complex's vector artwork as SVG, cut into
words and signs in [quran-svg-elements](https://github.com/quran-ws/quran-svg-elements).
The bundle, its SHA-256 and its commits are in
`sources/prints/hafs-1441/print.json`. The pages are not committed here and the
build does not read them.

The name «1441H» is the name the source gives. The pages carry no closing page,
so no year of printing and no date of a committee decision was read, and
`edition.approved` is empty.

## How it was read

| layer | published | proved by both measures | looked at on the drawing | unproved |
|---|---|---|---|---|
| page starts | 604 | from the line starts | from the line starts | 0 |
| line starts | 8,820 | 8,820 | 2 (where the text package differs) | 0 |
| waqf signs | 4,272 | 4,260 | 12 | 0 |

**Line starts** are found from the outlines, without the file's line labels, in
two ways: by the baseline that holds each word's ink, and by the place where the
next word in reading order jumps back to the right. Both give the same 8,820,
and they are the labelled ones. The same pass shows that every line runs from
right to left.

**Waqf signs** are named in the file. Each was compared by shape with the median
outline of its kind and of the others, and checked to stand over its own word.
*Looked at* means a vision model compared the drawing, not a person.

**Signs without a name** were searched for twice: among all other outlines, and
in the drawing of every page. No waqf sign was found beyond the named ones. The
saktah sīn has the shape of the letter sīn and only the first search covers it.

Both checks were tested with planted faults, and all were found. The details and
thresholds are in `print.json`, under `method`.

## Two line starts that differ from the text package

| page | line | this edition starts at | the package starts at |
|---|---|---|---|
| 345 | 8 | 23:50:2 | 23:50:3 |
| 577 | 4 | 74:53:3 | 74:53:4 |

The package's lines were inferred from the Complex's text release. The drawing
is as above, and so is the Complex's PDF of the medium size printed in 1440H
(`wasat39`, both pages looked at). `data/mushaf/hafs.json` now takes its lines from
this edition, so the two files agree.

## The comparison with 1405H

Pages, lines and waqf signs are compared from the two published layers. The rows
of the sūrah names and basmalahs are the rows that `lines.csv` leaves free, and
they were checked against the drawings of both editions.

**Āyah numerals.** In 1405H a numeral can open a line, after its last word
ended the line before: 566 do, and none in 1441H. Five of them on page 24, three
on page 6 and one on page 454 were looked at in a scan of the 1405H print; all
stand as the drawing has them.

The saktah, sajdah and ۞ signs are in neither layer of `data/print/`. The sajdah signs and ۞ of every
muṣḥaf are in `data/layers/`, read from its own pages (`sources/signs/`). Here they, and the numerals, are read
from the drawings of both editions into `marks.csv` and `marks-1405.csv`; a sign's row and the
words beside it are taken from where it is drawn. **For 1405H these come from
its drawings in quran-svg-elements, not from the scans**, so they are weaker
evidence than the 1405H layer itself. A sajdah line is listed with the words that
it covers by more than half.

## Limits

- The words and the cut of the drawing into words come from quran-svg-elements.
  The layer checks where the words stand, not that each outline belongs to its
  word.
- The line table of quran-svg-elements came from QUL's V4 layout. The line starts
  were found again from the outlines, but the two are not independent sources of
  the print.
- The Complex's original vector files were not compared.
- Absent from the layer: letters and vowels, sajdah, saktah, ۞, ḥizb and juz.
  ۩, the sajdah line and ۞ of this print are in
  `data/mushafs/hafs-kfgqpc-1441.json`, with the evidence in `sources/signs/`.

## Use

As for the [1405H layer](print-1405.md#use), with `data/print/hafs-1441.json`.
