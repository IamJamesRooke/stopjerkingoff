# Builds site/cover/og.html (the 1200x630 share image): the front cover, centered, over a blurred copy of itself.
# Everything that matters sits in the middle square, because WhatsApp and others crop the image to a square from the center.
# Run after images/cover.png is rendered: python3 site/cover/og_art.py, then node site/cover/shot.js og.html 1200 630 images/og-image.png
import os
HERE=os.path.dirname(os.path.abspath(__file__))
OW,OH=1200,630
CH=580; CW=round(CH*1600/2560)
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0}}body{{width:{OW}px;height:{OH}px;position:relative;overflow:hidden;background:#121937}}
.bg{{position:absolute;left:-60px;top:-60px;width:{OW+120}px;height:{OH+120}px;object-fit:cover;object-position:50% 62%;filter:blur(26px) brightness(.42) saturate(1.1)}}
.cover{{position:absolute;left:{(OW-CW)//2}px;top:{(OH-CH)//2}px;width:{CW}px;height:{CH}px;border-radius:8px;box-shadow:0 18px 50px rgba(0,0,0,.6),0 0 0 1px rgba(255,255,255,.08)}}
</style></head><body><img class="bg" src="../../images/cover.png"><img class="cover" src="../../images/cover.png"></body></html>'''
open(os.path.join(HERE,'og.html'),'w').write(html)
