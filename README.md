<div align="center">

<img src=".github/banner.svg" alt="Quran Text — Data, Beta" width="820">

**Source-verified Quran text in seven printed riwayat, with a shared word identity that connects corresponding words across them.**

<a href="https://text.quran.ws"><img alt="Download the text" src="https://img.shields.io/badge/Download_the_text-D6AD64?style=for-the-badge&labelColor=102F29"></a>

</div>

Use it when your application needs Quran text, supports multiple riwayat, or needs to match words and positions across different riwayat.

> نصوص القرآن في سبع روايات مطبوعة، موثّقة المصدر، مع معرّف موحّد للكلمات يربط نظائرها بين الروايات.
>
> استخدمه عندما تحتاج نصّ القرآن في تطبيقك، أو تريد دعم أكثر من رواية، أو مطابقة الكلمات والمواضع بينها.

| | |
|---|---|
| **Package** | `@quran.ws/text` · `0.1.1` |
| **Riwayat** | 7 printed |
| **Words** | 77,434 numbered |
| **Licence** | CC BY 4.0 (the work), attribution waived for use inside a product · KFGQPC terms (the text) |

```sh
npm i @quran.ws/text
pip install quran-text
composer require quran-ws/quran-text
```

## Mushafs

Each one is a print of the King Fahd Complex: its pages, lines and ayahs over the text of its riwayah.
The year is the one the print or its artwork gives; for 1405H it is the year the mushaf was
approved. `year_basis` in [`mushafs.json`](data/mushafs.json) says what each year rests on.

| Madinah Mushaf | Year | Pages | Ayahs | Name |
|---|---|---|---|---|
| Hafs from Asim | 1405H | 604 | 6,236 | `hafs-kfgqpc-1405` |
| Hafs from Asim | 1441H | 604 | 6,236 | `hafs-kfgqpc-1441` |
| Shubah from Asim | 1443H | 604 | 6,236 | `shubah-kfgqpc-1443` |
| Warsh from Nafi | 1442H | 604 | 6,214 | `warsh-kfgqpc-1442` |
| Qalun from Nafi | 1443H | 604 | 6,214 | `qalun-kfgqpc-1443` |
| al-Duri from Abu Amr | 1429H | 521 | 6,218 | `duri-kfgqpc-1429` |
| al-Duri from Abu Amr | 1436H | 604 | 6,217 | `duri-kfgqpc-1436` |
| al-Duri from Abu Amr | 1443H | 604 | 6,218 | `duri-kfgqpc-1443` |
| al-Susi from Abu Amr | 1437H | 604 | 6,217 | `susi-kfgqpc-1437` |

On the CDN, in folders that never change ([`latest.json`](https://cdn.quran.ws/text/latest.json) names the current version):

```sh
curl --compressed -O https://cdn.quran.ws/text/v1.0.0/mushafs/duri-kfgqpc-1443.json   # one mushaf, ready to use
curl --compressed -O https://cdn.quran.ws/text/v1.0.0/manifest.json                   # every mushaf and file, with SHA-256
```

The seventh riwayah, al-Bazzi, has its text in `data/` and no print yet.

## What is in here

| | |
|---|---|
| `data/` | the seven built editions, plus the shared word index and the 277 differences |
| `registry/` | every muṣḥaf by id, and the frozen word numbers; written by hand |
| `lib/` | six client libraries — JavaScript, Python, PHP, Dart, Swift, Kotlin — one API, no dependencies |
| `service/` | the download API behind text.quran.ws |
| `pipeline/` | KFGQPC packages → `data/`, reproducible from `sources/` |
| `sources/` | the published packages this is built from, each with its SHA-256 |
| `schema/` | the JSON shapes every file in `data/` conforms to |
| `conformance/` | the gates that must stay green |
| `skills/` | the agent skill for working with this data |
| `docs/` | how to work on this repository |

Issues and pull requests are welcome here. Everything that is not about *changing* this repository is on the site.
