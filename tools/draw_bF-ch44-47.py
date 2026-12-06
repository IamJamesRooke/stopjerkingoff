# Drawing for the 2026-12-06 five-star run on chapters 44-47 (bF-ch44-47), in the style of tools/draw_ch16_19.py.
# Usage: python3 tools/draw_bF-ch44-47.py images/illustrations/   (then: node /tmp/work/render.js harder-pull-door)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_rebuild_1 import *

def draw(OUT):
    W,H=680,440
    def save(name,s): open(OUT+name+".svg","w").write(s+TAIL)
    # Will It Be Harder for Me?: a man shoving with both hands at a door whose sign plainly says PULL.
    s=head(W,H,"#CDEBFF")
    s=floor(s)
    # wall and door frame
    s+='<rect x="400" y="70" width="190" height="340" rx="6" fill="#C98B4E"/>'
    s+='<rect x="420" y="90" width="150" height="320" rx="4" fill="#FF8C42"/>'
    # the PULL sign
    s+='<rect x="440" y="130" width="110" height="46" rx="6" fill="#fff"/>'
    s+='<text x="495" y="164" text-anchor="middle" font-family="Arial" font-weight="bold" font-size="30" fill="#141414" stroke="none">PULL</text>'
    # pull handle, on the door
    s+=f'<rect x="540" y="230" width="14" height="70" rx="7" fill="{YEL}"/>'
    # the man, leaning in, pushing with both arms
    x=300
    s+=standing(x,"squeeze",SHIRT,176,22)
    s+=f'<path d="M{x+14},{y_(236)} L{x+80},{y_(232)} L{458},{y_(240)}"/>'
    s+=f'<path d="M{x+10},{y_(262)} L{x+80},{y_(268)} L{458},{y_(272)}"/>'
    s+=f'<ellipse cx="462" cy="240" rx="7" ry="13" fill="#fff"/><ellipse cx="462" cy="272" rx="7" ry="13" fill="#fff"/>'
    s+=sweat(x-48,150)+sweat(x+46,140)+sweat(x-30,120)
    save("harder-pull-door",s)

def y_(v): return v

if __name__=="__main__":
    draw(sys.argv[1])
