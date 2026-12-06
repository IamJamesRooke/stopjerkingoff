# The One-Way Mirror: a man on his couch in daylight, puzzled at a glowing laptop; his thought cloud shows the woman as a person with a life
# (teaching a class, laughing with friends, holding a child). Nothing on the screen but glow. No words.
# Usage: python3 tools/draw_mirror_person.py images/illustrations/
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_devil_v3 import *

def save(OUT,name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)

def draw(OUT):
    W,H=680,440
    s=floor(head(W,H,"#BFE3FF"))
    s+=window(560,200,90,90,"#9AD0FF")+sun(605,236,14)
    # couch, man sitting, laptop on his knees with a plain glow
    s+=couch(150,300,300,"#7FA8D8")
    s+=man(300,236,"flat","#6BCB77")
    s+='<path d="M290,388 L288,408 M314,388 L318,408" stroke-width="6"/>'
    # puzzled face: one brow up, mouth sideways squiggle; one hand scratching his head
    s+='<circle cx="300" cy="236" r="34" fill="#fff"/>'
    s+=dot(292,232,3.6)+dot(310,232,3.6)+'<path d="M284,220 l12,-2 M302,214 q8,-6 16,2" stroke-width="3.5"/><path d="M290,252 q6,-5 10,0 q5,5 10,-1" stroke-width="3.5"/>'
    s+='<path d="M318,282 L352,250 L338,214" stroke-width="5"/><circle cx="336" cy="210" r="7" fill="#fff" stroke-width="3"/>'
    s+='<path d="M346,196 l6,-6 M352,206 l9,-2" stroke-width="3"/>'
    # laptop on his knees, lid toward us, glow on his face
    s+='<path d="M282,288 L264,330" stroke-width="5"/>'
    s+='<rect x="244" y="300" width="112" height="76" rx="6" fill="#B8BCC6"/><rect x="236" y="374" width="128" height="12" rx="4" fill="#8C8C96"/>'
    s+='<circle cx="300" cy="338" r="8" fill="#fff" stroke-width="3"/><path d="M262,292 l-6,-10 M300,290 l0,-12 M338,292 l6,-10" stroke="#9AD8FF" stroke-width="4"/>'
    # thought cloud with the woman's life
    s+='<circle cx="276" cy="176" r="7" fill="#fff"/><circle cx="262" cy="154" r="10" fill="#fff"/>'
    s+='<path d="M60,140 C20,140 20,80 60,74 C60,30 130,22 160,46 C190,18 270,20 290,54 C340,40 400,60 392,100 C430,110 426,160 384,162 C380,190 320,198 300,180 C270,200 200,198 180,180 C150,198 80,196 70,170 C40,170 40,140 60,140 Z" fill="#fff"/>'
    # 1: teaching a class (chalkboard, pointer)
    s+='<rect x="68" y="72" width="70" height="46" fill="#2F5D3A" stroke-width="4"/><path d="M78,86 l20,0 M78,96 l34,0 M78,106 l14,0" stroke="#fff" stroke-width="2.5"/>'
    s+=scaled(woman(0,0,"#FF8FB1",face="happy")+legs(0,152,8),150,96,0.36)+'<path d="M144,118 L130,100" stroke-width="3"/>'
    # 2: laughing with friends
    s+=scaled(woman(0,0,"#FF8FB1",face="happy")+legs(0,152,8),232,80,0.36)
    s+=scaled(man(0,0,"happy","#5C7AEA")+legs(0,152,8),198,88,0.32)+scaled(woman(0,0,"#7FD8BE",hair="#141414",face="happy")+legs(0,152,8),264,88,0.32)
    s+='<path d="M222,52 l-4,-8 M232,48 l0,-9 M242,52 l4,-8" stroke-width="2.5"/>'
    # 3: holding a child
    s+=scaled(woman(0,0,"#FF8FB1",face="happy")+legs(0,152,8),338,84,0.36)
    s+=scaled(man(0,0,"happy","#FFD23F"),354,112,0.2)+'<path d="M330,110 Q344,124 360,114" stroke-width="3"/>'
    s+='<path d="M366,70 C362,62 372,58 374,66 C376,58 386,62 382,70 L374,78 Z" fill="#FF5A5F" stroke-width="2"/>'
    save(OUT,"mirror-a-person-with-a-life",s)

if __name__=="__main__":
    draw(sys.argv[1])
