# Cross-riwāyah comparison

Generated 2026-09-08 from the KFGQPC packages in `sources/`. 77,440 canonical words across 114 sūrahs and 16 riwāyāt.

Every word carries one ID that means the same word in every riwāyah that has it. Where the riwāyāt disagree, the disagreement is recorded against that ID rather than hidden by it.

## What is being compared

A word is never compared as raw text. Four forms are derived from every spelling, each stripping one more layer of what a scribe added after the codices were written. Two riwāyāt are said to agree *at a level* when their forms at that level are identical.

| form | question it answers | example | and what it drops |
|---|---|---|---|
| `rasm_uthmani` | how is it printed? | `ٱلرَّحۡمَٰنِ` | — |
| `folded` | what does it say, ignoring which codepoints the release chose? | `الرَّحْمَٰنِ` | release notation, attached-alef letters, editorial marks |
| `pointed` | which letters, dots and all? | `الرحمان` | vowels, hamzah, madd, ṣilah |
| `rasm` | what is on the line in the codex? | `الرحماں` | the dots |

The two skeletons are separate on purpose. `تَعۡمَلُونَ` and `يَعۡمَلُونَ` have different `pointed` forms but one `rasm` — `ٮعملوں` — because the codices were written undotted and carry both qiraahs by design. Calling that a rasm variant would be a category error; calling it vowelling would hide a real qiraah. It is named **`dotting_variant`**.

`rasm` drops hamzah and every hamzah carrier reduces to its seat, because hamzah is post-ʿUthmānic notation: `يَسۡتَهۡزِئُ` and `يَسْتَهْزِۓُ` are one word. It also drops the dagger alif, which is by definition an alef the scribe did *not* write on the line, so `هَٰرُوتَ` and `هَارُوتَ` do **not** share a rasm: `هروٮ` against `هاروٮ`. That difference is real inside any one muṣḥaf and is kept, but between these two typesettings it is a house style rather than a codex — see [the ā on the line or above it](#the-ā-on-the-line-or-above-it).

## The riwāyāt

| key | riwāyah | الرواية | qāriʾ | counting system | āyāt | words |
|---|---|---|---|---|---|---|
| hafs | Ḥafṣ | حفص | ʿĀṣim al-Kūfī | `kufi` | 6,236 | 77,432 |
| shubah | Shuʿbah | شعبة | ʿĀṣim al-Kūfī | `kufi` | 6,236 | 77,432 |
| warsh | Warsh | ورش | Nāfiʿ al-Madanī | `madani-last` | 6,214 | 77,431 |
| qalun | Qālūn | قالون | Nāfiʿ al-Madanī | `madani-last` | 6,214 | 77,431 |
| duri | Dūrī | الدوري | Abū ʿAmr al-Baṣrī | `madani-first` | 6,217 | 77,431 |
| susi | Sūsī | السوسي | Abū ʿAmr al-Baṣrī | `madani-first` | 6,218 | 77,431 |
| bazzi | Bazzī | البزي | Ibn Kathīr al-Makkī | `makki` | 6,220 | 77,432 |
| hisham | Hishām | هشام | Ibn ʿĀmir al-Shāmī | `dimashqi` | 6,226 | 77,433 |
| khalaf | Khalaf | خلف | Ḥamzah al-Kūfī | `kufi` | 6,236 | 77,434 |
| khallad | Khallād | خلاد | Ḥamzah al-Kūfī | `kufi` | 6,236 | 77,433 |
| abu-al-harith | Abū al-Ḥārith | أبو الحارث | al-Kisāʾī al-Kūfī | `kufi` | 6,236 | 77,435 |
| ibn-wardan | Ibn Wardān | ابن وردان | Abū Jaʿfar al-Madanī | `madani-first` | 6,214 | 77,431 |
| ibn-jammaz | Ibn Jammāz | ابن جماز | Abū Jaʿfar al-Madanī | `madani-first` | 6,214 | 77,431 |
| ruways | Ruways | رويس | Yaʿqūb al-Ḥaḍramī | `basri` | 6,204 | 77,388 |
| rawh | Rawḥ | روح | Yaʿqūb al-Ḥaḍramī | `basri` | 6,206 | 77,425 |
| ishaq | Isḥāq | إسحاق | Khalaf al-ʿĀshir | `kufi` | 6,236 | 77,434 |

The āyah totals are not errors and not deducible from the qāriʾ. Many fawāṣil are مختلف فيها, so every printed edition chooses, and the counting system above is **derived** from what this package prints, not assumed from the riwāyah. That is exactly why the index is flat, and why the āyah boundaries are read off each muṣḥaf: see [the fawāṣil](#fawāṣil-where-the-āyāt-end) below.

## How the words compare

| status | words | share | meaning |
|---|---|---|---|
| `identical` | 37,201 | 48.04% | one qiraah, one spelling, in every riwāyah |
| `diacritic_variant` | 38,068 | 49.16% | same letters and same dots — the vowelling differs |
| `dotting_variant` | 574 | 0.74% | one rasm, pointed differently: تَعۡمَلُونَ against يَعۡمَلُونَ |
| `alif_variant` | 197 | 0.25% | one skeleton, one ā: on the line in one hand, above it in the other |
| `rasm_variant` | 1,188 | 1.53% | the codices disagree about the letters on the line |
| `word_boundary` | 155 | 0.20% | a source prints the word joined to its neighbour |
| `partial` | 57 | 0.07% | the word is absent from at least one riwāyah |

Each word gets the *strongest* label that applies, tested in this order: rasm, ā, absence, boundary, dotting, vowelling. So a `dotting_variant` is guaranteed to share one rasm across all riwāyāt, an `alif_variant` to share one skeleton once every ā is spelled out, and an `identical` word is identical after notation folding — the raw spelling of every riwāyah is always kept in `forms`, whatever the label.

## Pairwise agreement

Share of the words two riwāyāt both have, where they agree at each level.

| pair | shared words | same spelling | same qiraah | same letters | same rasm |
|---|---|---|---|---|---|
| ibn-wardan–ibn-jammaz | 77,431 | 100.0% | 100.0% | 100.00% | 100.00% |
| duri–susi | 77,432 | 66.7% | 82.8% | 99.97% | 100.00% |
| hafs–shubah | 77,433 | 99.2% | 99.2% | 99.86% | 99.99% |
| khalaf–abu-al-harith | 77,435 | 93.9% | 93.9% | 99.91% | 99.98% |
| shubah–abu-al-harith | 77,433 | 35.5% | 95.4% | 99.72% | 99.98% |
| hafs–khallad | 77,433 | 35.6% | 95.4% | 99.70% | 99.98% |
| hafs–abu-al-harith | 77,433 | 35.4% | 95.4% | 99.73% | 99.98% |
| khallad–abu-al-harith | 77,434 | 98.0% | 98.1% | 99.90% | 99.98% |
| shubah–khallad | 77,433 | 35.6% | 95.4% | 99.69% | 99.98% |
| warsh–qalun | 77,431 | 85.2% | 87.5% | 99.93% | 99.98% |
| shubah–duri | 77,432 | 70.8% | 74.1% | 99.75% | 99.97% |
| shubah–bazzi | 77,432 | 84.1% | 84.1% | 99.75% | 99.97% |
| shubah–susi | 77,432 | 72.1% | 72.9% | 99.72% | 99.97% |
| hafs–bazzi | 77,432 | 84.0% | 84.0% | 99.73% | 99.97% |
| hafs–duri | 77,432 | 70.8% | 74.1% | 99.73% | 99.97% |
| hafs–khalaf | 77,432 | 33.8% | 91.3% | 99.69% | 99.97% |
| duri–bazzi | 77,432 | 57.8% | 61.0% | 99.83% | 99.97% |
| hafs–susi | 77,432 | 72.0% | 72.8% | 99.70% | 99.97% |
| susi–bazzi | 77,432 | 66.6% | 67.4% | 99.80% | 99.97% |
| khalaf–khallad | 77,433 | 95.5% | 95.5% | 99.96% | 99.97% |
| shubah–khalaf | 77,432 | 33.9% | 91.3% | 99.68% | 99.97% |
| duri–abu-al-harith | 77,432 | 31.1% | 73.8% | 99.61% | 99.96% |
| bazzi–abu-al-harith | 77,432 | 32.4% | 81.1% | 99.62% | 99.96% |
| susi–abu-al-harith | 77,432 | 32.2% | 72.5% | 99.58% | 99.96% |
| duri–khallad | 77,432 | 30.9% | 72.9% | 99.58% | 99.95% |
| bazzi–khallad | 77,432 | 32.5% | 81.2% | 99.58% | 99.95% |
| qalun–ibn-wardan | 77,429 | 48.0% | 71.5% | 99.82% | 99.95% |
| qalun–ibn-jammaz | 77,429 | 48.0% | 71.5% | 99.82% | 99.95% |
| susi–khallad | 77,432 | 32.0% | 71.6% | 99.55% | 99.95% |
| duri–khalaf | 77,431 | 29.4% | 69.5% | 99.57% | 99.94% |
| bazzi–khalaf | 77,431 | 30.8% | 77.6% | 99.57% | 99.94% |
| susi–khalaf | 77,431 | 30.4% | 68.2% | 99.54% | 99.94% |
| warsh–ibn-wardan | 77,429 | 42.6% | 65.4% | 99.82% | 99.94% |
| warsh–ibn-jammaz | 77,429 | 42.6% | 65.4% | 99.82% | 99.94% |
| hafs–rawh | 77,425 | 34.4% | 93.2% | 99.72% | 99.94% |
| shubah–rawh | 77,425 | 34.3% | 93.2% | 99.70% | 99.94% |
| khallad–rawh | 77,426 | 91.2% | 91.2% | 99.55% | 99.93% |
| abu-al-harith–rawh | 77,426 | 90.8% | 90.9% | 99.57% | 99.93% |
| ruways–rawh | 77,389 | 99.3% | 99.3% | 99.89% | 99.93% |
| bazzi–rawh | 77,424 | 35.3% | 87.2% | 99.70% | 99.93% |
| duri–rawh | 77,424 | 29.4% | 70.0% | 99.74% | 99.93% |
| susi–rawh | 77,424 | 34.2% | 75.4% | 99.71% | 99.92% |
| khalaf–rawh | 77,425 | 87.3% | 87.4% | 99.53% | 99.92% |
| hisham–ishaq | 77,432 | 96.0% | 96.0% | 99.55% | 99.89% |
| hafs–ruways | 77,388 | 34.1% | 92.8% | 99.66% | 99.88% |
| shubah–ruways | 77,388 | 34.1% | 92.6% | 99.64% | 99.88% |
| khallad–ruways | 77,389 | 90.6% | 90.7% | 99.48% | 99.88% |
| abu-al-harith–ruways | 77,389 | 90.4% | 90.5% | 99.50% | 99.88% |
| duri–ruways | 77,387 | 29.2% | 69.8% | 99.67% | 99.87% |
| susi–ruways | 77,387 | 34.1% | 75.2% | 99.64% | 99.87% |
| bazzi–ruways | 77,387 | 35.1% | 86.8% | 99.64% | 99.87% |
| khalaf–ruways | 77,388 | 86.8% | 86.9% | 99.47% | 99.86% |
| hafs–qalun | 77,431 | 40.4% | 77.0% | 99.76% | 99.69% |
| shubah–qalun | 77,431 | 40.5% | 77.0% | 99.77% | 99.69% |
| qalun–bazzi | 77,431 | 41.5% | 71.2% | 99.76% | 99.69% |
| qalun–duri | 77,431 | 36.8% | 78.6% | 99.75% | 99.69% |
| qalun–susi | 77,431 | 42.6% | 84.8% | 99.72% | 99.68% |
| shubah–ibn-wardan | 77,429 | 33.0% | 82.4% | 99.67% | 99.68% |
| shubah–ibn-jammaz | 77,429 | 33.0% | 82.4% | 99.67% | 99.68% |
| hafs–warsh | 77,431 | 41.3% | 75.6% | 99.70% | 99.68% |
| shubah–warsh | 77,431 | 41.4% | 75.6% | 99.71% | 99.68% |
| warsh–bazzi | 77,431 | 37.2% | 63.9% | 99.71% | 99.68% |
| bazzi–ibn-wardan | 77,429 | 35.6% | 86.4% | 99.68% | 99.68% |
| bazzi–ibn-jammaz | 77,429 | 35.6% | 86.4% | 99.68% | 99.68% |
| warsh–duri | 77,431 | 37.8% | 76.4% | 99.70% | 99.67% |
| qalun–khallad | 77,431 | 49.8% | 74.3% | 99.59% | 99.67% |
| hafs–ibn-wardan | 77,429 | 33.1% | 82.5% | 99.65% | 99.67% |
| hafs–ibn-jammaz | 77,429 | 33.1% | 82.5% | 99.66% | 99.67% |
| warsh–susi | 77,431 | 39.2% | 78.2% | 99.72% | 99.67% |
| duri–ibn-wardan | 77,429 | 28.5% | 60.6% | 99.66% | 99.67% |
| duri–ibn-jammaz | 77,429 | 28.4% | 60.6% | 99.66% | 99.67% |
| qalun–abu-al-harith | 77,431 | 50.7% | 75.2% | 99.62% | 99.67% |
| susi–ibn-wardan | 77,429 | 34.1% | 68.0% | 99.68% | 99.67% |
| susi–ibn-jammaz | 77,429 | 34.1% | 68.0% | 99.68% | 99.67% |
| abu-al-harith–ibn-wardan | 77,430 | 80.8% | 80.9% | 99.53% | 99.67% |
| abu-al-harith–ibn-jammaz | 77,430 | 80.8% | 80.9% | 99.53% | 99.67% |
| ibn-wardan–rawh | 77,422 | 86.8% | 86.8% | 99.69% | 99.67% |
| ibn-jammaz–rawh | 77,422 | 86.8% | 86.8% | 99.69% | 99.67% |
| khallad–ibn-wardan | 77,430 | 80.2% | 80.3% | 99.50% | 99.67% |
| khallad–ibn-jammaz | 77,430 | 80.2% | 80.3% | 99.50% | 99.67% |
| warsh–khallad | 77,431 | 47.8% | 73.8% | 99.53% | 99.66% |
| warsh–abu-al-harith | 77,431 | 48.1% | 74.1% | 99.56% | 99.66% |
| qalun–khalaf | 77,430 | 47.9% | 72.4% | 99.57% | 99.66% |
| khalaf–ibn-wardan | 77,429 | 76.8% | 76.9% | 99.49% | 99.65% |
| khalaf–ibn-jammaz | 77,429 | 76.9% | 76.9% | 99.49% | 99.65% |
| warsh–khalaf | 77,430 | 45.8% | 71.8% | 99.52% | 99.65% |
| qalun–rawh | 77,423 | 53.8% | 79.9% | 99.72% | 99.65% |
| warsh–rawh | 77,423 | 46.6% | 71.5% | 99.67% | 99.63% |
| ibn-wardan–ruways | 77,385 | 86.5% | 86.6% | 99.62% | 99.61% |
| ibn-jammaz–ruways | 77,385 | 86.5% | 86.6% | 99.62% | 99.61% |
| qalun–ruways | 77,386 | 53.5% | 79.5% | 99.65% | 99.59% |
| warsh–ruways | 77,386 | 46.4% | 71.3% | 99.60% | 99.57% |
| abu-al-harith–ishaq | 77,435 | 97.5% | 97.5% | 98.69% | 98.70% |
| khalaf–ishaq | 77,434 | 93.5% | 93.5% | 98.68% | 98.69% |
| hafs–ishaq | 77,433 | 35.0% | 94.7% | 98.51% | 98.69% |
| shubah–ishaq | 77,433 | 35.0% | 94.7% | 98.51% | 98.69% |
| khallad–ishaq | 77,434 | 97.6% | 97.6% | 98.66% | 98.68% |
| bazzi–ishaq | 77,432 | 32.0% | 80.5% | 98.39% | 98.66% |
| duri–ishaq | 77,432 | 30.3% | 72.2% | 98.39% | 98.66% |
| susi–ishaq | 77,432 | 31.5% | 71.1% | 98.36% | 98.66% |
| rawh–ishaq | 77,426 | 90.2% | 90.2% | 98.36% | 98.65% |
| shubah–hisham | 77,431 | 35.5% | 96.4% | 98.43% | 98.62% |
| hafs–hisham | 77,431 | 35.5% | 96.4% | 98.42% | 98.61% |
| bazzi–hisham | 77,431 | 32.5% | 82.1% | 98.43% | 98.61% |
| hisham–abu-al-harith | 77,432 | 94.6% | 94.6% | 98.29% | 98.61% |
| duri–hisham | 77,431 | 30.6% | 72.8% | 98.39% | 98.60% |
| hisham–khallad | 77,432 | 94.1% | 94.1% | 98.27% | 98.60% |
| susi–hisham | 77,431 | 31.6% | 71.5% | 98.36% | 98.60% |
| hisham–khalaf | 77,431 | 90.0% | 90.1% | 98.27% | 98.60% |
| ruways–ishaq | 77,389 | 89.6% | 89.7% | 98.30% | 98.59% |
| hisham–rawh | 77,424 | 91.7% | 91.8% | 98.39% | 98.58% |
| hisham–ruways | 77,387 | 91.4% | 91.5% | 98.32% | 98.52% |
| qalun–ishaq | 77,431 | 49.6% | 74.0% | 98.40% | 98.50% |
| ibn-wardan–ishaq | 77,430 | 79.5% | 79.6% | 98.30% | 98.49% |
| ibn-jammaz–ishaq | 77,430 | 79.5% | 79.6% | 98.30% | 98.49% |
| warsh–ishaq | 77,431 | 47.4% | 73.3% | 98.35% | 98.49% |
| qalun–hisham | 77,431 | 50.4% | 75.1% | 98.48% | 98.46% |
| hisham–ibn-wardan | 77,430 | 81.5% | 81.5% | 98.43% | 98.46% |
| hisham–ibn-jammaz | 77,430 | 81.5% | 81.5% | 98.43% | 98.46% |
| warsh–hisham | 77,431 | 47.5% | 73.5% | 98.43% | 98.45% |

Rasm agreement never drops below 99.5%: the riwāyāt are one text. Spelling agreement is far lower because the packages were typeset in different years with different conventions — which is what the `folded` and `pointed` columns strip away.

## Where the riwāyāt genuinely disagree

Three things can differ once spelling, vowelling and pointing are set aside: the letters, the word boundaries, and whether a word is there at all. Together they account for 1,410 of 77,440 words. A fourth kind is listed with them and counted apart: 197 words where the disagreement is only about whether an ā sits on the line or above it.

| kind | count | status | what it means |
|---|---|---|---|
| letters differ | 1,188 | `rasm_variant` | a letter one codex has on the line and another does not — 1,167 of them one letter more, 21 one letter for another |
| the ā is placed differently | 197 | `alif_variant` | one skeleton once every ā is spelled out; the two hands disagree about which ā to write on the line |
| boundaries differ | 75 events | `word_boundary` | one source prints two words as one |
| word absent | 57 | `partial` | a riwāyah does not have the word at all |

### Letters — rasm disagreements

1,188 words where the riwāyāt disagree about the letters on the line, after dots, hamzah, vowelling and the ā have all been set aside. These are the differences the sources can be trusted on: they split the riwāyāt 51 different ways — by miṣr, not by publisher — and they are the khilāf the rasm literature names. All 1,188 are listed below, grouped by what the difference *is*. Machine-readable: [`rasm-variants.md`](rasm-variants.md), [`differences.csv`](../differences.csv).

#### One skeleton, one letter more

1,167 of the 1,188. Both sides write the same letters in the same order and one side writes a letter the other does not: `ٮرٮد`/`ٮرٮدد` — يَرۡتَدَّ against يَرۡتَدِدۡ at 5:54 — or `ٮسٮهى`/`ٮسٮهٮه`, تَشۡتَهِي against تَشۡتَهِيهِ at 43:71. Nothing is replaced; the skeletons nest.

| word id | sūrah:āyah | rasm on each side | as printed |
|---|---|---|---|
| 19 | 1:6 | `الصرط` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الرط` ruways | **ٱلصِّرَٰطَ** hafs,shubah,bazzi  ·  **ࡰ۬لصِّرَٰطَ** qalun,warsh  ·  **اَ۬لصِّرَٰطَ** duri  ·  **ࡱ۬لصِّرَٰطَ** susi  ·  **ٱلصِّرَٰطَ** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **ٱلۜرَٰطَ** ruways |
| 21 | 1:7 | `صرط` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `رط` ruways | **صِرَٰطَ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **ۜرَٰطَ** ruways |
| 274 | 2:22 | `الارص` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اسلارص` khallad | **ٱلۡأَرۡضَ** hafs,shubah,bazzi  ·  **ࡲ۬لْأَرْضَ** qalun  ·  **ࡲ۬لَارْضَ** warsh  ·  **اُ۬لۡأَرۡضَ** duri  ·  **ࡲ۬لۡأَرۡضَ** susi  ·  **ٱلْأَرْضَ** hisham,khalaf,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **اسْلْأَرْضَ** khallad |
| 283 | 2:22 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 305 | 2:23 | `مٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `مٮلهه` hisham,ishaq | **مِّثۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **مِّثْلِهِۦ** qalun,warsh  ·  **مِّثْلِهِه** hisham,ishaq  ·  **مِّثْلِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 352 | 2:25 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 364 | 2:26 | `ٮسٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮسٮحٮه` hisham,ishaq | **يَسۡتَحۡيِۦٓ** hafs,shubah,duri  ·  **يَسۡتَحۡيِۦ** bazzi,susi  ·  **يَسْتَحْيِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **يَسْتَحْيِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **يَسْتَحْيِهٓ** hisham,ishaq |
| 390 | 2:26 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 393 | 2:26 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 397 | 2:26 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 406 | 2:27 | `مٮٮڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `مٮٮڡهه` hisham,ishaq | **مِيثَٰقِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **مِيثَٰقِهِه** hisham,ishaq |
| 411 | 2:27 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 416 | 2:27 | `الارص` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اسلارص` khallad | **ٱلۡأَرۡضِ** hafs,shubah,bazzi  ·  **ࡴ۬لْأَرْضِ** qalun  ·  **ࡴ۬لَارْضِ** warsh  ·  **اِ۬لۡأَرۡضِ** duri  ·  **ࡵ۬لۡأَرۡضِ** susi  ·  **ٱلْأَرْضِ** hisham,khalaf,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **اسْلْأَرْضِ** khallad |
| 582 | 2:37 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَّبِّهِه** hisham,ishaq  ·  **رَّبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 640 | 2:41 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 756 | 2:51 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 777 | 2:54 | `لڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لڡومهه` hisham,ishaq | **لِقَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِقَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِقَوْمِهِه** hisham,ishaq |
| 880 | 2:60 | `لڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لڡومهه` hisham,ishaq | **لِقَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِقَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِقَوْمِهِه** hisham,ishaq |
| 1040 | 2:67 | `لڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لڡومهه` hisham,ishaq | **لِقَوۡمِهِۦٓ** hafs,shubah,duri  ·  **لِقَوۡمِهِۦ** bazzi,susi  ·  **لِقَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِقَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **لِقَوْمِهِهٓ** hisham,ishaq |
| 1157 | 2:73 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 1234 | 2:76 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 1271 | 2:79 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 1311 | 2:81 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 1441 | 2:87 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 1494 | 2:89 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 1501 | 2:90 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 1513 | 2:90 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 1518 | 2:90 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 1564 | 2:92 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 1589 | 2:93 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 1636 | 2:96 | `ٮمرحرحه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮمرحرحهه` hisham,ishaq | **بِمُزَحۡزِحِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِمُزَحْزِحِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِمُزَحْزِحِهِه** hisham,ishaq |
| 1667 | 2:98 | `وملٮكٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وملٮكٮهه` hisham,ishaq | **وَمَلَٰٓئِكَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَمَلَٰٓئِكَتِهِه** hisham,ishaq |
| 1668 | 2:98 | `ورسله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسلهه` hisham,ishaq | **وَرُسُلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرُسُلِهِه** hisham,ishaq |
| 1755 | 2:102 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 1758 | 2:102 | `وروحه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وروحهه` hisham,ishaq | **وَزَوۡجِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **وَزَوْجِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَزَوْجِهِه** hisham,ishaq |
| 1762 | 2:102 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 1786 | 2:102 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 1833 | 2:105 | `ٮرحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮرحمٮهه` hisham,ishaq | **بِرَحۡمَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِرَحْمَتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِرَحْمَتِهِه** hisham,ishaq |
| 1920 | 2:109 | `ٮامره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮامرهه` hisham,ishaq | **بِأَمۡرِهِۦٓ** hafs,shubah,duri  ·  **بِأَمۡرِهِۦ** bazzi,susi  ·  **بِأَمْرِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَمْرِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **بِأَمْرِهِهٓ** hisham,ishaq |
| 1972 | 2:112 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 2052 | 2:116 | `وڡالوا` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ڡالوا` hisham | **وَقَالُواْ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **قَالُواْ** hisham  ·  **وَّقَالُواْ** khalaf |
| 2147 | 2:121 | `ٮلاوٮه` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh  ·  `ٮلوٮه` qalun,warsh,ibn-wardan,ibn-jammaz  ·  `ٮلاوٮهه` hisham,ishaq | **تِلَاوَتِهِۦٓ** hafs,shubah,duri,khalaf,khallad,abu-al-harith  ·  **تِلَاوَتِهِۦ** bazzi,susi,ruways,rawh  ·  **تِلَٰوَتِهِۦ** qalun,ibn-wardan,ibn-jammaz  ·  **تِلَٰوَتِهِۦٓ** warsh  ·  **تِلَاوَتِهِهٓ** hisham,ishaq |
| 2150 | 2:121 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 2153 | 2:121 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 2188 | 2:124 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمَ** bazzi  ·  **إِبْرَٰهِيمَ** qalun,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهِـيمَ** warsh  ·  **إِبْرَٰهَٰمَ** hisham  ·  **إِبْرَٰهِۧمَ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 2214 | 2:125 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri  ·  **إِبۡرَٰهِيمَ** bazzi  ·  **إِبْرَٰهِيمَ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبۡرَٰهِـۧم** susi  ·  **إِبْرَٰهَٰمَ** hisham  ·  **إِبْرَٰهِۧمَ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 2218 | 2:125 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمَ** bazzi  ·  **إِبْرَٰهِيمَ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهَٰمَ** hisham  ·  **إِبْرَٰهِۧمَ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 2229 | 2:126 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمُ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمُ** bazzi  ·  **إِبْرَٰهِيمُ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهَٰمُ** hisham  ·  **إِبْرَٰهِۧمُ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 2259 | 2:127 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمُ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمُ** bazzi  ·  **إِبْرَٰهِيمُ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهَٰمُ** hisham  ·  **إِبْرَٰهِۧمُ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 2308 | 2:130 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمَ** bazzi  ·  **إِبْرَٰهِيمَ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهَٰمَ** hisham  ·  **إِبْرَٰهِۧمَ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 2331 | 2:132 | `ووصى` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `واوصى` qalun,warsh,hisham,ibn-wardan,ibn-jammaz | **وَوَصَّىٰ** hafs,shubah,bazzi,duri,susi  ·  **وَأَوْصَىٰ** qalun,hisham,ibn-wardan,ibn-jammaz  ·  **وَأَوْصٜىٰ** warsh  ·  **وَوَصّ۪ىٰ** khalaf,khallad,abu-al-harith,ishaq  ·  **وَوَصَّىٰ** ruways,rawh |
| 2333 | 2:132 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمُ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمُ** bazzi  ·  **إِبْرَٰهِيمُ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهَٰمُ** hisham  ·  **إِبْرَٰهِۧمُ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 2366 | 2:133 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمَ** bazzi  ·  **إِبْرَٰهِيمَ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهَٰمَ** hisham  ·  **إِبْرَٰهِۧمَ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 2398 | 2:135 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمَ** bazzi  ·  **إِبْرَٰهِيمَ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهَٰمَ** hisham  ·  **إِبْرَٰهِۧمَ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 2413 | 2:136 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمَ** bazzi  ·  **إِبْرَٰهِيمَ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهَٰمَ** hisham  ·  **إِبْرَٰهِۧمَ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 2440 | 2:137 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 2481 | 2:140 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمَ** bazzi  ·  **إِبْرَٰهِيمَ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهَٰمَ** hisham  ·  **إِبْرَٰهِۧمَ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 2541 | 2:142 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,hisham,khalaf,khallad,abu-al-harith,rawh,ishaq  ·  **ࡹِلَىٰ** bazzi,qalun,warsh,susi  ·  **اِ۪لَىٰ** duri  ·  **اِلَىٰ** ibn-wardan,ibn-jammaz  ·  **ٱِلَىٰۜرَٰطࣲ** ruways |
| 3105 | 2:173 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 3114 | 2:173 | `ڡلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `ڡا` ruways,rawh | **فَلَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **فَلَا** bazzi,qalun,susi,ibn-wardan,ibn-jammaz  ·  **فَا** ruways,rawh |
| 3130 | 2:174 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 3182 | 2:177 | `والمعرٮ` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `المعرٮ` hisham | **وَٱلۡمَغۡرِبِ** hafs,shubah,bazzi  ·  **وَالْمَغْرِبِ** qalun,warsh  ·  **وَاَلۡمَغۡرِبِ** duri  ·  **وَࡱلۡمَغۡرِبِ** susi  ·  **ٱلْمَغْرِبِ** hisham  ·  **وَٱلْمَغْرِبِ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 3196 | 2:177 | `حٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حٮهه` hisham,ishaq | **حُبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **حُبِّهِه** hisham,ishaq  ·  **حُبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 3310 | 2:182 | `ڡلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `ڡا` ruways,rawh | **فَلَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **فَلَا** bazzi,qalun,susi,ibn-wardan,ibn-jammaz  ·  **فَا** ruways,rawh |
| 3485 | 2:187 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 3650 | 2:196 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 3653 | 2:196 | `راسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `راسهه` hisham,ishaq | **رَّأۡسِهِۦ** hafs,shubah,bazzi,duri  ·  **رَّأْسِهِۦ** qalun,warsh  ·  **رَّاسِهِۦ** susi  ·  **رَّأْسِهِه** hisham,ishaq  ·  **رَّأْسِهِۦ** khalaf,khallad,abu-al-harith,ruways,rawh  ·  **رَّاسِهِۦ** ibn-wardan,ibn-jammaz |
| 3753 | 2:198 | `ڡٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮلهه` hisham,ishaq | **قَبۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَبْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبْلِهِه** hisham,ishaq |
| 3823 | 2:203 | `ڡلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `ڡا` ruways,rawh | **فَلَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **فَلَا** bazzi,qalun,susi,ibn-wardan,ibn-jammaz  ·  **فا** ruways,rawh |
| 3828 | 2:203 | `ڡلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `ڡا` ruways,rawh | **فَلَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **فَلَا** bazzi,qalun,susi,ibn-wardan,ibn-jammaz  ·  **فَا** ruways,rawh |
| 3852 | 2:204 | `ڡلٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡلٮهه` hisham,ishaq | **قَلۡبِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَلْبِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَلْبِهِه** hisham,ishaq |
| 4018 | 2:213 | `ٮادٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮادٮهه` hisham,ishaq | **بِإِذۡنِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِإِذْنِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِإِذْنِهِه** hisham,ishaq |
| 4023 | 2:213 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,hisham,khalaf,khallad,abu-al-harith,rawh,ishaq  ·  **ࡹِلَىٰ** bazzi,qalun,warsh,susi  ·  **اِ۪لَىٰ** duri  ·  **ٱِلَىٰ** ibn-wardan,ibn-jammaz  ·  **ٱِلَىٰۜرَٰطࣲ** ruways |
| 4076 | 2:215 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 4118 | 2:217 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 4122 | 2:217 | `اهله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اهلهه` hisham,ishaq | **أَهۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَهْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أَهْلِهِه** hisham,ishaq |
| 4144 | 2:217 | `دٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دٮٮهه` hisham,ishaq | **دِينِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دِينِهِه** hisham,ishaq |
| 4261 | 2:221 | `ٮادٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮادٮهه` hisham,ishaq | **بِإِذۡنِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِإِذْنِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِإِذْنِهِه** hisham,ishaq |
| 4263 | 2:221 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 4318 | 2:224 | `وٮصلحوا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `و` khalaf,abu-al-harith,ishaq | **وَتُصۡلِحُواْ** hafs,shubah,bazzi,duri,susi  ·  **وَتُصْلِحُواْ** qalun,warsh,hisham,khallad,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَ** khalaf,abu-al-harith,ishaq |
| 4432 | 2:229 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 4511 | 2:231 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 4536 | 2:232 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 4581 | 2:233 | `ٮولده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮولدهه` hisham,ishaq | **بِوَلَدِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِوَلَدِهِه** hisham,ishaq |
| 4647 | 2:235 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 4733 | 2:237 | `ٮٮده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮدهه` hisham,ishaq | **بِيَدِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh  ·  **بِيَدِهِه** hisham,ishaq  ·  **بِيَدِهِ** ruways |
| 4809 | 2:242 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 4967 | 2:248 | `ملكه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ملكهه` hisham,ishaq | **مُلۡكِهِۦٓ** hafs,shubah,duri  ·  **مُلۡكِهِۦ** bazzi,susi  ·  **مُلْكِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **مُلْكِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **مُلْكِهِهٓ** hisham,ishaq |
| 5015 | 2:249 | `ٮٮده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮدهه` hisham,ishaq | **بِيَدِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh  ·  **بِيَدِهِه** hisham,ishaq  ·  **بِيَدِهِ** ruways |
| 5033 | 2:249 | `وحٮوده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وحٮودهه` hisham,ishaq | **وَجُنُودِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَجُنُودِهِه** hisham,ishaq |
| 5055 | 2:250 | `وحٮوده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وحٮودهه` hisham,ishaq | **وَجُنُودِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَجُنُودِهِه** hisham,ishaq |
| 5201 | 2:255 | `ٮادٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮادٮهه` hisham,ishaq | **بِإِذۡنِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِإِذْنِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِإِذْنِهِه** hisham,ishaq |
| 5212 | 2:255 | `علمه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `علمهه` hisham,ishaq | **عِلۡمِهِۦٓ** hafs,shubah,duri  ·  **عِلۡمِهِۦ** bazzi,susi  ·  **عِلْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِلْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **عِلْمِهِهٓ** hisham,ishaq |
| 5279 | 2:258 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمَ** bazzi  ·  **إِبْرَٰهِيمَ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهَٰمَ** hisham  ·  **إِبْرَٰهِۧمَ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 5281 | 2:258 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦٓ** hafs,shubah,warsh,duri  ·  **رَبِّهِۦ** bazzi,qalun,susi  ·  **رَبِّهِهٓ** hisham,ishaq  ·  **رَبِّهِۦٓ** khalaf,khallad,abu-al-harith  ·  **رَبِّهِۦ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 5288 | 2:258 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمُ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمُ** bazzi  ·  **إِبْرَٰهِيمُ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهَٰمُ** hisham  ·  **إِبْرَٰهِۧمُ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 5291 | 2:258 | `ٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحٮه` hisham,ishaq | **يُحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **يُحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **يُحْيِه** hisham,ishaq |
| 5295 | 2:258 | `احى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `احٮه` hisham,ishaq | **أُحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **أُحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أُحْيِه** hisham,ishaq |
| 5298 | 2:258 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمُ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمُ** bazzi  ·  **إِبْرَٰهِيمُ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهَٰمُ** hisham  ·  **إِبْرَٰهِۧمُ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 5328 | 2:259 | `ٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحٮه` hisham,ishaq | **يُحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **يُحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **يُحْيِه** hisham,ishaq |
| 5377 | 2:259 | `اعلم` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اسعلم` khallad | **أَعۡلَمُ** hafs,shubah,bazzi,duri,susi  ·  **أَعْلَمُ** qalun,warsh,hisham,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **ٱعْلَمْ** khalaf,abu-al-harith  ·  **اسْعْلَمْ** khallad |
| 5386 | 2:260 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمُ** hafs,shubah,duri,susi  ·  **إِبۡرَٰهِيمُ** bazzi  ·  **إِبْرَٰهِيمُ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **إِبْرَٰهَٰمُ** hisham  ·  **إِبْرَٰهِۧمُ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 5731 | 2:273 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 5779 | 2:275 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَّبِّهِه** hisham,ishaq  ·  **رَّبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 5780 | 2:275 | `ڡاٮٮهى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡاٮٮهٮى` khalaf,abu-al-harith,ishaq | **فَٱنتَهَىٰ** hafs,shubah,bazzi,hisham,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَانتَهَىٰ** qalun  ·  **فَانتَهٜىٰ** warsh  ·  **فَاَنتَهَىٰ** duri,susi  ·  **فَٱنتَه۪يى** khalaf,abu-al-harith,ishaq  ·  **فَٱنتَه۪ىٰ** khallad |
| 5845 | 2:279 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 5969 | 2:282 | `احله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `احلهه` hisham,ishaq | **أَجَلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أَجَلِهِه** hisham,ishaq |
| 6078 | 2:285 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَّبِّهِه** hisham,ishaq  ·  **رَّبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 6083 | 2:285 | `وملٮكٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وملٮكٮهه` hisham,ishaq | **وَمَلَٰٓئِكَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَمَلَٰٓئِكَتِهِه** hisham,ishaq |
| 6084 | 2:285 | `وكٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وكٮٮهه` hisham,ishaq | **وَكُتُبِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَكُتُبِهِه** hisham  ·  **وَكِتَٰبِهِۦ** khalaf,khallad,abu-al-harith  ·  **وَكِتَٰبِهِه** ishaq |
| 6085 | 2:285 | `ورسله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسلهه` hisham,ishaq | **وَرُسُلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرُسُلِهِه** hisham,ishaq |
| 6091 | 2:285 | `رسله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رسلهه` hisham,ishaq | **رُّسُلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رُّسُلِهِه** hisham,ishaq  ·  **رُّسُلِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 6136 | 2:286 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 6234 | 3:7 | `ٮاوٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮاوٮلهه` hisham,ishaq | **تَأۡوِيلِهِۦ** hafs,shubah,bazzi,duri  ·  **تَأْوِيلِهِۦ** qalun,khalaf,khallad,abu-al-harith,ruways,rawh  ·  **تَاوِيلِهِۦ** warsh,susi,ibn-wardan,ibn-jammaz  ·  **تَأْوِيلِهِه** hisham,ishaq |
| 6245 | 3:7 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 6342 | 3:13 | `ٮٮصره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮصرهه` hisham,ishaq | **بِنَصۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِنَصْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِنَصْرِهِه** hisham,ishaq |
| 6601 | 3:27 | `المٮٮ` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `المٮٮٮ` hisham | **ٱلۡمَيِّتِ** hafs  ·  **ٱلۡمَيۡتِ** shubah,bazzi  ·  **ࡰ۬لْمَيِّتِ** qalun,warsh  ·  **اَ۬لۡمَيۡتِ** duri  ·  **ࡱ۬لۡمَيۡتِ** susi  ·  **ٱلْمَيْيتِ** hisham  ·  **ٱلْمَيِّتِ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 6603 | 3:27 | `المٮٮ` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `المٮٮٮ` hisham | **ٱلۡمَيِّتَ** hafs  ·  **ٱلۡمَيۡتَ** shubah,bazzi  ·  **ࡲ۬لْمَيِّتَ** qalun,warsh  ·  **اُ۬لۡمَيۡتَ** duri  ·  **ࡲ۬لۡمَيۡتَ** susi  ·  **ٱلْمَيْيتَ** hisham  ·  **ٱلْمَيِّتَ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 6779 | 3:37 | `ركرٮا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `ركرٮاا` ruways,rawh | **زَكَرِيَّا** hafs  ·  **زَكَرِيَّآءَ** shubah  ·  **زَكَرِيَّآءُ** bazzi,qalun,warsh,duri,susi  ·  **زَكَرِيَّاءُ** hisham  ·  **زَكَرِيَّا** khalaf,khallad,abu-al-harith,ishaq  ·  **زَكَرِيَّآءُ** ibn-wardan,ibn-jammaz  ·  **زَكَرِيَّااءُ** ruways,rawh |
| 6783 | 3:37 | `ركرٮا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `ركرٮاا` ruways,rawh | **زَكَرِيَّا** hafs  ·  **زَكَرِيَّآءُ** shubah,bazzi,qalun,warsh,duri,susi  ·  **زَكَرِيَّاءُ** hisham  ·  **زَكَرِيَّا** khalaf,khallad,abu-al-harith,ishaq  ·  **زَكَرِيَّآءُ** ibn-wardan,ibn-jammaz  ·  **زَكَرِيَّااءُ** ruways,rawh |
| 6807 | 3:38 | `ركرٮا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `ركرٮاا` ruways,rawh | **زَكَرِيَّا** hafs  ·  **زَكَرِيَّآءُ** shubah,bazzi,qalun,warsh,duri,susi  ·  **زَكَرِيَّاءُ** hisham  ·  **زَكَرِيَّا** khalaf,khallad,abu-al-harith,ishaq  ·  **زَكَرِيَّآءُ** ibn-wardan,ibn-jammaz  ·  **زَكَرِيَّااءُ** ruways,rawh |
| 7040 | 3:51 | `هدا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `هدارط` ruways | **هَٰذَا** hafs,shubah,bazzi,qalun,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **هَّٰذَا** susi  ·  **هَٰذَاۜرَٰطࣱ** ruways |
| 7222 | 3:64 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 7250 | 3:65 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦٓ** hafs,shubah,duri  ·  **بَعۡدِهِۦ** bazzi,susi  ·  **بَعْدِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **بَعْدِهِهٓ** hisham,ishaq |
| 7258 | 3:66 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 7265 | 3:66 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 7380 | 3:74 | `ٮرحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮرحمٮهه` hisham,ishaq | **بِرَحۡمَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِرَحْمَتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِرَحْمَتِهِه** hisham,ishaq |
| 7394 | 3:75 | `ٮوده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮودهه` hisham,ishaq | **يُؤَدِّهِۦٓ** hafs  ·  **يُؤَدِّهۡ** shubah,duri,susi  ·  **يُؤَدِّهِۦ** bazzi  ·  **يُؤَدِّهِ** qalun  ·  **يُوَ۬دِّهِۦٓ** warsh  ·  **يُؤَدِّهِهٓ** hisham,ishaq  ·  **يُّؤَدِّهْ** khalaf  ·  **يُؤَدِّهْ** khallad  ·  **يُؤَدِّهِۦٓ** abu-al-harith  ·  **يُوَدِّهْ** ibn-wardan,ibn-jammaz  ·  **يُؤَدِّهِ** ruways,rawh |
| 7402 | 3:75 | `ٮوده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮودهه` hisham,ishaq | **يُؤَدِّهِۦٓ** hafs  ·  **يُؤَدِّهۡ** shubah,duri,susi  ·  **يُؤَدِّهِۦ** bazzi  ·  **يُؤَدِّهِ** qalun  ·  **يُوَ۬دِّهِۦٓ** warsh  ·  **يُؤَدِّهِهٓ** hisham,ishaq  ·  **يُؤَدِّهْ** khalaf,khallad  ·  **يُؤَدِّهِۦٓ** abu-al-harith  ·  **يُوَدِّهْ** ibn-wardan,ibn-jammaz  ·  **يُؤَدِّهِ** ruways,rawh |
| 7426 | 3:76 | `ٮعهده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعهدهه` hisham,ishaq | **بِعَهۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِعَهْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِعَهْدِهِه** hisham,ishaq |
| 7546 | 3:81 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 7701 | 3:91 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 7723 | 3:92 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 7736 | 3:93 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نَفْسِهِه** hisham,ishaq |
| 7865 | 3:101 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **إِلَىٰۜرَٰطࣲ** ruways |
| 7874 | 3:102 | `ٮڡاٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡاٮهه` hisham,ishaq | **تُقَاتِهِۦ** hafs,shubah,bazzi,qalun,duri,susi,khalaf,khallad,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **تُقٜاتِهِۦ** warsh  ·  **تُقَاتِهِه** hisham,ishaq  ·  **تُق۪اتِهِۦ** abu-al-harith |
| 7897 | 3:103 | `ٮٮعمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮعمٮهه` hisham,ishaq | **بِنِعۡمَتِهِۦٓ** hafs,shubah,duri  ·  **بِنِعۡمَتِهِۦ** bazzi,susi  ·  **بِنِعْمَتِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِنِعْمَتِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **بِنِعْمَتِهِهٓ** hisham,ishaq |
| 7911 | 3:103 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 8176 | 3:119 | `كله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `كلهه` hisham,ishaq | **كُلِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **كُلِّهِه** hisham,ishaq  ·  **كُلِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 8286 | 3:126 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 8354 | 3:133 | `وسارعوا` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `سارعوا` qalun,warsh,hisham,ibn-wardan,ibn-jammaz | **وَسَارِعُوٓاْ** hafs,shubah,duri,khalaf,khallad,abu-al-harith,ishaq  ·  **وَسَارِعُواْ** bazzi,susi,ruways,rawh  ·  **سَارِعُواْ** qalun,ibn-wardan,ibn-jammaz  ·  **سَارِعُوٓاْ** warsh,hisham |
| 8540 | 3:145 | `ٮوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮوٮهه` hisham,ishaq | **نُؤۡتِهِۦ** hafs,bazzi  ·  **نُؤۡتِهۡ** shubah,duri  ·  **نُؤْتِهِ** qalun,ruways,rawh  ·  **نُوتِهِۦ** warsh  ·  **نُوتِهۡ** susi  ·  **نُؤْتِهِه** hisham,ishaq  ·  **نُؤْتِهْ** khalaf,khallad  ·  **نُؤْتِهِۦ** abu-al-harith  ·  **نُوتِهْ** ibn-wardan,ibn-jammaz |
| 8546 | 3:145 | `ٮوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮوٮهه` hisham,ishaq | **نُؤۡتِهِۦ** hafs,bazzi  ·  **نُؤۡتِهۡ** shubah,duri  ·  **نُؤْتِهِ** qalun,ruways,rawh  ·  **نُوتِهِۦ** warsh  ·  **نُوتِهۡ** susi  ·  **نُؤْتِهِه** hisham,ishaq  ·  **نُؤْتِهْ** khalaf,khallad  ·  **نُؤْتِهِۦ** abu-al-harith  ·  **نُوتِهْ** ibn-wardan,ibn-jammaz |
| 8630 | 3:151 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 8643 | 3:152 | `ٮادٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮادٮهه` hisham,ishaq | **بِإِذۡنِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِإِذْنِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِإِذْنِهِه** hisham,ishaq |
| 8828 | 3:156 | `ٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحٮه` hisham,ishaq | **يُحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **يُحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **يُحْيِه** hisham,ishaq |
| 8852 | 3:158 | `لالى` hafs,shubah,bazzi,qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `لاالى` duri,susi | **لَإِلَى** hafs,shubah,bazzi,qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **لَإِاْلَى** duri,susi |
| 8898 | 3:160 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 8958 | 3:164 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 9066 | 3:170 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 9224 | 3:179 | `رسله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رسلهه` hisham,ishaq | **رُّسُلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رُّسُلِهِه** hisham,ishaq  ·  **رُّسُلِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 9229 | 3:179 | `ورسله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسلهه` hisham,ishaq | **وَرُسُلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرُسُلِهِه** hisham,ishaq |
| 9244 | 3:180 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضۡلِه** susi  ·  **فَضْلِهِه** hisham,ishaq |
| 9255 | 3:180 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 9334 | 3:184 | `والرٮر` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `وٮالرٮر` hisham | **وَٱلزُّبُرِ** hafs,shubah,bazzi  ·  **وَالزُّبُرِ** qalun,warsh  ·  **وَاَلزُّبُرِ** duri  ·  **وَࡱلزُّبُرِ** susi  ·  **وَبِٱلزُّبُرِ** hisham  ·  **وَٱلزُّبُرِ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 9335 | 3:184 | `والكٮٮ` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `وٮالكٮٮ` hisham | **وَٱلۡكِتَٰبِ** hafs,shubah,bazzi  ·  **وَالْكِتَٰبِ** qalun,warsh  ·  **وَاَلۡكِتَٰبِ** duri  ·  **وَࡱلۡكِتَٰبِ** susi  ·  **وَبِٱلْكِتَٰبِ** hisham  ·  **وَٱلْكِتَٰبِ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 9399 | 3:187 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 9516 | 3:195 | `اصٮع` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `اٮٮلااصٮع` ruways,rawh | **أُضِيعُ** hafs,shubah,bazzi,qalun,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  **أُضِيع** susi  ·  **أَنِّيلَاأُضِيعُ** ruways,rawh |
| 9650 | 4:1 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 9792 | 4:8 | `والٮٮمى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `الٮٮمى` khalaf | **وَٱلۡيَتَٰمَىٰ** hafs,shubah,bazzi  ·  **وَالْيَتَٰمَىٰ** qalun  ·  **وَالْيَتَٰمٜىٰ** warsh  ·  **وَاَلۡيَتَٰمَىٰ** duri  ·  **وَࡱلۡيَتَٰمَىٰ** susi  ·  **وَٱلْيَتَٰمَىٰ** hisham,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ٱلْيَتَٰم۪ىٰ** khalaf  ·  **وَٱلْيَتَٰم۪ىٰ** khallad,abu-al-harith,ishaq |
| 10241 | 4:24 | `واحل` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `واحدل` hisham | **وَأُحِلَّ** hafs  ·  **وَأَحَلَّ** shubah,bazzi,qalun,warsh,duri,susi  ·  **وَأَحدلَّ** hisham  ·  **وَأُحِلَّ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  **وَأَحَلَّ** ruways,rawh |
| 10254 | 4:24 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 10264 | 4:24 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 10419 | 4:32 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 10434 | 4:32 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦٓ** hafs,shubah,duri  ·  **فَضۡلِهِۦ** bazzi,susi  ·  **فَضْلِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **فَضْلِهِهٓ** hisham,ishaq |
| 10507 | 4:35 | `اهله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اهلهه` hisham,ishaq | **أَهۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَهْلِهِۦ** qalun,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ࡰهْلِهِۦ** warsh  ·  **أَهْلِهِه** hisham,ishaq |
| 10526 | 4:36 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 10564 | 4:37 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 10720 | 4:46 | `مواصعه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `مواصعهه` hisham,ishaq | **مَّوَاضِعِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **مَّوَاضِعِهِه** hisham,ishaq  ·  **مَّوَاضِعِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 10786 | 4:48 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 10821 | 4:50 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 10873 | 4:54 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 10886 | 4:55 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 10953 | 4:58 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 11010 | 4:60 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 11120 | 4:66 | `ڡلٮل` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ڡلٮلا` hisham | **قَلِيلࣱ** hafs,shubah,bazzi,qalun,warsh,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **قَلِيلٞ** duri  ·  **قَلِيلاࣰ** hisham |
| 11127 | 4:66 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 11139 | 4:68 | `ولهدٮٮهم` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `ولهدٮٮهمرطا` ruways | **وَلَهَدَيۡنَٰهُمۡ** hafs,shubah,duri,susi  ·  **وَلَهَدَيۡنَٰهُمُۥ** bazzi  ·  **وَلَهَدَيْنَٰهُمْ** qalun,warsh,hisham,khallad,abu-al-harith,rawh,ishaq  ·  **وَّلَهَدَيْنَٰهُمْ** khalaf  ·  **وَلَهَدَيْنَٰهُمۥُ** ibn-wardan,ibn-jammaz  ·  **وَلَهَدَيْنَٰهُمْۜرَٰطࣰا** ruways |
| 11345 | 4:78 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 11353 | 4:78 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 11443 | 4:83 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 11677 | 4:92 | `اهله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اهلهه` hisham,ishaq | **أَهۡلِهِۦٓ** hafs,shubah,duri  ·  **أَهۡلِهِۦ** bazzi,susi  ·  **أَهْلِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أَهْلِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **أَهْلِهِهٓ** hisham,ishaq |
| 11702 | 4:92 | `اهله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اهلهه` hisham,ishaq | **أَهۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَهْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أَهْلِهِه** hisham,ishaq |
| 11878 | 4:100 | `ٮٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮٮهه` hisham,ishaq | **بَيۡتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَيْتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَيْتِهِه** hisham,ishaq |
| 11882 | 4:100 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 12116 | 4:111 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نَفْسِهِه** hisham,ishaq |
| 12128 | 4:112 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 12207 | 4:115 | `ٮوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮولهه` hisham,ishaq | **نُوَلِّهِۦ** hafs,bazzi,warsh  ·  **نُوَلِّهۡ** shubah,duri  ·  **نُوَلِّهِ** qalun  ·  **نُّوَلِّهۡ** susi  ·  **نُوَلِّهِه** hisham,ishaq  ·  **نُوَلِّهْ** khalaf,khallad,ibn-wardan,ibn-jammaz  ·  **نُوَلِّهِۦ** abu-al-harith  ·  **نُوَلِّهِ** ruways,rawh |
| 12210 | 4:115 | `وٮصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وٮصلهه` hisham,ishaq | **وَنُصۡلِهِۦ** hafs,bazzi  ·  **وَنُصۡلِهۡ** shubah,duri,susi  ·  **وَنُصْلِهِ** qalun,ruways,rawh  ·  **وَنُصْلِهِۦ** warsh,abu-al-harith  ·  **وَنُصْلِهِه** hisham,ishaq  ·  **وَنُصْلِهْ** khalaf,khallad,ibn-wardan,ibn-jammaz |
| 12220 | 4:116 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 12237 | 4:117 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 12319 | 4:123 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 12412 | 4:127 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 12471 | 4:130 | `سعٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سعٮهه` hisham,ishaq | **سَعَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَعَتِهِه** hisham,ishaq |
| 12586 | 4:136 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 12591 | 4:136 | `رسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رسولهه` hisham,ishaq | **رَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَسُولِهِه** hisham,ishaq |
| 12600 | 4:136 | `وملٮكٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وملٮكٮهه` hisham,ishaq | **وَمَلَٰٓئِكَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَمَلَٰٓئِكَتِهِه** hisham,ishaq |
| 12601 | 4:136 | `وكٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وكٮٮهه` hisham,ishaq | **وَكُتُبِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَكُتُبِهِه** hisham,ishaq |
| 12602 | 4:136 | `ورسله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسلهه` hisham,ishaq | **وَرُسُلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرُسُلِهِه** hisham,ishaq |
| 12670 | 4:140 | `عٮره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮرهه` hisham,ishaq | **غَيۡرِهِۦٓ** hafs,shubah,duri  ·  **غَيۡرِهِۦ** bazzi,susi  ·  **غَيْرِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **غَيْرِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **غَيْرِهِهٓ** hisham,ishaq |
| 12842 | 4:150 | `ورسله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسلهه` hisham,ishaq | **وَرُسُلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرُسُلِهِه** hisham,ishaq |
| 12848 | 4:150 | `ورسله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسلهه` hisham,ishaq | **وَرُسُلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرُسُلِهِه** hisham,ishaq |
| 12871 | 4:152 | `ورسله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسلهه` hisham,ishaq | **وَرُسُلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرُسُلِهِه** hisham,ishaq |
| 12994 | 4:157 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 13017 | 4:159 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 13019 | 4:159 | `موٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `موٮهه` hisham,ishaq | **مَوۡتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **مَوْتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **مَوْتِهِه** hisham,ishaq |
| 13088 | 4:163 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 13140 | 4:166 | `ٮعلمه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعلمهه` hisham,ishaq | **بِعِلۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِعِلْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِعِلْمِهِه** hisham,ishaq |
| 13230 | 4:171 | `ورسله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسلهه` hisham,ishaq | **وَرُسُلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرُسُلِهِه** hisham,ishaq |
| 13269 | 4:172 | `عٮادٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادٮهه` hisham,ishaq | **عِبَادَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادَتِهِه** hisham,ishaq |
| 13283 | 4:173 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 13316 | 4:175 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 13323 | 4:175 | `الٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮهرطا` ruways | **إِلَيۡهِ** hafs,shubah,duri,susi  ·  **إِلَيۡهِۦ** bazzi  ·  **إِلَيْهِ** qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **إِلَيْهِۜرَٰطࣰا** ruways |
| 13461 | 5:3 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 13467 | 5:3 | `اكل` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ااكل` khalaf | **أَكَلَ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **أَاكَلَ** khalaf |
| 13654 | 5:7 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 13787 | 5:13 | `مواصعه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `مواصعهه` hisham,ishaq | **مَّوَاضِعِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **مَّوَاضِعِهِه** hisham,ishaq  ·  **مَّوَاضِعِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 13792 | 5:13 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 13820 | 5:14 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 13870 | 5:16 | `ٮادٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮادٮهه` hisham,ishaq | **بِإِذۡنِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِإِذْنِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِإِذْنِهِه** hisham,ishaq |
| 13872 | 5:16 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **إِلَىٰۜرَٰطࣲ** ruways |
| 13978 | 5:20 | `لڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لڡومهه` hisham,ishaq | **لِقَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِقَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِقَوْمِهِه** hisham,ishaq |
| 14061 | 5:24 | `ڡڡٮلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `ڡڡٮا` ruways,rawh | **فَقَٰتِلَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **فَقَٰتِلَا** bazzi,qalun,susi,ibn-wardan,ibn-jammaz  ·  **فَقَٰتِا** ruways,rawh |
| 14069 | 5:25 | `املك` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `اٮٮلااملك` ruways,rawh | **أَمۡلِكُ** hafs,shubah,bazzi,duri,susi  ·  **أَمْلِكُ** qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  **إِنِّيلَاأَمْلِكُ** ruways,rawh |
| 14124 | 5:28 | `ٮدى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮدٮا` hisham | **يَدِيَ** hafs,qalun,warsh,duri,susi,ibn-wardan,ibn-jammaz  ·  **يَدِيٓ** shubah,khallad,abu-al-harith,ishaq  ·  **يَدِي** bazzi,ruways,rawh  ·  **يَدِيا** hisham  ·  **يَّدِيٓ** khalaf |
| 14276 | 5:35 | `سٮٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮٮلهه` hisham,ishaq | **سَبِيلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَبِيلِهِه** hisham,ishaq |
| 14292 | 5:36 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 14332 | 5:39 | `طلمه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `طلمهه` hisham,ishaq | **ظُلۡمِهِۦ** hafs,shubah,bazzi,duri  ·  **ظُلْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ظُّلۡمِهِۦ** susi  ·  **ظُلْمِهِه** hisham,ishaq |
| 14391 | 5:41 | `مواصعه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `مواصعهه` hisham,ishaq | **مَوَاضِعِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **مَوَاضِعِهِه** hisham,ishaq |
| 14528 | 5:45 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 14719 | 5:52 | `عٮده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮدهه` hisham,ishaq | **عِندِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِندِهِه** hisham,ishaq |
| 14727 | 5:53 | `وٮڡول` hafs,shubah,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ٮڡول` bazzi,qalun,warsh,hisham,ibn-wardan,ibn-jammaz | **وَيَقُولُ** hafs,shubah,khalaf,khallad,abu-al-harith,ishaq  ·  **يَقُولُ** bazzi,qalun,warsh,hisham,ibn-wardan,ibn-jammaz  ·  **وَيَقُولَ** duri,susi,ruways,rawh |
| 14746 | 5:54 | `ٮرٮد` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ٮرٮدد` qalun,warsh,hisham,ibn-wardan,ibn-jammaz | **يَرۡتَدَّ** hafs,shubah,bazzi,duri,susi  ·  **يَّرْتَدِدْ** qalun,warsh  ·  **يَرْتَدِدْ** hisham,ibn-wardan,ibn-jammaz  ·  **يَّرْتَدَّ** khalaf  ·  **يَرْتَدَّ** khallad,abu-al-harith,ruways,rawh,ishaq |
| 14749 | 5:54 | `دٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دٮٮهه` hisham,ishaq | **دِينِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دِينِهِه** hisham,ishaq |
| 14895 | 5:61 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 15023 | 5:67 | `رسالٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `رسالٮهه` hisham | **رِسَالَتَهُۥ** hafs,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ishaq  ·  **رِسَالَٰتِهِۦ** shubah,qalun,warsh,ibn-wardan,ibn-jammaz  ·  **رِسَالَٰتِهِه** hisham  ·  **رِسَالَتِٰهِۦ** ruways,rawh |
| 15424 | 5:88 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh  ·  `ٮهه` hisham,ruways,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh  ·  **بِهِه** hisham,ruways,ishaq |
| 15468 | 5:89 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh  ·  `اٮٮهه` hisham,ruways,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh  ·  **ءَايَٰتِهِه** hisham,ruways,ishaq |
| 15585 | 5:95 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 15602 | 5:95 | `امره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `امرهه` hisham,ishaq | **أَمۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَمْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أَمْرِهِه** hisham,ishaq |
| 15833 | 5:106 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 16111 | 5:117 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 16241 | 6:5 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 16323 | 6:10 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 16431 | 6:18 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 16450 | 6:19 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 16494 | 6:21 | `ٮاٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮاٮٮهه` hisham,ishaq | **بِـَٔايَٰتِهِۦٓ** hafs,shubah,warsh,duri  ·  **بِـَٔايَٰتِهِۦ** bazzi,qalun  ·  **بِّـَٔايَٰتِهِۦ** susi  ·  **بَِٔايَٰتِهِهٓ** hisham,ishaq  ·  **بَِٔايَٰتِهِۦٓ** khalaf,khallad,abu-al-harith  ·  **بَِٔايَٰتِهِۦ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 16668 | 6:32 | `وللدار` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ولدار` hisham | **وَلَلدَّارُ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **وَلَدَارُ** hisham  ·  **وَّلَلدَّارُ** khalaf  ·  **وَلَلدَّارُ** khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 16755 | 6:37 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَّبِّهِه** hisham,ishaq  ·  **رَّبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 16804 | 6:39 | `على` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `علٮرط` ruways | **عَلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **عَلَىٰۜرَٰطࣲ** ruways |
| 16863 | 6:44 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 16987 | 6:51 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 17055 | 6:54 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 17094 | 6:57 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 17099 | 6:57 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 17115 | 6:58 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 17179 | 6:61 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 17216 | 6:63 | `اٮحٮٮا` hafs,shubah,khalaf,khallad,abu-al-harith,ishaq  ·  `اٮحٮٮٮا` bazzi,qalun,warsh,duri,susi,hisham,ibn-wardan,ibn-jammaz,ruways,rawh | **أَنجَىٰنَا** hafs,shubah  ·  **أَنجَيۡتَنَا** bazzi,duri,susi  ·  **أَنجَيْتَنَا** qalun,hisham,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ࡰنجَيْتَنَا** warsh  ·  **أَنج۪ىٰنَا** khalaf,khallad,abu-al-harith,ishaq |
| 17218 | 6:63 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 17260 | 6:66 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِّهِۦ** susi  ·  **بِهِه** hisham,ishaq |
| 17285 | 6:68 | `عٮره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮرهه` hisham,ishaq | **غَيۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **غَيْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **غَيْرِهِه** hisham,ishaq |
| 17318 | 6:70 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 17521 | 6:80 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 17546 | 6:81 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 17572 | 6:83 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 17592 | 6:84 | `درٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `درٮٮهه` hisham,ishaq | **ذُرِّيَّتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **ذُرِّيَّتِهِه** hisham,ishaq  ·  **ذُرِّيَّتِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 17602 | 6:85 | `وركرٮا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `وركرٮاا` ruways,rawh | **وَزَكَرِيَّا** hafs  ·  **وَزَكَرِيَّآءَ** shubah,bazzi,qalun,warsh,duri,susi  ·  **وَزَكَرِيَّاءَ** hisham  ·  **وَزَكَرِيَّا** khalaf,khallad,abu-al-harith,ishaq  ·  **وَزَكَرِيَّآءَ** ibn-wardan,ibn-jammaz  ·  **وَزَكَرِيَّااءَ** ruways,rawh |
| 17623 | 6:87 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **إِلَىٰۜرَٰطࣲ** ruways |
| 17630 | 6:88 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 17634 | 6:88 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 17679 | 6:91 | `ڡدره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡدرهه` hisham,ishaq | **قَدۡرِهِۦٓ** hafs,shubah,duri  ·  **قَدۡرِهِۦ** bazzi,susi  ·  **قَدْرِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَدْرِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **قَدْرِهِهٓ** hisham,ishaq |
| 17695 | 6:91 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 17736 | 6:92 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 17788 | 6:93 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **اٰيَٰتِهِۦ** warsh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 17884 | 6:99 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 17911 | 6:99 | `ٮمره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮمرهه` hisham,ishaq | **ثَمَرِهِۦٓ** hafs,shubah,warsh,duri  ·  **ثَمَرِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ثَمَرِهِهٓ** hisham  ·  **ثُمُرِهِۦٓ** khalaf,khallad,abu-al-harith  ·  **ثُمُرِهِهٓ** ishaq |
| 17914 | 6:99 | `وٮٮعه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وٮٮعهه` hisham,ishaq | **وَيَنۡعِهِۦٓ** hafs,shubah,duri  ·  **وَيَنۡعِهِۦ** bazzi,susi  ·  **وَيَنْعِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَيَنْعِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **وَيَنْعِهِهٓ** hisham,ishaq |
| 17986 | 6:104 | `ڡلٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡلٮڡسهه` hisham,ishaq | **فَلِنَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَلِنَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَلِنَفْسِهِه** hisham,ishaq |
| 18080 | 6:110 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 18174 | 6:115 | `لكلمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لكلمٮهه` hisham,ishaq | **لِكَلِمَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِّكَلِمَٰتِهِۦ** susi  ·  **لِكَلِمَٰتِهِه** hisham,ishaq |
| 18203 | 6:117 | `سٮٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮٮلهه` hisham,ishaq | **سَبِيلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَبِيلِهِه** hisham,ishaq |
| 18215 | 6:118 | `ٮاٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮاٮٮهه` hisham,ishaq | **بِـَٔايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **بَِٔايَٰتِهِه** hisham,ishaq  ·  **بَِٔايَٰتِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 18287 | 6:122 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 18335 | 6:124 | `رسالٮه` hafs,bazzi  ·  `رسلٮه` shubah,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رسلٮهه` hisham,ishaq | **رِسَالَتَهُۥ** hafs,bazzi  ·  **رِسَٰلَٰتِهِۦ** shubah,qalun,warsh,duri,khallad,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رِّسَٰلَٰتِهِۦ** susi  ·  **رِسَٰلَٰتِهِه** hisham  ·  **رِسَٰلَتِٰهِۦ** khalaf,abu-al-harith  ·  **رِسَٰلَتِٰهِه** ishaq |
| 18375 | 6:126 | `وهدا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `وهدارط` ruways | **وَهَٰذَا** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **وَهَٰذَاۜرَٰطُ** ruways |
| 18578 | 6:138 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **هَٰذِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِهٓ** hisham,ishaq |
| 18663 | 6:141 | `ٮمره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮمرهه` hisham,ishaq | **ثَمَرِهِۦٓ** hafs,shubah,warsh,duri  ·  **ثَمَرِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ثَمَرِهِهٓ** hisham  ·  **ثُمُرِهِۦٓ** khalaf,khallad,abu-al-harith  ·  **ثُمُرِهِهٓ** ishaq |
| 18669 | 6:141 | `حصاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حصادهه` hisham,ishaq | **حَصَادِهِۦ** hafs,shubah,duri,susi,ruways,rawh  ·  **حِصَادِهِۦ** bazzi,qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz  ·  **حَصَادِهِه** hisham  ·  **حِصَادِهِه** ishaq |
| 18783 | 6:145 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 18916 | 6:151 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 18946 | 6:151 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 18981 | 6:152 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 18985 | 6:153 | `هدا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `هدارطى` ruways | **هَٰذَا** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **هَٰذَاۜرَٰطِي** ruways |
| 18995 | 6:153 | `سٮٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮٮلهه` hisham,ishaq | **سَبِيلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَبِيلِهِه** hisham,ishaq |
| 18998 | 6:153 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 19151 | 6:161 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **إِلَىٰۜرَٰطࣲ** ruways |
| 19241 | 7:2 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 19253 | 7:3 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 19257 | 7:3 | `ٮدكروں` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮٮدكروں` hisham | **تَذَكَّرُونَ** hafs  ·  **تَذَّكَّرُونَ** shubah,bazzi,qalun,warsh,duri,susi  ·  **يَتَذَكَّرُونَ** hisham  ·  **تَذَكَّرُونَ** khalaf,khallad,abu-al-harith,ishaq  ·  **تَذَّكَّرُونَ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 19382 | 7:16 | `لهم` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `لهمرطك` ruways | **لَهُمۡ** hafs,shubah,duri,susi  ·  **لَهُمُۥ** bazzi  ·  **لَهُمْ** qalun,warsh,hisham,khalaf,khallad,abu-al-harith,rawh,ishaq  ·  **لَهُمۥُ** ibn-wardan,ibn-jammaz  ·  **لَهُمْۜرَٰطَكَ** ruways |
| 19642 | 7:32 | `لعٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لعٮادهه` hisham,ishaq | **لِعِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِعِبَادِهِه** hisham,ishaq |
| 19681 | 7:33 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 19697 | 7:34 | `ٮسٮاحروں` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ٮسٮحروں` qalun,warsh,ibn-wardan,ibn-jammaz | **يَسۡتَأۡخِرُونَ** hafs,shubah,bazzi,duri  ·  **يَسْتَـْٔخِرُونَ** qalun  ·  **يَسْتَٰخِرُونَ** warsh,ibn-wardan,ibn-jammaz  ·  **يَسۡتَاخِرُونَ** susi  ·  **يَسْتَأْخِرُونَ** hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 19739 | 7:37 | `ٮاٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮاٮٮهه` hisham,ishaq | **بِـَٔايَٰتِهِۦٓ** hafs,shubah,warsh,duri  ·  **بِـَٔايَٰتِهِۦ** bazzi,qalun  ·  **بِّـَٔايَٰتِهِۦ** susi  ·  **بَِٔايَٰتِهِهٓ** hisham,ishaq  ·  **بَِٔايَٰتِهِۦٓ** khalaf,khallad,abu-al-harith  ·  **بَِٔايَٰتِهِۦ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 19885 | 7:43 | `وما` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ما` hisham | **وَمَا** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **مَا** hisham |
| 19948 | 7:46 | `ٮعرڡوں` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮعرڡوٮلا` khalaf | **يَعۡرِفُونَ** hafs,shubah,bazzi,duri,susi  ·  **يَعْرِفُونَ** qalun,warsh,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **يَّعْرِفُونَُلا** khalaf |
| 20113 | 7:54 | `ٮامره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮامرهه` hisham,ishaq | **بِأَمۡرِهِۦٓ** hafs,shubah,duri  ·  **بِأَمۡرِهِۦ** bazzi,susi  ·  **بِأَمْرِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَمْرِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **بِأَمْرِهِهٓ** hisham,ishaq |
| 20152 | 7:57 | `رحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحمٮهه` hisham,ishaq | **رَحۡمَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **رَحْمَتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَحْمَتِهِه** hisham,ishaq |
| 20165 | 7:57 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 20179 | 7:58 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 20195 | 7:59 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 20214 | 7:60 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦٓ** hafs,shubah,duri  ·  **قَوۡمِهِۦ** bazzi,susi  ·  **قَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **قَوْمِهِهٓ** hisham,ishaq |
| 20288 | 7:66 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦٓ** hafs,shubah,duri  ·  **قَوۡمِهِۦ** bazzi,susi  ·  **قَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **قَوْمِهِهٓ** hisham,ishaq |
| 20414 | 7:73 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 20455 | 7:75 | `ڡال` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `وڡال` hisham | **قَالَ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **وَقَالَ** hisham |
| 20460 | 7:75 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 20471 | 7:75 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَّبِّهِه** hisham,ishaq  ·  **رَّبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 20476 | 7:75 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 20484 | 7:76 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 20524 | 7:80 | `لڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لڡومهه` hisham,ishaq | **لِقَوۡمِهِۦٓ** hafs,shubah,duri  ·  **لِقَوۡمِهِۦ** bazzi  ·  **لِقَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِقَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **لِّقَوۡمِهِۦ** susi  ·  **لِقَوْمِهِهٓ** hisham,ishaq |
| 20534 | 7:81 | `اٮكم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮٮكم` hisham | **إِنَّكُمۡ** hafs  ·  **أَءِنَّكُمۡ** shubah  ·  **أَࢇنَّكُمُۥ** bazzi  ·  **إِنَّكُمْ** qalun,warsh  ·  **أَٰ۟نَّكُمۡ** duri  ·  **أَٰࢇنَّكُمۡ** susi  ·  **أَٰءِىنَّكُمْ** hisham  ·  **أَءِنَّكُمْ** khalaf,khallad,abu-al-harith,rawh,ishaq  ·  **إِنَّكُمۥُ** ibn-wardan,ibn-jammaz  ·  **أَءنَّكُمْ** ruways |
| 20548 | 7:82 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,khalaf,ishaq | **قَوۡمِهِۦٓ** hafs,shubah,duri  ·  **قَوۡمِهِۦ** bazzi,susi  ·  **قَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِۦٓ** warsh,khallad,abu-al-harith  ·  **قَوْمِهِهٓ** hisham,khalaf,ishaq |
| 20612 | 7:86 | `ٮكل` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `ٮكلرط` ruways | **بِكُلِّ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **بِكُلِّ** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **بِكُلِّۜرَٰطࣲ** ruways |
| 20621 | 7:86 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,khalaf,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,khalaf,ishaq |
| 20641 | 7:87 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,khalaf,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,khalaf,ishaq |
| 20658 | 7:88 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 20721 | 7:90 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 20820 | 7:98 | `اوامں` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `او` ibn-wardan,ibn-jammaz | **أَوَأَمِنَ** hafs,shubah,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **أَوۡأَمِنَ** bazzi  ·  **أَوْأَمِنَ** qalun,hisham  ·  **أَوَࡰمِنَ** warsh  ·  **أَوْ** ibn-wardan,ibn-jammaz |
| 20899 | 7:103 | `وملاٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وملاٮهه` hisham,ishaq | **وَمَلَإِيْهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَمَلَإِيْهِه** hisham,ishaq |
| 20973 | 7:111 | `ارحه` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ارحهه` ishaq | **أَرۡجِهۡ** hafs,shubah  ·  **أَرۡجِـٔۡهُۥ** bazzi  ·  **أَرْجِهِ** qalun,ibn-wardan  ·  **أَرْجِهِۦ** warsh,abu-al-harith,ibn-jammaz  ·  **أَرۡجِـٔۡهُ** duri,susi  ·  **أَرْجِْٔهُۥ** hisham  ·  **أَرْجِهْ** khalaf,khallad  ·  **أَرْجِْٔهُ** ruways,rawh  ·  **أَرْجِهِه** ishaq |
| 20987 | 7:113 | `اں` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮں` hisham | **إِنَّ** hafs,bazzi,qalun,warsh  ·  **أَءِنَّ** shubah  ·  **أَٰ۟نَّ** duri  ·  **أَٰࢇنَّ** susi  ·  **أَٰءِىنَّ** hisham  ·  **أَءِنَّ** khalaf,khallad,abu-al-harith,rawh,ishaq  ·  **إِنَّ** ibn-wardan,ibn-jammaz  ·  **أَءنَّ** ruways |
| 21054 | 7:123 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 21115 | 7:127 | `وٮسٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وٮسٮحٮه` hisham,ishaq | **وَنَسۡتَحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **وَنَسْتَحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَنَسْتَحْيِه** hisham,ishaq |
| 21133 | 7:128 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 21173 | 7:131 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 21193 | 7:132 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 21356 | 7:142 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦٓ** hafs,shubah,warsh,duri  ·  **رَبِّهِۦ** bazzi,qalun,susi  ·  **رَبِّهِهٓ** hisham,ishaq  ·  **رَبِّهِۦٓ** khalaf,khallad,abu-al-harith  ·  **رَبِّهِۦ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 21399 | 7:143 | `دكا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `دكاا` khallad | **دَكࣰّا** hafs,shubah,bazzi,susi  ·  **دَكّاࣰ** qalun,warsh  ·  **دَكّٗا** duri  ·  **دَكࣰّا** hisham,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دَكَّآءَ** khalaf,abu-al-harith  ·  **دَكَّااءَ** khallad  ·  **دَكَّاءَ** ishaq |
| 21418 | 7:144 | `ٮرسلٮى` hafs,shubah,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,ishaq  ·  `ٮرسالٮى` bazzi,qalun,warsh,ibn-wardan,ibn-jammaz,rawh | **بِرِسَٰلَٰتِي** hafs,shubah,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,ishaq  ·  **بِرِسَالَتِي** bazzi,ibn-wardan,ibn-jammaz,rawh  ·  **بِرِسَالَتِے** qalun,warsh |
| 21499 | 7:148 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 21539 | 7:150 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 21684 | 7:156 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِّهِۦ** susi  ·  **بِهِه** hisham,ishaq |
| 21691 | 7:156 | `ڡساكٮٮها` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ڡسااكٮٮها` khalaf | **فَسَأَكۡتُبُهَا** hafs,shubah,bazzi,duri,susi  ·  **فَسَأَكْتُبُهَا** qalun,warsh,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **فَسَأَاكْتُبُهَا** khalaf |
| 21732 | 7:157 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 21760 | 7:158 | `ٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحٮه` hisham,ishaq | **يُحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **يُحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **يُحْيِه** hisham,ishaq |
| 21770 | 7:158 | `وكلمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وكلمٮهه` hisham,ishaq | **وَكَلِمَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَكَلِمَٰتِهِه** hisham,ishaq |
| 21780 | 7:159 | `وٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وٮهه` hisham,ishaq | **وَبِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَبِهِه** hisham,ishaq |
| 21840 | 7:161 | `ٮعڡر` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮعڡدر` hisham | **نَّغۡفِرۡ** hafs,shubah,bazzi  ·  **تُغْفَرْ** qalun,warsh,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نَّغۡفِر** duri,susi  ·  **تُغْفدرْ** hisham  ·  **نَّغْفِرْ** khalaf,khallad,abu-al-harith,ishaq |
| 21912 | 7:165 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 22186 | 7:180 | `اسمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اسمٮهه` hisham,ishaq | **أَسۡمَٰٓئِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَسْمَٰٓئِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أَسْمَٰٓئِهِه** hisham,ishaq |
| 22196 | 7:181 | `وٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وٮهه` hisham,ishaq | **وَبِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَبِهِه** hisham,ishaq |
| 22336 | 7:189 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 22423 | 7:195 | `كٮدوں` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `كٮدوٮهه` hisham | **كِيدُونِ** hafs,shubah,bazzi,qalun,warsh,khalaf,khallad,abu-al-harith,ishaq  ·  **كِيدُونِۦ** duri,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **كِيدُونِهه** hisham |
| 22438 | 7:197 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 22547 | 7:206 | `عٮادٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادٮهه` hisham,ishaq | **عِبَادَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادَتِهِه** hisham,ishaq |
| 22645 | 8:7 | `ٮكلمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮكلمٮهه` hisham,ishaq | **بِكَلِمَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِكَلِمَٰتِهِه** hisham,ishaq |
| 22673 | 8:10 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 22696 | 8:11 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 22887 | 8:24 | `وڡلٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وڡلٮهه` hisham,ishaq | **وَقَلۡبِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **وَقَلْبِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَقَلْبِهِه** hisham,ishaq |
| 22917 | 8:26 | `ٮٮصره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮصرهه` hisham,ishaq | **بِنَصۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِنَصْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِنَصْرِهِه** hisham,ishaq |
| 23202 | 8:42 | `حى` hafs,duri,susi,hisham,khalaf,khallad,abu-al-harith  ·  `حٮى` shubah,bazzi,qalun,warsh,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq | **حَيَّ** hafs,duri,susi  ·  **حَـِۧيَ** shubah,bazzi  ·  **حَـۑِيَ** qalun  ·  **حَيِيَ** warsh  ·  **حَيَّ** hisham,khalaf,khallad,abu-al-harith  ·  **حَِۧيَ** ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 23482 | 8:60 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 23527 | 8:62 | `ٮٮصره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮصرهه` hisham,ishaq | **بِنَصۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِنَصْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِنَصْرِهِه** hisham,ishaq |
| 23549 | 8:64 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** hisham,khallad,abu-al-harith,ishaq  ·  **يَّٰٓأَيُّهَا** khalaf  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh |
| 23557 | 8:65 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh |
| 23650 | 8:70 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** hisham,khallad,abu-al-harith,ishaq  ·  **يَّٰٓأَيُّهَا** khalaf  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh |
| 23788 | 9:1 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **وَرَسُولِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِهٓ** hisham,ishaq |
| 23811 | 9:3 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **وَرَسُولِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِهٓ** hisham,ishaq |
| 23913 | 9:7 | `رسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رسولهه` hisham,ishaq | **رَسُولِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **رَسُولِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَسُولِهِهٓ** hisham,ishaq |
| 23952 | 9:9 | `سٮٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮٮلهه` hisham,ishaq | **سَبِيلِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **سَبِيلِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَبِيلِهِهٓ** hisham,ishaq |
| 24057 | 9:16 | `رسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رسولهه` hisham,ishaq | **رَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَسُولِهِه** hisham,ishaq |
| 24202 | 9:24 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 24205 | 9:24 | `سٮٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮٮلهه` hisham,ishaq | **سَبِيلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَبِيلِهِه** hisham,ishaq |
| 24210 | 9:24 | `ٮامره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮامرهه` hisham,ishaq | **بِأَمۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِأَمْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَمْرِهِه** hisham,ishaq |
| 24244 | 9:26 | `رسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رسولهه` hisham,ishaq | **رَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَسُولِهِه** hisham,ishaq |
| 24289 | 9:28 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦٓ** hafs,shubah,duri  ·  **فَضۡلِهِۦ** bazzi,susi  ·  **فَضْلِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **فَضْلِهِهٓ** hisham,ishaq |
| 24396 | 9:33 | `كله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `كلهه` hisham,ishaq | **كُلِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **كُلِّهِه** hisham,ishaq  ·  **كُلِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 24575 | 9:40 | `لصحٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لصحٮهه` hisham,ishaq | **لِصَٰحِبِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِّصَٰحِبِهِۦ** susi  ·  **لِصَٰحِبِهِه** hisham,ishaq |
| 24702 | 9:47 | `ولاوصعوا` hafs,shubah,bazzi,qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ولااوصعوا` duri,susi | **وَلَأَوۡضَعُواْ** hafs,shubah,bazzi  ·  **وَلَأَوْضَعُواْ** qalun,warsh,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **وَلَأَاْوۡضَعُواْ** duri,susi  ·  **وَلأََوْضَعُواْ** hisham  ·  **وَّلَأَوْضَعُواْ** khalaf |
| 24788 | 9:52 | `عٮده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮدهه` hisham,ishaq | **عِندِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **عِندِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِندِهِهٓ** hisham,ishaq |
| 24817 | 9:54 | `وٮرسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وٮرسولهه` hisham,ishaq | **وَبِرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَبِرَسُولِهِه** hisham,ishaq |
| 24896 | 9:59 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 25004 | 9:65 | `واٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `واٮٮهه` hisham,ishaq | **وَءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَءَايَٰتِهِه** hisham,ishaq |
| 25005 | 9:65 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 25165 | 9:73 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh |
| 25199 | 9:74 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 25229 | 9:75 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 25237 | 9:76 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 25239 | 9:76 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 25308 | 9:80 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 25384 | 9:84 | `ڡٮره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮرهه` hisham,ishaq | **قَبۡرِهِۦٓ** hafs,shubah,duri  ·  **قَبۡرِهِۦ** bazzi,susi  ·  **قَبْرِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبْرِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **قَبْرِهِهٓ** hisham,ishaq |
| 25388 | 9:84 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 25498 | 9:91 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 25623 | 9:97 | `رسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رسولهه` hisham,ishaq | **رَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَسُولِهِه** hisham,ishaq |
| 25665 | 9:99 | `رحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحمٮهه` hisham,ishaq | **رَحۡمَتِهِۦٓ** hafs,shubah,duri  ·  **رَحۡمَتِهِۦ** bazzi,susi  ·  **رَحْمَتِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَحْمَتِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **رَحْمَتِهِهٓ** hisham,ishaq |
| 25759 | 9:104 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 25795 | 9:107 | `والدٮں` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `الدٮں` qalun,warsh,hisham,ibn-wardan,ibn-jammaz | **وَٱلَّذِينَ** hafs,shubah,bazzi  ·  **ࡴ۬لذِينَ** qalun,warsh  ·  **وَاَلَّذِينَ** duri  ·  **وَࡱلَّذِينَ** susi  ·  **ٱلَّذِينَ** hisham,ibn-wardan,ibn-jammaz  ·  **وَّٱلَّذِينَ** khalaf  ·  **وَٱلَّذِينَ** khallad,abu-al-harith,ruways,rawh,ishaq |
| 25860 | 9:109 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 25909 | 9:111 | `ٮعهده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعهدهه` hisham,ishaq | **بِعَهۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِعَهْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِعَهْدِهِه** hisham,ishaq |
| 25916 | 9:111 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 26003 | 9:116 | `ٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحٮه` hisham,ishaq | **يُحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **يُحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **يُحْيِه** hisham,ishaq |
| 26097 | 9:120 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَّفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَّفْسِهِۦ** qalun,warsh  ·  **نَّفْسِهِه** hisham,ishaq  ·  **نَّفْسِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 26123 | 9:120 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 26197 | 9:124 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **هَٰذِهِۦ** bazzi,qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَّٰذِهِۦ** susi  ·  **هَٰذِهِهٓ** hisham,ishaq |
| 26337 | 10:3 | `ادٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ادٮهه` hisham,ishaq | **إِذۡنِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **إِذْنِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **إِذْنِهِه** hisham,ishaq |
| 26482 | 10:12 | `لحٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لحٮٮهه` hisham,ishaq | **لِجَنۢبِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **لِجَنۢبِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِجَنۢبِهِهٓ** hisham,ishaq |
| 26579 | 10:16 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 26585 | 10:16 | `ڡٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮلهه` hisham,ishaq | **قَبۡلِهِۦٓ** hafs,shubah,duri  ·  **قَبۡلِهِۦ** bazzi,susi  ·  **قَبْلِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبْلِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **قَبْلِهِهٓ** hisham,ishaq |
| 26597 | 10:17 | `ٮاٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮاٮٮهه` hisham,ishaq | **بِـَٔايَٰتِهِۦٓ** hafs,shubah,warsh,duri  ·  **بِـَٔايَٰتِهِۦ** bazzi,qalun  ·  **بِّـَٔايَٰتِهِۦ** susi  ·  **بَِٔايَٰتِهِهٓ** hisham,ishaq  ·  **بَِٔايَٰتِهِۦٓ** khalaf,khallad,abu-al-harith  ·  **بَِٔايَٰتِهِۦ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 26654 | 10:20 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَّبِّهِه** hisham,ishaq  ·  **رَّبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 26688 | 10:22 | `ٮسٮركم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ٮٮسركم` hisham,ibn-wardan,ibn-jammaz | **يُسَيِّرُكُمۡ** hafs,shubah,duri,susi  ·  **يُسَيِّرُكُمُۥ** bazzi  ·  **يُسَيِّرُكُمْ** qalun,warsh  ·  **يَنشُرُكُمْ** hisham  ·  **يُسَيِّرُكُمْ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **يَنشُرُكُمۥُ** ibn-wardan,ibn-jammaz |
| 26723 | 10:22 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 26761 | 10:24 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 26803 | 10:25 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,hisham,khalaf,khallad,abu-al-harith,rawh,ishaq  ·  **ࡹِلَىٰ** bazzi,qalun,warsh,susi  ·  **اِ۪لَىٰ** duri  ·  **اِلَىٰ** ibn-wardan,ibn-jammaz  ·  **ٱِلَىٰۜرَٰطࣲ** ruways |
| 27032 | 10:38 | `مٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `مٮلهه` hisham,ishaq | **مِّثۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **مِّثْلِهِۦ** qalun,warsh  ·  **مِّثْلِهِه** hisham,ishaq  ·  **مِّثْلِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 27047 | 10:39 | `ٮعلمه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعلمهه` hisham,ishaq | **بِعِلۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِعِلْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِعِلْمِهِه** hisham,ishaq |
| 27064 | 10:40 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 27069 | 10:40 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 27213 | 10:51 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 27217 | 10:51 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 27252 | 10:54 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 27281 | 10:56 | `ٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحٮه` hisham,ishaq | **يُحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **يُحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **يُحْيِه** hisham,ishaq |
| 27302 | 10:58 | `وٮرحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وٮرحمٮهه` hisham,ishaq | **وَبِرَحۡمَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **وَبِرَحْمَتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَبِرَحْمَتِهِه** hisham,ishaq |
| 27522 | 10:71 | `لڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لڡومهه` hisham,ishaq | **لِقَوۡمِهِۦ** hafs,shubah,bazzi,duri  ·  **لِقَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِّقَوۡمِهِۦ** susi  ·  **لِقَوْمِهِه** hisham,ishaq |
| 27585 | 10:74 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 27596 | 10:74 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 27612 | 10:75 | `وملاٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وملاٮهه` hisham,ishaq | **وَمَلَإِيْهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَمَلَإِيْهِه** hisham,ishaq |
| 27691 | 10:82 | `ٮكلمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮكلمٮهه` hisham,ishaq | **بِكَلِمَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِكَلِمَٰتِهِه** hisham,ishaq |
| 27701 | 10:83 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 27821 | 10:90 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 28018 | 10:104 | `ڡلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `ڡا` ruways,rawh | **فَلَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **فَلَا** bazzi,qalun,susi  ·  **فَلا** ibn-wardan,ibn-jammaz  ·  **فَا** ruways,rawh |
| 28038 | 10:105 | `للدٮں` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `للد` khalaf,abu-al-harith | **لِلدِّينِ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **لِلدِّينِ** hisham,khallad,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **لِلد** khalaf,abu-al-harith |
| 28075 | 10:107 | `لڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لڡصلهه` hisham,ishaq | **لِفَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِفَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِفَضْلِهِه** hisham,ishaq |
| 28077 | 10:107 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِّهِۦ** susi  ·  **بِهِه** hisham,ishaq |
| 28081 | 10:107 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 28097 | 10:108 | `لٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لٮڡسهه` hisham,ishaq | **لِنَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِنَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِنَفْسِهِه** hisham,ishaq |
| 28256 | 11:8 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 28299 | 11:12 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 28326 | 11:13 | `مٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `مٮلهه` hisham,ishaq | **مِّثۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **مِّثْلِهِۦ** qalun,warsh  ·  **مِّثْلِهِه** hisham,ishaq  ·  **مِّثْلِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 28388 | 11:17 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَّبِّهِه** hisham,ishaq  ·  **رَّبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 28393 | 11:17 | `ڡٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮلهه` hisham,ishaq | **قَبۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَبْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبْلِهِه** hisham,ishaq |
| 28400 | 11:17 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 28403 | 11:17 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 28525 | 11:25 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦٓ** hafs,shubah,duri  ·  **قَوۡمِهِۦ** bazzi,susi  ·  **قَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **قَوْمِهِهٓ** hisham,ishaq |
| 28546 | 11:27 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 28582 | 11:28 | `عٮده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮدهه` hisham,ishaq | **عِندِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِندِهِه** hisham,ishaq |
| 28739 | 11:38 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 28887 | 11:46 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 28905 | 11:47 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 29030 | 11:55 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 29051 | 11:56 | `على` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `علٮرط` ruways | **عَلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **عَلَىٰۜرَٰطࣲ** ruways |
| 29060 | 11:57 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 29189 | 11:64 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 29689 | 11:97 | `وملاٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وملاٮهه` hisham,ishaq | **وَمَلَإِيْهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَمَلَإِيْهِه** hisham,ishaq |
| 29708 | 11:99 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 29787 | 11:105 | `ٮادٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮادٮهه` hisham,ishaq | **بِإِذۡنِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِإِذْنِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِإِذْنِهِه** hisham,ishaq |
| 29998 | 11:120 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 30059 | 12:3 | `ڡٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮلهه` hisham,ishaq | **قَبۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَبْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبْلِهِه** hisham,ishaq |
| 30121 | 12:7 | `واحوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `واحوٮهه` hisham,ishaq | **وَإِخۡوَتِهِۦٓ** hafs,shubah,duri  ·  **وَإِخۡوَتِهِۦ** bazzi,susi  ·  **وَإِخْوَتِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَإِخْوَتِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **وَإِخْوَتِهِهٓ** hisham,ishaq |
| 30150 | 12:9 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 30193 | 12:13 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 30212 | 12:15 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 30251 | 12:18 | `ڡمٮصه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡمٮصهه` hisham,ishaq | **قَمِيصِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَمِيصِهِه** hisham,ishaq |
| 30297 | 12:21 | `لامراٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لامراٮهه` hisham,ishaq | **لِٱمۡرَأَتِهِۦٓ** hafs,shubah  ·  **لِٱمۡرَأَتِهِۦ** bazzi  ·  **لِامْرَأَتِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِامْرَأَتِهِۦٓ** warsh  ·  **لِاِمۡرَأَتِهِۦٓ** duri  ·  **لِاِمۡرَأَتِهِۦ** susi  ·  **لِٱمْرَأَتِهِهٓ** hisham,ishaq  ·  **لِٱمْرَأَتِهِۦٓ** khalaf,khallad,abu-al-harith |
| 30318 | 12:21 | `امره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `امرهه` hisham,ishaq | **أَمۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَمْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أَمْرِهِه** hisham,ishaq |
| 30339 | 12:23 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَّفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَّفْسِهِۦ** qalun,warsh  ·  **نَّفْسِهِه** hisham,ishaq  ·  **نَّفْسِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 30358 | 12:24 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 30365 | 12:24 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 30459 | 12:30 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَّفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَّفْسِهِۦ** qalun,warsh  ·  **نَّفْسِهِه** hisham,ishaq  ·  **نَّفْسِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 30508 | 12:32 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَّفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَّفْسِهِۦ** qalun,warsh  ·  **نَّفْسِهِه** hisham,ishaq  ·  **نَّفْسِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 30533 | 12:33 | `واكں` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `وااكں` khalaf | **وَأَكُن** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **وَأَاكُن** khalaf |
| 30579 | 12:36 | `ٮٮاوٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮاوٮلهه` hisham,ishaq | **بِتَأۡوِيلِهِۦٓ** hafs,shubah,duri  ·  **بِتَأۡوِيلِهِۦ** bazzi  ·  **بِتَأْوِيلِهِۦ** qalun,ruways,rawh  ·  **بِتَاوِيلِهِۦٓ** warsh  ·  **بِتَاوِيلِهِۦ** susi,ibn-wardan,ibn-jammaz  ·  **بِتَأْوِيلِهِهٓ** hisham,ishaq  ·  **بِتَأْوِيلِهِۦٓ** khalaf,khallad,abu-al-harith |
| 30588 | 12:37 | `ٮررڡاٮه` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh  ·  `ٮررڡٮه` qalun,warsh,ibn-wardan,ibn-jammaz  ·  `ٮررڡاٮهه` hisham,ishaq | **تُرۡزَقَانِهِۦٓ** hafs,shubah,duri  ·  **تُرۡزَقَانِهِۦ** bazzi,susi  ·  **تُرْزَقَٰنِهِۦ** qalun,ibn-jammaz  ·  **تُرْزَقَٰنِهِۦٓ** warsh  ·  **تُرْزَقَانِهِهٓ** hisham,ishaq  ·  **تُرْزَقَانِهِۦٓ** khalaf,khallad,abu-al-harith  ·  **تُرْزَقَٰنِهِ** ibn-wardan  ·  **تُرْزَقَانِهِۦ** ruways,rawh |
| 30591 | 12:37 | `ٮٮاوٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮاوٮلهه` hisham,ishaq | **بِتَأۡوِيلِهِۦ** hafs,shubah,bazzi,duri  ·  **بِتَأْوِيلِهِۦ** qalun,khalaf,khallad,abu-al-harith,ruways,rawh  ·  **بِتَاوِيلِهِۦ** warsh,susi,ibn-wardan,ibn-jammaz  ·  **بِتَأْوِيلِهِه** hisham,ishaq |
| 30636 | 12:39 | `ٮصحٮى` hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  `ٮصٮحٮى` hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq | **يَٰصَٰحِبَيِ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **يَٰصَىٰحِبَيِ** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 30648 | 12:40 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 30677 | 12:41 | `ٮصحٮى` hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  `ٮصٮحٮى` hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq | **يَٰصَٰحِبَيِ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **يَٰصَىٰحِبَيِ** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 30690 | 12:41 | `راسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `راسهه` hisham,ishaq | **رَّأۡسِهِۦ** hafs,shubah,bazzi,duri  ·  **رَّأْسِهِۦ** qalun,warsh  ·  **رَّاسِهِۦ** susi  ·  **رَّأْسِهِه** hisham,ishaq  ·  **رَّأْسِهِۦ** khalaf,khallad,abu-al-harith,ruways,rawh  ·  **رَّاسِهِۦ** ibn-wardan,ibn-jammaz |
| 30708 | 12:42 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri  ·  **رَّبِّهِۦ** susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 30755 | 12:45 | `ٮٮاوٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮاوٮلهه` hisham,ishaq | **بِتَأۡوِيلِهِۦ** hafs,shubah,bazzi,duri  ·  **بِتَأْوِيلِهِۦ** qalun,khalaf,khallad,abu-al-harith,ruways,rawh  ·  **بِتَاوِيلِهِۦ** warsh,susi,ibn-wardan,ibn-jammaz  ·  **بِتَأْوِيلِهِه** hisham,ishaq |
| 30788 | 12:47 | `سٮٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮٮلهه` hisham,ishaq | **سُنۢبُلِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **سُنۢبُلِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سُنۢبُلِهِهٓ** hisham,ishaq |
| 30822 | 12:50 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 30848 | 12:51 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَّفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَّفْسِهِۦ** qalun,warsh  ·  **نَّفْسِهِه** hisham,ishaq  ·  **نَّفْسِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 30866 | 12:51 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَّفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَّفْسِهِۦ** qalun,warsh  ·  **نَّفْسِهِه** hisham,ishaq  ·  **نَّفْسِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 30900 | 12:54 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 30972 | 12:60 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 31043 | 12:65 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 31067 | 12:66 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 31180 | 12:72 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 31184 | 12:72 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 31209 | 12:75 | `رحله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحلهه` hisham,ishaq | **رَحۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **رَحْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَحْلِهِه** hisham,ishaq |
| 31260 | 12:77 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نَفْسِهِه** hisham,ishaq |
| 31550 | 12:96 | `وحهه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وحههه` hisham,ishaq | **وَجۡهِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **وَجْهِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَجْهِهِه** hisham,ishaq |
| 31654 | 12:101 | `ولى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ولٮه` hisham,ishaq | **وَلِيِّۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **وَلِيِّه** hisham,ishaq  ·  **وَلِيِۦّ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 31725 | 12:108 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 31780 | 12:110 | `ڡٮحى` hafs,shubah,bazzi,duri,susi,hisham,khalaf,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ڡٮٮحى` qalun,warsh,khallad | **فَنُجِّيَ** hafs,shubah  ·  **فَنُـۨجِي** bazzi,duri,susi  ·  **فَنُنجِے** qalun,warsh  ·  **فَنُجِّيَ** hisham,ruways,rawh  ·  **فَنُۨجِي** khalaf,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  **فَنُنجِي** khallad |
| 31957 | 13:7 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦٓ** hafs,shubah,warsh,duri  ·  **رَّبِّهِۦ** bazzi,qalun,susi  ·  **رَّبِّهِهٓ** hisham,ishaq  ·  **رَّبِّهِۦٓ** khalaf,khallad,abu-al-harith  ·  **رَّبِّهِۦ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 31991 | 13:10 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 32004 | 13:11 | `حلڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حلڡهه` hisham,ishaq | **خَلۡفِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **خَلْفِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **خَلْفِهِه** hisham,ishaq |
| 32030 | 13:11 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 32044 | 13:13 | `ٮحمده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحمدهه` hisham,ishaq | **بِحَمۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِحَمْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِحَمْدِهِه** hisham,ishaq |
| 32047 | 13:13 | `حٮڡٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حٮڡٮهه` hisham,ishaq | **خِيفَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **خِيفَتِهِه** hisham,ishaq |
| 32067 | 13:14 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 32081 | 13:14 | `ٮٮلعه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮلعهه` hisham,ishaq | **بِبَٰلِغِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِبَٰلِغِهِه** hisham,ishaq |
| 32109 | 13:16 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 32132 | 13:16 | `كحلڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `كحلڡهه` hisham,ishaq | **كَخَلۡقِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **كَخَلْقِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **كَخَلْقِهِه** hisham,ishaq |
| 32204 | 13:18 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 32240 | 13:21 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 32295 | 13:25 | `مٮٮڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `مٮٮڡهه` hisham,ishaq | **مِيثَٰقِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **مِيثَٰقِهِه** hisham,ishaq |
| 32300 | 13:25 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 32336 | 13:27 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَّبِّهِه** hisham,ishaq  ·  **رَّبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 32387 | 13:30 | `اله` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `رٮٮلااله` ruways,rawh | **إِلَٰهَ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  **رَبِّيلَاإِلَٰهَ** ruways,rawh |
| 32550 | 13:36 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 32629 | 13:41 | `لحكمه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لحكمهه` hisham,ishaq | **لِحُكۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِحُكْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِحُكْمِهِه** hisham,ishaq |
| 32678 | 14:1 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **إِلَىٰۜرَٰطِ** ruways |
| 32718 | 14:4 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 32831 | 14:9 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 32887 | 14:11 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 32950 | 14:16 | `وراٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وراٮهه` hisham,ishaq | **وَرَآئِهِۦ** hafs,shubah,bazzi,duri,susi,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَّرَآئِهِۦ** qalun,warsh  ·  **وَرَآئِهِه** hisham,ishaq  ·  **وَّرَآئِهِۦ** khalaf |
| 32969 | 14:17 | `وراٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وراٮهه` hisham,ishaq | **وَرَآئِهِۦ** hafs,shubah,bazzi,duri,susi,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَّرَآئِهِۦ** qalun,warsh  ·  **وَرَآئِهِه** hisham,ishaq  ·  **وَّرَآئِهِۦ** khalaf |
| 33187 | 14:30 | `سٮٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮٮلهه` hisham,ishaq | **سَبِيلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَبِيلِهِه** hisham,ishaq |
| 33225 | 14:32 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 33236 | 14:32 | `ٮامره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮامرهه` hisham,ishaq | **بِأَمۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِأَمْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَمْرِهِه** hisham,ishaq |
| 33266 | 14:35 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮرهم` hisham | **إِبۡرَٰهِيمُ** hafs,shubah,bazzi,duri,susi  ·  **إِبْرَٰهِيمُ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **إِبْرَٰهَٰٰمُ** hisham |
| 33308 | 14:37 | `اڡده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اڡٮده` hisham | **أَفۡـِٔدَةࣰ** hafs,shubah,bazzi,susi  ·  **أَفْـِٕدَةࣰ** qalun  ·  **ࡰفْـِٕدَةࣰ** warsh  ·  **أَفۡـِٔدَةٗ** duri  ·  **أَفِْٔۧدَةࣰ** hisham  ·  **أَفِْٔدَةࣰ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 33444 | 14:47 | `وعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وعدهه` hisham,ishaq | **وَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **وَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَعْدِهِه** hisham,ishaq |
| 33487 | 14:52 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 33539 | 15:7 | `لوما` hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  `لو` hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq | **لَّوۡمَا** hafs,shubah,bazzi,duri,susi  ·  **لَّوْمَا** qalun,warsh  ·  **لَّوْ** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 33576 | 15:11 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 33585 | 15:13 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 33670 | 15:23 | `ٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحٮه` hisham,ishaq | **نُحۡيِۦ** hafs,shubah,bazzi,duri  ·  **نُحْيِۦ** qalun,warsh,khallad,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نُّحۡيِۦ** susi  ·  **نُحْيِه** hisham  ·  **نُحيِۦْ** khalaf,abu-al-harith  ·  **نُحيِْه** ishaq |
| 33794 | 15:41 | `هدا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `هدارط` ruways | **هَٰذَا** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **هَٰذَاۜرَٰطٌ** ruways |
| 33898 | 15:56 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦٓ** hafs,shubah,warsh,duri  ·  **رَبِّهِۦ** bazzi,qalun,susi  ·  **رَبِّهِهٓ** hisham,ishaq  ·  **رَبِّهِۦٓ** khalaf,khallad,abu-al-harith  ·  **رَبِّهِۦ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 34088 | 15:88 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 34164 | 16:2 | `امره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `امرهه` hisham,ishaq | **أَمۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَمْرِهِۦ** qalun,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ࡰمْرِهِۦ** warsh  ·  **أَمْرِهِه** hisham,ishaq |
| 34169 | 16:2 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **عِبَادِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِهٓ** hisham,ishaq |
| 34277 | 16:12 | `مسحرٮ` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `مسحرٮه` khallad | **مُسَخَّرَٰتُۢ** hafs  ·  **مُسَخَّرَٰتِۭ** shubah,bazzi  ·  **مُسَخَّرَٰتِۢ** qalun,warsh,duri  ·  **مُّسَخَّرَٰتِۭ** susi  ·  **مُسَخَّرَٰتُۢ** hisham  ·  **مُسَخَّرَٰتِۭ** khalaf,abu-al-harith,ishaq  ·  **مُسَخَّرَٰتةِ** khallad  ·  **مُسَخَّرَٰتِۢ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 34278 | 16:12 | `ٮامره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮامرهه` hisham,ishaq | **بِأَمۡرِهِۦٓ** hafs,shubah,duri  ·  **بِأَمۡرِهِۦ** bazzi,susi  ·  **بِأَمْرِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَمْرِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **بِأَمْرِهِهٓ** hisham,ishaq |
| 34316 | 16:14 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 34568 | 16:34 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 34579 | 16:35 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 34588 | 16:35 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 34637 | 16:37 | `ٮهدى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮهدٮى` hisham | **يَهۡدِي** hafs,shubah  ·  **يُهۡدَيٰ** bazzi  ·  **يُهْدَىٰ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **يُهْدٜىٰ** warsh  ·  **يُهۡدَىٰ** duri,susi  ·  **يُهْدَيى** hisham  ·  **يَهْدِي** khalaf,khallad,abu-al-harith,ishaq |
| 34888 | 16:59 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 35007 | 16:66 | `ٮطوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮطوٮهه` hisham,ishaq | **بُطُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بُطُونِهِه** hisham,ishaq |
| 35209 | 16:76 | `على` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `علٮرط` ruways | **عَلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **عَلَىٰۜرَٰطࣲ** ruways |
| 35477 | 16:92 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 35595 | 16:100 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 35671 | 16:106 | `اٮمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮمٮهه` hisham,ishaq | **إِيمَٰنِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **إِيمَٰنِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **إِيمَٰنِهِهٓ** hisham,ishaq |
| 35811 | 16:115 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 35898 | 16:121 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **إِلَىٰۜرَٰطࣲ** ruways |
| 35957 | 16:125 | `سٮٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮٮلهه` hisham,ishaq | **سَبِيلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَبِيلِهِه** hisham,ishaq |
| 35967 | 16:126 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 35998 | 17:1 | `ٮعٮده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعٮدهه` hisham,ishaq | **بِعَبۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِعَبْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِعَبْدِهِه** hisham,ishaq |
| 36173 | 17:13 | `عٮڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮڡهه` hisham,ishaq | **عُنُقِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عُنُقِهِه** hisham,ishaq |
| 36192 | 17:15 | `لٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لٮڡسهه` hisham,ishaq | **لِنَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِنَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِنَفْسِهِه** hisham,ishaq |
| 36233 | 17:17 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 36364 | 17:27 | `لرٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لرٮهه` hisham,ishaq | **لِرَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **لِرَبِّهِه** hisham,ishaq  ·  **لِرَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 36400 | 17:30 | `ٮعٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعٮادهه` hisham,ishaq | **بِعِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِعِبَادِهِه** hisham,ishaq |
| 36437 | 17:33 | `لولٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لولٮهه` hisham,ishaq | **لِوَلِيِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **لِوَلِيِّهِه** hisham,ishaq  ·  **لِوَلِيِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 36479 | 17:36 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 36580 | 17:44 | `ٮحمده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحمدهه` hisham,ishaq | **بِحَمۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِحَمْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِحَمْدِهِه** hisham,ishaq |
| 36624 | 17:47 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 36690 | 17:52 | `ٮحمده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحمدهه` hisham,ishaq | **بِحَمۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِحَمْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِحَمْدِهِه** hisham,ishaq |
| 36746 | 17:56 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 36911 | 17:66 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦٓ** hafs,shubah,duri  ·  **فَضۡلِهِۦ** bazzi,susi  ·  **فَضْلِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **فَضْلِهِهٓ** hisham,ishaq |
| 36969 | 17:69 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 36996 | 17:71 | `ٮٮمٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮمٮٮهه` hisham,ishaq | **بِيَمِينِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِيَمِينِهِه** hisham,ishaq |
| 37006 | 17:72 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **هَٰذِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِهٓ** hisham,ishaq |
| 37089 | 17:79 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 37140 | 17:83 | `ٮحاٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحاٮٮهه` hisham,ishaq | **بِجَانِبِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِجَانِبِهِه** hisham,ishaq |
| 37150 | 17:84 | `ساكلٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ساكلٮهه` hisham,ishaq | **شَاكِلَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **شَاكِلَتِهِه** hisham,ishaq |
| 37181 | 17:86 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 37206 | 17:88 | `ٮمٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮمٮلهه` hisham,ishaq | **بِمِثۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِمِثْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِمِثْلِهِه** hisham,ishaq |
| 37277 | 17:93 | `ڡل` hafs,shubah,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ڡال` bazzi,hisham | **قُلۡ** hafs,shubah,duri,susi  ·  **قَالَ** bazzi,hisham  ·  **قُلْ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 37322 | 17:96 | `ٮعٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعٮادهه` hisham,ishaq | **بِعِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِعِبَادِهِه** hisham,ishaq |
| 37337 | 17:97 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 37447 | 17:104 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 37479 | 17:107 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 37488 | 17:107 | `ڡٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮلهه` hisham,ishaq | **قَبۡلِهِۦٓ** hafs,shubah,duri  ·  **قَبۡلِهِۦ** bazzi,susi  ·  **قَبْلِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبْلِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **قَبْلِهِهٓ** hisham,ishaq |
| 37588 | 18:5 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 37696 | 18:14 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 37706 | 18:15 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 37733 | 18:16 | `رحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحمٮهه` hisham,ishaq | **رَّحۡمَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **رَّحْمَتِهِۦ** qalun,warsh  ·  **رَّحْمَتِهِه** hisham,ishaq  ·  **رَّحْمَتِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 37818 | 18:19 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **هَٰذِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِهٓ** hisham,ishaq |
| 37953 | 18:26 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 37958 | 18:26 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 37964 | 18:26 | `حكمه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حكمهه` hisham,ishaq | **حُكۡمِهِۦٓ** hafs,shubah,duri  ·  **حُكۡمِهِۦ** bazzi,susi  ·  **حُكْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **حُكْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **حُكْمِهِهٓ** hisham,ishaq |
| 37975 | 18:27 | `لكلمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لكلمٮهه` hisham,ishaq | **لِكَلِمَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِّكَلِمَٰتِهِۦ** susi  ·  **لِكَلِمَٰتِهِه** hisham,ishaq |
| 37979 | 18:27 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 38108 | 18:34 | `لصحٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لصحٮهه` hisham,ishaq | **لِصَٰحِبِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِّصَٰحِبِهِۦ** susi  ·  **لِصَٰحِبِهِه** hisham,ishaq |
| 38121 | 18:35 | `لٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لٮڡسهه` hisham,ishaq | **لِّنَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِّنَفْسِهِۦ** qalun,warsh  ·  **لِّنَفْسِهِه** hisham,ishaq  ·  **لِّنَفْسِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 38127 | 18:35 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **هَٰذِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِهٓ** hisham,ishaq |
| 38139 | 18:36 | `مٮها` hafs,shubah,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `مٮهما` bazzi,qalun,warsh,hisham,ibn-wardan,ibn-jammaz | **مِّنۡهَا** hafs,shubah,duri,susi  ·  **مِّنۡهُمَا** bazzi  ·  **مِّنْهُمَا** qalun,warsh  ·  **مِّنْهُمَا** hisham,ibn-wardan,ibn-jammaz  ·  **مِّنْهَا** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 38208 | 18:42 | `ٮٮمره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮمرهه` hisham,ishaq | **بِثَمَرِهِۦ** hafs,shubah,ibn-wardan,ibn-jammaz,rawh  ·  **بِثُمُرِهِۦ** bazzi,qalun,warsh,khalaf,khallad,abu-al-harith,ruways  ·  **بِثُمۡرِهِۦ** duri,susi  ·  **بِثُمُرِهِه** hisham,ishaq |
| 38256 | 18:45 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 38350 | 18:50 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦٓ** hafs,shubah,warsh,duri  ·  **رَبِّهِۦ** bazzi,qalun  ·  **رَّبِّهِۦ** susi  ·  **رَبِّهِهٓ** hisham,ishaq  ·  **رَبِّهِۦٓ** khalaf,khallad,abu-al-harith  ·  **رَبِّهِۦ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 38448 | 18:56 | `هروا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `هرا` ibn-wardan,ibn-jammaz | **هُزُوࣰا** hafs  ·  **هُزُؤࣰا** shubah,bazzi,susi,hisham,abu-al-harith,ruways,rawh  ·  **هُزُؤاࣰ** qalun,warsh  ·  **هُزُؤٗا** duri  ·  **هُزْؤࣰا** khalaf,khallad,ishaq  ·  **هُزࣰُٔا** ibn-wardan,ibn-jammaz |
| 38454 | 18:57 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 38496 | 18:58 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 38606 | 18:68 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 38827 | 18:85 | `ڡاٮٮع` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  `ڡاسٮٮع` ibn-wardan,ibn-jammaz,ruways,rawh | **فَأَتۡبَعَ** hafs,shubah  ·  **فَٱتَّبَعَ** bazzi  ·  **فَاتَّبَعَ** qalun,warsh  ·  **فَاَتَّبَعَ** duri,susi  ·  **فَأَتْبَعَ** hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **فَاسْتَّبَعَ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 38862 | 18:87 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 38880 | 18:89 | `اٮٮع` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  `اسٮٮع` ibn-wardan,ibn-jammaz,ruways,rawh | **أَتۡبَعَ** hafs,shubah  ·  **ٱتَّبَعَ** bazzi  ·  **ࡰٜتَّبَعَ** qalun,warsh  ·  **اَ۪تَّبَعَ** duri  ·  **ࡱٜتَّبَعَ** susi  ·  **أَتْبَعَ** hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **اسْتَّبَعَ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 38904 | 18:92 | `اٮٮع` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  `اسٮٮع` ibn-wardan,ibn-jammaz,ruways,rawh | **أَتۡبَعَ** hafs,shubah  ·  **ٱتَّبَعَ** bazzi  ·  **ࡰٜتَّبَعَ** qalun,warsh  ·  **اَ۪تَّبَعَ** duri  ·  **ࡱٜتَّبَعَ** susi  ·  **أَتْبَعَ** hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **اسْتَّبَعَ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 38940 | 18:95 | `مكٮى` hafs,shubah,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `مكٮٮى` bazzi | **مَكَّنِّي** hafs,shubah,duri,susi  ·  **مَكَّنَنِي** bazzi  ·  **مَكَّنِّے** qalun,warsh  ·  **مَكَّنِّي** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 38965 | 18:96 | `اٮوٮى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮٮوٮى` khalaf  ·  `اسٮٮوٮى` khallad | **ءَاتُونِيٓ** hafs,duri,hisham,abu-al-harith,ishaq  ·  **ٱءۡتُونِيٓ** shubah  ·  **ءَاتُونِي** bazzi,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَاتُونِے** qalun  ·  **ءَاتُونِےٓ** warsh  ·  **ٱئْتُونِيٓ** khalaf  ·  **اسْئْتُونِيٓ** khallad |
| 39054 | 18:105 | `ولڡاٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ولڡاٮهه` hisham,ishaq | **وَلِقَآئِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَلِقَآئِهِه** hisham,ishaq |
| 39104 | 18:109 | `ٮمٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮمٮلهه` hisham,ishaq | **بِمِثۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِمِثْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِمِثْلِهِه** hisham,ishaq |
| 39121 | 18:110 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 39128 | 18:110 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦٓ** hafs,shubah,warsh,duri  ·  **رَبِّهِۦ** bazzi,qalun,susi  ·  **رَبِّهِهٓ** hisham,ishaq  ·  **رَبِّهِۦٓ** khalaf,khallad,abu-al-harith  ·  **رَبِّهِۦ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 39135 | 19:2 | `ركرٮا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  `ركرٮاا` ibn-wardan,ibn-jammaz,ruways,rawh | **زَكَرِيَّآ** hafs  ·  **زَكَرِيَّآءَ** shubah,bazzi,qalun,warsh,duri,susi  ·  **زَكَرِيَّاءَ** hisham  ·  **زَكَرِيَّآ** khalaf,khallad,abu-al-harith,ishaq  ·  **زَكَرِيَّااءَ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 39176 | 19:7 | `ٮركرٮا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  `ٮركرٮاا` ibn-wardan,ibn-jammaz,ruways,rawh | **يَٰزَكَرِيَّآ** hafs  ·  **يَٰزَكَرِيَّآءُ** shubah,bazzi,qalun,warsh,duri,susi  ·  **يَٰزَكَرِيَّاءُ** hisham  ·  **يَّٰزَكَرِيَّآ** khalaf  ·  **يَٰزَكَرِيَّآ** khallad,abu-al-harith,ishaq  ·  **يَٰزَكَرِيَّااءُ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 39231 | 19:11 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 39302 | 19:19 | `لاهٮ` hafs,shubah,bazzi,qalun,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `لاٮهٮ` susi | **لِأَهَبَ** hafs,shubah,bazzi,qalun,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  **لِاَهَبَ** warsh  ·  **لِاَ۬هَبَ** duri  ·  **لِاَۧهَبَ** susi  ·  **لاهَبَ** ruways,rawh |
| 39334 | 19:22 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 39387 | 19:27 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 39481 | 19:36 | `هدا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `هدارط` ruways | **هَٰذَا** hafs,shubah,bazzi,qalun,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **هَّٰذَا** susi  ·  **هَٰذَاۜرَٰطࣱ** ruways |
| 39559 | 19:43 | `اهدك` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `اهدكرطا` ruways | **أَهۡدِكَ** hafs,shubah,bazzi,duri,susi  ·  **أَهْدِكَ** qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **أَهْدِكَۜرَٰطࣰا** ruways |
| 39683 | 19:55 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 39804 | 19:65 | `لعٮدٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لعٮدٮهه` hisham,ishaq | **لِعِبَٰدَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِّعِبَٰدَتِهِۦ** duri  ·  **لِّعِبَٰدَتِه** susi  ·  **لِعِبَٰدَتِهِه** hisham,ishaq |
| 40074 | 19:97 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 40283 | 20:31 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 40483 | 20:53 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 40520 | 20:58 | `مٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `مٮلهه` hisham,ishaq | **مِّثۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **مِّثْلِهِۦ** qalun,warsh  ·  **مِّثْلِهِه** hisham,ishaq  ·  **مِّثْلِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 40614 | 20:67 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نَفْسِهِه** hisham,ishaq |
| 40720 | 20:75 | `ٮاٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮاٮهه` hisham,ishaq | **يَأۡتِهِۦ** hafs,shubah,bazzi,duri  ·  **يَّأْتِهِ** qalun  ·  **يَّاتِهِۦ** warsh  ·  **يَاتِهۡ** susi  ·  **يَأْتِهِه** hisham,ishaq  ·  **يَّأْتِهِۦ** khalaf  ·  **يَأْتِهِۦ** khallad,abu-al-harith,rawh  ·  **يَاتِهۦِ** ibn-wardan,ibn-jammaz  ·  **يَأْتِهِ** ruways |
| 40761 | 20:78 | `ٮحٮوده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحٮودهه` hisham,ishaq | **بِجُنُودِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِجُنُودِهِه** hisham,ishaq |
| 40838 | 20:86 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 40909 | 20:90 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 40963 | 20:96 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 41117 | 20:110 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 41135 | 20:112 | `ٮحاڡ` hafs,shubah,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮحڡ` bazzi | **يَخَافُ** hafs,shubah,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **يَخَفۡ** bazzi |
| 41163 | 20:114 | `ٮڡصى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `اٮڡصى` ruways,rawh | **يُقۡضَىٰٓ** hafs,shubah,duri  ·  **يُقۡضَىٰ** bazzi,susi  ·  **يُّقْضَىٰ** qalun  ·  **يُّقْضٜىٰٓ** warsh  ·  **يُقْضَىٰٓ** hisham  ·  **يُّقْض۪ىٰٓ** khalaf  ·  **يُقْض۪ىٰٓ** khallad,abu-al-harith,ishaq  ·  **يُقْضَىٰ** ibn-wardan,ibn-jammaz  ·  **أَنَّقْضِيَ** ruways,rawh |
| 41302 | 20:127 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 41359 | 20:131 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 41388 | 20:133 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦٓ** hafs,shubah,warsh,duri  ·  **رَّبِّهِۦ** bazzi,qalun,susi  ·  **رَّبِّهِهٓ** hisham,ishaq  ·  **رَّبِّهِۦٓ** khalaf,khallad,abu-al-harith  ·  **رَّبِّهِۦ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 41401 | 20:134 | `ڡٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮلهه` hisham,ishaq | **قَبۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَبْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبْلِهِه** hisham,ishaq |
| 41422 | 20:135 | `الصرط` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الرط` ruways | **ٱلصِّرَٰطِ** hafs,shubah,bazzi  ·  **ࡲ۬لصِّرَٰطِ** qalun,warsh,susi  ·  **اُ۬لصِّرَٰطِ** duri  ·  **ٱلصِّرَٰطِ** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **ٱلۜرَٰطِ** ruways |
| 41459 | 21:4 | `ڡال` hafs,khalaf,khallad,abu-al-harith,ishaq  ·  `ڡل` shubah,bazzi,qalun,warsh,duri,susi,hisham,ibn-wardan,ibn-jammaz,ruways,rawh | **قَالَ** hafs,khalaf,khallad,abu-al-harith,ishaq  ·  **قُل** shubah,bazzi,qalun,warsh,duri,susi,hisham,ibn-wardan,ibn-jammaz,ruways,rawh |
| 41611 | 21:19 | `عٮادٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادٮهه` hisham,ishaq | **عِبَادَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادَتِهِه** hisham,ishaq |
| 41648 | 21:24 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 41694 | 21:27 | `ٮامره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮامرهه` hisham,ishaq | **بِأَمۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِأَمْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَمْرِهِه** hisham,ishaq |
| 41709 | 21:28 | `حسٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حسٮٮهه` hisham,ishaq | **خَشۡيَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **خَشْيَتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **خَشْيَتِهِه** hisham,ishaq |
| 41717 | 21:29 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 41724 | 21:30 | `اولم` hafs,shubah,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `الم` bazzi | **أَوَلَمۡ** hafs,shubah,duri,susi  ·  **أَلَمۡ** bazzi  ·  **أَوَلَمْ** qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 41863 | 21:41 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 41982 | 21:51 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 41987 | 21:52 | `وڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وڡومهه` hisham,ishaq | **وَقَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **وَقَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَقَوْمِهِه** hisham,ishaq |
| 42060 | 21:61 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 42132 | 21:70 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 42255 | 21:81 | `ٮامره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮامرهه` hisham,ishaq | **بِأَمۡرِهِۦٓ** hafs,shubah,duri  ·  **بِأَمۡرِهِۦ** bazzi,susi  ·  **بِأَمْرِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَمْرِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **بِأَمْرِهِهٓ** hisham,ishaq |
| 42291 | 21:84 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 42345 | 21:88 | `ٮحى` hafs,shubah,bazzi,duri,susi,hisham,khalaf  ·  `ٮٮحى` qalun,warsh,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq | **نُـۨجِي** hafs,bazzi,duri,susi  ·  **نُجِّي** shubah  ·  **نُنجِے** qalun,warsh  ·  **نُجِّي** hisham  ·  **نُۨجِي** khalaf  ·  **نُنجِي** khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 42347 | 21:89 | `وركرٮا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `وركرٮاا` ruways,rawh | **وَزَكَرِيَّآ** hafs  ·  **وَزَكَرِيَّآءَ** shubah,bazzi,qalun,warsh,duri,susi  ·  **وَزَكَرِيَّاءَ** hisham  ·  **وَزَكَرِيَّآ** khalaf,khallad,abu-al-harith,ishaq  ·  **وَزَكَرِيَّآءَ** ibn-wardan,ibn-jammaz  ·  **وَزَكَرِيَّااءَ** ruways,rawh |
| 42389 | 21:92 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **هَٰذِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِهٓ** hisham,ishaq |
| 42410 | 21:94 | `لسعٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لسعٮهه` hisham,ishaq | **لِسَعۡيِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِسَعْيِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِسَعْيِهِه** hisham,ishaq |
| 42757 | 22:9 | `عطڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عطڡهه` hisham,ishaq | **عِطۡفِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **عِطْفِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِطْفِهِه** hisham,ishaq |
| 42791 | 22:11 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 42797 | 22:11 | `وحهه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وحههه` hisham,ishaq | **وَجۡهِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **وَجْهِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَجْهِهِه** hisham,ishaq |
| 42824 | 22:13 | `ٮڡعه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡعهه` hisham,ishaq | **نَّفۡعِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَّفْعِهِۦ** qalun,warsh  ·  **نَّفْعِهِه** hisham,ishaq  ·  **نَّفْعِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 42954 | 22:20 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 43003 | 22:24 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **إِلَىٰۜرَٰطِ** ruways |
| 43098 | 22:30 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 43117 | 22:31 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 43435 | 22:52 | `امٮٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `امٮٮٮهه` hisham,ishaq | **أُمۡنِيَّتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أُمْنِيَّتِهِۦ** qalun,warsh  ·  **أُمْنِيَّتِهِه** hisham,ishaq  ·  **أُمْنِيَّتِهِۦ** khalaf,khallad,abu-al-harith,ruways,rawh  ·  **أُمْنِيَتِهِۦ** ibn-wardan,ibn-jammaz |
| 43444 | 22:52 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 43473 | 22:54 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 43482 | 22:54 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **إِلَىٰۜرَٰطࣲ** ruways |
| 43552 | 22:60 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِّهِۦ** susi  ·  **بِهِه** hisham,ishaq |
| 43586 | 22:62 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِه** susi  ·  **دُونِهِه** hisham,ishaq |
| 43634 | 22:65 | `ٮامره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮامرهه` hisham,ishaq | **بِأَمۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِأَمْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَمْرِهِه** hisham,ishaq |
| 43642 | 22:65 | `ٮادٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮادٮهه` hisham,ishaq | **بِإِذۡنِهِۦٓ** hafs,shubah,duri  ·  **بِإِذۡنِهِۦ** bazzi,susi  ·  **بِإِذْنِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِإِذْنِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **بِإِذْنِهِهٓ** hisham,ishaq |
| 43716 | 22:71 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 43721 | 22:71 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 43788 | 22:74 | `ڡدره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡدرهه` hisham,ishaq | **قَدۡرِهِۦٓ** hafs,shubah,duri  ·  **قَدۡرِهِۦ** bazzi,susi  ·  **قَدْرِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَدْرِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **قَدْرِهِهٓ** hisham,ishaq |
| 43829 | 22:78 | `حهاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حهادهه` hisham,ishaq | **جِهَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **جِهَادِه** susi  ·  **جِهَادِهِه** hisham,ishaq |
| 43991 | 23:18 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 43995 | 23:19 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 44038 | 23:23 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 44055 | 23:24 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 44080 | 23:25 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 44083 | 23:25 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 44300 | 23:46 | `وملاٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وملاٮهه` hisham,ishaq | **وَمَلَإِيْهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَمَلَإِيْهِه** hisham,ishaq |
| 44345 | 23:52 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **هَٰذِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِهٓ** hisham,ishaq |
| 44369 | 23:55 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 44465 | 23:67 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 44487 | 23:70 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 44522 | 23:73 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **إِلَىٰۜرَٰطࣲ** ruways |
| 44531 | 23:74 | `الصرط` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الرط` ruways | **ٱلصِّرَٰطِ** hafs,shubah,bazzi  ·  **ࡴ۬لصِّرَٰطِ** qalun,warsh  ·  **اِ۬لصِّرَٰطِ** duri  ·  **ࡵ۬لصِّرَٰطِ** susi  ·  **ٱلصِّرَٰطِ** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **ٱلۜرَٰطِ** ruways |
| 44583 | 23:80 | `ٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحٮه` hisham,ishaq | **يُحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **يُحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **يُحْيِه** hisham,ishaq |
| 44639 | 23:87 | `لله` hafs,shubah,bazzi,qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `الله` duri,susi  ·  `اسلله` ruways,rawh | **لِلَّهِ** hafs,shubah,bazzi  ·  **لِلهِ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **اَ۬للَّهُ** duri  ·  **ࡱ۬للَّهُ** susi  ·  **لِلَّهِ** hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **اسْللَّهُ** ruways,rawh |
| 44645 | 23:88 | `ٮٮده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮدهه` hisham,ishaq | **بِيَدِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh  ·  **بِيَدِهِه** hisham,ishaq  ·  **بِيَدِهِ** ruways |
| 44658 | 23:89 | `لله` hafs,shubah,bazzi,qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `الله` duri,susi  ·  `اسلله` ruways,rawh | **لِلَّهِ** hafs,shubah,bazzi  ·  **لِلهِ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **اَ۬للَّهُ** duri  ·  **ࡱ۬للَّهُ** susi  ·  **لِلَّهِ** hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **اسْللَّهُ** ruways,rawh |
| 44851 | 23:112 | `ڡل` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ڡال` qalun,warsh,hisham,ibn-wardan,ibn-jammaz | **قَٰلَ** hafs,shubah,duri,susi,ruways,rawh,ishaq  ·  **قُلۡ** bazzi  ·  **قَالَ** qalun,warsh,hisham,ibn-wardan,ibn-jammaz  ·  **قُلْ** khalaf,khallad,abu-al-harith |
| 44866 | 23:114 | `ڡل` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ڡال` qalun,warsh,hisham,ibn-wardan,ibn-jammaz | **قَٰلَ** hafs,shubah,bazzi,duri,susi,ruways,rawh,ishaq  ·  **قَالَ** qalun,warsh,hisham,ibn-wardan,ibn-jammaz  ·  **قُلْ** khalaf,khallad,abu-al-harith |
| 44903 | 23:117 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 44907 | 23:117 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦٓ** hafs,shubah,warsh,duri  ·  **رَبِّهِۦ** bazzi,qalun,susi  ·  **رَبِّهِهٓ** hisham,ishaq  ·  **رَبِّهِۦٓ** khalaf,khallad,abu-al-harith  ·  **رَبِّهِۦ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 45134 | 24:15 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 45160 | 24:17 | `لمٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لمٮلهه` hisham,ishaq | **لِمِثۡلِهِۦٓ** hafs,shubah,duri  ·  **لِمِثۡلِهِۦ** bazzi,susi  ·  **لِمِثْلِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِمِثْلِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **لِمِثْلِهِهٓ** hisham,ishaq |
| 45473 | 24:32 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 45486 | 24:33 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 45543 | 24:35 | `ٮوره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮورهه` hisham,ishaq | **نُورِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نُورِهِه** hisham,ishaq |
| 45575 | 24:35 | `لٮوره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لٮورهه` hisham,ishaq | **لِنُورِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِنُورِهِه** hisham,ishaq |
| 45626 | 24:38 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 45663 | 24:40 | `ڡوڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡوڡهه` hisham,ishaq | **فَوۡقِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَوْقِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَوْقِهِه** hisham,ishaq |
| 45666 | 24:40 | `ڡوڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡوڡهه` hisham,ishaq | **فَوۡقِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَوْقِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَوْقِهِه** hisham,ishaq |
| 45732 | 24:43 | `حلله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حللهه` hisham,ishaq | **خِلَٰلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **خِلَٰلِهِه** hisham,ishaq |
| 45742 | 24:43 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِّهِۦ** susi  ·  **بِهِه** hisham,ishaq |
| 45751 | 24:43 | `ٮرڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮرڡهه` hisham,ishaq | **بَرۡقِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَرْقِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَرْقِهِه** hisham,ishaq |
| 45774 | 24:45 | `ٮطٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮطٮهه` hisham,ishaq | **بَطۡنِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَطْنِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَطْنِهِه** hisham,ishaq |
| 45803 | 24:46 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,hisham,khalaf,khallad,abu-al-harith,rawh,ishaq  ·  **ࡹِلَىٰ** bazzi,qalun,warsh,susi  ·  **اِ۪لَىٰ** duri  ·  **الَىٰ** ibn-wardan,ibn-jammaz  ·  **ٱِلَىٰۜرَٰطࣲ** ruways |
| 45825 | 24:48 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 45863 | 24:51 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 45879 | 24:52 | `وٮٮڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وٮٮڡهه` hisham,ishaq | **وَيَتَّقۡهِ** hafs  ·  **وَيَتَّقِهۡ** shubah,duri,susi  ·  **وَيَتَّقِهِۦ** bazzi,warsh  ·  **وَيَتَّقِهِ** qalun  ·  **وَيَتَّقِهِه** hisham,ishaq  ·  **وَيَتَّقِهِۦ** khalaf,abu-al-harith,ibn-jammaz  ·  **وَيَتَّقِهْ** khallad,ibn-wardan  ·  **وَيَتَّقِهِ** ruways,rawh |
| 46044 | 24:59 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 46152 | 24:62 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 46170 | 24:62 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 46205 | 24:63 | `امره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `امرهه` hisham,ishaq | **أَمۡرِهِۦٓ** hafs,shubah,duri  ·  **أَمۡرِهِۦ** bazzi,susi  ·  **أَمْرِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ࡰمْرِهِۦٓ** warsh  ·  **أَمْرِهِهٓ** hisham,ishaq  ·  **أَمْرِهِۦٓ** khalaf,khallad,abu-al-harith |
| 46240 | 25:1 | `عٮده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮدهه` hisham,ishaq | **عَبۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **عَبْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عَبْدِهِه** hisham,ishaq |
| 46265 | 25:3 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 46505 | 25:20 | `ڡٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `لٮعڡٮٮه` ibn-wardan,ibn-jammaz | **فِتۡنَةً** hafs,shubah,bazzi,duri,susi  ·  **فِتْنَةً** qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **لِبَعࣲْفِتْنَةً** ibn-wardan,ibn-jammaz |
| 46559 | 25:25 | `وٮرل` hafs,shubah,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `وٮٮرل` bazzi | **وَنُزِّلَ** hafs,shubah,qalun,warsh,duri,susi  ·  **وَنُنزِلُ** bazzi  ·  **وَنُزِّلَ** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 46630 | 25:32 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 46806 | 25:48 | `رحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحمٮهه` hisham,ishaq | **رَحۡمَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **رَحْمَتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَحْمَتِهِه** hisham,ishaq |
| 46813 | 25:49 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 46842 | 25:52 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 46884 | 25:55 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 46903 | 25:57 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 46912 | 25:58 | `ٮحمده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحمدهه` hisham,ishaq | **بِحَمۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِحَمْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِحَمْدِهِه** hisham,ishaq |
| 46914 | 25:58 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 46916 | 25:58 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 46933 | 25:59 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 47167 | 26:6 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 47341 | 26:31 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 47370 | 26:35 | `ٮسحره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮسحرهه` hisham,ishaq | **بِسِحۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِسِحْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِسِحْرِهِه** hisham,ishaq |
| 47374 | 26:36 | `ارحه` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ارحهه` ishaq | **أَرۡجِهۡ** hafs,shubah  ·  **أَرۡجِـٔۡهُۥ** bazzi  ·  **أَرْجِهِ** qalun,ibn-wardan  ·  **أَرْجِهِۦ** warsh,abu-al-harith,ibn-jammaz  ·  **أَرۡجِـٔۡهُ** duri,susi  ·  **أَرْجِْٔهُۥ** hisham  ·  **أَرْجِهْ** khalaf,khallad  ·  **أَرْجِْٔهُ** ruways,rawh  ·  **أَرْجِهِه** ishaq |
| 47406 | 26:41 | `اٮں` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮٮں` hisham | **أَئِنَّ** hafs,shubah,warsh  ·  **أَىٜنَّ** bazzi  ·  **أَٰئِنَّ** qalun  ·  **أَٰى۪نَّ** duri  ·  **أَٰىٜنَّ** susi  ·  **أَئِىنَّ** hisham  ·  **أَئِنَّ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **أَٰئنَّ** ibn-wardan,ibn-jammaz |
| 47466 | 26:49 | `ٮعلموں` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `ٮعلموٮد` ruways,rawh | **تَعۡلَمُونَ** hafs,shubah,bazzi,duri,susi  ·  **تَعْلَمُونَ** qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  **تَعْلَمُوند** ruways,rawh |
| 47529 | 26:61 | `ٮرا` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮراا` hisham,ishaq | **تَرَٰٓءَا** hafs,shubah,bazzi,qalun,warsh,duri,susi,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **تَرَاءَا** hisham  ·  **تَرٰ۪ٓءَا** khalaf  ·  **تَ۪رٰٓءَا** khallad  ·  **تَر۪اءَا** ishaq |
| 47586 | 26:70 | `وڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وڡومهه` hisham,ishaq | **وَقَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **وَقَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَقَوْمِهِه** hisham,ishaq |
| 48029 | 26:155 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 48293 | 26:199 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 48302 | 26:201 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 48494 | 27:7 | `لاهله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لاهلهه` hisham,ishaq | **لِأَهۡلِهِۦٓ** hafs,shubah,duri  ·  **لِأَهۡلِهِۦ** bazzi,susi  ·  **لِأَهْلِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِأَهْلِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **لِأَهْلِهِهٓ** hisham,ishaq |
| 48571 | 27:12 | `وڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وڡومهه` hisham,ishaq | **وَقَوۡمِهِۦٓ** hafs,shubah,duri  ·  **وَقَوۡمِهِۦ** bazzi,susi  ·  **وَقَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَقَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **وَقَوْمِهِهٓ** hisham,ishaq |
| 48698 | 27:21 | `لٮاٮٮٮى` hafs,shubah,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `لٮاٮٮٮٮى` bazzi | **لَيَأۡتِيَنِّي** hafs,shubah,duri  ·  **لَيَأۡتِيَنَّنِي** bazzi  ·  **لَيَأْتِيَنِّے** qalun  ·  **لَيَاتِيَنِّے** warsh  ·  **لَيَاتِيَنِّي** susi  ·  **لَيَأْتِيَنِّي** hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **لَيَاتِيَنِّي** ibn-wardan,ibn-jammaz |
| 48709 | 27:22 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 48775 | 27:28 | `ڡالڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡالڡهه` hisham,ishaq | **فَأَلۡقِهۡ** hafs,shubah,duri,susi  ·  **فَأَلۡقِهِۦ** bazzi  ·  **فَأَلْقِهِ** qalun,ruways,rawh  ·  **فَأَلْقِهِۦٓ** warsh,abu-al-harith  ·  **فَأَلْقِهِهٓ** hisham,ishaq  ·  **فَأَلْقِهْ** khalaf,khallad,ibn-wardan,ibn-jammaz |
| 48856 | 27:36 | `اٮٮں` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮٮٮى` qalun,warsh | **ءَاتَىٰنِۦَ** hafs,duri,susi  ·  **ءَاتَىٰنِ** shubah,bazzi,hisham,khalaf,khallad,rawh,ishaq  ·  **ءَاتَيٰنِࣉَ** qalun  ·  **ءَاتٜيٰنِࣉَ** warsh  ·  **ءَات۪ىٰنِ** abu-al-harith  ·  **ءَاتَىٰنَِۦ** ibn-wardan,ibn-jammaz,ruways |
| 48894 | 27:39 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 48912 | 27:40 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 48935 | 27:40 | `لٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لٮڡسهه` hisham,ishaq | **لِنَفۡسِهِۦ** hafs,shubah,bazzi,duri  ·  **لِنَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِّنَفۡسِهِۦ** susi  ·  **لِنَفْسِهِه** hisham,ishaq |
| 49063 | 27:49 | `لولٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لولٮهه` hisham,ishaq | **لِوَلِيِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **لِوَلِيِّهِه** hisham,ishaq  ·  **لِوَلِيِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 49067 | 27:49 | `اهله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اهلهه` hisham,ishaq | **أَهۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَهْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أَهْلِهِه** hisham,ishaq |
| 49105 | 27:54 | `لڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لڡومهه` hisham,ishaq | **لِقَوۡمِهِۦٓ** hafs,shubah,duri  ·  **لِقَوۡمِهِۦ** bazzi  ·  **لِقَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِقَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **لِّقَوۡمِهِۦ** susi  ·  **لِقَوْمِهِهٓ** hisham,ishaq |
| 49124 | 27:56 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦٓ** hafs,shubah,duri  ·  **قَوۡمِهِۦ** bazzi,susi  ·  **قَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **قَوْمِهِهٓ** hisham,ishaq |
| 49171 | 27:60 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 49237 | 27:63 | `رحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحمٮهه` hisham,ishaq | **رَحۡمَتِهِۦٓ** hafs,shubah,duri  ·  **رَحۡمَتِهِۦ** bazzi,susi  ·  **رَحْمَتِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَحْمَتِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **رَحْمَتِهِهٓ** hisham,ishaq |
| 49395 | 27:78 | `ٮحكمه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحكمهه` hisham,ishaq | **بِحُكۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِحُكْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِحُكْمِهِه** hisham,ishaq |
| 49578 | 27:92 | `لٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لٮڡسهه` hisham,ishaq | **لِنَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِنَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِنَفْسِهِه** hisham,ishaq |
| 49590 | 27:93 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 49624 | 28:4 | `وٮسٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وٮسٮحٮه` hisham,ishaq | **وَيَسۡتَحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **وَيَسْتَحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَيَسْتَحْيِه** hisham,ishaq |
| 49646 | 28:6 | `وٮرى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وٮرٮى` khalaf,abu-al-harith,ishaq | **وَنُرِيَ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَيَر۪يى** khalaf,abu-al-harith,ishaq  ·  **وَيَر۪ىٰ** khallad |
| 49715 | 28:10 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 49725 | 28:11 | `لاحٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لاحٮهه` hisham,ishaq | **لِأُخۡتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِأُخْتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِأُخْتِهِه** hisham,ishaq |
| 49728 | 28:11 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 49752 | 28:13 | `امه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `امهه` hisham,ishaq | **أُمِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **أُمِّهِه** hisham,ishaq  ·  **أُمِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 49790 | 28:15 | `سٮعٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮعٮهه` hisham,ishaq | **شِيعَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **شِيعَتِهِه** hisham,ishaq |
| 49793 | 28:15 | `عدوه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عدوهه` hisham,ishaq | **عَدُوِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **عَدُوِّهِه** hisham,ishaq  ·  **عَدُوِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 49797 | 28:15 | `سٮعٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮعٮهه` hisham,ishaq | **شِيعَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **شِيعَتِهِه** hisham,ishaq |
| 49801 | 28:15 | `عدوه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عدوهه` hisham,ishaq | **عَدُوِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **عَدُوِّهِه** hisham,ishaq  ·  **عَدُوِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 50051 | 28:29 | `ٮاهله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮاهلهه` hisham,ishaq | **بِأَهۡلِهِۦٓ** hafs,shubah,duri  ·  **بِأَهۡلِهِۦ** bazzi,susi  ·  **بِأَهْلِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَهْلِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **بِأَهْلِهِهٓ** hisham,ishaq |
| 50131 | 28:32 | `وملاٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وملاٮهه` hisham,ishaq | **وَمَلَإِيْهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **وَمَلَإِيْهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَمَلَإِيْهِهٓ** hisham,ishaq |
| 50191 | 28:37 | `وڡال` hafs,shubah,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ڡال` bazzi | **وَقَالَ** hafs,shubah,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **قَالَ** bazzi |
| 50199 | 28:37 | `عٮده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮدهه` hisham,ishaq | **عِندِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِندِهِه** hisham,ishaq |
| 50382 | 28:48 | `سحراں` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `سحرں` qalun,warsh,ibn-wardan,ibn-jammaz | **سِحۡرَانِ** hafs,shubah  ·  **سَٰحِرَانِ** bazzi,duri,susi,hisham,ruways,rawh  ·  **سَٰحِرَٰنِ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **سِحْرَانِ** khalaf,khallad,abu-al-harith,ishaq |
| 50434 | 28:52 | `ڡٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮلهه` hisham,ishaq | **قَبۡلِهِۦ** hafs,shubah,bazzi,duri  ·  **قَبْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبۡلِه** susi  ·  **قَبْلِهِه** hisham,ishaq |
| 50436 | 28:52 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 50443 | 28:53 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 50451 | 28:53 | `ڡٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮلهه` hisham,ishaq | **قَبۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَبْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبْلِهِه** hisham,ishaq |
| 50727 | 28:73 | `رحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحمٮهه` hisham,ishaq | **رَّحۡمَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **رَّحْمَتِهِۦ** qalun,warsh  ·  **رَّحْمَتِهِه** hisham,ishaq  ·  **رَّحْمَتِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 50736 | 28:73 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 50832 | 28:78 | `ڡٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮلهه` hisham,ishaq | **قَبۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَبْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبْلِهِه** hisham,ishaq |
| 50849 | 28:79 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 50851 | 28:79 | `رٮٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮٮٮهه` hisham,ishaq | **زِينَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **زِينَتِهِه** hisham,ishaq |
| 50884 | 28:81 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 50913 | 28:82 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 51075 | 29:6 | `لٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لٮڡسهه` hisham,ishaq | **لِنَفۡسِهِۦٓ** hafs,shubah,duri  ·  **لِنَفۡسِهِۦ** bazzi,susi  ·  **لِنَفْسِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِنَفْسِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **لِنَفْسِهِهٓ** hisham,ishaq |
| 51104 | 29:8 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 51191 | 29:14 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 51323 | 29:23 | `ولڡاٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ولڡاٮهه` hisham,ishaq | **وَلِقَآئِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **وَلِقَآئِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَلِقَآئِهِهٓ** hisham,ishaq |
| 51335 | 29:24 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦٓ** hafs,shubah,duri  ·  **قَوۡمِهِۦ** bazzi,susi  ·  **قَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **قَوْمِهِهٓ** hisham,ishaq |
| 51412 | 29:28 | `لڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لڡومهه` hisham,ishaq | **لِقَوۡمِهِۦٓ** hafs,shubah,duri  ·  **لِقَوۡمِهِۦ** bazzi  ·  **لِقَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِقَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **لِّقَوۡمِهِۦ** susi  ·  **لِقَوْمِهِهٓ** hisham,ishaq |
| 51435 | 29:29 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦٓ** hafs,shubah,duri  ·  **قَوۡمِهِۦ** bazzi,susi  ·  **قَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **قَوْمِهِهٓ** hisham,ishaq |
| 51579 | 29:40 | `ٮدٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮدٮٮهه` hisham,ishaq | **بِذَنۢبِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِذَنۢبِهِه** hisham,ishaq |
| 51630 | 29:42 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 51708 | 29:47 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 51713 | 29:47 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 51723 | 29:48 | `ڡٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮلهه` hisham,ishaq | **قَبۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَبْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبْلِهِه** hisham,ishaq |
| 51752 | 29:50 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَّبِّهِه** hisham,ishaq  ·  **رَّبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 51895 | 29:62 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 52074 | 30:8 | `ٮلڡاى` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ٮلڡا` qalun,warsh,ibn-wardan,ibn-jammaz | **بِلِقَآيِٕ** hafs,shubah,bazzi,duri,susi  ·  **بِلِقَآءِ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **بِلِقَآيِٕ** hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 52163 | 30:16 | `ولڡاى` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ولڡا` qalun,warsh,ibn-wardan,ibn-jammaz | **وَلِقَآيِٕ** hafs,shubah,bazzi,duri,susi  ·  **وَلِقَآءِ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **وَلِقَآيِٕ** hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 52198 | 30:20 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦٓ** hafs,shubah,duri,khalaf,khallad,abu-al-harith  ·  **ءَايَٰتِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **اٰيَٰتِهِۦٓ** warsh  ·  **ءَايَٰتِهِهٓ** hisham,ishaq |
| 52209 | 30:21 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦٓ** hafs,shubah,duri,khalaf,khallad,abu-al-harith  ·  **ءَايَٰتِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **اٰيَٰتِهِۦٓ** warsh  ·  **ءَايَٰتِهِهٓ** hisham,ishaq |
| 52229 | 30:22 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **اٰيَٰتِهِۦ** warsh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 52242 | 30:23 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **اٰيَٰتِهِۦ** warsh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 52248 | 30:23 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦٓ** hafs,shubah,duri  ·  **فَضۡلِهِۦ** bazzi,susi  ·  **فَضْلِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **فَضْلِهِهٓ** hisham,ishaq |
| 52256 | 30:24 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **اٰيَٰتِهِۦ** warsh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 52265 | 30:24 | `ڡٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮحٮه` hisham,ishaq | **فَيُحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَيُحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَيُحْيِه** hisham,ishaq |
| 52277 | 30:25 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦٓ** hafs,shubah,duri,khalaf,khallad,abu-al-harith  ·  **ءَايَٰتِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **اٰيَٰتِهِۦٓ** warsh  ·  **ءَايَٰتِهِهٓ** hisham,ishaq |
| 52282 | 30:25 | `ٮامره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮامرهه` hisham,ishaq | **بِأَمۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِأَمْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَمْرِهِه** hisham,ishaq |
| 52435 | 30:35 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 52587 | 30:45 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦٓ** hafs,shubah,duri  ·  **فَضۡلِهِۦ** bazzi,susi  ·  **فَضْلِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **فَضْلِهِهٓ** hisham,ishaq |
| 52593 | 30:46 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦٓ** hafs,shubah,duri,khalaf,khallad,abu-al-harith  ·  **ءَايَٰتِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **اٰيَٰتِهِۦٓ** warsh  ·  **ءَايَٰتِهِهٓ** hisham,ishaq |
| 52600 | 30:46 | `رحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحمٮهه` hisham,ishaq | **رَّحۡمَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **رَّحْمَتِهِۦ** qalun,warsh  ·  **رَّحْمَتِهِه** hisham,ishaq  ·  **رَّحْمَتِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 52603 | 30:46 | `ٮامره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮامرهه` hisham,ishaq | **بِأَمۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِأَمْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَمْرِهِه** hisham,ishaq |
| 52606 | 30:46 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 52644 | 30:48 | `حلله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حللهه` hisham,ishaq | **خِلَٰلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **خِلَٰلِهِه** hisham,ishaq |
| 52647 | 30:48 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِّهِۦ** susi  ·  **بِهِه** hisham,ishaq |
| 52651 | 30:48 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **عِبَادِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِهٓ** hisham,ishaq |
| 52663 | 30:49 | `ڡٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮلهه` hisham,ishaq | **قَبۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَبْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبْلِهِه** hisham,ishaq |
| 52691 | 30:51 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 52930 | 31:11 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 52947 | 31:12 | `لٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لٮڡسهه` hisham,ishaq | **لِنَفۡسِهِۦ** hafs,shubah,bazzi,duri  ·  **لِنَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِّنَفۡسِهِۦ** susi  ·  **لِنَفْسِهِه** hisham,ishaq |
| 52957 | 31:13 | `لاٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لاٮٮهه` hisham,ishaq | **لِٱبۡنِهِۦ** hafs,shubah,bazzi  ·  **لِابْنِهِۦ** qalun,warsh,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِاِبۡنِهِۦ** duri,susi  ·  **لِٱبْنِهِه** hisham,ishaq  ·  **لِٱبْنِهِۦ** khalaf,khallad,abu-al-harith |
| 52994 | 31:15 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 53097 | 31:20 | `طهره` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `ٮعمطهره` ruways,rawh | **ظَٰهِرَةࣰ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  **ظَٰهِرَةٗ** duri  ·  **نِعْمࣰَظَٰهِرَةࣰ** ruways,rawh |
| 53205 | 31:27 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 53279 | 31:31 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦٓ** hafs,shubah,duri,khalaf,khallad,abu-al-harith  ·  **ءَايَٰتِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **اٰيَٰتِهِۦٓ** warsh  ·  **ءَايَٰتِهِهٓ** hisham,ishaq |
| 53319 | 31:33 | `ولده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ولدهه` hisham,ishaq | **وَلَدِهِۦ** hafs,shubah,bazzi,duri,susi,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَّلَدِهِۦ** qalun,warsh  ·  **وَلَدِهِه** hisham,ishaq  ·  **وَّلَدِهِۦ** khalaf |
| 53325 | 31:33 | `والده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `والدهه` hisham,ishaq | **وَالِدِهِۦ** hafs,shubah,bazzi,duri,susi,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَّالِدِهِۦ** qalun,warsh  ·  **وَالِدِهِه** hisham,ishaq  ·  **وَّالِدِهِۦ** khalaf |
| 53410 | 32:4 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 53463 | 32:9 | `روحه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `روحهه` hisham,ishaq | **رُّوحِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رُّوحِهِه** hisham,ishaq  ·  **رُّوحِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 53621 | 32:20 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 53637 | 32:22 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 53654 | 32:23 | `لڡاٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لڡاٮهه` hisham,ishaq | **لِّقَآئِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **لِّقَآئِهِه** hisham,ishaq  ·  **لِّقَآئِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 53707 | 32:27 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 53738 | 33:1 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh |
| 53776 | 33:4 | `حوڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حوڡهه` hisham,ishaq | **جَوۡفِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **جَوْفِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **جَوْفِهِه** hisham,ishaq |
| 53780 | 33:4 | `الى` hafs,shubah,bazzi,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `الٮى` qalun,ruways,rawh | **ٱلَّٰٓـِٔي** hafs,shubah  ·  **ٱلَّـٰٓيۡ** bazzi  ·  **ࡲ۬لَّٰٓئِے** qalun  ·  **ࡲ۬لٜےْ** warsh  ·  **اُ۬لَّٰٓيۡ** duri  ·  **ࡲ۬لَّٰٓيۡ** susi  ·  **ٱلَِّٰٓٔي** hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **ٱلَّٰٓي** ibn-wardan,ibn-jammaz  ·  **ٱلَّٰٓئِي** ruways,rawh |
| 53816 | 33:5 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 54212 | 33:28 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** hisham,khallad,abu-al-harith,ishaq  ·  **يَّٰٓأَيُّهَا** khalaf  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh |
| 54261 | 33:31 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 54285 | 33:32 | `ڡلٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡلٮهه` hisham,ishaq | **قَلۡبِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَلْبِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَلْبِهِه** hisham,ishaq |
| 54524 | 33:46 | `ٮادٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮادٮهه` hisham,ishaq | **بِإِذۡنِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِإِذْنِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِإِذْنِهِه** hisham,ishaq |
| 54569 | 33:50 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** hisham,khallad,abu-al-harith,ishaq  ·  **يَّٰٓأَيُّهَا** khalaf  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh |
| 54603 | 33:50 | `اراد` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اراد‏` warsh | **أَرَادَ** hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **ࡰرَادَ‏** warsh |
| 54721 | 33:53 | `ڡٮسٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮسٮحٮه` hisham,ishaq | **فَيَسۡتَحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَيَسْتَحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَيَسْتَحْيِه** hisham,ishaq |
| 54725 | 33:53 | `ٮسٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮسٮحٮه` hisham,ishaq | **يَسۡتَحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **يَسْتَحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **يَسْتَحْيِه** hisham,ishaq |
| 54751 | 33:53 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦٓ** hafs,shubah,duri  ·  **بَعۡدِهِۦ** bazzi,susi  ·  **بَعْدِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **بَعْدِهِهٓ** hisham,ishaq |
| 54839 | 33:59 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** hisham,khallad,abu-al-harith,ishaq  ·  **يَّٰٓأَيُّهَا** khalaf  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh |
| 55125 | 34:6 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **إِلَىٰۜرَٰطِ** ruways |
| 55150 | 34:8 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 55231 | 34:12 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 55267 | 34:14 | `موٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `موٮهه` hisham,ishaq | **مَوۡتِهِۦٓ** hafs,shubah,duri  ·  **مَوۡتِهِۦ** bazzi,susi  ·  **مَوْتِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **مَوْتِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **مَوْتِهِهٓ** hisham,ishaq |
| 55487 | 34:27 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 55617 | 34:34 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 55680 | 34:39 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 55876 | 34:52 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 55879 | 34:52 | `الٮٮاوس` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `الٮٮااوس` khalaf,khallad,abu-al-harith,ishaq | **ٱلتَّنَاوُشُ** hafs,bazzi  ·  **ٱلتَّنَآؤُشُ** shubah  ·  **ࡲ۬لتَّنَاوُشُ** qalun,warsh  ·  **اُ۬لتَّنَآؤُشُ** duri  ·  **ࡲ۬لتَّنَآؤُشُ** susi  ·  **ٱلتَّنَاوُشُ** hisham,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ٱلتَّنَااؤُشُ** khalaf,khallad,abu-al-harith,ishaq |
| 55885 | 34:53 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 55947 | 35:2 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 56027 | 35:8 | `عمله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عملهه` hisham,ishaq | **عَمَلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عَمَلِهِه** hisham,ishaq |
| 56106 | 35:11 | `ٮعلمه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعلمهه` hisham,ishaq | **بِعِلۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِعِلْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِعِلْمِهِه** hisham,ishaq |
| 56114 | 35:11 | `عمره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عمرهه` hisham,ishaq | **عُمُرِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **عُمُرِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عُمُرِهِهٓ** hisham,ishaq |
| 56148 | 35:12 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 56174 | 35:13 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 56248 | 35:18 | `لٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لٮڡسهه` hisham,ishaq | **لِنَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِنَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِنَفْسِهِه** hisham,ishaq |
| 56325 | 35:27 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 56375 | 35:30 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦٓ** hafs,shubah,duri  ·  **فَضۡلِهِۦ** bazzi,susi  ·  **فَضْلِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **فَضْلِهِهٓ** hisham,ishaq |
| 56392 | 35:31 | `ٮعٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعٮادهه` hisham,ishaq | **بِعِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِعِبَادِهِه** hisham,ishaq |
| 56404 | 35:32 | `لٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لٮڡسهه` hisham,ishaq | **لِّنَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِّنَفْسِهِۦ** qalun,warsh  ·  **لِّنَفْسِهِه** hisham,ishaq  ·  **لِّنَفْسِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 56445 | 35:35 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 56578 | 35:41 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦٓ** hafs,shubah,duri  ·  **بَعۡدِهِۦ** bazzi,susi  ·  **بَعْدِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **بَعْدِهِهٓ** hisham,ishaq |
| 56606 | 35:43 | `السٮى` hafs,shubah,bazzi,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `السٮٮى` qalun | **ٱلسَّيِّيِٕ** hafs,shubah,bazzi  ·  **ࡰ۬لسَّيِّئِے** qalun  ·  **ࡰ۬لسَّيِّےِٕ** warsh  ·  **اَ۬لسَّيِّيِٕ** duri  ·  **ࡱ۬لسَّيِّيِٕ** susi  ·  **ٱلسَّيِّيِ** hisham,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **ٱلسَّيِّئْ** khalaf,khallad |
| 56612 | 35:43 | `ٮاهله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮاهلهه` hisham,ishaq | **بِأَهۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِأَهْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَهْلِهِه** hisham,ishaq |
| 56681 | 35:45 | `ٮعٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعٮادهه` hisham,ishaq | **بِعِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِعِبَادِهِه** hisham,ishaq |
| 56689 | 36:4 | `على` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `علٮرط` ruways | **عَلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **عَلَىٰۜرَٰطࣲ** ruways |
| 56826 | 36:19 | `اٮں` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮٮں` hisham | **أَئِن** hafs,shubah,warsh,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **أَىٜن** bazzi  ·  **أَٰئِن** qalun  ·  **أَٰى۪ن** duri  ·  **أَٰىٜن** susi  ·  **أَئِىن** hisham  ·  **ءَٰايْن** ibn-wardan,ibn-jammaz |
| 56859 | 36:23 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 56898 | 36:28 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways  ·  `ڡومهه` hisham,rawh,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways  ·  **قَوْمِهِه** hisham,rawh,ishaq |
| 56900 | 36:28 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways  ·  `ٮعدهه` hisham,rawh,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways  ·  **بَعْدِهِه** hisham,rawh,ishaq |
| 56925 | 36:30 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways  ·  `ٮهه` hisham,rawh,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways  ·  **بِهِه** hisham,rawh,ishaq |
| 56966 | 36:35 | `ٮمره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways  ·  `ٮمرهه` hisham,rawh,ishaq | **ثَمَرِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,ibn-wardan,ibn-jammaz,ruways  ·  **ثَمَرِهِه** hisham,rawh  ·  **ثُمُرِهِۦ** khalaf,khallad,abu-al-harith  ·  **ثُمُرِهِه** ishaq |
| 56968 | 36:35 | `عملٮه` hafs,bazzi,qalun,warsh,duri,susi,hisham,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عملٮ` shubah,khalaf,khallad,abu-al-harith,ishaq | **عَمِلَتۡهُ** hafs,duri,susi  ·  **عَمِلَتۡ** shubah  ·  **عَمِلَتۡهُۥ** bazzi  ·  **عَمِلَتْهُ** qalun,warsh,hisham,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عَمِلَتْ** khalaf,khallad,abu-al-harith,ishaq |
| 57035 | 36:42 | `مٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `مٮلهه` hisham,ishaq | **مِّثۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **مِّثْلِهِۦ** qalun,warsh  ·  **مِّثْلِهِه** hisham,ishaq  ·  **مِّثْلِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 57208 | 36:61 | `هدا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `هدارط` ruways | **هَٰذَا** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **هَٰذَاۜرَٰطࣱ** ruways |
| 57219 | 36:63 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 57246 | 36:66 | `الصرط` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الرط` ruways | **ٱلصِّرَٰطَ** hafs,shubah,bazzi  ·  **ࡲ۬لصِّرَٰطَ** qalun,warsh,susi  ·  **اُ۬لصِّرَٰطَ** duri  ·  **ٱلصِّرَٰطَ** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **ٱلۜرَٰطَ** ruways |
| 57402 | 36:83 | `ٮٮده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮدهه` hisham,ishaq | **بِيَدِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh  ·  **بِيَدِهِه** hisham,ishaq  ·  **بِيَدِهِ** ruways |
| 57491 | 37:17 | `اواٮاوٮا` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `او` hisham | **أَوَءَابَآؤُنَا** hafs,shubah,bazzi,warsh,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **أَوْءَابَآؤُنَا** qalun,ibn-wardan,ibn-jammaz  ·  **أَوْ** hisham |
| 57515 | 37:21 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 57528 | 37:23 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **إِلَىٰۜرَٰطِ** ruways |
| 57754 | 37:68 | `لالى` hafs,shubah,bazzi,qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `لاالى` duri,susi | **لَإِلَى** hafs,shubah,bazzi,qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **لَإِاْلَى** duri,susi |
| 57818 | 37:83 | `سٮعٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮعٮهه` hisham,ishaq | **شِيعَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **شِيعَتِهِه** hisham,ishaq |
| 57828 | 37:85 | `وڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وڡومهه` hisham,ishaq | **وَقَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **وَقَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَقَوْمِهِه** hisham,ishaq |
| 57883 | 37:98 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 57976 | 37:113 | `لٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لٮڡسهه` hisham,ishaq | **لِّنَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِّنَفْسِهِۦ** qalun,warsh  ·  **لِّنَفْسِهِه** hisham,ishaq  ·  **لِّنَفْسِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 57996 | 37:118 | `الصرط` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الرط` ruways | **ٱلصِّرَٰطَ** hafs,shubah,bazzi  ·  **ࡰ۬لصِّرَٰطَ** qalun,warsh  ·  **اَ۬لصِّرَٰطَ** duri  ·  **ࡱ۬لصِّرَٰطَ** susi  ·  **ٱلصِّرَٰطَ** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **ٱلۜرَٰطَ** ruways |
| 58020 | 37:124 | `لڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لڡومهه` hisham,ishaq | **لِقَوۡمِهِۦٓ** hafs,shubah,duri  ·  **لِقَوۡمِهِۦ** bazzi  ·  **لِقَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِقَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **لِّقَوۡمِهِۦ** susi  ·  **لِقَوْمِهِهٓ** hisham,ishaq |
| 58102 | 37:144 | `ٮطٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮطٮهه` hisham,ishaq | **بَطۡنِهِۦٓ** hafs,shubah,duri  ·  **بَطۡنِهِۦ** bazzi,susi  ·  **بَطْنِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَطْنِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **بَطْنِهِهٓ** hisham,ishaq |
| 58220 | 37:170 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 58466 | 38:22 | `الصرط` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الرط` ruways | **ٱلصِّرَٰطِ** hafs,shubah,bazzi  ·  **ࡴ۬لصِّرَٰطِ** qalun,warsh  ·  **اِ۬لصِّرَٰطِ** duri  ·  **ࡵ۬لصِّرَٰطِ** susi  ·  **ٱلصِّرَٰطِ** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **ٱلۜرَٰطِ** ruways |
| 58488 | 38:24 | `ٮعاحه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعاحهه` hisham,ishaq | **نِعَاجِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نِعَاجِهِه** hisham,ishaq |
| 58587 | 38:29 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 58626 | 38:34 | `كرسٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `كرسٮهه` hisham,ishaq | **كُرۡسِيِّهِۦ** hafs,shubah,bazzi,duri,susi  ·  **كُرْسِيِّهِۦ** qalun,warsh  ·  **كُرْسِيِّهِه** hisham,ishaq  ·  **كُرْسِيِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 58649 | 38:36 | `ٮامره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮامرهه` hisham,ishaq | **بِأَمۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِأَمْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَمْرِهِه** hisham,ishaq |
| 58705 | 38:44 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **بِّهِه** hisham,ishaq  ·  **بِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 58790 | 38:58 | `سكله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سكلهه` hisham,ishaq | **شَكۡلِهِۦٓ** hafs,shubah,duri  ·  **شَكۡلِهِۦ** bazzi,susi  ·  **شَكْلِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **شَكْلِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **شَكْلِهِهٓ** hisham,ishaq |
| 58834 | 38:63 | `اٮحدٮهم` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `اسٮحدٮهم` khallad,ruways,rawh | **أَتَّخَذۡنَٰهُمۡ** hafs,shubah  ·  **أَتَّخَذۡنَٰهُمُۥ** bazzi  ·  **أَتَّخَذْنَٰهُمْ** qalun,warsh  ·  **اِ۪تَّخَذۡنَٰهُمۡ** duri  ·  **ࡵٜتَّخَذۡنَٰهُمۡ** susi  ·  **أَتَّخَذْنَٰهُمْ** hisham  ·  **ٱتَّخَذْنَٰهُمْ** khalaf,abu-al-harith,ishaq  ·  **اسْتَّخَذْنَٰهُمْ** khallad,ruways,rawh  ·  **أَتَّخَذْنَٰهُمۥُ** ibn-wardan,ibn-jammaz |
| 59026 | 39:3 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 59183 | 39:8 | `سٮٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮٮلهه` hisham,ishaq | **سَبِيلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَبِيلِهِه** hisham,ishaq |
| 59203 | 39:9 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 59270 | 39:15 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 59297 | 39:16 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 59370 | 39:21 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 59396 | 39:22 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَّبِّهِه** hisham,ishaq  ·  **رَّبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 59431 | 39:23 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 59443 | 39:24 | `ٮوحهه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮوحههه` hisham,ishaq | **بِوَجۡهِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِوَجْهِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِوَجْهِهِه** hisham,ishaq |
| 59543 | 39:33 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 59553 | 39:34 | `حرا` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `حروا` qalun,warsh,ibn-wardan,ibn-jammaz | **جَزَآءُ** hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **جَزَٰٓؤُاْ** qalun,warsh  ·  **جَزَٰٓؤاْ** ibn-wardan,ibn-jammaz |
| 59574 | 39:36 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 59616 | 39:38 | `صره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `صرهه` hisham,ishaq | **ضُرِّهِۦٓ** hafs,shubah,warsh  ·  **ضُرِّهِۦ** bazzi,qalun  ·  **ضُرَّهُۥٓ** duri  ·  **ضُرَّهُۥ** susi  ·  **ضُرِّهِهٓ** hisham,ishaq  ·  **ضُرِّهِۦٓ** khalaf,khallad,abu-al-harith  ·  **ضُرِّهِۦ** ibn-wardan,ibn-jammaz  ·  **ضُرَّهُۥ** ruways,rawh |
| 59623 | 39:38 | `رحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحمٮهه` hisham,ishaq | **رَحۡمَتِهِۦ** hafs,shubah,bazzi  ·  **رَحْمَتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz  ·  **رَّحۡمَتَهُۥ** duri,susi  ·  **رَحْمَتِهِه** hisham,ishaq  ·  **رَّحْمَتَهُۥ** ruways,rawh |
| 59655 | 39:41 | `ڡلٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡلٮڡسهه` hisham,ishaq | **فَلِنَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَلِنَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَلِنَفْسِهِه** hisham,ishaq |
| 59730 | 39:45 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 59762 | 39:47 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 59785 | 39:48 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 59962 | 39:61 | `ٮمڡارٮهم` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮمڡاردٮهم` khalaf,abu-al-harith,ishaq | **بِمَفَازَتِهِمۡ** hafs,duri,susi  ·  **بِمَفَازَٰتِهِمۡ** shubah  ·  **بِمَفَازَتِهِمُۥ** bazzi  ·  **بِمَفَازَتِهِمْ** qalun,warsh,hisham,ruways,rawh  ·  **بِمَفَازدٰتِهِمْ** khalaf,abu-al-harith,ishaq  ·  **بِمَفَازَٰتِهِمْ** khallad  ·  **بِمَفَازَتِهِمۥُ** ibn-wardan,ibn-jammaz |
| 59992 | 39:64 | `ٮامروٮى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮامروٮٮى` hisham | **تَأۡمُرُوٓنِّيٓ** hafs,shubah,duri  ·  **تَأۡمُرُوٓنِّيَ** bazzi  ·  **تَأْمُرُونِيَ** qalun  ·  **تَامُرُونِيَ** warsh,ibn-wardan,ibn-jammaz  ·  **تَامُرُوٓنِّي** susi  ·  **تَأْمُرُونَنِيٓ** hisham  ·  **تَأْمُرُوٓنِّيٓ** khalaf,khallad,abu-al-harith,ishaq  ·  **تَأْمُرُوٓنِّي** ruways,rawh |
| 60020 | 39:67 | `ڡدره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡدرهه` hisham,ishaq | **قَدۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَدْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَدْرِهِه** hisham,ishaq |
| 60028 | 39:67 | `ٮٮمٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮمٮٮهه` hisham,ishaq | **بِيَمِينِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِيَمِينِهِه** hisham,ishaq |
| 60061 | 39:69 | `وحاى` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `وحى` qalun,warsh,ibn-wardan,ibn-jammaz | **وَجِاْيٓءَ** hafs,shubah,bazzi,duri,susi,khalaf,khallad,rawh,ishaq  ·  **وَجِےٓءَ** qalun,warsh  ·  **وَجاْيٓءَ** hisham,abu-al-harith  ·  **وَجِيٓءَ** ibn-wardan,ibn-jammaz  ·  **وَجايٓءَ** ruways |
| 60218 | 40:5 | `امه` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `امهه` khalaf,abu-al-harith,ishaq | **أُمَّةِۭ** hafs,shubah,bazzi,susi  ·  **أُمَّةِۢ** qalun,warsh,duri  ·  **أُمَّةِۭ** hisham,khallad  ·  **أُمَّةِة** khalaf,abu-al-harith,ishaq  ·  **أُمَّةِۢ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 60249 | 40:7 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 60332 | 40:12 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 60341 | 40:13 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 60367 | 40:15 | `امره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `امرهه` hisham,ishaq | **أَمۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَمْرِهِۦ** qalun,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ࡰمْرِهِۦ** warsh  ·  **أَمْرِهِه** hisham,ishaq |
| 60372 | 40:15 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 60431 | 40:20 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 60528 | 40:26 | `اں` hafs,shubah,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `واں` bazzi,qalun,warsh,duri,susi,hisham,ibn-wardan,ibn-jammaz | **أَن** hafs,shubah,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **وَأَن** bazzi,duri,susi,hisham,ibn-wardan,ibn-jammaz  ·  **وَأَنْ** qalun,warsh |
| 60669 | 40:34 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 60678 | 40:34 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 60732 | 40:37 | `عمله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عملهه` hisham,ishaq | **عَمَلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عَمَلِهِه** hisham,ishaq |
| 60797 | 40:42 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 60801 | 40:42 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 61168 | 40:68 | `ٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحٮه` hisham,ishaq | **يُحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **يُحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **يُحْيِه** hisham,ishaq |
| 61193 | 40:70 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 61320 | 40:81 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 61363 | 40:83 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 61375 | 40:84 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 61390 | 40:85 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 61557 | 41:14 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 61899 | 41:39 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦٓ** hafs,shubah,duri,khalaf,khallad,abu-al-harith  ·  **ءَايَٰتِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **اٰيَٰتِهِۦٓ** warsh  ·  **ءَايَٰتِهِهٓ** hisham,ishaq |
| 61963 | 41:42 | `حلڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حلڡهه` hisham,ishaq | **خَلۡفِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **خَلْفِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **خَلْفِهِه** hisham,ishaq |
| 62036 | 41:46 | `ڡلٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡلٮڡسهه` hisham,ishaq | **فَلِنَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَلِنَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَلِنَفْسِهِه** hisham,ishaq |
| 62061 | 41:47 | `ٮعلمه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعلمهه` hisham,ishaq | **بِعِلۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِعِلْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِعِلْمِهِه** hisham,ishaq |
| 62133 | 41:51 | `ٮحاٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحاٮٮهه` hisham,ishaq | **بِجَانِبِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِجَانِبِهِه** hisham,ishaq |
| 62149 | 41:52 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 62232 | 42:6 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 62274 | 42:8 | `رحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحمٮهه` hisham,ishaq | **رَحۡمَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **رَحْمَتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَحْمَتِهِه** hisham,ishaq |
| 62285 | 42:9 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 62327 | 42:11 | `كمٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `كمٮلهه` hisham,ishaq | **كَمِثۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **كَمِثْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **كَمِثْلِهِه** hisham,ishaq |
| 62351 | 42:13 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 62358 | 42:13 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 62460 | 42:16 | `وعلٮهم` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `علٮهم` khalaf | **وَعَلَيۡهِمۡ** hafs,shubah,duri,susi  ·  **وَعَلَيۡهِمُۥ** bazzi  ·  **وَعَلَيْهِمْ** qalun,warsh,hisham,abu-al-harith,ishaq  ·  **عَلَيْهُمْ** khalaf  ·  **وَعَلَيْهُمْ** khallad,ruways,rawh  ·  **وَعَلَيْهِمۥُ** ibn-wardan,ibn-jammaz |
| 62500 | 42:19 | `ٮعٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعٮادهه` hisham,ishaq | **بِعِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِعِبَادِهِه** hisham,ishaq |
| 62515 | 42:20 | `حرٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حرٮهه` hisham,ishaq | **حَرۡثِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **حَرْثِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **حَرْثِهِه** hisham,ishaq |
| 62521 | 42:20 | `ٮوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮوٮهه` hisham,ishaq | **نُؤۡتِهِۦ** hafs,bazzi  ·  **نُؤۡتِهۡ** shubah,duri  ·  **نُؤْتِهِ** qalun,ruways,rawh  ·  **نُوتِهِۦ** warsh  ·  **نُوتِهۡ** susi  ·  **نُؤْتِهِه** hisham,ishaq  ·  **نُؤْتِهْ** khalaf,khallad  ·  **نُؤْتِهِۦ** abu-al-harith  ·  **نُوتِهْ** ibn-wardan,ibn-jammaz |
| 62621 | 42:24 | `ٮكلمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮكلمٮهه` hisham,ishaq | **بِكَلِمَٰتِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِكَلِمَٰتِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِكَلِمَٰتِهِهٓ** hisham,ishaq |
| 62631 | 42:25 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 62645 | 42:26 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 62654 | 42:27 | `لعٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لعٮادهه` hisham,ishaq | **لِعِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِعِبَادِهِه** hisham,ishaq |
| 62664 | 42:27 | `ٮعٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعٮادهه` hisham,ishaq | **بِعِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِعِبَادِهِه** hisham,ishaq |
| 62681 | 42:29 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **اٰيَٰتِهِۦ** warsh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 62700 | 42:30 | `ڡٮما` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ٮما` qalun,warsh,hisham,ibn-wardan,ibn-jammaz | **فَبِمَا** hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **بِمَا** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **بِِۭمَا** hisham |
| 62733 | 42:33 | `طهره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `طهرهه` hisham,ishaq | **ظَهۡرِهِۦٓ** hafs,shubah,duri  ·  **ظَهۡرِهِۦ** bazzi,susi  ·  **ظَهْرِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ظَهْرِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **ظَهْرِهِهٓ** hisham,ishaq |
| 62818 | 42:41 | `طلمه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `طلمهه` hisham,ishaq | **ظُلۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **ظُلْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ظُلْمِهِه** hisham,ishaq |
| 62855 | 42:44 | `ٮعده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮعدهه` hisham,ishaq | **بَعۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بَعْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَعْدِهِه** hisham,ishaq |
| 63000 | 42:51 | `ٮادٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮادٮهه` hisham,ishaq | **بِإِذۡنِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِإِذْنِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِإِذْنِهِه** hisham,ishaq |
| 63023 | 42:52 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 63030 | 42:52 | `الى` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `الٮرط` ruways | **إِلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **إِلَىٰۜرَٰطࣲ** ruways |
| 63033 | 42:53 | `صرط` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `رط` ruways | **صِرَٰطِ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **ۜرَٰطِ** ruways |
| 63084 | 43:7 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 63121 | 43:11 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 63139 | 43:13 | `طهوره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `طهورهه` hisham,ishaq | **ظُهُورِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ظُهُورِهِه** hisham,ishaq |
| 63164 | 43:15 | `عٮاده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮادهه` hisham,ishaq | **عِبَادِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عِبَادِهِه** hisham,ishaq |
| 63229 | 43:21 | `ڡٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮلهه` hisham,ishaq | **قَبۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَبْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبْلِهِه** hisham,ishaq |
| 63231 | 43:21 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 63277 | 43:24 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 63290 | 43:26 | `وڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وڡومهه` hisham,ishaq | **وَقَوۡمِهِۦٓ** hafs,shubah,duri  ·  **وَقَوۡمِهِۦ** bazzi,susi  ·  **وَقَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَقَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **وَقَوْمِهِهٓ** hisham,ishaq |
| 63304 | 43:28 | `عڡٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عڡٮهه` hisham,ishaq | **عَقِبِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عَقِبِهِه** hisham,ishaq |
| 63323 | 43:30 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 63461 | 43:43 | `على` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `علٮرط` ruways | **عَلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **عَلَىٰۜرَٰطࣲ** ruways |
| 63489 | 43:46 | `وملاٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وملاٮهه` hisham,ishaq | **وَمَلَإِيْهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَمَلَإِيْهِه** hisham,ishaq |
| 63536 | 43:51 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِه** hisham,ishaq |
| 63637 | 43:61 | `هدا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `هدارط` ruways | **هَٰذَا** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **هَٰذَاۜرَٰطࣱ** ruways |
| 63670 | 43:64 | `هدا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `هدارط` ruways | **هَٰذَا** hafs,shubah,bazzi,qalun,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **هَّٰذَا** susi  ·  **هَٰذَاۜرَٰطࣱ** ruways |
| 63701 | 43:68 | `ٮعٮاد` hafs,bazzi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ٮعٮادى` shubah,qalun,warsh,duri,susi,hisham,ibn-wardan,ibn-jammaz | **يَٰعِبَادِ** hafs,bazzi,khalaf,khallad,abu-al-harith,rawh,ishaq  ·  **يَٰعِبَادِيَ** shubah  ·  **يَٰعِبَادِے** qalun,warsh  ·  **يَٰعِبَادِي** duri,susi,hisham,ibn-wardan,ibn-jammaz  ·  **يَٰعِبَادِۦ** ruways |
| 63727 | 43:71 | `ٮسٮهٮه` hafs,qalun,warsh,hisham,ibn-wardan,ibn-jammaz  ·  `ٮسٮهى` shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq | **تَشۡتَهِيهِ** hafs  ·  **تَشۡتَهِي** shubah,bazzi,duri,susi  ·  **تَشْتَهِيهِ** qalun,warsh,hisham,ibn-wardan,ibn-jammaz  ·  **تَشْتَهِي** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 63919 | 44:8 | `ٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحٮه` hisham,ishaq | **يُحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **يُحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **يُحْيِه** hisham,ishaq |
| 64162 | 44:48 | `راسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `راسهه` hisham,ishaq | **رَأۡسِهِۦ** hafs,shubah,bazzi,duri  ·  **رَأْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ruways,rawh  ·  **رَاسِهِۦ** susi,ibn-wardan,ibn-jammaz  ·  **رَأْسِهِه** hisham,ishaq |
| 64175 | 44:50 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 64276 | 45:6 | `واٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `واٮٮهه` hisham,ishaq | **وَءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَءَايَٰتِهِه** hisham,ishaq |
| 64345 | 45:12 | `ٮامره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮامرهه` hisham,ishaq | **بِأَمۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِأَمْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِأَمْرِهِه** hisham,ishaq |
| 64348 | 45:12 | `ڡصله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡصلهه` hisham,ishaq | **فَضۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَضْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَضْلِهِه** hisham,ishaq |
| 64384 | 45:15 | `ڡلٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡلٮڡسهه` hisham,ishaq | **فَلِنَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **فَلِنَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **فَلِنَفْسِهِه** hisham,ishaq |
| 64505 | 45:23 | `سمعه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سمعهه` hisham,ishaq | **سَمۡعِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **سَمْعِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَمْعِهِه** hisham,ishaq |
| 64506 | 45:23 | `وڡلٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وڡلٮهه` hisham,ishaq | **وَقَلۡبِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **وَقَلْبِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَقَلْبِهِه** hisham,ishaq |
| 64509 | 45:23 | `ٮصره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮصرهه` hisham,ishaq | **بَصَرِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بَصَرِهِه** hisham,ishaq |
| 64616 | 45:30 | `رحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحمٮهه` hisham,ishaq | **رَحۡمَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **رَحْمَتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَحْمَتِهِه** hisham,ishaq |
| 64664 | 45:33 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 64822 | 46:8 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 64861 | 46:10 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 64868 | 46:10 | `مٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `مٮلهه` hisham,ishaq | **مِثۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **مِثْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **مِثْلِهِه** hisham,ishaq |
| 64891 | 46:11 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 64897 | 46:12 | `ڡٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡٮلهه` hisham,ishaq | **قَبۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **قَبْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَبْلِهِه** hisham,ishaq |
| 64937 | 46:15 | `احسٮا` hafs,shubah,khalaf,khallad,abu-al-harith,ishaq  ·  `حسٮا` bazzi,qalun,warsh,duri,susi,hisham,ibn-wardan,ibn-jammaz,ruways,rawh | **إِحۡسَٰنًا** hafs,shubah  ·  **حُسۡنًا** bazzi,duri,susi  ·  **حُسْناً** qalun,warsh  ·  **حُسْنًا** hisham,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **إِحْسَٰنًا** khalaf,khallad,abu-al-harith,ishaq |
| 65092 | 46:21 | `حلڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حلڡهه` hisham,ishaq | **خَلۡفِهِۦٓ** hafs,shubah,duri  ·  **خَلۡفِهِۦ** bazzi,susi  ·  **خَلْفِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **خَلْفِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **خَلْفِهِهٓ** hisham,ishaq |
| 65123 | 46:23 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 65141 | 46:24 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 65190 | 46:26 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 65261 | 46:31 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 65282 | 46:32 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **دُونِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِهٓ** hisham,ishaq |
| 65535 | 47:14 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَّبِّهِه** hisham,ishaq  ·  **رَّبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 65540 | 47:14 | `عمله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عملهه` hisham,ishaq | **عَمَلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عَمَلِهِه** hisham,ishaq |
| 65880 | 47:38 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَّفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَّفْسِهِۦ** qalun,warsh  ·  **نَّفْسِهِه** hisham,ishaq  ·  **نَّفْسِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 65911 | 48:2 | `وٮهدٮك` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `وٮهدٮكرطا` ruways | **وَيَهۡدِيَكَ** hafs,shubah,bazzi,duri,susi  ·  **وَيَهْدِيَكَ** qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **وَيَهْدِيَكَۜرَٰطࣰا** ruways |
| 65992 | 48:9 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 66013 | 48:10 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نَفْسِهِه** hisham,ishaq |
| 66084 | 48:13 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 66222 | 48:20 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 66230 | 48:20 | `وٮهدٮكم` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `وٮهدٮكمرطا` ruways | **وَيَهۡدِيَكُمۡ** hafs,shubah,duri,susi  ·  **وَيَهۡدِيَكُمُۥ** bazzi  ·  **وَيَهْدِيَكُمْ** qalun,warsh,hisham,khalaf,khallad,abu-al-harith,rawh,ishaq  ·  **وَيَهْدِيَكُمُۥ** ibn-wardan,ibn-jammaz  ·  **وَيَهْدِيَكُمْۜرَٰطࣰا** ruways |
| 66319 | 48:25 | `رحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحمٮهه` hisham,ishaq | **رَحۡمَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **رَحْمَتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَحْمَتِهِه** hisham,ishaq |
| 66343 | 48:26 | `رسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رسولهه` hisham,ishaq | **رَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَسُولِهِه** hisham,ishaq |
| 66396 | 48:28 | `كله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `كلهه` hisham,ishaq | **كُلِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **كُلِّهِه** hisham,ishaq  ·  **كُلِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 66438 | 48:29 | `سوڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سوڡهه` hisham,ishaq | **سُوقِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سُوقِهِه** hisham,ishaq |
| 66462 | 49:1 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 66743 | 49:15 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 66874 | 50:9 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 66886 | 50:11 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 66927 | 50:16 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 67040 | 50:30 | `امٮلاٮ` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `امٮلٮلٮ` ibn-wardan,ibn-jammaz | **ٱمۡتَلَأۡتِ** hafs,shubah,bazzi  ·  **ࡴٜمْتَلَأْتِ** qalun,warsh  ·  **اِ۪مۡتَلَأۡتِ** duri  ·  **ࡵٜمۡتَلَاتِ** susi  ·  **ٱمْتَلأَْتِ** hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **ٱمْتَليلتِ** ibn-wardan,ibn-jammaz |
| 67148 | 50:43 | `ٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحٮه` hisham,ishaq | **نُحۡيِۦ** hafs,shubah,bazzi,duri  ·  **نُحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نُّحۡيِۦ** susi  ·  **نُحْيِه** hisham,ishaq |
| 67220 | 51:14 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 67289 | 51:26 | `اهله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اهلهه` hisham,ishaq | **أَهۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَهْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أَهْلِهِه** hisham,ishaq |
| 67373 | 51:39 | `ٮركٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮركٮهه` hisham,ishaq | **بِرُكۡنِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **بِرُكْنِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِرُكْنِهِه** hisham,ishaq |
| 67481 | 51:53 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 67703 | 52:30 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 67728 | 52:34 | `مٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `مٮلهه` hisham,ishaq | **مِّثۡلِهِۦٓ** hafs,shubah,duri  ·  **مِّثۡلِهِۦ** bazzi,susi  ·  **مِّثْلِهِۦ** qalun  ·  **مِّثْلِهِۦٓ** warsh  ·  **مِّثْلِهِهٓ** hisham,ishaq  ·  **مِّثْلِهِۦٓ** khalaf,khallad,abu-al-harith  ·  **مِّثْلِهِۦ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 67882 | 53:10 | `عٮده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮدهه` hisham,ishaq | **عَبۡدِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **عَبْدِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عَبْدِهِه** hisham,ishaq |
| 67995 | 53:28 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 68031 | 53:30 | `سٮٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮٮلهه` hisham,ishaq | **سَبِيلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَبِيلِهِه** hisham,ishaq |
| 68440 | 54:37 | `صٮڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `صٮڡهه` hisham,ishaq | **ضَيۡفِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **ضَيْفِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ضَيْفِهِه** hisham,ishaq |
| 68627 | 55:22 | `اللولو` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `اللولوا` qalun,warsh,ibn-wardan,ibn-jammaz | **ٱللُّؤۡلُؤُ** hafs,bazzi  ·  **ٱللُّولُؤُ** shubah  ·  **ࡰ۬للُّؤْلُؤُاْ** qalun,warsh  ·  **اَ۬للُّؤۡلُؤُ** duri  ·  **ࡱ۬للُّولُؤُ** susi  ·  **ٱللُّؤْلُؤُ** hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **ٱللُّولُؤُاْ** ibn-wardan,ibn-jammaz |
| 68725 | 55:39 | `دٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دٮٮهه` hisham,ishaq | **ذَنۢبِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **ذَنۢبِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ذَنۢبِهِهٓ** hisham,ishaq |
| 68743 | 55:43 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 68761 | 55:46 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 69060 | 56:48 | `اواٮاوٮا` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `او` hisham | **أَوَءَابَآؤُنَا** hafs,shubah,bazzi,warsh,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **أَوْءَابَآؤُنَا** qalun,ibn-wardan,ibn-jammaz  ·  **أَوْ** hisham |
| 69292 | 57:2 | `ٮحى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮحٮه` hisham,ishaq | **يُحۡيِۦ** hafs,shubah,bazzi,duri,susi  ·  **يُحْيِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **يُحْيِه** hisham,ishaq |
| 69366 | 57:7 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 69398 | 57:9 | `عٮده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮدهه` hisham,ishaq | **عَبۡدِهِۦٓ** hafs,shubah,duri  ·  **عَبۡدِهِۦ** bazzi,susi  ·  **عَبْدِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **عَبْدِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **عَبْدِهِهٓ** hisham,ishaq |
| 69440 | 57:10 | `وكلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `وكل` hisham | **وَكُلࣰّا** hafs,shubah,bazzi,susi  ·  **وَكُلّاࣰ** qalun,warsh  ·  **وَكُلّٗا** duri  ·  **وَكُلࣱّ** hisham  ·  **وَكُلࣰّا** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 69600 | 57:19 | `ورسله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسلهه` hisham,ishaq | **وَرُسُلِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **وَرُسُلِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرُسُلِهِهٓ** hisham,ishaq |
| 69670 | 57:21 | `ورسله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسلهه` hisham,ishaq | **وَرُسُلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرُسُلِهِه** hisham,ishaq |
| 69816 | 57:28 | `ٮرسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮرسولهه` hisham,ishaq | **بِرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِرَسُولِهِه** hisham,ishaq |
| 69820 | 57:28 | `رحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحمٮهه` hisham,ishaq | **رَّحۡمَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **رَّحْمَتِهِۦ** qalun,warsh  ·  **رَّحْمَتِهِه** hisham,ishaq  ·  **رَّحْمَتِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 69825 | 57:28 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 69882 | 58:2 | `الى` hafs,shubah,bazzi,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `الٮى` qalun | **ٱلَّٰٓـِٔي** hafs,shubah  ·  **ٱلَّٰٓيۡ** bazzi  ·  **ࡰ۬لَّٰٓئِے** qalun  ·  **ࡰ۬لٜےْ** warsh  ·  **اَ۬لَّٰٓيۡ** duri  ·  **ࡱ۬لَّٰٓيۡ** susi  ·  **ٱلَِّٰٓٔي** hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **ٱلَّٰٓي** ibn-wardan,ibn-jammaz  ·  **ٱلَّٰٓيِ** ruways,rawh |
| 69910 | 58:3 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 69934 | 58:4 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 70419 | 59:6 | `رسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رسولهه` hisham,ishaq | **رَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَسُولِهِه** hisham,ishaq |
| 70444 | 59:7 | `رسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رسولهه` hisham,ishaq | **رَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَسُولِهِه** hisham,ishaq |
| 70522 | 59:9 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نَفْسِهِه** hisham,ishaq |
| 70593 | 59:13 | `لاٮٮم` hafs,shubah,bazzi,qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `لااٮٮم` duri,susi | **لَأَنتُمۡ** hafs,shubah  ·  **لَأَنتُمُۥ** bazzi  ·  **لَأَنتُمْ** qalun,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **لَأَنتُمُۥٓ** warsh  ·  **لَأَاْنتُمۡ** duri,susi  ·  **لأََنتُمْ** hisham  ·  **لَأَنتُمۥُ** ibn-wardan,ibn-jammaz |
| 71059 | 60:11 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 71061 | 60:12 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh |
| 71152 | 61:4 | `سٮٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮٮلهه` hisham,ishaq | **سَبِيلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَبِيلِهِه** hisham,ishaq |
| 71160 | 61:5 | `لڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لڡومهه` hisham,ishaq | **لِقَوۡمِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **لِقَوْمِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **لِقَوْمِهِه** hisham,ishaq |
| 71248 | 61:9 | `كله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `كلهه` hisham,ishaq | **كُلِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **كُلِّهِه** hisham,ishaq  ·  **كُلِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 71265 | 61:11 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 71308 | 61:14 | `اٮصار` hafs,shubah,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `اٮصارا` bazzi,qalun,warsh,duri,susi,ibn-wardan,ibn-jammaz | **أَنصَارَ** hafs,shubah,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **أَنصَارࣰا** bazzi,susi,ibn-wardan,ibn-jammaz  ·  **أَنصَاراࣰ** qalun,warsh  ·  **أَنصَارٗا** duri |
| 71309 | 61:14 | `الله` hafs,shubah,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `لله` bazzi,qalun,warsh,duri,susi,ibn-wardan,ibn-jammaz | **ٱللَّهِ** hafs,shubah  ·  **لِّلَّهِ** bazzi,duri,susi  ·  **لِّلهِ** qalun,warsh  ·  **ٱللَّهِ** hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **لِّلهِ** ibn-wardan,ibn-jammaz |
| 71360 | 62:2 | `اٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮٮهه` hisham,ishaq | **ءَايَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ءَايَٰتِهِه** hisham,ishaq |
| 71639 | 63:8 | `ولرسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ولرسولهه` hisham,ishaq | **وَلِرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَلِرَسُولِهِه** hisham,ishaq |
| 71794 | 64:8 | `ورسوله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسولهه` hisham,ishaq | **وَرَسُولِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرَسُولِهِه** hisham,ishaq |
| 71816 | 64:9 | `سٮاٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮاٮهه` hisham,ishaq | **سَيِّـَٔاتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **سَئَِّاتِهِه** hisham,ishaq  ·  **سَئَِّاتِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 71914 | 64:16 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نَفْسِهِه** hisham,ishaq |
| 71935 | 65:1 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh |
| 71993 | 65:2 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 72020 | 65:3 | `امره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `امردهد` hisham | **أَمۡرِهِۦ** hafs  ·  **أَمۡرَهُۥ** shubah,bazzi,duri,susi  ·  **أَمْرَهُۥ** qalun,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **ࡰمْرَهُۥ** warsh  ·  **أَمْردهدۥ** hisham |
| 72027 | 65:4 | `والى` hafs,shubah,bazzi,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `والٮى` qalun | **وَٱلَّٰٓـِٔي** hafs,shubah  ·  **وَٱلَّٰٓيۡ** bazzi  ·  **وَالَّٰٓئِے** qalun  ·  **وَالٜےْ** warsh  ·  **وَاَلَّٰٓيۡ** duri  ·  **وَࡱلَّٰٓيۡ** susi  ·  **وَٱلَِّٰٓٔي** hisham,khallad,abu-al-harith,ishaq  ·  **وَّٱلَِّٰٓٔي** khalaf  ·  **وَٱلَّٰٓي** ibn-wardan,ibn-jammaz  ·  **وَٱلَّٰٓيِ** ruways,rawh |
| 72038 | 65:4 | `والى` hafs,shubah,bazzi,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `والٮى` qalun | **وَٱلَّٰٓـِٔي** hafs,shubah  ·  **وَٱلَّٰٓيۡ** bazzi  ·  **وَالَّٰٓئِے** qalun  ·  **وَالٜےْ** warsh  ·  **وَاَلَّٰٓيۡ** duri  ·  **وَࡱلَّٰٓيۡ** susi  ·  **وَٱلَِّٰٓٔي** hisham,khallad,abu-al-harith,ishaq  ·  **وَّٱلَِّٰٓٔي** khalaf  ·  **وَٱلَّٰٓي** ibn-wardan,ibn-jammaz  ·  **وَٱلَّٰٓيِ** ruways,rawh |
| 72053 | 65:4 | `امره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `امرهه` hisham,ishaq | **أَمۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَمْرِهِۦ** qalun,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ࡰمْرِهِۦ** warsh  ·  **أَمْرِهِه** hisham,ishaq |
| 72065 | 65:5 | `سٮاٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮاٮهه` hisham,ishaq | **سَيِّـَٔاتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **سَئَِّاتِهِه** hisham,ishaq  ·  **سَئَِّاتِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 72105 | 65:7 | `سعٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سعٮهه` hisham,ishaq | **سَعَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَعَتِهِه** hisham,ishaq |
| 72133 | 65:8 | `ورسله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسلهه` hisham,ishaq | **وَرُسُلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرُسُلِهِه** hisham,ishaq |
| 72222 | 66:1 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** hisham,khallad,abu-al-harith,ishaq  ·  **يَّٰٓأَيُّهَا** khalaf  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh |
| 72248 | 66:3 | `اسر` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اسر‏` warsh | **أَسَرَّ** hafs,shubah,bazzi,qalun,duri,susi  ·  **ࡰسَرَّ‏** warsh  ·  **أَسَرَّ** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 72252 | 66:3 | `اروحه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اروحهه` hisham,ishaq | **أَزۡوَٰجِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَزْوَٰجِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أَزْوَٰجِهِه** hisham,ishaq |
| 72256 | 66:3 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 72267 | 66:3 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 72392 | 66:9 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** hisham,khallad,abu-al-harith,ishaq  ·  **يَّٰٓأَيُّهَا** khalaf  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh |
| 72449 | 66:11 | `وعمله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وعملهه` hisham,ishaq | **وَعَمَلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَعَمَلِهِه** hisham,ishaq |
| 72467 | 66:12 | `وكٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وكٮدٮهه` hisham  ·  `وكٮٮهه` ishaq | **وَكُتُبِهِۦ** hafs,duri,susi,ruways,rawh  ·  **وَكِتَٰبِهِۦ** shubah,bazzi,qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz  ·  **وَكِتدٰبِهِه** hisham  ·  **وَكِتَٰبِهِه** ishaq |
| 72606 | 67:13 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 72629 | 67:15 | `ررڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ررڡهه` hisham,ishaq | **رِّزۡقِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **رِّزْقِهِۦ** qalun,warsh  ·  **رِّزْقِهِه** hisham,ishaq  ·  **رِّزْقِهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 72709 | 67:22 | `وحهه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وحههه` hisham,ishaq | **وَجۡهِهِۦٓ** hafs,shubah,duri  ·  **وَجۡهِهِۦ** bazzi,susi  ·  **وَجْهِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَجْهِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **وَجْهِهِهٓ** hisham,ishaq |
| 72714 | 67:22 | `على` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `علٮرط` ruways | **عَلَىٰ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **عَلَىٰۜرَٰطࣲ** ruways |
| 72732 | 67:24 | `دراكم` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `درااكم` khalaf | **ذَرَأَكُمۡ** hafs,shubah,duri,susi  ·  **ذَرَأَكُمُۥ** bazzi  ·  **ذَرَأَكُمْ** qalun,warsh,hisham,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **ذَرَأَاكُمْ** khalaf  ·  **ذَرَأَكُمۥُ** ibn-wardan,ibn-jammaz |
| 72756 | 67:27 | `سٮٮ` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `سلٮٮ` ibn-wardan,ibn-jammaz | **سِيٓـَٔتۡ** hafs,shubah,bazzi,duri,susi  ·  **س۬يٓـَٔتْ** qalun,warsh  ·  **سيَٓٔتْ** hisham,abu-al-harith,ruways  ·  **سِيَٓٔتْ** khalaf,khallad,rawh,ishaq  ·  **سليَٓٔتْ** ibn-wardan,ibn-jammaz |
| 72764 | 67:27 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 72785 | 67:29 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 72833 | 68:7 | `سٮٮله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `سٮٮلهه` hisham,ishaq | **سَبِيلِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **سَبِيلِهِه** hisham,ishaq |
| 73077 | 68:49 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَّبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَّبِّهِه** hisham,ishaq  ·  **رَّبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 73209 | 69:19 | `ٮٮمٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮمٮٮهه` hisham,ishaq | **بِيَمِينِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِيَمِينِهِه** hisham,ishaq |
| 73240 | 69:25 | `ٮسماله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮسمالهه` hisham,ishaq | **بِشِمَالِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِشِمَالِهِه** hisham,ishaq |
| 73413 | 70:12 | `وصحٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وصحٮٮهه` hisham,ishaq | **وَصَٰحِبَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَصَٰحِبَتِهِه** hisham,ishaq |
| 73583 | 71:1 | `ڡومه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ڡومهه` hisham,ishaq | **قَوۡمِهِۦٓ** hafs,shubah,duri  ·  **قَوۡمِهِۦ** bazzi,susi  ·  **قَوْمِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **قَوْمِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **قَوْمِهِهٓ** hisham,ishaq |
| 73822 | 72:2 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 73932 | 72:13 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 73935 | 72:13 | `ٮرٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮرٮهه` hisham,ishaq | **بِرَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **بِرَبِّهِه** hisham,ishaq  ·  **بِرَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 73970 | 72:17 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri  ·  **رَّبِّهِۦ** susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 73992 | 72:20 | `ڡل` hafs,shubah,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  `ڡال` bazzi,qalun,warsh,duri,susi,ruways,rawh | **قُلۡ** hafs,shubah  ·  **قَالَ** bazzi,qalun,warsh,duri,susi,ruways,rawh  ·  **قَٰلَ** hisham,abu-al-harith,ishaq  ·  **قُلْ** khalaf,khallad,ibn-wardan,ibn-jammaz |
| 73998 | 72:20 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 74018 | 72:22 | `دوٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `دوٮهه` hisham,ishaq | **دُونِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **دُونِهِه** hisham,ishaq |
| 74024 | 72:23 | `ورسلٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ورسلٮهه` hisham,ishaq | **وَرِسَٰلَٰتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَرِسَٰلَٰتِهِه** hisham,ishaq |
| 74063 | 72:26 | `عٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `عٮٮهه` hisham,ishaq | **غَيۡبِهِۦٓ** hafs,shubah,duri  ·  **غَيۡبِهِۦ** bazzi,susi  ·  **غَيْبِهِۦ** qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **غَيْبِهِۦٓ** warsh,khalaf,khallad,abu-al-harith  ·  **غَيْبِهِهٓ** hisham,ishaq |
| 74076 | 72:27 | `حلڡه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حلڡهه` hisham,ishaq | **خَلۡفِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **خَلْفِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **خَلْفِهِه** hisham,ishaq |
| 74118 | 73:6 | `وطا` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `وطاا` hisham | **وَطۡـࣰٔا** hafs,shubah,bazzi  ·  **وَطْـٔاࣰ** qalun,warsh  ·  **وِطَآءٗ** duri  ·  **وِطَآءࣰ** susi  ·  **وِطَااءࣰ** hisham  ·  **وَطࣰْٔا** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 74199 | 73:18 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 74204 | 73:19 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 74210 | 73:19 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 74445 | 74:33 | `اد` hafs,qalun,warsh,khalaf,khallad,ruways,rawh,ishaq  ·  `ادا` shubah,bazzi,duri,susi,hisham,abu-al-harith,ibn-wardan,ibn-jammaz | **إِذۡ** hafs  ·  **إِذَا** shubah,bazzi,duri,susi,hisham,abu-al-harith,ibn-wardan,ibn-jammaz  ·  **إِذْ** qalun,khalaf,khallad,ruways,rawh,ishaq  ·  **إِذَ** warsh |
| 74446 | 74:33 | `ادٮر` hafs,qalun,warsh,khalaf,khallad,ruways,rawh,ishaq  ·  `دٮر` shubah,bazzi,duri,susi,hisham,abu-al-harith,ibn-wardan,ibn-jammaz | **أَدۡبَرَ** hafs  ·  **دَبَرَ** shubah,bazzi,duri,susi,hisham,abu-al-harith,ibn-wardan,ibn-jammaz  ·  **أَدْبَرَ** qalun,khalaf,khallad,ruways,rawh,ishaq  ·  **ࡰدْبَرَ** warsh |
| 74602 | 75:14 | `ٮڡسه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮڡسهه` hisham,ishaq | **نَفۡسِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **نَفْسِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نَفْسِهِه** hisham,ishaq |
| 74609 | 75:16 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 74612 | 75:16 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِهٓ** hisham,ishaq |
| 74672 | 75:33 | `اهله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اهلهه` hisham,ishaq | **أَهۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَهْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أَهْلِهِه** hisham,ishaq |
| 74768 | 76:8 | `حٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `حٮهه` hisham,ishaq | **حُبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **حُبِّهِه** hisham,ishaq  ·  **حُبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 74923 | 76:29 | `هده` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `هدهه` hisham,ishaq | **هَٰذِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **هَٰذِهِه** hisham,ishaq |
| 74929 | 76:29 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 74946 | 76:31 | `رحمٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحمٮهه` hisham,ishaq | **رَحۡمَتِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **رَحْمَتِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَحْمَتِهِه** hisham,ishaq |
| 75043 | 77:29 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 75177 | 78:15 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 75289 | 78:39 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 75334 | 79:11 | `ٮحره` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `ٮره` khallad | **نَّخِرَةࣰ** hafs,bazzi,qalun,warsh,susi  ·  **نَّٰخِرَةࣰ** shubah  ·  **نَّخِرَةٗ** duri  ·  **نَّخِرَةࣰ** hisham,ibn-wardan,ibn-jammaz,rawh  ·  **نَّٰخِرَةࣰ** khalaf,abu-al-harith,ruways,ishaq  ·  **نَِّٰٰرَةࣰ** khallad |
| 75450 | 79:40 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 75562 | 80:24 | `طعامه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `طعامهه` hisham,ishaq | **طَعَامِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **طَعَامِهِۦ** bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **طَعَامِهِهٓ** hisham,ishaq |
| 75593 | 80:35 | `وامه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وامهه` hisham,ishaq | **وَأُمِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **وَأُمِّهِه** hisham,ishaq  ·  **وَأُمِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 75595 | 80:36 | `وصحٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `وصحٮٮهه` hisham,ishaq | **وَصَٰحِبَتِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **وَصَٰحِبَتِهِه** hisham,ishaq |
| 75848 | 83:12 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦٓ** hafs,shubah,warsh,duri,khalaf,khallad,abu-al-harith  ·  **بِهِۦ** bazzi,qalun,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِّهِۦ** susi  ·  **بِهِهٓ** hisham,ishaq |
| 75883 | 83:17 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 75999 | 84:7 | `ٮٮمٮٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮٮمٮٮهه` hisham,ishaq | **بِيَمِينِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِيَمِينِهِه** hisham,ishaq |
| 76006 | 84:9 | `اهله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اهلهه` hisham,ishaq | **أَهۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَهْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أَهْلِهِه** hisham,ishaq |
| 76013 | 84:10 | `طهره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `طهرهه` hisham,ishaq | **ظَهۡرِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **ظَهْرِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **ظَهْرِهِه** hisham,ishaq |
| 76022 | 84:13 | `اهله` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اهلهه` hisham,ishaq | **أَهۡلِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **أَهْلِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **أَهْلِهِه** hisham,ishaq |
| 76033 | 84:15 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 76216 | 86:8 | `رحعه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رحعهه` hisham,ishaq | **رَجۡعِهِۦ** hafs,shubah,bazzi,duri,susi  ·  **رَجْعِهِۦ** qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **رَجْعِهِه** hisham,ishaq |
| 76303 | 87:15 | `رٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `رٮهه` hisham,ishaq | **رَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **رَبِّهِه** hisham,ishaq  ·  **رَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |
| 76514 | 89:23 | `وحاى` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `وحى` qalun,warsh,ibn-wardan,ibn-jammaz | **وَجِاْيٓءَ** hafs,shubah,bazzi,duri,susi,khallad,rawh,ishaq  ·  **وَجِےٓءَ** qalun,warsh  ·  **وَجاْيٓءَ** hisham,abu-al-harith,ruways  ·  **وَّجِاْيٓءَ** khalaf  ·  **وَجِيٓءَ** ibn-wardan,ibn-jammaz |
| 76598 | 90:14 | `اطعم` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `اطعام` qalun,warsh,ibn-wardan,ibn-jammaz | **إِطۡعَٰمࣱ** hafs,shubah  ·  **أَطۡعَمَ** bazzi,duri,susi  ·  **إِطْعَامࣱ** qalun,ibn-wardan,ibn-jammaz  ·  **ࡴطْعَامࣱ** warsh  ·  **إِطْعَٰمࣱ** hisham,khalaf,khallad,ruways,rawh,ishaq  ·  **أَطْعَمَ** abu-al-harith |
| 77096 | 100:4 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 77099 | 100:5 | `ٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮهه` hisham,ishaq | **بِهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **بِهِه** hisham,ishaq |
| 77103 | 100:6 | `لرٮه` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `لرٮهه` hisham,ishaq | **لِرَبِّهِۦ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **لِرَبِّهِه** hisham,ishaq  ·  **لِرَبِّهِۦ** khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh |

#### One letter for another

21 of the 1,188, where a letter is not added but exchanged — `ولا`/`ڡلا` (وَلَا against فَلَا, 91:15), `كلمٮ`/`كلمه` (the open against the tied tāʾ, 7:137).

| word id | sūrah:āyah | rasm on each side | as printed |
|---|---|---|---|
| 18564 | 6:137 | `سركاوهم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `سركاٮهم` hisham | **شُرَكَآؤُهُمۡ** hafs,shubah,duri,susi  ·  **شُرَكَآؤُهُمُۥ** bazzi  ·  **شُرَكَآؤُهُمْ** qalun,warsh,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **شُرَكَآئِهِمْ** hisham  ·  **شُرَكَآؤُهُمۥُ** ibn-wardan,ibn-jammaz |
| 21271 | 7:137 | `كلمٮ` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `كلمه` qalun,warsh,ibn-wardan,ibn-jammaz | **كَلِمَتُ** hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **كَلِمَةُ** qalun,warsh,ibn-wardan,ibn-jammaz |
| 21331 | 7:141 | `اٮحٮٮكم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `اٮحاكم` hisham | **أَنجَيۡنَٰكُم** hafs,shubah,duri,susi  ·  **أَنجَيۡنَٰكُمُۥ** bazzi  ·  **أَنجَيْنَٰكُم** qalun,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **ࡰنجَيْنَٰكُم** warsh  ·  **أَنجَاكُم** hisham  ·  **أَنجَيْنَٰكُمۥُ** ibn-wardan,ibn-jammaz |
| 36089 | 17:7 | `لٮسوا` hafs,shubah,bazzi,qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  `لٮس‍وا` duri,susi  ·  `لٮسسوا` ibn-wardan,ibn-jammaz,ruways,rawh | **لِيَسُـُٔواْ** hafs,bazzi,qalun,warsh  ·  **لِيَسُوٓأَ** shubah,hisham,khalaf,khallad,ishaq  ·  **لِيَسُ‍ُٔواْ** duri,susi  ·  **لِنَسُوٓأَ** abu-al-harith  ·  **لِيَسُسُٓٔواْ** ibn-wardan,ibn-jammaz,ruways,rawh |
| 44765 | 23:101 | `ڡلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  `ڡلٮل` ibn-wardan,ibn-jammaz,ruways,rawh | **فَلَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **فَلَا** bazzi,qalun,susi  ·  **فَليل** ibn-wardan,ibn-jammaz,ruways,rawh |
| 48382 | 26:217 | `وٮوكل` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ڡٮوكل` qalun,warsh,hisham,ibn-wardan,ibn-jammaz | **وَتَوَكَّلۡ** hafs,shubah,bazzi,duri,susi  ·  **فَتَوَكَّلْ** qalun,warsh  ·  **فَتَوَكَّلْ** hisham,ibn-wardan,ibn-jammaz  ·  **وَتَوَكَّلْ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 54945 | 33:67 | `السٮٮلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `السٮٮلٮل` ibn-wardan,ibn-jammaz | **ٱلسَّبِيلَا۠** hafs,bazzi  ·  **ٱلسَّبِيلَا** shubah  ·  **ࡰ۬لسَّبِيلَا** qalun,warsh  ·  **اَ۬لسَّبِيلَاْ** duri  ·  **ࡱ۬لسَّبِيلَاْ** susi  ·  **ٱلسَّبِيلَا** hisham  ·  **ٱلسَّبِيلَاْ** khalaf  ·  **ٱلسَّبِيلا۠** khallad,ishaq  ·  **ٱلسَّبِيلَا۠** abu-al-harith,ruways,rawh  ·  **ٱلسَّبِيليل** ibn-wardan,ibn-jammaz |
| 60455 | 40:21 | `مٮهم` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `مٮكم` hisham | **مِنۡهُمۡ** hafs,shubah,duri,susi  ·  **مِنۡهُمُۥ** bazzi  ·  **مِنْهُمْ** qalun,warsh,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **مِنكُمْ** hisham  ·  **مِنْهُمۥُ** ibn-wardan,ibn-jammaz |
| 68584 | 55:12 | `دو` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `دا` hisham | **ذُو** hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **ذَا** hisham |
| 68795 | 55:54 | `وحٮى` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `وحٮا` qalun,warsh,ibn-wardan,ibn-jammaz | **وَجَنَى** hafs,shubah,bazzi,duri,susi,hisham,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **وَجَنَا** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **وَّجَنَى** khalaf |
| 68896 | 55:78 | `دى` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  `دو` hisham | **ذِي** hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **ذِے** qalun,warsh  ·  **ذُو** hisham |
| 69185 | 56:75 | `ڡلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  `ڡلٮل` ibn-wardan,ibn-jammaz,ruways,rawh | **فَلَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **فَلَا** bazzi,qalun,susi  ·  **فَليل** ibn-wardan,ibn-jammaz,ruways,rawh |
| 71234 | 61:8 | `ٮوره` hafs,shubah,bazzi,qalun,warsh,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `ٮوردهد` hisham  ·  `ٮورهه` ishaq | **نُورِهِۦ** hafs,bazzi,khalaf,khallad,abu-al-harith  ·  **نُّورَهُۥ** shubah,qalun,warsh,duri,susi  ·  **نُّوردهدۥ** hisham  ·  **نُّورَهُۥ** ibn-wardan,ibn-jammaz,ruways,rawh  ·  **نُورِهِه** ishaq |
| 73297 | 69:38 | `ڡلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  `ڡلٮل` ibn-wardan,ibn-jammaz,ruways,rawh | **فَلَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **فَلَا** bazzi,qalun,susi  ·  **فَليل** ibn-wardan,ibn-jammaz,ruways,rawh |
| 73538 | 70:40 | `ڡلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  `ڡلٮل` ibn-wardan,ibn-jammaz,ruways,rawh | **فَلَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **فَلَا** bazzi,qalun,susi  ·  **فَليل** ibn-wardan,ibn-jammaz,ruways,rawh |
| 73956 | 72:16 | `والو` hafs,shubah,bazzi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `واں` qalun,warsh,duri,susi  ·  `واٮلو` ibn-wardan,ibn-jammaz | **وَأَلَّوِ** hafs,shubah,bazzi  ·  **وَأَن** qalun,warsh,duri,susi  ·  **وَأَلَّوِ** hisham,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **وَّأَلَّوِ** khalaf  ·  **وَأَنلَّوِ** ibn-wardan,ibn-jammaz |
| 75661 | 81:15 | `ڡلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  `ڡلٮل` ibn-wardan,ibn-jammaz,ruways,rawh | **فَلَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **فَلَا** bazzi,qalun,susi  ·  **فَليل** ibn-wardan,ibn-jammaz,ruways,rawh |
| 75696 | 81:24 | `ٮصٮٮں` hafs,shubah,qalun,warsh,hisham,khalaf,khallad,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  `ٮصطٮٮں` bazzi,duri,susi  ·  `ٮطٮٮں` abu-al-harith,ruways | **بِضَنِينࣲ** hafs,shubah,qalun,warsh,hisham,khalaf,khallad,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **بِضظَنِينࣲ** bazzi  ·  **بِضظَنِينٖ** duri  ·  **بِّضظَنِينࣲ** susi  ·  **بِظنِينࣲ** abu-al-harith,ruways |
| 76035 | 84:16 | `ڡلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  `ڡلٮل` ibn-wardan,ibn-jammaz,ruways,rawh | **فَلَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **فَلَا** bazzi,qalun,susi  ·  **فَليَل** ibn-wardan,ibn-jammaz  ·  **فَليل** ruways,rawh |
| 76682 | 91:15 | `ولا` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ڡلا` qalun,warsh,hisham,ibn-wardan,ibn-jammaz | **وَلَا** hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **فَلَا** qalun,warsh,hisham,ibn-wardan,ibn-jammaz |
| 77265 | 106:2 | `الڡهم` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  `اٮلڡهم` qalun,warsh  ·  `اهلڡهم` hisham,ishaq | **إِۦلَٰفِهِمۡ** hafs,shubah,duri,susi  ·  **إِۦلَٰفِهِمُۥ** bazzi  ·  **إِيلَٰفِهِمْ** qalun  ·  **ࡴيلَٰفِهِمْ** warsh  ·  **إِهلَٰفِهِمْ** hisham,ishaq  ·  **إِۦلَٰفِهِمْ** khalaf,khallad,abu-al-harith,ruways,rawh  ·  **إِلَٰفِهِمۥُ** ibn-wardan,ibn-jammaz |

### The ā on the line or above it

197 words whose skeletons agree once every ā is spelled out, and differ only because one hand wrote that ā on the line and the other wrote it above: the Warsh/Qālūn set prints `هَارُوتَ` and `مُبَٰرَك` where the Kūfī set prints `هَٰرُوتَ` and `مُبَارَك`.

They are not counted as the codices disagreeing, and the reason is in the data rather than in a judgement about it. **All 197 split the riwāyāt 6 different ways.** The 1,188 real letter differences split them 51 different ways. Ḥadhf and ithbāt al-alif do vary between the codices of the amṣār, but they do not put Makkah with Madinah 197 times out of 197 and never once apart; a publisher's house style does. Bazzī goes its own way 6 times among the 1,188 and not once among these.

The distinction is still kept in `rasm`, because inside any one muṣḥaf it is that muṣḥaf's own ḥadhf, carried consistently: Ḥafṣ writes قال plene 412 times and defective 4, سبحان defective 12 and plene once, and 173 of these 197 words show the identical split at *every* occurrence of the word in the corpus. What the sources cannot answer is which of the two hands is the codex's. A sample:

| word id | sūrah:āyah | rasm on each side | as printed |
|---|---|---|---|
| 425 | 2:28 | `ڡاحٮكم` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ڡاحٮاكم` qalun,warsh,ibn-wardan,ibn-jammaz | **فَأَحۡيَٰكُمۡ** hafs,shubah,duri,susi  ·  **فَأَحۡيَٰكُمُۥ** bazzi  ·  **فَأَحْيَاكُمْ** qalun  ·  **فَأَحْيٜاكُمْ** warsh  ·  **فَأَحْيَٰكُمْ** hisham,khalaf,khallad,ruways,rawh,ishaq  ·  **فَأَحْيٰ۪كُمْ** abu-al-harith  ·  **فَأَحْيَاكُمۥُ** ibn-wardan,ibn-jammaz |
| 618 | 2:40 | `اسرٮل` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh  ·  `اسراٮل` qalun,warsh,hisham,ibn-wardan,ibn-jammaz,ishaq | **إِسۡرَٰٓءِيلَ** hafs,shubah,bazzi,duri,susi  ·  **إِسْرَآءِيلَ** qalun,warsh  ·  **إِسْرَاءِيلَ** hisham,ishaq  ·  **إِسْرَٰٓءِيلَ** khalaf,khallad,abu-al-harith,ruways,rawh  ·  **إِسْرَآءيلَ** ibn-wardan,ibn-jammaz |
| 690 | 2:47 | `اسرٮل` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh  ·  `اسراٮل` qalun,warsh,hisham,ibn-wardan,ibn-jammaz,ishaq | **إِسۡرَٰٓءِيلَ** hafs,shubah,bazzi,duri,susi  ·  **إِسْرَآءِيلَ** qalun,warsh  ·  **إِسْرَاءِيلَ** hisham,ishaq  ·  **إِسْرَٰٓءِيلَ** khalaf,khallad,abu-al-harith,ruways,rawh  ·  **إِسْرَآءيلَ** ibn-wardan,ibn-jammaz |
| 823 | 2:57 | `العمام` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `العمم` qalun,warsh,ibn-wardan,ibn-jammaz | **ٱلۡغَمَامَ** hafs,shubah,bazzi  ·  **ࡲ۬لْغَمَٰمَ** qalun,warsh  ·  **اُ۬لۡغَمَامَ** duri  ·  **ࡲ۬لۡغَمَامَ** susi  ·  **ٱلْغَمَامَ** hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **ٱلْغَمَٰمَ** ibn-wardan,ibn-jammaz |
| 1333 | 2:83 | `اسرٮل` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh  ·  `اسراٮل` qalun,warsh,hisham,ibn-wardan,ibn-jammaz,ishaq | **إِسۡرَٰٓءِيلَ** hafs,shubah,bazzi,duri  ·  **إِسْرَآءِيلَ** qalun,warsh  ·  **إِسۡرَٰٓءِيل** susi  ·  **إِسْرَاءِيلَ** hisham,ishaq  ·  **إِسْرَٰٓءِيلَ** khalaf,khallad,abu-al-harith,ruways,rawh  ·  **إِسْرَآءيلَ** ibn-wardan,ibn-jammaz |
| 1339 | 2:83 | `احساٮا` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `احسٮا` qalun,warsh,ibn-wardan,ibn-jammaz | **إِحۡسَانࣰا** hafs,shubah,bazzi,susi  ·  **إِحْسَٰناࣰ** qalun,warsh  ·  **إِحۡسَانٗا** duri  ·  **إِحْسَانࣰا** hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **إِحْسَٰنࣰا** ibn-wardan,ibn-jammaz |
| 1738 | 2:102 | `هروٮ` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `هاروٮ` qalun,warsh,ibn-wardan,ibn-jammaz | **هَٰرُوتَ** hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **هَارُوتَ** qalun,warsh,ibn-wardan,ibn-jammaz |
| 1739 | 2:102 | `ومروٮ` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `وماروٮ` qalun,warsh,ibn-wardan,ibn-jammaz | **وَمَٰرُوتَ** hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **وَمَارُوتَ** qalun,warsh,ibn-wardan,ibn-jammaz |
| 1741 | 2:102 | `ٮعلماں` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `ٮعلمں` qalun,warsh,ibn-wardan,ibn-jammaz | **يُعَلِّمَانِ** hafs,shubah,bazzi,duri,susi  ·  **يُعَلِّمَٰنِ** qalun,warsh  ·  **يُعَلِّمَانِ** hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **يُعَلِّمَٰنِ** ibn-wardan,ibn-jammaz |
| 2158 | 2:122 | `اسرٮل` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh  ·  `اسراٮل` qalun,warsh,hisham,ibn-wardan,ibn-jammaz,ishaq | **إِسۡرَٰٓءِيلَ** hafs,shubah,bazzi,duri,susi  ·  **إِسْرَآءِيلَ** qalun,warsh  ·  **إِسْرَاءِيلَ** hisham,ishaq  ·  **إِسْرَٰٓءِيلَ** khalaf,khallad,abu-al-harith,ruways,rawh  ·  **إِسْرَآءيلَ** ibn-wardan,ibn-jammaz |
| 2824 | 2:158 | `سعاٮر` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `سعٮر` qalun,warsh,ibn-wardan,ibn-jammaz | **شَعَآئِرِ** hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **شَعَٰٓئِرِ** qalun,warsh,ibn-wardan,ibn-jammaz |
| 2991 | 2:166 | `الاسٮاٮ` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `الاسٮٮ` qalun,warsh,ibn-wardan,ibn-jammaz | **ٱلۡأَسۡبَابُ** hafs,shubah,bazzi  ·  **ࡲ۬لْأَسْبَٰبُ** qalun  ·  **ࡲ۬لَاسْبَٰبُ** warsh  ·  **اِ۬لۡأَسۡبَابُ** duri  ·  **ࡵ۬لۡأَسۡبَابُ** susi  ·  **ٱلْأَسْبَابُ** hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **ٱلْأَسْبَٰبُ** ibn-wardan,ibn-jammaz |
| 3929 | 2:210 | `العمام` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `العمم` qalun,warsh,ibn-wardan,ibn-jammaz | **ٱلۡغَمَامِ** hafs,shubah,bazzi  ·  **ࡰ۬لْغَمَٰمِ** qalun,warsh  ·  **اَ۬لۡغَمَامِ** duri  ·  **ࡱ۬لۡغَمَامِ** susi  ·  **ٱلْغَمَامِ** hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **ٱلْغَمَٰمِ** ibn-wardan,ibn-jammaz |
| 3939 | 2:211 | `اسرٮل` hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh  ·  `اسراٮل` qalun,warsh,hisham,ibn-wardan,ibn-jammaz,ishaq | **إِسۡرَٰٓءِيلَ** hafs,shubah,bazzi,duri,susi  ·  **إِسْرَآءِيلَ** qalun,warsh  ·  **إِسْرَاءِيلَ** hisham,ishaq  ·  **إِسْرَٰٓءِيلَ** khalaf,khallad,abu-al-harith,ruways,rawh  ·  **إِسْرَآءيلَ** ibn-wardan,ibn-jammaz |
| 4209 | 2:220 | `اصلاح` hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  `اصلح` qalun,warsh,ibn-wardan,ibn-jammaz | **إِصۡلَاحࣱ** hafs,shubah,bazzi,susi  ·  **إِصْلَٰحࣱ** qalun,ibn-wardan,ibn-jammaz  ·  **ࡴصْلَٰحࣱ** warsh  ·  **إِصۡلَاحٞ** duri  ·  **إِصْلَاحࣱ** hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |

### Pointing — one rasm, two qiraahs

574 words share a rasm but are pointed differently. These are real differences in qiraah, not in the codex: an undotted skeleton carries them all. A sample:

| word id | sūrah:āyah | shared rasm | pointed as |
|---|---|---|---|
| 11 | 1:4 | `ملك` | **مالك** hafs,shubah,abu-al-harith,ruways,rawh,ishaq  ·  **ملك** bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,ibn-wardan,ibn-jammaz |
| 105 | 2:9 | `ٮحدعوں` | **يخدعون** hafs,shubah,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **يخادعون** bazzi,qalun,warsh,duri,susi |
| 560 | 2:36 | `ڡارلهما` | **فازلهما** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **فازالهما** khalaf,khallad |
| 709 | 2:48 | `ٮڡٮل` | **يقبل** hafs,shubah,qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  **تقبل** bazzi,duri,susi,ruways,rawh |
| 748 | 2:51 | `وعدٮا` | **واعدنا** hafs,shubah,bazzi,qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **وعدنا** duri,susi,ibn-wardan,ibn-jammaz,ruways,rawh |
| 854 | 2:58 | `ٮعڡر` | **نغفر** hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **يغفر** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **تغفر** hisham |
| 1142 | 2:72 | `ڡادرٮم` | **فاداراتم** hafs,shubah,bazzi,qalun,duri,susi  ·  **فادارتم** warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 1196 | 2:74 | `ٮعملوں` | **تعملون** hafs,shubah,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **يعملون** bazzi |
| 1312 | 2:81 | `حطٮٮه` | **خطيته** hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **خطياته** qalun,warsh,ibn-wardan,ibn-jammaz |
| 1335 | 2:83 | `ٮعٮدوں` | **تعبدون** hafs,shubah,qalun,warsh,duri,susi,hisham,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **يعبدون** bazzi,khalaf,khallad,abu-al-harith |
| 1389 | 2:85 | `اسرى` | **اساريا** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **اسريا** khalaf,khallad |
| 1390 | 2:85 | `ٮڡدوهم` | **تفادوهم** hafs,shubah,qalun,warsh,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh  ·  **تفدوهم** bazzi,duri,susi,hisham,khalaf,khallad,ishaq |
| 1421 | 2:85 | `ٮعملوں` | **تعملون** hafs,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz  ·  **يعملون** shubah,bazzi,qalun,warsh,ruways,rawh,ishaq |
| 1644 | 2:96 | `ٮعملوں` | **يعملون** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  **تعملون** ruways,rawh |
| 1670 | 2:98 | `ومٮكٮل` | **وميكيال** hafs,duri,susi,ruways,rawh  ·  **وميكايل** shubah,bazzi,qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz  ·  **وميكيل** hisham,ishaq |

### Boundaries — where the space falls

A boundary disagreement is never about one word; it is about the space between two. Each event below shows the whole run, exactly as each riwāyah prints it. The last column is the one that matters: **agree** means every riwāyah reads the run identically once it is re-segmented, so the flag is a *source* that lost a space, not a muṣḥaf that really prints the words joined.

**2:12** — word ids 133, 134 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | أَلَآ إِنَّهُمۡ |
| `bazzi` | أَلَا إِنَّهُمُۥ |
| `qalun` | أَلَا إِنَّهُمْ |
| `warsh` | أَلَآ إِنَّهُمْ |
| `susi` | أَلَا إِنَّهُمۡ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | أَلَآ إِنَّهُمْ |
| `ibn-wardan,ibn-jammaz` | أَلَا إِنَّهُمۥُ |
| `ruways,rawh` | أَلَا إِنَّهُمْ |

**2:13** — word ids 152, 153 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah` | أَلَآ إِنَّهُمۡ |
| `bazzi` | ࡶَلَا إِنَّهُمُۥ |
| `qalun` | ࡶَلَا إِنَّهُمْ |
| `warsh` | ࡶَلَآ إِنَّهُمْ |
| `duri` | اَ۬لَآ إِنَّهُمۡ |
| `susi` | ࡶَلَا إِنَّهُمۡ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | أَلَآ إِنَّهُمْ |
| `ibn-wardan,ibn-jammaz` | ٱَلَا إِنَّهُمۥُ |
| `ruways` | ٱَلَا إِنَّهُمْ |
| `rawh` | أَلَا إِنَّهُمْ |

**2:102** — word ids 1745, 1746 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | يَقُولَآ إِنَّمَا |
| `bazzi,qalun,susi` | يَقُولَا إِنَّمَا |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | يَقُولَآ إِنَّمَا |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | يَقُولَا إِنَّمَا |

**2:114** — word ids 2031, 2032 · joined in `rawh` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri,susi` | لَهُمۡ فِي |
| `bazzi` | لَهُمُۥ فِي |
| `qalun,warsh` | لَهُمْ فِے |
| `hisham,khalaf,khallad,abu-al-harith,ruways,ishaq` | لَهُمْ فِي |
| `ibn-wardan,ibn-jammaz` | لَهُمۥُ فِي |
| `rawh` | لَهُم فِْي |

**2:181** — word ids 3289, 3290 · joined in `abu-al-harith`, `hisham`, `ibn-jammaz`, `ibn-wardan`, `ishaq`, `khalaf`, `khallad`, `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,duri,susi` | بَعۡدَ مَا |
| `qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq` | بَعْدَ مَا |

**2:214** — word ids 4051, 4052 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | أَلَآ إِنَّ |
| `bazzi,qalun,susi` | أَلَا إِنَّ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | أَلَآ إِنَّ |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | أَلَا إِنَّ |

**2:224** — word ids 4318, 4319 · joined in `khalaf` · **the riwāyāt differ** (a real difference)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,duri,susi` | وَتُصۡلِحُواْ |
| `qalun,warsh,hisham,khallad,ibn-wardan,ibn-jammaz,ruways,rawh` | وَتُصْلِحُواْ |
| `khalaf,abu-al-harith,ishaq` | وَ تُصْلِحُواْ |

**2:255** — word ids 5176, 5177, 5178 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah` | ٱللَّهُ لَآ إِلَٰهَ |
| `bazzi` | ٱللَّهُ لَا إِلَٰهَ |
| `qalun` | ࡰ۬للَّهُ لَا إِلَٰهَ |
| `warsh` | ࡰ۬للَّهُ لَآ إِلَٰهَ |
| `duri` | اَ۬للَّهُ لَآ إِلَٰهَ |
| `susi` | ࡱ۬للَّهُ لَا إِلَٰهَ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | ٱللَّهُ لَآ إِلَٰهَ |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | ٱللَّهُ لَا إِلَٰهَ |

**2:256** — word ids 5226, 5227 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | لَآ إِكۡرَاهَ |
| `bazzi,susi` | لَا إِكۡرَاهَ |
| `qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | لَا إِكْرَاهَ |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | لَآ إِكْرَاهَ |

**2:262** — word ids 5459, 5460 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,hisham,khallad,abu-al-harith,ishaq` | وَلَآ أَذࣰى |
| `bazzi,susi,ibn-wardan,ibn-jammaz` | وَلَا أَذࣰى |
| `qalun` | وَلَا أَذىࣰ |
| `warsh` | وَلَآ أَذىࣰ |
| `duri` | وَلَآ أَذٗى |
| `khalaf` | وَّلَآ أَذࣰى |
| `ruways,rawh` | وَلَا أَذࣰي |

**3:2** — word ids 6149, 6150, 6151 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah` | ٱللَّهُ لَآ إِلَٰهَ |
| `bazzi` | ٱللَّهُ لَا إِلَٰهَ |
| `qalun` | ࡰ۬للَّهُ لَا إِلَٰهَ |
| `warsh` | ࡰ۬للَّهُ لَآ إِلَٰهَ |
| `duri` | اَ۬للَّهُ لَآ إِلَٰهَ |
| `susi` | ࡱ۬للَّهُ لَا إِلَٰهَ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | ٱللَّهُ لَآ إِلَٰهَ |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | ٱللَّهُ لَا إِلَٰهَ |

**3:6** — word ids 6202, 6203, 6204 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq` | يَشَآءُ لَآ إِلَٰهَ |
| `bazzi,qalun,susi,ibn-wardan,ibn-jammaz` | يَشَآءُ لَا إِلَٰهَ |
| `ruways,rawh` | يَشَآءُۚ لَا إِلَٰهَ |

**3:10** — word ids 6290, 6291 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | وَلَآ أَوۡلَٰدُهُم |
| `bazzi` | وَلَا أَوۡلَٰدُهُمُۥ |
| `qalun,ruways,rawh` | وَلَا أَوْلَٰدُهُم |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ أَوْلَٰدُهُم |
| `susi` | وَلَا أَوۡلَٰدُهُم |
| `ibn-wardan,ibn-jammaz` | وَلَا أَوْلَٰدُهُمۥُ |

**3:18** — word ids 6418, 6419, 6420 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | أَنَّهُۥ لَآ إِلَٰهَ |
| `bazzi,qalun,susi` | أَنَّهُۥ لَا إِلَٰهَ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | أَنَّهُۥ لَآ إِلَٰهَ |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | أَنَّهُۥ لَا إِلَٰهَ |

**3:18** — word ids 6427, 6428, 6429 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah` | بِٱلۡقِسۡطِ لَآ إِلَٰهَ |
| `bazzi` | بِٱلۡقِسۡطِ لَا إِلَٰهَ |
| `qalun` | بِالْقِسْطِ لَا إِلَٰهَ |
| `warsh` | بِالْقِسْطِ لَآ إِلَٰهَ |
| `duri` | بِالۡقِسۡطِ لَآ إِلَٰهَ |
| `susi` | بِالۡقِسۡطِ لَا إِلَٰهَ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | بِٱلْقِسْطِ لَآ إِلَٰهَ |
| `ibn-wardan,ibn-jammaz` | بِٱلْقِسْطِ لَا إِلَٰهَ |
| `ruways,rawh` | بِٱلْقِسْطِۚ لَا إِلَٰهَ |

**3:116** — word ids 8105, 8106 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | وَلَآ أَوۡلَٰدُهُم |
| `bazzi` | وَلَا أَوۡلَٰدُهُمُۥ |
| `qalun,ruways,rawh` | وَلَا أَوْلَٰدُهُم |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ أَوْلَٰدُهُم |
| `susi` | وَلَا أَوۡلَٰدُهُم |
| `ibn-wardan,ibn-jammaz` | ولَا أَوْلَٰدُهُمۥُ |

**3:183** — word ids 9312, 9313 · joined in `abu-al-harith` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah` | قَدۡ جَآءَكُمۡ |
| `bazzi` | قَدۡ جَآءَكُمُۥ |
| `qalun,warsh,ruways,rawh` | قَدْ جَآءَكُمْ |
| `duri,susi` | قَد جَّآءَكُمۡ |
| `hisham,abu-al-harith` | قَد جَّآءَكُمْ |
| `khalaf,khallad,ishaq` | قَد جّ۪آءَكُمْ |
| `ibn-wardan,ibn-jammaz` | قَدْ جَآءَكُمۥُ |

**3:188** — word ids 9405, 9406 · joined in `hisham` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah` | لَا تَحۡسَبَنَّ |
| `bazzi,duri,susi` | لَا يَحۡسِبَنَّ |
| `qalun,warsh` | لَا يَحْسِبَنَّ |
| `hisham,ibn-wardan,ibn-jammaz` | لَا يَحْسَبَنَّ |
| `khalaf,khallad` | لَا تَحْسَبَنَّ |
| `abu-al-harith,ruways,rawh,ishaq` | لَا تَحْسِبَنَّ |

**4:77** — word ids 11316, 11317 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | لَوۡلَآ أَخَّرۡتَنَآ |
| `bazzi` | لَوۡلَا أَخَّرۡتَنَا |
| `qalun` | لَوْلَا أَخَّرْتَنَا |
| `warsh` | لَوْلَآ أَخَّرْتَنَآ |
| `susi` | لَّوۡلَا أَخَّرۡتَنَا |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | لَوْلَآ أَخَّرْتَنَآ |
| `ibn-wardan,ibn-jammaz` | لَولَا أَخَّرْتَنَا |
| `ruways,rawh` | لَوْلَا أَخَّرْتَنَا |

**4:87** — word ids 11524, 11525, 11526 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah` | ٱللَّهُ لَآ إِلَٰهَ |
| `bazzi` | ٱللَّهُ لَا إِلَٰهَ |
| `qalun` | ࡴ۬للَّهُ لَا إِلَٰهَ |
| `warsh` | ࡴ۬للَّهُ لَآ إِلَٰهَ |
| `duri` | اِ۬للَّهُ لَآ إِلَٰهَ |
| `susi` | ࡵ۬للَّهُ لَا إِلَٰهَ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | ٱللَّهُ لَآ إِلَٰهَ |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | ٱللَّهُ لَا إِلَٰهَ |

**4:91** — word ids 11635, 11636 · joined in `duri`, `qalun` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | مَا رُدُّوٓاْ |
| `bazzi,qalun,susi` | مَا رُدُّواْ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | مَا رُدُّوٓاْ |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | مَا رُدُّواْ |

**4:123** — word ids 12311, 12312 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | وَلَآ أَمَانِيِّ |
| `bazzi,qalun,susi` | وَلَا أَمَانِيِّ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ أَمَانِيِّ |
| `ibn-wardan,ibn-jammaz` | وَلَا أَمَانِي |
| `ruways,rawh` | وَلَا أَمَانِيِّ |

**4:143** — word ids 12739, 12740, 12741 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq` | ذَٰلِكَ لَآ إِلَىٰ |
| `bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh` | ذَٰلِكَ لَا إِلَىٰ |

**4:143** — word ids 12743, 12744 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ إِلَىٰ |
| `bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh` | وَلَا إِلَىٰ |

**4:174** — word ids 13302, 13303 · joined in `hisham` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah` | قَدۡ جَآءَكُم |
| `bazzi` | قَدۡ جَآءَكُمُۥ |
| `qalun,warsh,ruways,rawh` | قَدْ جَآءَكُم |
| `duri,susi` | قَد جَّآءَكُم |
| `hisham,abu-al-harith` | قَد جَّآءَكُم |
| `khalaf,ishaq` | قَد جّ۪آءَكُم |
| `khallad` | قَد جَّ۪آءَكُم |
| `ibn-wardan,ibn-jammaz` | قَدْ جَآءَكُمۥُ |

**5:2** — word ids 13413, 13414 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | وَلَآ ءَآمِّينَ |
| `bazzi,qalun,susi` | وَلَا ءَآمِّينَ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ ءَآمِّينَ |
| `ibn-wardan,ibn-jammaz` | وَلَا ءَآمِّينَ |
| `ruways,rawh` | وَلَاءَ آمِّينَ |

**5:116** — word ids 16096, 16097 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | وَلَآ أَعۡلَمُ |
| `bazzi` | وَلَا أَعۡلَمُ |
| `qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | وَلَا أَعْلَمُ |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ أَعْلَمُ |
| `susi` | وَلَا أَعۡلَم |

**6:8** — word ids 16291, 16292 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | لَوۡلَآ أُنزِلَ |
| `bazzi,susi` | لَوۡلَا أُنزِلَ |
| `qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | لَوْلَا أُنزِلَ |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | لَوْلَآ أُنزِلَ |

**6:43** — word ids 16845, 16846 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah` | فَلَوۡلَآ إِذۡ |
| `bazzi` | فَلَوۡلَا إِذۡ |
| `qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | فَلَوْلَا إِذْ |
| `warsh,khalaf,khallad,abu-al-harith,ishaq` | فَلَوْلَآ إِذْ |
| `duri` | فَلَوۡلَآ إِذ |
| `susi` | فَلَوۡلَا إِذ |
| `hisham` | فَلَوْلَآ إِذ |

**6:50** — word ids 16958, 16959 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ أَقُولُ |
| `bazzi,qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | وَلَا أَقُولُ |
| `susi` | وَلَا أَقُول |

**6:76** — word ids 17458, 17459, 17460 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | قَالَ لَآ أُحِبُّ |
| `bazzi,qalun` | قَالَ لَا أُحِبُّ |
| `susi` | قَال لَّا أُحِبُّ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | قَالَ لَآ أُحِبُّ |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | قَالَ لَا أُحِبُّ |

**6:80** — word ids 17517, 17518 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ أَخَافُ |
| `bazzi,qalun,susi,ibn-wardan,ibn-jammaz,ruways,rawh` | وَلَا أَخَافُ |

**6:91** — word ids 17710, 17711 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | وَلَآ ءَابَآؤُكُمۡ |
| `bazzi` | وَلَا ءَابَآؤُكُمُۥ |
| `qalun` | وَلَا ءَابَآؤُكُمْ |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ ءَابَآؤُكُمْ |
| `susi` | وَلَا ءَابَآؤُكُمۡ |
| `ibn-wardan,ibn-jammaz` | وَلَا ءَابَآؤُكُمۥُ |
| `ruways,rawh` | وَلَاءَ ابَآؤُكُمْ |

**6:102** — word ids 17956, 17957, 17958 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | رَبُّكُمۡ لَآ إِلَٰهَ |
| `bazzi` | رَبُّكُمُۥ لَا إِلَٰهَ |
| `qalun` | رَبُّكُمْ لَا إِلَٰهَ |
| `warsh` | رَبُّكُمْ لَآ إِلَٰهَ |
| `susi` | رَبُّكُمۡ لَا إِلَٰهَ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | رَبُّكُمْ لَآ إِلَٰهَ |
| `ibn-wardan,ibn-jammaz` | رَبُّكُمۥُ لَا إِلَٰهَ |
| `ruways,rawh` | رَبُّكُمْۖ لَا إِلَٰهَ |

**6:106** — word ids 18007, 18008, 18009 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | رَّبِّكَ لَآ إِلَٰهَ |
| `bazzi,qalun,susi` | رَّبِّكَ لَا إِلَٰهَ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | رَّبِّكَ لَآ إِلَٰهَ |
| `ibn-wardan,ibn-jammaz` | رَّبِّكَ لَا إِلَٰهَ |
| `ruways,rawh` | رَّبِّكَۖ لَا إِلَٰهَ |

**6:148** — word ids 18843, 18844 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ ءَابَآؤُنَا |
| `bazzi,qalun,susi,ibn-wardan,ibn-jammaz` | وَلَا ءَابَآؤُنَا |
| `ruways,rawh` | وَلَاءَ ابَآؤُنَا |

**7:43** — word ids 19888, 19889 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | لَوۡلَآ أَنۡ |
| `bazzi,susi` | لَوۡلَا أَنۡ |
| `qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | لَوْلَا أَنْ |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | لَوْلَآ أَنْ |

**7:49** — word ids 20000, 20001 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | وَلَآ أَنتُمۡ |
| `bazzi` | وَلَا أَنتُمُۥ |
| `qalun,ruways,rawh` | وَلَا أَنتُمْ |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ أَنتُمْ |
| `susi` | وَلَا أَنتُمۡ |
| `ibn-wardan,ibn-jammaz` | وَلَا أَنتُمۥُ |

**7:98** — word ids 20820, 20821 · joined in `ibn-wardan` · **the riwāyāt differ** (a real difference)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq` | أَوَأَمِنَ |
| `bazzi` | أَوۡأَمِنَ |
| `qalun,hisham` | أَوْأَمِنَ |
| `warsh` | أَوَࡰمِنَ |
| `ibn-wardan,ibn-jammaz` | أَوْ أَمِنَ |

**7:131** — word ids 21181, 21182 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | أَلَآ إِنَّمَا |
| `bazzi,qalun,susi` | أَلَا إِنَّمَا |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | أَلَآ إِنَّمَا |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | أَلَا إِنَّمَا |

**7:158** — word ids 21755, 21756, 21757 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah` | وَٱلۡأَرۡضِ لَآ إِلَٰهَ |
| `bazzi` | وَٱلۡأَرۡضِ لَا إِلَٰهَ |
| `qalun` | وَالْأَرْضِ لَا إِلَٰهَ |
| `warsh` | وَالَارْضِ لَآ إِلَٰهَ |
| `duri` | وَاَلۡأَرۡضِ لَآ إِلَٰهَ |
| `susi` | وَࡱلۡأَرۡضِ لَا إِلَٰهَ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | وَٱلْأَرْضِ لَآ إِلَٰهَ |
| `ibn-wardan,ibn-jammaz` | وَٱلْأَرْضِ لَا إِلَٰهَ |
| `ruways,rawh` | وَٱلْأَرْضِۖ لَا إِلَٰهَ |

**7:192** — word ids 22371, 22372 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | وَلَآ أَنفُسَهُمۡ |
| `bazzi` | وَلَا أَنفُسَهُمُۥ |
| `qalun,ruways,rawh` | وَلَا أَنفُسَهُمْ |
| `warsh,hisham,khallad,abu-al-harith,ishaq` | وَلَآ أَنفُسَهُمْ |
| `susi` | وَلَا أَنفُسَهُمۡ |
| `khalaf` | وَّلَآ أَنفُسَهُمْ |
| `ibn-wardan,ibn-jammaz` | وَلَا أَنفُسَهُمۥُ |

**7:197** — word ids 22442, 22443 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | وَلَآ أَنفُسَهُمۡ |
| `bazzi` | وَلَا أَنفُسَهُمُۥ |
| `qalun,ruways,rawh` | وَلَا أَنفُسَهُمْ |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ أَنفُسَهُمْ |
| `susi` | وَلَا أَنفُسَهُمۡ |
| `ibn-wardan,ibn-jammaz` | وَلَا أَنفُسَهُمۥُ |

**9:12** — word ids 23993, 23994, 23995 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | إِنَّهُمۡ لَآ أَيۡمَٰنَ |
| `bazzi` | إِنَّهُمُۥ لَا أَيۡمَٰنَ |
| `qalun` | إِنَّهُمْ لَا أَيْمَٰنَ |
| `warsh` | إِنَّهُمْ لَآ أَيْمَٰنَ |
| `susi` | إِنَّهُمۡ لَا أَيۡمَٰنَ |
| `hisham` | إِنَّهُمْ لَآ إِيمَٰنَ |
| `khalaf,khallad,abu-al-harith,ishaq` | إِنَّهُمْ لَآ أَيْمَٰنَ |
| `ibn-wardan,ibn-jammaz` | إِنَّهُمۥُ لَا أَيْمَٰنَ |
| `ruways,rawh` | إِنَّهُمْ لَا أَيْمَٰنَ |

**9:55** — word ids 24832, 24833 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | وَلَآ أَوۡلَٰدُهُمۡ |
| `bazzi` | وَلَا أَوۡلَٰدُهُمُۥ |
| `qalun,ruways,rawh` | وَلَا أَوْلَٰدُهُمْ |
| `warsh` | وَلَآ أَوْلَٰدُهُمُۥٓ |
| `susi` | وَلَا أَوۡلَٰدُهُمۡ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ أَوْلَٰدُهُمْ |
| `ibn-wardan,ibn-jammaz` | وَلَا أَوْلَٰدُهُمۥُ |

**9:92** — word ids 25514, 25515, 25516 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | قُلۡتَ لَآ أَجِدُ |
| `bazzi,susi` | قُلۡتَ لَا أَجِدُ |
| `qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | قُلْتَ لَا أَجِدُ |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | قُلْتَ لَآ أَجِدُ |

**9:99** — word ids 25658, 25659 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | أَلَآ إِنَّهَا |
| `bazzi,qalun,susi` | أَلَا إِنَّهَا |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | أَلَآ إِنَّهَا |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | أَلَا إِنَّهَا |

**9:110** — word ids 25877, 25878 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | إِلَّآ أَن |
| `bazzi,qalun,susi` | إِلَّا أَن |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | إِلَّآ أَن |
| `ibn-wardan,ibn-jammaz` | إِلَّا أَن |
| `ruways,rawh` | إِلَا أَن |

**9:129** — word ids 26273, 26274, 26275 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah` | ٱللَّهُ لَآ إِلَٰهَ |
| `bazzi` | ٱللَّهُ لَا إِلَٰهَ |
| `qalun` | ࡰ۬للَّهُ لَا إِلَٰهَ |
| `warsh` | ࡰ۬للَّهُ لَآ إِلَٰهَ |
| `duri` | اَ۬للَّهُ لَآ إِلَٰهَ |
| `susi` | ࡱ۬للَّهُ لَا إِلَٰهَ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | ٱللَّهُ لَآ إِلَٰهَ |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | ٱللَّهُ لَا إِلَٰهَ |

**10:16** — word ids 26577, 26578 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs` | وَلَآ أَدۡرَىٰكُم |
| `shubah` | وَلَآ أَدۡرٜىٰكُم |
| `bazzi` | وَلَأَ اْدۡرَىٰكُمُۥ |
| `qalun` | وَلَا أَدْرَيٰكُم |
| `warsh` | وَلَآ أَدْرٜيٰكُم |
| `duri` | وَلَآ أَدۡر۪ىٰكُم |
| `susi` | وَلَا أَدۡرٜىٰكُم |
| `hisham` | وَلَآ أَدْرَىٰكُم |
| `khalaf,khallad,abu-al-harith,ishaq` | وَلَآ أَدْر۪ىٰكُم |
| `ibn-wardan,ibn-jammaz` | وَلَا أَدْرَىٰكُمۥُ |
| `ruways,rawh` | وَلَا أَدْرَىٰكُم |

**10:20** — word ids 26649, 26650 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | لَوۡلَآ أُنزِلَ |
| `bazzi,susi` | لَوۡلَا أُنزِلَ |
| `qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | لَوْلَا أُنزِلَ |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | لَوْلَآ أُنزِلَ |

**10:26** — word ids 26813, 26814 · joined in `duri` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,qalun,warsh,susi,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq` | قَتَرࣱ وَلَا |
| `duri` | قَتَرٞ وَلَا |
| `khalaf` | قَتَرࣱ وَّلَا |

**10:55** — word ids 27264, 27265 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | أَلَآ إِنَّ |
| `bazzi,qalun,susi` | أَلَا إِنَّ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | أَلَآ إِنَّ |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | أَلَا إِنَّ |

**10:55** — word ids 27271, 27272 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | أَلَآ إِنَّ |
| `bazzi,qalun,susi` | أَلَا إِنَّ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | أَلَآ إِنَّ |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | أَلَا إِنَّ |

**10:61** — word ids 27384, 27385 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | وَلَآ أَكۡبَرَ |
| `bazzi,susi` | وَلَا أَكۡبَرَ |
| `qalun,ibn-wardan,ibn-jammaz` | وَلَا أَكْبَرَ |
| `warsh,hisham,abu-al-harith` | وَلَآ أَكْبَرَ |
| `khalaf,khallad,ishaq` | وَلَآ أَكْبَرُ |
| `ruways,rawh` | وَلَا أَكْبَرُ |

**10:62** — word ids 27390, 27391 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | أَلَآ إِنَّ |
| `bazzi,qalun,susi` | أَلَا إِنَّ |
| `warsh` | ࡰلَآ إِنَّ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | أَلَآ إِنَّ |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | أَلَا إِنَّ |

**10:66** — word ids 27429, 27430 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | أَلَآ إِنَّ |
| `bazzi,qalun,susi` | أَلَا إِنَّ |
| `hisham,khalaf,khallad,abu-al-harith,ishaq` | أَلَآ إِنَّ |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | أَلَا إِنَّ |

**10:90** — word ids 27815, 27816, 27817 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | أَنَّهُۥ لَآ إِلَٰهَ |
| `bazzi,qalun,susi` | أَنَّهُۥ لَا إِلَٰهَ |
| `hisham` | أَنَّهُۥ لَآ إِلَٰهَ |
| `khalaf,khallad,abu-al-harith,ishaq` | إِنَّهُۥ لَآ إِلَٰهَ |
| `ibn-wardan,ibn-jammaz,ruways,rawh` | أَنَّهُۥ لَا إِلَٰهَ |

**10:105** — word ids 28038, 28039 · joined in `khalaf` · **the riwāyāt differ** (a real difference)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,qalun,warsh,duri,susi` | لِلدِّينِ |
| `hisham,khallad,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq` | لِلدِّينِ |
| `khalaf,abu-al-harith` | لِلد يِّنِ |

**11:78** — word ids 29371, 29372 · joined in `duri` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,duri,susi` | كَانُواْ يَعۡمَلُونَ |
| `qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq` | كَانُواْ يَعْمَلُونَ |

**12:24** — word ids 30361, 30362 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | لَوۡلَآ أَن |
| `bazzi,susi` | لَوۡلَا أَن |
| `qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | لَوْلَا أَن |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | لَوْلَآ أَن |

**12:94** — word ids 31535, 31536 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | لَوۡلَآ أَن |
| `bazzi,susi` | لَوۡلَا أَن |
| `qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | لَوْلَا أَن |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | لَوْلَآ أَن |

**13:7** — word ids 31952, 31953 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | لَوۡلَآ أُنزِلَ |
| `bazzi,susi` | لَوۡلَا أُنزِلَ |
| `qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | لَوْلَا أُنزِلَ |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | لَوْلَآ أُنزِلَ |

**13:27** — word ids 32331, 32332 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | لَوۡلَآ أُنزِلَ |
| `bazzi,susi` | لَوۡلَا أُنزِلَ |
| `qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | لَوْلَا أُنزِلَ |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | لَوْلَآ أُنزِلَ |

**13:36** — word ids 32548, 32549 · joined in `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | وَلَآ أُشۡرِكَ |
| `bazzi,susi` | وَلَا أُشۡرِكَ |
| `qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | وَلَا أُشْرِكَ |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | وَلَآ أُشْرِكَ |

**13:37** — word ids 32562, 32563 · joined in `abu-al-harith`, `hisham`, `ibn-jammaz`, `ibn-wardan`, `ishaq`, `khalaf`, `khallad`, `rawh`, `ruways` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,duri,susi` | بَعۡدَ مَا |
| `qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq` | بَعْدَ مَا |

**15:7** — word ids 33539, 33540 · joined in `hisham` · **the riwāyāt differ** (a real difference)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,duri,susi` | لَّوۡمَا |
| `qalun,warsh` | لَّوْمَا |
| `hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq` | لَّوْ مَا |

**27:20** — word ids 48683, 48684 · joined in `bazzi`, `duri` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,hisham,abu-al-harith` | مَا لِيَ |
| `qalun,warsh` | مَا لِے |
| `duri,susi,khalaf,khallad,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq` | مَا لِي |

**36:22** — word ids 56849, 56850 · joined in `bazzi`, `duri` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,abu-al-harith,ibn-wardan,ibn-jammaz` | وَمَا لِيَ |
| `khalaf,khallad,ruways,rawh,ishaq` | وَمَا لِي |

**37:17** — word ids 57491, 57492 · joined in `hisham` · **the riwāyāt differ** (a real difference)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,warsh,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq` | أَوَءَابَآؤُنَا |
| `qalun,ibn-wardan,ibn-jammaz` | أَوْءَابَآؤُنَا |
| `hisham` | أَوْ ءَابَآؤُنَا |

**39:59** — word ids 59935, 59936 · joined in `abu-al-harith`, `khalaf` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi` | قَدۡ جَآءَتۡكَ |
| `qalun,warsh,ibn-wardan,ibn-jammaz,ruways,rawh` | قَدْ جَآءَتْكَ |
| `duri,susi` | قَد جَّآءَتۡكَ |
| `hisham,abu-al-harith,ishaq` | قَد جَّآءَتْكَ |
| `khalaf,khallad` | قَد جّ۪آءَتْكَ |

**43:68** — word ids 63702, 63703 · joined in `hisham` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,duri,susi` | لَا خَوۡفٌ |
| `qalun,warsh,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq` | لَا خَوْفٌ |
| `hisham` | لا خَوْفٌ |
| `ruways,rawh` | لَا خَوْفَ |

**56:48** — word ids 69060, 69061 · joined in `hisham` · **the riwāyāt differ** (a real difference)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,warsh,duri,susi,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq` | أَوَءَابَآؤُنَا |
| `qalun,ibn-wardan,ibn-jammaz` | أَوْءَابَآؤُنَا |
| `hisham` | أَوْ ءَابَآؤُنَا |

**71:23** — word ids 73744, 73745 · joined in `ibn-jammaz`, `ibn-wardan` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,susi,hisham,khallad,abu-al-harith,ruways,rawh,ishaq` | وَلَا سُوَاعࣰا |
| `qalun,warsh` | وَلَا سُوَاعاࣰ |
| `duri` | وَلَا سُوَاعٗا |
| `khalaf` | وَّلَا سُوَاعࣰا |
| `ibn-wardan,ibn-jammaz` | وَلا سُوَاعࣰاَ |

**75:1** — word ids 74545, 74546 · joined in `bazzi` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri` | لَآ أُقۡسِمُ |
| `bazzi` | لَأُ اْقۡسِمُ |
| `qalun,ibn-wardan,ibn-jammaz,ruways,rawh` | لَا أُقْسِمُ |
| `warsh,hisham,khalaf,khallad,abu-al-harith,ishaq` | لَآ أُقْسِمُ |
| `susi` | لَا أُقۡسِم |

Machine-readable: [`resegmentation.csv`](resegmentation.csv).

### Absence — words not every riwāyah has

Each is well attested: Ibn Kathīr's `مِن` at 9:101; Nāfiʿ reciting `فإن الله الغني` at 57:24 where the others read `فإن الله هو الغني`; and `أَوۡ` at 40:26, where Ḥafṣ and Shuʿbah read *aw* and the other five read *wa* — a different word, so the number of `أَوۡ` is absent from them and their `وَأَنْ` takes the number of `أَن`.

| number | sūrah:āyah | rasm | present in | absent from | as printed |
|---|---|---|---|---|---|
| 2542 | 2:142 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 4024 | 2:213 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 4319 | 2:224 | `ٮصلحوا` | khalaf, abu-al-harith, ishaq | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khallad, ibn-wardan, ibn-jammaz, ruways, rawh | **تُصْلِحُواْ** khalaf,abu-al-harith,ishaq |
| 7041 | 3:51 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣱ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٞ** duri |
| 7866 | 3:101 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 9514 | 3:195 | `اٮى` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ishaq | ruways, rawh | **أَنِّي** hafs,shubah,bazzi,duri,susi  ·  **أَنِّے** qalun,warsh  ·  **أَنِّي** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq |
| 9515 | 3:195 | `لا` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ishaq | ruways, rawh | **لَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **لَا** bazzi,qalun,susi,ibn-wardan,ibn-jammaz |
| 11140 | 4:68 | `صرطا` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣰا** hafs,shubah,bazzi,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطاࣰ** qalun,warsh  ·  **صِرَٰطٗا** duri |
| 13324 | 4:175 | `صرطا` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣰا** hafs,shubah,bazzi,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطاࣰ** qalun,warsh  ·  **صِرَٰطٗا** duri |
| 13873 | 5:16 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 14067 | 5:25 | `اٮى` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ishaq | ruways, rawh | **إِنِّي** hafs,shubah,bazzi,duri,susi  ·  **إِنِّے** qalun,warsh  ·  **إِنِّي** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq |
| 14068 | 5:25 | `لا` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ishaq | ruways, rawh | **لَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **لَا** bazzi,qalun,susi,ibn-wardan,ibn-jammaz |
| 16805 | 6:39 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 17624 | 6:87 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 18376 | 6:126 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطُ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq |
| 18986 | 6:153 | `صرطى` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطِي** hafs,shubah,bazzi,duri,susi,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطِے** qalun,warsh  ·  **صِرَٰطِيَ** hisham |
| 19152 | 6:161 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 19383 | 7:16 | `صرطك` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطَكَ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq |
| 19949 | 7:46 | `كلا` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ruways, rawh, ishaq | khalaf | **كُلَّۢا** hafs,shubah,bazzi,duri,susi  ·  **كُلّاَۢ** qalun,warsh  ·  **كُلاَّۢ** hisham,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **كُلا** ibn-wardan,ibn-jammaz |
| 20613 | 7:86 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 20821 | 7:97 | `امں` | ibn-wardan, ibn-jammaz | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ruways, rawh, ishaq | **أَمِنَ** ibn-wardan,ibn-jammaz |
| 25687 | 9:101 | `مں` | bazzi | hafs, shubah, warsh, qalun, duri, susi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ruways, rawh, ishaq | **مِن** bazzi |
| 26804 | 10:25 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 28039 | 10:105 | `ٮں` | khalaf, abu-al-harith | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khallad, ibn-wardan, ibn-jammaz, ruways, rawh, ishaq | **يِّنِ** khalaf,abu-al-harith |
| 29052 | 11:56 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 32385 | 13:30 | `رٮى` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ishaq | ruways, rawh | **رَبِّي** hafs,shubah,bazzi,duri,susi  ·  **رَبِّے** qalun,warsh  ·  **رَبِّي** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq |
| 32386 | 13:30 | `لا` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ishaq | ruways, rawh | **لَآ** hafs,shubah,warsh,duri,hisham,khalaf,khallad,abu-al-harith,ishaq  ·  **لَا** bazzi,qalun,susi,ibn-wardan,ibn-jammaz |
| 32679 | 14:1 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطِ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq |
| 33540 | 15:7 | `ما` | hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ruways, rawh, ishaq | hafs, shubah, warsh, qalun, duri, susi, bazzi | **مَا** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |
| 33795 | 15:41 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطٌ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq |
| 35210 | 16:76 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 35899 | 16:121 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 39482 | 19:36 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣱ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٞ** duri |
| 39560 | 19:43 | `صرطا` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣰا** hafs,shubah,bazzi,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطاࣰ** qalun,warsh  ·  **صِرَٰطٗا** duri |
| 41162 | 20:114 | `اں` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ishaq | ruways, rawh | **أَن** hafs,shubah,bazzi,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq  ·  **أَنْ** qalun,warsh |
| 43004 | 22:24 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطِ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq |
| 43483 | 22:54 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 44523 | 23:73 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 45804 | 24:46 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 46504 | 25:20 | `لٮعص` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ruways, rawh, ishaq | ibn-wardan, ibn-jammaz | **لِبَعۡضࣲ** hafs,shubah,bazzi,susi  ·  **لِبَعْضࣲ** qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **لِبَعۡضٖ** duri |
| 53096 | 31:20 | `ٮعمه` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ishaq | ruways, rawh | **نِعَمَهُۥ** hafs,qalun,warsh,duri,susi,ibn-wardan,ibn-jammaz  ·  **نِعۡمَةࣰ** shubah,bazzi  ·  **نِعْمَةࣰ** hisham,khalaf,khallad,abu-al-harith,ishaq |
| 55126 | 34:6 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطِ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq |
| 56690 | 36:4 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 57209 | 36:61 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣱ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٞ** duri |
| 57492 | 37:17 | `اٮاوٮا` | hisham | hafs, shubah, warsh, qalun, duri, susi, bazzi, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ruways, rawh, ishaq | **ءَابَآؤُنَا** hisham |
| 57529 | 37:23 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطِ** hafs,shubah,bazzi,qalun,warsh,duri,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq |
| 60527 | 40:26 | `او` | hafs, shubah, khalaf, khallad, abu-al-harith, ruways, rawh, ishaq | warsh, qalun, duri, susi, bazzi, hisham, ibn-wardan, ibn-jammaz | **أَوۡ** hafs,shubah  ·  **أَوْ** khalaf,khallad,abu-al-harith,ruways,rawh,ishaq |
| 63031 | 42:52 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 63462 | 43:43 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 63638 | 43:61 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣱ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٞ** duri |
| 63671 | 43:64 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣱ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٞ** duri |
| 65912 | 48:2 | `صرطا` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣰا** hafs,shubah,bazzi,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطاࣰ** qalun,warsh  ·  **صِرَٰطٗا** duri |
| 66231 | 48:20 | `صرطا` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣰا** hafs,shubah,bazzi,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطاࣰ** qalun,warsh  ·  **صِرَٰطٗا** duri |
| 69061 | 56:50 | `اٮاوٮا` | hisham | hafs, shubah, warsh, qalun, duri, susi, bazzi, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ruways, rawh, ishaq | **ءَابَآؤُنَا** hisham |
| 69726 | 57:24 | `هو` | hafs, shubah, duri, susi, bazzi, khalaf, khallad, abu-al-harith, ruways, rawh, ishaq | warsh, qalun, hisham, ibn-wardan, ibn-jammaz | **هُوَ** hafs,shubah,bazzi,duri,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **هُّوَ** susi |
| 72715 | 67:22 | `صرط` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, rawh, ishaq | ruways | **صِرَٰطࣲ** hafs,shubah,bazzi,qalun,warsh,susi,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,rawh,ishaq  ·  **صِرَٰطٖ** duri |
| 73957 | 72:16 | `لو` | hafs, shubah, warsh, qalun, duri, susi, bazzi, hisham, khalaf, khallad, abu-al-harith, ruways, rawh, ishaq | ibn-wardan, ibn-jammaz | **وَأَلَّوِ** hafs,shubah,bazzi  ·  **لَّوِ** qalun,warsh,duri,susi  ·  **وَأَلَّوِ** hisham,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **وَّأَلَّوِ** khalaf |

### Written joined — two words some muṣḥafs print as one

Nothing is added and nothing is dropped: the nūn assimilates into the letter after it and is not written, so the same two words are printed as one. The numbering counts the finest division, so both words keep a number and the joined word *covers* both — recorded in each muṣḥaf's `numbering.written_joined`, never as a missing word. Declared in `sources/alignment/written-joined.json`.

| number | sūrah:āyah | rasm | written joined by | as printed |
|---|---|---|---|---|
| 73956 | 72:16 | `واں` | hafs, shubah, bazzi, hisham, khalaf, khallad, abu-al-harith, ruways, rawh, ishaq | **وَأَلَّوِ** hafs,shubah,bazzi  ·  **وَأَن** qalun,warsh,duri,susi  ·  **وَأَلَّوِ** hisham,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **وَّأَلَّوِ** khalaf  ·  **وَأَنلَّوِ** ibn-wardan,ibn-jammaz |
| 73957 | 72:16 | `لو` | hafs, shubah, bazzi, hisham, khalaf, khallad, abu-al-harith, ruways, rawh, ishaq | **وَأَلَّوِ** hafs,shubah,bazzi  ·  **لَّوِ** qalun,warsh,duri,susi  ·  **وَأَلَّوِ** hisham,khallad,abu-al-harith,ruways,rawh,ishaq  ·  **وَّأَلَّوِ** khalaf |
| 74232 | 73:20 | `اں` | duri, susi | **أَن** hafs,shubah,bazzi,qalun,warsh,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq  ·  **أَلَّن** duri,susi |
| 74233 | 73:20 | `لں` | duri, susi | **لَّن** hafs,shubah,bazzi,qalun,warsh  ·  **أَلَّن** duri,susi  ·  **لَّن** hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq |

## Fawāṣil: where the āyāt end

The āyah boundaries are a layer *over* the word index, not a property of it, and **the count belongs to the printed edition, not to the riwāyah**. An edition follows one of the six classical counting systems, and at the points where the system's own authorities disagree it follows one of them: al-Dānī records Mulk 67:9 «قد جاءنا نذير» as counted by Shayba and not by Abū Jaʿfar inside the First Madani, and KFGQPC's own Dūrī printings all state they follow المدني الأول and still total 6,218 (1429 AH), 6,217 (1436) and 6,214 (1443).

Each edition's system is **derived** by comparing its own āyah ends to every system's boundaries (from [qiraat-ayah-map](https://github.com/quranpedia/qiraat-ayah-map), vendored under `sources/counting/`), then the points of khilāf inside the system are named with the authority the edition follows. Whatever is left is `unexplained` and is an open finding. Machine-readable: [`counting.json`](../counting.json).

That derived system is what the edition **prints**. It is not the count the **qāriʾ** is associated with — Abū ʿAmr is Baṣrī, and both of his printed muṣḥafs measure onto First Madani — so both are published, as `system` and `system_associated_with_qari`, with `differs_from_association` where they part.

| muṣḥaf | system printed |  | qāriʾ associated with | āyāt | basmalah counted | khilāf inside the system | unexplained |
|---|---|---|---|---|---|---|---|
| hafs | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | — |
| shubah | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | — |
| warsh | `madani-last` | المدني الأخير | `madani-last` | 6,214 | no | — | — |
| qalun | `madani-last` | المدني الأخير | `madani-last` | 6,214 | no | — | — |
| duri | `madani-first` | المدني الأول | `basri` **≠** | 6,217 | no | 3:92 counted (shayba); 3:97 not counted (shayba); 37:167 counted (shayba); 67:9 not counted (abu-jafar); 80:24 counted (shayba); 81:26 counted (shayba) | — |
| susi | `madani-first` | المدني الأول | `basri` **≠** | 6,218 | no | 3:92 counted (shayba); 3:97 not counted (shayba); 37:167 counted (shayba); 67:9 counted (shayba); 80:24 counted (shayba); 81:26 counted (shayba) | — |
| bazzi | `makki` | المكي | `makki` | 6,220 | yes | 78:40 counted () | — |
| hisham | `dimashqi` | الدمشقي | `dimashqi` | 6,226 | no | — | — |
| khalaf | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | None not counted; None counted |
| khallad | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | — |
| abu-al-harith | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | — |
| ibn-wardan | `madani-first` | المدني الأول | `madani-first` | 6,214 | no | 3:92 not counted (abu-jafar); 3:97 counted (abu-jafar); 37:167 not counted (abu-jafar); 67:9 not counted (abu-jafar); 80:24 not counted (abu-jafar); 81:26 not counted (abu-jafar) | — |
| ibn-jammaz | `madani-first` | المدني الأول | `madani-first` | 6,214 | no | 3:92 not counted (abu-jafar); 3:97 counted (abu-jafar); 37:167 not counted (abu-jafar); 67:9 not counted (abu-jafar); 80:24 not counted (abu-jafar); 81:26 not counted (abu-jafar) | — |
| ruways | `basri` | البصري | `basri` | 6,204 | no | — | — |
| rawh | `basri` | البصري | `basri` | 6,206 | no | — | 84:7 counted; 84:10 counted |
| ishaq | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | — |

| edition | `hafs` | `shubah` | `warsh` | `qalun` | `duri` | `susi` | `bazzi` | `hisham` | `khalaf` | `khallad` | `abu-al-harith` | `ibn-wardan` | `ibn-jammaz` | `ruways` | `rawh` | `ishaq` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `hafs` | — | 0 | 140 | 140 | 133 | 134 | 150 | 140 | 2 | 0 | 0 | 136 | 136 | 128 | 126 | 0 |
| `shubah` | 0 | — | 140 | 140 | 133 | 134 | 150 | 140 | 2 | 0 | 0 | 136 | 136 | 128 | 126 | 0 |
| `warsh` | 140 | 140 | — | 0 | 57 | 56 | 48 | 108 | 142 | 140 | 140 | 62 | 62 | 100 | 98 | 140 |
| `qalun` | 140 | 140 | 0 | — | 57 | 56 | 48 | 108 | 142 | 140 | 140 | 62 | 62 | 100 | 98 | 140 |
| `duri` | 133 | 133 | 57 | 57 | — | 1 | 39 | 107 | 135 | 133 | 133 | 5 | 5 | 97 | 95 | 133 |
| `susi` | 134 | 134 | 56 | 56 | 1 | — | 38 | 108 | 136 | 134 | 134 | 6 | 6 | 98 | 96 | 134 |
| `bazzi` | 150 | 150 | 48 | 48 | 39 | 38 | — | 118 | 152 | 150 | 150 | 44 | 44 | 106 | 104 | 150 |
| `hisham` | 140 | 140 | 108 | 108 | 107 | 108 | 118 | — | 142 | 140 | 140 | 110 | 110 | 84 | 86 | 140 |
| `khalaf` | 2 | 2 | 142 | 142 | 135 | 136 | 152 | 142 | — | 2 | 2 | 138 | 138 | 130 | 128 | 2 |
| `khallad` | 0 | 0 | 140 | 140 | 133 | 134 | 150 | 140 | 2 | — | 0 | 136 | 136 | 128 | 126 | 0 |
| `abu-al-harith` | 0 | 0 | 140 | 140 | 133 | 134 | 150 | 140 | 2 | 0 | — | 136 | 136 | 128 | 126 | 0 |
| `ibn-wardan` | 136 | 136 | 62 | 62 | 5 | 6 | 44 | 110 | 138 | 136 | 136 | — | 0 | 100 | 98 | 136 |
| `ibn-jammaz` | 136 | 136 | 62 | 62 | 5 | 6 | 44 | 110 | 138 | 136 | 136 | 0 | — | 100 | 98 | 136 |
| `ruways` | 128 | 128 | 100 | 100 | 97 | 98 | 106 | 84 | 130 | 128 | 128 | 100 | 100 | — | 2 | 128 |
| `rawh` | 126 | 126 | 98 | 98 | 95 | 96 | 104 | 86 | 128 | 126 | 126 | 98 | 98 | 2 | — | 126 |
| `ishaq` | 0 | 0 | 140 | 140 | 133 | 134 | 150 | 140 | 2 | 0 | 0 | 136 | 136 | 128 | 126 | — |

Āyah ends where two editions differ. Dūrī and Sūsī, both First Madani, part company at exactly one place — 67:9 — which is the whole of the 6,217/6,218 difference between them: Dūrī follows Abū Jaʿfar there and Sūsī follows Shayba. Bazzī counts 78:40, which no source yet gives to the Makkī count; it is reported as an open finding, not corrected.

## Source integrity

Six riwāyāt ship two releases. Comparing them is the sharpest available check on each, since the publisher is the same.

**Where the two releases disagree, the later one is the text.** KFGQPC revises these documents deliberately: the 2026 Ḥafṣ separates `مَا لِيَ` where Ḥafṣ's own 2022 CSV joins it as `مَالِيَ`. That is a change of convention, not a defect, and the newer convention is the one published here. The earlier release is never merged into the text — it is only compared against it, below. The rule cannot discriminate for Dūrī, whose two packages are both from 2022; its three dropped spaces are recorded as boundary events instead.

| riwāyah | āyāt compared | byte-identical | notation only | marks/vowels only | rasm differs |
|---|---|---|---|---|---|
| hafs | 6,236 | 2,715 | 700 | 2,819 | 2 |
| shubah | 6,236 | 2,715 | 697 | 2,822 | 2 |
| warsh | 6,214 | 156 | 414 | 5,635 | 9 |
| qalun | 6,214 | 717 | 2,333 | 3,143 | 21 |
| duri | 6,217 | 6,214 | 0 | 0 | 3 |
| susi | 6,217 | 508 | 1,916 | 3,768 | 25 |

`notation only` is dominated by the 2026 files adopting the Arabic Extended-B alif letters (`U+0870`–`U+0882`), which fold an alef and its vowel into one codepoint where the 2022 files used an alef plus combining marks. The `folded` form decomposes them again, so none of it reaches the word index.

### Checks

All checks pass.

## Per sūrah

| sūrah | name | words | identical | diacritic | dotting | ā | rasm | boundary/absent | per 1000 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Al-Fātiḥah | 29 | 9 | 17 | 1 | 0 | 2 | 0 | 69.0 |
| 2 | Al-Baqarah | 6,118 | 2929 | 2997 | 36 | 23 | 111 | 22 | 21.7 |
| 3 | Āl-‘Imrān | 3,481 | 1653 | 1720 | 30 | 9 | 45 | 24 | 19.8 |
| 4 | An-Nisā’ | 3,747 | 1666 | 1974 | 26 | 8 | 55 | 18 | 19.5 |
| 5 | Al-Mā’idah | 2,804 | 1278 | 1459 | 12 | 19 | 29 | 7 | 12.8 |
| 6 | Al-An‘ām | 3,050 | 1502 | 1432 | 30 | 5 | 55 | 26 | 26.6 |
| 7 | Al-A‘rāf | 3,321 | 1656 | 1562 | 18 | 7 | 61 | 17 | 23.5 |
| 8 | Al-Anfāl | 1,234 | 559 | 652 | 9 | 3 | 11 | 0 | 8.9 |
| 9 | At-Taubah | 2,499 | 1109 | 1322 | 14 | 0 | 38 | 16 | 21.6 |
| 10 | Yūnus | 1,834 | 925 | 837 | 15 | 4 | 32 | 21 | 28.9 |
| 11 | Hūd | 1,917 | 994 | 890 | 6 | 3 | 21 | 3 | 12.5 |
| 12 | Yūsuf | 1,777 | 883 | 824 | 24 | 3 | 39 | 4 | 24.2 |
| 13 | Ar-Ra‘d | 854 | 404 | 415 | 5 | 2 | 18 | 10 | 32.8 |
| 14 | Ibrāhīm | 830 | 388 | 425 | 2 | 1 | 13 | 1 | 16.9 |
| 15 | Al-Ḥijr | 655 | 378 | 264 | 4 | 0 | 7 | 2 | 13.7 |
| 16 | An-Naḥl | 1,844 | 890 | 912 | 20 | 1 | 19 | 2 | 11.4 |
| 17 | Al-Isrā’ | 1,556 | 724 | 784 | 14 | 6 | 28 | 0 | 18.0 |
| 18 | Al-Kahf | 1,579 | 714 | 816 | 13 | 5 | 31 | 0 | 19.6 |
| 19 | Maryam | 961 | 437 | 502 | 7 | 2 | 11 | 2 | 13.5 |
| 20 | Ṭā-Hā | 1,335 | 664 | 630 | 16 | 7 | 17 | 1 | 13.5 |
| 21 | Al-Anbiyā’ | 1,169 | 603 | 535 | 10 | 3 | 18 | 0 | 15.4 |
| 22 | Al-Ḥajj | 1,274 | 602 | 636 | 11 | 3 | 20 | 2 | 17.3 |
| 23 | Al-Mu’minūn | 1,050 | 536 | 482 | 7 | 2 | 22 | 1 | 21.9 |
| 24 | An-Nūr | 1,316 | 589 | 694 | 11 | 0 | 21 | 1 | 16.7 |
| 25 | Al-Furqān | 893 | 397 | 467 | 10 | 4 | 14 | 1 | 16.8 |
| 26 | Ash-Shu‘arā’ | 1,318 | 671 | 625 | 5 | 5 | 12 | 0 | 9.1 |
| 27 | An-Naml | 1,151 | 594 | 519 | 15 | 3 | 18 | 2 | 17.4 |
| 28 | Al-Qaṣaṣ | 1,430 | 745 | 644 | 5 | 10 | 26 | 0 | 18.2 |
| 29 | Al-‘Ankabūt | 976 | 463 | 488 | 8 | 3 | 14 | 0 | 14.3 |
| 30 | Ar-Rūm | 817 | 382 | 403 | 10 | 0 | 22 | 0 | 26.9 |
| 31 | Luqmān | 546 | 268 | 265 | 2 | 1 | 9 | 1 | 18.3 |
| 32 | As-Sajdah | 372 | 192 | 173 | 0 | 1 | 6 | 0 | 16.1 |
| 33 | Al-Aḥzāb | 1,287 | 564 | 692 | 16 | 0 | 15 | 0 | 11.7 |
| 34 | Saba’ | 883 | 442 | 414 | 14 | 2 | 10 | 1 | 12.5 |
| 35 | Fāṭir | 775 | 376 | 378 | 3 | 2 | 16 | 0 | 20.6 |
| 36 | Yā-Sīn | 725 | 327 | 374 | 7 | 0 | 13 | 4 | 23.4 |
| 37 | Aṣ-Ṣāffāt | 862 | 447 | 394 | 6 | 1 | 12 | 2 | 16.2 |
| 38 | Ṣād | 733 | 394 | 326 | 4 | 1 | 8 | 0 | 10.9 |
| 39 | Az-Zumar | 1,172 | 584 | 557 | 5 | 1 | 23 | 2 | 21.3 |
| 40 | Ghāfir | 1,219 | 592 | 595 | 4 | 7 | 20 | 1 | 17.2 |
| 41 | Fuṣṣilat | 794 | 386 | 398 | 2 | 1 | 7 | 0 | 8.8 |
| 42 | Ash-Shūra | 860 | 390 | 437 | 8 | 0 | 24 | 1 | 29.1 |
| 43 | Az-Zukhruf | 830 | 398 | 399 | 9 | 2 | 17 | 5 | 26.5 |
| 44 | Ad-Dukhān | 346 | 182 | 158 | 2 | 1 | 3 | 0 | 8.7 |
| 45 | Al-Jāthiyah | 488 | 234 | 240 | 4 | 1 | 9 | 0 | 18.4 |
| 46 | Al-Aḥqāf | 643 | 321 | 300 | 7 | 3 | 12 | 0 | 18.7 |
| 47 | Muḥammad | 539 | 231 | 300 | 5 | 0 | 3 | 0 | 5.6 |
| 48 | Al-Fatḥ | 560 | 239 | 300 | 9 | 0 | 10 | 2 | 21.4 |
| 49 | Al-Ḥujurāt | 347 | 158 | 182 | 4 | 1 | 2 | 0 | 5.8 |
| 50 | Qāf | 373 | 218 | 146 | 2 | 2 | 5 | 0 | 13.4 |
| 51 | Adh-Dhāriyāt | 360 | 172 | 180 | 4 | 0 | 4 | 0 | 11.1 |
| 52 | Aṭ-Ṭūr | 312 | 159 | 146 | 5 | 0 | 2 | 0 | 6.4 |
| 53 | An-Najm | 360 | 163 | 190 | 3 | 1 | 3 | 0 | 8.3 |
| 54 | Al-Qamar | 342 | 177 | 161 | 2 | 1 | 1 | 0 | 2.9 |
| 55 | Ar-Raḥmān | 351 | 219 | 111 | 1 | 13 | 7 | 0 | 19.9 |
| 56 | Al-Wāqi‘ah | 380 | 191 | 183 | 2 | 1 | 2 | 1 | 7.9 |
| 57 | Al-Ḥadīd | 574 | 251 | 308 | 5 | 0 | 9 | 1 | 17.4 |
| 58 | Al-Mujādilah | 472 | 230 | 233 | 6 | 0 | 3 | 0 | 6.4 |
| 59 | Al-Ḥashr | 445 | 190 | 247 | 3 | 1 | 4 | 0 | 9.0 |
| 60 | Al-Mumtaḥanah | 348 | 146 | 198 | 1 | 1 | 2 | 0 | 5.7 |
| 61 | Aṣ-Ṣaff | 221 | 103 | 108 | 1 | 2 | 7 | 0 | 31.7 |
| 62 | Al-Jumu‘ah | 175 | 77 | 97 | 0 | 0 | 1 | 0 | 5.7 |
| 63 | Al-Munāfiqūn | 180 | 85 | 93 | 1 | 0 | 1 | 0 | 5.6 |
| 64 | At-Taghābun | 241 | 110 | 124 | 4 | 0 | 3 | 0 | 12.4 |
| 65 | Aṭ-Ṭalāq | 287 | 138 | 139 | 1 | 0 | 9 | 0 | 31.4 |
| 66 | At-Taḥrīm | 249 | 116 | 122 | 0 | 3 | 8 | 0 | 32.1 |
| 67 | Al-Mulk | 333 | 146 | 176 | 2 | 0 | 8 | 1 | 27.0 |
| 68 | Al-Qalam | 300 | 177 | 119 | 0 | 2 | 2 | 0 | 6.7 |
| 69 | Al-Ḥāqqah | 258 | 136 | 116 | 3 | 0 | 3 | 0 | 11.6 |
| 70 | Al-Ma‘ārij | 217 | 101 | 110 | 4 | 0 | 2 | 0 | 9.2 |
| 71 | Nūḥ | 226 | 91 | 131 | 1 | 0 | 1 | 2 | 13.3 |
| 72 | Al-Jinn | 286 | 122 | 151 | 1 | 0 | 11 | 1 | 42.0 |
| 73 | Al-Muzzammil | 199 | 86 | 107 | 0 | 0 | 4 | 2 | 30.2 |
| 74 | Al-Muddaththir | 255 | 135 | 117 | 1 | 0 | 2 | 0 | 7.8 |
| 75 | Al-Qiyāmah | 164 | 80 | 75 | 3 | 0 | 4 | 2 | 36.6 |
| 76 | Al-Insān | 243 | 100 | 138 | 1 | 0 | 4 | 0 | 16.5 |
| 77 | Al-Mursalāt | 181 | 91 | 87 | 2 | 0 | 1 | 0 | 5.5 |
| 78 | An-Naba’ | 173 | 66 | 102 | 1 | 2 | 2 | 0 | 11.6 |
| 79 | An-Nāzi‘āt | 179 | 80 | 97 | 0 | 0 | 2 | 0 | 11.2 |
| 80 | ‘Abasa | 133 | 62 | 68 | 0 | 0 | 3 | 0 | 22.6 |
| 81 | At-Takwīr | 104 | 55 | 46 | 0 | 1 | 2 | 0 | 19.2 |
| 82 | Al-Infiṭār | 80 | 42 | 37 | 1 | 0 | 0 | 0 | 0.0 |
| 83 | Al-Muṭaffifīn | 169 | 84 | 81 | 2 | 0 | 2 | 0 | 11.8 |
| 84 | Al-Inshiqāq | 107 | 57 | 44 | 0 | 0 | 6 | 0 | 56.1 |
| 85 | Al-Burūj | 109 | 51 | 58 | 0 | 0 | 0 | 0 | 0.0 |
| 86 | Aṭ-Ṭāriq | 61 | 29 | 31 | 0 | 0 | 1 | 0 | 16.4 |
| 87 | Al-A‘lā | 72 | 32 | 38 | 1 | 0 | 1 | 0 | 13.9 |
| 88 | Al-Ghāshiyah | 92 | 48 | 43 | 1 | 0 | 0 | 0 | 0.0 |
| 89 | Al-Fajr | 137 | 63 | 69 | 4 | 0 | 1 | 0 | 7.3 |
| 90 | Al-Balad | 82 | 44 | 37 | 0 | 0 | 1 | 0 | 12.2 |
| 91 | Ash-Shams | 54 | 18 | 34 | 0 | 1 | 1 | 0 | 18.5 |
| 92 | Al-Lail | 71 | 33 | 38 | 0 | 0 | 0 | 0 | 0.0 |
| 93 | Aḍ-Ḍuḥā | 40 | 23 | 17 | 0 | 0 | 0 | 0 | 0.0 |
| 94 | Ash-Sharḥ | 27 | 20 | 7 | 0 | 0 | 0 | 0 | 0.0 |
| 95 | At-Tīn | 34 | 21 | 13 | 0 | 0 | 0 | 0 | 0.0 |
| 96 | Al-‘Alaq | 72 | 39 | 33 | 0 | 0 | 0 | 0 | 0.0 |
| 97 | Al-Qadr | 30 | 13 | 17 | 0 | 0 | 0 | 0 | 0.0 |
| 98 | Al-Bayyinah | 94 | 47 | 47 | 0 | 0 | 0 | 0 | 0.0 |
| 99 | Az-Zalzalah | 36 | 18 | 18 | 0 | 0 | 0 | 0 | 0.0 |
| 100 | Al-‘Ādiyāt | 40 | 18 | 19 | 0 | 0 | 3 | 0 | 75.0 |
| 101 | Al-Qāri‘ah | 36 | 16 | 20 | 0 | 0 | 0 | 0 | 0.0 |
| 102 | At-Takāthur | 28 | 20 | 8 | 0 | 0 | 0 | 0 | 0.0 |
| 103 | Al-‘Aṣr | 14 | 10 | 4 | 0 | 0 | 0 | 0 | 0.0 |
| 104 | Al-Humazah | 33 | 12 | 21 | 0 | 0 | 0 | 0 | 0.0 |
| 105 | Al-Fīl | 23 | 13 | 10 | 0 | 0 | 0 | 0 | 0.0 |
| 106 | Quraish | 17 | 5 | 11 | 0 | 0 | 1 | 0 | 58.8 |
| 107 | Al-Mā‘ūn | 25 | 11 | 14 | 0 | 0 | 0 | 0 | 0.0 |
| 108 | Al-Kauthar | 10 | 5 | 5 | 0 | 0 | 0 | 0 | 0.0 |
| 109 | Al-Kāfirūn | 26 | 7 | 19 | 0 | 0 | 0 | 0 | 0.0 |
| 110 | An-Naṣr | 19 | 11 | 8 | 0 | 0 | 0 | 0 | 0.0 |
| 111 | Al-Masad | 23 | 10 | 13 | 0 | 0 | 0 | 0 | 0.0 |
| 112 | Al-Ikhlāṣ | 15 | 10 | 5 | 0 | 0 | 0 | 0 | 0.0 |
| 113 | Al-Falaq | 23 | 19 | 4 | 0 | 0 | 0 | 0 | 0.0 |
| 114 | An-Nās | 20 | 10 | 10 | 0 | 0 | 0 | 0 | 0.0 |
