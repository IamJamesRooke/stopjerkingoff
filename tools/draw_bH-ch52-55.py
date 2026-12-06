# Drawing for the 2026-12-06 five-star run on chapters 52-55 (bH-ch52-55), in the style of tools/draw_ch16_19.py.
# Usage: python3 tools/draw_bH-ch52-55.py images/illustrations/   (then: node /tmp/work/render.js final-step-off-the-step)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_devil_v3 import *

def save(OUT,name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)

def draw(OUT):
    W,H=680,440
    # The Final Step: daylight. The man on his front step, one foot out, has just booted the Little Monster
    # off the step; the pest sails into the yard in a tantrum. Across the yard the slob takes off running,
    # snack crumbs flying, sweating, arms up.
    s=head(W,H,"#9AD0FF")+sun(600,60,24)
    s+='<rect x="30" y="384" width="620" height="26" fill="#7FD8BE" stroke="none"/><line x1="30" y1="410" x2="650" y2="410"/>'
    # the house front, left: wall, open door, step
    s+='<path d="M30,410 L30,70 L196,70 L196,410 Z" fill="#FFF6E5" stroke="none"/><line x1="196" y1="70" x2="196" y2="384"/>'
    s+='<rect x="64" y="104" width="96" height="280" fill="#3B2A1E"/>'
    s+='<path d="M160,104 L186,118 L186,396 L160,384 Z" fill="#C98B4E"/>'
    s+=f'<circle cx="176" cy="292" r="5" fill="{YEL}" stroke-width="3"/>'
    s+='<rect x="54" y="384" width="160" height="26" fill="#C9CED6"/>'
    # the man on the step, happy, right leg kicked out toward the yard, one arm up
    x=118; y=384-152-86
    s+=man(x,y,"happy",SHIRT)
    s+=f'<path d="M{x-4},{y+152} L{x-14},{y+238}"/>'
    s+=f'<path d="M{x+14},{y+152} L{x+60},{y+196} L{x+100},{y+190}"/>'
    s+=f'<path d="M{x-16},{y+60} L{x-36},{y+120}"/><path d="M{x+16},{y+60} L{x+50},{y+20}"/>'
    # motion lines from the boot
    s+=f'<path d="M{x+112},{y+174} l16,-10 M{x+114},{y+190} l20,0 M{x+112},{y+206} l16,10" stroke="#fff" stroke-width="4"/>'
    # the pest flying off, tilted, tantrum
    s+=f'<g transform="rotate(22 300 260)">{monster(300,280,"tantrum",0.8)}</g>'
    s+='<path d="M250,300 q-14,6 -26,2 M246,318 q-14,4 -24,-2" stroke="#fff" stroke-width="4"/>'
    # the slob running off to the right, leaning, crumbs flying behind
    s+=f'<g transform="rotate(16 550 408)">{soy(550,408,1.15,"caught","up",tail=True)}</g>'
    s+="".join(f'<path d="M{px-3},{py} L{px+2},{py-3} L{px+4},{py+2} Z" fill="{DUST}" stroke-width="1.5"/>' for px,py in [(450,360),(462,372),(440,380),(470,350),(430,366)])
    s+='<path d="M430,300 l-30,0 M436,320 l-40,0 M430,340 l-30,0" stroke="#fff" stroke-width="5"/>'
    save(OUT,"final-step-off-the-step",s)

if __name__=="__main__":
    draw(sys.argv[1])
