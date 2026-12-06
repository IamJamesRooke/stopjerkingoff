#!/usr/bin/env python3
"""A share card for every chapter (called by webperf.py; needs Pillow).

Each chapter that has a drawing gets its own 1200x630 picture for X, WhatsApp and
the rest: the chapter's first drawing over a blurred copy of itself, the chapter
title, and the book's name. Everything sits in the middle square, because WhatsApp
crops to a square from the center. Chapters with no drawing keep the cover card.
"""
import html, re
from pathlib import Path

W, H = 1200, 630
NAVY = (18, 25, 55)
CREAM = (243, 239, 232)
AMBER = (224, 178, 92)


def _font(root, name, size, weight):
    from PIL import ImageFont
    f = ImageFont.truetype(str(root / "site" / "fonts" / name), size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def _wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def card(root, drawing, title, label, out):
    from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
    art = Image.open(drawing).convert("RGB")
    bg = art.resize((W, round(W * art.height / art.width))).crop((0, 0, W, H)) if art.width / art.height < W / H else art.resize((round(H * art.width / art.height), H))
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(28))).enhance(0.35)
    im = Image.blend(Image.new("RGB", (W, H), NAVY), bg, 0.7)
    d = ImageDraw.Draw(im)
    big = _font(root, "inter-latin-wght-normal.woff2", 46, 800)
    small = _font(root, "inter-latin-wght-normal.woff2", 22, 600)
    lines = _wrap(d, title, big, 580)[:3]
    text_h = len(lines) * 56
    # drawing on top, as large as the space allows
    aw = 560
    ah = min(round(aw * art.height / art.width), H - 40 - text_h - 70 - 24)
    aw = round(ah * art.width / art.height)
    pic = art.resize((aw, ah), Image.LANCZOS)
    mask = Image.new("L", (aw, ah), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, aw, ah), 18, fill=255)
    block = ah + 22 + text_h + 10 + 28
    x, y = (W - aw) // 2, max(24, (H - block) // 2)
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((x - 2, y + 8, x + aw + 2, y + ah + 12), 20, fill=(0, 0, 0, 120))
    im.paste(Image.alpha_composite(im.convert("RGBA"), shadow.filter(ImageFilter.GaussianBlur(10))).convert("RGB"))
    im.paste(pic, (x, y), mask)
    ty = y + ah + 22
    for ln in lines:
        d.text((W // 2, ty), ln, font=big, fill=CREAM, anchor="ma")
        ty += 56
    d.text((W // 2, ty + 10), label, font=small, fill=AMBER, anchor="ma")
    im.save(out, "JPEG", quality=86, optimize=True, progressive=True)


def make_cards(book, root):
    """Write images/cards/<page>.jpg and point each chapter's share tags at it."""
    try:
        import PIL  # noqa: F401
    except ImportError:
        return 0
    outdir = book / "images" / "cards"
    outdir.mkdir(parents=True, exist_ok=True)
    site = "https://stopjerkingoff.com/"
    n = 0
    for f in sorted(book.glob("*.html")):
        s = f.read_text(encoding="utf-8")
        meta = re.search(r'<p class="chapter-meta" data-path="([^"]+)" data-title="([^"]+)">([^<]*)</p>', s)
        if not meta or f.name in ("index.html", "introduction.html"):
            continue
        sec = s[s.find('<section class="normal"'):]
        img = re.search(r'<img[^>]*src="(images/illustrations/[^"]+?)\.(?:webp|png)"', sec)
        if not img:
            continue
        png = root / (img.group(1) + ".png")
        if not png.exists():
            continue
        title = html.unescape(meta.group(2))
        num = re.match(r"Chapter (\d+)", meta.group(3))
        label = (f"Chapter {num.group(1)} · " if num else "") + "The Liar and the Little Monster"
        out = outdir / (f.stem + ".jpg")
        card(root, png, title, label, out)
        url = f"{site}images/cards/{out.name}"
        alt = html.escape(f"{title}, a chapter from The Liar and the Little Monster", quote=True)
        s = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), s)
        s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*(")', lambda m: m.group(1) + alt + m.group(2), s)
        f.write_text(s, encoding="utf-8")
        n += 1
    return n
