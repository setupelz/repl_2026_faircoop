#!/bin/sh
# Download the 32 reporting workbooks from the v1.0.0 release assets into
# Data/ and verify them against Data/MANIFEST.md5. Skips a workbook already
# present with the right checksum. Run from the repository root (make download).
set -eu

REL="https://github.com/setupelz/repl_2026_faircoop/releases/download/v1.0.0"
cd "$(dirname "$0")/../Data"

if command -v md5sum >/dev/null 2>&1; then
  sum() { md5sum "$1" | cut -d' ' -f1; }
else
  sum() { md5 -q "$1"; }
fi

fail=0
while read -r hash file; do
  [ -n "$file" ] || continue
  if [ -f "$file" ] && [ "$(sum "$file")" = "$hash" ]; then
    continue
  fi
  echo "downloading $file"
  curl -fsSL --retry 3 -o "$file.part" "$REL/$file"
  mv "$file.part" "$file"
  if [ "$(sum "$file")" != "$hash" ]; then
    echo "checksum mismatch: $file" >&2
    fail=1
  fi
done < MANIFEST.md5

[ "$fail" -eq 0 ] || exit 1
echo "all $(wc -l < MANIFEST.md5 | tr -d ' ') workbooks present and verified"
