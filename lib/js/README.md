# @quran.ws/text: Quran text for JavaScript, and as JSON

The full Arabic Quran text in Uthmani script, as JSON and as a JavaScript library
that works offline. Hafs is in the package. Shubah, Warsh, Qalun, Duri, Susi and
Bazzi load from a file. Each text has its surahs, ayahs, waqf marks, a search, and
the pages and lines of its printed mushaf (King Fahd Complex, KFGQPC).

```sh
npm install @quran.ws/text
```

```js
import { Mushaf } from "@quran.ws/text";

const hafs = await Mushaf.hafs();
hafs.ayah(112, 1).text        // "قُلۡ هُوَ ٱللَّهُ أَحَدٌ"
hafs.page(42).ayahs[0].key    // "2:253"
```

ESM, no dependencies, TypeScript declarations included. Works in Node, the
browser and React Native.

## Which package do I need?

| You want to | Package |
|---|---|
| get the Quran text, or a JSON file of it, in seven riwayahs | [`@quran.ws/text`](https://www.npmjs.com/package/@quran.ws/text) |
| show mushaf pages in a web app | [`@quran.ws/engine`](https://www.npmjs.com/package/@quran.ws/engine) |
| show mushaf pages in React Native | [`@quran.ws/qvp-react-native`](https://www.npmjs.com/package/@quran.ws/qvp-react-native) |
| find the tajweed rules in a text, or colour it as HTML | [`@quran.ws/tajweed`](https://www.npmjs.com/package/@quran.ws/tajweed) |
| show ayahs with coloured tajweed in React | [`@quran.ws/tajweed-react`](https://www.npmjs.com/package/@quran.ws/tajweed-react) |
| convert ayah numbers between Hafs and other riwayahs | [`@quran.ws/qiraat-ayah-map`](https://www.npmjs.com/package/@quran.ws/qiraat-ayah-map) |
| play recitations, with the time of each ayah and word | [`@mp3quran/sdk`](https://www.npmjs.com/package/@mp3quran/sdk) |
| read translations, tafsir and other content from an API | [`@quranpedia/api`](https://www.npmjs.com/package/@quranpedia/api) |

## Only need a file?

[text.quran.ws](https://text.quran.ws) has the same text as a file, with no
package and no key:

```js
const url = "https://text.quran.ws/download?edition=hafs&format=json";
const { ayahs } = await (await fetch(url)).json();
ayahs[0]   // { surah: 1, ayah: 1, text: "…" }
```

`edition` is `hafs`, `shubah`, `warsh`, `qalun`, `duri`, `susi` or `bazzi`.
`format` is `json`, `csv`, `sql`, `xml`, `txt` or `md`.

## Warsh, Qalun and the other riwayahs

```js
import { AyahMap, Mushaf } from "@quran.ws/text";

const file = async (path) =>
  (await fetch(`https://text.quran.ws/files/${path}`)).json();

const hafs = await Mushaf.hafs();
const warsh = Mushaf.fromJson(await file("mushaf/warsh.json"));
hafs.ayah(2, 255).to(warsh).key    // "2:253-254": one ayah in Hafs, two in Warsh

const map = AyahMap.fromJson(await file("ayah-map.json"));
map.convert(2, 255, "warsh")       // { surah: 2, ayah: 253, ayahLast: 254, relation: "split" }
```

In Node, `Mushaf.load(path)` and `AyahMap.load(path)` read the same files from
the disk.

## What the library can do

```js
const m = await Mushaf.hafs();

m.ayah(2, 255).text                                            // plain words
m.ayah(2, 255).render({ marks: true, ayahMarks: true })      // with waqf marks and ۝٢٥٥
m.page(3).render({ marks: true, ayahMarks: true, lines: true })
m.surah(112).ayahs                                               // [Ayah, …]
m.juz(30).firstAyah.key                                        // "78:1"
m.hizb(60).firstAyah.key                                       // "87:1"
m.rubuAlHizb(2).numberInHizb                                   // 2; m.thumn(n) where the muṣḥaf divides the ḥizb into eight
m.word(1, 4, 1).number                                         // 11, the same word in every riwāyah
m.sajdat()                                                     // every āyah printed with ۩
m.search("مالك يوم الدين")                                     // [Span]
```

The font the text needs is bundled too: add `m.fontFace()` to a stylesheet and
use `m.font.family`. For another riwāyah pass the URL you serve its
`data/fonts/` file from to `fontFace(url)`; with no URL it throws rather than
write a rule that points nowhere. In Node the bundled font's URL is a `file:`
URL, and `Mushaf.load()` finds the font in `data/fonts/` beside the file.

Wrong numbers throw `RangeError`; a layer the file lacks (juz in Bazzī, thumn in Ḥafṣ) throws
with the reason from the file. The full API is in [`lib/README.md`](https://github.com/quran-ws/quran-text/blob/main/lib/README.md).

Test: `node --test` in this directory.

## Licence

CC BY 4.0, with attribution waived for use inside a product. The Quranic text and the font are
the King Fahd Glorious Qur'an Printing Complex's and stay under the Complex's own terms, which
`LICENSE` gives in full. `NOTICE.md` says what the licence covers and what it cannot.
