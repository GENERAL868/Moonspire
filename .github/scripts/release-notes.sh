#!/usr/bin/env bash
# Writes the text of a release: what the changelogs say about the version, in English and
# Arabic, and how to install and check the file.
# Usage: release-notes.sh <version> <file>
set -euo pipefail
version="$1"
file="$2"
cd "$(dirname "$0")/../.."

part() {
  # Releases show every line break, so wrapped lines are joined first
  awk -v start="## [$version]" '
    index($0, start) == 1 { on = 1; next }
    on && (/^## / || /^\[.*\]: /) { exit }
    on && /^  [^ ]/ { sub(/^ +/, " "); line = line $0; next }
    on { if (started) print line; line = $0; started = 1 }
    END { print line }
  ' "$1"
}

part CHANGELOG.md
sed -e "s/{version}/$version/g" -e "s/{file}/$file/g" -e "s/{android}/$(grep -oE 'minSdkVersion="[0-9]+"' app/AndroidManifest.xml | grep -oE '[0-9]+' | sed 's/^23$/6.0/; s/^26$/8.0/')/g" .github/release-notes.md
printf '\n<details>\n<summary><b>بالعربية</b></summary>\n\n<div dir="rtl">\n'
part CHANGELOG.ar.md | sed -e 's/^### Added$/### الجديد/' -e 's/^### Changed$/### ما تغيّر/' -e 's/^### Fixed$/### ما أُصلح/'
printf '\n</div>\n</details>\n'
