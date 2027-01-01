# Changelog

## 1.0.0

- The bundled Ḥafṣ data is that of the quran-text release 1.0.0 (edition 2026-12-31).
  No word or sign changes. Two line starts and the starts of juz 4 and 11 are
  corrected, and the starts of the ḥizbs and their quarters are new.
- The full licence and notice are in the package.

- `Hizb`, `RubuAlHizb` and `Thumn`: the 60 ḥizbs and their parts, as the
  printed muṣḥaf marks them. `Mushaf.hizb(n)`, `rubuAlHizb(n)` and `thumn(n)`,
  with `hizbAt`, `hizbCount`, `hizbs` and the same for the parts; `hizb`,
  `rubuAlHizb` and `thumn` on `Word` and `Span`.
- A muṣḥaf divides the ḥizb into four (Ḥafṣ, Shuʿbah) or into eight (Warsh,
  Qālūn, Dūrī, Sūsī), never both; asking for the other throws `StateError`
  with the reason from the file. Bazzī carries none of the three.

## 0.1.0

First published release. The Dart binding has existed in this repository since
before it had a version; this is the first time it is installable from pub.dev.

- `Mushaf.hafs()` reads the bundled Ḥafṣ muṣḥaf; `Mushaf.load()` reads any of
  the seven riwāyāt from a dataset file.
- Āyah, page, sūrah, juz and word access, with the shared word numbering that
  is the same word in every riwāyah.
- Waqf marks, sajdah āyāt, and search over the text.
- `AyahMap` converts an āyah number between riwāyāt.
- The KFGQPC Ḥafṣ font ships with the package, as an asset and a Flutter font
  family.
