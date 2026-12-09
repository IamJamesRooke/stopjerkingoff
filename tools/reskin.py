#!/usr/bin/env python3
"""Give every page of the built website in _book/ our own light, phone-first skin
(run last in build.sh, after webperf.py).

Bookdown still does the hard parts: it turns the Markdown into HTML, numbers the
chapters, names the files and writes the search index. This step keeps that text
and every search tag that seo.py and reader.py added, and drops gitbook's 2014
desktop theme (jQuery, nine scripts, icon toolbar). In its place:

- a slim top bar with words, not icons: Contents, Aa (text size and theme), Share;
- a Contents panel with search, Continue reading, downloads and the chapter list;
- the same URLs, titles, meta tags and structured data as before;
- site/app.css and site/app.js (reading progress, saved place, share, settings),
  plus a web app manifest and a small offline cache (site/sw.js).

To go back to gitbook, delete the reskin line in build.sh.
"""
import html, re, shutil, sys, time
from pathlib import Path

book = Path(sys.argv[1] if len(sys.argv) > 1 else "_book")
root = Path(__file__).resolve().parent.parent
V = str(int(time.time()))
TITLE = "The Liar and the Little Monster"
e = lambda s: html.escape(s, quote=True)

for name in ("app.css", "app.js", "sw.js", "manifest.webmanifest", "3am.html"):  # 3am.html is a page of its own
    shutil.copy(root / "site" / name, book / name)

_sm = book / "sitemap.xml"
if _sm.exists() and "3am.html" not in _sm.read_text(encoding="utf-8"):
    _sm.write_text(_sm.read_text(encoding="utf-8").replace(
        "</urlset>", "  <url><loc>https://nomoremonster.com/3am.html</loc></url>\n</urlset>"), encoding="utf-8")

# ---- the chapter list, read once from the Introduction's gitbook sidebar ----
intro = (book / "introduction.html").read_text(encoding="utf-8")
summary = re.search(r'<ul class="summary">(.*?)</ul>\s*</nav>', intro, re.S)
items = []  # ("part", title) or ("chapter", path, number, title)
seen = set()
for m in re.finditer(r'<li class="part"><span><b>(.*?)</b></span></li>'
                     r'|<li class="chapter" data-level="([^"]*)" data-path="([^"]+)"><a href="\3">(.*?)</a>', summary.group(1), re.S):
    if m.group(1) is not None:
        items.append(("part", html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()))
        continue
    level, path, label = m.group(2), m.group(3), m.group(4)
    if path in seen or "." in level:
        continue
    seen.add(path)
    num = re.search(r"<b>(\d+)</b>", label)
    text = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<b>[^<]*</b>", "", label))).strip()
    items.append(("chapter", path, num.group(1) if num else "", text))
# web-only pages bookdown lists at the end: keep them out of the chapter list
WEB_ONLY = {"faq.html", "about.html", "why-this-book.html", "for-pastors.html"}
items = [i for i in items if not (i[0] == "chapter" and i[1] in WEB_ONLY)]
while items and items[-1][0] == "part":
    items.pop()
titles = {i[1]: i[3] for i in items if i[0] == "chapter"}
# reading time per page, from the "about N min" line reader.py wrote under each title
MINS = {}
for i in items:
    if i[0] == "chapter" and (book / i[1]).exists():
        m = re.search(r'class="chapter-meta"[^>]*>[^<]*?about (\d+) min', (book / i[1]).read_text(encoding="utf-8"))
        if m:
            MINS[i[1]] = m.group(1)

def contents(current):
    out, open_ul = [], False
    for it in items:
        if it[0] == "part":
            if open_ul:
                out.append("</ol>")
            out.append(f'<h3 class="toc-part">{e(it[1])}</h3><ol class="toc-list">')
            open_ul = True
            continue
        if not open_ul:
            out.append('<ol class="toc-list">'); open_ul = True
        _, path, num, text = it
        cur = ' aria-current="page"' if path == current and num else ""
        n = f'<span class="toc-num">{num}</span>' if num else ""
        mins = f'<span class="toc-min">{MINS[path]} min</span>' if path in MINS else ""
        plain = "" if num else ' class="toc-plain"'
        out.append(f'<li><a href="{e(path)}"{cur}{plain}>{n}<span class="toc-title">{e(text)}</span>{mins}</a></li>')
    if open_ul:
        out.append("</ol>")
    return "\n".join(out)

# ---- head tags worth keeping (seo.py, reader.py, webperf.py wrote these) ----
KEEP = re.compile(
    r'<title>.*?</title>'
    r'|<script>document\.title = [^<]*</script>'
    r'|<meta (?:name|property)="(?:description|robots|theme-color|google-site-verification|msvalidate\.01|yandex-verification|og:[^"]*|twitter:[^"]*)"[^>]*>'
    r'|<link rel="(?:canonical|icon|apple-touch-icon|llms|preload|prev|next)"[^>]*>'
    r'|<script type="application/ld\+json">.*?</script>'
    r'|<script data-goatcounter=[^>]*></script>', re.S)

PREFS = ("<script>try{var p=JSON.parse(localStorage.getItem('sjo-prefs')||'{}');"
         "if(p.theme)document.documentElement.dataset.theme=p.theme;"
         "if(p.size)document.documentElement.dataset.size=p.size}catch(e){}</script>")

ICON = {
    "menu": '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M3 6h18v2H3zm0 5h18v2H3zm0 5h18v2H3z"/></svg>',
    "share": '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M18 16a3 3 0 0 0-2.4 1.2l-6.7-3.4a3 3 0 0 0 0-1.6l6.7-3.4A3 3 0 1 0 15 7l-6.7 3.4a3 3 0 1 0 0 3.2L15 17a3 3 0 1 0 3-1Z"/></svg>',
    "close": '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M6.4 5 5 6.4 10.6 12 5 17.6 6.4 19l5.6-5.6 5.6 5.6 1.4-1.4-5.6-5.6L19 6.4 17.6 5 12 10.6z"/></svg>',
}

def page(head, body, current, prev, nxt, is_home):
    pager = ""
    if prev or nxt:
        a = f'<a class="pager-prev" href="{e(prev)}" rel="prev"><span>Previous</span>{e(titles.get(prev, ""))}</a>' if prev and prev in titles else "<span></span>"
        b = f'<a class="pager-next" href="{e(nxt)}" rel="next"><span>Next</span>{e(titles.get(nxt, ""))}</a>' if nxt and nxt in titles else "<span></span>"
        pager = f'<nav class="pager" aria-label="Previous and next chapter">{a}{b}</nav>'
    return f'''<!DOCTYPE html>
<html lang="en-US" data-theme="night">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
{head}
<link rel="manifest" href="manifest.webmanifest" />
<link rel="stylesheet" href="app.css?v={V}" />
{PREFS}
<script src="app.js?v={V}" defer></script>
<script src="counter.js?v={V}" defer></script>
<script src="feedback.js?v={V}" defer></script>
</head>
<body class="{"home" if is_home else "reading"}">
<a class="skip-link" href="#main">Skip to the text</a>
<header class="topbar">
<button type="button" class="tb-btn tb-contents" aria-controls="contents" aria-expanded="false">{ICON["menu"]}<span>Contents</span></button>
<a class="tb-title" href="./">{TITLE}</a>
<button type="button" class="tb-btn tb-settings" aria-controls="settings" aria-expanded="false" aria-label="Text size and colors"><span class="aa">Aa</span></button>
<button type="button" class="tb-btn tb-share" aria-label="Share this page">{ICON["share"]}<span>Share</span></button>
</header>
<div class="read-progress" aria-hidden="true"></div>
<div class="scrim" hidden></div>
<nav id="contents" class="drawer" aria-label="Contents" hidden>
<div class="drawer-head"><a class="drawer-title" href="./"><img src="images/logo.svg?v=3" alt="" width="28" height="28" /> {TITLE}</a>
<button type="button" class="tb-btn drawer-close" aria-label="Close contents">{ICON["close"]}</button></div>
<label class="search"><span class="sr-only">Search the book</span><input type="search" placeholder="Search the book" autocomplete="off" /></label>
<ol class="search-results" hidden></ol>
<p class="drawer-continue" hidden><a href="#"></a></p>
<div class="toc-progress" hidden><p></p><div class="toc-bar"><span></span></div></div>
{contents(current)}
<ul class="drawer-links">
<li><a href="the-liar-and-the-little-monster.pdf?v={V}">Download the PDF</a></li>
<li><a href="the-liar-and-the-little-monster.epub?v={V}">Download the EPUB (e-readers)</a></li>
<li><a href="3am.html">The 3 AM page: for the worst hour</a></li>
<li><a href="faq.html">Common questions</a></li>
<li><a href="for-pastors.html">For pastors and priests</a></li>
<li><a href="about.html">About the book and contact</a></li>
</ul>
<p class="drawer-foot"><a href="about.html#privacy">Privacy</a> · Nothing here tracks you by name.</p>
</nav>
<div id="settings" class="popover" role="dialog" aria-label="Text size and colors" hidden>
<p class="pop-label">Text size</p>
<div class="seg"><button type="button" data-size="s" aria-label="Smaller text">A−</button><button type="button" data-size="m" aria-label="Normal text">A</button><button type="button" data-size="l" aria-label="Larger text">A+</button><button type="button" data-size="xl" aria-label="Largest text">A++</button></div>
<p class="pop-label">Colors</p>
<div class="seg"><button type="button" data-theme="night">Night</button><button type="button" data-theme="paper">Paper</button><button type="button" data-theme="light">Day</button></div>
</div>
<div id="share-pop" class="popover" role="dialog" aria-label="Share" hidden></div>
<main id="main" class="page-inner" tabindex="-1">
<section class="normal">
{body}
</section>
{pager}
</main>
<footer class="site-footer"><a class="f-mail" href="mailto:hello@nomoremonster.com">hello@nomoremonster.com</a><a href="about.html#privacy">Privacy</a> · <a href="attribution.html">Free to share (CC BY-SA 4.0)</a></footer>
</body>
</html>
'''

done = 0
for f in sorted(book.glob("*.html")):
    s = f.read_text(encoding="utf-8")
    sec = re.search(r'<section class="normal"[^>]*>(.*?)</section>\s*</div>\s*</div>\s*</div>', s, re.S)
    if not sec or 'class="book-summary"' not in s:
        continue  # redirect stubs and anything that isn't a gitbook page
    head_src = s[:s.find("</head>")]
    head = "\n".join(m.group(0) for m in KEEP.finditer(head_src))
    body = sec.group(1)
    # gitbook's empty "#" anchor links next to headings add noise for screen readers
    body = re.sub(r'<a href="[^"]*" class="anchor-section"[^>]*></a>', "", body)
    body = re.sub(r'<i class="fa [^"]*"></i>', "", body)
    prev = re.search(r'<a href="([^"]+)" class="navigation navigation-prev', s)
    nxt = re.search(r'<a href="([^"]+)" class="navigation navigation-next', s)
    current = f.name if f.name != "index.html" else "introduction.html"
    is_home = f.name == "index.html"
    out = page(head, body, current, prev and prev.group(1), nxt and nxt.group(1), is_home)
    f.write_text(out, encoding="utf-8")
    done += 1

# gitbook's scripts and styles are no longer used by any page
left = [f.name for f in book.glob("*.html") if "libs/" in f.read_text(encoding="utf-8")]
if not left:
    shutil.rmtree(book / "libs", ignore_errors=True)
    for old in ("style.css", "share.js", "reader.js"):
        (book / old).unlink(missing_ok=True)
print(f"reskin: {done} pages, {sum(1 for i in items if i[0] == 'chapter')} chapters in the contents"
      + (f"; still using gitbook libs: {', '.join(left[:5])}" if left else "; gitbook removed"))
