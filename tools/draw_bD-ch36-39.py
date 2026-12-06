# Drawing for the 2026-12-06 five-star run on chapters 36-39 (bD-ch36-39), in the style of tools/draw_ch16_19.py.
# Usage: python3 tools/draw_bD-ch36-39.py images/illustrations/   (then: node /tmp/work/render.js line-rooms-down-the-hall)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_rebuild_1 import *

def draw(OUT):
    W,H=680,440
    def save(name,s): open(OUT+name+".svg","w").write(s+TAIL)
    # Where the Line Is: an upstairs hallway with four doors. Three are shut tight. The last one stands open,
    # the room behind it kept ready, and the Little Monster sits in its doorway, grumpy and waiting.
    s=head(W,H,"#FFE9A8")
    s+='<rect x="30" y="330" width="620" height="80" fill="#C98B4E" stroke="none"/>'
    s+='<line x1="30" y1="330" x2="650" y2="330"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    # runner rug
    s+='<rect x="60" y="352" width="560" height="34" rx="8" fill="#FF8C42"/>'
    doors=[(50,"#6BCB77"),(180,"#4FB3FF"),(310,"#FF5A5F")]
    for x,col in doors:
        s+=f'<rect x="{x}" y="120" width="110" height="210" rx="6" fill="{col}"/>'
        s+=f'<rect x="{x+16}" y="140" width="78" height="70" rx="4" fill="none" stroke-width="3.5"/>'
        s+=f'<rect x="{x+16}" y="232" width="78" height="80" rx="4" fill="none" stroke-width="3.5"/>'
        s+=f'<circle cx="{x+92}" cy="228" r="7" fill="{YEL}"/>'
    # the open door: dark-lit room, door leaf swung into the hall
    x=520
    s+=f'<rect x="{x}" y="120" width="110" height="210" rx="6" fill="#FFF6B0"/>'
    s+=f'<rect x="{x+10}" y="130" width="90" height="60" rx="4" fill="#1F2A5A"/>'  # window in the room, night
    s+=stars([(x+30,148),(x+70,160),(x+52,176)])
    s+=f'<path d="M{x},120 L{x-46},104 L{x-46},346 L{x},330 Z" fill="#B57BFF"/>'
    s+=f'<circle cx="{x-36}" cy="228" r="7" fill="{YEL}"/>'
    # a bed made up and waiting
    s+=f'<rect x="{x+44}" y="262" width="62" height="40" rx="8" fill="#fff"/><rect x="{x+50}" y="250" width="30" height="16" rx="6" fill="#fff"/>'
    # the Little Monster in the doorway
    s+=monster(x+40,330,"dangle",0.95)
    save("line-rooms-down-the-hall",s)

if __name__=="__main__":
    draw(sys.argv[1])
