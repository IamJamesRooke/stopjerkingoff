# Builds site/cover/og.html (the 1200x630 share image): the kick-out scene from the cover with "No More Monster" in big type.
# Everything that matters sits in the middle square, because WhatsApp and others crop the image to a square from the center.
# Run after images/cover-scene.png is rendered: python3 site/cover/og_art.py, then node site/cover/shot.js og.html 1200 630 images/og-image.png
import os
HERE=os.path.dirname(os.path.abspath(__file__))
OW,OH=1200,630
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Anton;src:url(../fonts/anton-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;src:url(../fonts/inter-latin-wght-normal.woff2);font-weight:100 900}}
html,body{{margin:0}}body{{width:{OW}px;height:{OH}px;position:relative;overflow:hidden;background:#121937}}
.blur{{position:absolute;left:-60px;top:-60px;width:{OW+120}px;height:{OH+120}px;object-fit:cover;object-position:50% 40%;filter:blur(24px) brightness(.5)}}
.bg{{position:absolute;left:{(OW-860)//2}px;top:20px;width:860px;height:auto;-webkit-mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}}
.shade{{position:absolute;inset:0;background:linear-gradient(#121937 0%,rgba(18,25,55,.7) 22%,rgba(18,25,55,0) 40%)}}
h1{{position:absolute;top:26px;left:0;right:0;margin:0;text-align:center;font:400 80px/1 Anton,sans-serif;text-transform:uppercase;color:#FFF7E8;letter-spacing:.01em;text-shadow:0 5px 0 rgba(0,0,0,.35)}}
h1 span{{color:#A8DE4A}}
p{{position:absolute;top:114px;left:0;right:0;margin:0;text-align:center;font:800 26px Inter,sans-serif;color:#FFD23F;text-shadow:0 2px 0 rgba(0,0,0,.4)}}
</style></head><body><img class="blur" src="../../images/cover-scene.png"><img class="bg" src="../../images/cover-scene.png"><div class="shade"></div>
<h1>No More <span>Monster</span></h1><p>Quit porn the lazy way</p></body></html>'''
open(os.path.join(HERE,'og.html'),'w').write(html)
