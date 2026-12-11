#!/usr/bin/env python3
"""Write editorial/BOOK-MAP.md: every chapter in reading order (the latex list in
_bookdown.yml, with the Introduction first), its part, file, words, listening
minutes, drawings and the lie it answers (the chapter's opening italic line).

Usage: python3 tools/book_map.py      (run after a chapter is added, cut or moved)
"""
import datetime, re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
WPM = 150  # listening speed
y = (root / "_bookdown.yml").read_text(encoding="utf-8").split("latex:")[1].split("epub:")[0]
files = ["chapters/00-introduction.md"] + [f for f in re.findall(r'"(.*?)"', y) if f.startswith("chapters/")]

rows, n, part, total = [], 0, "", 0
for f in files:
    t = re.sub(r"<!--.*?-->", "", (root / f).read_text(encoding="utf-8"), flags=re.S)
    title, attrs = None, ""
    for h, a in re.findall(r"^# (.+?)\s*(\{.*\})?$", t, re.M):
        if h.startswith("(PART"):
            part = h.split(") ", 1)[1]
        else:
            title, attrs = h, a
    drawings = len(re.findall(r"!\[", t))
    body = re.sub(r"!\[.*?\]\(.*?\)(\{.*?\})?", "", t)
    body = re.sub(r"^#.*$", "", body, flags=re.M)
    words = len(body.split())
    total += words
    paras = [p.strip() for p in body.split("\n\n") if p.strip()]
    first = paras[0] if paras else ""
    lie = first[1:-1] if re.fullmatch(r"\*[^*]+\*", first) else ""
    numbered = f != "chapters/00-introduction.md" and not re.search(r"\{-|unnumbered", attrs or "")
    if numbered:
        n += 1
    title = title or "Introduction"
    rows.append(f"| {n if numbered else ''} | {title} | {part} | `{Path(f).name}` | {words:,} | "
                f"{words / WPM:.1f} | {drawings} | {lie} |")

out = [
    "# Book map",
    "",
    f"Built by `python3 tools/book_map.py` from `_bookdown.yml` on {datetime.date.today()}. "
    "Rebuild it after chapters are added, cut or moved. The lie is the chapter's opening italic line.",
    "",
    "| # | Chapter | Part | File | Words | Min | Drawings | The lie it answers |",
    "| --- | --- | --- | --- | --- | --- | --- | --- |",
    *rows,
    "",
    f"Total: {total:,} words, about {total / WPM / 60:.1f} hours of listening at {WPM} words a minute.",
    "",
]
(root / "editorial/BOOK-MAP.md").write_text("\n".join(out), encoding="utf-8")
print(f"book map: {len(files)} files, {n} numbered chapters, {total:,} words")
