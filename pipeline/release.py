#!/usr/bin/env python3
"""Lay out one release of the texts for the CDN.  Writes to dist/ only; uploads nothing.

    python3 pipeline/release.py 0.3.0

``dist/text/v0.3.0/`` holds the texts, the layers, the ready muṣḥafs, their
index, the fonts and the print fonts, with a manifest of SHA-256.  A version folder never changes
once published, so an existing one is refused.  ``dist/text/latest.json`` names
the newest version.
"""

import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARTS = ("mushafs.json", "texts", "layers", "mushafs", "fonts", "print-fonts")


def release(version: str, data: Path, out: Path) -> Path:
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise SystemExit(f"{version!r} is not a version such as 0.3.0")
    folder = out / "text" / f"v{version}"
    if folder.exists():
        raise SystemExit(f"{folder} exists; a published version does not change")
    folder.mkdir(parents=True)
    for part in PARTS:
        copy = shutil.copytree if (data / part).is_dir() else shutil.copy
        copy(data / part, folder / part)
    # Paths in the index are the repository's; here the folder is the root.
    index = (folder / "mushafs.json").read_text(encoding="utf-8").replace('"path": "data/', '"path": "')
    (folder / "mushafs.json").write_text(index, encoding="utf-8")
    files = [{"path": p.relative_to(folder).as_posix(), "bytes": p.stat().st_size,
              "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
             for p in sorted(folder.rglob("*")) if p.is_file()]
    manifest = {"format": "quran-release", "format_version": "1.0", "version": version, "files": files}
    (folder / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    (out / "text" / "latest.json").write_text(
        json.dumps({"version": version, "path": f"v{version}/"}) + "\n", encoding="utf-8")
    return folder


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    print(release(sys.argv[1], ROOT / "data", ROOT / "dist"))
