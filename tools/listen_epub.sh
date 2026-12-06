#!/usr/bin/env bash
# Build the listening edition: _book/stopjerkingoff-listening.epub
# Usage: bash tools/listen_epub.sh   (needs pandoc and python3 with PyYAML)
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p _book
files=$(python3 - <<'PY'
import yaml
lst = yaml.safe_load(open('_bookdown.yml'))['rmd_files']['epub']
skip = {'index.Rmd', 'chapters/34-appendix-resources.md', 'chapters/attribution.md'}
print(' '.join(['chapters/00-introduction.md'] + [f for f in lst if f not in skip]))
PY
)
credits=$(mktemp --suffix=.md)
cat > "$credits" <<'MD'
# Credits {-}

The method in this book grew out of EasyPeasy, a free online book on quitting porn by a writer who goes by Hackauthor. EasyPeasy is itself based on Allen Carr's Easyway, first set out in The Easy Way to Stop Smoking. The credit for the method belongs to them. This book is not affiliated with or endorsed by either.

Bible quotations are from the World English Bible, which is in the public domain.

The text of this book is released under a Creative Commons Attribution-ShareAlike license. You may copy it, share it and adapt it, as long as you give credit and share your version the same way.

This is the listening edition. The print and e-book editions carry the drawings, the full credits and a list of places to find help. The book lives at stopjerkingoff dot com.
MD
intro=$(mktemp --suffix=.md)
printf '# The Liar and the Little Monster {- .unnumbered}\n\nThe Lazy Way to Kick Lust Out of Your Life for Good. The listening edition.\n\n' > "$intro"
# The Introduction file has no heading of its own (index.Rmd gives it one).
introbody=$(mktemp --suffix=.md)
{ printf '# Introduction {-}\n\n'; cat chapters/00-introduction.md; } > "$introbody"
files=${files/chapters\/00-introduction.md/$introbody}
pandoc "$intro" $files "$credits" \
  --from markdown --to epub3 --strip-comments \
  --lua-filter=tools/listen.lua \
  --metadata title="The Liar and the Little Monster (listening edition)" \
  --metadata lang=en-US --metadata rights="CC BY-SA 4.0" \
  --epub-cover-image=images/cover.png --epub-title-page=false \
  --css=epub.css --toc --toc-depth=1 \
  -o _book/stopjerkingoff-listening.epub
rm -f "$credits" "$intro" "$introbody"
echo "_book/stopjerkingoff-listening.epub"
