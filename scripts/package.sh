#!/usr/bin/env sh
# Rebuild dist/*.skill (zip files for uploading to the Claude app).
set -e
cd "$(dirname "$0")/.."
mkdir -p dist
for s in skills/*/; do
  name=$(basename "$s")
  rm -f "dist/$name.skill"
  (cd skills && zip -qr "../dist/$name.skill" "$name")
  echo "built dist/$name.skill"
done
