#!/bin/sh
# Build the review preview for Netlify drag-and-drop: every issue readable, hidden
# from search engines, without the design mockups or "still to check" notes.
# Output: ../working/netlify-review/site/ (the folder) and a dated ZIP beside it.
set -e
cd "$(dirname "$0")/.."
OUT=../working/netlify-review
# iCloud can briefly hold files in the old folder; try again after a pause.
rm -rf "$OUT/site" 2>/dev/null || { sleep 3; rm -rf "$OUT/site"; }
PUBLIC_REVIEW=1 npx astro build --outDir "$OUT/site"
rm -rf "$OUT/site/mockups"
printf 'User-agent: *\nDisallow: /\n' > "$OUT/site/robots.txt"
# Web-size images: the originals in public/ stay full size.
python3 scripts/shrink-images.py "$OUT/site"
ZIP="machinegun-review-$(date +%Y-%m-%d).zip"
rm -f "$OUT/$ZIP"
(cd "$OUT/site" && zip -qr "../$ZIP" . -x '.DS_Store')
echo "Built $OUT/site and $OUT/$ZIP"
