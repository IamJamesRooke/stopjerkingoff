# Drawings for the 2026-12-05 five-star run on chapters 12-15, in the style of tools/draw_rebuild_1.py.
# Usage: python3 tools/draw_ch12_15.py images/illustrations/   (then render SVG to PNG at 2x with Playwright)
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw_rebuild_1 import *

def draw(OUT):
    W,H=680,440
    def save(name,s): open(OUT+name+".svg","w").write(s+TAIL)
    # The One-Way Mirror: a row of three booths, the middle one cut away; a man alone in the dark, seen from behind,
    # facing a small glowing window with a coin slot under it. Nobody is shown behind the glass.
    s=floor(head(W,H,"#FF8C42"))
    for x,door in ((60,True),(250,False),(440,True)):
        s+=f'<rect x="{x}" y="70" width="180" height="340" rx="8" fill="#3A2A6B"/>'
        if door:
            s+=f'<rect x="{x+20}" y="110" width="140" height="300" rx="6" fill="#5A3E9B"/><circle cx="{x+140}" cy="270" r="8" fill="{YEL}"/>'
            s+=f'<rect x="{x+55}" y="80" width="70" height="20" rx="4" fill="{RED}"/>'
    # middle booth interior
    s+='<rect x="262" y="84" width="156" height="326" rx="4" fill="#1E1638"/>'
    s+='<path d="M300,120 L380,120 L418,330 L262,330 Z" fill="#FFF6B0" stroke="none" opacity="0.35"/>'
    s+='<rect x="300" y="110" width="80" height="60" rx="6" fill="#FFF6B0"/>'
    s+='<rect x="326" y="184" width="28" height="8" rx="3" fill="#111"/><circle cx="340" cy="210" r="9" fill="{}" stroke-width="3"/>'.format(YEL)
    # man from behind on a stool
    s+='<line x1="320" y1="380" x2="312" y2="410"/><line x1="360" y1="380" x2="368" y2="410"/><rect x="306" y="368" width="68" height="14" rx="5" fill="#8A8A8A"/>'
    s+=f'<path d="M314,290 C300,316 298,350 308,372 L372,372 C382,350 380,316 366,290 Z" fill="{SHIRT}"/>'
    s+='<circle cx="340" cy="264" r="32" fill="#fff"/><path d="M312,252 Q340,228 368,252" stroke-width="4"/>'
    s+='<circle cx="270" cy="404" r="7" fill="{}" stroke-width="3"/><circle cx="398" cy="402" r="7" fill="{}" stroke-width="3"/>'.format(YEL,YEL)
    save("one-way-mirror-the-booth",s)

if __name__=="__main__":
    draw(sys.argv[1])
