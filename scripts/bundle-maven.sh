#!/usr/bin/env bash
# Zip what `gradle publish` wrote for one version, as Maven Central takes it.
#
#   scripts/bundle-maven.sh 1.0.0 /tmp/bundle.zip
#
# It stops if a file, a signature or a checksum is missing, or if the jar does not hold the
# current data. maven-metadata.xml stays out: Central writes its own.
set -euo pipefail
version="${1:?usage: bundle-maven.sh <version> <zip>}" zip="$(realpath -m "${2:?usage: bundle-maven.sh <version> <zip>}")"
cd "$(dirname "$0")/../lib/kotlin"
folder="ws/quran/quran-text/$version" name="quran-text-$version"
for file in "$name".{jar,pom,module} "$name"-{sources,javadoc}.jar; do
  for part in "$file" "$file".{asc,md5,sha1}; do
    [ -s "build/bundle/$folder/$part" ] || { echo "$part is missing" >&2; exit 1; }
  done
  [ "$(sha1sum < "build/bundle/$folder/$file" | cut -d' ' -f1)" = "$(cat "build/bundle/$folder/$file.sha1")" ] \
    || { echo "$file is not the file of its checksum" >&2; exit 1; }
done
unzip -p "build/bundle/$folder/$name.jar" hafs.json | cmp - src/main/resources/hafs.json
rm -f "$zip"
(cd build/bundle && zip -qrD "$zip" "$folder")
unzip -Z1 "$zip"
