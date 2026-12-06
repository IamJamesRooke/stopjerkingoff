# The Introduction's dragon (James 12-06): "what's imagined is a dragon, but when you peek inside, you see the pipsqueak".
# Left: outside the back-room door he IMAGINES a huge, angry, fire-breathing dragon. Right: he cracks the door and peeks:
# the tiny tantrum toddler. Replaces the old intro-dragon-imagined-vs-pipsqueak (same file name).
# Usage: python3 tools/draw_intro_dragon.py images/illustrations/
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_devil_v3 import *

W,H=680,440
def save(OUT,name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)
PURP="#7E4FD8"; PURP2="#B79BFF"; FIRE="#FF8C1A"; FIRE2="#FFD23F"

def dragon_head():
    """Neck from the right, angry head facing left at (0,0), jaws open, fire blasting left."""
    o=f'<path d="M110,40 C70,40 40,20 22,6 L30,-16 C50,-2 80,14 116,14 Z" fill="{PURP}"/>'
    o+=f'<path d="M80,4 L70,-30 L86,-14 L96,-40 L104,-10 L124,-26 L112,10 Z" fill="{PURP2}" stroke-width="2.5"/>'
    o+=f'<path d="M30,-14 C10,-24 -26,-16 -40,-4 L-44,6 L-14,4 L-40,16 L-30,24 C-6,26 24,24 34,10 Z" fill="{PURP}"/>'
    o+=f'<path d="M-40,5 L-14,4 L-40,15" fill="#8B1E1E" stroke-width="2"/>'
    o+=f'<path d="M-34,-3 l4,6 l4,-6 l4,6 l4,-6 M-34,14 l4,-5 l4,5 l4,-5 l4,5" fill="#fff" stroke-width="1.5"/>'
    o+=f'<path d="M14,-18 L26,-42 L26,-16 M26,-14 L46,-32 L36,-8" fill="{PURP2}" stroke-width="2.5"/>'
    o+=f'<ellipse cx="6" cy="-6" rx="7" ry="5" fill="{FIRE2}" stroke-width="2"/><circle cx="4" cy="-6" r="2.4" fill="#141414" stroke="none"/><path d="M-6,-14 L16,-10" stroke-width="3.5"/>'
    o+=f'<path d="M-30,-14 q-4,-8 2,-12 M-20,-16 q-2,-8 4,-10" stroke="#8C8C8C" stroke-width="2.5"/>'
    fx,fy=-44,10
    o+=f'<path d="M{fx},{fy} C{fx-30},{fy-40} {fx-70},{fy-30} {fx-96},{fy-44} C{fx-80},{fy-20} {fx-110},{fy-10} {fx-130},{fy-14} C{fx-104},{fy+6} {fx-120},{fy+26} {fx-140},{fy+34} C{fx-100},{fy+40} {fx-60},{fy+30} {fx},{fy+6} Z" fill="{FIRE}"/>'
    o+=f'<path d="M{fx-6},{fy+2} C{fx-30},{fy-20} {fx-58},{fy-14} {fx-78},{fy-20} C{fx-66},{fy-4} {fx-84},{fy+4} {fx-96},{fy+10} C{fx-66},{fy+18} {fx-36},{fy+14} {fx-6},{fy+4} Z" fill="{FIRE2}" stroke="none"/>'
    return o

def person(face):
    """Man at (0,0) head center, legs to y=238, face drawn by caller-supplied svg."""
    return man(0,0,"blank","#2F6BFF")+legs(0,152,14)+'<circle cx="0" cy="0" r="34" fill="#fff"/>'+face

def draw(OUT):
    s=head(W,H,"#4B3B6B")
    s+='<defs><clipPath id="cv"><rect width="680" height="440" rx="28"/></clipPath></defs><g clip-path="url(#cv)">'
    s+='<rect x="340" y="0" width="340" height="440" fill="#FFE6C7" stroke="none"/></g>'
    s+='<line x1="340" y1="0" x2="340" y2="440" stroke-width="4"/><line x1="30" y1="410" x2="330" y2="410" stroke="#fff"/><line x1="350" y1="410" x2="650" y2="410"/>'
    # LEFT: the closed door, a red glow under it, and the dragon he pictures
    s+='<rect x="210" y="230" width="90" height="180" fill="#9C6B3C"/><circle cx="222" cy="322" r="5" fill="#FFD23F"/>'
    s+='<path d="M210,408 L300,408 L330,428 L180,428 Z" fill="#FF5A3C" stroke="none" opacity="0.7"/>'
    s+='<path d="M196,250 l-12,-8 M196,276 l-16,0 M312,250 l12,-8 M312,276 l16,0" stroke="#fff" stroke-width="3"/>'
    face_scared='<circle cx="-9" cy="-6" r="9" fill="#fff" stroke-width="3"/><circle cx="13" cy="-6" r="9" fill="#fff" stroke-width="3"/>'+dot(-7,-8,3.2)+dot(15,-8,3.2)+'<path d="M-18,-24 q8,-8 16,-2 M4,-26 q8,-4 16,2" stroke-width="3"/><path d="M-6,16 q4,-6 8,0 q4,6 8,0" stroke-width="3"/>'
    s+=scaled(person(face_scared)+sweat(40,-20)+sweat(-42,-6),90,232,0.75).replace('stroke="#141414"','stroke="#141414"')
    s+='<g stroke="#fff">'+'</g>'
    s+='<path d="M40,170 C10,170 10,116 44,110 C40,66 96,44 136,62 C160,30 236,30 258,62 C296,50 330,80 318,116 C340,130 332,172 300,176 C292,200 246,206 226,192 C200,210 140,208 124,192 C96,206 52,200 48,184 C28,184 26,170 40,170 Z" fill="#fff"/>'
    s+='<circle cx="104" cy="200" r="8" fill="#fff"/><circle cx="96" cy="182" r="0" fill="#fff"/>'
    s+='<rect x="240" y="76" width="44" height="90" fill="#9C6B3C" stroke-width="3"/><rect x="250" y="84" width="34" height="80" fill="#1F2A5A" stroke-width="2"/>'
    s+=scaled(dragon_head(),196,116,0.8)
    # RIGHT: the door cracked open, him peeking in, and the pipsqueak
    s+='<rect x="530" y="230" width="90" height="180" fill="#FFF3B0"/><path d="M530,230 L486,214 L486,424 L530,410 Z" fill="#9C6B3C"/><circle cx="496" cy="322" r="5" fill="#FFD23F"/>'
    s+='<line x1="530" y1="230" x2="620" y2="230"/><line x1="620" y1="230" x2="620" y2="410"/>'
    s+=monster(576,406,"tantrum",0.85,stink=True)
    s+='<path d="M534,350 l-0,-0 M612,340 l6,-8 M614,360 l6,0 M540,340 l-6,-8 M538,360 l-6,0" stroke-width="2.5"/>'
    face_meh=dot(-6,-6)+dot(10,-6)+'<path d="M-14,-20 l12,2 M4,-26 q8,-6 16,2" stroke-width="3"/><path d="M-4,14 L10,14" stroke-width="3.5"/>'
    s+=f'<g transform="translate(462,236) rotate(14) scale(0.75)">{person(face_meh)}</g>'
    save(OUT,"intro-dragon-imagined-vs-pipsqueak",s)

if __name__=="__main__":
    draw(sys.argv[1])
