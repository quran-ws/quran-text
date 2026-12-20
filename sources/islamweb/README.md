# islamweb muṣḥaf documents (tier 2)

Everything under this directory is derived from PDFs that islamweb hosts at
`https://dl2.islamweb.net/Audio_Path/quran_list/<slug>/quran.pdf`, one per
riwāyah. **They are not data releases by the muṣḥaf's publisher.** Each is a
Word document of unnamed authorship, set in the King Fahd Complex's 2005
"HQPB" symbol fonts and distilled to PDF between 2005 and 2018. Their
provenance is weaker than the KFGQPC packages', and the build says so in every
file it derives from them: `provenance.tier` is 2, `provenance.text.origin`
names the host and the document, and `provenance.decoder` names the table that
read it and the accuracy that table was measured at. See `docs/sources.md`,
*Tier 2*.

| in each `<slug>/` | what it is | committed |
|---|---|---|
| `quran.pdf` | the document as downloaded | no — 4–11 MB each; `SOURCE.json` records it |
| `SOURCE.json` | URL, SHA-256, size, the PDF's own metadata, when it was fetched, which extractor wrote the stream | yes |
| `glyphs.json.gz` | the glyph stream: pages → lines → tokens → `[font, glyph id, colour, is-mark]`, with āyah medallions, the basmalah ligature, ۞ and sūrah headers recognised | yes |

`decoder/table-v1.json` is the glyph → Unicode table and `decoder/calibration.json`
its measured accuracy. Both are written by `pipeline/tools/hqpb_calibrate.py`;
the streams by `pipeline/tools/hqpb_extract.py` (needs PyMuPDF in `.venv`).
The build (`pipeline/build.py`) reads only the committed stream and table.
`decoder/audit.json` lists what `pipeline/tools/hqpb_audit.py` flags in the
published texts, and `decoder/audit-accepted.json` what of that was looked at on
the page and found to be as the document prints it (`docs/known-issues.md` §20).

## Which documents

| slug | riwāyah | used as |
|---|---|---|
| `qaloon`, `shuaba`, `warsh` | Qālūn, Shuʿbah, Warsh | what the decoder is learned on, and tier-2 muṣḥafs `qalun-islamweb`, `shubah-islamweb`, `warsh-islamweb` beside the KFGQPC ones |
| `hafs`, `bazzi`, `dori`, `alsosi` | Ḥafṣ, Bazzī, Dūrī and Sūsī ʿan Abī ʿAmr | from archive.org (see below); `hafs-islamweb`, `bazzi-islamweb`, `duri-islamweb`, `susi-islamweb`; never learned from, so `calibration.json` → `compared` measures the decoder on them |
| `qunbol` | Qunbul | tier-2 muṣḥaf `qunbul` |
| `thakwaan` | Ibn Dhakwān | from archive.org; `ibn-dhakwan` |
| `dori2` | al-Dūrī ʿan al-Kisāʾī | from archive.org; `duri-kisai` |
| `hesham` | Hishām | tier-2 muṣḥaf `hisham` |
| `khalaf`, `khallad` | Khalaf, Khallād ʿan Ḥamzah | `khalaf`, `khallad` |
| `alhareth` | Abū al-Ḥārith ʿan al-Kisāʾī | `abu-al-harith` |
| `wardan`, `jammaz` | Ibn Wardān, Ibn Jammāz ʿan Abī Jaʿfar | `ibn-wardan`, `ibn-jammaz` |
| `ruwis`, `rawh` | Ruways, Rawḥ ʿan Yaʿqūb | `ruways`, `rawh` |
| `eshaq` | Isḥāq ʿan Khalaf al-ʿĀshir | `ishaq` |
| `edris` | labelled Idrīs; glyph-for-glyph identical to `eshaq` | **not published** (`docs/known-issues.md` §17) |

**From archive.org, not from islamweb's host.** islamweb's `hafs`, `dori`,
`alsosi`, `thakwaan` and `dori2` files are now page scans (img2pdf, 2025–2026)
with no text layer, and it has no file for al-Bazzī. The text documents those
scans replaced were uploaded to archive.org by a third party in May 2023 as
«… من مرفوعات الشبكة الإسلامية»; `ARCHIVE.json` lists the six items, and their
`SOURCE.json` records the archive.org URL in place of islamweb's. The
archive.org copy of Hishām is byte for byte the file islamweb serves; that is
the evidence the uploads are islamweb's documents.
