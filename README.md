<div align="center">

<img src=".github/banner.svg" alt="Quran Text — Data, Beta" width="820">

**Source-verified Quran text in sixteen riwayat — seven read from KFGQPC releases, nine decoded from islamweb documents and marked as such — with a shared word identity that connects corresponding words across them.**

<a href="https://quran.ws/blocks/quran-text"><img alt="See it work" src="https://img.shields.io/badge/See_it_work-15705D?style=for-the-badge&labelColor=102F29"></a>
<a href="https://quran.ws/docs/reference/quran-text"><img alt="Documentation" src="https://img.shields.io/badge/Documentation-102F29?style=for-the-badge&labelColor=102F29"></a>
<a href="https://text.quran.ws"><img alt="Download the text" src="https://img.shields.io/badge/Download_the_text-D6AD64?style=for-the-badge&labelColor=102F29"></a>

</div>

Use it when your application needs Quran text, supports multiple riwayat, or needs to match words and positions across different riwayat.

> نصوص القرآن في ستّ عشرة رواية، موثّقة المصدر — سبعٌ من إصدارات مجمع الملك فهد، وتسعٌ مفكوكة من وثائق إسلام ويب ومميَّزة بذلك — مع معرّف موحّد للكلمات يربط نظائرها بين الروايات.
>
> استخدمه عندما تحتاج نصّ القرآن في تطبيقك، أو تريد دعم أكثر من رواية، أو مطابقة الكلمات والمواضع بينها.

| | |
|---|---|
| **Package** | `@quran.ws/text` · `0.1.0` |
| **Riwayat** | 20: 7 from KFGQPC data releases (tier 1) + 13 decoded from islamweb documents (tier 2), each read page by page against a scanned print (see `docs/how-the-texts-were-made.md`) |
| **Words** | 77,434 numbered |
| **Licence** | CC BY 4.0 (the work), attribution waived for use inside a product · KFGQPC terms (the text) |

```sh
npm i @quran.ws/text
pip install quran-text
composer require quran-ws/quran-text
```

## Where the documentation is

Everything about using it lives on the site. This repository is the source.

| | |
|---|---|
| **Overview and demo** | [quran.ws/blocks/quran-text](https://quran.ws/blocks/quran-text) |
| **Reference** | [quran.ws/docs/reference/quran-text](https://quran.ws/docs/reference/quran-text) |
| **Download the text** | [text.quran.ws](https://text.quran.ws) |
| **Display Qur'an text** | [quran.ws/docs/build/display-text](https://quran.ws/docs/build/display-text) |
| **Search the text** | [quran.ws/docs/build/search](https://quran.ws/docs/build/search) |
| **Support multiple riwayat** | [quran.ws/docs/build/multiple-riwayat](https://quran.ws/docs/build/multiple-riwayat) |
| **Licensing in full** | [quran.ws/docs/reference/licensing](https://quran.ws/docs/reference/licensing) |

## What is in here

| | |
|---|---|
| `data/` | the built editions, plus the shared word index and the differences |
| `lib/` | six client libraries — JavaScript, Python, PHP, Dart, Swift, Kotlin — one API, no dependencies |
| `service/` | the download API behind text.quran.ws |
| `pipeline/` | KFGQPC packages and islamweb glyph streams → `data/`, reproducible from `sources/` |
| `sources/` | the KFGQPC packages and the islamweb glyph streams this is built from, each with its SHA-256 |
| `schema/` | the JSON shapes every file in `data/` conforms to |
| `conformance/` | the gates that must stay green |
| `skills/` | the agent skill for working with this data |
| `docs/` | how to work on this repository |

Issues and pull requests are welcome here. Everything that is not about *changing* this repository is on the site.
