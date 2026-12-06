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
import hashlib, html, re, shutil, sys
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

def _bg_like(c):
    return (len(c) > 3 and c[3] < 40) or (c[0] > 232 and c[1] > 232 and c[2] > 232)

def square_corners(im):
    """The drawings have rounded corners on white or transparent. On the dark page,
    and edge to edge on phones, those corners show as white wedges. Fill each corner
    with the drawing's own background so the picture is a clean rectangle (CSS rounds
    it again where wanted)."""
    im = im.convert("RGBA")
    W, H = im.size
    px = im.load()
    if not all(_bg_like(px[x, y]) for x, y in ((0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1))):
        return im
    k = W / 720.0
    d = 0
    while d < W // 6 and _bg_like(px[d, d]):
        d += 1
    r = max(4, int(d * 3.42) + 2)  # radius from where the diagonal meets the curve
    inner = max(2, r - 8 * k)
    import math
    for cx, cy, sx, sy in ((r, r, 0, 0), (W - 1 - r, r, W - r, 0), (r, H - 1 - r, 0, H - r), (W - 1 - r, H - 1 - r, W - r, H - r)):
        for y in range(sy, sy + r):
            for x in range(sx, sx + r):
                dx, dy = x - cx, y - cy
                dist = math.hypot(dx, dy)
                if dist > r - 2.5 and dist > 0:
                    px[x, y] = px[int(cx + dx / dist * inner), int(cy + dy / dist * inner)]
    return im.convert("RGB")

def webp(rel, max_w, quality=80, dst=None):
    src = book / rel
    if not src.exists():
        return None
    if Image is None:
        return None
    dst = dst or src.with_suffix(".webp")
    with Image.open(src) as im:
        if rel.startswith("images/illustrations/"):
            im = square_corners(im)
        w, h = im.size
        if w > max_w:
            h = round(h * max_w / w); w = max_w
            im = im.resize((w, h), Image.LANCZOS)
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGBA")
        im.save(dst, "WEBP", quality=quality, method=4)
    return dst.relative_to(book).as_posix(), w, h

cover = webp("images/cover.png", 880, 82) if Image is not None else None
# browsers cache images/cover.webp for hours, so tag it with the cover's own hash:
# a redrawn cover gets a new URL and shows up at once
def _ver(rel):
    f = book / rel
    return "?v=" + hashlib.md5(f.read_bytes()).hexdigest()[:8] if f.exists() else ""
COVER_V = _ver("images/cover.png")
SCENE_V = _ver("images/cover-scene.png")
# small cover beside the phone hero's Start button, so a visitor sees it is a real book
thumb = webp("images/cover.png", 160, 80, dst=book / "images/cover-thumb.webp") if Image is not None else None

# Phones get the cover's picture without its lettering (the title is set in big
# HTML type above it instead), because the cover's small words can't be read at phone size.
scene = None
# site/cover/cover_art.py also draws the cover with no lettering; images/cover-scene.png is that
# picture from the chimney down (44% of the cover's height), so nothing needs painting out.
if Image is not None and (book / "images/cover-scene.png").exists():
    with Image.open(book / "images/cover-scene.png") as im:
        crop = im.convert("RGB")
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
    if "hero-thumb" in tag:
        return tag.replace(src.group(0), f'src="{thumb[0]}{COVER_V}"', 1) if thumb else tag
    if 'class="home-cover"' in tag or "home-cover" in tag:
        if cover:
            tag = tag.replace(src.group(0), f'src="{cover[0]}{COVER_V}"', 1)
            tag = tag.replace("<img", '<img fetchpriority="high"', 1)
        if scene:
            tag = (f'<picture class="home-cover-pic"><source media="(max-width: 700px)" srcset="{scene[0]}{SCENE_V}" '
                   f'width="{scene[1]}" height="{scene[2]}" />{tag}</picture>')
        return tag
    name = path.rsplit("/", 1)[-1]
    if name in ALT and re.search(r'\balt=""', tag):
        tag = tag.replace('alt=""', 'alt="' + html.escape(ALT[name], quote=True) + '"', 1)
    elif name in ALT and " alt=" not in tag:
        tag = tag.replace("<img", '<img alt="' + html.escape(ALT[name], quote=True) + '"', 1)
    if path.startswith("images/illustrations/") and path.endswith(".png") and path not in sizes:
        sizes[path] = webp(path, 960)  # only drawings the pages use
        # a full-size copy for the tap-to-zoom viewer (site/app.js looks for name.full.webp)
        webp(path, 4000, 82, dst=(book / path).with_suffix(".full.webp"))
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
