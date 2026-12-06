# Builds site/cover/og.html (the 1200x630 share image) from the cover drawing.
# Run: python3 site/cover/og_art.py, then node site/cover/shot.js og.html 1200 630 images/og-image.png
import sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from cover_art import svg as COVER_SVG, HOR
OW,OH=1200,630

def scene(x0,y0,w,h,extend=False):
    """The cover drawing, cropped to the box (x0,y0,w,h) in cover units. extend=True paints sky, hill and lawn past the left edge."""
    s=COVER_SVG.replace('viewBox="0 0 1600 2560" width="1600" height="2560"',f'viewBox="{x0} {y0} {w} {h}" width="100%" height="100%" preserveAspectRatio="xMidYMid slice"',1)
    if extend:
        bg=(f'<linearGradient id="sky2" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="2560"><stop offset="0" stop-color="#121937"/><stop offset=".55" stop-color="#1F2A5A"/><stop offset="1" stop-color="#34407E"/></linearGradient>'
            f'<rect x="{x0-10}" y="0" width="{-x0+20}" height="2560" fill="url(#sky2)"/>'
            f'<path d="M{x0-10},{HOR-80} Q{x0/2},{HOR-130} 0,{HOR-60} L0,{HOR} L{x0-10},{HOR} Z" fill="#1C3A2C"/>'
            f'<rect x="{x0-10}" y="{HOR}" width="{-x0+20}" height="{2560-HOR}" fill="#2F6B33"/>'
            f'<line x1="{x0-10}" y1="{HOR}" x2="10" y2="{HOR}" stroke="#141414" stroke-width="8"/>')
        stars=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFF7E8"/>' for x,y,r in [(x0+1200,1080,3),(-300,1150,2.5),(-150,1900,2.5),(x0+1150,2020,2.5),(-120,1300,2)])
        s=s.replace('<g filter="url(#r)"',bg+stars+'<g filter="url(#r)"',1)
    return s

FONTS='<link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@700;800;900&display=block" rel="stylesheet">'
CSS=f'''html,body{{margin:0}}body{{width:{OW}px;height:{OH}px;position:relative;overflow:hidden;background:#121937;color:#FFF7E8;font-family:Inter,sans-serif}}
.art{{position:absolute;inset:0}} .y{{color:#FFD23F}}
'''
HOOK='You’ve said<br><span class="y">“never again”</span><br>a hundred times.'
# One wide night scene: the hook in the sky on the left, the kick on the right.
y0,h=1000,1560; w=h*OW/OH; x0=1600-w
body=f'<div class="art">{scene(x0,y0,w,h,True)}</div>'
CSS+='''.t{position:absolute;left:56px;top:58px;font-weight:900;font-size:56px;line-height:1.1;letter-spacing:-.02em;width:500px;text-shadow:0 3px 0 rgba(0,0,0,.3)}
.s{position:absolute;left:58px;top:282px;font-weight:800;font-size:40px;line-height:1.18;width:430px;text-shadow:0 3px 0 rgba(0,0,0,.3)}
.n{position:absolute;left:58px;top:400px;font-weight:700;font-size:30px;color:#C9CFEA}'''
body+=f'<div class="t">{HOOK}</div><div class="s">This time, kick lust out <span class="y">for good.</span></div><div class="n">No willpower. No shame.</div>'
html=f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>{body}</body></html>'
open(os.path.join(HERE,'og.html'),'w').write(html)
