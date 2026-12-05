# Chapters 4-8 five-star run (2026-12-05): three Liar drawings so every chapter ties to the Liar.
# Usage: python3 tools/draw_ch4_8.py images/illustrations/   (then render the SVGs to PNG at 2x with Playwright)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_devil_v3 import *

def save(OUT,name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)

def house_with_pet(x0=380, sky="#FFF6E5"):
    s=f'<path d="M{x0},410 L{x0},150 L{x0+150},60 L{x0+300},150 L{x0+300},410 Z" fill="{sky}"/><line x1="{x0}" y1="270" x2="{x0+300}" y2="270"/>'
    s+=f'<defs><clipPath id="up{x0}"><rect x="{x0+180}" y="160" width="90" height="90"/></clipPath></defs>'
    s+=f'<rect x="{x0+180}" y="160" width="90" height="90" fill="#FFD23F"/><g clip-path="url(#up{x0})">'+monster(x0+225,252,"bang",0.7,stink=False)+f'</g><rect x="{x0+180}" y="160" width="90" height="90" fill="none"/>'
    s+=f'<path d="M{x0+190},150 l-10,-12 M{x0+225},146 l0,-16 M{x0+260},150 l10,-12" stroke-width="4"/>'
    return s

def draw(OUT):
    W,H=680,440
    # The Voice Under the Window: you look out the window and catch him mid-line. You laugh; he's caught.
    s=floor(head(W,H,"#9AD0FF"),None)+sun(600,70,30)
    s+='<rect x="30" y="380" width="620" height="30" fill="#7FD8BE" stroke="none"/>'
    s+='<path d="M400,410 L400,110 L650,110 L650,410 Z" fill="#FFF6E5"/>'
    s+='<defs><clipPath id="cw"><rect x="440" y="170" width="150" height="130"/></clipPath></defs>'
    s+='<rect x="440" y="170" width="150" height="130" fill="#FFD23F"/><g clip-path="url(#cw)">'+man(515,226,"happy")+'</g><rect x="440" y="170" width="150" height="130" fill="none"/><line x1="430" y1="300" x2="600" y2="300" stroke-width="8"/>'
    s+='<path d="M560,206 q10,-6 16,2 M566,226 q10,-4 14,4" stroke-width="3"/>'
    s+=soy(200,408,1.45,"caught","up",crumb=True)
    s+=speech(40,70,"You've earned it.",190,170,19)
    s+=sweat(250,190)
    save(OUT,"voice-caught-at-the-window",s)

    # The Little Monster: the pet bangs upstairs; out in the yard the slob, napkin tucked in, fork up, does the talking.
    s=floor(head(W,H,"#1F2A5A"),"#fff")+moon(80,64,20)+stars([(170,40),(240,90),(130,150),(330,46)])
    s+=house_with_pet(340)
    s+='<rect x="370" y="300" width="130" height="90" fill="#BFE3FF"/>'
    nap='<path d="M-14,-80 L14,-80 L22,-52 L-22,-52 Z" fill="#fff" stroke-width="3"/>'
    fork='<path d="M58,-92 L70,-150" stroke-width="5"/><path d="M62,-150 L64,-170 M70,-150 L70,-172 M78,-150 L76,-170 M62,-150 L78,-150" stroke-width="3.5"/>'
    s+=soy(160,410,1.35,"talk","cup",crumb=True,hat=nap+fork)
    s+=speech(120,96,"A man has to eat.",190,250,20)
    save(OUT,"little-monster-a-man-has-to-eat",s)

    # But It Feels Good: two panels. Night: the slob under the window, "Why would I ever quit?" Morning: same window, only crumbs on the grass.
    s=head(W,H,"#FFF6E5")
    s+='<rect x="30" y="30" width="300" height="380" rx="18" fill="#1F2A5A"/><rect x="350" y="30" width="300" height="380" rx="18" fill="#9AD0FF"/>'
    for x0,lit in ((30,"#FFD23F"),(350,"#FFF6E5")):
        s+=f'<rect x="{x0+180}" y="60" width="110" height="350" fill="#FFF6E5"/><rect x="{x0+200}" y="110" width="70" height="70" fill="{lit}"/><line x1="{x0+235}" y1="110" x2="{x0+235}" y2="180" stroke-width="3"/><line x1="{x0}" y1="410" x2="{x0+300}" y2="410"/>'
    s+=moon(70,70,16)+stars([(130,60),(170,110)])+sun(400,80,24)
    s+=soy(100,404,1.05,"smug","cup",crumb=True,tail=False)
    s+=speech(44,150,"Why would I\never quit?",100,280,17)
    s+=''.join(f'<path d="M{x-3},{y} L{x+2},{y-3} L{x+4},{y+2} Z" fill="#F58A1F" stroke-width="1.5"/>' for x,y in [(410,404),(424,400),(438,405),(452,401),(400,399)])

    save(OUT,"feels-good-question-at-the-peak",s)

def draw_ransom(OUT):
    W,H=680,440
    # The Empty House: protection money. You hand a sack of cash to the tantrum pest in his room; a crayon ransom note on the wall.
    s=floor(head(W,H,"#FFD23F"))
    s+='<rect x="40" y="60" width="120" height="350" fill="#FFF6E5"/><rect x="60" y="90" width="80" height="320" fill="#9C6B3C"/><circle cx="126" cy="260" r="6" fill="#141414"/>'
    s+=standing(240,"squeeze")
    s+='<path d="M262,250 L330,262" stroke-width="7"/>'
    s+='<path d="M330,236 Q318,262 330,290 Q360,304 392,290 Q404,262 392,236 Q376,226 361,234 Q346,226 330,236 Z" fill="#7FD8BE"/><path d="M346,232 L376,232" stroke-width="4"/>'
    s+='<text x="361" y="278" text-anchor="middle" font-family="Arial, sans-serif" font-weight="700" font-size="30" fill="#141414" stroke="none">$</text>'
    s+='<rect x="430" y="330" width="180" height="40" rx="14" fill="#FF8FB1"/><line x1="450" y1="370" x2="450" y2="408"/><line x1="590" y1="370" x2="590" y2="408"/>'
    s+=monster(520,330,"bang",1.3)
    s+='<g transform="rotate(-6 560 120)"><rect x="470" y="70" width="170" height="100" fill="#fff" stroke-width="3"/>'
    s+='<text x="555" y="112" text-anchor="middle" font-family="Comic Sans MS, Chalkboard SE, Arial, sans-serif" font-weight="700" font-size="30" fill="#FF3B30" stroke="none">PAY UP</text>'
    s+='<text x="555" y="150" text-anchor="middle" font-family="Comic Sans MS, Chalkboard SE, Arial, sans-serif" font-weight="700" font-size="20" fill="#2F6BFF" stroke="none">or I BANG</text></g>'
    s+='<path d="M470,300 l-10,-10 M470,280 l-14,-2 M570,300 l10,-10 M570,280 l14,-2" stroke-width="4"/>'
    save(OUT,"empty-house-protection-money",s)

if __name__=="__main__":
    if len(sys.argv)>2 and sys.argv[2]=="ransom": draw_ransom(sys.argv[1])
    else: draw(sys.argv[1]); draw_ransom(sys.argv[1])
