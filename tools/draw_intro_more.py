# Two more drawings for the long last stretch of the Introduction (James 12-06: "too much text = time to insert another image").
# 1. intro-walk-past-the-dog-food: no sword needed; the man strolls past the pest's bowl, sword left against the wall.
# 2. intro-up-the-stairs-eyes-open: he still carries the plate while he reads, but wide-eyed, and the slob at the window is caught talking.
# Usage: python3 tools/draw_intro_more.py images/illustrations/
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_devil_v3 import *

W,H=680,440
def save(OUT,name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)

def draw_walk(OUT):
    s=floor(head(W,H,"#FFF3B0"))
    s+='<rect x="30" y="300" width="620" height="110" fill="#F2D9A6" stroke="none"/>'
    # the sword, left leaning in the corner
    s+='<g transform="rotate(12 600 300)"><path d="M594,140 L606,140 L608,330 L600,346 L592,330 Z" fill="#D9D9D9" stroke-width="3.5"/><rect x="572" y="330" width="56" height="12" rx="4" fill="#9C6B3C"/><rect x="594" y="342" width="12" height="44" rx="3" fill="#6B4A2A"/></g>'
    # the bowl of slop and the sulking pest
    s+='<path d="M180,396 L196,372 L284,372 L300,396 Z" fill="#FF5A5F"/><path d="M200,374 q10,-16 22,-4 q10,-14 22,0 q12,-14 24,2" fill="#8C6B4F" stroke-width="3"/>'
    s+='<path d="M220,360 c-6,-8 6,-14 0,-22 M250,356 c-6,-8 6,-14 0,-22" stroke="#9BBF3A" stroke-width="3.5"/>'
    s+=monster(110,404,"tantrum",0.85,stink=False)
    # the man strolling past, whistling, not looking
    s+=man(430,176,"happy","#2F6BFF")+'<path d="M426,328 L398,412"/><path d="M444,328 L478,406"/>'
    s+='<path d="M520,226 q10,-14 0,-26 M534,222 q14,-18 0,-36" stroke-width="3"/><circle cx="496" cy="186" r="5" fill="#141414"/><path d="M501,186 l0,-22 l10,4" stroke-width="3" fill="none"/>'
    s+='<path d="M340,250 l-40,0 M346,280 l-50,0 M340,310 l-36,0" stroke-width="3.5"/>'
    save(OUT,"intro-walk-past-the-dog-food",s)

def draw_stairs(OUT):
    s=head(W,H,"#FFE6C7")
    # night window, the slob outside, talking in through it
    s+='<defs><clipPath id="iw"><rect x="40" y="70" width="140" height="110"/></clipPath></defs><rect x="40" y="70" width="140" height="110" fill="#1F2A5A"/>'
    s+='<g clip-path="url(#iw)">'+moon(160,92,10)+soy(108,236,0.85,"talk","cup")+'</g><rect x="40" y="70" width="140" height="110" fill="none"/><line x1="30" y1="180" x2="190" y2="180" stroke-width="8"/>'
    s+=speech(20,8,"You've earned it.",110,72,27)
    # the stairs up to the back room
    pts=[(160,410)]
    for i in range(10): x,y=pts[-1]; pts+= [(x,y-24),(x+40,y-24)]
    s+='<path d="M'+" L".join(f"{x},{y}" for x,y in pts)+' L560,410 Z" fill="#C9A27A"/>'
    s+='<path d="M560,170 L660,170" stroke-width="5"/><rect x="568" y="40" width="84" height="130" fill="#3E2E22"/>'
    s+=monster(610,170,"bang",0.75,stink=True)
    # him on the stairs, plate in hand, eyes wide open
    x,y=294,112
    s+=f'<path d="M{x-4},{y+150} L{x-24},{y+226}"/><path d="M{x+14},{y+150} L{x+22},{y+202}"/>'
    s+=man(x,y,"blank","#2F6BFF")
    s+=f'<circle cx="{x}" cy="{y}" r="34" fill="#fff"/><circle cx="{x-9}" cy="{y-6}" r="9" fill="#fff" stroke-width="3"/><circle cx="{x+13}" cy="{y-6}" r="9" fill="#fff" stroke-width="3"/>'
    s+=dot(x-7,y-6,3.2)+dot(x+15,y-6,3.2)+f'<path d="M{x-18},{y-22} q8,-6 16,-2 M{x+4},{y-24} q8,-4 16,2" stroke-width="3"/><ellipse cx="{x+3}" cy="{y+16}" rx="5" ry="6" fill="#141414"/>'
    s+=f'<path d="M{x+18},{y+70} L{x+52},{y+64}" stroke-width="5"/><ellipse cx="{x+76}" cy="{y+62}" rx="34" ry="9" fill="#fff"/><path d="M{x+58},{y+60} q8,-14 18,-2 q8,-12 18,2" fill="#8C6B4F" stroke-width="3"/>'
    s+=f'<path d="M{x-58},{y-40} l-10,-10 M{x-62},{y-14} l-16,0" stroke-width="3"/>'
    save(OUT,"intro-up-the-stairs-eyes-open",s)

if __name__=="__main__":
    draw_walk(sys.argv[1]); draw_stairs(sys.argv[1])
