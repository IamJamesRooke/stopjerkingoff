# Drawings for the 2026-12-05 five-star run on chapters 8-11, in the style of tools/draw_rebuild_1.py.
# Usage: python3 tools/draw_ch8_11.py images/illustrations/   (then render SVG to PNG at 2x with Playwright)
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from draw_rebuild_1 import *

def draw(OUT):
    W,H=680,440
    def save(name,s): open(OUT+name+".svg","w").write(s+TAIL)
    # Stolen Water: a fridge standing wide open, light on a bored man's face, nothing sweet about it
    s=floor(head(W,H,"#C3A6FF"))
    s+='<path d="M380,110 L640,40 L640,410 L380,410 Z" fill="#FFF6B0" stroke="none" opacity="0.7"/>'
    s+='<rect x="300" y="90" width="150" height="320" rx="14" fill="#F2F4F7"/><rect x="314" y="104" width="122" height="292" rx="6" fill="#FFFBE0"/>'
    s+='<line x1="314" y1="190" x2="436" y2="190" stroke-width="4"/><line x1="314" y1="280" x2="436" y2="280" stroke-width="4"/>'
    s+='<rect x="330" y="150" width="26" height="40" rx="4" fill="#FF8C42" stroke-width="3"/><rect x="372" y="160" width="40" height="30" rx="4" fill="#6BCB77" stroke-width="3"/>'
    s+='<rect x="340" y="236" width="70" height="44" rx="6" fill="#FFD23F" stroke-width="3"/><rect x="330" y="330" width="90" height="50" rx="6" fill="#BFE3FF" stroke-width="3"/>'
    s+='<path d="M450,96 L520,70 L520,420 L450,406 Z" fill="#E4E7EC"/><line x1="470" y1="150" x2="470" y2="200" stroke-width="6"/>'
    s+=standing(190,"flat","#2F6BFF")+'<path d="M204,222 L250,250 L262,240"/><rect x="256" y="214" width="22" height="30" rx="3" fill="#FF8C42" stroke-width="3"/><path d="M176,222 L160,290"/>'
    save("stolen-water-open-fridge",s)

if __name__=="__main__":
    draw(sys.argv[1])
