# Builds site/cover/og.html (the 1200x630 share image): the kick-out scene from the cover with the book's name in its red and green type (the link title beside it carries the subtitle).
# Everything that matters sits in the middle square, because WhatsApp and others crop the image to a square from the center.
# Run after images/cover-scene.png is rendered: python3 site/cover/og_art.py, then node site/cover/shot.js og.html 1200 630 images/og-image.png
import os
HERE=os.path.dirname(os.path.abspath(__file__))
OW,OH=1200,630
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Anton;src:url(../fonts/anton-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;src:url(../fonts/inter-latin-wght-normal.woff2);font-weight:100 900}}
html,body{{margin:0}}body{{width:{OW}px;height:{OH}px;position:relative;overflow:hidden;background:linear-gradient(#121937 0px,#1E2856 178px,#2A3570 520px,#2E6A32 520px)}}
.bg{{position:absolute;left:332px;top:178px;width:536px;height:480px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}}
.shade{{display:none}}
.t{{position:absolute;top:18px;left:0;right:0;margin:0;text-align:center;font:400 84px/.98 Anton,sans-serif;text-transform:uppercase;letter-spacing:.01em;color:#FFF7E8;text-shadow:0 4px 0 rgba(0,0,0,.35)}}
.t .liar{{color:#FF5A4E}} .t .and{{font:italic 600 42px Georgia,serif;text-transform:none;color:#FFD23F;text-shadow:none}}
.t .mon{{display:block;color:#A8DE4A;margin-top:4px}}
p{{position:absolute;top:160px;left:0;right:0;margin:0 auto;width:600px;text-align:center;font:700 22px/1.25 Inter,sans-serif;color:#FFF7E8;text-shadow:0 2px 0 rgba(0,0,0,.45)}}
</style></head><body><img class="bg" src="../../images/cover-scene.png"><div class="shade"></div>
<h1 class="t">The <span class="liar">Liar</span> <span class="and">and the</span><span class="mon">Little Monster</span></h1></body></html>'''
open(os.path.join(HERE,'og.html'),'w').write(html)
