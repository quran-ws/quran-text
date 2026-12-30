#!/usr/bin/env python3
"""Lay out one release of the texts for the CDN.  Writes to dist/ only; uploads nothing.

    python3 pipeline/release.py 1.0.0

``dist/text/v1.0.0/`` holds the texts, the layers, the ready muṣḥafs, their
index, the fonts, the print fonts, the schema of a ready muṣḥaf and the notices.  Its
``manifest.json`` names every muṣḥaf (riwāyah, publisher, year and what the
year rests on, pages, āyahs) and the SHA-256 of every file.  A version folder never changes
once published, so an existing one is refused.  ``dist/text/latest.json`` names
the newest version, in the form the other families of cdn.quran.ws use.
``scripts/publish-cdn.sh`` uploads the result.
"""

import datetime
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://cdn.quran.ws/text"
PARTS = ("mushafs.json", "texts", "layers", "mushafs", "fonts", "print-fonts")
# What the files need beside them: the terms, the formats, and where the signs
# of the modified font come from.
NOTICES = {"LICENSE": "LICENSE", "LICENSES": "LICENSES", "NOTICE.md": "NOTICE.md",
           "CHANGELOG.md": "CHANGELOG.md",
           "schema/mushaf-1.1.json": "schema/mushaf-1.1.json",
           "fonts/hafs-1405-modified/README.md": "print-fonts/README.md",
           "fonts/hafs-1405-modified/preview.png": "print-fonts/preview.png",
           "fonts/hafs-1405-modified/changes.json": "print-fonts/changes.json"}
REPOSITORY = "https://github.com/quran-ws/quran-text"
PUBLISHERS = {"kfgqpc": {"name_en": "King Fahd Glorious Qur'an Printing Complex",
                         "name_ar": "مجمع الملك فهد لطباعة المصحف الشريف",
                         "url": "https://qurancomplex.gov.sa"}}
IDENTITY = ("id", "name_en", "name_ar", "riwayah", "publisher", "year_hijri", "year_basis",
            "variant", "scope", "page_count", "ayah_count", "counting_system", "text", "text_version", "font", "print_font")


def copy(source: Path, target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    (shutil.copytree if source.is_dir() else shutil.copy)(source, target)


def release(version: str, root: Path, out: Path, commit: str) -> Path:
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise SystemExit(f"{version!r} is not a version such as 1.0.0")
    folder = out / "text" / f"v{version}"
    if folder.exists():
        raise SystemExit(f"{folder} exists; a published version does not change")
    folder.mkdir(parents=True)
    for part in PARTS:
        copy(root / "data" / part, folder / part)
    for source, target in NOTICES.items():
        copy(root / source, folder / target)
    # Paths in the index are the repository's; here the folder is the root.
    index = (folder / "mushafs.json").read_text(encoding="utf-8").replace('"path": "data/', '"path": "')
    (folder / "mushafs.json").write_text(index, encoding="utf-8")
    mushafs = []
    texts = {t["id"]: t for t in json.loads(index)["texts"]}
    for m in json.loads(index)["mushafs"]:
        if m["status"] == "published":
            mushafs.append({k: m[k] for k in IDENTITY}
                           | {k: texts[m["text"]][k] for k in ("qiraah_en", "qiraah_ar")}
                           | {"files": {k: f["path"] for k, f in m["files"].items()}})
    files = [{"name": p.relative_to(folder).as_posix(), "bytes": p.stat().st_size,
              "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
             for p in sorted(folder.rglob("*")) if p.is_file()]
    manifest = {"version": f"v{version}", "release": f"v{version}", "base": f"{BASE}/v{version}/",
                "encoding": "identity", "dataset": json.loads(index)["generated"],
                "repository": REPOSITORY, "commit": commit,
                "paths": "Inside the files, a path under data/ is in this folder without data/ if "
                         "`files` lists it; any other path is in the repository at this commit.",
                "publishers": PUBLISHERS, "mushafs": mushafs, "files": files}
    (folder / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    (out / "text" / "latest.json").write_text(
        json.dumps({"version": f"v{version}", "manifest": f"{BASE}/v{version}/manifest.json",
                    "updated": now}, indent=2) + "\n", encoding="utf-8")
    return folder


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout.strip()
    print(release(sys.argv[1], ROOT, ROOT / "dist", head))
