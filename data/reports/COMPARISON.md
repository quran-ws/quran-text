# Cross-riwāyah comparison

Generated 2026-09-08 from the KFGQPC packages in `sources/`. 77,434 canonical words across 114 sūrahs and 27 riwāyāt.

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
| qunbul | Qunbul | قنبل | Ibn Kathīr al-Makkī | `makki` | 6,222 | 77,432 |
| ibn-dhakwan | Ibn Dhakwān | ابن ذكوان | Ibn ʿĀmir al-Shāmī | `dimashqi` | 6,226 | 77,430 |
| duri-kisai | al-Dūrī ʿan al-Kisāʾī | الدوري عن الكسائي | al-Kisāʾī al-Kūfī | `kufi` | 6,236 | 77,432 |
| hisham | Hishām | هشام | Ibn ʿĀmir al-Shāmī | `dimashqi` | 6,226 | 77,430 |
| khalaf | Khalaf | خلف | Ḥamzah al-Kūfī | `kufi` | 6,236 | 77,432 |
| khallad | Khallād | خلاد | Ḥamzah al-Kūfī | `kufi` | 6,236 | 77,432 |
| abu-al-harith | Abū al-Ḥārith | أبو الحارث | al-Kisāʾī al-Kūfī | `kufi` | 6,236 | 77,432 |
| ibn-wardan | Ibn Wardān | ابن وردان | Abū Jaʿfar al-Madanī | `madani-first` | 6,214 | 77,431 |
| ibn-jammaz | Ibn Jammāz | ابن جماز | Abū Jaʿfar al-Madanī | `madani-first` | 6,214 | 77,431 |
| ruways | Ruways | رويس | Yaʿqūb al-Ḥaḍramī | `basri` | 6,204 | 77,432 |
| rawh | Rawḥ | روح | Yaʿqūb al-Ḥaḍramī | `basri` | 6,206 | 77,432 |
| ishaq | Isḥāq | إسحاق | Khalaf al-ʿĀshir | `kufi` | 6,236 | 77,432 |
| idris | Idrīs | إدريس | Khalaf al-ʿĀshir | `kufi` | 6,236 | 77,432 |
| hafs-islamweb | Ḥafṣ (islamweb document) | حفص (وثيقة إسلام ويب) | ʿĀṣim al-Kūfī | `kufi` | 6,236 | 77,432 |
| shubah-islamweb | Shuʿbah (islamweb document) | شعبة (وثيقة إسلام ويب) | ʿĀṣim al-Kūfī | `kufi` | 6,236 | 77,432 |
| bazzi-islamweb | Bazzī (islamweb document) | البزي (وثيقة إسلام ويب) | Ibn Kathīr al-Makkī | `makki` | 6,220 | 77,432 |
| qalun-islamweb | Qālūn (islamweb document) | قالون (وثيقة إسلام ويب) | Nāfiʿ al-Madanī | `madani-first` | 6,214 | 77,430 |
| warsh-islamweb | Warsh (islamweb document) | ورش (وثيقة إسلام ويب) | Nāfiʿ al-Madanī | `madani-last` | 6,213 | 77,430 |
| duri-islamweb | Dūrī (islamweb document) | الدوري (وثيقة إسلام ويب) | Abū ʿAmr al-Baṣrī | `basri` | 6,204 | 77,432 |
| susi-islamweb | Sūsī (islamweb document) | السوسي (وثيقة إسلام ويب) | Abū ʿAmr al-Baṣrī | `basri` | 6,204 | 77,432 |

The āyah totals are not errors and not deducible from the qāriʾ. Many fawāṣil are مختلف فيها, so every printed edition chooses, and the counting system above is **derived** from what this package prints, not assumed from the riwāyah. That is exactly why the index is flat, and why the āyah boundaries are read off each muṣḥaf: see [the fawāṣil](#fawāṣil-where-the-āyāt-end) below.

## How the words compare

| status | words | share | meaning |
|---|---|---|---|
| `identical` | 38,092 | 49.19% | one qiraah, one spelling, in every riwāyah |
| `diacritic_variant` | 38,412 | 49.61% | same letters and same dots — the vowelling differs |
| `dotting_variant` | 573 | 0.74% | one rasm, pointed differently: تَعۡمَلُونَ against يَعۡمَلُونَ |
| `alif_variant` | 197 | 0.25% | one skeleton, one ā: on the line in one hand, above it in the other |
| `rasm_variant` | 120 | 0.15% | the codices disagree about the letters on the line |
| `word_boundary` | 38 | 0.05% | a source prints the word joined to its neighbour |
| `partial` | 2 | 0.00% | the word is absent from at least one riwāyah |

Each word gets the *strongest* label that applies, tested in this order: rasm, ā, absence, boundary, dotting, vowelling. So a `dotting_variant` is guaranteed to share one rasm across all riwāyāt, an `alif_variant` to share one skeleton once every ā is spelled out, and an `identical` word is identical after notation folding — the raw spelling of every riwāyah is always kept in `forms`, whatever the label.

## Pairwise agreement

Share of the words two riwāyāt both have, where they agree at each level.

| pair | shared words | same spelling | same qiraah | same letters | same rasm |
|---|---|---|---|---|---|
| hafs–hafs-islamweb | 77,433 | 71.4% | 99.6% | 100.00% | 100.00% |
| duri-kisai–abu-al-harith | 77,433 | 99.5% | 99.5% | 100.00% | 100.00% |
| khalaf–khallad | 77,433 | 95.6% | 95.7% | 100.00% | 100.00% |
| ibn-wardan–ibn-jammaz | 77,431 | 100.0% | 100.0% | 100.00% | 100.00% |
| ishaq–idris | 77,433 | 100.0% | 100.0% | 100.00% | 100.00% |
| duri-islamweb–susi-islamweb | 77,433 | 95.1% | 95.1% | 99.97% | 100.00% |
| qunbul–bazzi-islamweb | 77,433 | 99.7% | 99.7% | 99.99% | 100.00% |
| ruways–rawh | 77,433 | 99.3% | 99.3% | 99.96% | 100.00% |
| duri–susi | 77,432 | 66.7% | 82.8% | 99.97% | 100.00% |
| shubah–shubah-islamweb | 77,433 | 71.4% | 99.6% | 100.00% | 100.00% |
| bazzi–bazzi-islamweb | 77,433 | 72.4% | 99.4% | 99.99% | 100.00% |
| shubah–duri-kisai | 77,433 | 68.1% | 95.1% | 99.74% | 100.00% |
| shubah–abu-al-harith | 77,433 | 68.3% | 95.5% | 99.74% | 100.00% |
| bazzi–qunbul | 77,433 | 72.2% | 99.1% | 99.99% | 100.00% |
| duri-kisai–khalaf | 77,433 | 93.5% | 93.5% | 99.93% | 100.00% |
| duri-kisai–khallad | 77,433 | 97.7% | 97.7% | 99.92% | 100.00% |
| khalaf–abu-al-harith | 77,433 | 93.9% | 93.9% | 99.93% | 100.00% |
| khalaf–ishaq | 77,433 | 94.9% | 94.9% | 99.94% | 100.00% |
| khalaf–idris | 77,433 | 94.9% | 94.9% | 99.94% | 100.00% |
| khallad–abu-al-harith | 77,433 | 98.1% | 98.1% | 99.92% | 100.00% |
| khallad–ishaq | 77,433 | 99.1% | 99.1% | 99.93% | 100.00% |
| khallad–idris | 77,433 | 99.1% | 99.1% | 99.93% | 100.00% |
| hafs–khalaf | 77,433 | 64.8% | 91.3% | 99.72% | 99.99% |
| hafs–khallad | 77,433 | 68.0% | 95.4% | 99.71% | 99.99% |
| duri-kisai–ishaq | 77,433 | 98.2% | 98.2% | 99.94% | 99.99% |
| duri-kisai–idris | 77,433 | 98.2% | 98.2% | 99.94% | 99.99% |
| khalaf–hafs-islamweb | 77,433 | 91.7% | 91.7% | 99.72% | 99.99% |
| khallad–hafs-islamweb | 77,433 | 95.8% | 95.8% | 99.71% | 99.99% |
| abu-al-harith–ishaq | 77,433 | 98.6% | 98.6% | 99.94% | 99.99% |
| abu-al-harith–idris | 77,433 | 98.6% | 98.6% | 99.94% | 99.99% |
| hafs–duri-kisai | 77,433 | 67.9% | 95.0% | 99.74% | 99.99% |
| hafs–abu-al-harith | 77,433 | 68.2% | 95.4% | 99.74% | 99.99% |
| hafs–ishaq | 77,433 | 68.5% | 95.8% | 99.76% | 99.99% |
| hafs–idris | 77,433 | 68.5% | 95.8% | 99.76% | 99.99% |
| shubah–ishaq | 77,433 | 68.6% | 95.9% | 99.77% | 99.99% |
| shubah–idris | 77,433 | 68.6% | 95.9% | 99.77% | 99.99% |
| duri-kisai–hafs-islamweb | 77,433 | 95.4% | 95.4% | 99.74% | 99.99% |
| duri-kisai–shubah-islamweb | 77,433 | 95.5% | 95.5% | 99.74% | 99.99% |
| abu-al-harith–hafs-islamweb | 77,433 | 95.9% | 95.9% | 99.74% | 99.99% |
| abu-al-harith–shubah-islamweb | 77,433 | 95.9% | 95.9% | 99.74% | 99.99% |
| ishaq–hafs-islamweb | 77,433 | 96.3% | 96.3% | 99.76% | 99.99% |
| idris–hafs-islamweb | 77,433 | 96.3% | 96.3% | 99.76% | 99.99% |
| shubah–khalaf | 77,433 | 65.0% | 91.4% | 99.71% | 99.99% |
| shubah–khallad | 77,433 | 68.2% | 95.5% | 99.71% | 99.99% |
| khalaf–shubah-islamweb | 77,433 | 91.8% | 91.8% | 99.71% | 99.99% |
| khallad–shubah-islamweb | 77,433 | 95.9% | 95.9% | 99.71% | 99.99% |
| ruways–duri-islamweb | 77,433 | 95.4% | 95.5% | 99.79% | 99.99% |
| ruways–susi-islamweb | 77,433 | 91.4% | 91.4% | 99.76% | 99.99% |
| ishaq–shubah-islamweb | 77,433 | 96.4% | 96.4% | 99.76% | 99.99% |
| idris–shubah-islamweb | 77,433 | 96.4% | 96.4% | 99.76% | 99.99% |
| hafs–shubah | 77,433 | 99.2% | 99.2% | 99.86% | 99.99% |
| shubah–hafs-islamweb | 77,433 | 70.9% | 98.8% | 99.86% | 99.99% |
| ruways–ishaq | 77,433 | 90.9% | 91.0% | 99.64% | 99.99% |
| ruways–idris | 77,433 | 90.9% | 91.0% | 99.64% | 99.99% |
| rawh–duri-islamweb | 77,433 | 95.5% | 95.6% | 99.80% | 99.99% |
| rawh–susi-islamweb | 77,433 | 91.3% | 91.4% | 99.77% | 99.99% |
| hafs–ruways | 77,433 | 66.7% | 93.1% | 99.76% | 99.99% |
| shubah–ruways | 77,433 | 66.6% | 93.0% | 99.74% | 99.99% |
| khalaf–ruways | 77,433 | 87.1% | 87.2% | 99.59% | 99.99% |
| khallad–ruways | 77,433 | 90.9% | 91.0% | 99.59% | 99.99% |
| ruways–hafs-islamweb | 77,433 | 93.5% | 93.5% | 99.76% | 99.99% |
| rawh–ishaq | 77,433 | 91.5% | 91.5% | 99.65% | 99.99% |
| rawh–idris | 77,433 | 91.5% | 91.5% | 99.65% | 99.99% |
| hafs–rawh | 77,433 | 67.1% | 93.6% | 99.77% | 99.99% |
| hafs–shubah-islamweb | 77,433 | 70.9% | 98.8% | 99.86% | 99.99% |
| shubah–rawh | 77,433 | 67.0% | 93.6% | 99.75% | 99.99% |
| duri-kisai–ruways | 77,433 | 90.6% | 90.6% | 99.61% | 99.99% |
| khalaf–rawh | 77,433 | 87.7% | 87.7% | 99.59% | 99.99% |
| khallad–rawh | 77,433 | 91.5% | 91.5% | 99.59% | 99.99% |
| abu-al-harith–ruways | 77,433 | 90.8% | 90.8% | 99.61% | 99.99% |
| rawh–hafs-islamweb | 77,433 | 94.0% | 94.0% | 99.77% | 99.99% |
| hafs-islamweb–shubah-islamweb | 77,433 | 99.2% | 99.2% | 99.86% | 99.99% |
| duri-kisai–rawh | 77,433 | 90.8% | 90.8% | 99.62% | 99.99% |
| duri-kisai–duri-islamweb | 77,433 | 92.1% | 92.1% | 99.63% | 99.99% |
| duri-kisai–susi-islamweb | 77,433 | 87.9% | 88.0% | 99.60% | 99.99% |
| abu-al-harith–rawh | 77,433 | 91.2% | 91.2% | 99.62% | 99.99% |
| abu-al-harith–duri-islamweb | 77,433 | 91.7% | 91.8% | 99.63% | 99.99% |
| abu-al-harith–susi-islamweb | 77,433 | 87.6% | 87.6% | 99.60% | 99.99% |
| ruways–shubah-islamweb | 77,433 | 93.4% | 93.4% | 99.74% | 99.99% |
| duri–duri-islamweb | 77,432 | 53.3% | 72.3% | 99.98% | 99.99% |
| duri–susi-islamweb | 77,432 | 50.2% | 68.6% | 99.95% | 99.99% |
| shubah–duri-islamweb | 77,433 | 65.8% | 91.6% | 99.76% | 99.98% |
| shubah–susi-islamweb | 77,433 | 62.2% | 87.4% | 99.73% | 99.98% |
| rawh–shubah-islamweb | 77,433 | 94.0% | 94.0% | 99.75% | 99.98% |
| susi–duri-islamweb | 77,432 | 60.1% | 78.7% | 99.95% | 99.98% |
| susi–susi-islamweb | 77,432 | 62.2% | 82.8% | 99.98% | 99.98% |
| hafs–duri-islamweb | 77,433 | 65.8% | 91.5% | 99.74% | 99.98% |
| hafs–susi-islamweb | 77,433 | 62.2% | 87.4% | 99.71% | 99.98% |
| khalaf–duri-islamweb | 77,433 | 87.0% | 87.0% | 99.60% | 99.98% |
| khalaf–susi-islamweb | 77,433 | 83.0% | 83.0% | 99.57% | 99.98% |
| khallad–duri-islamweb | 77,433 | 90.8% | 90.8% | 99.60% | 99.98% |
| khallad–susi-islamweb | 77,433 | 86.6% | 86.7% | 99.57% | 99.98% |
| hafs-islamweb–duri-islamweb | 77,433 | 91.9% | 91.9% | 99.74% | 99.98% |
| hafs-islamweb–susi-islamweb | 77,433 | 87.7% | 87.8% | 99.71% | 99.98% |
| shubah-islamweb–duri-islamweb | 77,433 | 92.0% | 92.0% | 99.75% | 99.98% |
| shubah-islamweb–susi-islamweb | 77,433 | 87.8% | 87.9% | 99.73% | 99.98% |
| qunbul–duri-islamweb | 77,432 | 86.1% | 86.1% | 99.85% | 99.98% |
| qunbul–susi-islamweb | 77,432 | 82.3% | 82.3% | 99.82% | 99.98% |
| ishaq–duri-islamweb | 77,433 | 91.4% | 91.4% | 99.65% | 99.98% |
| ishaq–susi-islamweb | 77,433 | 87.2% | 87.2% | 99.63% | 99.98% |
| idris–duri-islamweb | 77,433 | 91.4% | 91.4% | 99.65% | 99.98% |
| idris–susi-islamweb | 77,433 | 87.2% | 87.2% | 99.63% | 99.98% |
| bazzi–duri-islamweb | 77,432 | 61.5% | 85.7% | 99.84% | 99.98% |
| bazzi–susi-islamweb | 77,432 | 58.3% | 81.9% | 99.81% | 99.98% |
| bazzi-islamweb–duri-islamweb | 77,432 | 86.2% | 86.2% | 99.84% | 99.98% |
| bazzi-islamweb–susi-islamweb | 77,432 | 82.4% | 82.4% | 99.81% | 99.98% |
| duri–ruways | 77,432 | 51.5% | 69.9% | 99.78% | 99.98% |
| rawh–qalun-islamweb | 77,431 | 97.4% | 97.4% | 99.79% | 99.98% |
| duri–rawh | 77,432 | 51.7% | 70.2% | 99.79% | 99.98% |
| susi–ruways | 77,432 | 57.8% | 75.7% | 99.75% | 99.98% |
| bazzi–rawh | 77,432 | 62.9% | 87.6% | 99.75% | 99.98% |
| rawh–bazzi-islamweb | 77,432 | 88.0% | 88.0% | 99.75% | 99.98% |
| ibn-dhakwan–hisham | 77,431 | 98.9% | 98.9% | 99.94% | 99.98% |
| ruways–qalun-islamweb | 77,431 | 97.0% | 97.0% | 99.77% | 99.98% |
| qalun-islamweb–duri-islamweb | 77,431 | 96.3% | 96.3% | 99.78% | 99.98% |
| qalun-islamweb–susi-islamweb | 77,431 | 92.1% | 92.1% | 99.75% | 99.98% |
| susi–rawh | 77,432 | 57.9% | 75.8% | 99.76% | 99.98% |
| bazzi–ruways | 77,432 | 62.6% | 87.3% | 99.75% | 99.98% |
| qunbul–rawh | 77,432 | 88.0% | 88.0% | 99.75% | 99.98% |
| ruways–bazzi-islamweb | 77,432 | 87.7% | 87.7% | 99.75% | 99.98% |
| warsh–qalun | 77,431 | 85.2% | 87.5% | 99.93% | 99.98% |
| qalun–warsh-islamweb | 77,431 | 27.7% | 72.5% | 99.95% | 99.98% |
| shubah–duri | 77,432 | 70.8% | 74.1% | 99.75% | 99.97% |
| shubah–bazzi | 77,432 | 84.1% | 84.1% | 99.75% | 99.97% |
| shubah–bazzi-islamweb | 77,432 | 60.0% | 83.7% | 99.75% | 99.97% |
| qunbul–duri-kisai | 77,432 | 81.2% | 81.2% | 99.64% | 99.97% |
| qunbul–abu-al-harith | 77,432 | 81.5% | 81.5% | 99.64% | 99.97% |
| qunbul–ruways | 77,432 | 87.9% | 88.0% | 99.74% | 99.97% |
| ibn-wardan–warsh-islamweb | 77,431 | 78.0% | 80.0% | 99.87% | 99.97% |
| ibn-jammaz–warsh-islamweb | 77,431 | 78.0% | 80.0% | 99.87% | 99.97% |
| hafs–qunbul | 77,432 | 60.0% | 83.6% | 99.73% | 99.97% |
| shubah–susi | 77,432 | 72.1% | 72.9% | 99.72% | 99.97% |
| shubah–qunbul | 77,432 | 60.0% | 83.7% | 99.75% | 99.97% |
| duri–duri-kisai | 77,432 | 54.2% | 73.6% | 99.63% | 99.97% |
| duri–abu-al-harith | 77,432 | 54.3% | 73.6% | 99.63% | 99.97% |
| bazzi–duri-kisai | 77,432 | 57.9% | 80.8% | 99.64% | 99.97% |
| bazzi–abu-al-harith | 77,432 | 58.0% | 81.2% | 99.64% | 99.97% |
| qunbul–hafs-islamweb | 77,432 | 84.0% | 84.0% | 99.73% | 99.97% |
| duri-kisai–bazzi-islamweb | 77,432 | 81.2% | 81.2% | 99.63% | 99.97% |
| abu-al-harith–bazzi-islamweb | 77,432 | 81.5% | 81.5% | 99.63% | 99.97% |
| hafs–qalun-islamweb | 77,431 | 67.2% | 93.7% | 99.77% | 99.97% |
| bazzi–qalun-islamweb | 77,431 | 62.9% | 87.7% | 99.78% | 99.97% |
| hafs-islamweb–qalun-islamweb | 77,431 | 94.0% | 94.1% | 99.77% | 99.97% |
| bazzi-islamweb–qalun-islamweb | 77,431 | 88.1% | 88.1% | 99.79% | 99.97% |
| hafs–bazzi | 77,432 | 84.0% | 84.0% | 99.73% | 99.97% |
| hafs–bazzi-islamweb | 77,432 | 60.0% | 83.6% | 99.72% | 99.97% |
| duri–shubah-islamweb | 77,432 | 54.7% | 74.1% | 99.75% | 99.97% |
| susi–duri-kisai | 77,432 | 55.5% | 72.4% | 99.60% | 99.97% |
| susi–abu-al-harith | 77,432 | 55.5% | 72.3% | 99.60% | 99.97% |
| bazzi–hafs-islamweb | 77,432 | 60.0% | 83.6% | 99.73% | 99.97% |
| bazzi–shubah-islamweb | 77,432 | 60.1% | 83.7% | 99.75% | 99.97% |
| hafs-islamweb–bazzi-islamweb | 77,432 | 84.0% | 84.0% | 99.72% | 99.97% |
| shubah-islamweb–bazzi-islamweb | 77,432 | 84.1% | 84.1% | 99.75% | 99.97% |
| qunbul–qalun-islamweb | 77,431 | 88.0% | 88.0% | 99.78% | 99.97% |
| ishaq–qalun-islamweb | 77,431 | 91.5% | 91.6% | 99.67% | 99.97% |
| idris–qalun-islamweb | 77,431 | 91.5% | 91.6% | 99.67% | 99.97% |
| susi–shubah-islamweb | 77,432 | 55.6% | 72.5% | 99.72% | 99.97% |
| bazzi–ishaq | 77,432 | 58.3% | 81.5% | 99.65% | 99.97% |
| bazzi–idris | 77,432 | 58.3% | 81.5% | 99.65% | 99.97% |
| qunbul–khalaf | 77,432 | 77.9% | 78.0% | 99.60% | 99.97% |
| qunbul–khallad | 77,432 | 81.5% | 81.5% | 99.60% | 99.97% |
| qunbul–shubah-islamweb | 77,432 | 84.1% | 84.1% | 99.75% | 99.97% |
| ishaq–bazzi-islamweb | 77,432 | 81.9% | 81.9% | 99.65% | 99.97% |
| idris–bazzi-islamweb | 77,432 | 81.9% | 81.9% | 99.65% | 99.97% |
| shubah–qalun-islamweb | 77,431 | 67.2% | 93.7% | 99.78% | 99.97% |
| qalun–ibn-wardan | 77,431 | 29.9% | 71.2% | 99.84% | 99.97% |
| qalun–ibn-jammaz | 77,431 | 29.8% | 71.2% | 99.84% | 99.97% |
| khalaf–qalun-islamweb | 77,431 | 87.1% | 87.1% | 99.61% | 99.97% |
| khallad–qalun-islamweb | 77,431 | 90.8% | 90.8% | 99.61% | 99.97% |
| hafs–duri | 77,432 | 70.8% | 74.1% | 99.73% | 99.97% |
| duri–bazzi | 77,432 | 57.8% | 61.0% | 99.83% | 99.97% |
| duri–khalaf | 77,432 | 50.8% | 69.3% | 99.59% | 99.97% |
| duri–khallad | 77,432 | 53.4% | 72.7% | 99.59% | 99.97% |
| duri–hafs-islamweb | 77,432 | 54.7% | 74.0% | 99.73% | 99.97% |
| bazzi–khalaf | 77,432 | 55.2% | 77.7% | 99.60% | 99.97% |
| bazzi–khallad | 77,432 | 58.1% | 81.2% | 99.60% | 99.97% |
| qunbul–ishaq | 77,432 | 81.8% | 81.9% | 99.65% | 99.97% |
| qunbul–idris | 77,432 | 81.8% | 81.9% | 99.65% | 99.97% |
| khalaf–bazzi-islamweb | 77,432 | 78.0% | 78.0% | 99.60% | 99.97% |
| khallad–bazzi-islamweb | 77,432 | 81.5% | 81.5% | 99.60% | 99.97% |
| duri-kisai–qalun-islamweb | 77,431 | 91.4% | 91.4% | 99.65% | 99.97% |
| abu-al-harith–qalun-islamweb | 77,431 | 91.8% | 91.8% | 99.65% | 99.97% |
| hafs–susi | 77,432 | 72.0% | 72.8% | 99.70% | 99.97% |
| duri–qunbul | 77,432 | 45.1% | 60.9% | 99.83% | 99.97% |
| duri–ishaq | 77,432 | 53.9% | 73.2% | 99.65% | 99.97% |
| duri–idris | 77,432 | 53.9% | 73.2% | 99.65% | 99.97% |
| susi–bazzi | 77,432 | 66.6% | 67.4% | 99.80% | 99.97% |
| susi–khalaf | 77,432 | 51.8% | 68.1% | 99.56% | 99.97% |
| susi–khallad | 77,432 | 54.6% | 71.4% | 99.56% | 99.97% |
| susi–hafs-islamweb | 77,432 | 55.5% | 72.4% | 99.70% | 99.97% |
| shubah-islamweb–qalun-islamweb | 77,431 | 94.1% | 94.1% | 99.78% | 99.97% |
| duri–bazzi-islamweb | 77,432 | 45.2% | 61.0% | 99.83% | 99.97% |
| susi–qunbul | 77,432 | 51.5% | 66.8% | 99.80% | 99.97% |
| susi–ishaq | 77,432 | 55.1% | 71.9% | 99.62% | 99.97% |
| susi–idris | 77,432 | 55.1% | 71.9% | 99.62% | 99.97% |
| susi–bazzi-islamweb | 77,432 | 51.7% | 66.9% | 99.80% | 99.97% |
| warsh–warsh-islamweb | 77,431 | 33.6% | 82.0% | 99.94% | 99.96% |
| ibn-dhakwan–qalun-islamweb | 77,431 | 93.8% | 93.8% | 99.82% | 99.96% |
| duri–qalun-islamweb | 77,431 | 52.4% | 70.9% | 99.76% | 99.96% |
| susi–qalun-islamweb | 77,431 | 58.5% | 76.5% | 99.73% | 99.96% |
| warsh–ibn-wardan | 77,431 | 27.5% | 65.1% | 99.84% | 99.96% |
| warsh–ibn-jammaz | 77,431 | 27.5% | 65.1% | 99.85% | 99.96% |
| shubah–ibn-dhakwan | 77,431 | 70.3% | 98.1% | 99.76% | 99.96% |
| ibn-dhakwan–duri-kisai | 77,431 | 95.1% | 95.1% | 99.62% | 99.96% |
| ibn-dhakwan–abu-al-harith | 77,431 | 95.5% | 95.5% | 99.62% | 99.96% |
| ibn-dhakwan–duri-islamweb | 77,431 | 91.7% | 91.8% | 99.71% | 99.96% |
| ibn-dhakwan–susi-islamweb | 77,431 | 87.6% | 87.6% | 99.69% | 99.96% |
| hafs–ibn-dhakwan | 77,431 | 70.2% | 97.9% | 99.74% | 99.95% |
| ibn-dhakwan–hafs-islamweb | 77,431 | 98.3% | 98.4% | 99.74% | 99.95% |
| ibn-dhakwan–shubah-islamweb | 77,431 | 98.5% | 98.5% | 99.76% | 99.95% |
| ibn-dhakwan–ruways | 77,431 | 92.9% | 92.9% | 99.74% | 99.95% |
| ibn-dhakwan–khalaf | 77,431 | 91.9% | 91.9% | 99.60% | 99.95% |
| ibn-dhakwan–khallad | 77,431 | 95.9% | 95.9% | 99.60% | 99.95% |
| ibn-dhakwan–rawh | 77,431 | 93.4% | 93.4% | 99.75% | 99.95% |
| qunbul–ibn-dhakwan | 77,431 | 83.8% | 83.8% | 99.75% | 99.95% |
| ibn-dhakwan–ishaq | 77,431 | 96.4% | 96.4% | 99.64% | 99.95% |
| ibn-dhakwan–idris | 77,431 | 96.4% | 96.4% | 99.64% | 99.95% |
| bazzi–ibn-dhakwan | 77,431 | 59.8% | 83.4% | 99.75% | 99.95% |
| ibn-dhakwan–bazzi-islamweb | 77,431 | 83.8% | 83.8% | 99.75% | 99.95% |
| duri–ibn-dhakwan | 77,431 | 54.4% | 73.8% | 99.71% | 99.94% |
| susi–ibn-dhakwan | 77,431 | 55.3% | 72.3% | 99.68% | 99.94% |
| hisham–qalun-islamweb | 77,431 | 93.8% | 93.8% | 99.77% | 99.94% |
| shubah–hisham | 77,431 | 70.2% | 97.9% | 99.71% | 99.93% |
| duri-kisai–hisham | 77,431 | 95.6% | 95.6% | 99.57% | 99.93% |
| hisham–abu-al-harith | 77,431 | 96.0% | 96.0% | 99.57% | 99.93% |
| hisham–duri-islamweb | 77,431 | 92.2% | 92.3% | 99.67% | 99.93% |
| hisham–susi-islamweb | 77,431 | 88.1% | 88.1% | 99.65% | 99.93% |
| hafs–hisham | 77,431 | 70.2% | 97.9% | 99.70% | 99.93% |
| hisham–hafs-islamweb | 77,431 | 98.3% | 98.3% | 99.70% | 99.93% |
| hisham–shubah-islamweb | 77,431 | 98.3% | 98.3% | 99.71% | 99.93% |
| hisham–ruways | 77,431 | 93.0% | 93.0% | 99.69% | 99.93% |
| hisham–khalaf | 77,431 | 91.5% | 91.5% | 99.56% | 99.93% |
| hisham–khallad | 77,431 | 95.5% | 95.6% | 99.55% | 99.93% |
| hisham–rawh | 77,431 | 93.3% | 93.3% | 99.70% | 99.93% |
| qunbul–hisham | 77,431 | 83.7% | 83.8% | 99.71% | 99.93% |
| hisham–ishaq | 77,431 | 96.0% | 96.0% | 99.59% | 99.93% |
| hisham–idris | 77,431 | 96.0% | 96.0% | 99.59% | 99.93% |
| bazzi–hisham | 77,431 | 59.7% | 83.4% | 99.71% | 99.93% |
| hisham–bazzi-islamweb | 77,431 | 83.7% | 83.8% | 99.71% | 99.93% |
| duri–hisham | 77,431 | 54.7% | 74.3% | 99.67% | 99.92% |
| susi–hisham | 77,431 | 55.6% | 72.8% | 99.64% | 99.92% |
| qalun-islamweb–warsh-islamweb | 77,431 | 85.1% | 87.3% | 99.95% | 99.74% |
| rawh–warsh-islamweb | 77,431 | 83.8% | 86.0% | 99.76% | 99.72% |
| ruways–warsh-islamweb | 77,431 | 83.8% | 86.0% | 99.75% | 99.72% |
| warsh-islamweb–duri-islamweb | 77,431 | 84.1% | 86.3% | 99.74% | 99.72% |
| warsh-islamweb–susi-islamweb | 77,431 | 82.3% | 84.5% | 99.77% | 99.72% |
| bazzi-islamweb–warsh-islamweb | 77,431 | 76.0% | 78.0% | 99.75% | 99.72% |
| qunbul–warsh-islamweb | 77,431 | 76.1% | 78.1% | 99.75% | 99.71% |
| ibn-wardan–qalun-islamweb | 77,431 | 88.1% | 88.1% | 99.84% | 99.71% |
| ibn-jammaz–qalun-islamweb | 77,431 | 88.1% | 88.1% | 99.84% | 99.71% |
| ishaq–warsh-islamweb | 77,431 | 88.7% | 91.1% | 99.65% | 99.71% |
| idris–warsh-islamweb | 77,431 | 88.7% | 91.1% | 99.65% | 99.71% |
| hafs–warsh-islamweb | 77,431 | 61.9% | 89.7% | 99.75% | 99.71% |
| shubah–warsh-islamweb | 77,431 | 61.9% | 89.8% | 99.77% | 99.71% |
| bazzi–warsh-islamweb | 77,431 | 53.4% | 77.6% | 99.75% | 99.71% |
| hafs-islamweb–warsh-islamweb | 77,431 | 87.8% | 90.1% | 99.75% | 99.71% |
| ibn-dhakwan–warsh-islamweb | 77,431 | 87.6% | 90.0% | 99.81% | 99.71% |
| qalun–qalun-islamweb | 77,431 | 30.8% | 81.8% | 99.96% | 99.71% |
| khalaf–warsh-islamweb | 77,431 | 84.2% | 86.6% | 99.59% | 99.71% |
| khallad–warsh-islamweb | 77,431 | 88.0% | 90.4% | 99.59% | 99.71% |
| shubah-islamweb–warsh-islamweb | 77,431 | 87.8% | 90.2% | 99.76% | 99.71% |
| duri-kisai–warsh-islamweb | 77,431 | 88.8% | 91.3% | 99.63% | 99.71% |
| abu-al-harith–warsh-islamweb | 77,431 | 88.5% | 90.9% | 99.63% | 99.71% |
| duri–warsh-islamweb | 77,431 | 49.3% | 69.5% | 99.74% | 99.71% |
| susi–warsh-islamweb | 77,431 | 52.2% | 70.3% | 99.76% | 99.70% |
| ibn-dhakwan–ibn-wardan | 77,431 | 83.0% | 83.1% | 99.77% | 99.70% |
| ibn-dhakwan–ibn-jammaz | 77,431 | 83.1% | 83.1% | 99.77% | 99.70% |
| ibn-wardan–duri-islamweb | 77,431 | 85.5% | 85.5% | 99.68% | 99.70% |
| ibn-wardan–susi-islamweb | 77,431 | 84.1% | 84.1% | 99.71% | 99.70% |
| ibn-jammaz–duri-islamweb | 77,431 | 85.5% | 85.5% | 99.69% | 99.70% |
| ibn-jammaz–susi-islamweb | 77,431 | 84.1% | 84.1% | 99.71% | 99.70% |
| shubah–ibn-wardan | 77,431 | 59.1% | 82.8% | 99.70% | 99.70% |
| shubah–ibn-jammaz | 77,431 | 59.1% | 82.8% | 99.70% | 99.70% |
| ibn-wardan–bazzi-islamweb | 77,431 | 94.7% | 94.7% | 99.71% | 99.70% |
| ibn-jammaz–bazzi-islamweb | 77,431 | 94.7% | 94.7% | 99.71% | 99.70% |
| warsh–qalun-islamweb | 77,431 | 27.6% | 72.3% | 99.91% | 99.70% |
| qunbul–ibn-wardan | 77,431 | 94.8% | 94.8% | 99.71% | 99.70% |
| qunbul–ibn-jammaz | 77,431 | 94.8% | 94.8% | 99.71% | 99.70% |
| bazzi–ibn-wardan | 77,431 | 68.1% | 94.2% | 99.71% | 99.70% |
| bazzi–ibn-jammaz | 77,431 | 68.0% | 94.2% | 99.71% | 99.70% |
| ibn-wardan–rawh | 77,431 | 86.9% | 86.9% | 99.72% | 99.70% |
| ibn-wardan–shubah-islamweb | 77,431 | 83.2% | 83.2% | 99.69% | 99.70% |
| ibn-jammaz–rawh | 77,431 | 86.9% | 86.9% | 99.72% | 99.70% |
| ibn-jammaz–shubah-islamweb | 77,431 | 83.2% | 83.2% | 99.69% | 99.70% |
| duri-kisai–ibn-wardan | 77,431 | 80.8% | 80.8% | 99.56% | 99.70% |
| duri-kisai–ibn-jammaz | 77,431 | 80.8% | 80.9% | 99.56% | 99.70% |
| abu-al-harith–ibn-wardan | 77,431 | 81.2% | 81.2% | 99.56% | 99.70% |
| abu-al-harith–ibn-jammaz | 77,431 | 81.2% | 81.2% | 99.56% | 99.70% |
| ibn-wardan–ruways | 77,431 | 86.7% | 86.7% | 99.71% | 99.70% |
| ibn-wardan–ishaq | 77,431 | 80.8% | 80.9% | 99.58% | 99.70% |
| ibn-wardan–idris | 77,431 | 80.8% | 80.9% | 99.58% | 99.70% |
| ibn-jammaz–ruways | 77,431 | 86.7% | 86.7% | 99.71% | 99.70% |
| ibn-jammaz–ishaq | 77,431 | 80.8% | 80.9% | 99.58% | 99.70% |
| ibn-jammaz–idris | 77,431 | 80.8% | 80.9% | 99.58% | 99.70% |
| hafs–ibn-wardan | 77,431 | 59.2% | 82.8% | 99.68% | 99.70% |
| hafs–ibn-jammaz | 77,431 | 59.2% | 82.9% | 99.68% | 99.70% |
| duri–ibn-wardan | 77,431 | 45.0% | 60.7% | 99.68% | 99.70% |
| duri–ibn-jammaz | 77,431 | 45.0% | 60.7% | 99.68% | 99.70% |
| ibn-wardan–hafs-islamweb | 77,431 | 83.2% | 83.2% | 99.68% | 99.70% |
| ibn-jammaz–hafs-islamweb | 77,431 | 83.2% | 83.3% | 99.68% | 99.70% |
| qalun–rawh | 77,431 | 30.3% | 79.7% | 99.77% | 99.69% |
| susi–ibn-wardan | 77,431 | 53.1% | 68.4% | 99.71% | 99.69% |
| susi–ibn-jammaz | 77,431 | 53.1% | 68.4% | 99.71% | 99.69% |
| qalun–ruways | 77,431 | 30.1% | 79.3% | 99.76% | 99.69% |
| qalun–duri-islamweb | 77,431 | 30.0% | 79.4% | 99.75% | 99.69% |
| qalun–susi-islamweb | 77,431 | 28.7% | 75.7% | 99.72% | 99.69% |
| khalaf–ibn-wardan | 77,431 | 77.2% | 77.2% | 99.53% | 99.69% |
| khalaf–ibn-jammaz | 77,431 | 77.2% | 77.2% | 99.53% | 99.69% |
| khallad–ibn-wardan | 77,431 | 80.6% | 80.6% | 99.53% | 99.69% |
| khallad–ibn-jammaz | 77,431 | 80.6% | 80.6% | 99.53% | 99.69% |
| qalun–bazzi-islamweb | 77,431 | 29.5% | 70.7% | 99.76% | 99.69% |
| qalun–qunbul | 77,431 | 29.4% | 70.6% | 99.76% | 99.69% |
| qalun–ishaq | 77,431 | 27.9% | 75.0% | 99.66% | 99.69% |
| qalun–idris | 77,431 | 27.9% | 75.0% | 99.66% | 99.69% |
| hafs–qalun | 77,431 | 40.4% | 77.0% | 99.76% | 99.69% |
| shubah–qalun | 77,431 | 40.5% | 77.0% | 99.77% | 99.69% |
| qalun–bazzi | 77,431 | 41.5% | 71.2% | 99.76% | 99.69% |
| qalun–hafs-islamweb | 77,431 | 28.6% | 76.6% | 99.76% | 99.69% |
| hisham–warsh-islamweb | 77,431 | 87.5% | 89.9% | 99.76% | 99.69% |
| qalun–ibn-dhakwan | 77,431 | 28.4% | 76.4% | 99.81% | 99.69% |
| qalun–duri | 77,431 | 36.8% | 78.6% | 99.75% | 99.69% |
| qalun–khalaf | 77,431 | 26.7% | 72.4% | 99.60% | 99.69% |
| qalun–khallad | 77,431 | 27.8% | 74.3% | 99.60% | 99.69% |
| qalun–shubah-islamweb | 77,431 | 28.6% | 76.6% | 99.77% | 99.69% |
| qalun–susi | 77,431 | 42.6% | 84.8% | 99.72% | 99.68% |
| qalun–duri-kisai | 77,431 | 28.0% | 75.0% | 99.64% | 99.68% |
| qalun–abu-al-harith | 77,431 | 28.0% | 75.3% | 99.64% | 99.68% |
| warsh–rawh | 77,431 | 27.7% | 71.3% | 99.71% | 99.68% |
| warsh–ruways | 77,431 | 27.6% | 71.1% | 99.70% | 99.68% |
| warsh–duri-islamweb | 77,431 | 27.4% | 71.3% | 99.70% | 99.68% |
| warsh–susi-islamweb | 77,431 | 26.8% | 69.5% | 99.73% | 99.68% |
| warsh–bazzi-islamweb | 77,431 | 26.8% | 63.4% | 99.70% | 99.68% |
| warsh–qunbul | 77,431 | 26.8% | 63.5% | 99.70% | 99.68% |
| warsh–ishaq | 77,431 | 29.6% | 75.5% | 99.60% | 99.68% |
| warsh–idris | 77,431 | 29.6% | 75.5% | 99.60% | 99.68% |
| hisham–ibn-wardan | 77,431 | 83.0% | 83.0% | 99.72% | 99.68% |
| hisham–ibn-jammaz | 77,431 | 83.0% | 83.1% | 99.72% | 99.68% |
| hafs–warsh | 77,431 | 41.3% | 75.6% | 99.70% | 99.68% |
| shubah–warsh | 77,431 | 41.4% | 75.6% | 99.71% | 99.68% |
| warsh–bazzi | 77,431 | 37.2% | 63.9% | 99.71% | 99.68% |
| warsh–hafs-islamweb | 77,431 | 29.4% | 75.2% | 99.70% | 99.68% |
| warsh–ibn-dhakwan | 77,431 | 29.2% | 75.0% | 99.75% | 99.68% |
| warsh–duri | 77,431 | 37.8% | 76.4% | 99.70% | 99.67% |
| warsh–khalaf | 77,431 | 28.3% | 72.8% | 99.54% | 99.67% |
| warsh–khallad | 77,431 | 29.5% | 74.9% | 99.54% | 99.67% |
| warsh–shubah-islamweb | 77,431 | 29.4% | 75.2% | 99.71% | 99.67% |
| warsh–susi | 77,431 | 39.2% | 78.2% | 99.72% | 99.67% |
| warsh–duri-kisai | 77,431 | 29.5% | 75.3% | 99.58% | 99.67% |
| warsh–abu-al-harith | 77,431 | 29.5% | 75.2% | 99.58% | 99.67% |
| qalun–hisham | 77,431 | 28.5% | 76.3% | 99.76% | 99.66% |
| warsh–hisham | 77,431 | 29.3% | 74.9% | 99.71% | 99.65% |

Rasm agreement never drops below 99.5%: the riwāyāt are one text. Spelling agreement is far lower because the packages were typeset in different years with different conventions — which is what the `folded` and `pointed` columns strip away.

## Where the riwāyāt genuinely disagree

Three things can differ once spelling, vowelling and pointing are set aside: the letters, the word boundaries, and whether a word is there at all. Together they account for 157 of 77,434 words. A fourth kind is listed with them and counted apart: 197 words where the disagreement is only about whether an ā sits on the line or above it.

| kind | count | status | what it means |
|---|---|---|---|
| letters differ | 120 | `rasm_variant` | a letter one codex has on the line and another does not — 111 of them one letter more, 9 one letter for another |
| the ā is placed differently | 197 | `alif_variant` | one skeleton once every ā is spelled out; the two hands disagree about which ā to write on the line |
| boundaries differ | 20 events | `word_boundary` | one source prints two words as one |
| word absent | 2 | `partial` | a riwāyah does not have the word at all |

### Letters — rasm disagreements

120 words where the riwāyāt disagree about the letters on the line, after dots, hamzah, vowelling and the ā have all been set aside. These are the differences the sources can be trusted on: they split the riwāyāt 34 different ways — by miṣr, not by publisher — and they are the khilāf the rasm literature names. All 120 are listed below, grouped by what the difference *is*. Machine-readable: [`rasm-variants.md`](rasm-variants.md), [`differences.csv`](../differences.csv).

#### One skeleton, one letter more

111 of the 120. Both sides write the same letters in the same order and one side writes a letter the other does not: `ٮرٮد`/`ٮرٮدد` — يَرۡتَدَّ against يَرۡتَدِدۡ at 5:54 — or `ٮسٮهى`/`ٮسٮهٮه`, تَشۡتَهِي against تَشۡتَهِيهِ at 43:71. Nothing is replaced; the skeletons nest.

| word id | sūrah:āyah | rasm on each side | as printed |
|---|---|---|---|
| 1142 | 2:72 | `ڡادرٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ڡادراٮم` ibn-wardan,ibn-jammaz | **فَٱدَّٰرَٰءۡتُمۡ** hafs,shubah  ·  **فَٱدَّٰرَٰءۡتُمُۥ** bazzi  ·  **فَادَّٰرَٰءْتُمْ** qalun  ·  **فَادَّٰرْٔتُمْ** warsh  ·  **فَاَدَّٰرَٰءۡتُمۡ** duri  ·  **فَاَدَّٰرَٰتُمۡ** susi  ·  **فَٱدَّٰرَٰءۡتُمُۥ** qunbul,bazzi-islamweb  ·  **فَٱدَّٰرَٰءۡتُمۡ** ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb  ·  **فَٱدَّٰرَاتُمُۥ** ibn-wardan,ibn-jammaz  ·  **فَٱدَّٰرَٰتُمۡ** susi-islamweb |
| 2052 | 2:116 | `وڡالوا` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ڡالوا` ibn-dhakwan,hisham | **وَقَالُواْ** hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **قَالُواْ** ibn-dhakwan,hisham  ·  **وَّقَالُواْ** khalaf |
| 2188 | 2:124 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمَ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمَ** qalun  ·  **إِبْرَٰهِـيمَ** warsh  ·  **إِبۡرَٰهَٰمَ** hisham |
| 2214 | 2:125 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb  ·  **إِبۡرَٰهِيمَ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمَ** qalun,warsh  ·  **إِبۡرَٰهِـۧم** susi,susi-islamweb  ·  **إِبۡرَٰهَٰمَ** hisham |
| 2218 | 2:125 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمَ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمَ** qalun,warsh  ·  **إِبۡرَٰهَٰمَ** hisham |
| 2229 | 2:126 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمُ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمُ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمُ** qalun,warsh  ·  **إِبۡرَٰهَٰمُ** hisham |
| 2259 | 2:127 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمُ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمُ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمُ** qalun,warsh  ·  **إِبۡرَٰهَٰمُ** hisham |
| 2308 | 2:130 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمَ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمَ** qalun,warsh  ·  **إِبۡرَٰهَٰمَ** hisham |
| 2331 | 2:132 | `ووصى` hafs,shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  `واوصى` qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb | **وَوَصَّىٰ** hafs,shubah,bazzi,duri,susi  ·  **وَأَوْصَىٰ** qalun  ·  **وَأَوْصٜىٰ** warsh  ·  **وَوَصَّىٰ** qunbul,ruways,rawh,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **وَأَوۡصَىٰ** ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb  ·  **وَوَصّٜىٰ** duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris  ·  **وَأَوۡصٜىٰ** warsh-islamweb |
| 2333 | 2:132 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمُ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمُ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمُ** qalun,warsh  ·  **إِبۡرَٰهَٰمُ** hisham |
| 2366 | 2:133 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمَ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمَ** qalun,warsh  ·  **إِبۡرَٰهَٰمَ** hisham |
| 2398 | 2:135 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمَ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمَ** qalun,warsh  ·  **إِبۡرَٰهَٰمَ** hisham |
| 2413 | 2:136 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمَ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمَ** qalun,warsh  ·  **إِبۡرَٰهَٰمَ** hisham |
| 2481 | 2:140 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمَ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمَ** qalun,warsh  ·  **إِبۡرَٰهَٰمَ** hisham |
| 5278 | 2:258 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمَ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمَ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمَ** qalun,warsh  ·  **إِبۡرَٰهَٰمَ** hisham |
| 5287 | 2:258 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمُ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمُ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمُ** qalun,warsh  ·  **إِبۡرَٰهَٰمُ** hisham |
| 5297 | 2:258 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمُ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمُ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمُ** qalun,warsh  ·  **إِبۡرَٰهَٰمُ** hisham |
| 5385 | 2:260 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِـۧمُ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **إِبۡرَٰهِيمُ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **إِبْرَٰهِيمُ** qalun,warsh  ·  **إِبۡرَٰهَٰمُ** hisham |
| 6026 | 2:283 | `اوٮمں` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اوٮٮمں` ibn-wardan,ibn-jammaz | **ٱؤۡتُمِنَ** hafs,shubah,bazzi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb  ·  **ࡴ࢈ؤْتُمِنَ** qalun  ·  **ࡴ࢈وتُمِنَ** warsh  ·  **اِ۟ؤۡتُمِنَ** duri  ·  **ࡵ࢈وتُمِنَ** susi  ·  **ٱ۬وۧتُمِنَ** ibn-wardan,ibn-jammaz  ·  **ٱوتُمِنَ** warsh-islamweb,susi-islamweb |
| 8353 | 3:133 | `وسارعوا` hafs,shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  `سارعوا` qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb | **وَسَارِعُوٓاْ** hafs,shubah,duri,qunbul,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb  ·  **وَسَارِعُواْ** bazzi,susi,ruways,rawh,duri-islamweb,susi-islamweb  ·  **سَارِعُواْ** qalun,ibn-wardan,ibn-jammaz,qalun-islamweb  ·  **سَارِعُوٓاْ** warsh,ibn-dhakwan,hisham,warsh-islamweb  ·  **وَسٜارِعُوٓاْ** duri-kisai |
| 8851 | 3:158 | `لالى` hafs,shubah,bazzi,qalun,warsh,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `لاالى` duri,susi | **لَإِلَى** hafs,shubah,bazzi,qalun,warsh,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **لَإِاْلَى** duri,susi |
| 9333 | 3:184 | `والرٮر` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `وٮالرٮر` ibn-dhakwan,hisham | **وَٱلزُّبُرِ** hafs,shubah,bazzi  ·  **وَالزُّبُرِ** qalun,warsh  ·  **وَاَلزُّبُرِ** duri  ·  **وَࡱلزُّبُرِ** susi  ·  **وَٱلزُّبُرِ** qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **وَبِٱلزُّبُرِ** ibn-dhakwan,hisham |
| 9334 | 3:184 | `والكٮٮ` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `وٮالكٮٮ` hisham | **وَٱلۡكِتَٰبِ** hafs,shubah,bazzi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **وَالْكِتَٰبِ** qalun,warsh  ·  **وَاَلۡكِتَٰبِ** duri  ·  **وَࡱلۡكِتَٰبِ** susi  ·  **وَبِٱلۡكِتَٰبِ** hisham |
| 11119 | 4:66 | `ڡلٮل` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ڡلٮلا` ibn-dhakwan,hisham | **قَلِيلࣱ** hafs,shubah,bazzi,qalun,warsh,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **قَلِيلٞ** duri  ·  **قَلِيلاࣰ** ibn-dhakwan,hisham |
| 14726 | 5:53 | `وٮڡول` hafs,shubah,duri,susi,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  `ٮڡول` bazzi,qalun,warsh,qunbul,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb | **وَيَقُولُ** hafs,shubah,duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **يَقُولُ** bazzi,qalun,warsh,qunbul,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **وَيَقُولَ** duri,susi,ruways,rawh,duri-islamweb,susi-islamweb |
| 14745 | 5:54 | `ٮرٮد` hafs,shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  `ٮرٮدد` qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb | **يَرۡتَدَّ** hafs,shubah,bazzi,duri,susi  ·  **يَّرْتَدِدْ** qalun,warsh  ·  **يَرۡتَدَّ** qunbul,duri-kisai,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **يَرۡتَدِدۡ** ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb  ·  **يَّرۡتَدَّ** khalaf |
| 16667 | 6:32 | `وللدار` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ولدار` ibn-dhakwan,hisham | **وَلَلدَّارُ** hafs,shubah,bazzi,qalun,warsh,duri,susi  ·  **وَلَلدَّارُ** qunbul,duri-kisai,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **وَلَدَارُ** ibn-dhakwan,hisham  ·  **وَّلَلدَّارُ** khalaf |
| 17215 | 6:63 | `اٮحٮٮا` hafs,shubah,duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  `اٮحٮٮٮا` bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,ruways,rawh,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb | **أَنجَىٰنَا** hafs,shubah,hafs-islamweb,shubah-islamweb  ·  **أَنجَيۡتَنَا** bazzi,duri,susi,qunbul,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,ruways,rawh,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **أَنجَيْتَنَا** qalun  ·  **ࡰنجَيْتَنَا** warsh  ·  **أَنجٜىٰنَا** duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris  ·  **ࡰنجَيۡتَنَا** warsh-islamweb |
| 18334 | 6:124 | `رسالٮه` hafs,bazzi,qunbul,hafs-islamweb,bazzi-islamweb  ·  `رسلٮه` shubah,qalun,warsh,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb | **رِسَالَتَهُۥ** hafs,bazzi,qunbul,hafs-islamweb,bazzi-islamweb  ·  **رِسَٰلَٰتِهِۦ** shubah,qalun,warsh,duri,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb  ·  **رِّسَٰلَٰتِهِۦ** susi  ·  **رِّسَٰلَٰتِهِۦ** susi-islamweb |
| 19256 | 7:3 | `ٮدكروں` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮٮدكروں` ibn-dhakwan,hisham | **تَذَكَّرُونَ** hafs  ·  **تَذَّكَّرُونَ** shubah,bazzi,qalun,warsh,duri,susi  ·  **تَذَّكَّرُونَ** qunbul,ibn-wardan,ibn-jammaz,ruways,rawh,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **يَتَذَكَّرُونَ** ibn-dhakwan,hisham  ·  **تَذَكَّرُونَ** duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb |
| 19696 | 7:34 | `ٮسٮاحروں` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `ٮسٮحروں` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **يَسۡتَأۡخِرُونَ** hafs,shubah,bazzi,duri,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb  ·  **يَسْتَـْٔخِرُونَ** qalun  ·  **يَسْتَٰخِرُونَ** warsh  ·  **يَسۡتَاخِرُونَ** susi,susi-islamweb  ·  **يَسۡتَٰخِرُونَ** ibn-wardan,ibn-jammaz,warsh-islamweb |
| 19884 | 7:43 | `وما` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ما` ibn-dhakwan,hisham | **وَمَا** hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **مَا** ibn-dhakwan,hisham |
| 20454 | 7:75 | `ڡال` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `وڡال` ibn-dhakwan,hisham | **قَالَ** hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **وَقَالَ** ibn-dhakwan,hisham |
| 21416 | 7:144 | `ٮرسلٮى` hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  `ٮرسالٮى` bazzi,qalun,warsh,qunbul,ibn-wardan,ibn-jammaz,rawh,bazzi-islamweb,qalun-islamweb,warsh-islamweb | **بِرِسَٰلَٰتِي** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **بِرِسَالَتِي** bazzi,qunbul,ibn-wardan,ibn-jammaz,rawh,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **بِرِسَالَتِے** qalun,warsh |
| 23009 | 8:32 | `اٮٮٮا` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮٮٮٮا` ibn-wardan,ibn-jammaz | **ٱئۡتِنَا** hafs,shubah,bazzi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb  ·  **ࡴٜئْتِنَا** qalun  ·  **ࡴٜيتِنَا** warsh  ·  **اِ۪ئۡتِنَا** duri  ·  **ࡵٜيتِنَا** susi  ·  **ٱٜيۧتِنَا** ibn-wardan,ibn-jammaz  ·  **ٱيتِنَا** warsh-islamweb,susi-islamweb |
| 23200 | 8:42 | `حى` hafs,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,hafs-islamweb,duri-islamweb,susi-islamweb  ·  `حٮى` shubah,bazzi,qalun,warsh,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb | **حَيَّ** hafs,duri,susi  ·  **حَـِۧيَ** shubah,bazzi  ·  **حَـۑِيَ** qalun  ·  **حَيِيَ** warsh  ·  **حَيَّ** qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,hafs-islamweb,duri-islamweb,susi-islamweb  ·  **حَـِۧيَ** ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb |
| 23547 | 8:64 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰأَيُّهَا** qunbul,ibn-wardan,ibn-jammaz,ruways,rawh,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **يَٰٓأَيُّهَا** ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,warsh-islamweb  ·  **يَّٰٓأَيُّهَا** khalaf |
| 23555 | 8:65 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰأَيُّهَا** qunbul,ibn-wardan,ibn-jammaz,ruways,rawh,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **يَٰٓأَيُّهَا** ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,warsh-islamweb |
| 23648 | 8:70 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰأَيُّهَا** qunbul,ibn-wardan,ibn-jammaz,ruways,rawh,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **يَٰٓأَيُّهَا** ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,warsh-islamweb  ·  **يَّٰٓأَيُّهَا** khalaf |
| 24700 | 9:47 | `ولاوصعوا` hafs,shubah,bazzi,qalun,warsh,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ولااوصعوا` duri,susi | **وَلَأَوۡضَعُواْ** hafs,shubah,bazzi,qunbul,ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **وَلَأَوْضَعُواْ** qalun,warsh  ·  **وَلَأَاْوۡضَعُواْ** duri,susi  ·  **وَّلَأَوۡضَعُواْ** khalaf |
| 25163 | 9:73 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,warsh-islamweb  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh,qalun-islamweb,duri-islamweb,susi-islamweb |
| 25793 | 9:107 | `والدٮں` hafs,shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  `الدٮں` qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb | **وَٱلَّذِينَ** hafs,shubah,bazzi  ·  **ࡴ۬لذِينَ** qalun,warsh  ·  **وَاَلَّذِينَ** duri  ·  **وَࡱلَّذِينَ** susi  ·  **وَٱلَّذِينَ** qunbul,duri-kisai,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **ٱلَّذِينَ** ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb  ·  **وَّٱلَّذِينَ** khalaf |
| 26686 | 10:22 | `ٮسٮركم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮٮسركم` ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz | **يُسَيِّرُكُمۡ** hafs,shubah,duri,susi  ·  **يُسَيِّرُكُمُۥ** bazzi  ·  **يُسَيِّرُكُمْ** qalun,warsh  ·  **يُسَيِّرُكُمُۥ** qunbul,bazzi-islamweb  ·  **يَنشُرُكُمۡ** ibn-dhakwan,hisham  ·  **يُسَيِّرُكُمۡ** duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **يَنشُرُكُمُۥ** ibn-wardan,ibn-jammaz |
| 31777 | 12:110 | `ڡٮحى` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ڡٮٮحى` qalun,warsh | **فَنُجِّيَ** hafs,shubah  ·  **فَنُـۨجِي** bazzi,duri,susi,khallad,susi-islamweb  ·  **فَنُنجِے** qalun,warsh  ·  **فَنُۨجِي** qunbul,duri-kisai,khalaf,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq,idris,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb  ·  **فَنُجِّيَ** ibn-dhakwan,hisham,ruways,rawh,hafs-islamweb,shubah-islamweb |
| 33263 | 14:35 | `اٮرهٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮرهم` hisham | **إِبۡرَٰهِيمُ** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **إِبْرَٰهِيمُ** qalun,warsh  ·  **إِبۡرَٰهَٰمُ** hisham |
| 33305 | 14:37 | `اڡده` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اڡٮده` hisham | **أَفۡـِٔدَةࣰ** hafs,shubah,bazzi,susi  ·  **أَفْـِٕدَةࣰ** qalun  ·  **ࡰفْـِٕدَةࣰ** warsh  ·  **أَفۡـِٔدَةٗ** duri  ·  **أَفۡـِٔدَةࣰ** qunbul,ibn-dhakwan,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **أَفۡـِٔـۧدَةࣰ** hisham  ·  **ࡰفۡـِٔدَةࣰ** warsh-islamweb |
| 36085 | 17:7 | `لٮسوا` hafs,shubah,bazzi,qalun,warsh,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `لٮس‍وا` duri,susi | **لِيَسُـُٔواْ** hafs,bazzi,qalun,warsh  ·  **لِيَسُوٓأَ** shubah,ibn-dhakwan,hisham,khalaf,khallad,ishaq,idris,shubah-islamweb  ·  **لِيَسُ‍ُٔواْ** duri,susi  ·  **لِيَسُـࣳٓـُٔواْ** qunbul,ibn-wardan,ibn-jammaz,ruways,rawh,hafs-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **لِنَسُوٓأَ** duri-kisai,abu-al-harith |
| 37273 | 17:93 | `ڡل` hafs,shubah,qalun,warsh,duri,susi,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ڡال` bazzi,qunbul,ibn-dhakwan,hisham,bazzi-islamweb | **قُلۡ** hafs,shubah,duri,susi,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **قَالَ** bazzi,qunbul,ibn-dhakwan,hisham,bazzi-islamweb  ·  **قُلْ** qalun,warsh |
| 38135 | 18:36 | `مٮها` hafs,shubah,duri,susi,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  `مٮهما` bazzi,qalun,warsh,qunbul,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb | **مِّنۡهَا** hafs,shubah,duri,susi  ·  **مِّنۡهُمَا** bazzi  ·  **مِّنْهُمَا** qalun,warsh  ·  **مِّنۡهُمَا** qunbul,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **مِّنۡهَا** duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb |
| 38936 | 18:95 | `مكٮى` hafs,shubah,qalun,warsh,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `مكٮٮى` bazzi,qunbul,bazzi-islamweb | **مَكَّنِّي** hafs,shubah,duri,susi  ·  **مَكَّنَنِي** bazzi  ·  **مَكَّنِّے** qalun,warsh  ·  **مَكَّنَنِي** qunbul,bazzi-islamweb  ·  **مَكَّنِّي** ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb |
| 38946 | 18:96 | `اٮوٮى` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮٮوٮى` shubah-islamweb | **ءَاتُونِي** hafs,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **ٱءۡتُونِي** shubah  ·  **ءَاتُونِے** qalun  ·  **اٰتُونِے** warsh  ·  **ٱئۡتُونِي** shubah-islamweb  ·  **اٰتُونِي** warsh-islamweb |
| 38961 | 18:96 | `اٮوٮى` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮٮوٮى` khalaf,khallad,shubah-islamweb | **ءَاتُونِيٓ** hafs,duri,ibn-dhakwan,duri-kisai,hisham,abu-al-harith,ishaq,idris,hafs-islamweb,warsh-islamweb  ·  **ٱءۡتُونِيٓ** shubah  ·  **ءَاتُونِي** bazzi,susi,qunbul,ibn-wardan,ibn-jammaz,ruways,rawh,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **ءَاتُونِے** qalun  ·  **ءَاتُونِےٓ** warsh  ·  **ٱئۡتُونِيٓ** khalaf,khallad,shubah-islamweb |
| 39298 | 19:19 | `لاهٮ` hafs,shubah,bazzi,qalun,warsh,duri,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `لاٮهٮ` susi | **لِأَهَبَ** hafs,shubah,bazzi,qalun,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb  ·  **لِاَهَبَ** warsh  ·  **لِاَ۬هَبَ** duri  ·  **لِاَۧهَبَ** susi  ·  **لِاَ۬هَبَ** ruways,rawh,warsh-islamweb,duri-islamweb,susi-islamweb |
| 41131 | 20:112 | `ٮحاڡ` hafs,shubah,qalun,warsh,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮحڡ` bazzi,qunbul,bazzi-islamweb | **يَخَافُ** hafs,shubah,qalun,warsh,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **يَخَفۡ** bazzi,qunbul,bazzi-islamweb |
| 41455 | 21:4 | `ڡال` hafs,duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb  ·  `ڡل` shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,ruways,rawh,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb | **قَالَ** hafs,duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb  ·  **قُل** shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,ruways,rawh,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb |
| 41720 | 21:30 | `اولم` hafs,shubah,qalun,warsh,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `الم` bazzi,qunbul,bazzi-islamweb | **أَوَلَمۡ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **أَلَمۡ** bazzi,qunbul,bazzi-islamweb  ·  **أَوَلَمْ** qalun,warsh |
| 42341 | 21:88 | `ٮحى` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮٮحى` qalun,warsh | **نُـۨجِي** hafs,bazzi,duri,susi,qunbul,duri-kisai,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **نُجِّي** shubah  ·  **نُنجِے** qalun,warsh  ·  **نُجِّي** ibn-dhakwan,hisham,shubah-islamweb  ·  **نُۨجِي** khalaf |
| 44635 | 23:87 | `لله` hafs,shubah,bazzi,qalun,warsh,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  `الله` duri,susi,ruways,rawh,duri-islamweb,susi-islamweb | **لِلَّهِ** hafs,shubah,bazzi  ·  **لِلهِ** qalun,warsh  ·  **اَ۬للَّهُ** duri  ·  **ࡱ۬للَّهُ** susi  ·  **لِلَّهِ** qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **ٱللَّهُ** ruways,rawh,duri-islamweb,susi-islamweb |
| 44654 | 23:89 | `لله` hafs,shubah,bazzi,qalun,warsh,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  `الله` duri,susi,ruways,rawh,duri-islamweb,susi-islamweb | **لِلَّهِ** hafs,shubah,bazzi  ·  **لِلهِ** qalun,warsh  ·  **اَ۬للَّهُ** duri  ·  **ࡱ۬للَّهُ** susi  ·  **لِلَّهِ** qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **ٱللَّهُ** ruways,rawh,duri-islamweb,susi-islamweb |
| 44847 | 23:112 | `ڡل` hafs,shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `ڡال` qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,warsh-islamweb | **قَٰلَ** hafs,shubah,duri,susi,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **قُلۡ** bazzi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,bazzi-islamweb  ·  **قَالَ** qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,warsh-islamweb |
| 44862 | 23:114 | `ڡل` hafs,shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `ڡال` qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,warsh-islamweb | **قَٰلَ** hafs,shubah,bazzi,duri,susi,qunbul,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **قَالَ** qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,warsh-islamweb  ·  **قُلۡ** duri-kisai,khalaf,khallad,abu-al-harith |
| 46555 | 25:25 | `وٮرل` hafs,shubah,qalun,warsh,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `وٮٮرل` bazzi,qunbul,bazzi-islamweb | **وَنُزِّلَ** hafs,shubah,qalun,warsh,duri,susi  ·  **وَنُنزِلُ** bazzi,qunbul,bazzi-islamweb  ·  **وَنُزِّلَ** ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb |
| 47194 | 26:10 | `اٮٮ` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮٮٮ` ibn-wardan,ibn-jammaz | **ٱئۡتِ** hafs,shubah,bazzi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb  ·  **ࡴٜئْتِ** qalun  ·  **ࡴٜيتِ** warsh  ·  **اِ۪ئۡتِ** duri  ·  **ࡵٜيتِ** susi  ·  **ٱٜيۧتِ** ibn-wardan,ibn-jammaz  ·  **ٱيتِ** warsh-islamweb,susi-islamweb |
| 47607 | 26:75 | `اڡرٮٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اڡراٮٮم` qalun-islamweb | **أَفَرَءَيۡتُم** hafs,shubah,duri,susi,ibn-dhakwan,hisham,khalaf,khallad,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,duri-islamweb,susi-islamweb  ·  **أَفَرَءَيۡتُمُۥ** bazzi,qunbul,bazzi-islamweb  ·  **أَفَرَٰ۬يْتُم** qalun  ·  **أَفَرَٰٓيْتُم** warsh  ·  **أَفَرَيۡتُم** duri-kisai,abu-al-harith  ·  **أَفَرَࢇيۡتُمُۥ** ibn-wardan,ibn-jammaz  ·  **أَفَرَا۬يۡتُم** qalun-islamweb  ·  **أَفَرَٰٓيۡتُم** warsh-islamweb |
| 48694 | 27:21 | `لٮاٮٮٮى` hafs,shubah,qalun,warsh,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `لٮاٮٮٮٮى` bazzi,qunbul,bazzi-islamweb | **لَيَأۡتِيَنِّي** hafs,shubah,duri  ·  **لَيَأۡتِيَنَّنِي** bazzi  ·  **لَيَأْتِيَنِّے** qalun  ·  **لَيَاتِيَنِّے** warsh  ·  **لَيَاتِيَنِّي** susi  ·  **لَيَأۡتِيَنَّنِي** qunbul,bazzi-islamweb  ·  **لَيَأۡتِيَنِّي** ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,duri-islamweb  ·  **لَيَاتِيَنِّي** ibn-wardan,ibn-jammaz,warsh-islamweb,susi-islamweb |
| 48852 | 27:36 | `اٮٮں` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮٮٮى` qalun,warsh | **ءَاتَىٰنِۦَ** hafs,duri,susi,ibn-wardan,ibn-jammaz,ruways,hafs-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **ءَاتَىٰنِ** shubah,bazzi,qunbul,ibn-dhakwan,hisham,khalaf,khallad,rawh,ishaq,idris,shubah-islamweb,bazzi-islamweb  ·  **ءَاتَيٰنِࣉَ** qalun  ·  **ءَاتٜيٰنِࣉَ** warsh  ·  **ءَاتٜىٰنِ** duri-kisai,abu-al-harith  ·  **ءَاتٜىٰنِۦَ** warsh-islamweb |
| 50187 | 28:37 | `وڡال` hafs,shubah,qalun,warsh,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ڡال` bazzi,qunbul,bazzi-islamweb | **وَقَالَ** hafs,shubah,qalun,warsh,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **قَالَ** bazzi,qunbul,bazzi-islamweb |
| 50378 | 28:48 | `سحراں` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `سحرں` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **سِحۡرَانِ** hafs,shubah,duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **سَٰحِرَانِ** bazzi,duri,susi,qunbul,ibn-dhakwan,hisham,ruways,rawh,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **سَٰحِرَٰنِ** qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb |
| 52070 | 30:8 | `ٮلڡاى` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮلڡا` qalun,warsh,ibn-wardan,ibn-jammaz | **بِلِقَآيِٕ** hafs,shubah,bazzi,duri,susi  ·  **بِلِقَآءِ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **بِلِقَآيِٕ** qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb |
| 52159 | 30:16 | `ولڡاى` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ولڡا` qalun,warsh,ibn-wardan,ibn-jammaz | **وَلِقَآيِٕ** hafs,shubah,bazzi,duri,susi  ·  **وَلِقَآءِ** qalun,warsh,ibn-wardan,ibn-jammaz  ·  **وَلِقَآيِٕ** qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb |
| 53734 | 33:1 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰأَيُّهَا** qunbul,ibn-wardan,ibn-jammaz,ruways,rawh,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **يَٰٓأَيُّهَا** ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,warsh-islamweb |
| 53776 | 33:4 | `الى` hafs,shubah,bazzi,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `الٮى` qalun | **ٱلَّٰٓـِٔي** hafs,shubah  ·  **ٱلَّـٰٓيۡ** bazzi  ·  **ࡲ۬لَّٰٓئِے** qalun  ·  **ࡲ۬لٜےْ** warsh  ·  **اُ۬لَّٰٓيۡ** duri  ·  **ࡲ۬لَّٰٓيۡ** susi  ·  **ٱلَّٰٓيِٕ** qunbul,ruways,rawh,qalun-islamweb  ·  **ٱلَّٰٓـِٔي** ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **ٱلَّٰٓيٜ** ibn-wardan,ibn-jammaz  ·  **ٱلَّٰٓيۡ** bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **ٱلَّٰٓࢇيْ** warsh-islamweb |
| 54208 | 33:28 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰأَيُّهَا** qunbul,ibn-wardan,ibn-jammaz,ruways,rawh,bazzi-islamweb,qalun-islamweb  ·  **يَٰٓأَيُّهَا** ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **يَّٰٓأَيُّهَا** khalaf |
| 54565 | 33:50 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰأَيُّهَا** qunbul,ibn-wardan,ibn-jammaz,ruways,rawh,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **يَٰٓأَيُّهَا** ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,warsh-islamweb  ·  **يَّٰٓأَيُّهَا** khalaf |
| 54599 | 33:50 | `اراد` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اراد‏` warsh | **أَرَادَ** hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **ࡰرَادَ‏** warsh  ·  **ࡰرَادَ** warsh-islamweb |
| 54835 | 33:59 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰأَيُّهَا** qunbul,ibn-wardan,ibn-jammaz,ruways,rawh,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **يَٰٓأَيُّهَا** ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,warsh-islamweb  ·  **يَّٰٓأَيُّهَا** khalaf |
| 56602 | 35:43 | `السٮى` hafs,shubah,bazzi,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `السٮٮى` qalun | **ٱلسَّيِّيِٕ** hafs,shubah,bazzi  ·  **ࡰ۬لسَّيِّئِے** qalun  ·  **ࡰ۬لسَّيِّےِٕ** warsh  ·  **اَ۬لسَّيِّيِٕ** duri  ·  **ࡱ۬لسَّيِّيِٕ** susi  ·  **ٱلسَّيِّيِٕ** qunbul,ibn-dhakwan,duri-kisai,hisham,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **ٱلسَّيِّئۡ** khalaf,khallad |
| 56964 | 36:35 | `عملٮه` hafs,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,ruways,rawh,hafs-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `عملٮ` shubah,duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris,shubah-islamweb | **عَمِلَتۡهُ** hafs,duri,susi,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,ruways,rawh,hafs-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **عَمِلَتۡ** shubah,duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris,shubah-islamweb  ·  **عَمِلَتۡهُۥ** bazzi,qunbul,bazzi-islamweb  ·  **عَمِلَتْهُ** qalun,warsh |
| 57749 | 37:68 | `لالى` hafs,shubah,bazzi,qalun,warsh,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `لاالى` duri,susi | **لَإِلَى** hafs,shubah,bazzi,qalun,warsh,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **لَإِاْلَى** duri,susi |
| 59548 | 39:34 | `حرا` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `حروا` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **جَزَآءُ** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **جَزَٰٓؤُاْ** qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb |
| 59987 | 39:64 | `ٮامروٮى` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮامروٮٮى` ibn-dhakwan,hisham | **تَأۡمُرُوٓنِّيٓ** hafs,shubah,duri  ·  **تَأۡمُرُوٓنِّيَ** bazzi  ·  **تَأْمُرُونِيَ** qalun  ·  **تَامُرُونِيَ** warsh,ibn-wardan,ibn-jammaz,warsh-islamweb  ·  **تَامُرُوٓنِّي** susi  ·  **تَأۡمُرُوٓنِّيَ** qunbul,bazzi-islamweb  ·  **تَأۡمُرُونَنِيٓ** ibn-dhakwan,hisham  ·  **تَأۡمُرُوٓنِّيٓ** duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **تَأۡمُرُوٓنِّي** ruways,rawh,duri-islamweb  ·  **تَأۡمُرُونِيَ** qalun-islamweb  ·  **تَامُرُوٓنِّي** susi-islamweb |
| 60056 | 39:69 | `وحاى` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `وحى` qalun,warsh,ibn-wardan,ibn-jammaz | **وَجِاْيٓءَ** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,khalaf,khallad,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **وَجِےٓءَ** qalun,warsh  ·  **وَج۬اْيٓءَ** duri-kisai,hisham,abu-al-harith  ·  **وَجِيٓءَ** ibn-wardan,ibn-jammaz  ·  **وَج۬ايٓءَ** ruways |
| 60522 | 40:26 | `او` hafs,shubah,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  `و` duri-islamweb,susi-islamweb | **أَوۡ** hafs,shubah,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **وَ** duri-islamweb,susi-islamweb |
| 60523 | 40:26 | `اں` hafs,shubah,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  `واں` bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb | **أَن** hafs,shubah,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **وَأَن** bazzi,duri,susi,qunbul,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **وَأَنْ** qalun,warsh |
| 61496 | 41:11 | `اٮٮٮا` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮٮٮٮا` ibn-wardan,ibn-jammaz | **ٱئۡتِيَا** hafs,shubah,bazzi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb  ·  **ࡴٜئْتِيَا** qalun  ·  **ࡴٜيتِيَا** warsh  ·  **اِ۪ئۡتِيَا** duri  ·  **ࡵٜيتِيَا** susi  ·  **ٱٜيۧتِيَا** ibn-wardan,ibn-jammaz  ·  **ٱيتِيَا** warsh-islamweb,susi-islamweb |
| 62695 | 42:30 | `ڡٮما` hafs,shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  `ٮما` qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb | **فَبِمَا** hafs,shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **بِمَا** qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb |
| 63696 | 43:68 | `ٮعٮاد` hafs,bazzi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `ٮعٮادى` shubah,qalun,warsh,duri,susi,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,shubah-islamweb,warsh-islamweb | **يَٰعِبَادِ** hafs,bazzi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,rawh,ishaq,idris,hafs-islamweb,bazzi-islamweb  ·  **يَٰعِبَادِيَ** shubah,shubah-islamweb  ·  **يَٰعِبَادِے** qalun,warsh  ·  **يَٰعِبَادِي** duri,susi,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,warsh-islamweb  ·  **يَٰعِبَادِۦ** ruways,qalun-islamweb,duri-islamweb,susi-islamweb |
| 63722 | 43:71 | `ٮسٮهٮه` hafs,qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,hafs-islamweb,qalun-islamweb,warsh-islamweb  ·  `ٮسٮهى` shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb | **تَشۡتَهِيهِ** hafs,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,hafs-islamweb,qalun-islamweb,warsh-islamweb  ·  **تَشۡتَهِي** shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **تَشْتَهِيهِ** qalun,warsh |
| 64746 | 46:4 | `اٮٮوٮى` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮٮٮوٮى` ibn-wardan,ibn-jammaz | **ٱئۡتُونِي** hafs,shubah,bazzi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb  ·  **ࡴٜئْتُونِے** qalun  ·  **ࡴٜيتُونِے** warsh  ·  **اِ۪ئۡتُونِي** duri  ·  **ࡵٜيتُونِي** susi  ·  **ٱٜيۧتُونِي** ibn-wardan,ibn-jammaz  ·  **ٱيتُونِي** warsh-islamweb,susi-islamweb |
| 64932 | 46:15 | `احسٮا` hafs,shubah,duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  `حسٮا` bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,ruways,rawh,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb | **إِحۡسَٰنًا** hafs,shubah,duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **حُسۡنًا** bazzi,duri,susi,qunbul,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,ruways,rawh,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **حُسْناً** qalun,warsh |
| 67915 | 53:19 | `اڡرٮٮم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اڡراٮٮم` qalun-islamweb | **أَفَرَءَيۡتُمُ** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,hisham,khalaf,khallad,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **أَفَرَٰ۬يْتُمُ** qalun  ·  **أَفَرَٰٓيْتُمُ** warsh  ·  **أَفَرَيۡتُمُ** duri-kisai,abu-al-harith  ·  **أَفَرَࢇيۡتُمُ** ibn-wardan,ibn-jammaz  ·  **أَفَرَا۬يۡتُمُ** qalun-islamweb  ·  **أَفَرَٰٓيۡتُمُ** warsh-islamweb |
| 68622 | 55:22 | `اللولو` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اللولوا` qalun,warsh,ibn-wardan,ibn-jammaz | **ٱللُّؤۡلُؤُ** hafs,bazzi  ·  **ٱللُّولُؤُ** shubah  ·  **ࡰ۬للُّؤْلُؤُاْ** qalun,warsh  ·  **اَ۬للُّؤۡلُؤُ** duri  ·  **ࡱ۬للُّولُؤُ** susi  ·  **ٱللُّؤۡلُؤُ** qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb  ·  **ٱللُّولُؤُاْ** ibn-wardan,ibn-jammaz  ·  **ٱللُّولُؤُ** shubah-islamweb,susi-islamweb |
| 69434 | 57:10 | `وكلا` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `وكل` ibn-dhakwan,hisham | **وَكُلࣰّا** hafs,shubah,bazzi,susi  ·  **وَكُلّاࣰ** qalun,warsh  ·  **وَكُلّٗا** duri  ·  **وَكُلࣰّا** qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **وَكُلࣱّ** ibn-dhakwan,hisham |
| 69876 | 58:2 | `الى` hafs,shubah,bazzi,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `الٮى` qalun | **ٱلَّٰٓـِٔي** hafs,shubah  ·  **ٱلَّٰٓيۡ** bazzi  ·  **ࡰ۬لَّٰٓئِے** qalun  ·  **ࡰ۬لٜےْ** warsh  ·  **اَ۬لَّٰٓيۡ** duri  ·  **ࡱ۬لَّٰٓيۡ** susi  ·  **ٱلَّٰٓيِٕ** qunbul,ruways,rawh,qalun-islamweb  ·  **ٱلَّٰٓـِٔي** ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **ٱلَّٰٓيٜ** ibn-wardan,ibn-jammaz  ·  **ٱلَّٰٓيۡ** bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **ٱلَّٰٓࢇيْ** warsh-islamweb |
| 70587 | 59:13 | `لاٮٮم` hafs,shubah,bazzi,qalun,warsh,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `لااٮٮم` duri,susi | **لَأَنتُمۡ** hafs,shubah,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **لَأَنتُمُۥ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb  ·  **لَأَنتُمْ** qalun  ·  **لَأَنتُمُۥٓ** warsh,warsh-islamweb  ·  **لَأَاْنتُمۡ** duri,susi |
| 71055 | 60:12 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,warsh-islamweb  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh,qalun-islamweb,duri-islamweb,susi-islamweb |
| 71302 | 61:14 | `اٮصار` hafs,shubah,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  `اٮصارا` bazzi,qalun,warsh,duri,susi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb | **أَنصَارَ** hafs,shubah,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **أَنصَارࣰا** bazzi,susi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **أَنصَاراࣰ** qalun,warsh  ·  **أَنصَارٗا** duri |
| 71303 | 61:14 | `الله` hafs,shubah,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  `لله` bazzi,qalun,warsh,duri,susi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb | **ٱللَّهِ** hafs,shubah  ·  **لِّلَّهِ** bazzi,duri,susi  ·  **لِّلهِ** qalun,warsh  ·  **لِّلَّهِ** qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **ٱللَّهِ** ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb |
| 71929 | 65:1 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,warsh-islamweb  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh,qalun-islamweb,duri-islamweb,susi-islamweb |
| 72021 | 65:4 | `والى` hafs,shubah,bazzi,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `والٮى` qalun | **وَٱلَّٰٓـِٔي** hafs,shubah  ·  **وَٱلَّٰٓيۡ** bazzi  ·  **وَالَّٰٓئِے** qalun  ·  **وَالٜےْ** warsh  ·  **وَاَلَّٰٓيۡ** duri  ·  **وَࡱلَّٰٓيۡ** susi  ·  **وَٱلَّٰٓيِٕ** qunbul,ruways,rawh,qalun-islamweb  ·  **وَٱلَّٰٓـِٔي** ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **وَّٱلَّٰٓـِٔي** khalaf  ·  **وَٱلَّٰٓيٜ** ibn-wardan,ibn-jammaz  ·  **وَٱلَّٰٓيۡ** bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **وَٱلَّٰٓࢇيْ** warsh-islamweb |
| 72032 | 65:4 | `والى` hafs,shubah,bazzi,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `والٮى` qalun | **وَٱلَّٰٓـِٔي** hafs,shubah  ·  **وَٱلَّٰٓيۡ** bazzi  ·  **وَالَّٰٓئِے** qalun  ·  **وَالٜےْ** warsh  ·  **وَاَلَّٰٓيۡ** duri  ·  **وَࡱلَّٰٓيۡ** susi  ·  **وَٱلَّٰٓيِٕ** qunbul,ruways,rawh,qalun-islamweb  ·  **وَٱلَّٰٓـِٔي** ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **وَّٱلَّٰٓـِٔي** khalaf  ·  **وَٱلَّٰٓيٜ** ibn-wardan,ibn-jammaz  ·  **وَٱلَّٰٓيۡ** bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **وَٱلَّٰٓࢇيْ** warsh-islamweb |
| 72216 | 66:1 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** qunbul,ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,warsh-islamweb  ·  **يَّٰٓأَيُّهَا** khalaf  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh,qalun-islamweb,duri-islamweb,susi-islamweb |
| 72242 | 66:3 | `اسر` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اسر‏` warsh | **أَسَرَّ** hafs,shubah,bazzi,qalun,duri,susi  ·  **ࡰسَرَّ‏** warsh  ·  **أَسَرَّ** qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **ࡰسَرَّ** warsh-islamweb |
| 72386 | 66:9 | `ٮاٮها` hafs,shubah,bazzi,qalun,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮاٮها‏` warsh | **يَٰٓأَيُّهَا** hafs,shubah,duri  ·  **يَٰأَيُّهَا** bazzi,qalun,susi  ·  **يَٰٓأَيُّهَا‏** warsh  ·  **يَٰٓأَيُّهَا** qunbul,ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,warsh-islamweb  ·  **يَّٰٓأَيُّهَا** khalaf  ·  **يَٰأَيُّهَا** ibn-wardan,ibn-jammaz,ruways,rawh,qalun-islamweb,duri-islamweb,susi-islamweb |
| 73986 | 72:20 | `ڡل` hafs,shubah,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  `ڡال` bazzi,qalun,warsh,duri,susi,qunbul,ruways,rawh,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb | **قُلۡ** hafs,shubah,khalaf,khallad,ibn-wardan,ibn-jammaz,hafs-islamweb,shubah-islamweb  ·  **قَالَ** bazzi,qalun,warsh,duri,susi,qunbul,ruways,rawh,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **قَٰلَ** ibn-dhakwan,duri-kisai,hisham,abu-al-harith,ishaq,idris |
| 74439 | 74:33 | `اد` hafs,qalun,warsh,khalaf,khallad,ruways,rawh,ishaq,idris,hafs-islamweb,qalun-islamweb,warsh-islamweb  ·  `ادا` shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,abu-al-harith,ibn-wardan,ibn-jammaz,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb | **إِذۡ** hafs,khalaf,khallad,ruways,rawh,ishaq,idris,hafs-islamweb,qalun-islamweb  ·  **إِذَا** shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,abu-al-harith,ibn-wardan,ibn-jammaz,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **إِذْ** qalun  ·  **إِذَ** warsh,warsh-islamweb |
| 74440 | 74:33 | `ادٮر` hafs,qalun,warsh,khalaf,khallad,ruways,rawh,ishaq,idris,hafs-islamweb,qalun-islamweb,warsh-islamweb  ·  `دٮر` shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,abu-al-harith,ibn-wardan,ibn-jammaz,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb | **أَدۡبَرَ** hafs,khalaf,khallad,ruways,rawh,ishaq,idris,hafs-islamweb,qalun-islamweb  ·  **دَبَرَ** shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,abu-al-harith,ibn-wardan,ibn-jammaz,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **أَدْبَرَ** qalun  ·  **ࡰدْبَرَ** warsh  ·  **ࡰدۡبَرَ** warsh-islamweb |
| 75690 | 81:24 | `ٮصٮٮں` hafs,shubah,qalun,warsh,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `ٮصطٮٮں` bazzi,duri,susi | **بِضَنِينࣲ** hafs,shubah,qalun,warsh,ibn-dhakwan,hisham,khalaf,khallad,ibn-wardan,ibn-jammaz,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb  ·  **بِضظَنِينࣲ** bazzi  ·  **بِضظَنِينٖ** duri  ·  **بِّضظَنِينࣲ** susi  ·  **بِضَ࣍نِينࣲ** qunbul,duri-kisai,abu-al-harith,ruways,bazzi-islamweb,duri-islamweb  ·  **بِّضَ࣍نِينࣲ** susi-islamweb |
| 76508 | 89:23 | `وحاى` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `وحى` qalun,warsh,ibn-wardan,ibn-jammaz | **وَجِاْيٓءَ** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,khallad,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **وَجِےٓءَ** qalun,warsh  ·  **وَج۬اْيٓءَ** duri-kisai,hisham,abu-al-harith,ruways  ·  **وَّجِاْيٓءَ** khalaf  ·  **وَجِيٓءَ** ibn-wardan,ibn-jammaz |
| 76592 | 90:14 | `اطعم` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `اطعام` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **إِطۡعَٰمࣱ** hafs,shubah,ibn-dhakwan,hisham,khalaf,khallad,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb  ·  **أَطۡعَمَ** bazzi,duri,susi,qunbul,abu-al-harith,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **إِطْعَامࣱ** qalun  ·  **ࡴطْعَامࣱ** warsh  ·  **أطۡعَمَ** duri-kisai  ·  **إِطۡعَامࣱ** ibn-wardan,ibn-jammaz  ·  **ࡴطۡعَامࣱ** warsh-islamweb |
| 77259 | 106:2 | `الڡهم` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮلڡهم` qalun,warsh | **إِۦلَٰفِهِمۡ** hafs,shubah,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **إِۦلَٰفِهِمُۥ** bazzi,qunbul,bazzi-islamweb  ·  **إِيلَٰفِهِمْ** qalun  ·  **ࡴيلَٰفِهِمْ** warsh  ·  **إِلَٰفِهِمُۥ** ibn-wardan,ibn-jammaz  ·  **ࡴۦلَٰفِهِمۡ** warsh-islamweb |

#### One letter for another

9 of the 120, where a letter is not added but exchanged — `ولا`/`ڡلا` (وَلَا against فَلَا, 91:15), `كلمٮ`/`كلمه` (the open against the tied tāʾ, 7:137).

| word id | sūrah:āyah | rasm on each side | as printed |
|---|---|---|---|
| 18563 | 6:137 | `سركاوهم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `سركاٮهم` ibn-dhakwan,hisham | **شُرَكَآؤُهُمۡ** hafs,shubah,duri,susi,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **شُرَكَآؤُهُمُۥ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb  ·  **شُرَكَآؤُهُمْ** qalun,warsh  ·  **شُرَكَآئِهِمۡ** ibn-dhakwan,hisham |
| 21269 | 7:137 | `كلمٮ` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `كلمه` qalun,warsh | **كَلِمَتُ** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **كَلِمَةُ** qalun,warsh |
| 21329 | 7:141 | `اٮحٮٮكم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `اٮحاكم` ibn-dhakwan,hisham | **أَنجَيۡنَٰكُم** hafs,shubah,duri,susi,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **أَنجَيۡنَٰكُمُۥ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb  ·  **أَنجَيْنَٰكُم** qalun  ·  **ࡰنجَيْنَٰكُم** warsh  ·  **أَنجَاكُم** ibn-dhakwan,hisham  ·  **ࡰنجَيۡنَٰكُم** warsh-islamweb |
| 48378 | 26:217 | `وٮوكل` hafs,shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  `ڡٮوكل` qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb | **وَتَوَكَّلۡ** hafs,shubah,bazzi,duri,susi  ·  **فَتَوَكَّلْ** qalun,warsh  ·  **وَتَوَكَّلۡ** qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **فَتَوَكَّلۡ** ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb |
| 60450 | 40:21 | `مٮهم` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `مٮكم` ibn-dhakwan,hisham | **مِنۡهُمۡ** hafs,shubah,duri,susi,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **مِنۡهُمُۥ** bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb  ·  **مِنْهُمْ** qalun,warsh  ·  **مِنكُمۡ** ibn-dhakwan,hisham |
| 68579 | 55:12 | `دو` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `دا` ibn-dhakwan,hisham | **ذُو** hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **ذَا** ibn-dhakwan,hisham |
| 68790 | 55:54 | `وحٮى` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `وحٮا` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **وَجَنَى** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **وَجَنَا** qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb  ·  **وَّجَنَى** khalaf |
| 68891 | 55:78 | `دى` hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  `دو` ibn-dhakwan,hisham | **ذِي** hafs,shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **ذِے** qalun,warsh  ·  **ذُو** ibn-dhakwan,hisham |
| 76676 | 91:15 | `ولا` hafs,shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  `ڡلا` qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb | **وَلَا** hafs,shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **فَلَا** qalun,warsh,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb |

### The ā on the line or above it

197 words whose skeletons agree once every ā is spelled out, and differ only because one hand wrote that ā on the line and the other wrote it above: the Warsh/Qālūn set prints `هَارُوتَ` and `مُبَٰرَك` where the Kūfī set prints `هَٰرُوتَ` and `مُبَارَك`.

They are not counted as the codices disagreeing, and the reason is in the data rather than in a judgement about it. **All 197 split the riwāyāt 6 different ways.** The 120 real letter differences split them 34 different ways. Ḥadhf and ithbāt al-alif do vary between the codices of the amṣār, but they do not put Makkah with Madinah 197 times out of 197 and never once apart; a publisher's house style does. Bazzī goes its own way 0 times among the 120 and not once among these.

The distinction is still kept in `rasm`, because inside any one muṣḥaf it is that muṣḥaf's own ḥadhf, carried consistently: Ḥafṣ writes قال plene 412 times and defective 4, سبحان defective 12 and plene once, and 132 of these 197 words show the identical split at *every* occurrence of the word in the corpus. What the sources cannot answer is which of the two hands is the codex's. A sample:

| word id | sūrah:āyah | rasm on each side | as printed |
|---|---|---|---|
| 425 | 2:28 | `ڡاحٮكم` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `ڡاحٮاكم` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **فَأَحۡيَٰكُمۡ** hafs,shubah,duri,susi,ibn-dhakwan,hisham,khalaf,khallad,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **فَأَحۡيَٰكُمُۥ** bazzi,qunbul,bazzi-islamweb  ·  **فَأَحْيَاكُمْ** qalun  ·  **فَأَحْيٜاكُمْ** warsh  ·  **فَأَحۡىٰٜكُمۡ** duri-kisai,abu-al-harith  ·  **فَأَحۡيَاكُمُۥ** ibn-wardan,ibn-jammaz  ·  **فَأَحۡيٜاكُمۡ** warsh-islamweb |
| 618 | 2:40 | `اسرٮل` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `اسراٮل` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **إِسۡرَٰٓءِيلَ** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **إِسْرَآءِيلَ** qalun,warsh  ·  **إِسۡرَآࢇيلَ** ibn-wardan,ibn-jammaz  ·  **إِسۡرَآءِيلَ** warsh-islamweb |
| 690 | 2:47 | `اسرٮل` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `اسراٮل` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **إِسۡرَٰٓءِيلَ** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **إِسْرَآءِيلَ** qalun,warsh  ·  **إِسۡرَآࢇيلَ** ibn-wardan,ibn-jammaz  ·  **إِسۡرَآءِيلَ** warsh-islamweb |
| 823 | 2:57 | `العمام` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `العمم` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **ٱلۡغَمَامَ** hafs,shubah,bazzi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **ࡲ۬لْغَمَٰمَ** qalun,warsh  ·  **اُ۬لۡغَمَامَ** duri  ·  **ࡲ۬لۡغَمَامَ** susi  ·  **ٱلۡغَمَٰمَ** ibn-wardan,ibn-jammaz,warsh-islamweb |
| 1333 | 2:83 | `اسرٮل` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `اسراٮل` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **إِسۡرَٰٓءِيلَ** hafs,shubah,bazzi,duri,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb  ·  **إِسْرَآءِيلَ** qalun,warsh  ·  **إِسۡرَٰٓءِيل** susi,susi-islamweb  ·  **إِسۡرَآࢇيلَ** ibn-wardan,ibn-jammaz  ·  **إِسۡرَآءِيلَ** warsh-islamweb |
| 1339 | 2:83 | `احساٮا` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `احسٮا` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **إِحۡسَانࣰا** hafs,shubah,bazzi,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **إِحْسَٰناࣰ** qalun,warsh  ·  **إِحۡسَانٗا** duri  ·  **إِحۡسَٰنࣰا** ibn-wardan,ibn-jammaz,warsh-islamweb |
| 1738 | 2:102 | `هروٮ` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `هاروٮ` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **هَٰرُوتَ** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **هَارُوتَ** qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb |
| 1739 | 2:102 | `ومروٮ` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `وماروٮ` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **وَمَٰرُوتَ** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **وَمَارُوتَ** qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb |
| 1741 | 2:102 | `ٮعلماں` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `ٮعلمں` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **يُعَلِّمَانِ** hafs,shubah,bazzi,duri,susi  ·  **يُعَلِّمَٰنِ** qalun,warsh  ·  **يُعَلِّمَانِ** qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **يُعَلِّمَٰنِ** ibn-wardan,ibn-jammaz,warsh-islamweb |
| 2147 | 2:121 | `ٮلاوٮه` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `ٮلوٮه` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **تِلَاوَتِهِۦٓ** hafs,shubah,duri,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **تِلَاوَتِهِۦ** bazzi,susi,qunbul,ruways,rawh,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **تِلَٰوَتِهِۦ** qalun,ibn-wardan,ibn-jammaz  ·  **تِلَٰوَتِهِۦٓ** warsh,warsh-islamweb |
| 2158 | 2:122 | `اسرٮل` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `اسراٮل` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **إِسۡرَٰٓءِيلَ** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **إِسْرَآءِيلَ** qalun,warsh  ·  **إِسۡرَآࢇيلَ** ibn-wardan,ibn-jammaz  ·  **إِسۡرَآءِيلَ** warsh-islamweb |
| 2824 | 2:158 | `سعاٮر` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `سعٮر` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **شَعَآئِرِ** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **شَعَٰٓئِرِ** qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb |
| 2991 | 2:166 | `الاسٮاٮ` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `الاسٮٮ` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **ٱلۡأَسۡبَابُ** hafs,shubah,bazzi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **ࡲ۬لْأَسْبَٰبُ** qalun  ·  **ࡲ۬لَاسْبَٰبُ** warsh  ·  **اِ۬لۡأَسۡبَابُ** duri  ·  **ࡵ۬لۡأَسۡبَابُ** susi  ·  **ٱلۡأَسۡبَٰبُ** ibn-wardan,ibn-jammaz  ·  **ٱلَاسۡبَٰبُ** warsh-islamweb |
| 3929 | 2:210 | `العمام` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `العمم` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **ٱلۡغَمَامِ** hafs,shubah,bazzi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **ࡰ۬لْغَمَٰمِ** qalun,warsh  ·  **اَ۬لۡغَمَامِ** duri  ·  **ࡱ۬لۡغَمَامِ** susi  ·  **ٱلۡغَمَٰمِ** ibn-wardan,ibn-jammaz,warsh-islamweb |
| 3939 | 2:211 | `اسرٮل` hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  `اسراٮل` qalun,warsh,ibn-wardan,ibn-jammaz,warsh-islamweb | **إِسۡرَٰٓءِيلَ** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **إِسْرَآءِيلَ** qalun,warsh  ·  **إِسۡرَآࢇيلَ** ibn-wardan,ibn-jammaz  ·  **إِسۡرَآءِيلَ** warsh-islamweb |

### Pointing — one rasm, two qiraahs

573 words share a rasm but are pointed differently. These are real differences in qiraah, not in the codex: an undotted skeleton carries them all. A sample:

| word id | sūrah:āyah | shared rasm | pointed as |
|---|---|---|---|
| 11 | 1:4 | `ملك` | **مالك** hafs,shubah,duri-kisai,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **ملك** bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,hisham,khalaf,khallad,ibn-wardan,ibn-jammaz,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb |
| 105 | 2:9 | `ٮحدعوں` | **يخدعون** hafs,shubah,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb  ·  **يخادعون** bazzi,qalun,warsh,duri,susi,qunbul,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb |
| 167 | 2:14 | `الى` | **اليا** hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb  ·  **الي** warsh-islamweb |
| 560 | 2:36 | `ڡارلهما` | **فازلهما** hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **فازالهما** khalaf,khallad |
| 709 | 2:48 | `ٮڡٮل` | **يقبل** hafs,shubah,qalun,warsh,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb  ·  **تقبل** bazzi,duri,susi,qunbul,ruways,rawh,bazzi-islamweb,duri-islamweb,susi-islamweb |
| 748 | 2:51 | `وعدٮا` | **واعدنا** hafs,shubah,bazzi,qalun,warsh,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb  ·  **وعدنا** duri,susi,ibn-wardan,ibn-jammaz,ruways,rawh,duri-islamweb,susi-islamweb |
| 854 | 2:58 | `ٮعڡر` | **نغفر** hafs,shubah,bazzi,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **يغفر** qalun,warsh,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb  ·  **تغفر** ibn-dhakwan,hisham |
| 1196 | 2:74 | `ٮعملوں` | **تعملون** hafs,shubah,qalun,warsh,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **يعملون** bazzi,qunbul,bazzi-islamweb |
| 1312 | 2:81 | `حطٮٮه` | **خطيته** hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb,susi-islamweb  ·  **خطياته** qalun,warsh,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb |
| 1335 | 2:83 | `ٮعٮدوں` | **تعبدون** hafs,shubah,qalun,warsh,duri,susi,ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **يعبدون** bazzi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,bazzi-islamweb |
| 1389 | 2:85 | `اسرى` | **اساريا** hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **اسريا** khalaf,khallad |
| 1390 | 2:85 | `ٮڡدوهم` | **تفادوهم** hafs,shubah,qalun,warsh,duri-kisai,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb  ·  **تفدوهم** bazzi,duri,susi,qunbul,ibn-dhakwan,hisham,khalaf,khallad,ishaq,idris,bazzi-islamweb,duri-islamweb,susi-islamweb |
| 1421 | 2:85 | `ٮعملوں` | **تعملون** hafs,duri,susi,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,hafs-islamweb,duri-islamweb,susi-islamweb  ·  **يعملون** shubah,bazzi,qalun,warsh,qunbul,ruways,rawh,ishaq,idris,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb |
| 1644 | 2:96 | `ٮعملوں` | **يعملون** hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **تعملون** ruways,rawh |
| 1670 | 2:98 | `ومٮكٮل` | **وميكيال** hafs,duri,susi,ruways,rawh,hafs-islamweb,duri-islamweb,susi-islamweb  ·  **وميكايل** shubah,bazzi,qalun,warsh,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ishaq,idris,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb |

### Boundaries — where the space falls

A boundary disagreement is never about one word; it is about the space between two. Each event below shows the whole run, exactly as each riwāyah prints it. The last column is the one that matters: **agree** means every riwāyah reads the run identically once it is re-segmented, so the flag is a *source* that lost a space, not a muṣḥaf that really prints the words joined.

**1:7** — word ids 25, 26 · joined in `susi-islamweb` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb` | غَيۡرِ ٱلۡمَغۡضُوبِ |
| `qalun,warsh` | غَيْرِ ࡴ۬لْمَغْضُوبِ |
| `duri` | غَيۡرِ اِ۬لۡمَغۡضُوبِ |
| `susi` | غَيۡرِ ࡵ۬لۡمَغۡضُوبِ |

**2:181** — word ids 3289, 3290 · joined in `abu-al-harith`, `bazzi-islamweb`, `duri-islamweb`, `duri-kisai`, `hafs-islamweb`, `hisham`, `ibn-dhakwan`, `ibn-jammaz`, `ibn-wardan`, `idris`, `ishaq`, `khalaf`, `khallad`, `qalun-islamweb`, `qunbul`, `rawh`, `ruways`, `shubah-islamweb`, `susi-islamweb`, `warsh-islamweb` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb` | بَعۡدَ مَا |
| `qalun,warsh` | بَعْدَ مَا |

**2:224** — word ids 4318 · joined in `idris` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb` | وَتُصۡلِحُواْ |
| `qalun,warsh` | وَتُصْلِحُواْ |
| `idris` | وَ تُصۡلِحُواْ |

**3:183** — word ids 9311, 9312 · joined in `abu-al-harith`, `duri-kisai`, `khalaf` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,ruways,rawh,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb` | قَدۡ جَآءَكُمۡ |
| `bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb` | قَدۡ جَآءَكُمُۥ |
| `qalun,warsh` | قَدْ جَآءَكُمْ |
| `duri,susi` | قَد جَّآءَكُمۡ |
| `ibn-dhakwan` | قَدۡ جٜآءَكُمۡ |
| `duri-kisai,hisham,abu-al-harith,duri-islamweb,susi-islamweb` | قَد جَّآءَكُمۡ |
| `khalaf,khallad,ishaq,idris` | قَد جّٜآءَكُمۡ |

**3:188** — word ids 9404, 9405 · joined in `ibn-dhakwan` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah` | لَا تَحۡسَبَنَّ |
| `bazzi,duri,susi` | لَا يَحۡسِبَنَّ |
| `qalun,warsh` | لَا يَحْسِبَنَّ |
| `qunbul,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb` | لَا يَحۡسِبَنَّ |
| `ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz` | لَا يَحۡسَبَنَّ |
| `duri-kisai,abu-al-harith,ruways,rawh,ishaq,idris` | لَا تَحۡسِبَنَّ |
| `khalaf,khallad,hafs-islamweb,shubah-islamweb` | لَا تَحۡسَبَنَّ |

**4:91** — word ids 11634, 11635 · joined in `duri`, `qalun` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,warsh,duri` | مَا رُدُّوٓاْ |
| `bazzi,qalun,susi` | مَا رُدُّواْ |
| `qunbul,ibn-wardan,ibn-jammaz,ruways,rawh,bazzi-islamweb,qalun-islamweb,duri-islamweb,susi-islamweb` | مَا رُدُّواْ |
| `ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,warsh-islamweb` | مَا رُدُّوٓاْ |

**4:174** — word ids 13301, 13302 · joined in `hisham` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,ruways,rawh,hafs-islamweb,shubah-islamweb,qalun-islamweb,warsh-islamweb` | قَدۡ جَآءَكُم |
| `bazzi,qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb` | قَدۡ جَآءَكُمُۥ |
| `qalun,warsh` | قَدْ جَآءَكُم |
| `duri,susi` | قَد جَّآءَكُم |
| `ibn-dhakwan` | قَدۡ جٜآءَكُم |
| `duri-kisai,hisham,abu-al-harith,duri-islamweb,susi-islamweb` | قَد جَّآءَكُم |
| `khalaf,ishaq,idris` | قَد جّٜآءَكُم |
| `khallad` | قَد جَّٜآءَكُم |

**7:98** — word ids 20819 · joined in `bazzi-islamweb`, `duri-islamweb`, `ibn-jammaz`, `ibn-wardan`, `qunbul`, `susi-islamweb`, `warsh-islamweb` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri,susi,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb` | أَوَأَمِنَ |
| `bazzi,ibn-dhakwan,hisham,qalun-islamweb` | أَوۡأَمِنَ |
| `qalun` | أَوْأَمِنَ |
| `warsh` | أَوَࡰمِنَ |
| `qunbul,ibn-wardan,ibn-jammaz,bazzi-islamweb` | أَوۡ أَمِنَ |
| `warsh-islamweb` | أَوَ ࡰمِنَ |
| `duri-islamweb,susi-islamweb` | أَوَ أَمِنَ |

**10:16** — word ids 26575, 26576 · joined in `bazzi-islamweb`, `qunbul` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,ibn-dhakwan,hisham,hafs-islamweb` | وَلَآ أَدۡرَىٰكُم |
| `shubah,duri-kisai,khalaf,khallad,abu-al-harith,ishaq,idris,shubah-islamweb,warsh-islamweb` | وَلَآ أَدۡرٜىٰكُم |
| `bazzi,qunbul,bazzi-islamweb` | وَلَأَ اْدۡرَىٰكُمُۥ |
| `qalun` | وَلَا أَدْرَيٰكُم |
| `warsh` | وَلَآ أَدْرٜيٰكُم |
| `duri` | وَلَآ أَدۡر۪ىٰكُم |
| `susi,duri-islamweb,susi-islamweb` | وَلَا أَدۡرٜىٰكُم |
| `ibn-wardan,ibn-jammaz` | وَلَا أَدۡرَىٰكُمُۥ |
| `ruways,rawh,qalun-islamweb` | وَلَا أَدۡرَىٰكُم |

**10:26** — word ids 26811, 26812 · joined in `duri` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,qalun,warsh,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb` | قَتَرࣱ وَلَا |
| `duri` | قَتَرٞ وَلَا |
| `khalaf` | قَتَرࣱ وَّلَا |

**11:78** — word ids 29368, 29369 · joined in `duri` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb` | كَانُواْ يَعۡمَلُونَ |
| `qalun,warsh` | كَانُواْ يَعْمَلُونَ |

**13:37** — word ids 32559, 32560 · joined in `abu-al-harith`, `bazzi-islamweb`, `duri-islamweb`, `duri-kisai`, `hafs-islamweb`, `hisham`, `ibn-dhakwan`, `ibn-jammaz`, `ibn-wardan`, `idris`, `ishaq`, `khalaf`, `khallad`, `qalun-islamweb`, `qunbul`, `rawh`, `ruways`, `shubah-islamweb`, `susi-islamweb`, `warsh-islamweb` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb` | بَعۡدَ مَا |
| `qalun,warsh` | بَعْدَ مَا |

**15:7** — word ids 33536 · joined in `abu-al-harith`, `bazzi-islamweb`, `duri-islamweb`, `duri-kisai`, `hafs-islamweb`, `hisham`, `ibn-dhakwan`, `ibn-jammaz`, `ibn-wardan`, `idris`, `ishaq`, `khalaf`, `khallad`, `qalun-islamweb`, `qunbul`, `rawh`, `ruways`, `shubah-islamweb`, `susi-islamweb`, `warsh-islamweb` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,duri,susi` | لَّوۡمَا |
| `qalun,warsh` | لَّوْمَا |
| `qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb` | لَّوۡ مَا |

**27:20** — word ids 48679, 48680 · joined in `bazzi`, `duri` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,qunbul,duri-kisai,hisham,abu-al-harith,hafs-islamweb,shubah-islamweb,bazzi-islamweb` | مَا لِيَ |
| `qalun,warsh` | مَا لِے |
| `duri,susi,ibn-dhakwan,khalaf,khallad,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb` | مَا لِي |

**36:22** — word ids 56845, 56846 · joined in `bazzi`, `duri` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,qalun,warsh,duri,susi,qunbul,ibn-dhakwan,duri-kisai,hisham,abu-al-harith,ibn-wardan,ibn-jammaz,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb` | وَمَا لِيَ |
| `khalaf,khallad,ruways,rawh,ishaq,idris` | وَمَا لِي |

**37:17** — word ids 57487 · joined in `hisham`, `ibn-dhakwan` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb` | أَوَءَابَآؤُنَا |
| `qalun` | أَوْءَابَآؤُنَا |
| `ibn-dhakwan,hisham` | أَوۡ ءَابَآؤُنَا |
| `ibn-wardan,ibn-jammaz,qalun-islamweb` | أَوۡءَابَآؤُنَا |

**39:59** — word ids 59930, 59931 · joined in `abu-al-harith`, `duri-kisai`, `khalaf` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,qunbul,ibn-wardan,ibn-jammaz,ruways,rawh,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb` | قَدۡ جَآءَتۡكَ |
| `qalun,warsh` | قَدْ جَآءَتْكَ |
| `duri,susi` | قَد جَّآءَتۡكَ |
| `ibn-dhakwan` | قَدۡ جٜآءَتۡكَ |
| `duri-kisai,hisham,abu-al-harith,duri-islamweb,susi-islamweb` | قَد جَّآءَتۡكَ |
| `khalaf,khallad,ishaq,idris` | قَد جّٜآءَتۡكَ |

**56:48** — word ids 69055 · joined in `hisham` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi,warsh,duri,susi,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb` | أَوَءَابَآؤُنَا |
| `qalun` | أَوْءَابَآؤُنَا |
| `ibn-dhakwan,ibn-wardan,ibn-jammaz,qalun-islamweb` | أَوۡءَابَآؤُنَا |
| `hisham` | أَوۡ ءَابَآؤُنَا |

**57:24** — word ids 69720, 69721 · joined in `duri-islamweb`, `susi-islamweb` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,bazzi` | هُوَ ٱلۡغَنِيُّ |
| `qalun,warsh` | ࡰ۬لْغَنِيُّ |
| `duri` | هُوَ اَ۬لۡغَنِيُّ |
| `susi` | هُّوَ ࡱ۬لۡغَنِيُّ |
| `qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb` | هُوَ ٱلۡغَنِيُّ |
| `ibn-dhakwan,hisham,ibn-wardan,ibn-jammaz,qalun-islamweb,warsh-islamweb` | ٱلۡغَنِيُّ |
| `susi-islamweb` | هُّوَ ٱلۡغَنِيُّ |

**75:1** — word ids 74539, 74540 · joined in `bazzi`, `bazzi-islamweb` · **all riwāyāt agree** (a dropped space in the source)

| riwāyāt | as printed |
|---|---|
| `hafs,shubah,duri,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ishaq,idris,hafs-islamweb,shubah-islamweb,warsh-islamweb` | لَآ أُقۡسِمُ |
| `bazzi,bazzi-islamweb` | لَأُ اْقۡسِمُ |
| `qalun` | لَا أُقْسِمُ |
| `warsh` | لَآ أُقْسِمُ |
| `susi,susi-islamweb` | لَا أُقۡسِم |
| `qunbul` | لَا۠ أُقۡسِمُ |
| `ibn-wardan,ibn-jammaz,ruways,rawh,qalun-islamweb,duri-islamweb` | لَا أُقۡسِمُ |

Machine-readable: [`resegmentation.csv`](resegmentation.csv).

### Absence — words not every riwāyah has

Each is well attested: Ibn Kathīr's `مِن` at 9:101; Nāfiʿ reciting `فإن الله الغني` at 57:24 where the others read `فإن الله هو الغني`; and `أَوۡ` at 40:26, where Ḥafṣ and Shuʿbah read *aw* and the other five read *wa* — a different word, so the number of `أَوۡ` is absent from them and their `وَأَنْ` takes the number of `أَن`.

| number | sūrah:āyah | rasm | present in | absent from | as printed |
|---|---|---|---|---|---|
| 25685 | 9:101 | `مں` | bazzi, qunbul, bazzi-islamweb | hafs, shubah, warsh, qalun, duri, susi, ibn-dhakwan, duri-kisai, hisham, khalaf, khallad, abu-al-harith, ibn-wardan, ibn-jammaz, ruways, rawh, ishaq, idris, hafs-islamweb, shubah-islamweb, qalun-islamweb, warsh-islamweb, duri-islamweb, susi-islamweb | **مِن** bazzi,qunbul  ·  **مِنۡ** bazzi-islamweb |
| 69720 | 57:24 | `هو` | hafs, shubah, duri, susi, bazzi, qunbul, duri-kisai, khalaf, khallad, abu-al-harith, ruways, rawh, ishaq, idris, hafs-islamweb, shubah-islamweb, bazzi-islamweb, duri-islamweb, susi-islamweb | warsh, qalun, ibn-dhakwan, hisham, ibn-wardan, ibn-jammaz, qalun-islamweb, warsh-islamweb | **هُوَ** hafs,shubah,bazzi,duri,qunbul,duri-kisai,khalaf,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,duri-islamweb  ·  **هُّوَ** susi  ·  **هُّوَ** susi-islamweb |

### Written joined — two words some muṣḥafs print as one

Nothing is added and nothing is dropped: the nūn assimilates into the letter after it and is not written, so the same two words are printed as one. The numbering counts the finest division, so both words keep a number and the joined word *covers* both — recorded in each muṣḥaf's `numbering.written_joined`, never as a missing word. Declared in `sources/alignment/written-joined.json`.

| number | sūrah:āyah | rasm | written joined by | as printed |
|---|---|---|---|---|
| 73950 | 72:16 | `واں` | hafs, shubah, bazzi, qunbul, ibn-dhakwan, duri-kisai, hisham, khalaf, khallad, abu-al-harith, ruways, rawh, ishaq, idris, hafs-islamweb, shubah-islamweb, bazzi-islamweb, qalun-islamweb, warsh-islamweb, duri-islamweb, susi-islamweb | **وَأَلَّوِ** hafs,shubah,bazzi  ·  **وَأَن** qalun,warsh,duri,susi,ibn-wardan,ibn-jammaz  ·  **وَأَلَّوِ** qunbul,ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **وَّأَلَّوِ** khalaf |
| 73951 | 72:16 | `لو` | hafs, shubah, bazzi, qunbul, ibn-dhakwan, duri-kisai, hisham, khalaf, khallad, abu-al-harith, ruways, rawh, ishaq, idris, hafs-islamweb, shubah-islamweb, bazzi-islamweb, qalun-islamweb, warsh-islamweb, duri-islamweb, susi-islamweb | **وَأَلَّوِ** hafs,shubah,bazzi  ·  **لَّوِ** qalun,warsh,duri,susi  ·  **وَأَلَّوِ** qunbul,ibn-dhakwan,duri-kisai,hisham,khallad,abu-al-harith,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **وَّأَلَّوِ** khalaf  ·  **لَّوِ** ibn-wardan,ibn-jammaz |
| 74226 | 73:20 | `اں` | duri, susi | **أَن** hafs,shubah,bazzi,qalun,warsh,qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb  ·  **أَلَّن** duri,susi |
| 74227 | 73:20 | `لں` | duri, susi | **لَّن** hafs,shubah,bazzi,qalun,warsh  ·  **أَلَّن** duri,susi  ·  **لَّن** qunbul,ibn-dhakwan,duri-kisai,hisham,khalaf,khallad,abu-al-harith,ibn-wardan,ibn-jammaz,ruways,rawh,ishaq,idris,hafs-islamweb,shubah-islamweb,bazzi-islamweb,qalun-islamweb,warsh-islamweb,duri-islamweb,susi-islamweb |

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
| qunbul | `makki` | المكي | `makki` | 6,222 | yes | 78:40 counted () | None not counted; None counted; 56:42 counted; 65:10 counted; 86:15 not counted; 91:14 counted |
| ibn-dhakwan | `dimashqi` | الدمشقي | `dimashqi` | 6,226 | no | — | — |
| duri-kisai | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | — |
| hisham | `dimashqi` | الدمشقي | `dimashqi` | 6,226 | no | — | — |
| khalaf | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | None not counted; None counted |
| khallad | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | — |
| abu-al-harith | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | — |
| ibn-wardan | `madani-first` | المدني الأول | `madani-first` | 6,214 | no | 3:92 not counted (abu-jafar); 3:97 counted (abu-jafar); 37:167 not counted (abu-jafar); 67:9 not counted (abu-jafar); 80:24 not counted (abu-jafar); 81:26 not counted (abu-jafar) | — |
| ibn-jammaz | `madani-first` | المدني الأول | `madani-first` | 6,214 | no | 3:92 not counted (abu-jafar); 3:97 counted (abu-jafar); 37:167 not counted (abu-jafar); 67:9 not counted (abu-jafar); 80:24 not counted (abu-jafar); 81:26 not counted (abu-jafar) | — |
| ruways | `basri` | البصري | `basri` | 6,204 | no | — | — |
| rawh | `basri` | البصري | `basri` | 6,206 | no | — | 84:7 counted; 84:10 counted |
| ishaq | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | — |
| idris | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | — |
| hafs-islamweb | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | None not counted; None counted |
| shubah-islamweb | `kufi` | الكوفي | `kufi` | 6,236 | yes | — | — |
| bazzi-islamweb | `makki` | المكي | `makki` | 6,220 | yes | 78:40 counted () | None not counted; None counted; 86:15 not counted; 91:14 counted |
| qalun-islamweb | `madani-first` | المدني الأول | `madani-last` **≠** | 6,214 | no | 3:92 not counted (abu-jafar); 3:97 counted (abu-jafar); 37:167 not counted (abu-jafar); 67:9 not counted (abu-jafar); 80:24 not counted (abu-jafar); 81:26 not counted (abu-jafar) | — |
| warsh-islamweb | `madani-last` | المدني الأخير | `madani-last` | 6,213 | no | — | 67:9 not counted |
| duri-islamweb | `basri` | البصري | `basri` | 6,204 | no | — | 8:42 not counted; None counted; None not counted; 38:84 counted |
| susi-islamweb | `basri` | البصري | `basri` | 6,204 | no | — | 8:42 not counted; None counted |

| edition | `hafs` | `shubah` | `warsh` | `qalun` | `duri` | `susi` | `bazzi` | `qunbul` | `ibn-dhakwan` | `duri-kisai` | `hisham` | `khalaf` | `khallad` | `abu-al-harith` | `ibn-wardan` | `ibn-jammaz` | `ruways` | `rawh` | `ishaq` | `idris` | `hafs-islamweb` | `shubah-islamweb` | `bazzi-islamweb` | `qalun-islamweb` | `warsh-islamweb` | `duri-islamweb` | `susi-islamweb` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `hafs` | — | 0 | 140 | 140 | 133 | 134 | 150 | 154 | 140 | 0 | 140 | 2 | 0 | 0 | 136 | 136 | 128 | 126 | 0 | 0 | 2 | 0 | 154 | 136 | 139 | 128 | 128 |
| `shubah` | 0 | — | 140 | 140 | 133 | 134 | 150 | 154 | 140 | 0 | 140 | 2 | 0 | 0 | 136 | 136 | 128 | 126 | 0 | 0 | 2 | 0 | 154 | 136 | 139 | 128 | 128 |
| `warsh` | 140 | 140 | — | 0 | 57 | 56 | 48 | 52 | 108 | 140 | 108 | 142 | 140 | 140 | 62 | 62 | 100 | 98 | 140 | 140 | 142 | 140 | 52 | 62 | 1 | 104 | 102 |
| `qalun` | 140 | 140 | 0 | — | 57 | 56 | 48 | 52 | 108 | 140 | 108 | 142 | 140 | 140 | 62 | 62 | 100 | 98 | 140 | 140 | 142 | 140 | 52 | 62 | 1 | 104 | 102 |
| `duri` | 133 | 133 | 57 | 57 | — | 1 | 39 | 37 | 107 | 133 | 107 | 135 | 133 | 133 | 5 | 5 | 97 | 95 | 133 | 133 | 135 | 133 | 39 | 5 | 56 | 101 | 99 |
| `susi` | 134 | 134 | 56 | 56 | 1 | — | 38 | 36 | 108 | 134 | 108 | 136 | 134 | 134 | 6 | 6 | 98 | 96 | 134 | 134 | 136 | 134 | 38 | 6 | 57 | 102 | 100 |
| `bazzi` | 150 | 150 | 48 | 48 | 39 | 38 | — | 6 | 118 | 150 | 118 | 152 | 150 | 150 | 44 | 44 | 106 | 104 | 150 | 150 | 152 | 150 | 4 | 44 | 49 | 110 | 108 |
| `qunbul` | 154 | 154 | 52 | 52 | 37 | 36 | 6 | — | 122 | 154 | 122 | 156 | 154 | 154 | 42 | 42 | 110 | 108 | 154 | 154 | 156 | 154 | 6 | 42 | 53 | 114 | 112 |
| `ibn-dhakwan` | 140 | 140 | 108 | 108 | 107 | 108 | 118 | 122 | — | 140 | 0 | 142 | 140 | 140 | 110 | 110 | 84 | 86 | 140 | 140 | 142 | 140 | 122 | 110 | 107 | 88 | 86 |
| `duri-kisai` | 0 | 0 | 140 | 140 | 133 | 134 | 150 | 154 | 140 | — | 140 | 2 | 0 | 0 | 136 | 136 | 128 | 126 | 0 | 0 | 2 | 0 | 154 | 136 | 139 | 128 | 128 |
| `hisham` | 140 | 140 | 108 | 108 | 107 | 108 | 118 | 122 | 0 | 140 | — | 142 | 140 | 140 | 110 | 110 | 84 | 86 | 140 | 140 | 142 | 140 | 122 | 110 | 107 | 88 | 86 |
| `khalaf` | 2 | 2 | 142 | 142 | 135 | 136 | 152 | 156 | 142 | 2 | 142 | — | 2 | 2 | 138 | 138 | 130 | 128 | 2 | 2 | 4 | 2 | 156 | 138 | 141 | 130 | 130 |
| `khallad` | 0 | 0 | 140 | 140 | 133 | 134 | 150 | 154 | 140 | 0 | 140 | 2 | — | 0 | 136 | 136 | 128 | 126 | 0 | 0 | 2 | 0 | 154 | 136 | 139 | 128 | 128 |
| `abu-al-harith` | 0 | 0 | 140 | 140 | 133 | 134 | 150 | 154 | 140 | 0 | 140 | 2 | 0 | — | 136 | 136 | 128 | 126 | 0 | 0 | 2 | 0 | 154 | 136 | 139 | 128 | 128 |
| `ibn-wardan` | 136 | 136 | 62 | 62 | 5 | 6 | 44 | 42 | 110 | 136 | 110 | 138 | 136 | 136 | — | 0 | 100 | 98 | 136 | 136 | 138 | 136 | 44 | 0 | 61 | 104 | 102 |
| `ibn-jammaz` | 136 | 136 | 62 | 62 | 5 | 6 | 44 | 42 | 110 | 136 | 110 | 138 | 136 | 136 | 0 | — | 100 | 98 | 136 | 136 | 138 | 136 | 44 | 0 | 61 | 104 | 102 |
| `ruways` | 128 | 128 | 100 | 100 | 97 | 98 | 106 | 110 | 84 | 128 | 84 | 130 | 128 | 128 | 100 | 100 | — | 2 | 128 | 128 | 130 | 128 | 110 | 100 | 99 | 4 | 2 |
| `rawh` | 126 | 126 | 98 | 98 | 95 | 96 | 104 | 108 | 86 | 126 | 86 | 128 | 126 | 126 | 98 | 98 | 2 | — | 126 | 126 | 128 | 126 | 108 | 98 | 97 | 6 | 4 |
| `ishaq` | 0 | 0 | 140 | 140 | 133 | 134 | 150 | 154 | 140 | 0 | 140 | 2 | 0 | 0 | 136 | 136 | 128 | 126 | — | 0 | 2 | 0 | 154 | 136 | 139 | 128 | 128 |
| `idris` | 0 | 0 | 140 | 140 | 133 | 134 | 150 | 154 | 140 | 0 | 140 | 2 | 0 | 0 | 136 | 136 | 128 | 126 | 0 | — | 2 | 0 | 154 | 136 | 139 | 128 | 128 |
| `hafs-islamweb` | 2 | 2 | 142 | 142 | 135 | 136 | 152 | 156 | 142 | 2 | 142 | 4 | 2 | 2 | 138 | 138 | 130 | 128 | 2 | 2 | — | 2 | 156 | 138 | 141 | 130 | 130 |
| `shubah-islamweb` | 0 | 0 | 140 | 140 | 133 | 134 | 150 | 154 | 140 | 0 | 140 | 2 | 0 | 0 | 136 | 136 | 128 | 126 | 0 | 0 | 2 | — | 154 | 136 | 139 | 128 | 128 |
| `bazzi-islamweb` | 154 | 154 | 52 | 52 | 39 | 38 | 4 | 6 | 122 | 154 | 122 | 156 | 154 | 154 | 44 | 44 | 110 | 108 | 154 | 154 | 156 | 154 | — | 44 | 53 | 114 | 112 |
| `qalun-islamweb` | 136 | 136 | 62 | 62 | 5 | 6 | 44 | 42 | 110 | 136 | 110 | 138 | 136 | 136 | 0 | 0 | 100 | 98 | 136 | 136 | 138 | 136 | 44 | — | 61 | 104 | 102 |
| `warsh-islamweb` | 139 | 139 | 1 | 1 | 56 | 57 | 49 | 53 | 107 | 139 | 107 | 141 | 139 | 139 | 61 | 61 | 99 | 97 | 139 | 139 | 141 | 139 | 53 | 61 | — | 103 | 101 |
| `duri-islamweb` | 128 | 128 | 104 | 104 | 101 | 102 | 110 | 114 | 88 | 128 | 88 | 130 | 128 | 128 | 104 | 104 | 4 | 6 | 128 | 128 | 130 | 128 | 114 | 104 | 103 | — | 2 |
| `susi-islamweb` | 128 | 128 | 102 | 102 | 99 | 100 | 108 | 112 | 86 | 128 | 86 | 130 | 128 | 128 | 102 | 102 | 2 | 4 | 128 | 128 | 130 | 128 | 112 | 102 | 101 | 2 | — |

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
| 1 | Al-Fātiḥah | 29 | 9 | 17 | 1 | 0 | 0 | 2 | 69.0 |
| 2 | Al-Baqarah | 6,117 | 2998 | 3036 | 37 | 24 | 19 | 3 | 3.6 |
| 3 | Āl-‘Imrān | 3,481 | 1684 | 1749 | 31 | 9 | 4 | 4 | 2.3 |
| 4 | An-Nisā’ | 3,747 | 1712 | 1996 | 26 | 8 | 1 | 4 | 1.3 |
| 5 | Al-Mā’idah | 2,804 | 1303 | 1469 | 11 | 19 | 2 | 0 | 0.7 |
| 6 | Al-An‘ām | 3,050 | 1548 | 1463 | 30 | 5 | 4 | 0 | 1.3 |
| 7 | Al-A‘rāf | 3,320 | 1698 | 1588 | 19 | 7 | 7 | 1 | 2.4 |
| 8 | Al-Anfāl | 1,234 | 566 | 651 | 9 | 3 | 5 | 0 | 4.1 |
| 9 | At-Taubah | 2,499 | 1142 | 1339 | 14 | 0 | 3 | 1 | 1.6 |
| 10 | Yūnus | 1,833 | 958 | 851 | 15 | 4 | 1 | 4 | 2.7 |
| 11 | Hūd | 1,917 | 1016 | 890 | 6 | 3 | 0 | 2 | 1.0 |
| 12 | Yūsuf | 1,777 | 918 | 833 | 21 | 4 | 1 | 0 | 0.6 |
| 13 | Ar-Ra‘d | 854 | 422 | 423 | 5 | 2 | 0 | 2 | 2.3 |
| 14 | Ibrāhīm | 830 | 398 | 427 | 2 | 1 | 2 | 0 | 2.4 |
| 15 | Al-Ḥijr | 654 | 382 | 267 | 4 | 0 | 0 | 1 | 1.5 |
| 16 | An-Naḥl | 1,844 | 905 | 917 | 21 | 1 | 0 | 0 | 0.0 |
| 17 | Al-Isrā’ | 1,556 | 748 | 786 | 14 | 6 | 2 | 0 | 1.3 |
| 18 | Al-Kahf | 1,579 | 729 | 828 | 13 | 5 | 4 | 0 | 2.5 |
| 19 | Maryam | 961 | 445 | 506 | 7 | 2 | 1 | 0 | 1.0 |
| 20 | Ṭā-Hā | 1,335 | 677 | 634 | 16 | 7 | 1 | 0 | 0.7 |
| 21 | Al-Anbiyā’ | 1,169 | 614 | 539 | 10 | 3 | 3 | 0 | 2.6 |
| 22 | Al-Ḥajj | 1,274 | 616 | 644 | 11 | 3 | 0 | 0 | 0.0 |
| 23 | Al-Mu’minūn | 1,050 | 550 | 487 | 7 | 2 | 4 | 0 | 3.8 |
| 24 | An-Nūr | 1,316 | 606 | 699 | 11 | 0 | 0 | 0 | 0.0 |
| 25 | Al-Furqān | 893 | 410 | 468 | 10 | 4 | 1 | 0 | 1.1 |
| 26 | Ash-Shu‘arā’ | 1,318 | 681 | 625 | 4 | 5 | 3 | 0 | 2.3 |
| 27 | An-Naml | 1,151 | 602 | 528 | 14 | 3 | 2 | 2 | 3.5 |
| 28 | Al-Qaṣaṣ | 1,430 | 766 | 647 | 6 | 9 | 2 | 0 | 1.4 |
| 29 | Al-‘Ankabūt | 976 | 475 | 491 | 7 | 3 | 0 | 0 | 0.0 |
| 30 | Ar-Rūm | 817 | 397 | 408 | 10 | 0 | 2 | 0 | 2.4 |
| 31 | Luqmān | 546 | 272 | 271 | 2 | 1 | 0 | 0 | 0.0 |
| 32 | As-Sajdah | 372 | 201 | 169 | 1 | 1 | 0 | 0 | 0.0 |
| 33 | Al-Aḥzāb | 1,287 | 572 | 693 | 16 | 0 | 6 | 0 | 4.7 |
| 34 | Saba’ | 883 | 451 | 416 | 14 | 2 | 0 | 0 | 0.0 |
| 35 | Fāṭir | 775 | 389 | 380 | 3 | 2 | 1 | 0 | 1.3 |
| 36 | Yā-Sīn | 725 | 334 | 381 | 7 | 0 | 1 | 2 | 4.1 |
| 37 | Aṣ-Ṣāffāt | 861 | 454 | 400 | 4 | 1 | 1 | 1 | 2.3 |
| 38 | Ṣād | 733 | 398 | 330 | 4 | 1 | 0 | 0 | 0.0 |
| 39 | Az-Zumar | 1,172 | 600 | 560 | 6 | 1 | 3 | 2 | 4.3 |
| 40 | Ghāfir | 1,219 | 611 | 594 | 4 | 7 | 3 | 0 | 2.5 |
| 41 | Fuṣṣilat | 794 | 392 | 398 | 2 | 1 | 1 | 0 | 1.3 |
| 42 | Ash-Shūra | 860 | 405 | 447 | 7 | 0 | 1 | 0 | 1.2 |
| 43 | Az-Zukhruf | 830 | 413 | 404 | 9 | 2 | 2 | 0 | 2.4 |
| 44 | Ad-Dukhān | 346 | 183 | 160 | 2 | 1 | 0 | 0 | 0.0 |
| 45 | Al-Jāthiyah | 488 | 245 | 238 | 4 | 1 | 0 | 0 | 0.0 |
| 46 | Al-Aḥqāf | 643 | 330 | 301 | 7 | 3 | 2 | 0 | 3.1 |
| 47 | Muḥammad | 539 | 234 | 300 | 5 | 0 | 0 | 0 | 0.0 |
| 48 | Al-Fatḥ | 560 | 246 | 305 | 9 | 0 | 0 | 0 | 0.0 |
| 49 | Al-Ḥujurāt | 347 | 160 | 182 | 4 | 1 | 0 | 0 | 0.0 |
| 50 | Qāf | 373 | 221 | 148 | 2 | 2 | 0 | 0 | 0.0 |
| 51 | Adh-Dhāriyāt | 360 | 176 | 180 | 4 | 0 | 0 | 0 | 0.0 |
| 52 | Aṭ-Ṭūr | 312 | 160 | 147 | 5 | 0 | 0 | 0 | 0.0 |
| 53 | An-Najm | 360 | 165 | 189 | 4 | 1 | 1 | 0 | 2.8 |
| 54 | Al-Qamar | 342 | 179 | 160 | 2 | 1 | 0 | 0 | 0.0 |
| 55 | Ar-Raḥmān | 351 | 224 | 109 | 1 | 13 | 4 | 0 | 11.4 |
| 56 | Al-Wāqi‘ah | 379 | 192 | 184 | 1 | 1 | 0 | 1 | 2.6 |
| 57 | Al-Ḥadīd | 574 | 257 | 309 | 5 | 0 | 1 | 2 | 5.2 |
| 58 | Al-Mujādilah | 472 | 233 | 232 | 6 | 0 | 1 | 0 | 2.1 |
| 59 | Al-Ḥashr | 445 | 194 | 247 | 2 | 1 | 1 | 0 | 2.2 |
| 60 | Al-Mumtaḥanah | 348 | 149 | 197 | 1 | 0 | 1 | 0 | 2.9 |
| 61 | Aṣ-Ṣaff | 221 | 107 | 109 | 1 | 2 | 2 | 0 | 9.0 |
| 62 | Al-Jumu‘ah | 175 | 78 | 97 | 0 | 0 | 0 | 0 | 0.0 |
| 63 | Al-Munāfiqūn | 180 | 86 | 93 | 1 | 0 | 0 | 0 | 0.0 |
| 64 | At-Taghābun | 241 | 113 | 124 | 4 | 0 | 0 | 0 | 0.0 |
| 65 | Aṭ-Ṭalāq | 287 | 143 | 140 | 1 | 0 | 3 | 0 | 10.5 |
| 66 | At-Taḥrīm | 249 | 119 | 123 | 1 | 3 | 3 | 0 | 12.0 |
| 67 | Al-Mulk | 333 | 150 | 181 | 2 | 0 | 0 | 0 | 0.0 |
| 68 | Al-Qalam | 300 | 179 | 119 | 0 | 2 | 0 | 0 | 0.0 |
| 69 | Al-Ḥāqqah | 258 | 138 | 117 | 3 | 0 | 0 | 0 | 0.0 |
| 70 | Al-Ma‘ārij | 217 | 103 | 110 | 4 | 0 | 0 | 0 | 0.0 |
| 71 | Nūḥ | 226 | 91 | 134 | 1 | 0 | 0 | 0 | 0.0 |
| 72 | Al-Jinn | 286 | 128 | 154 | 1 | 0 | 1 | 2 | 10.5 |
| 73 | Al-Muzzammil | 199 | 89 | 108 | 0 | 0 | 0 | 2 | 10.1 |
| 74 | Al-Muddaththir | 255 | 135 | 117 | 1 | 0 | 2 | 0 | 7.8 |
| 75 | Al-Qiyāmah | 164 | 83 | 76 | 3 | 0 | 0 | 2 | 12.2 |
| 76 | Al-Insān | 243 | 104 | 138 | 1 | 0 | 0 | 0 | 0.0 |
| 77 | Al-Mursalāt | 181 | 92 | 87 | 2 | 0 | 0 | 0 | 0.0 |
| 78 | An-Naba’ | 173 | 68 | 102 | 1 | 2 | 0 | 0 | 0.0 |
| 79 | An-Nāzi‘āt | 179 | 81 | 96 | 2 | 0 | 0 | 0 | 0.0 |
| 80 | ‘Abasa | 133 | 64 | 69 | 0 | 0 | 0 | 0 | 0.0 |
| 81 | At-Takwīr | 104 | 55 | 47 | 0 | 1 | 1 | 0 | 9.6 |
| 82 | Al-Infiṭār | 80 | 42 | 37 | 1 | 0 | 0 | 0 | 0.0 |
| 83 | Al-Muṭaffifīn | 169 | 85 | 82 | 2 | 0 | 0 | 0 | 0.0 |
| 84 | Al-Inshiqāq | 107 | 62 | 45 | 0 | 0 | 0 | 0 | 0.0 |
| 85 | Al-Burūj | 109 | 51 | 58 | 0 | 0 | 0 | 0 | 0.0 |
| 86 | Aṭ-Ṭāriq | 61 | 30 | 31 | 0 | 0 | 0 | 0 | 0.0 |
| 87 | Al-A‘lā | 72 | 33 | 38 | 1 | 0 | 0 | 0 | 0.0 |
| 88 | Al-Ghāshiyah | 92 | 49 | 42 | 1 | 0 | 0 | 0 | 0.0 |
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
| 100 | Al-‘Ādiyāt | 40 | 21 | 19 | 0 | 0 | 0 | 0 | 0.0 |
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
