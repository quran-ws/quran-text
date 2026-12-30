#!/usr/bin/env bash
# Publish one release of the texts to cdn.quran.ws/text/.
#
#   scripts/publish-cdn.sh 1.0.0                # lay out dist/text/v1.0.0, upload, check
#   scripts/publish-cdn.sh 1.0.0 --stage-only   # lay out only, upload nothing
#
# Run it on the commit the release tag names. A version folder is written once: the script
# stops if the version is on the CDN. manifest.json goes up last, because it marks the
# folder as published, and latest.json after it.
#
# Needs: python3, git, curl, rclone with a remote for the bucket (CDN_REMOTE).
set -euo pipefail
cd "$(dirname "$0")/.."

VERSION="${1:?usage: publish-cdn.sh <version> [--stage-only]}"
REMOTE="${CDN_REMOTE:-quranws:cdn-quran-ws}"
BASE="https://cdn.quran.ws/text"
[ -z "$(git status --porcelain)" ] || { echo "the tree has changes that are not committed" >&2; exit 1; }

rm -rf "dist/text/v$VERSION"
python3 pipeline/release.py "$VERSION"
[ "${2:-}" = --stage-only ] && exit 0

found=$(rclone lsf "$REMOTE/text/v$VERSION/")
[ -z "$found" ] || { echo "text/v$VERSION is on the CDN; a published version does not change" >&2; exit 1; }
put() { rclone copy --s3-no-check-bucket --header-upload "Cache-Control: $1" "${@:2}"; }
put "public, max-age=31536000, immutable" --exclude /manifest.json --transfers 8 "dist/text/v$VERSION" "$REMOTE/text/v$VERSION"
put "public, max-age=300" "dist/text/v$VERSION/manifest.json" "$REMOTE/text/v$VERSION"
put "public, max-age=300" dist/text/latest.json "$REMOTE/text"

# Every file, as a reader gets it, against the manifest.
python3 - "$BASE/v$VERSION/" <<'PY'
import concurrent.futures, hashlib, json, sys, urllib.request
base = sys.argv[1]
def get(name):
    request = urllib.request.Request(base + name, headers={"User-Agent": "quran-text-publish"})
    return urllib.request.urlopen(request, timeout=60).read()
files = json.loads(get("manifest.json"))["files"]
with concurrent.futures.ThreadPoolExecutor(8) as pool:
    bad = [f["name"] for f, body in zip(files, pool.map(lambda f: get(f["name"]), files))
           if hashlib.sha256(body).hexdigest() != f["sha256"]]
print(f"{len(files)} files on the CDN, {len(bad)} differ from the manifest", *bad)
sys.exit(bool(bad))
PY
echo "published $BASE/v$VERSION/manifest.json"
