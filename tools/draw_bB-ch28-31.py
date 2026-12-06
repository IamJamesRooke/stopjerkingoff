# Drawing for the 2026-12-06 five-star run on chapters 28-31 (bB-ch28-31), in the style of tools/draw_ch4_8.py.
# Usage: python3 tools/draw_bB-ch28-31.py images/illustrations/   (then: node /tmp/work/render.js first-touch-free-sample)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_devil_v3 import *

def save(OUT,name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)

def draw(OUT):
    W,H=680,440
    # The First Touch: morning. The slob under the bedroom window, calling up like a street-corner dealer.
    # At his feet, a cardboard sign and an empty tray: he has nothing to hand over, only the line.
    s=floor(head(W,H,"#FFE8A3"),None)+sun(370,58,24)
    s+='<rect x="30" y="380" width="620" height="30" fill="#7FD8BE" stroke="none"/><line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M420,410 L420,90 L650,90 L650,410 Z" fill="#FFF6E5"/>'
    s+='<rect x="470" y="140" width="130" height="110" fill="#BFE3FF"/><line x1="535" y1="140" x2="535" y2="250" stroke-width="3"/><line x1="470" y1="195" x2="600" y2="195" stroke-width="3"/><line x1="460" y1="250" x2="610" y2="250" stroke-width="8"/>'
    # cardboard sign on a stick and an empty tray
    s+='<line x1="120" y1="410" x2="120" y2="330" stroke-width="5"/><rect x="62" y="280" width="116" height="56" rx="4" fill="#D9A066"/>'
    s+='<text x="120" y="306" text-anchor="middle" font-family="Arial, sans-serif" font-weight="700" font-size="17" fill="#141414" stroke="none">FREE</text>'
    s+='<text x="120" y="327" text-anchor="middle" font-family="Arial, sans-serif" font-weight="700" font-size="17" fill="#141414" stroke="none">SAMPLE</text>'
    s+='<ellipse cx="190" cy="404" rx="40" ry="8" fill="#C9CED6"/>'
    s+=soy(300,408,1.4,"talk","cup",crumb=True)
    s+=speech(70,60,"First one's free!",262,190,19)
    save(OUT,"first-touch-free-sample",s)

if __name__=="__main__":
    draw(sys.argv[1])
