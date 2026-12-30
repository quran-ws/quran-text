# Hafs 1405 Modified

This is the font of the King Fahd Complex, **KFGQPC HAFS Uthmanic Script 3.0**, in
which quran-ws changed five signs. Every modified sign is taken from the printed Madinah
muṣḥaf approved in 1405H, published by the King Fahd Complex. The font has no sign from any
source other than the Complex.

> هذا خط حفص الصادر عن مجمع الملك فهد لطباعة المصحف الشريف، عدّلت فيه quran-ws خمس
> علامات. كل علامة معدّلة مأخوذة من مصحف المدينة المطبوع بإصدار المجمع، المجاز سنة 1405هـ،
> ولا توجد في الخط أي علامة من مصدر غير المجمع.

The font is `data/print-fonts/Hafs1405Modified-v-0.1.ttf`, and `print_font` of the
muṣḥaf `hafs-kfgqpc-1405` names it.

The unmodified original is `data/fonts/UthmanicHafs-v-3.0.ttf`. It stays the font
of the Ḥafṣ text in this repository. The modified font is a second, optional one,
for showing the signs as the Madinah muṣḥaf approved in 1405H prints them.

## What changed

![The original and the modified signs side by side](preview.png)

| Sign | Where | Original | Modified | Glyph |
|---|---|---|---|---|
| Imālah (U+065C) | 11:41 | filled dot | hollow diamond | `down` |
| Ishmām (U+06EC after mīm) | 12:11 | filled dot | hollow diamond | `gly032` |
| Three waqf dots (U+06DB) | 12 words | diamond-shaped dots | round dots | `uni06DB`, and `uni06DB.calt`, which is built from it |
| Ḥizb star (U+06DE) | 199 places | flower of separate petals | star of the print, at its printed size | `uni06DE` |
| Sajdah sign (U+06E9) | 15 places | solid inside | ruled lines inside, at its printed size | `uni06E9` |

Three more things differ:

- **Two widths.** The ḥizb star is 2047 units wide instead of 1168, and the
  sajdah sign 1628 instead of 1000. A line that holds one of them can break at
  another word.
- **The name.** The family is `Hafs 1405 Modified`, version 0.1, so that nobody
  takes it for the original.
- **The digital signature.** It is removed, because it vouches for the original
  file only.

`changes.json` holds every removed and added outline and both widths.

## What did not change

- **The text.** Both fonts show the same characters. No word in `data/` changes.
- **The letters.** Every letter and every other sign has its original drawing.
- **The tashīl sign at 41:44.** It uses the same character as the ishmām sign
  (U+06EC), and the print has a filled dot there too, so it stays a filled dot.
- **The layout.** The character table and the joining and positioning rules are
  the original's. Every word gets the same glyphs in the same places.
- **The owner's notices.** The copyright, manufacturer, designer and licence
  records inside the font are the Complex's, untouched.

`conformance/modified_font_test.py` checks all of this.

## Where the new shapes come from

quran-ws traced them from a scan of a printed copy of the Madinah muṣḥaf approved in
1405H, printed at the King Fahd Complex. The scan is not in this repository. The two
enlarged signs were measured against the alif on the same printed line.

## Build it

```sh
pip install -r conformance/requirements.txt
python3 fonts/hafs-1405-modified/build.py
```

The script reads the original and `changes.json` and writes the same file on
every run.
