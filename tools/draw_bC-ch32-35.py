# Drawing for the 2026-12-06 five-star run on chapters 32-35 (bC-ch32-35), in the style of tools/draw_ch16_19.py.
# Usage: python3 tools/draw_bC-ch32-35.py images/illustrations/   (then: node /tmp/work/render.js sorry-hide-the-keys)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_rebuild_1 import *
from draw_devil_v3 import speech

def draw(OUT):
    W,H=680,440
    def save(name,s): open(OUT+name+".svg","w").write(s+TAIL)
    # I'll Be Sorry in the Morning: you on the phone with your brother, who promises to feel terrible on Saturday.
    # Your other hand is behind your back, holding the truck keys. The pickup waits behind you.
    s=floor(head(W,H,"#8FD3FF"))
    # pickup truck
    s+='<rect x="390" y="262" width="112" height="112" rx="14" fill="#FF3B30"/>'
    s+='<rect x="408" y="280" width="76" height="46" rx="6" fill="#BFE3FF"/>'
    s+='<rect x="502" y="312" width="140" height="62" rx="6" fill="#FF3B30"/>'
    s+='<line x1="430" y1="345" x2="452" y2="345" stroke-width="4"/>'
    for cx in (432,592):
        s+=f'<circle cx="{cx}" cy="380" r="28" fill="{INK}"/><circle cx="{cx}" cy="380" r="10" fill="#C9CED6" stroke="none"/>'
    # you, on the phone
    x,y=190,176
    s+='<path d="M180,222 L150,276 L170,302" stroke-width="5"/>'   # arm going behind the back
    s+=standing(x,"blank")
    # keys peeking out behind the hip
    s+='<circle cx="150" cy="306" r="11" fill="none" stroke="#FFD23F" stroke-width="5"/>'
    s+='<path d="M140,314 L124,334 M128,330 L134,336 M132,325 L138,331" stroke="#8A8F98" stroke-width="5"/>'
    s+='<path d="M158,316 L162,340 M160,334 L168,334" stroke="#8A8F98" stroke-width="5"/>'
    # arm up to the phone at the ear
    s+='<path d="M204,222 L244,250 L232,196" stroke-width="5"/>'
    s+=phone(216,150,24,44,18)
    s+=speech(236,44,"Saturday I'll feel\nterrible!",238,150,19)
    save("sorry-hide-the-keys",s)

if __name__=="__main__":
    draw(sys.argv[1])
