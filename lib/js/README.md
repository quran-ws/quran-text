# quran-text for JavaScript

The Qurʾān (Quran) text in seven riwāyāt, including Ḥafṣ ʿan ʿĀṣim, as a JavaScript library: pages, lines, āyāt (ayahs), waqf marks and one shared word numbering.

```sh
npm install @quran.ws/text
```

ESM, no dependencies, TypeScript declarations included, Ḥafṣ bundled. Works
in Node, the browser and React Native.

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

const w = await Mushaf.load("data/mushaf/warsh.json");          // another riwāyah, Node
const w = Mushaf.fromJson(await (await fetch(url)).json());    // another riwāyah, browser / React Native
const s = new Style(await (await fetch(styleUrl)).json());               // data/styles/dar-al-muhajir-hamzah.json
(await Mushaf.load("data/mushaf/khalaf.json")).ayah(23, 1).html(s)       // with that print's signs and colours
(await AyahMap.load("data/ayah-map.json")).convert(2, 255, "warsh")   // { surah: 2, ayah: 253, ayahLast: 254, relation: "split" }
```

The font the text needs is bundled too: add `m.fontFace()` to a stylesheet and
use `m.font.family`. For another riwāyah pass the URL you serve its
`data/fonts/` file from to `fontFace(url)`; with no URL it throws rather than
write a rule that points nowhere. In Node the bundled font's URL is a `file:`
URL, and `Mushaf.load()` finds the font in `data/fonts/` beside the file.

Wrong numbers throw `RangeError`; a layer the file lacks (juz in Bazzī, thumn in Ḥafṣ) throws
with the reason from the file. The full API is in [`../README.md`](../README.md).

Test: `node --test` in this directory.
