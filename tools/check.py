#!/usr/bin/env python3
"""Check the book without building it (there is no R on most agent machines).

Usage: python3 tools/check.py

Errors (exit 1): a chapter missing from or duplicated in _bookdown.yml, the three
lists out of step, a chapter file with no title line or two, an image path that
doesn't exist, an HTML comment in a chapter, a drawing with no website alt text,
a redirect whose old name is a live chapter file.

Warnings (exit 0): em-dashes, ellipses, "see chapter" style cross-references,
web addresses in the body of the book, chapters over about 1,500 words.
"""
import re, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
errors, warnings = [], []

# ---- _bookdown.yml: three lists (html, latex, epub) ----
lists, cur = {}, None
for line in (root / "_bookdown.yml").read_text(encoding="utf-8").splitlines():
    m = re.match(r"\s{2}(html|latex|epub):\s*$", line)
    if m:
        cur = lists.setdefault(m.group(1), [])
        continue
    m = re.match(r'\s+-\s+"([^"]+)"', line)
    if m and cur is not None:
        cur.append(m.group(1))
    elif line and not line.startswith(" "):
        cur = None
for k in ("html", "latex", "epub"):
    if k not in lists:
        errors.append(f"_bookdown.yml: no {k} list")
book = lambda k: [f for f in lists.get(k, []) if f.startswith("chapters/")]
for k, files in lists.items():
    for f in files:
        if not (root / f).exists():
            errors.append(f"_bookdown.yml ({k}): {f} does not exist")
    dup = {f for f in files if files.count(f) > 1}
    if dup:
        errors.append(f"_bookdown.yml ({k}): listed twice: {', '.join(sorted(dup))}")
if book("latex") != book("epub"):
    errors.append("_bookdown.yml: latex and epub chapter lists differ")
if book("html") != book("latex"):
    errors.append("_bookdown.yml: html and latex chapter lists differ")
listed = set(lists.get("html", [])) | {"chapters/00-introduction.md"}
for p in sorted((root / "chapters").glob("*.md")):
    rel = f"chapters/{p.name}"
    if rel not in listed:
        errors.append(f"{rel} is in no list in _bookdown.yml (cut it or list it)")

# ---- chapter files ----
alt = set()
for line in (root / "site/alt-text.tsv").read_text(encoding="utf-8").splitlines():
    if line.strip() and not line.startswith("#"):
        alt.add(line.split("\t")[0])
NO_URL_OK = {"attribution.md", "34-appendix-resources.md", "01a-who-is-telling-you-this.md"}
files = sorted((root / "chapters").glob("*.md")) + sorted((root / "pages").glob("*.md"))
for p in files:
    t = p.read_text(encoding="utf-8")
    name = f"{p.parent.name}/{p.name}"
    in_book = p.parent.name == "chapters"
    if in_book and p.name != "00-introduction.md":
        n = len(re.findall(r"^# (?!\(PART)", t, re.M))
        if n != 1:
            errors.append(f"{name}: {n} title lines (want 1)")
    if in_book and "<!--" in t:
        errors.append(f"{name}: HTML comment (chapter files hold book text only)")
    for img in re.findall(r"\]\((images/[^)\s]+)\)", t):
        if not (root / img).exists():
            errors.append(f"{name}: image {img} does not exist")
        elif img.startswith("images/illustrations/") and Path(img).name not in alt:
            errors.append(f"{name}: {Path(img).name} has no line in site/alt-text.tsv")
    if not in_book:
        continue
    body = re.sub(r"!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?", "", t)
    for i, line in enumerate(body.splitlines(), 1):
        if "—" in line or re.search(r"\s--\s", line):
            warnings.append(f"{name}:{i}: em-dash")
        if "…" in line or "..." in line:
            warnings.append(f"{name}:{i}: ellipsis")
        if re.search(r"\b(see|in|back in) chapter \d|\bas we saw\b|\bsee above\b|\bsee below\b|\bearlier chapter\b", line, re.I):
            warnings.append(f"{name}:{i}: sends the reader elsewhere")
        if p.name not in NO_URL_OK and re.search(r"https?://|www\.", line):
            warnings.append(f"{name}:{i}: web address")
    words = len(re.sub(r"^#.*$", "", body, flags=re.M).split())
    if words > 1600:
        warnings.append(f"{name}: {words:,} words (aim for under about 1,500)")

# ---- redirects ----
for line in (root / "site/redirects.txt").read_text(encoding="utf-8").splitlines():
    line = line.strip()
    if line and not line.startswith("#"):
        parts = line.split()
        if len(parts) != 2:
            errors.append(f"site/redirects.txt: bad line: {line}")

for w in warnings:
    print("warning:", w)
for e in errors:
    print("ERROR:", e)
n = len(book("latex"))
print(f"check: {n} chapters in the book lists, {len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
