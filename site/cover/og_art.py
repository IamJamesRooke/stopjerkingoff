# Builds site/cover/og.html (the 1200x630 share image): the cover's night scene, widened into one seamless
# picture, with the book's name in its red and green type in the sky (the link title beside it carries the subtitle).
# Everything that matters sits in the middle square, because WhatsApp and others crop the image to a square from the center.
# Run: python3 site/cover/og_art.py, then node site/cover/shot.js og.html 1200 630 images/og-image.png
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cover_art  # rebuilds cover.html / cover-scene.html as a side effect (same content)
from cover_art import star, spark, FONTS

OW, OH = 1200, 630
# The part of the cover's 1600x2560 drawing to show. The middle square (630x630) spans x -75..1675 and
# y 760..2510: the sky over the roof holds the title, then the house, the kick, the monster and the Liar.
S = OH / 1750                   # pixels per drawing unit
VW = OW / S                     # drawing units across the whole 1200px width
VX = 800 - VW / 2               # centered on the drawing's middle (x = 800)
VY = 760

svg = cover_art.svg
svg = svg.replace('viewBox="0 0 1600 2560" width="1600" height="2560"', f'viewBox="{VX:.0f} {VY} {VW:.0f} 1750" width="{OW}" height="{OH}"', 1)
# widen the world beyond the cover's edges: sky, far hill, lawn, horizon line, path
svg = svg.replace('rect width="1600" height="2560" rx="0" fill="url(#sky)"/>', 'rect x="-2000" width="5600" height="2560" rx="0" fill="url(#sky)"/>', 1)
svg = svg.replace('M0,2090 Q400,2030 900,2080 T1600,2060 L1600,2150 L0,2150 Z',
                  'M-2000,2080 Q-1000,2040 -500,2075 T0,2090 Q400,2030 900,2080 T1600,2060 Q2100,2030 2600,2075 T3600,2070 L3600,2150 L-2000,2150 Z', 1)
svg = svg.replace('<rect x="0" y="2150" width="1600" height="410"', '<rect x="-2000" y="2150" width="5600" height="410"', 1)
svg = svg.replace('<line x1="-10" y1="2150" x2="1610" y2="2150"', '<line x1="-2000" y1="2150" x2="3600" y2="2150"', 1)
svg = svg.replace('C860,2290 1260,2410 1600,2460 L1600,2560', 'C860,2290 1260,2410 1600,2460 C2000,2510 2600,2530 3600,2540 L3600,2560', 1)
# a few more stars in the widened sky
extra = "".join(star(x, y, r) for x, y, r in [(-700, 900, 3), (-520, 1180, 2.5), (-300, 980, 2.5), (-620, 1500, 2.5), (-180, 1300, 2),
                                              (1800, 960, 3), (2050, 1200, 2.5), (2280, 1000, 2.5), (1950, 1550, 2.5), (2200, 1750, 2)])
extra += spark(-420, 1050, 12) + spark(2100, 1380, 12)
svg = svg.replace('</g></svg>', extra + '</g></svg>', 1)

html = f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
html,body{{margin:0}}body{{width:{OW}px;height:{OH}px;position:relative;overflow:hidden;background:#121937}}
.art{{position:absolute;inset:0}}
h1{{position:absolute;top:16px;left:0;right:0;margin:0;text-align:center;color:#FFF7E8;text-transform:uppercase;text-shadow:0 3px 0 rgba(0,0,0,.3)}}
h1 .a{{font:400 64px/1 Anton,sans-serif;letter-spacing:.012em}}
h1 .liar{{color:#FF5A4E}}
h1 .and{{font:italic 600 28px/1 Literata,serif;text-transform:none;color:#FFD23F;text-shadow:none;margin-left:10px}}
h1 .b{{display:block;font:400 56px/1 Anton,sans-serif;letter-spacing:.012em;color:#A8DE4A;margin-top:2px}}
</style></head><body><div class="art">{svg}</div>
<h1><span class="a">The <span class="liar">Liar</span></span><span class="and">and the</span><span class="b">Little Monster</span></h1></body></html>'''
open(os.path.join(HERE, 'og.html'), 'w').write(html)
