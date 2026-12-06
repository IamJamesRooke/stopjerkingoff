#!/usr/bin/env python3
"""Make the built website in _book/ light, fast and private (run last in build.sh).

- Fonts: Literata and Inter are served from our own site (site/fonts/, SIL OFL),
  so no page asks Google for anything.
- Search: gitbook's Fuse.js comes from our own site instead of the jsDelivr CDN.
- Drawings: a WebP copy at screen size (about a third of the PNG), lazy-loaded,
  with width and height so the text doesn't jump. The PNGs stay for the PDF/EPUB.
- Cover: a WebP copy for the homepage, loaded first.
- Homepage tab: shows only the book's name, not the search title.
- Alt text for the drawings from site/alt-text.tsv (website only; the PDF/EPUB keep
  empty alt so the audiobook skips them).

If Pillow isn't installed, the images are left as PNG and everything else still runs.
"""
import html, re, shutil, sys
from pathlib import Path

book = Path(sys.argv[1] if len(sys.argv) > 1 else "_book")
root = Path(__file__).resolve().parent.parent
TITLE = "The Liar and the Little Monster"

# ---- files we host ourselves ----
shutil.copytree(root / "site" / "fonts", book / "fonts", dirs_exist_ok=True)
shutil.copytree(root / "site" / "vendor", book / "vendor", dirs_exist_ok=True)

# ---- images ----
try:
    from PIL import Image
except ImportError:
    Image = None
    print("webperf: Pillow not installed; drawings stay PNG")

sizes = {}  # "images/x.png" -> (webp path or None, width, height)

# Alt text for the drawings, website only (site/alt-text.tsv).
ALT = {}
alt_file = root / "site" / "alt-text.tsv"
if alt_file.exists():
    for line in alt_file.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#") and "\t" in line:
            name, text = line.split("\t", 1)
            ALT[name.strip()] = text.strip()

def webp(rel, max_w, quality=80):
    src = book / rel
    if not src.exists():
        return None
    if Image is None:
        return None
    dst = src.with_suffix(".webp")
    with Image.open(src) as im:
        w, h = im.size
        if w > max_w:
            h = round(h * max_w / w); w = max_w
            im = im.resize((w, h), Image.LANCZOS)
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGBA")
        im.save(dst, "WEBP", quality=quality, method=4)
    return dst.relative_to(book).as_posix(), w, h

cover = webp("images/cover.png", 880, 82) if Image is not None else None

# Phones get the cover's picture without its lettering (the title is set in big
# HTML type above it instead), because the cover's small words can't be read at phone size.
scene = None
if Image is not None and (book / "images/cover.png").exists():
    with Image.open(book / "images/cover.png") as im:
        W, H = im.size
        im = im.convert("RGB")
        top = round(H * 0.44)  # the house's chimney; the cover's last subtitle line sits beside it
        px = im.load()
        for y in range(top, round(H * 0.48)):  # paint that line out with the plain sky at the right edge
            c = px[W - 40, y]
            for x in range(round(W * 0.19), round(W * 0.8)):
                px[x, y] = c
        crop = im.crop((0, top, W, H))
        w = 960; h = round(crop.height * w / crop.width)
        crop.resize((w, h), Image.LANCZOS).save(book / "images/hero-scene.webp", "WEBP", quality=80, method=4)
        scene = ("images/hero-scene.webp", w, h)

IMG = re.compile(r'<img\b[^>]*>')

def fix_img(m, state):
    tag = m.group(0)
    src = re.search(r'src="([^"?]+)(\?[^"]*)?"', tag)
    if not src:
        return tag
    path = src.group(1)
    if 'class="home-cover"' in tag or "home-cover" in tag:
        if cover:
            tag = tag.replace(src.group(0), f'src="{cover[0]}"', 1)
            tag = tag.replace("<img", '<img fetchpriority="high"', 1)
        if scene:
            tag = (f'<picture class="home-cover-pic"><source media="(max-width: 700px)" srcset="{scene[0]}" '
                   f'width="{scene[1]}" height="{scene[2]}" />{tag}</picture>')
        return tag
    name = path.rsplit("/", 1)[-1]
    if name in ALT and re.search(r'\balt=""', tag):
        tag = tag.replace('alt=""', 'alt="' + html.escape(ALT[name], quote=True) + '"', 1)
    elif name in ALT and " alt=" not in tag:
        tag = tag.replace("<img", '<img alt="' + html.escape(ALT[name], quote=True) + '"', 1)
    if path.startswith("images/illustrations/") and path.endswith(".png") and path not in sizes:
        sizes[path] = webp(path, 960)  # only drawings the pages use
    if sizes.get(path):
        new, w, h = sizes[path]
        tag = tag.replace(src.group(0), f'src="{new}"', 1)
        extra = f' width="{w}" height="{h}" decoding="async"'
        # the first drawing on a page may be on the first screen; the rest wait until scrolled to
        if state["seen"]:
            extra += ' loading="lazy"'
        state["seen"] += 1
        if " width=" not in tag:
            tag = tag.replace("<img", "<img" + extra, 1)
    return tag

FONT_HEAD = (
    '<link rel="preload" href="fonts/literata-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin />\n'
    '<link rel="preload" href="fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin />\n'
)

pages = 0
for f in book.glob("*.html"):
    s = f.read_text(encoding="utf-8")
    t = s
    t = re.sub(r'\s*<link rel="preconnect" href="https://(fonts\.googleapis\.com|fonts\.gstatic\.com|cdn\.jsdelivr\.net)"[^>]*>', "", t)
    t = re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/[^"]*"\s*/?>', FONT_HEAD.rstrip(), t)
    t = re.sub(r'src="https://cdn\.jsdelivr\.net/npm/fuse\.js@6\.4\.6/dist/fuse\.min\.js"', 'src="vendor/fuse-6.4.6.min.js"', t)
    state = {"seen": 0}
    t = IMG.sub(lambda m: fix_img(m, state), t)
    if f.name == "index.html":
        # Search engines read the <title>; the tab, history and bookmarks show only the book's name.
        t = re.sub(r'(<title>[^<]*</title>)', r'\1\n<script>document.title = "' + TITLE + '";</script>', t, count=1)
    if t != s:
        f.write_text(t, encoding="utf-8")
        pages += 1

left = [f.name for f in book.glob("*.html") if re.search(r'fonts\.googleapis|cdn\.jsdelivr', f.read_text(encoding="utf-8"))]
print(f"webperf: {pages} pages updated, {sum(1 for v in sizes.values() if v)} drawings as WebP"
      + (f"; still calling a CDN: {', '.join(left[:5])}" if left else "; no font or script CDN left"))

# A share card for every chapter with a drawing (tools/cards.py).
if Image is not None:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from cards import make_cards
    print(f"webperf: {make_cards(book, root)} chapter share cards")
