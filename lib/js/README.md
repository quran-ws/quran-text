# quran-text for JavaScript

The full Arabic Quran text in Uthmani script, as JSON and as a JavaScript library that works offline: surahs,
ayahs, mushaf pages, lines, juz, hizb, waqf marks and search.

The text is the King Fahd Complex (KFGQPC) release, unchanged. Hafs is included. Warsh, Qalun, Shubah, Duri, Susi and Bazzi are
one file each, and the same word has the same number in all seven.

```sh
npm install @quran.ws/text
```

ESM, no dependencies, TypeScript declarations included. Works in Node, the browser and React Native.

```js
import { Mushaf, AyahMap } from "@quran.ws/text";

const m = await Mushaf.hafs();                                 // bundled Ḥafṣ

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

// Another riwāyah: warsh, qalun, shubah, duri, susi or bazzi. Save the file to keep your app offline.
const files = "https://text.quran.ws/files";
const w = Mushaf.fromJson(await (await fetch(`${files}/mushaf/warsh.json`)).json());
w.ayah(2, 253).text

const map = new AyahMap(await (await fetch(`${files}/ayah-map.json`)).json());
map.convert(2, 255, "warsh")                                   // { surah: 2, ayah: 253, ayahLast: 254, relation: "split" }
```

In Node, `Mushaf.load(path)` and `AyahMap.load(path)` read a saved file.

The font the text needs is bundled too: add `m.fontFace()` to a stylesheet and
use `m.font.family`. For another riwāyah pass the URL you serve its
`data/fonts/` file from to `fontFace(url)`; with no URL it throws rather than
write a rule that points nowhere. In Node the bundled font's URL is a `file:`
URL, and `Mushaf.load()` finds the font in `data/fonts/` beside the file.

Wrong numbers throw `RangeError`; a layer the file lacks (juz in Bazzī, thumn in Ḥafṣ) throws
with the reason from the file. The full API is in [`../README.md`](../README.md).

Test: `node --test` in this directory.
