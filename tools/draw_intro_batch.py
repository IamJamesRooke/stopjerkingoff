# Drawings for the opening chapters after James's 2026-12-04 notes (The Button, The Easy Method, Who Is Telling You This, The Empty House).
# Uses the slob Liar and the Little Monster from tools/draw_devil_v3.py.
# Usage: python3 tools/draw_intro_batch.py images/illustrations/
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_devil_v3 import *

W,H=680,440
def save(OUT,name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)
def txt(x,y,t,fs=18,col="#141414",anchor="middle",weight="700",italic=False):
    st=' font-style="italic"' if italic else ''
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Comic Sans MS, Chalkboard SE, Arial Rounded MT Bold, Arial, sans-serif" font-weight="{weight}" font-size="{fs}" fill="{col}" stroke="none"{st}>{t}</text>'
def person(x,y,sc,shirt,face="flat",legs_=(( -4,0,-18,86),(14,0,32,86)),arms=(),extra=""):
    """A plain person: head at (x,y) in local units of man(); legs and arms as local line segments from the hips/shoulders."""
    o=f'<g transform="translate({x},{y}) scale({sc})">'
    for (x1,y1,x2,y2) in arms: o+=f'<path d="M{x1},{y1} L{x2},{y2}"/>'
    o+=man(0,0,face,shirt)
    for (x1,y1,x2,y2) in legs_: o+=f'<path d="M{x1},{150+y1} L{x2},{150+y2}"/>'
    return o+extra+'</g>'

def draw(OUT):
    # 1. The Button: the ejection seat. The man presses the button; the back-room roof pops; the pet goes flying, plate and all, past the slob in the yard.
    s=floor(head(W,H,"#1F2A5A"),"#fff")+moon(620,56,16)+stars([(60,40),(300,30),(420,70),(150,160)])
    s+='<path d="M400,410 L400,170 L660,170 L660,410 Z" fill="#FFF6E5"/><line x1="400" y1="280" x2="660" y2="280"/>'
    s+='<path d="M530,100 L660,170 L530,170 Z" fill="#C0392B"/>'
    s+='<path d="M530,170 L400,170 L360,96 Z" fill="#C0392B"/><circle cx="400" cy="170" r="5" fill="#141414"/>'
    s+='<rect x="430" y="196" width="80" height="84" fill="#FFE9B0" stroke-width="3"/>'
    s+='<path d="M420,150 l-18,-14 M436,140 l-6,-20 M512,140 l8,-18 M524,152 l18,-10" stroke="#FFD23F" stroke-width="4"/>'
    s+='<path d="M470,268 L450,256 L490,244 L450,232 L490,220 L450,208 L490,196 L460,170 L480,150 L460,132" stroke-width="5"/><rect x="440" y="120" width="56" height="12" rx="4" fill="#9BD13A"/>'
    s+='<path d="M470,118 Q360,0 230,70" stroke="#fff" stroke-width="3" stroke-dasharray="8 10"/>'
    s+='<path d="M250,96 l30,6 M246,110 l26,10 M256,82 l28,0" stroke="#fff" stroke-width="3"/>'
    s+=f'<g transform="rotate(-24 200 80)">{monster(200,104,"dangle",0.72,stink=False)}</g>'
    s+='<ellipse cx="150" cy="68" rx="22" ry="6" fill="#fff" transform="rotate(-30 150 68)"/><path d="M136,52 Q148,36 160,48 Z" fill="#E2A24E" stroke-width="3"/><path d="M168,74 L158,70" stroke-width="4"/>'
    s+='<rect x="420" y="352" width="170" height="38" rx="8" fill="#FFF6E5"/><line x1="430" y1="390" x2="430" y2="408"/><line x1="580" y1="390" x2="580" y2="408"/>'
    s+='<rect x="424" y="334" width="50" height="22" rx="8" fill="#fff"/>'
    s+='<path d="M470,356 Q520,334 590,350 L590,372 L470,372 Z" fill="#5C7AEA"/><circle cx="452" cy="330" r="18" fill="#fff"/>'+dot(448,326,2.6)+dot(458,326,2.6)+'<path d="M446,338 q6,4 12,0" stroke-width="3"/>'
    s+='<rect x="600" y="350" width="46" height="58" fill="#9C6B3C"/><path d="M606,350 Q623,320 640,350 Z" fill="#FF3B30"/><rect x="604" y="346" width="38" height="8" rx="3" fill="#6B6B6B"/>'
    s+='<path d="M560,352 L612,334" stroke-width="5"/><path d="M612,312 l-6,-10 M626,306 l0,-12 M640,312 l6,-10" stroke="#FFD23F" stroke-width="4"/>'
    s+=soy(150,410,1.05,"caught","up",crumb=True)
    save(OUT,"button-ejection-seat",s)

    # 2. The Button, "What brings you back": the slob runs a cheap slide show of a bleak life on the side of your house
    s=floor(head(W,H,"#1F2A5A"),"#fff")+stars([(60,40),(200,60),(330,30)])
    s+='<path d="M360,410 L360,90 L680,90 L680,410 Z" fill="#FFF6E5" stroke="none"/><line x1="360" y1="90" x2="360" y2="410"/><line x1="360" y1="90" x2="680" y2="90"/>'
    s+='<path d="M230,262 L400,120 L640,120 L640,330 L400,330 L230,280 Z" fill="#FFF3B0" fill-opacity="0.35" stroke="none"/>'
    s+='<rect x="400" y="120" width="240" height="210" fill="#9A9AA6"/>'
    s+='<path d="M440,170 C430,150 460,136 474,150 C484,130 520,134 520,156 C540,156 540,180 520,182 L446,182 C430,182 428,170 440,170 Z" fill="#6E6E7A"/>'
    s+=''.join(f'<line x1="{x}" y1="190" x2="{x-6}" y2="206" stroke="#C9D3E6" stroke-width="3"/>' for x in (452,470,488,506))
    s+='<rect x="540" y="276" width="60" height="10" fill="#6E6E7A"/><line x1="548" y1="286" x2="548" y2="318"/><line x1="592" y1="286" x2="592" y2="318"/>'
    s+=scaled(man(0,0,"flat","#7A7A86")+'<path d="M-4,150 L-30,150 L-34,210 M14,150 L-10,150 L-14,210"/>',480,232,0.42)
    s+='<path d="M600,318 L600,296 M600,296 q-8,-6 -14,6 M600,300 q8,-8 14,4" stroke-width="3"/><rect x="590" y="306" width="20" height="14" fill="#8C6B4F" stroke-width="3"/>'
    s+='<path d="M400,120 L640,120 L640,330 L400,330 Z" fill="none" stroke-width="5"/>'
    s+='<line x1="420" y1="140" x2="620" y2="310" stroke="#fff" stroke-width="2" opacity="0.4"/><line x1="610" y1="132" x2="430" y2="300" stroke="#fff" stroke-width="2" opacity="0.25"/>'
    s+='<rect x="196" y="250" width="56" height="40" rx="6" fill="#6B6B6B"/><circle cx="244" cy="270" r="12" fill="#BFE3FF"/><path d="M204,254 L240,286 M200,270 L230,250" stroke="#E8D6B0" stroke-width="6"/>'
    s+='<line x1="210" y1="290" x2="200" y2="330"/><line x1="238" y1="290" x2="248" y2="330"/><line x1="224" y1="290" x2="224" y2="330"/>'
    s+=soy(120,410,1.25,"smug","point",crumb=True)
    save(OUT,"button-fear-slide-show",s)

    # 3. The Button, "It hasn't run out": the father runs down the road to the ragged son coming home from the pigs
    s=head(W,H,"#FFD6A5")+sun(560,110,46)
    s+='<path d="M28,300 Q340,270 652,300 L652,412 L28,412 Z" fill="#B5D98A" stroke="none"/>'
    s+='<path d="M80,412 C200,360 300,330 420,300 L470,300 C380,336 300,372 220,412 Z" fill="#E8D6B0" stroke-width="3"/>'
    s+='<path d="M560,300 L560,240 L610,206 L660,240 L660,300 Z" fill="#FFF6E5" stroke-width="4"/><rect x="598" y="262" width="22" height="38" fill="#9C6B3C" stroke-width="3"/>'
    s+='<path d="M40,300 L40,270 L130,270 L130,300 M40,282 L130,282" stroke-width="4"/><ellipse cx="80" cy="292" rx="18" ry="10" fill="#FFB0C0" stroke-width="3"/><ellipse cx="108" cy="294" rx="14" ry="8" fill="#FFB0C0" stroke-width="3"/>'
    # the son, ragged, head down, walking in from the left
    s+=person(250,232,0.62,"#A68A64","blank",legs_=((-4,0,-20,84),(14,0,24,86)),arms=((-14,44,-34,130),(14,44,30,132)),
              extra='<path d="M-14,70 l10,6 l-4,10 M10,100 l12,4 l-6,10 M-20,128 l8,10 l6,-6" stroke-width="3"/><path d="M-18,150 l6,10 l6,-8 l6,10 l6,-8" stroke-width="3"/>')
    # the father, running, arms wide, robe flying
    s+=person(400,190,0.72,"#5C7AEA","happy",legs_=((-4,0,-46,70),(14,0,50,78)),arms=((-14,44,-80,10),(14,44,84,0)),
              extra='<path d="M20,60 C60,80 70,130 50,160 L24,152 Z" fill="#5C7AEA"/><path d="M-26,-20 q-8,-14 4,-22 M30,-24 q8,-14 -4,-22" stroke="#fff" stroke-width="0"/><path d="M-44,-10 C-40,-40 40,-40 40,-10" stroke="#fff" stroke-width="0"/><path d="M-24,-28 C-10,-44 14,-44 26,-28" stroke="#DDD" stroke-width="10"/>')
    s+='<path d="M486,240 l26,0 M480,262 l30,4 M490,284 l22,6" stroke="#141414" stroke-width="3"/>'
    save(OUT,"button-father-runs",s)

    # 4. The Easy Method: the Liar's lies on a long list, crossed out one at a time, plenty still to go
    s=floor(head(W,H,"#7FD8BE"))
    lies=["It feels good.","I've earned it.","I could stop any time.","Nobody gets hurt.","Just once.","It's only in my head.","It relaxes me.","I'll be sorry in the morning."]
    from PIL import ImageFont
    import glob as _g
    _f=ImageFont.truetype(_g.glob("/usr/share/fonts/**/LiberationSans-Bold.ttf",recursive=True)[0],27)
    s+='<path d="M196,28 L604,28 L604,374 C604,398 574,400 554,384 L554,412 C514,424 454,416 424,410 L206,410 C196,410 196,400 196,386 Z" fill="#fff" stroke-width="4"/>'
    s+='<path d="M554,384 C574,400 604,398 604,374 C594,360 554,364 554,384 Z" fill="#E8E2D0" stroke-width="3"/>'
    for i,l in enumerate(lies):
        y=70+i*42
        s+=txt(214,y,l,27,anchor="start")
        w=_f.getlength(l)
        if i<3: s+=f'<path d="M206,{y-9} Q{214+w/2},{y-18} {222+w},{y-11}" stroke="#FF3B30" stroke-width="5"/>'
        if i==3: s+=f'<path d="M206,{y-9} Q250,{y-15} 296,{y-11}" stroke="#FF3B30" stroke-width="5"/>'
    s+=person(110,186,0.9,"#FF8C42","happy",legs_=((-4,0,-18,86),(14,0,32,86)),arms=((14,44,169,-58),(-14,44,-34,120)))
    s+='<path d="M294,176 L258,138 L268,128 L304,166 Z" fill="#FF3B30" stroke-width="3"/><path d="M294,176 L308,182 L304,166 Z" fill="#141414" stroke-width="2"/>'
    s+=soy(642,410,0.6,"sulk","down",crumb=True)
    save(OUT,"easy-method-lies-crossed-out",s)

    # 5. Who Is Telling You This: a man with a hand-drawn map leads another man through a minefield
    s=floor(head(W,H,"#C9E7A7"))
    import random
    random.seed(3)
    mines=[(90,330),(160,380),(210,300),(300,360),(350,290),(420,390),(470,320),(560,370),(600,300),(250,250),(520,250),(130,260)]
    path_pts="M40,404 C120,400 140,350 200,344 S300,320 330,330 S400,370 440,350 S520,280 640,270"
    s+=f'<path d="{path_pts}" stroke="#8C6B4F" stroke-width="4" stroke-dasharray="4 12"/>'
    for (x,y) in mines: s+=f'<path d="M{x-14},{y} Q{x},{y-20} {x+14},{y} Z" fill="#4A4A4A" stroke-width="3"/><circle cx="{x}" cy="{y-12}" r="3" fill="#FF3B30" stroke="none"/>'
    s+=f'<rect x="604" y="226" width="6" height="44" fill="#9C6B3C" stroke-width="2"/><path d="M610,228 L640,236 L610,246 Z" fill="#FFD23F" stroke-width="3"/>'
    s+=person(390,232,0.5,"#2F6BFF","happy",legs_=((-4,0,-14,86),(14,0,30,86)),arms=((14,44,70,30),(-14,44,-60,40)),
              extra='<g transform="rotate(-12 82 20)"><rect x="56" y="-8" width="60" height="48" fill="#FFF3B0" stroke-width="4"/><path d="M64,30 Q80,10 90,22 T110,0" stroke="#FF3B30" stroke-width="3" stroke-dasharray="3 5"/><path d="M104,2 l8,8 M112,2 l-8,8" stroke-width="3"/></g>')
    s+=person(260,262,0.5,"#6BCB77","flat",legs_=((-4,0,-10,86),(14,0,36,78)),arms=((-14,44,-40,110),(14,44,40,110)))+sweat(290,236)
    save(OUT,"who-map-through-the-minefield",s)

    # 5b. Who Is Telling You This: Romans 8:1, plain, on an open book; the verdict torn up beside it
    s=head(W,H,"#FFF3B0")
    s+='<path d="M80,90 Q210,60 340,96 L340,380 Q210,346 80,376 Z" fill="#fff" stroke-width="5"/><path d="M340,96 Q470,60 600,90 L600,376 Q470,346 340,380 Z" fill="#fff" stroke-width="5"/>'
    s+='<path d="M80,376 Q210,346 340,380 Q470,346 600,376 L600,392 Q470,362 340,396 Q210,362 80,392 Z" fill="#9C6B3C" stroke-width="4"/>'
    for i in range(9): s+=f'<line x1="110" y1="{130+i*26}" x2="{310-(i%3)*30}" y2="{130+i*26}" stroke="#C9C9C9" stroke-width="4"/>'
    for i,l in enumerate(["There is","therefore now","no condemnation","to those who are","in Christ Jesus."]):
        s+=txt(470,140+i*40,l,28)
    s+=txt(470,352,"Romans 8:1",28,col="#7B3FBF")
    s+='<path d="M60,410 L96,398 L104,420 L70,428 Z M610,408 L640,394 L650,416 L620,426 Z M560,420 L590,412 L594,428 Z" fill="#DDD" stroke-width="3"/>'
    save(OUT,"who-romans-8-1",s)

    # 6. The Empty House, "Why the Little Monster came back": his room still kept for him. Name on the door, mail piled up, cocoa on the nightstand. He sulks on the front step outside.
    s=floor(head(W,H,"#FFE0B5"))
    s+='<rect x="40" y="70" width="110" height="340" fill="#9C6B3C"/><rect x="52" y="84" width="86" height="326" fill="#C08552" stroke-width="3"/><circle cx="128" cy="250" r="6" fill="#FFD23F"/>'
    s+='<rect x="66" y="110" width="58" height="34" rx="6" fill="#FFF6E5" stroke-width="3"/>'+monster(95,140,"tantrum",0.36,stink=False)
    for k,(x,r) in enumerate([(70,-8),(100,6),(84,-3),(118,10),(92,-12),(108,2)]):
        y=402-k*12
        s+=f'<rect x="{x-20+40}" y="{y-12}" width="44" height="16" rx="2" fill="#fff" stroke-width="3" transform="rotate({r} {x+42} {y-4})"/><path d="M{x+22},{y-12} L{x+42},{y-2} L{x+62},{y-12}" stroke-width="2" transform="rotate({r} {x+42} {y-4})"/>'
    s+='<rect x="250" y="300" width="230" height="56" rx="10" fill="#FFF6E5"/><line x1="264" y1="356" x2="264" y2="408"/><line x1="466" y1="356" x2="466" y2="408"/>'
    s+='<rect x="256" y="280" width="64" height="30" rx="10" fill="#fff"/><path d="M300,300 L480,300 L480,330 L300,330 Z" fill="#9BD13A"/><path d="M300,300 Q390,288 480,300" stroke-width="4"/>'
    s+='<rect x="500" y="316" width="70" height="92" fill="#9C6B3C"/><line x1="500" y1="350" x2="570" y2="350"/><circle cx="535" cy="334" r="4" fill="#FFD23F"/>'
    s+='<path d="M514,316 L518,286 L546,286 L550,316 Z" fill="#FF8FB1" stroke-width="3.5"/><path d="M550,294 q14,2 10,14 q-4,6 -12,4" stroke-width="3.5"/><path d="M518,288 Q532,280 546,288" fill="#7A4A2A" stroke-width="2"/>'
    s+='<rect x="522" y="278" width="9" height="8" rx="2" fill="#fff" stroke-width="2"/><rect x="533" y="276" width="9" height="8" rx="2" fill="#fff" stroke-width="2"/>'
    s+='<path d="M524,268 q-6,-10 0,-20 q6,-10 0,-20 M540,268 q-6,-10 0,-20 q6,-10 0,-20" stroke="#B0B0B0" stroke-width="3"/>'
    s+='<line x1="560" y1="316" x2="560" y2="250"/><path d="M542,250 L578,250 L570,222 L550,222 Z" fill="#FFD23F"/>'
    s+='<rect x="430" y="70" width="190" height="130" fill="#7FA8D8"/><defs><clipPath id="kw"><rect x="430" y="70" width="190" height="130"/></clipPath></defs>'
    s+='<g clip-path="url(#kw)">'+''.join(f'<line x1="{x}" y1="70" x2="{x-12}" y2="200" stroke="#D6E6F7" stroke-width="2"/>' for x in range(440,640,22))
    s+='<rect x="430" y="176" width="190" height="24" fill="#B8BCC6" stroke-width="3"/>'+monster(560,180,"bang",0.55,stink=False)+'</g>'
    s+='<rect x="430" y="70" width="190" height="130" fill="none"/><line x1="525" y1="70" x2="525" y2="200" stroke-width="4"/><line x1="420" y1="200" x2="630" y2="200" stroke-width="8"/>'
    s+='<rect x="200" y="96" width="60" height="70" fill="#FFF6E5" stroke-width="4"/>'+monster(230,154,"dangle",0.5,stink=False)
    save(OUT,"empty-house-room-kept-for-him",s)

if __name__=="__main__":
    draw(sys.argv[1])
