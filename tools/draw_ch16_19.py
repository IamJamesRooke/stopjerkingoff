# Drawings for the 2026-12-05 five-star run on chapters 16-19, in the style of tools/draw_rebuild_1.py.
# Usage: python3 tools/draw_ch16_19.py images/illustrations/   (then render SVG to PNG at 2x with Playwright)
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw_rebuild_1 import *

def draw(OUT):
    W,H=680,440
    def save(name,s): open(OUT+name+".svg","w").write(s+TAIL)
    # It Isn't Cheating: a forged permission slip on a desk, scribbled lines (no words), a big signature,
    # orange snack-dust fingerprints on the corner, and a pen beside it.
    s=head(W,H,"#6BCB77")
    s+='<rect x="40" y="300" width="600" height="110" rx="10" fill="#C98B4E"/>'
    s+='<g transform="rotate(-6 340 220)"><rect x="200" y="60" width="280" height="330" rx="6" fill="#FFFDF2"/>'
    for i,y in enumerate(range(110,260,30)):
        w=[200,170,210,150,190][i]
        s+=f'<path d="M230,{y} q20,-8 40,0 t40,0 t40,0 t40,0" transform="scale({w/200} 1) translate({230*(200/w-1)},0)" stroke-width="4" stroke="#7A7A7A"/>'
    s+='<path d="M240,330 C260,290 280,350 300,310 C315,285 330,345 350,315 C365,295 380,330 420,312" stroke="#2F6BFF" stroke-width="5"/>'
    s+='<line x1="235" y1="345" x2="440" y2="345" stroke-width="3"/>'
    for cx,cy in ((440,90),(455,112),(430,118)):
        s+=f'<ellipse cx="{cx}" cy="{cy}" rx="11" ry="14" fill="#FF8C42" stroke="none" opacity="0.85"/>'
    s+='</g>'
    s+='<g transform="rotate(30 545 330)"><rect x="470" y="318" width="150" height="20" rx="8" fill="#FF3B30"/><path d="M470,318 L440,328 L470,338 Z" fill="#FFF6B0"/></g>'
    s+='<circle cx="150" cy="360" r="8" fill="#FF8C42" stroke="none"/><circle cx="175" cy="375" r="6" fill="#FF8C42" stroke="none"/><circle cx="125" cy="380" r="5" fill="#FF8C42" stroke="none"/>'
    save("cheating-forged-permission-slip",s)

if __name__=="__main__":
    draw(sys.argv[1])
