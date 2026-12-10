# Draws the illustrations in images/illustrations/ as SVG. Usage: python3 tools/draw_illustrations.py images/illustrations/
# PNGs are rendered from the SVGs at 2x (a headless browser screenshot of the <svg> element).
import sys
OUT=sys.argv[1]
INK="#141414"; LIME="#9BD13A"; STINK="#C7F05A"; SHIRT="#2F6BFF"; RED="#FF3B30"; YEL="#FFD23F"; GLOW="#BFE3FF"
SW=5
def head(w,h,bg):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<defs><filter id="r" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="2"/></filter></defs>
<rect width="{w}" height="{h}" rx="28" fill="{bg}"/>
<g filter="url(#r)" stroke="{INK}" stroke-width="{SW}" stroke-linecap="round" stroke-linejoin="round" fill="none">
'''
TAIL="</g></svg>\n"
def dot(x,y,r=3.6): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}" stroke="none"/>'
def seg(x,y,s,ch):
    a=(x,y,x+s,y); b=(x+s,y,x+s,y+s); c=(x+s,y+s,x+s,y+2*s); d=(x,y+2*s,x+s,y+2*s); e=(x,y+s,x,y+2*s); f=(x,y,x,y+s); g=(x,y+s,x+s,y+s)
    m={'2':[a,b,g,e,d],'0':[a,b,c,d,e,f]}
    return "".join(f'<line x1="{p[0]}" y1="{p[1]}" x2="{p[2]}" y2="{p[3]}" stroke="{RED}" stroke-width="3.4"/>' for p in m[ch])
def clock(x,y):
    s=9; o=f'<rect x="{x}" y="{y}" width="80" height="40" rx="7" fill="{INK}"/>'
    o+=seg(x+11,y+10,s,'2')+dot(x+30,y+15,2).replace(INK,RED)+dot(x+30,y+25,2).replace(INK,RED)+seg(x+38,y+10,s,'0')+seg(x+56,y+10,s,'0')
    return o
def stars(pts): return "".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#fff" stroke="none"/>' for x,y in pts)
def moon(x,y,r=20): return f'<path d="M{x},{y-r} a{r},{r} 0 1,0 {r*0.9},{r*1.5} a{r*0.75},{r*0.75} 0 1,1 {-r*0.9},{-r*1.5} Z" fill="{YEL}" stroke="none"/>'
def monster(tx,ty,pose,sc=1.0,stink=True):
    o=f'<g transform="translate({tx},{ty}) scale({sc})">'
    if stink:
        for dx in (-20,0,20):
            o+=f'<path d="M{dx},-66 c-7,-9 7,-15 0,-24 c-7,-9 7,-15 0,-24" stroke="{STINK}" stroke-width="4"/>'
    if pose=="bang":
        o+=f'<path d="M-24,-26 Q-42,-20 -44,-8"/><path d="M24,-26 Q42,-20 44,-8"/>'
        o+=f'<circle cx="-44" cy="-6" r="7" fill="{LIME}"/><circle cx="44" cy="-6" r="7" fill="{LIME}"/>'
    o+=f'<path d="M-30,-8 C-34,-38 -19,-56 0,-56 C19,-56 34,-38 30,-8 C27,2 -27,2 -30,-8 Z" fill="{LIME}"/>'
    o+='<path d="M-4,-55 q1,-12 6,-3 q3,-11 7,1" stroke-width="4"/>'
    if pose=='dangle':
        o+='<circle cx="-10" cy="-35" r="9" fill="#fff"/><circle cx="10" cy="-35" r="9" fill="#fff"/>'
    if pose=="dangle":
        o+=dot(-8,-33)+dot(12,-33)
        o+='<path d="M-19,-46 L-4,-41"/><path d="M19,-46 L4,-41"/><path d="M-7,-18 q7,-8 14,0" stroke-width="4"/><path d="M-4,-17 q4,4 8,0" fill="#FF8FA3" stroke-width="2.5"/>'
        o+='<path d="M-16,-27 q-3,6 0,9 q3,-3 0,-9 Z" fill="#4FB3FF" stroke-width="2"/>'
        o+='<path d="M-22,-12 Q0,-2 16,-9"/><path d="M22,-12 Q0,-2 -16,-9"/>'
        o+=f'<ellipse cx="-11" cy="6" rx="6" ry="8" fill="{LIME}"/><ellipse cx="11" cy="6" rx="6" ry="8" fill="{LIME}"/>'
    else:
        # tantrum: eyes screwed shut, mouth wide open, tears flying
        o+='<path d="M-17,-40 l8,4 l-8,4" stroke-width="3.5"/><path d="M17,-40 l-8,4 l8,4" stroke-width="3.5"/>'
        o+='<ellipse cx="0" cy="-17" rx="10" ry="8" fill="#5a1414"/><path d="M-5,-12 q5,-4 10,0" stroke="#FF8FA3" stroke-width="3"/>'
        o+='<path d="M-20,-34 q-12,4 -18,16" stroke="#4FB3FF" stroke-width="3.5"/><path d="M20,-34 q12,4 18,16" stroke="#4FB3FF" stroke-width="3.5"/>'
        o+='<circle cx="-40" cy="-14" r="3" fill="#4FB3FF" stroke="none"/><circle cx="40" cy="-14" r="3" fill="#4FB3FF" stroke="none"/>'
        o+=f'<ellipse cx="-13" cy="0" rx="9" ry="5" fill="{LIME}"/><ellipse cx="13" cy="0" rx="9" ry="5" fill="{LIME}"/>'
    return o+'</g>'

# A. The back room (Intro)
s=head(800,560,"#2B3A8F")
s+=moon(690,70)+stars([(90,60),(150,120),(600,50),(740,140),(60,180)])
s+='<line x1="40" y1="520" x2="760" y2="520"/>'
s+='<path d="M140,210 L400,70 L660,210 Z" fill="#FF5A5F"/>'
s+='<rect x="160" y="210" width="480" height="310" fill="#FFF6E5"/>'
s+='<line x1="160" y1="365" x2="640" y2="365" stroke-width="7"/><line x1="440" y1="210" x2="440" y2="365"/>'
s+='<path d="M200,520 L200,500 L230,500 L230,480 L260,480 L260,460 L290,460 L290,440 L320,440 L320,420 L350,420 L350,400 L380,400 L380,385 L410,385 L410,365"/>'
s+=f'<rect x="240" y="250" width="100" height="75" fill="{YEL}"/><line x1="290" y1="250" x2="290" y2="325"/>'
s+=monster(545,362,"bang",0.85)
for (x,y,dx,dy) in [(492,352,-14,-8),(494,364,-16,4),(598,352,14,-8),(596,364,16,4)]:
    s+=f'<line x1="{x}" y1="{y}" x2="{x+dx}" y2="{y+dy}" stroke="{RED}" stroke-width="5"/>'
s+='<path d="M480,378 q10,8 20,0 q10,-8 20,0" stroke-width="3.5"/><path d="M575,378 q10,8 20,0 q10,-8 20,0" stroke-width="3.5"/>'
# couch + man
s+=f'<rect x="465" y="460" width="160" height="42" rx="10" fill="{RED}"/><rect x="460" y="430" width="26" height="72" rx="10" fill="{RED}"/><rect x="604" y="430" width="26" height="72" rx="10" fill="{RED}"/>'
s+='<line x1="478" y1="502" x2="478" y2="518"/><line x1="612" y1="502" x2="612" y2="518"/>'
s+=f'<path d="M520,432 C510,445 512,470 522,478 L556,478 C562,468 562,445 552,432 Z" fill="{SHIRT}"/>'
s+='<circle cx="536" cy="408" r="24" fill="#fff"/>'+dot(530,400)+dot(545,399)
s+='<line x1="531" y1="417" x2="543" y2="417" stroke-width="3.5"/>'
s+='<path d="M540,478 L580,478 L583,516"/><path d="M548,446 L566,456 L578,446"/>'
s+=f'<rect x="572" y="432" width="14" height="24" rx="3" fill="{INK}" transform="rotate(15 579 444)"/>'
s+=TAIL; open(OUT+"intro-back-room.svg","w").write(s)

# B. Carry him out (Intro)
s=head(680,480,"#33C3D6")
s+='<line x1="30" y1="430" x2="650" y2="430"/>'
s+=f'<rect x="520" y="170" width="110" height="260" fill="{YEL}"/><rect x="520" y="170" width="110" height="260"/>'
s+='<path d="M520,170 L478,192 L478,420 L520,430 Z" fill="#FFF6E5"/>'+dot(491,305,4)
s+='<circle cx="238" cy="166" r="34" fill="#fff"/>'
s+='<path d="M240,158 l10,4 l-10,4" stroke-width="3.5"/><path d="M270,158 l-9,4 l9,4" stroke-width="3.5"/>'
s+='<path d="M246,184 q5,-5 10,0 q5,5 10,0" stroke-width="3.5"/>'
s+=f'<path d="M222,204 C206,230 206,290 220,318 L258,318 C268,290 266,230 252,204 Z" fill="{SHIRT}"/>'
s+='<path d="M230,318 L208,426"/><path d="M248,318 L282,426"/>'
s+='<path d="M222,228 L204,272 L196,306"/>'
s+='<path d="M252,228 L320,236 L376,226"/>'
s+='<path d="M372,220 q9,-5 13,4 q-4,9 -13,4" fill="#fff" stroke-width="4"/>'
s+=monster(384,298,"dangle",1.05,stink=False)
for dx in (420,438):
    s+=f'<path d="M{dx},270 c7,-9 -7,-15 0,-24 c7,-9 -7,-15 0,-24" stroke="#4E7A12" stroke-width="4"/>'
s+=TAIL; open(OUT+"intro-carry-him-out.svg","w").write(s)

# C. The button
s=head(680,440,"#1B2459")
s+=moon(590,70,18)+stars([(80,60),(160,110),(470,50),(640,150),(300,40)])
s+='<line x1="30" y1="400" x2="650" y2="400" stroke="#fff"/>'
s+='<rect x="170" y="240" width="250" height="160" fill="#FFF6E5"/><line x1="170" y1="312" x2="420" y2="312"/>'+dot(295,276,5)
s+=clock(186,200)
for (x1,y1,x2,y2) in [(345,170,345,148),(300,186,286,172),(390,186,404,172),(286,220,266,220),(404,220,424,220)]:
    s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="6"/>'
s+='<rect x="305" y="222" width="80" height="18" fill="#D9D9D9"/><ellipse cx="345" cy="222" rx="40" ry="9" fill="#D9D9D9"/>'
s+=f'<path d="M315,222 C315,188 375,188 375,222 Z" fill="{RED}"/><path d="M328,206 q7,-8 16,-8" stroke="#fff" stroke-width="4"/>'
s+=f'<ellipse cx="490" cy="262" rx="46" ry="20" fill="{GLOW}" stroke="none"/>'
s+='<rect x="445" y="272" width="210" height="62" rx="10" fill="#FFF6E5"/><line x1="462" y1="334" x2="462" y2="398" stroke="#fff"/><line x1="638" y1="334" x2="638" y2="398" stroke="#fff"/>'
s+=f'<rect x="472" y="252" width="36" height="20" rx="4" fill="{INK}" transform="rotate(-8 490 262)"/>'
s+=TAIL; open(OUT+"button-on-the-nightstand.svg","w").write(s)

# D. Shoes two sizes too small (The Easy Method)
s=head(680,460,"#7B4FD6")
s+=moon(590,70,18)+stars([(80,60),(150,120),(470,50),(640,170)])
s+='<line x1="30" y1="410" x2="650" y2="410"/>'
s+='<rect x="100" y="300" width="230" height="50" rx="10" fill="#FFF6E5"/><line x1="115" y1="350" x2="115" y2="408"/><line x1="315" y1="350" x2="315" y2="408"/>'
s+=f'<path d="M232,198 C214,224 214,280 228,304 L270,304 C282,280 280,224 262,198 Z" fill="{SHIRT}"/>'
s+='<circle cx="247" cy="160" r="34" fill="#fff"/>'
s+='<path d="M232,156 q6,-6 12,0" stroke-width="3.5"/><path d="M254,156 q6,-6 12,0" stroke-width="3.5"/>'
s+='<ellipse cx="252" cy="178" rx="7" ry="8" fill="#fff" stroke-width="3.5"/>'
# leg down, bare foot on floor
s+='<path d="M258,304 L338,308 L342,396"/>'
s+='<ellipse cx="356" cy="402" rx="22" ry="9" fill="#FFE3C7"/>'
# leg raised, foot up
s+='<path d="M262,300 L360,282 L420,242"/>'
s+='<ellipse cx="438" cy="232" rx="24" ry="11" fill="#FFE3C7" transform="rotate(-30 438 232)"/>'
# arms reaching to shoe
s+='<path d="M244,222 L330,250 L470,214"/><path d="M256,226 L344,236 L470,214"/>'
# tiny shoe in hand
s+=f'<path d="M462,200 L496,198 C506,198 508,214 498,214 L462,216 Z" fill="{RED}"/>'
# relief sparkles
for (x1,y1,x2,y2) in [(430,196,424,180),(458,250,472,262),(410,262,398,276),(380,388,370,374),(384,414,398,420)]:
    s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="5"/>'
# other tiny shoe on floor
s+=f'<path d="M420,404 L448,402 C456,402 458,412 450,412 L420,413 Z" fill="{RED}"/>'
s+=TAIL; open(OUT+"easy-method-tight-shoes.svg","w").write(s)

# ---- Second batch (chapters after The Easy Method) ----
def man(x,y,face="flat",shirt=SHIRT):
    """Head centered at (x,y); returns head + torso. Torso runs to y+150; hips at (x-4,y+150)/(x+14,y+150)."""
    o=f'<path d="M{x-16},{y+38} C{x-32},{y+64} {x-32},{y+124} {x-18},{y+152} L{x+20},{y+152} C{x+30},{y+124} {x+28},{y+64} {x+14},{y+38} Z" fill="{shirt}"/>'
    o+=f'<circle cx="{x}" cy="{y}" r="34" fill="#fff"/>'
    if face=="flat":
        o+=dot(x-6,y-6)+dot(x+10,y-6)+f'<line x1="{x-4}" y1="{y+14}" x2="{x+10}" y2="{y+14}" stroke-width="3.5"/>'
    elif face=="happy":
        o+=f'<path d="M{x-12},{y-6} q5,-6 10,0" stroke-width="3.5"/><path d="M{x+6},{y-6} q5,-6 10,0" stroke-width="3.5"/><path d="M{x-6},{y+10} q8,9 16,0" stroke-width="3.5"/>'
    elif face=="squeeze":
        o+=f'<path d="M{x-12},{y-10} l9,4 l-9,4" stroke-width="3.5"/><path d="M{x+18},{y-10} l-9,4 l9,4" stroke-width="3.5"/><path d="M{x-6},{y+14} l4,-3 l4,3 l4,-3 l4,3" stroke-width="3"/>'
    elif face=="blank":
        o+=dot(x-4,y-8)+dot(x+12,y-8)+f'<path d="M{x},{y+12} q5,2 10,0" stroke-width="3.5"/>'
    return o

def batch2(OUT):
    # E. The punt (The Empty House)
    s=head(680,440,"#2FB36A")
    for x in (120,260,400,540):
        s+=f'<line x1="{x}" y1="20" x2="{x}" y2="420" stroke="#fff" stroke-width="4" opacity="0.55"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+=man(170,170,"happy")
    s+='<path d="M166,322 L150,408"/><path d="M184,320 L240,300 L262,268"/>'
    s+='<path d="M156,215 L110,250"/><path d="M184,215 L232,236"/>'
    s+=f'<path d="M270,262 Q380,120 486,110" stroke="#fff" stroke-width="4" stroke-dasharray="4 14"/>'
    s+=f'<g transform="rotate(25 520 120)">{monster(520,150,"dangle",0.95,stink=False)}</g>'
    for (x1,y1,x2,y2) in [(470,70,450,60),(468,100,446,98),(476,130,456,138)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"empty-house-punt.svg","w").write(s)

    # F. Carrying his dinner up (The Empty House)
    s=head(680,460,"#FF8C42")
    s+='<line x1="30" y1="420" x2="650" y2="420"/>'
    steps="M90,420"
    x,y=90,420
    for i in range(8):
        x+=0; y-=34; steps+=f" L{x},{y}"; x+=46; steps+=f" L{x},{y}"
    s+=f'<path d="{steps} L{x},420 Z" fill="#FFF6E5"/>'
    # door at top with the monster
    s+=f'<rect x="470" y="40" width="110" height="108" fill="#5A3E9B"/><rect x="470" y="40" width="110" height="108"/>'
    s+=monster(522,146,"bang",0.7)
    # man on the stairs with a plate
    s+=man(300,150,"flat")
    s+='<path d="M296,302 L280,352 L276,386"/><path d="M314,302 L346,318 L350,352"/>'
    s+='<path d="M290,196 L338,212 L370,196"/><path d="M308,200 L346,206 L370,196"/>'
    s+='<ellipse cx="392" cy="192" rx="38" ry="10" fill="#fff"/>'
    s+=f'<path d="M370,188 q22,-24 44,0 Z" fill="{RED}"/>'
    for dx in (378,394,410):
        s+=f'<path d="M{dx},166 c-5,-6 5,-10 0,-16" stroke="#fff" stroke-width="3"/>'
    s+=TAIL; open(OUT+"empty-house-dinner-upstairs.svg","w").write(s)

    # G. The path across the lawn (The Flesh)
    s=head(680,420,"#7FD3FF")
    s+='<path d="M0,170 L680,150 L680,392 Q680,420 652,420 L28,420 Q0,420 0,392 Z" fill="#43B85C" stroke="none"/>'
    s+='<path d="M0,170 L680,150"/>'
    s+='<path d="M60,410 C200,360 300,300 420,230 C480,196 560,172 640,160" stroke="#9C6B3C" stroke-width="34" opacity="0.95"/>'
    s+='<path d="M60,410 C200,360 300,300 420,230 C480,196 560,172 640,160" stroke="#C8925A" stroke-width="22"/>'
    s+='<rect x="540" y="70" width="90" height="84" fill="#FFF6E5"/><path d="M528,74 L585,32 L642,74 Z" fill="#FF5A5F"/><rect x="574" y="112" width="20" height="42" fill="#5A3E9B"/>'
    for (x,y) in [(110,300),(150,260),(500,300),(560,350),(260,390),(620,260)]:
        s+=f'<path d="M{x},{y} l4,-12 M{x+8},{y} l0,-14 M{x+16},{y} l-4,-12" stroke="#1E7A36" stroke-width="3.5"/>'
    s+=man(300,198,"flat")
    s+='<path d="M296,350 L280,376"/><path d="M314,350 L336,372"/><path d="M284,236 L262,286"/><path d="M314,236 L340,284"/>'
    s=s.replace(man(300,198,"flat"), f'<g transform="translate(300,300) scale(0.5) translate(-300,-300)">{man(300,198,"flat")}<path d="M296,350 L270,430"/><path d="M314,350 L350,428"/><path d="M286,236 L250,300"/><path d="M314,236 L350,296"/></g>')
    s=s.replace('<path d="M296,350 L280,376"/><path d="M314,350 L336,372"/><path d="M284,236 L262,286"/><path d="M314,236 L340,284"/>','')
    s+=TAIL; open(OUT+"flesh-path-across-the-lawn.svg","w").write(s)

    # H. Grandfather's watch as a hammer (The Flesh)
    s=head(680,440,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="470" y="60" width="60" height="350" fill="#C8925A"/><line x1="485" y1="80" x2="485" y2="390" stroke-width="2.5"/><line x1="512" y1="120" x2="512" y2="370" stroke-width="2.5"/>'
    s+='<line x1="430" y1="232" x2="470" y2="232" stroke-width="6"/><line x1="430" y1="222" x2="430" y2="242" stroke-width="6"/>'
    s+=man(220,170,"blank")
    s+='<path d="M216,322 L196,408"/><path d="M234,322 L262,408"/>'
    s+='<path d="M206,214 L186,262 L180,300"/><path d="M234,214 L300,236 L352,222"/>'
    # watch with chain in hand
    s+='<path d="M352,222 L380,226" stroke-width="3" stroke-dasharray="2 5"/>'
    s+=f'<circle cx="404" cy="230" r="24" fill="#F4C542"/><circle cx="404" cy="230" r="17" fill="#fff" stroke-width="3"/>'
    s+='<line x1="404" y1="230" x2="404" y2="218" stroke-width="3"/><line x1="404" y1="230" x2="413" y2="234" stroke-width="3"/>'
    s+='<path d="M396,216 L404,226 L398,238 L408,246" stroke="#141414" stroke-width="2"/>'
    for (x1,y1,x2,y2) in [(432,196,444,180),(440,262,454,276),(420,190,420,172)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="5"/>'
    s+='<path d="M370,170 q16,-22 36,-14" stroke-width="3"/><path d="M402,152 l6,4 l-7,3" stroke-width="3"/>'
    s+=TAIL; open(OUT+"flesh-watch-as-a-hammer.svg","w").write(s)

    # I. The car alarm (The Little Monster)
    s=head(680,420,"#FF5A5F")
    s+='<line x1="30" y1="380" x2="650" y2="380"/>'
    s+=f'<path d="M330,330 L330,290 Q332,270 356,266 L400,232 Q410,224 430,224 L520,224 Q540,224 552,236 L586,266 Q620,270 624,292 L624,330 Z" fill="#2F6BFF"/>'
    s+='<path d="M410,262 L432,238 L470,238 L470,262 Z" fill="#BFE3FF"/><path d="M486,262 L486,238 L530,238 L556,262 Z" fill="#BFE3FF"/>'
    s+='<circle cx="380" cy="332" r="26" fill="#333"/><circle cx="380" cy="332" r="10" fill="#ddd"/><circle cx="572" cy="332" r="26" fill="#333"/><circle cx="572" cy="332" r="10" fill="#ddd"/>'
    s+=f'<circle cx="610" cy="284" r="8" fill="{YEL}"/><circle cx="342" cy="284" r="8" fill="{YEL}"/>'
    for r in (0,1,2):
        s+=f'<path d="M{470-r*0},{196-r*22} q20,-12 40,0" stroke="#fff" stroke-width="5"/>'
    s+=f'<path d="M640,250 q12,30 0,60" stroke="#fff" stroke-width="5"/><path d="M314,250 q-12,30 0,60" stroke="#fff" stroke-width="5"/>'
    s+=man(170,160,"squeeze")
    s+='<path d="M166,312 L150,378"/><path d="M184,312 L206,378"/>'
    s+='<path d="M152,206 L136,170 L146,140"/><path d="M188,206 L206,170 L196,140"/>'
    s+=TAIL; open(OUT+"little-monster-car-alarm.svg","w").write(s)

def batch3(OUT):
    # J. The dragon in his head (Introduction, after "It is the whole dragon")
    s=head(720,520,"#FFB13B")
    s+='<line x1="30" y1="480" x2="690" y2="480"/>'
    s+=('<path d="M260,250 C206,250 196,190 242,176 C232,120 296,96 326,124 C346,70 426,64 452,110 '
        'C486,60 576,76 578,130 C646,128 670,200 624,226 C656,270 596,310 554,290 C526,330 446,330 426,296 '
        'C386,322 306,316 298,280 C274,290 246,276 260,250 Z" fill="#fff"/>')
    s+='<circle cx="236" cy="296" r="14" fill="#fff"/><circle cx="216" cy="328" r="9" fill="#fff"/>'
    D="#7B4FD6"
    s+=f'<path d="M332,250 C300,246 280,236 266,216 L254,228 L258,204 L280,212 C292,226 310,234 336,236" fill="{D}"/>'
    s+=f'<path d="M392,214 L344,118 L374,140 L392,104 L416,140 L438,120 L448,210 Z" fill="#5A3E9B"/>'
    s+=f'<ellipse cx="400" cy="246" rx="72" ry="38" fill="{D}"/>'
    s+=f'<path d="M444,228 C468,204 488,176 512,156 L540,176 C514,196 494,226 468,256 Z" fill="{D}"/>'
    s+=f'<path d="M508,150 C520,132 560,128 578,142 L594,152 L572,158 L594,168 L570,176 C552,184 522,180 508,168 Z" fill="{D}"/>'
    s+='<path d="M576,152 l-6,8 l-4,-8 M584,158 l-4,8 l-5,-7" stroke="#fff" stroke-width="2.5"/>'
    s+=f'<path d="M520,136 L512,110 L534,130 M540,132 L540,104 L556,130" fill="#5A3E9B"/>'
    s+=dot(548,146,4.5)+'<path d="M536,136 l20,4" stroke-width="4"/>'
    s+=f'<path d="M598,160 C614,146 626,150 640,140 C632,156 640,164 628,176 C620,170 608,172 598,166 Z" fill="{RED}" stroke="{RED}"/>'
    s+=f'<path d="M604,160 C614,154 620,156 628,152 C624,160 626,164 620,170 Z" fill="{YEL}" stroke="none"/>'
    s+='<path d="M360,280 l-4,22 l-8,2 M392,284 l0,22 l-8,2 M430,282 l4,22 l-6,2 M456,274 l8,20 l-6,4" stroke-width="5"/>'
    # the man, sword up, sweating
    s+=man(170,320,"blank")
    s+='<path d="M166,472 L150,478"/>'
    s+='<path d="M166,472 L156,478"/>'
    s=s.replace('<path d="M166,472 L150,478"/><path d="M166,472 L156,478"/>','<path d="M166,472 L150,478"/><path d="M184,472 L200,478"/>')
    s+='<path d="M156,366 L132,330"/><path d="M184,366 L214,348 L232,330"/>'
    s+='<line x1="232" y1="330" x2="268" y2="250" stroke="#B9C2CC" stroke-width="8"/><line x1="222" y1="324" x2="244" y2="336" stroke-width="6"/>'
    s+='<path d="M204,296 q6,10 0,14 q-6,-4 0,-14 Z" fill="#7FD3FF" stroke-width="2.5"/>'
    # the real thing, at his feet
    s+=monster(300,478,"bang",0.75,stink=True)
    s+=TAIL; open(OUT+"intro-the-dragon-in-his-head.svg","w").write(s)

    # K. Press it and he was never there (The Button)
    s=head(720,480,"#1B2459")
    s+=moon(640,70,18)+stars([(80,60),(170,110),(500,50),(690,160),(330,40)])
    s+='<line x1="30" y1="440" x2="690" y2="440" stroke="#fff"/>'
    s+='<rect x="90" y="290" width="230" height="150" fill="#FFF6E5"/><line x1="90" y1="358" x2="320" y2="358"/>'+dot(205,324,5)
    s+=clock(104,250)
    s+='<rect x="210" y="272" width="80" height="18" fill="#D9D9D9"/><ellipse cx="250" cy="272" rx="40" ry="9" fill="#D9D9D9"/>'
    s+=f'<path d="M220,272 C220,250 280,250 280,272 Z" fill="{RED}"/>'
    # finger pressing
    s+='<path d="M250,252 L250,200 Q250,180 270,176 L330,166" fill="none"/>'
    s+='<ellipse cx="250" cy="250" rx="9" ry="6" fill="#fff"/>'
    for (x1,y1,x2,y2) in [(206,250,190,236),(294,250,310,236),(250,226,250,226)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="6"/>'
    # the back room upstairs: empty, a puff where he was
    s+='<rect x="400" y="120" width="260" height="190" fill="#FFF6E5"/><line x1="400" y1="310" x2="660" y2="310" stroke-width="7"/>'
    s+=('<path d="M480,290 C460,290 456,266 474,260 C470,236 500,226 512,240 C520,218 556,218 562,240 '
        'C580,230 604,246 594,266 C612,272 606,294 586,292 Z" fill="#fff" stroke-dasharray="10 8"/>')
    for (x1,y1,x2,y2) in [(470,220,458,204),(540,206,540,186),(610,222,624,206),(450,276,432,280),(620,282,640,284)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="6"/>'
    s+=TAIL; open(OUT+"button-press-it.svg","w").write(s)

def legs(x,y,spread=18):
    return f'<path d="M{x-4},{y} L{x-spread},{y+86}"/><path d="M{x+14},{y} L{x+14+spread},{y+86}"/>'

def batch4(OUT):
    W,H=680,440
    # 1. The cream and the rash (What Am I Giving Up?)
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(300,150,"squeeze")+legs(300,302)
    s+=f'<path d="M286,196 L250,250 L262,270"/><path d="M316,196 L360,236 L330,262"/>'
    for (x,y) in [(250,232),(258,250),(266,214),(354,230),(340,246),(276,208),(300,226),(286,262),(318,280),(296,300)]:
        s+=f'<circle cx="{x}" cy="{y}" r="5" fill="{RED}" stroke="none"/>'
    s+=f'<rect x="318" y="248" width="30" height="16" rx="4" fill="#fff" transform="rotate(-30 333 256)"/><rect x="314" y="262" width="8" height="10" fill="{SHIRT}" transform="rotate(-30 318 267)"/>'
    for i,(x,y,r) in enumerate([(470,330,-10),(520,350,15),(560,320,-25),(500,390,5),(590,380,30),(440,385,-20)]):
        s+=f'<g transform="rotate({r} {x} {y})"><rect x="{x-22}" y="{y-9}" width="44" height="18" rx="4" fill="#fff"/><rect x="{x+22}" y="{y-5}" width="9" height="10" fill="{SHIRT}"/></g>'
    s+=f'<path d="M352,130 q6,10 0,14 q-6,-4 0,-14 Z" fill="#7FD3FF" stroke-width="2.5"/>'
    s+=TAIL; open(OUT+"giving-up-cream-and-rash.svg","w").write(s)

    # 2. The dropped coat (Getting Your Time Back)
    s=head(W,H,"#9AA9C2")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="120" y="300" width="440" height="50" rx="10" fill="#FFF6E5"/><line x1="140" y1="350" x2="140" y2="408"/><line x1="540" y1="350" x2="540" y2="408"/>'
    s+=f'<path d="M210,300 C230,278 300,282 360,290 C400,286 450,288 480,296 L470,302 L216,304 Z" fill="{SHIRT}"/>'
    s+='<ellipse cx="180" cy="290" rx="34" ry="14" fill="#fff"/>'
    s+='<path d="M166,286 l10,0 M184,286 l10,0" stroke-width="3"/><path d="M172,296 q6,2 12,0" stroke-width="3"/>'
    s+='<path d="M480,298 L560,300 L590,330 M470,300 L540,306 L560,336"/><path d="M300,300 L280,344 M330,300 L340,346"/>'
    for (x,y) in [(240,250),(270,236),(300,250)]:
        s+=f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="0">.</text>'
    s+='<path d="M230,250 q10,-10 20,0 M262,232 q10,-10 20,0" stroke="#fff" stroke-width="3"/>'
    s+=TAIL; open(OUT+"time-the-dropped-coat.svg","w").write(s)

    # 3. The bank account somebody dips into (What It's Doing to You)
    s=head(W,H,"#5FD08A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<ellipse cx="360" cy="300" rx="120" ry="84" fill="#FF8FB1"/><ellipse cx="478" cy="292" rx="22" ry="26" fill="#FF8FB1"/>'
    s+=dot(474,286,4)+dot(486,286,4)+'<path d="M320,222 L330,198 L350,218" fill="#FF8FB1"/><line x1="330" y1="222" x2="380" y2="222" stroke-width="7"/>'
    s+='<path d="M290,380 L290,408 M420,380 L420,408 M260,370 L256,404 M450,370 L454,404" stroke-width="6"/>'
    s+=dot(410,268,5)+'<path d="M402,252 l14,4" stroke-width="3.5"/>'
    s+=f'<path d="M560,60 C520,90 470,150 372,216"/><path d="M372,216 l-12,-4 l2,14 Z" fill="#fff"/>'
    s+=f'<circle cx="376" cy="200" r="10" fill="{YEL}"/><circle cx="350" cy="170" r="9" fill="{YEL}"/><circle cx="330" cy="140" r="8" fill="{YEL}"/>'
    s+='<path d="M372,216 q-6,-10 6,-12" stroke-width="3"/>'
    s+=TAIL; open(OUT+"costs-the-bank-account.svg","w").write(s)

    # 4. Arm-wrestling yourself (Two Wills)
    s=head(W,H,"#FFB13B")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="250" y="270" width="180" height="20" fill="#C8925A"/><line x1="270" y1="290" x2="270" y2="408"/><line x1="410" y1="290" x2="410" y2="408"/>'
    s+=man(170,170,"squeeze")+legs(170,322)
    s+=man(510,170,"squeeze")+legs(510,322)
    s+='<path d="M186,226 L290,262 L330,220"/><path d="M494,226 L390,262 L350,220"/><circle cx="340" cy="216" r="12" fill="#fff"/>'
    for (x1,y1,x2,y2) in [(320,186,312,170),(360,186,368,170),(340,180,340,162)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="5"/>'
    s+=f'<path d="M206,128 q6,10 0,14 q-6,-4 0,-14 Z" fill="#7FD3FF" stroke-width="2.5"/><path d="M476,128 q6,10 0,14 q-6,-4 0,-14 Z" fill="#7FD3FF" stroke-width="2.5"/>'
    s+=TAIL; open(OUT+"two-wills-arm-wrestling.svg","w").write(s)

    # 5. Two weeks without toast (Every Man in the Trap)
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="330" y="250" width="220" height="20" fill="#C8925A"/><line x1="350" y1="270" x2="350" y2="408"/><line x1="530" y1="270" x2="530" y2="408"/>'
    s+='<ellipse cx="450" cy="246" rx="50" ry="10" fill="#fff"/>'
    s+=f'<path d="M424,240 C420,214 436,206 450,212 C464,206 480,214 476,240 Z" fill="#E8B66B"/><path d="M432,236 C430,220 440,216 450,220 C460,216 470,220 468,236 Z" fill="#F6D89A" stroke-width="3"/>'
    for dx in (436,452,468):
        s+=f'<path d="M{dx},196 c-5,-6 5,-10 0,-16" stroke="#fff" stroke-width="3"/>'
    s+=man(220,170,"squeeze")+legs(220,322)
    s+='<path d="M206,216 L178,262 L190,300"/><path d="M236,216 L262,262 L248,300"/>'
    s+=f'<path d="M256,128 q6,10 0,14 q-6,-4 0,-14 Z" fill="#fff" stroke-width="2.5"/><path d="M180,124 q6,10 0,14 q-6,-4 0,-14 Z" fill="#fff" stroke-width="2.5"/>'
    s+='<path d="M268,150 L410,224" stroke-dasharray="6 10" stroke-width="3"/>'
    s+=TAIL; open(OUT+"every-man-toast.svg","w").write(s)

    # 6. The buffet (The Collector and the Customer)
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(190,190,"squeeze")+legs(190,342)
    s+='<path d="M176,236 L196,296 L240,300"/><path d="M206,236 L240,280 L300,300"/>'
    for i in range(7):
        y=296-i*24; dx=(i%2)*8-4+70
        s+=f'<ellipse cx="{200+dx}" cy="{y}" rx="44" ry="9" fill="#fff"/><path d="M{176+dx},{y-4} q24,-20 48,0" fill="{[RED,LIME,"#E8B66B",SHIRT,"#FF8C42",LIME,RED][i]}"/>'
    s+=man(480,190,"happy",shirt="#5A3E9B")+legs(480,342)
    s+='<path d="M466,236 L450,280 L486,292"/><path d="M496,236 L520,290"/>'
    s+=f'<ellipse cx="490" cy="290" rx="34" ry="8" fill="#fff"/><path d="M474,287 q16,-14 32,0" fill="{LIME}"/>'
    s+=TAIL; open(OUT+"collector-the-buffet.svg","w").write(s)

    # 7. Would you want to be the car? (The Test Drive)
    s=head(W,H,"#7B4FD6")
    s+='<line x1="30" y1="380" x2="650" y2="380" stroke="#fff"/>'
    s+=f'<path d="M150,330 L150,290 Q152,270 176,266 L220,232 Q230,224 250,224 L340,224 Q360,224 372,236 L406,266 Q440,270 444,292 L444,330 Z" fill="{RED}"/>'
    s+='<path d="M232,262 L254,238 L290,238 L290,262 Z" fill="#fff"/><path d="M306,262 L306,238 L350,238 L376,262 Z" fill="#fff"/>'
    s+=dot(272,252,5)+dot(330,252,5)+'<path d="M262,240 l16,6 M340,240 l-16,6" stroke-width="3"/>'
    s+='<path d="M286,300 q14,-10 28,0" stroke-width="4"/>'
    s+=f'<path d="M262,262 q-4,14 2,20" stroke="#7FD3FF" stroke-width="4"/>'
    s+='<circle cx="200" cy="332" r="26" fill="#333"/><circle cx="200" cy="332" r="10" fill="#ddd"/><circle cx="392" cy="332" r="26" fill="#333"/><circle cx="392" cy="332" r="10" fill="#ddd"/>'
    s+=man(560,170,"flat")+'<path d="M556,322 L540,378"/><path d="M574,322 L596,378"/>'
    s+='<path d="M546,216 L510,250 L470,254"/><path d="M574,216 L600,260"/>'
    s+=f'<circle cx="458" cy="256" r="9" fill="{YEL}"/><path d="M450,256 L430,256 M436,256 l0,6 M442,256 l0,6" stroke-width="4"/>'
    s+=TAIL; open(OUT+"test-drive-the-car.svg","w").write(s)

    # 8. The diving board (Should I Avoid Temptation?)
    s=head(W,H,"#7FD3FF")
    s+=f'<path d="M0,300 L680,300 L680,412 Q680,440 652,440 L28,440 Q0,440 0,412 Z" fill="#2F9BFF" stroke="none"/>'
    s+='<path d="M0,300 L680,300" stroke="#fff"/>'
    s+='<path d="M60,330 q20,-10 40,0 M300,350 q20,-10 40,0 M520,330 q20,-10 40,0" stroke="#fff" stroke-width="4"/>'
    s+='<rect x="40" y="240" width="60" height="60" fill="#ddd"/><rect x="60" y="270" width="220" height="14" fill="#fff"/>'
    s+=man(240,110,"squeeze")
    s+='<path d="M236,262 L228,268 L236,270 M254,262 L262,268 L254,270"/>'
    s+='<path d="M226,156 L196,190 L206,214"/><path d="M254,156 L284,190 L276,214"/>'
    for (x1,y1,x2,y2) in [(216,262,206,256),(270,262,280,256),(200,232,190,226),(286,232,296,226)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="3"/>'
    s+=f'<path d="M276,70 q6,10 0,14 q-6,-4 0,-14 Z" fill="#fff" stroke-width="2.5"/><path d="M200,66 q6,10 0,14 q-6,-4 0,-14 Z" fill="#fff" stroke-width="2.5"/>'
    s+=TAIL; open(OUT+"temptation-diving-board.svg","w").write(s)

    # 9. The bird out of the broken snare (The Moment You Know)
    s=head(W,H,"#7FD3FF")
    s+='<path d="M0,360 L680,360 L680,412 Q680,440 652,440 L28,440 Q0,440 0,412 Z" fill="#43B85C" stroke="none"/><path d="M0,360 L680,360"/>'
    s+='<circle cx="560" cy="90" r="40" fill="#FFD23F" stroke="none"/>'
    s+='<path d="M150,360 L190,330 L230,360 M170,346 L210,346 M180,330 L176,360" stroke="#9C6B3C" stroke-width="5"/><path d="M230,360 L270,344 M120,360 L150,348" stroke="#9C6B3C" stroke-width="5"/>'
    s+='<path d="M196,326 l10,-10 M206,330 l14,-4" stroke="#9C6B3C" stroke-width="4"/>'
    s+=f'<path d="M392,186 L360,176 L366,196 Z" fill="{RED}"/>'
    s+=f'<ellipse cx="420" cy="180" rx="40" ry="24" fill="{RED}"/>'
    s+=f'<circle cx="462" cy="160" r="18" fill="{RED}"/>'+dot(466,156,3.5)
    s+=f'<path d="M478,158 l16,4 l-15,6 Z" fill="{YEL}"/>'
    s+=f'<path d="M408,174 C400,130 430,110 452,118 C440,140 436,160 432,176 Z" fill="#FF8FB1"/>'
    s+='<path d="M380,176 l-30,10 M376,190 l-34,4 M380,162 l-28,0" stroke="#fff" stroke-width="4"/>'
    s+='<path d="M210,320 Q300,250 390,180" stroke="#fff" stroke-width="3" stroke-dasharray="4 12"/>'
    s+=TAIL; open(OUT+"moment-the-broken-snare.svg","w").write(s)

    # 10. Let it ring (Let It Ring)
    s=head(W,H,"#FF8C42")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<path d="M150,410 L150,250 Q150,200 200,200 L300,200 Q350,200 350,250 L350,410" fill="#5A3E9B"/><rect x="130" y="290" width="240" height="70" rx="20" fill="#7B4FD6"/>'
    s+=man(250,190,"happy")
    s+='<path d="M246,342 L330,350 L340,408 M264,342 L340,340 L360,404"/>'
    s+='<path d="M236,236 L206,290 L240,300"/><path d="M266,236 L300,280 L290,300"/>'
    s+=f'<rect x="200" y="290" width="70" height="20" rx="4" fill="{SHIRT}"/>'.replace(SHIRT,"#FFF6E5")
    s+='<rect x="470" y="300" width="100" height="110" fill="#FFF6E5"/>'
    s+=f'<path d="M480,300 L486,270 Q520,256 554,270 L560,300 Z" fill="{INK}"/><path d="M482,268 Q520,240 558,268" stroke-width="10" stroke="{INK}"/>'
    for (d,r) in [(0,40),(0,60)]:
        s+=f'<path d="M{520-r},{250-r*0.4} q{r},-{r*0.7} {2*r},0" stroke="#fff" stroke-width="5"/>'
    s+='<path d="M456,240 l-12,-8 M584,240 l12,-8" stroke="#fff" stroke-width="5"/>'
    s+=TAIL; open(OUT+"let-it-ring-armchair.svg","w").write(s)

    # 11. The men still on the ship (The Men Still on the Ship)
    s=head(W,H,"#7FD3FF")
    s+='<path d="M0,250 L680,250 L680,330 L0,330 Z" fill="#2F9BFF" stroke="none"/>'
    s+='<path d="M0,330 L680,330 L680,412 Q680,440 652,440 L28,440 Q0,440 0,412 Z" fill="#F6D89A" stroke="none"/><path d="M0,330 Q340,318 680,330"/>'
    s+=f'<path d="M110,262 L430,262 L400,290 L140,290 Z" fill="#9C6B3C" transform="rotate(-6 270 276)"/>'
    s+='<path d="M90,272 q40,-12 80,0 q40,12 80,0 q40,-12 80,0 q40,12 80,0 q40,-12 80,0" stroke="#fff" stroke-width="5"/>'
    s+=f'<line x1="260" y1="262" x2="250" y2="150" stroke-width="6"/><path d="M252,160 L330,200 L256,236 Z" fill="#fff"/>'
    for x in (170,210,320,360):
        s+=f'<circle cx="{x}" cy="244" r="8" fill="#fff"/><line x1="{x}" y1="252" x2="{x}" y2="262" stroke-width="4"/>'
    s+=man(540,250,"flat")+'<path d="M536,402 L520,430"/><path d="M554,402 L572,430"/>'
    s+='<path d="M526,296 L504,336"/><path d="M554,296 L590,250 L600,226"/>'
    s+=TAIL; open(OUT+"ship-men-still-aboard.svg","w").write(s)

# ---- Fifth batch (later chapters). Run with:  python3 tools/draw_illustrations.py images/illustrations/ ----
def sofa(W=None):
    o=f'<rect x="120" y="226" width="440" height="80" rx="24" fill="#5A3E9B"/>'
    return o
def batch5(OUT):
    W,H=680,440
    HAIR="#9C6B3C"; SKIN="#FFE3C7"
    def phone(x,y,up):
        if up:
            return f'<rect x="{x}" y="{y}" width="26" height="46" rx="5" fill="{INK}"/><rect x="{x+4}" y="{y+5}" width="18" height="36" rx="2" fill="{GLOW}" stroke="none"/>'
        return f'<rect x="{x}" y="{y}" width="26" height="46" rx="5" fill="#3b3b3b"/><circle cx="{x+8}" cy="{y+8}" r="3" fill="{INK}" stroke-width="2"/>'
    def couch_scene(bg,up):
        s=head(W,H,bg)
        s+='<line x1="30" y1="410" x2="650" y2="410"/>'
        s+='<rect x="130" y="210" width="420" height="110" rx="30" fill="#5A3E9B"/>'
        s+=man(250,150,"happy" if up else "flat")
        # wife: hair behind head, yellow top
        s+=f'<path d="M{430-38},150 C{430-40},100 {430+40},100 {430+36},150 L{430+36},180 L{430-38},180 Z" fill="{HAIR}"/>'
        s+=man(430,150,"flat",YEL)
        s+=f'<path d="M{430-36},138 C{430-30},108 {430+30},108 {430+34},140 C{430+10},126 {430-16},128 {430-36},138 Z" fill="{HAIR}"/>'
        s+='<rect x="130" y="296" width="420" height="80" rx="22" fill="#7B4FD6"/>'
        s+='<rect x="100" y="250" width="44" height="126" rx="18" fill="#5A3E9B"/><rect x="536" y="250" width="44" height="126" rx="18" fill="#5A3E9B"/>'
        s+=phone(325,282,up).replace('y="282"','y="282"')
        s+='<path d="M238,356 L226,408"/><path d="M262,356 L282,408"/><path d="M418,356 L408,408"/><path d="M442,356 L460,408"/>'
        if up:
            s+='<path d="M406,206 L362,262 L346,284"/>'  # her hand resting, relaxed, not reaching
        else:
            s+='<path d="M406,206 L366,252 L350,280"/>'
            for (x1,y1,x2,y2) in [(258,206,244,190),(276,218,278,194),(292,236,312,222)]:
                s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="6"/>'
        return s+TAIL
    # 1. The Locked Door: phone face down, his chest jumps
    open(OUT+"locked-door-phone-face-down.svg","w").write(couch_scene("#FF8C42",False))
    # 2. Now: the same couch, phone face up, he hasn't given it a thought
    open(OUT+"now-phone-face-up.svg","w").write(couch_scene("#33C3D6",True))

    # 3. Beware of Cutting Down: a smaller meal is still a meal
    s=head(W,H,"#2EC4B6")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="60" y="330" width="560" height="22" rx="8" fill="#9C6B3C"/><line x1="110" y1="352" x2="110" y2="408"/><line x1="570" y1="352" x2="570" y2="408"/>'
    s+=monster(340,330,"dangle",1.5,stink=False)
    s+='<ellipse cx="340" cy="332" rx="190" ry="34" fill="#fff"/><ellipse cx="340" cy="332" rx="140" ry="22" fill="#FFF6E5" stroke-width="3.5"/>'
    s+=f'<ellipse cx="344" cy="330" rx="9" ry="6" fill="#D9A55B" stroke-width="3.5"/>'
    s+=TAIL; open(OUT+"cutting-down-one-crumb.svg","w").write(s)

    # 4. The First Weeks: the old bell rings and he lets it
    s=head(W,H,"#3A2A7A")
    s+=moon(600,70,18)+stars([(70,60),(160,110),(430,50),(650,170),(300,40)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+='<rect x="60" y="320" width="380" height="60" rx="10" fill="#FFF6E5"/><line x1="80" y1="380" x2="80" y2="408"/><line x1="420" y1="380" x2="420" y2="408"/>'
    s+=f'<rect x="76" y="270" width="110" height="54" rx="18" fill="{YEL}"/>'
    s+='<circle cx="130" cy="268" r="34" fill="#fff"/>'+dot(122,262)+dot(140,262)+'<line x1="122" y1="282" x2="138" y2="282" stroke-width="3.5"/>'
    s+=f'<path d="M170,300 C170,276 200,276 230,282 L430,282 C440,282 440,334 430,334 L170,334 Z" fill="{SHIRT}"/>'
    s+='<rect x="470" y="330" width="130" height="78" rx="8" fill="#FFF6E5"/><line x1="488" y1="408" x2="488" y2="408"/>'
    s+=f'<path d="M505,330 C505,276 565,276 565,330 Z" fill="{YEL}"/><circle cx="535" cy="272" r="7" fill="{YEL}"/><circle cx="535" cy="338" r="7" fill="{YEL}"/>'
    for (x1,y1,x2,y2) in [(494,290,476,278),(488,312,466,312),(576,290,594,278),(582,312,604,312)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fff" stroke-width="5"/>'
    s+=TAIL; open(OUT+"first-weeks-the-bell.svg","w").write(s)

    # 5. If You Slip: clipped the eleventh, kept running
    s=head(W,H,"#6BCB77")
    s+='<line x1="30" y1="412" x2="650" y2="412"/><line x1="30" y1="428" x2="650" y2="428" stroke="#fff" stroke-width="3"/>'
    def hurdle(x): return f'<path d="M{x},412 L{x},340 M{x+70},412 L{x+70},340"/><rect x="{x-6}" y="326" width="82" height="16" rx="4" fill="#fff"/>'
    for x in (70,180): s+=hurdle(x)
    s+=f'<rect x="300" y="396" width="84" height="16" rx="4" fill="#fff" transform="rotate(-8 340 404)"/><path d="M384,408 L412,396 M300,404 L286,388"/>'
    s+=man(500,110,"flat")
    s+='<path d="M486,262 L450,330 L468,404"/><path d="M506,262 L560,310 L600,396"/>'
    s+='<path d="M486,170 L462,206 L478,236"/><path d="M510,170 L540,200 L526,232"/>'
    s+='<path d="M440,200 l-26,0 M436,230 l-34,0 M440,260 l-26,0" stroke="#fff" stroke-width="4"/>'
    s+=TAIL; open(OUT+"slip-hurdles-clipped-the-eleventh.svg","w").write(s)

    # 6. Do Not Negotiate: how many times he has to knock
    s=head(W,H,"#00A6A6")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<rect x="400" y="100" width="170" height="310" rx="8" fill="{YEL}"/><rect x="420" y="130" width="130" height="110" rx="6" stroke-width="3.5"/><rect x="420" y="262" width="130" height="120" rx="6" stroke-width="3.5"/>'
    s+='<circle cx="414" cy="270" r="9" fill="#fff"/>'
    s+=man(220,150,"flat")+legs(220,302,20)
    s+='<path d="M206,196 L186,250 L170,290"/><path d="M234,196 L330,210 L392,196"/>'
    s+=f'<circle cx="396" cy="194" r="11" fill="{SKIN}"/>'
    s+='<path d="M418,170 l12,-10 M420,200 l16,0 M418,230 l12,10" stroke="#fff" stroke-width="5"/>'
    for i in range(6):
        x=432+i*18
        s+=f'<line x1="{x}" y1="296" x2="{x}" y2="350" stroke="#fff" stroke-width="3.5"/>'
    s+='<line x1="426" y1="342" x2="534" y2="304" stroke="#fff" stroke-width="3.5"/>'
    s+=TAIL; open(OUT+"negotiate-knocking-on-the-door.svg","w").write(s)

    # 7. Can I Compartmentalize?: he won't stay in his room
    s=head(W,H,"#FF9F1C")
    s+='<rect x="20" y="110" width="640" height="280" fill="#FFF6E5" stroke="none"/><line x1="20" y1="390" x2="660" y2="390"/><line x1="20" y1="110" x2="660" y2="110"/>'
    for x in (350,490):
        s+=f'<rect x="{x}" y="180" width="90" height="210" rx="4" fill="#9C6B3C"/><circle cx="{x+72}" cy="290" r="5" fill="{YEL}"/>'
    s+=f'<rect x="60" y="180" width="110" height="210" rx="4" fill="{INK}"/><path d="M60,180 L22,196 L22,392 L60,390 Z" fill="#9C6B3C"/><circle cx="34" cy="290" r="4" fill="{YEL}"/>'
    for (x,y) in [(196,380),(232,372),(268,380)]:
        s+=f'<ellipse cx="{x}" cy="{y}" rx="11" ry="5" fill="{LIME}"/>'
    s+=monster(310,384,"dangle",1.05,stink=False)
    s+=TAIL; open(OUT+"compartment-down-the-hall.svg","w").write(s)

    # 8. The Man Led by a Woman: the lever sticking out of him
    s=head(W,H,"#FF6B6B")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(330,140,"flat",SHIRT)+'<path d="M322,292 L296,340 L270,406"/><path d="M342,292 L384,330 L420,402"/>'
    s+='<path d="M318,190 L292,224 L306,252"/><path d="M344,190 L370,228 L356,256"/>'
    s+=f'<path d="M306,226 L190,120" stroke-width="12"/><path d="M306,226 L190,120" stroke="{YEL}" stroke-width="5"/><circle cx="186" cy="116" r="14" fill="{RED}"/>'
    s+=f'<path d="M0,20 L90,70 L150,104 L136,126 L70,100 L0,70 Z" fill="#3b3b3b"/><circle cx="168" cy="102" r="16" fill="{SKIN}"/>'
    s+='<path d="M472,200 l36,0 M476,240 l44,0 M472,280 l36,0" stroke="#fff" stroke-width="4"/>'
    s+=TAIL; open(OUT+"led-by-woman-the-lever.svg","w").write(s)

    # 9. The Back Door: fruit juice and cola, same sugar
    s=head(W,H,"#FFE066")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<path d="M140,190 L260,190 L248,408 L152,408 Z" fill="#fff"/><path d="M144,230 L256,230 L248,408 L152,408 Z" fill="#FFA630"/>'
    s+=f'<path d="M410,170 Q410,160 430,160 L500,160 Q520,160 520,170 L520,408 L410,408 Z" fill="{RED}"/><rect x="410" y="250" width="110" height="60" fill="#fff" stroke-width="3.5"/><ellipse cx="465" cy="162" rx="55" ry="9" fill="#D9D9D9"/>'
    for (x,y) in [(170,376),(204,376),(187,344)]+[(60+0,0)][:0]:
        pass
    def cubes(x):
        return "".join(f'<rect x="{cx}" y="{cy}" width="30" height="30" rx="4" fill="#fff" stroke-width="4" transform="rotate({r} {cx+15} {cy+15})"/>' for (cx,cy,r) in [(x,376,-4),(x+34,376,5),(x+17,344,-6)])
    s+=cubes(266)+cubes(536)
    s+=TAIL; open(OUT+"back-door-juice-and-cola.svg","w").write(s)

# ---- Sixth batch (Introduction to chapter 4). ----
def batch6(OUT):
    W,H=680,440
    SKIN="#FFE3C7"; HAIR="#9C6B3C"
    # 1. Can You Be Trusted?: the soldier who shows up drunk
    s=head(W,H,"#5C7AEA")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<rect x="470" y="170" width="120" height="240" fill="#fff"/><path d="M470,170 L530,110 L590,170 Z" fill="{RED}"/>'
    s+=f'<rect x="470" y="250" width="120" height="40" fill="{RED}" stroke="none"/><rect x="470" y="170" width="120" height="240" fill="none"/>'
    s+='<rect x="500" y="300" width="60" height="110" fill="#3b3b3b"/>'
    # drunk soldier, leaning
    s+='<g transform="rotate(-12 260 400)">'
    s+=man(260,150,"blank","#4E7A12")
    s+=f'<path d="M224,138 C224,100 296,100 296,138 Z" fill="#4E7A12"/><rect x="220" y="134" width="80" height="8" rx="3" fill="#4E7A12"/>'
    s+='<path d="M246,302 L222,408"/><path d="M270,302 L306,404"/>'
    s+='<path d="M246,196 L216,240 L234,270"/><path d="M276,196 L318,230 L338,206"/>'
    s+=f'<rect x="330" y="180" width="26" height="46" rx="6" fill="#7A3E12" transform="rotate(25 343 203)"/><rect x="338" y="160" width="10" height="26" rx="3" fill="#7A3E12" transform="rotate(25 343 203)"/>'
    s+='</g>'
    s+=f'<circle cx="190" cy="100" r="7" fill="{YEL}" stroke="none"/><circle cx="330" cy="86" r="7" fill="{YEL}" stroke="none"/><circle cx="262" cy="64" r="7" fill="{YEL}" stroke="none"/>'
    # two worried small soldiers far right-back
    for x in (610,):
        pass
    s+=TAIL; open(OUT+"trusted-soldier-on-duty-drunk.svg","w").write(s)

    # 2. Can You Be Trusted?: a grown man, a Little Monster the size of a house cat
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<path d="M80,410 L80,270 Q80,230 120,230 L220,230 Q260,230 260,270 L260,410 Z" fill="#7B4FD6"/>'
    s+=man(150,190,"squeeze","#6B7A8F")
    s+=f'<path d="M110,290 L100,360 M190,290 L200,360" />'
    s+=f'<path d="M126,236 L108,214 L126,226 M180,236 L198,214 L178,228"/>'
    s+=monster(430,400,"tantrum",1.5,stink=False)
    # cat for size
    s+=f'<ellipse cx="560" cy="380" rx="42" ry="24" fill="#FFA630"/><circle cx="598" cy="356" r="19" fill="#FFA630"/><path d="M586,342 L588,322 L600,338 M606,340 L616,324 L614,346" fill="#FFA630"/>'
    s+=dot(592,354,3)+dot(606,354,3)+'<path d="M522,372 q-30,-30 -8,-52" stroke-width="7" stroke="#FFA630"/><path d="M522,372 q-30,-30 -8,-52" stroke-width="3"/>'
    s+=TAIL; open(OUT+"trusted-cat-sized-monster.svg","w").write(s)

    # 3. The Easy Method: the foot of the mountain
    s=head(W,H,"#9AD0FF")
    s+=f'<path d="M20,410 L330,60 L640,410 Z" fill="#8F7BD6"/><path d="M330,60 L290,110 L320,104 L338,124 L360,100 L388,112 Z" fill="#fff"/>'
    s+='<path d="M150,396 L470,350 L190,306 L440,266 L240,230 L400,196 L300,150" stroke="#F6D89A" stroke-width="7"/>'
    s+='<line x1="30" y1="412" x2="650" y2="412"/>'
    s+=man(110,230,"squeeze")+legs(110,382,16).replace('M','M',1)
    s+=f'<rect x="118" y="256" width="46" height="60" rx="10" fill="{RED}"/>'
    s+='<path d="M96,276 L122,350"/><path d="M122,278 L170,320"/>'
    s+=f'<path d="M84,214 q-12,10 -4,24 q8,-6 4,-24 Z" fill="#4FB3FF" stroke-width="2"/>'
    s+=TAIL; open(OUT+"easy-method-foot-of-the-mountain.svg","w").write(s)

    # 4. The Easy Method: tell a boy he can't have the cookie
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="330" y="150" width="300" height="16" rx="5" fill="#9C6B3C"/><line x1="360" y1="166" x2="360" y2="210"/><line x1="600" y1="166" x2="600" y2="210"/>'
    s+=f'<circle cx="480" cy="86" r="62" fill="#D9A55B"/>'
    for (x,y) in [(450,64),(500,52),(520,96),(468,110),(430,100),(496,128)]:
        s+=f'<circle cx="{x}" cy="{y}" r="8" fill="#5A3E1A"/>'
    s+=man(200,230,"squeeze")
    s+=f'<path d="M184,368 L172,408"/><path d="M206,368 L224,408"/>'
    s+='<path d="M186,270 L240,210 L300,150"/><path d="M210,270 L274,222 L330,166"/>'
    s+=f'<rect x="196" y="300" width="14" height="60" fill="none" stroke="none"/>'
    s+=TAIL; open(OUT+"easy-method-the-cookie.svg","w").write(s)

    # 5. The Easy Method: the bait and what's on the hook
    s=head(W,H,"#1FA2D8")
    s+='<path d="M0,70 Q85,50 170,70 T340,70 T510,70 T680,70 L680,60 L0,60 Z" fill="#fff" stroke="none"/>'
    s+='<line x1="460" y1="0" x2="460" y2="250" stroke="#fff" stroke-width="4"/>'
    s+=f'<path d="M460,250 L460,300 Q460,332 430,332 Q408,332 408,308" stroke-width="7"/><path d="M408,308 L398,290" stroke-width="7"/>'
    s+=f'<path d="M452,262 q18,10 4,22 q-14,12 4,24" stroke="#FF8FA3" stroke-width="12"/><path d="M452,262 q18,10 4,22 q-14,12 4,24" stroke="{INK}" stroke-width="2"/>'
    s+=f'<ellipse cx="200" cy="300" rx="80" ry="46" fill="#FFA630"/><path d="M120,300 L80,262 L80,338 Z" fill="#FFA630"/><path d="M200,256 L220,226 L246,262 Z" fill="#FFA630"/>'
    s+=f'<path d="M262,284 Q290,300 262,320 Z" fill="#fff" stroke-width="4"/>'+dot(244,288,5)
    s+='<path d="M170,270 q-14,30 0,60 M200,262 q-14,38 0,76" stroke-width="3.5"/>'
    s+='<path d="M60,160 q10,-10 20,0 M110,380 q8,-8 16,0" stroke="#fff" stroke-width="4"/>'
    s+=TAIL; open(OUT+"easy-method-bait-and-hook.svg","w").write(s)

    # 6. Who Is Telling You This: the ordinary evening
    s=head(W,H,"#FF8C42")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="90" y="220" width="300" height="100" rx="30" fill="#5A3E9B"/>'
    s+=man(240,150,"blank")
    s+='<rect x="90" y="296" width="300" height="80" rx="22" fill="#7B4FD6"/><rect x="66" y="250" width="40" height="126" rx="16" fill="#5A3E9B"/><rect x="374" y="250" width="40" height="126" rx="16" fill="#5A3E9B"/>'
    s+='<path d="M226,356 L216,408"/><path d="M254,356 L274,408"/>'
    s+='<path d="M230,196 L210,250 L246,262"/><path d="M256,196 L290,240 L262,262"/>'
    s+=f'<rect x="232" y="252" width="42" height="22" rx="8" fill="{INK}"/>'
    s+='<rect x="430" y="330" width="210" height="16" rx="5" fill="#9C6B3C"/><line x1="450" y1="346" x2="450" y2="408"/><line x1="620" y1="346" x2="620" y2="408"/>'
    s+='<path d="M446,262 L458,330 L492,330 L504,262 Z" fill="#FFA630" fill-opacity="0.85"/><rect x="446" y="256" width="58" height="10" rx="4" fill="#fff" fill-opacity="0.8"/>'
    s+='<path d="M520,330 L526,284 L580,284 L586,330 Z" fill="#D9A55B"/><path d="M528,286 l6,-20 l8,14 l6,-18 l8,18 l6,-14 l6,18 l8,-16 l4,18" fill="#FFD23F"/>'
    s+=f'<path d="M594,330 C594,290 640,290 640,330 Z" fill="#E2A24E"/><rect x="594" y="318" width="46" height="12" fill="#6BCB77"/><path d="M594,330 L640,330 L640,336 L594,336 Z" fill="#E2A24E"/>'
    s+=f'<rect x="530" y="230" width="36" height="52" rx="4" fill="#fff"/><circle cx="548" cy="248" r="8" fill="#9C6B3C"/><circle cx="548" cy="266" r="8" fill="#9C6B3C"/>'.replace('<rect x="530" y="230" width="36" height="52" rx="4" fill="#fff"/>','')
    s+=TAIL; open(OUT+"who-the-ordinary-evening.svg","w").write(s)

    # 7. Who Is Telling You This: thirteen ways to be anxious
    s=head(W,H,"#B388EB")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(340,200,"squeeze")+legs(340,352,16)
    s+=f'<path d="M326,246 L296,300 L328,320"/><path d="M352,246 L384,300 L350,320"/>'
    s+=f'<rect x="326" y="296" width="30" height="46" rx="5" fill="{INK}"/><rect x="330" y="301" width="22" height="36" rx="2" fill="{GLOW}" stroke="none"/>'
    s+=f'<path d="M300,174 q-14,10 -6,26 q10,-8 6,-26 Z" fill="#4FB3FF" stroke-width="2"/><path d="M384,170 q14,10 6,26 q-10,-8 -6,-26 Z" fill="#4FB3FF" stroke-width="2"/>'
    import math
    pts=[(90,70),(190,48),(300,40),(410,40),(520,52),(600,90),(60,170),(630,180),(72,270),(618,276),(130,340),(560,350),(240,360)]
    for (x,y) in pts[:13]:
        s+=f'<ellipse cx="{x}" cy="{y}" rx="36" ry="22" fill="#fff"/><path d="M{x-8},{y+18} l{-6 if x>340 else 6},14 l{14 if x>340 else -14},-12" fill="#fff"/>'
        s+=f'<circle cx="{x-12}" cy="{y}" r="3" fill="{INK}" stroke="none"/><circle cx="{x}" cy="{y}" r="3" fill="{INK}" stroke="none"/><circle cx="{x+12}" cy="{y}" r="3" fill="{INK}" stroke="none"/>'
    s+=TAIL; open(OUT+"who-thirteen-ways-to-be-anxious.svg","w").write(s)

    # 8. The Button: he'd break the nightstand
    s=head(W,H,"#1B2459")
    s+=moon(600,70,18)+stars([(80,60),(160,110),(470,50),(640,150),(300,40)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+=man(130,150,"squeeze")+legs(130,302,18)
    s+='<path d="M118,196 L106,250 L90,290"/><path d="M144,196 L240,170 L320,214"/>'
    s+=f'<circle cx="324" cy="218" r="11" fill="{SKIN}"/>'
    s+='<rect x="280" y="290" width="260" height="22" rx="6" fill="#FFF6E5" transform="rotate(4 410 300)"/>'
    s+='<path d="M300,314 L296,408 M520,318 L534,404" stroke-width="7"/><rect x="340" y="320" width="130" height="50" rx="6" fill="#FFF6E5" transform="rotate(2 400 340)"/>'
    s+=f'<path d="M310,290 C310,256 350,256 350,290 Z" fill="{RED}" transform="translate(-4,10)"/>'
    s+=f'<rect x="440" y="206" width="70" height="44" rx="7" fill="{INK}" stroke="#fff" transform="rotate(-18 475 228)"/>'
    s+=f'<path d="M560,230 L540,280 L580,262 Z" fill="{YEL}" transform="rotate(30 560 250)"/>'
    for (x1,y1,x2,y2) in [(260,300,238,284),(262,326,236,336),(380,276,392,250),(430,284,452,262)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="6"/>'
    s+=TAIL; open(OUT+"button-he-would-break-the-nightstand.svg","w").write(s)

# ---- Seventh batch (chapters 4 to 7: The Empty House to The Flesh). ----
def house_front(x,y,w=300,h=300,body="#FFF6E5",roof=RED,door="#5A3E9B"):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{body}"/>'
    o+=f'<path d="M{x-20},{y} L{x+w/2},{y-120} L{x+w+20},{y} Z" fill="{roof}"/>'
    return o
def plate(x,y,rx=34,ry=9): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff"/>'
def batch7(OUT):
    W,H=680,440
    # 1. The Empty House: he waits on the front step, his room still ready upstairs
    s=head(W,H,"#7FD3FF")
    s+=f'<circle cx="590" cy="70" r="34" fill="{YEL}" stroke="none"/>'
    s+='<rect x="30" y="380" width="620" height="40" fill="#6BCB77" stroke="none"/><line x1="30" y1="380" x2="650" y2="380"/>'
    s+=house_front(150,150,320,230)
    s+='<rect x="190" y="180" width="80" height="70" fill="#BFE3FF"/><line x1="230" y1="180" x2="230" y2="250"/>'
    # upstairs window: the room kept ready, a little made bed
    s+='<rect x="350" y="180" width="90" height="70" fill="#FFD23F"/><rect x="362" y="222" width="66" height="20" rx="5" fill="#FF8FB1"/><rect x="364" y="212" width="20" height="12" rx="4" fill="#fff"/>'
    s+='<rect x="282" y="276" width="62" height="104" fill="#5A3E9B"/>'+dot(332,330,4.5)
    s+='<rect x="262" y="372" width="102" height="14" fill="#C9B79C"/><rect x="250" y="386" width="126" height="14" fill="#C9B79C"/>'
    # the sulking monster on the step with a tiny suitcase
    s+=monster(326,374,"dangle",0.9,stink=True)
    s+=f'<rect x="392" y="348" width="44" height="34" rx="6" fill="{RED}"/><path d="M404,348 q10,-14 20,0" stroke-width="4"/>'
    s+=TAIL; open(OUT+"empty-house-front-step.svg","w").write(s)

    # 2. The Empty House: back inside with a bigger appetite and a stack of new plates
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="120" y="300" width="440" height="20" rx="6" fill="#9C6B3C"/><line x1="150" y1="320" x2="150" y2="408"/><line x1="530" y1="320" x2="530" y2="408"/>'
    # tall wobbly stack of empty plates
    for i in range(9):
        s+=plate(430+(i%3-1)*3,292-i*16,44,11)
    for i in range(4):
        s+=plate(510+(i%2)*3,292-i*16,30,8)
    # monster banging a fork and spoon, tantrum, on a chair
    s+='<path d="M196,300 L196,180 Q245,150 294,180 L294,300 Z" fill="#7B4FD6"/>'
    s+=monster(245,300,"bang",1.1,stink=True)
    s+=f'<line x1="196" y1="294" x2="186" y2="254" stroke-width="5"/><path d="M180,252 l0,-16 M186,252 l0,-16 M192,252 l0,-16" stroke-width="3"/>'
    s+=f'<line x1="294" y1="294" x2="304" y2="254" stroke-width="5"/><ellipse cx="306" cy="244" rx="8" ry="11" fill="#fff"/>'
    for (x1,y1,x2,y2) in [(160,200,140,186),(330,196,350,180),(150,240,128,244),(340,236,362,238)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"empty-house-stack-of-plates.svg","w").write(s)

def batch8(OUT):
    W,H=680,440
    # 1. Why Is It Difficult to Stop?: he says no, and his own thumb unlocks the phone
    s=head(W,H,"#1B2459")
    s+=moon(600,70,18)+stars([(80,60),(170,40),(470,50),(640,160),(330,30)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+=man(250,170,"squeeze")+legs(250,322,18)
    for dx in (-60,60):
        s+=f'<path d="M{250+dx},150 q{dx//6},20 0,40" stroke="#fff" stroke-width="4"/>'
    s+='<path d="M236,216 L210,280 L236,310"/>'
    s+='<path d="M266,216 L340,236 L400,196"/>'
    s+=f'<rect x="392" y="140" width="46" height="78" rx="8" fill="{INK}" transform="rotate(12 415 179)"/><rect x="398" y="148" width="34" height="62" rx="3" fill="{GLOW}" stroke="none" transform="rotate(12 415 179)"/>'
    s+=f'<circle cx="402" cy="196" r="11" fill="#FFE3C7"/>'
    for (x1,y1,x2,y2) in [(456,150,480,138),(458,180,486,182),(450,212,474,226)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"difficult-thumb-unlocks-the-phone.svg","w").write(s)

    # 2. Why Is It Difficult to Stop?: a stone in his pocket all day
    s=head(W,H,"#6BCB77")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    for x in (90,170):
        s+=f'<rect x="{x}" y="120" width="60" height="290" fill="#BFE3FF"/>'
    s+=f'<rect x="520" y="90" width="110" height="320" fill="#BFE3FF"/>'
    s+='<g transform="rotate(8 340 400)">'
    s+=man(330,150,"blank","#4A4A68")
    s+='<path d="M326,302 L300,404"/><path d="M344,302 L376,404"/>'
    s+=f'<path d="M318,196 L290,260"/><rect x="262" y="256" width="58" height="40" rx="6" fill="#9C6B3C"/>'
    s+='<path d="M348,196 L370,258"/>'
    s+='</g>'
    s+=f'<path d="M352,262 C330,262 330,330 362,340 C400,350 420,300 402,270 C392,254 370,258 352,262 Z" fill="#9A9A9A"/>'
    s+='<path d="M366,282 q10,-6 18,4 M360,312 q12,4 20,-4" stroke-width="3"/>'
    s+=f'<path d="M300,120 q-14,10 -6,26 q10,-8 6,-26 Z" fill="#4FB3FF" stroke-width="2"/>'
    s+=TAIL; open(OUT+"difficult-stone-in-his-pocket.svg","w").write(s)

    # 3. Why Is It Difficult to Stop?: worse things in a dentist's waiting room
    s=head(W,H,"#9AD0FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="30" y="150" width="620" height="16" fill="#FFF6E5"/><line x1="30" y1="150" x2="650" y2="150"/><line x1="30" y1="166" x2="650" y2="166"/>'
    s+=monster(470,150,"bang",0.75)
    for (x1,y1,x2,y2) in [(410,176,396,196),(470,178,470,202),(530,176,544,196)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="5"/>'
    # chairs
    for x in (120,420):
        s+=f'<rect x="{x}" y="320" width="130" height="18" rx="6" fill="#FFA630"/><rect x="{x}" y="250" width="18" height="88" rx="6" fill="#FFA630"/><line x1="{x+20}" y1="338" x2="{x+20}" y2="408"/><line x1="{x+120}" y1="338" x2="{x+120}" y2="408"/>'
    s+=man(200,214,"happy")
    s+='<path d="M196,366 L240,370 L250,408"/><path d="M214,366 L262,360 L274,408"/>'
    s+=f'<path d="M186,262 L210,300"/><path d="M216,262 L240,300"/><rect x="190" y="282" width="70" height="46" rx="4" fill="#fff" transform="rotate(-8 225 305)"/><line x1="225" y1="284" x2="227" y2="326" stroke-width="3" transform="rotate(-8 225 305)"/>'
    # the drill on a tray in the back
    s+=f'<rect x="520" y="230" width="90" height="10" rx="4" fill="#ccc"/><line x1="565" y1="240" x2="565" y2="408"/><path d="M540,230 L540,200 L580,190" stroke-width="5"/>'
    s+=TAIL; open(OUT+"difficult-dentist-waiting-room.svg","w").write(s)

def batch9(OUT):
    W,H=680,440
    # 1. A Master, Not a Habit: the light switch on the wrong wall
    s=head(W,H,"#FFA630")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="60" y="40" width="250" height="370" fill="#FFF6E5"/><rect x="370" y="40" width="250" height="370" fill="#FFE3C7"/>'
    s+=f'<rect x="520" y="200" width="30" height="46" rx="5" fill="#fff"/><rect x="530" y="210" width="10" height="18" rx="3" fill="{INK}"/>'
    s+=man(250,190,"squeeze")+legs(250,342,16)
    s+='<path d="M236,236 L200,200 L176,214"/>'
    s+='<path d="M264,236 L300,290"/>'
    s+=f'<circle cx="172" cy="216" r="12" fill="#FFE3C7"/>'
    for (x1,y1,x2,y2) in [(150,190,134,176),(146,216,126,216),(150,242,134,256)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="5"/>'
    s+=f'<path d="M560,180 q20,-20 30,0" stroke="{INK}" stroke-width="4"/>'
    s+=TAIL; open(OUT+"master-the-light-switch.svg","w").write(s)

    # 2. A Master, Not a Habit: the pipsqueak on a throne, served on a tray
    s=head(W,H,"#B388EB")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<path d="M420,410 L420,200 L450,150 L480,190 L510,140 L540,190 L570,150 L600,200 L600,410 Z" fill="{RED}"/>'
    s+=f'<rect x="440" y="300" width="140" height="30" rx="6" fill="{YEL}"/>'
    s+=monster(510,300,"bang",1.0,stink=True)
    s+=f'<path d="M490,236 L496,214 L506,228 L514,208 L522,228 L532,214 L536,236 Z" fill="{YEL}" stroke-width="3.5"/>'
    s+=man(220,170,"blank")+legs(220,322,16)
    s+='<path d="M206,216 L250,270 L300,262"/><path d="M234,216 L280,250 L320,248"/>'
    s+=f'<rect x="290" y="240" width="90" height="10" rx="4" fill="#ccc"/><path d="M304,240 C304,206 366,206 366,240 Z" fill="#ddd"/><circle cx="335" cy="204" r="5" fill="#ddd"/>'
    s+=f'<path d="M170,150 q-14,10 -6,26 q10,-8 6,-26 Z" fill="#4FB3FF" stroke-width="2"/>'
    s+=TAIL; open(OUT+"master-the-pipsqueak-king.svg","w").write(s)

    # 3. The Flesh: he steps into the shower, and upstairs the banging starts
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="30" y="140" width="620" height="16" fill="#FFF6E5"/><line x1="30" y1="140" x2="650" y2="140"/><line x1="30" y1="156" x2="650" y2="156"/>'
    s+=monster(330,140,"bang",0.75)
    for (x1,y1,x2,y2) in [(270,166,256,186),(330,168,330,192),(390,166,404,186)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="5"/>'
    s+='<rect x="380" y="200" width="200" height="210" fill="#E6F6FF"/><path d="M380,200 L380,410" stroke-width="5"/>'
    s+='<path d="M560,180 L560,215 L520,215" stroke-width="6"/><circle cx="512" cy="222" r="14" fill="#ccc"/>'
    for (x,y) in [(500,250),(520,270),(490,290),(530,300),(510,320),(486,340)]:
        s+=f'<line x1="{x}" y1="{y}" x2="{x-4}" y2="{y+14}" stroke="#4FB3FF" stroke-width="4"/>'
    s+=f'<path d="M120,410 L120,300 Q120,280 140,280 L180,280 L180,410" fill="#fff"/>'
    s+=man(300,236,"blank","#fff")
    s+='<path d="M296,388 L280,408 M314,388 L330,408" stroke-width="5"/>'
    s+='<path d="M286,282 L258,330"/><path d="M314,282 L380,300"/>'
    s+=f'<path d="M262,226 q-12,8 -6,22 q9,-7 6,-22 Z" fill="#4FB3FF" stroke-width="2"/>'
    s+=TAIL; open(OUT+"flesh-the-shower-cue.svg","w").write(s)

def tough(tx,ty,col,sc=1.0,extra=""):
    """A bigger, 'tougher' little spirit: squat body, unibrow scowl, tiny flexed arms, still cute."""
    o=f'<g transform="translate({tx},{ty}) scale({sc})">'
    # flexing arms with tiny biceps
    o+=f'<path d="M-34,-30 Q-50,-36 -48,-56" /><circle cx="-46" cy="-50" r="7" fill="{col}"/><circle cx="-48" cy="-60" r="6" fill="{col}"/>'
    o+=f'<path d="M34,-30 Q50,-36 48,-56" /><circle cx="46" cy="-50" r="7" fill="{col}"/><circle cx="48" cy="-60" r="6" fill="{col}"/>'
    o+=f'<path d="M-36,-6 C-40,-44 -22,-70 0,-70 C22,-70 40,-44 36,-6 C33,4 -33,4 -36,-6 Z" fill="{col}"/>'
    o+='<path d="M-6,-69 q2,-12 7,-3 q4,-11 8,1" stroke-width="4"/>'
    # unibrow scowl, small eyes, pouty mouth
    o+='<path d="M-20,-50 L-2,-44 L2,-44 L20,-50" stroke-width="5"/>'
    o+=dot(-10,-38,4)+dot(10,-38,4)
    o+='<path d="M-8,-20 q8,-7 16,0" stroke-width="4"/>'
    o+=f'<ellipse cx="-14" cy="2" rx="10" ry="6" fill="{col}"/><ellipse cx="14" cy="2" rx="10" ry="6" fill="{col}"/>'
    o+=extra
    return o+'</g>'

def batch10(OUT):
    W,H=680,440
    # 1. The Empty House: the spirit comes back with seven tougher pals
    s=head(W,H,"#FFD23F")
    s+='<rect x="30" y="300" width="620" height="120" fill="#6BCB77" stroke="none"/><line x1="30" y1="300" x2="650" y2="300"/>'
    s+=house_front(560,180,90,120)
    s+='<rect x="590" y="240" width="32" height="60" fill="#5A3E9B"/>'
    cols=["#FF7A59","#7B4FD6","#2FB3A8","#FF5FA2","#4F7BFF","#E8A33D","#8B5E3C"]
    shades='<path d="M-30,-56 L30,-56" stroke="#141414" stroke-width="8"/><rect x="-22" y="-46" width="18" height="12" rx="3" fill="#141414"/><rect x="4" y="-46" width="18" height="12" rx="3" fill="#141414"/>'
    plaster='<rect x="8" y="-32" width="18" height="9" rx="2" fill="#fff" transform="rotate(-20 17 -28)"/>'
    band='<rect x="-38" y="-24" width="76" height="8" fill="#fff" stroke-width="3"/>'
    back=[(150,300,1.15,cols[1],''),(260,296,1.2,cols[2],band),(370,300,1.15,cols[4],'')]
    front=[(100,404,1.35,cols[0],plaster),(215,410,1.4,cols[3],shades),(330,406,1.35,cols[5],''),(445,410,1.4,cols[6],band)]
    for (x,y,sc,c,e) in back+front:
        s+=tough(x,y,c,sc,e)
    # the original Little Monster struts in front of them with a tiny flag, like he's in charge
    s+=monster(560,400,"bang",0.8,stink=True)
    s+=f'<line x1="596" y1="372" x2="596" y2="310"/><path d="M596,310 L630,322 L596,336 Z" fill="{RED}"/>'
    s+=TAIL; open(OUT+"empty-house-seven-tough-spirits.svg","w").write(s)

    # 2. The Empty House: swept and tidy, his room kept ready, door open
    s=head(W,H,"#FF8FB1")
    s+='<rect x="60" y="60" width="560" height="350" fill="#FFF6E5"/><line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="460" y="150" width="110" height="260" fill="#5A3E9B"/><path d="M460,150 L420,170 L420,400 L460,410 Z" fill="#fff"/>'
    s+='<rect x="110" y="320" width="200" height="40" rx="8" fill="#FF8FB1"/><rect x="100" y="290" width="20" height="120" rx="6" fill="#9C6B3C"/><rect x="118" y="304" width="56" height="22" rx="8" fill="#fff"/><line x1="130" y1="360" x2="130" y2="408"/><line x1="300" y1="360" x2="300" y2="408"/>'
    s+=f'<rect x="150" y="150" width="90" height="70" fill="{YEL}"/><path d="M162,190 q15,-20 30,0 q15,-20 30,0" stroke-width="3"/>'
    s+='<line x1="372" y1="160" x2="396" y2="380" stroke-width="7" stroke="#9C6B3C"/><path d="M380,370 L360,408 L420,408 L410,368 Z" fill="#E8A33D"/>'
    for (x,y) in [(250,396),(330,398),(200,394)]:
        s+=f'<path d="M{x},{y} l6,-10 l6,10 l-6,-4 Z" fill="#fff" stroke-width="2"/>'
    for (x,y) in [(100,100),(560,110),(330,90)]:
        s+=f'<path d="M{x},{y-12} L{x+3},{y-3} L{x+12},{y} L{x+3},{y+3} L{x},{y+12} L{x-3},{y+3} L{x-12},{y} L{x-3},{y-3} Z" fill="{YEL}" stroke-width="2.5"/>'
    s+=TAIL; open(OUT+"empty-house-swept-and-ready.svg","w").write(s)

    # 3. The Empty House: look first (the man studies the pouting pipsqueak through a magnifying glass)
    s=head(W,H,"#9AD0FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(230,170,"blank")+legs(230,322,16)
    s+='<path d="M216,216 L190,280"/><path d="M246,216 L320,250 L360,262"/>'
    s+='<line x1="360" y1="262" x2="388" y2="282" stroke-width="8" stroke="#9C6B3C"/><circle cx="420" cy="306" r="40" fill="#E6F6FF" fill-opacity="0.7" stroke-width="7"/>'
    s+=monster(470,408,"dangle",1.0,stink=True)
    s+=TAIL; open(OUT+"empty-house-look-first.svg","w").write(s)

def batch11(OUT):
    W,H=680,440
    # 2. The Flesh: a hijacking, and the plane lands nowhere
    s=head(W,H,"#F6C26B")
    s+=f'<circle cx="580" cy="70" r="36" fill="{YEL}" stroke="none"/>'
    s+='<path d="M30,360 Q170,340 330,360 T650,350 L650,410 L30,410 Z" fill="#E8A33D"/>'
    s+='<path d="M120,330 l0,-50 M120,300 l-14,-10 M120,310 l14,-12" stroke-width="5" stroke="#4E7A12"/>'
    s+='<g transform="rotate(12 360 220)">'
    s+='<path d="M200,220 Q200,190 240,190 L470,190 Q520,190 530,220 Q520,250 470,250 L240,250 Q200,250 200,220 Z" fill="#fff"/>'
    s+=f'<path d="M330,190 L300,120 L340,120 L390,190 Z" fill="{SHIRT}"/><path d="M330,250 L300,310 L340,310 L390,250 Z" fill="{SHIRT}"/><path d="M220,190 L200,150 L230,150 L250,190 Z" fill="{SHIRT}"/>'
    for x in (300,340,380,420):
        s+=f'<circle cx="{x}" cy="215" r="9" fill="{GLOW}"/>'
    s+=f'<path d="M470,200 Q500,200 515,218 L470,218 Z" fill="{GLOW}"/>'
    s+='</g>'
    s+=monster(488,236,"bang",0.42,stink=False)
    for (x1,y1,x2,y2) in [(560,240,590,236),(556,262,586,270)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"flesh-the-hijacked-plane.svg","w").write(s)

    # 3. The Little Monster: one diet, one small belly
    s=head(W,H,"#2FB3A8")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=monster(340,378,"bang",1.5,stink=True)
    s+=f'<ellipse cx="340" cy="366" rx="32" ry="17" fill="{LIME}" stroke-width="4"/>'
    s+=plate(110,392,62,14)+f'<rect x="92" y="352" width="36" height="34" rx="6" fill="{INK}" transform="rotate(-70 110 369)"/><rect x="98" y="358" width="24" height="22" rx="3" fill="{GLOW}" stroke="none" transform="rotate(-70 110 369)"/>'
    s+=plate(240,398,62,14)+'<path d="M208,384 Q240,360 272,384 Q240,408 208,384 Z" fill="#fff"/><circle cx="240" cy="384" r="9" fill="'+SHIRT+'"/>'+dot(240,384,4)
    s+=plate(440,398,62,14)+'<path d="M412,384 q-6,-22 16,-22 q6,-16 26,-6 q20,-6 22,14 q14,8 -2,18 Z" fill="#fff"/>'
    s+=plate(570,392,62,14)+f'<path d="M546,380 l12,-14 l12,14 l12,-14 l12,14" stroke="{RED}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"little-monster-one-small-belly.svg","w").write(s)

    # 4. The Little Monster: licking the photograph on the menu
    s=head(W,H,"#FF8C42")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="250" y="80" width="230" height="300" rx="10" fill="#FFF6E5" transform="rotate(-6 365 230)"/>'
    s+='<g transform="rotate(-6 365 230)"><rect x="280" y="110" width="170" height="120" fill="#BFE3FF"/>'+plate(365,200,62,14)+'<path d="M325,196 C320,160 410,160 405,196 Z" fill="#B5542B"/><path d="M340,180 q25,-10 50,0" stroke="#fff" stroke-width="3"/>'
    for y in (260,286,312,338):
        s+=f'<line x1="290" y1="{y}" x2="440" y2="{y}" stroke-width="4" stroke="#bbb"/>'
    s+='</g>'
    s+=monster(200,330,"dangle",1.3,stink=True)
    s+='<path d="M210,300 q40,-40 90,-110" stroke="#FF8FA3" stroke-width="12"/><path d="M210,300 q40,-40 90,-110" stroke-width="2"/>'
    s+=TAIL; open(OUT+"little-monster-licking-the-menu.svg","w").write(s)

    # 5. The Little Monster: the firefighter who lit the fire (works back to front)
    s=head(W,H,"#1B2459")
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+='<rect x="380" y="200" width="200" height="210" fill="#FFF6E5"/><path d="M360,200 L480,110 L600,200 Z" fill="#9C6B3C"/>'
    s+='<rect x="440" y="260" width="70" height="60" fill="#FFD23F"/>'
    s+=f'<path d="M450,260 q10,-40 20,-10 q8,-40 24,-6 q10,-30 14,16 Z" fill="{RED}"/><path d="M462,260 q6,-20 12,-4 q6,-20 14,2 Z" fill="{YEL}"/>'
    s+=monster(220,404,"bang",1.2,stink=False)
    s+=f'<path d="M184,336 L190,316 L250,316 L256,336 Z" fill="{RED}"/><rect x="176" y="334" width="88" height="10" rx="4" fill="{RED}"/>'
    s+=f'<line x1="170" y1="396" x2="150" y2="340" stroke-width="5"/><path d="M146,338 q4,-16 8,0 Z" fill="{RED}" stroke-width="2"/>'
    s+=f'<path d="M272,390 Q330,380 360,320" stroke="#4FB3FF" stroke-width="10"/><path d="M360,320 l10,-14" stroke="#4FB3FF" stroke-width="4"/>'
    s+=TAIL; open(OUT+"little-monster-firefighter-with-a-match.svg","w").write(s)

    # 6. But It Feels Good: the bird on the giant plaster egg
    s=head(W,H,"#9AD0FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<ellipse cx="190" cy="380" rx="90" ry="24" fill="#C9A26B"/>'
    for (x,y) in [(160,372),(190,376),(220,372)]:
        s+=f'<ellipse cx="{x}" cy="{y}" rx="14" ry="18" fill="#BFE3FF"/>'
    s+='<ellipse cx="450" cy="300" rx="130" ry="110" fill="#FFF6E5"/>'
    for (x,y,r) in [(400,260,16),(480,240,12),(500,320,18),(420,340,12),(450,290,9),(540,280,10)]:
        s+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SHIRT}" stroke="none"/>'
    s+='<g transform="rotate(-35 520 190)"><ellipse cx="520" cy="190" rx="34" ry="24" fill="#FF7A59"/><circle cx="548" cy="172" r="16" fill="#FF7A59"/><path d="M562,170 L580,176 L562,180 Z" fill="'+YEL+'"/>'+dot(552,168,3.5)+'<path d="M500,186 q-14,-20 -26,-8" fill="#FF7A59"/><path d="M510,212 L506,232 M528,212 L530,232" stroke-width="4"/></g>'
    for (x1,y1,x2,y2) in [(590,230,610,250),(596,200,620,206)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="4"/>'
    s+=TAIL; open(OUT+"feels-good-the-plaster-egg.svg","w").write(s)

    # 7. But It Feels Good: nobody sneaks a glass of orange juice
    s=head(W,H,"#1B2459")
    s+=moon(600,70,18)+stars([(80,60),(170,40),(470,50),(330,30)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+='<rect x="430" y="170" width="160" height="240" rx="10" fill="#E6F6FF"/><path d="M430,170 L380,190 L380,400 L430,410 Z" fill="#fff"/>'
    s+=f'<path d="M430,180 L120,400 L590,400 Z" fill="{YEL}" fill-opacity="0.55" stroke="none"/>'
    s+=man(240,170,"squeeze")+'<path d="M236,322 L210,400 L196,404"/><path d="M254,322 L282,396 L296,392"/>'
    s+='<path d="M262,230 L310,250 L330,226"/><path d="M234,220 L190,190 L176,160"/>'
    s+='<rect x="320" y="190" width="26" height="40" rx="3" fill="#FFA630" fill-opacity="0.9"/><rect x="320" y="186" width="26" height="8" fill="#fff" stroke-width="3"/>'
    s+=f'<path d="M168,162 q-6,-8 2,-12 q10,4 4,12" stroke-width="3"/>'
    s+=TAIL; open(OUT+"feels-good-sneaking-orange-juice.svg","w").write(s)

    # 8. But It Feels Good: the price goes up, the portion goes down
    s=head(W,H,"#B388EB")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="80" y="300" width="520" height="18" rx="6" fill="#9C6B3C"/><line x1="110" y1="318" x2="110" y2="408"/><line x1="570" y1="318" x2="570" y2="408"/>'
    s+=plate(250,290,110,22)+f'<circle cx="250" cy="284" r="6" fill="#B5542B"/>'
    s+='<path d="M440,286 L440,60 L520,60 L520,286" fill="#fff"/>'
    for y in range(80,280,22):
        s+=f'<line x1="452" y1="{y}" x2="{500 if y%44 else 490}" y2="{y}" stroke-width="3" stroke="#999"/>'
    s+=f'<path d="M440,286 l10,-10 l10,10 l10,-10 l10,10 l10,-10 l10,10 l10,-10 l10,10" fill="#fff"/>'
    s+=man(150,170,"squeeze")
    s+='<path d="M164,216 L200,262 L232,276"/><line x1="232" y1="276" x2="246" y2="282" stroke-width="3"/>'
    s+=f'<path d="M118,150 q-14,10 -6,26 q10,-8 6,-26 Z" fill="#4FB3FF" stroke-width="2"/>'
    s+=TAIL; open(OUT+"feels-good-tiny-portion-long-bill.svg","w").write(s)

def tree(x,y,fruit=True):
    o=f'<rect x="{x-14}" y="{y-150}" width="28" height="150" fill="#9C6B3C"/>'
    o+=f'<circle cx="{x}" cy="{y-200}" r="80" fill="#4FAF4F"/><circle cx="{x-60}" cy="{y-160}" r="44" fill="#4FAF4F"/><circle cx="{x+60}" cy="{y-160}" r="44" fill="#4FAF4F"/>'
    if fruit:
        for (dx,dy) in [(-30,-220),(20,-240),(40,-180),(-50,-170),(0,-190),(70,-150),(-75,-140)]:
            o+=f'<circle cx="{x+dx}" cy="{y+dy}" r="11" fill="{RED}"/>'
    return o

def batch12(OUT):
    W,H=680,440
    # 1. Crossing the Red Line: the tug of war, and you're the rope
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(340,170,"squeeze")+legs(340,322,14)
    s+='<path d="M90,316 L320,300" stroke="#C9A26B" stroke-width="9"/><path d="M360,300 L560,350" stroke="#C9A26B" stroke-width="9"/>'
    s+='<path d="M90,316 L320,300 M360,300 L560,350" stroke-width="2"/>'
    s+='<path d="M326,216 L300,250 L320,296"/><path d="M354,216 L380,250 L360,296"/>'
    s+=monster(580,404,"bang",1.0,stink=True)
    s+='<path d="M60,330 C40,300 70,280 90,300 C110,280 140,300 120,330 L90,370 Z" fill="#FF5FA2"/>'
    s+=dot(80,316,3.5)+dot(102,316,3.5)+'<path d="M82,334 q10,6 20,0" stroke-width="3"/><path d="M80,370 L72,404 M100,370 L108,404" stroke-width="4"/>'
    for (x1,y1,x2,y2) in [(300,120,286,104),(340,110,340,90),(380,120,394,104)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"red-line-tug-of-war.svg","w").write(s)

    # 2. Crossing the Red Line: toes on the red line
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<line x1="400" y1="380" x2="400" y2="420" stroke="{RED}" stroke-width="12"/><rect x="380" y="396" width="270" height="14" fill="{RED}" fill-opacity="0.3" stroke="none"/>'
    s+=man(350,180,"blank")+'<path d="M346,332 L380,404 L398,404"/><path d="M364,332 L392,398 L404,398"/>'
    s+='<path d="M336,226 L316,290"/><path d="M366,226 L388,290"/>'
    s+=monster(240,404,"bang",0.9,stink=True)
    s+='<path d="M282,360 L312,330" stroke-width="5"/>'
    s+=TAIL; open(OUT+"red-line-toes-on-the-line.svg","w").write(s)

    # 3. Crossing the Red Line: the medicine that does everything (there's no such medicine)
    s=head(W,H,"#B388EB")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<rect x="250" y="130" width="180" height="270" rx="26" fill="#FFA630"/><rect x="270" y="90" width="140" height="50" rx="8" fill="#fff"/>'
    s+='<rect x="275" y="190" width="130" height="150" rx="10" fill="#fff"/>'
    s+=f'<circle cx="310" cy="230" r="16" fill="{YEL}"/>'+moon(370,232,16)
    s+=f'<path d="M296,300 l14,-24 l14,24 Z" fill="{SHIRT}"/><path d="M356,276 l14,24 l14,-24 Z" fill="{SHIRT}"/>'
    s+=f'<path d="M210,110 L470,420" stroke="{RED}" stroke-width="14"/>'
    s+=TAIL; open(OUT+"red-line-no-such-medicine.svg","w").write(s)

    # 4. Good News, Twice: the camping trip, sleeping like a log
    s=head(W,H,"#1B2459")
    s+=moon(590,70,20)+stars([(80,60),(170,40),(470,50),(330,30),(250,90)])
    s+='<rect x="30" y="360" width="620" height="50" fill="#2E6B3A" stroke="none"/><line x1="30" y1="360" x2="650" y2="360" stroke="#fff"/>'
    s+=f'<path d="M150,360 L300,150 L450,360 Z" fill="{RED}"/><path d="M300,150 L270,360 L330,360 Z" fill="#7a1f1a"/>'
    s+='<rect x="210" y="320" width="180" height="34" rx="16" fill="'+SHIRT+'"/><circle cx="196" cy="334" r="22" fill="#fff"/><path d="M186,330 q5,4 10,0 M200,330 q5,4 10,0" stroke-width="3"/>'
    for (x,y,f) in [(380,200,22),(410,170,28),(446,136,34)]:
        s+=f'<text x="{x}" y="{y}" font-family="sans-serif" font-weight="bold" font-size="{f}" fill="#fff" stroke="none">z</text>'
    s+=f'<path d="M530,360 l12,-30 l12,30 Z" fill="#FFA630"/><path d="M536,346 q6,-26 12,0" fill="{YEL}" stroke="none"/>'
    s+=TAIL; open(OUT+"good-news-the-camping-trip.svg","w").write(s)

    # 5. Good News, Twice: home again, and he's banging before you've unpacked
    s=head(W,H,"#FF8C42")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="30" y="150" width="620" height="16" fill="#FFF6E5"/><line x1="30" y1="150" x2="650" y2="150"/><line x1="30" y1="166" x2="650" y2="166"/>'
    s+=monster(420,150,"bang",0.8)
    for (x1,y1,x2,y2) in [(360,176,346,196),(420,178,420,202),(480,176,494,196)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="5"/>'
    s+='<rect x="90" y="220" width="100" height="190" fill="#5A3E9B"/>'
    s+=man(280,240,"blank")+'<path d="M276,392 L262,408 M294,392 L306,408" stroke-width="5"/>'
    s+=f'<path d="M296,286 L330,330"/><rect x="320" y="320" width="80" height="60" rx="8" fill="{RED}"/><path d="M342,320 q18,-16 36,0" stroke-width="4"/>'
    s+='<path d="M264,286 L240,330"/>'
    s+=TAIL; open(OUT+"good-news-home-again.svg","w").write(s)

    # 6. Good News, Twice: grass grows back
    s=head(W,H,"#9AD0FF")
    s+=f'<circle cx="590" cy="70" r="34" fill="{YEL}" stroke="none"/>'
    s+='<path d="M30,250 L650,250 L650,410 L30,410 Z" fill="#6BCB77"/>'
    s+='<path d="M80,410 C200,360 300,330 380,300 C460,270 560,262 640,256 L640,270 C560,278 470,290 390,318 C310,346 220,380 120,410 Z" fill="#B98A55" fill-opacity="0.45"/>'
    for (x,y) in [(150,388),(200,372),(250,356),(300,338),(350,320),(400,304),(450,290),(500,280),(550,272),(600,266)]:
        s+=f'<path d="M{x},{y} l-6,-14 M{x},{y} l0,-18 M{x},{y} l6,-14" stroke="#2E8B3A" stroke-width="4"/>'
    for (x,y,c) in [(230,330,"#FF5FA2"),(420,280,YEL),(520,300,"#fff"),(330,370,"#FF5FA2")]:
        s+=f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/><circle cx="{x}" cy="{y}" r="3" fill="#FFA630" stroke="none"/>'
    s+=TAIL; open(OUT+"good-news-grass-grows-back.svg","w").write(s)

    # 7. Good News, Twice: nobody ever got an apple by clenching his teeth
    s=head(W,H,"#FFF0B3")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=tree(470,410,True)
    s+=man(170,180,"squeeze")+legs(170,332,16)
    s+='<path d="M156,226 L124,200 L118,170"/><path d="M186,226 L218,200 L224,170"/>'
    s+=f'<circle cx="118" cy="166" r="12" fill="#FFE3C7"/><circle cx="224" cy="166" r="12" fill="#FFE3C7"/>'
    for (x1,y1,x2,y2) in [(120,120,110,100),(170,108,170,86),(220,120,230,100)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="5"/>'
    s+=f'<path d="M136,160 q-14,10 -6,26 q10,-8 6,-26 Z" fill="#4FB3FF" stroke-width="2"/>'
    s+=TAIL; open(OUT+"good-news-clenched-teeth-no-apple.svg","w").write(s)

def mousetrap(x,y,w=240):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="4" fill="#E2B56B"/>'
    o+=f'<path d="M{x+40},{y} L{x+40},{y-70} L{x+w-30},{y-70} L{x+w-30},{y}" stroke-width="6" stroke="#999"/>'
    o+=f'<path d="M{x+w-90},{y} L{x+w-70},{y-26} L{x+w-40},{y-6} Z" fill="{YEL}"/>'
    for (cx,cy) in [(x+w-72,y-12),(x+w-58,y-10)]:
        o+=f'<circle cx="{cx}" cy="{cy}" r="3" fill="#E2A600" stroke="none"/>'
    return o
def batch13(OUT):
    W,H=680,440
    # 1. The quiet trap: the bait is your own, and everyone says it isn't a trap
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=mousetrap(220,384,260)
    for (x,c) in [(90,"#FF7A59"),(590,"#2FB3A8")]:
        s+=man(x,200,"happy",c)+legs(x,352,14)
        s+=f'<path d="M{x-14},246 L{x-40},290"/><path d="M{x+14},246 L{x+30},200 L{x+30},178"/>'
        s+=f'<rect x="{x+22}" y="168" width="16" height="22" rx="6" fill="#FFE3C7"/><rect x="{x+26}" y="150" width="8" height="22" rx="4" fill="#FFE3C7"/>'
    s+=TAIL; open(OUT+"master-the-quiet-trap.svg","w").write(s)

    # 2. The quiet trap: he quits on his worst day and stacks a second misery on the first
    s=head(W,H,"#5C6B8A")
    s+='<ellipse cx="330" cy="40" rx="170" ry="30" fill="#8A93A8"/>'
    for i in range(14):
        x=200+i*20; y=80+(i*29)%60
        s+=f'<line x1="{x}" y1="{y}" x2="{x-6}" y2="{y+20}" stroke="#BFE3FF" stroke-width="4"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(330,230,"squeeze")+'<path d="M326,382 L306,408 M344,382 L364,408"/>'
    s+=f'<path d="M310,276 L284,196"/><path d="M350,276 L376,196"/>'
    s+=f'<rect x="270" y="130" width="120" height="60" rx="4" fill="#C9A26B" transform="rotate(-6 330 160)"/><rect x="280" y="72" width="100" height="56" rx="4" fill="#B98A55" transform="rotate(7 330 100)"/>'
    s+=TAIL; open(OUT+"master-two-boxes-in-the-rain.svg","w").write(s)

    # 3. The quiet trap: 'when things calm down', and the calendar pages fly away
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="70" y="300" width="250" height="60" rx="20" fill="#7B4FD6"/><rect x="60" y="270" width="36" height="110" rx="14" fill="#5A3E9B"/><rect x="300" y="270" width="36" height="110" rx="14" fill="#5A3E9B"/>'
    s+=man(190,226,"blank")+'<path d="M180,370 L170,408 M206,370 L220,408"/>'
    s+='<path d="M176,272 L150,320"/><path d="M204,272 L230,320"/>'
    s+=f'<rect x="420" y="250" width="110" height="130" rx="6" fill="#fff"/><rect x="420" y="250" width="110" height="28" fill="{RED}"/>'
    for (x,y,r) in [(470,190,-20),(520,140,15),(580,100,-30),(610,60,20),(440,120,30)]:
        s+=f'<g transform="rotate({r} {x} {y})"><rect x="{x-26}" y="{y-30}" width="52" height="60" rx="4" fill="#fff"/><rect x="{x-26}" y="{y-30}" width="52" height="12" fill="{RED}"/></g>'
    s+=TAIL; open(OUT+"master-calendar-pages-fly.svg","w").write(s)

    # 4. The quiet trap: it winds him up, one guilty night at a time
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(270,190,"squeeze")+legs(270,342,16)
    s+='<path d="M256,236 L230,300"/><path d="M286,236 L312,300"/>'
    s+=f'<rect x="310" y="262" width="60" height="12" rx="4" fill="#999"/><path d="M370,236 C400,226 400,300 370,300 C350,300 352,240 370,236 Z" fill="#ccc"/><path d="M370,236 C340,226 340,300 370,300" fill="none"/>'
    s+=f'<path d="M350,240 q-20,-16 -10,-36 M352,300 q-20,16 -6,34" stroke="{RED}" stroke-width="4"/>'
    s+='<rect x="400" y="330" width="110" height="80" fill="#C9A26B"/><line x1="400" y1="330" x2="510" y2="410" stroke-width="3"/>'
    s+=monster(452,330,"bang",0.9,stink=True)
    s+='<path d="M412,320 L388,290" stroke-width="5"/>'
    s+=f'<path d="M234,176 q-14,10 -6,26 q10,-8 6,-26 Z" fill="#4FB3FF" stroke-width="2"/>'
    s+=TAIL; open(OUT+"master-wind-up-key.svg","w").write(s)

    # 5. The two causes: the men who walked out, faintly puzzled they ever bothered
    s=head(W,H,"#6BCB77")
    s+=f'<circle cx="590" cy="70" r="34" fill="{YEL}" stroke="none"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=mousetrap(70,384,200)
    s+=man(440,190,"happy")+'<path d="M436,342 L410,408"/><path d="M454,342 L490,404"/>'
    s+='<path d="M454,236 L480,180 L458,152"/><path d="M426,236 L400,290"/>'
    s+=f'<path d="M462,110 q0,-24 20,-24 q20,0 16,18 q-4,12 -16,16 l0,10" stroke-width="5"/>'+dot(482,140,4)
    s+=TAIL; open(OUT+"master-walked-out-puzzled.svg","w").write(s)

def blob(tx,ty,sc=1.0,stink=True):
    """The Little Monster's body only (no face), for custom faces."""
    o=f'<g transform="translate({tx},{ty}) scale({sc})">'
    if stink:
        for dx in (-20,0,20):
            o+=f'<path d="M{dx},-66 c-7,-9 7,-15 0,-24 c-7,-9 7,-15 0,-24" stroke="{STINK}" stroke-width="4"/>'
    o+=f'<path d="M-30,-8 C-34,-38 -19,-56 0,-56 C19,-56 34,-38 30,-8 C27,2 -27,2 -30,-8 Z" fill="{LIME}"/>'
    o+='<path d="M-4,-55 q1,-12 6,-3 q3,-11 7,1" stroke-width="4"/>'
    return o
def sexy_monster(tx,ty,sc=1.0,phone=True):
    """The Little Monster trying to look sexy: duck lips, lashes, hip cocked, belly popping out."""
    o=blob(tx,ty,sc)
    # half-closed 'sultry' eyes with lashes
    for ex in (-11,11):
        o+=f'<path d="M{ex-8},-36 q8,-7 16,0" fill="#fff"/><path d="M{ex-8},-36 q8,4 16,0" fill="#fff"/>'
        o+=dot(ex,-35,2.6)
        o+=f'<path d="M{ex-8},-37 l-4,-5 M{ex-3},-40 l-2,-6 M{ex+3},-40 l1,-6 M{ex+8},-37 l4,-5" stroke-width="2.5"/>'
    # big duck lips
    o+='<path d="M-12,-20 q6,-9 12,-3 q6,-6 12,3 q-6,10 -12,6 q-6,4 -12,-6 Z" fill="#FF4F8B" stroke-width="3"/>'
    o+='<line x1="-10" y1="-19" x2="10" y2="-19" stroke-width="2"/>'
    # belly bulging out over 'sucked in' line
    o+='<path d="M-14,-6 q14,14 28,0" stroke-width="3"/>'
    # cocked hip: one leg straight, one bent
    o+=f'<ellipse cx="-12" cy="6" rx="6" ry="9" fill="{LIME}"/><ellipse cx="14" cy="2" rx="9" ry="5" fill="{LIME}" transform="rotate(-25 14 2)"/>'
    # hand on hip
    o+='<path d="M-28,-22 q-14,6 -6,16"/>'
    if phone:
        o+='<path d="M28,-26 L40,-56"/>'
        o+=f'<rect x="34" y="-82" width="16" height="28" rx="4" fill="{INK}"/><circle cx="42" cy="-60" r="2" fill="#fff" stroke="none"/>'
    return o+'</g>'
def batch14(OUT):
    W,H=680,440
    # 1. The Dirty House: the cat lady can't smell it; the visitor holds his nose
    s=head(W,H,"#FFB86B")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="60" y="300" width="230" height="60" rx="20" fill="#8E5BD6"/><rect x="50" y="270" width="34" height="110" rx="14" fill="#6C42A8"/><rect x="266" y="270" width="34" height="110" rx="14" fill="#6C42A8"/>'
    s+=man(175,236,"happy","#FF5A8A")+'<path d="M165,386 L150,408 M190,386 L205,408"/>'
    s+='<path d="M162,280 L130,300"/><path d="M190,280 L222,300"/>'
    s+=f'<rect x="200" y="210" width="44" height="30" rx="8" fill="#fff"/><path d="M222,210 q-6,-12 0,-18 M232,210 q6,-12 0,-18" stroke="#c9a" stroke-width="3"/>'
    def cat(x,y,c):
        o=f'<ellipse cx="{x}" cy="{y}" rx="26" ry="18" fill="{c}"/><circle cx="{x+22}" cy="{y-16}" r="14" fill="{c}"/>'
        o+=f'<path d="M{x+12},{y-26} l2,-12 l8,8 M{x+26},{y-28} l6,-10 l4,12" fill="{c}"/>'
        o+=dot(x+18,y-18,2.4)+dot(x+28,y-18,2.4)+f'<path d="M{x-26},{y} q-16,-10 -8,-26" />'
        return o
    s+=cat(380,392,"#888")+cat(110,252,"#F2A33A")+cat(460,392,"#222")+cat(320,392,"#F2A33A")
    for (x,y) in [(400,330),(470,330),(330,330),(120,200)]:
        s+=f'<path d="M{x},{y} c-7,-9 7,-15 0,-24 c-7,-9 7,-15 0,-24" stroke="{STINK}" stroke-width="5"/>'
    s+=man(570,200,"squeeze","#2FB3A8")+legs(570,352,14)
    s+='<path d="M556,246 L540,214 L566,206"/><path d="M584,246 L612,296"/>'
    s+=f'<path d="M520,150 q-6,-10 2,-16" stroke="#4FB3FF" stroke-width="3"/>'
    s+=TAIL; open(OUT+"dirty-house-cat-lady-sniffs.svg","w").write(s)

    # 2. The shock ladder: each rung a bigger gasp; the audience on top yawns
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M250,410 L330,40 M350,410 L430,40" stroke-width="7"/>'
    for i in range(8):
        y=380-i*44; x1=250+(410-y)*80/370; x2=x1+100
        s+=f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke-width="6"/>'
    # gasping face at the bottom
    s+='<circle cx="150" cy="340" r="34" fill="#fff"/>'+dot(140,330,5)+dot(160,330,5)+'<ellipse cx="150" cy="356" rx="9" ry="12" fill="#5a1414"/>'
    s+=f'<path d="M110,300 l-14,-14 M150,292 l0,-20 M190,300 l14,-14" stroke="{RED}" stroke-width="5"/>'
    # middle: shrug
    s+='<circle cx="480" cy="230" r="30" fill="#fff"/>'+dot(472,224)+dot(488,224)+'<line x1="472" y1="242" x2="490" y2="242" stroke-width="3.5"/>'
    # top: yawning, phone in hand
    s+='<circle cx="560" cy="90" r="32" fill="#fff"/><path d="M546,80 l10,0 M566,80 l10,0" stroke-width="3.5"/><ellipse cx="561" cy="104" rx="8" ry="10" fill="#5a1414"/>'
    s+='<text x="590" y="60" font-family="Arial" font-weight="bold" font-size="22" fill="#141414" stroke="none">z z</text>'
    s+=TAIL; open(OUT+"dirty-house-the-shock-ladder.svg","w").write(s)

    # 3. Lot lingers: a big hand from outside the frame drags him by the wrist toward the gate
    s=head(W,H,"#FF7A59")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    for (x,h) in [(40,180),(110,240),(180,150),(250,210)]:
        s+=f'<rect x="{x}" y="{410-h}" width="60" height="{h}" fill="#8A3B2A"/>'
        for wy in range(410-h+20,390,40):
            s+=f'<rect x="{x+12}" y="{wy}" width="12" height="16" fill="{YEL}" stroke-width="3"/><rect x="{x+36}" y="{wy}" width="12" height="16" fill="{YEL}" stroke-width="3"/>'
        for k in range(3):
            s+=f'<path d="M{x+30},{410-h-10-k*0} c-10,-20 10,-30 0,-50" stroke="{YEL}" stroke-width="5"/>' if k==0 else ''
    s+=man(390,200,"flat","#C9A26B")+'<path d="M386,352 L370,408"/><path d="M404,352 L380,406"/>'
    s+='<path d="M376,246 L330,260"/><path d="M404,246 L470,226"/>'
    s+='<path d="M470,226 L640,200" stroke-width="22" stroke="#FFE3C7"/><path d="M470,226 L640,200" stroke-width="5" fill="none"/>'
    s+='<circle cx="476" cy="226" r="16" fill="#FFE3C7"/>'
    s+=f'<path d="M370,180 q-20,-10 -26,-30" stroke="#4FB3FF" stroke-width="3"/>'
    s+='<path d="M300,250 q-20,10 -40,0" stroke-width="4"/>'
    s+=TAIL; open(OUT+"dirty-house-lot-lingers.svg","w").write(s)

    # 4. Fresh air: door flung open, man steps in, sniffs, recoils
    s=head(W,H,"#6BCB77")
    s+=f'<circle cx="590" cy="70" r="34" fill="{YEL}" stroke="none"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=house_front(80,170,300,240)
    s+='<rect x="190" y="290" width="80" height="120" fill="#2a1a3a"/><path d="M270,290 L320,300 L320,410 L270,410 Z" fill="#5A3E9B"/>'
    for (x,y) in [(210,290),(240,280),(150,250)]:
        s+=f'<path d="M{x},{y} c-7,-9 7,-15 0,-24 c-7,-9 7,-15 0,-24" stroke="{STINK}" stroke-width="5"/>'
    s+=man(470,210,"squeeze")+'<path d="M466,362 L440,408"/><path d="M484,362 L520,404"/>'
    s+='<path d="M456,256 L444,222 L462,214"/><path d="M486,256 L526,236"/>'
    s+=f'<path d="M420,190 l-20,-6 M422,206 l-22,4" stroke="{RED}" stroke-width="4"/>'
    s+=TAIL; open(OUT+"dirty-house-door-open-fresh-air.svg","w").write(s)

    # 5. Mud on purpose: a grinning boot stamps muddy prints across a cream carpet
    s=head(W,H,"#FFD23F")
    s+='<rect x="40" y="300" width="600" height="110" rx="10" fill="#FFF6E5"/>'
    for (x,y) in [(90,360),(170,340),(250,370),(330,345),(410,372)]:
        s+=f'<ellipse cx="{x}" cy="{y}" rx="30" ry="14" fill="#6B4423" stroke="none"/><ellipse cx="{x+28}" cy="{y}" rx="10" ry="12" fill="#6B4423" stroke="none"/>'
    s+='<path d="M470,120 L470,300 L600,300 Q630,300 630,270 L630,250 Q600,230 540,230 L540,120 Z" fill="#7a4a2a"/>'
    s+='<path d="M470,300 L630,300" stroke-width="10"/>'
    s+='<circle cx="505" cy="170" r="20" fill="#fff"/><circle cx="525" cy="170" r="20" fill="#fff"/>'+dot(508,172)+dot(528,172)
    s+='<path d="M490,206 q30,26 60,0" fill="#fff"/>'
    s+=f'<path d="M560,320 l20,20 M600,320 l10,24 M520,322 l-6,26" stroke="#6B4423" stroke-width="6"/>'
    s+=TAIL; open(OUT+"mud-boots-on-the-carpet.svg","w").write(s)

    # 6. Would you pay him? A man spits on the family photo and holds out his hand
    s=head(W,H,"#5C6B8A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="90" y="120" width="130" height="160" rx="6" fill="#E2B56B"/><rect x="106" y="136" width="98" height="128" fill="#FFF6E5"/>'
    s+='<circle cx="140" cy="186" r="16" fill="#fff"/><circle cx="172" cy="182" r="18" fill="#fff"/><path d="M128,264 q12,-50 24,0 M158,264 q14,-56 28,0" fill="#FF8FB1"/>'
    s+='<path d="M200,170 q10,6 4,14" stroke="#4FB3FF" stroke-width="4"/>'
    s+=man(330,190,"flat","#222")+legs(330,342,16)
    s+='<path d="M302,180 q-30,-10 -60,-6" stroke="#4FB3FF" stroke-width="3" stroke-dasharray="6 8"/>'
    s+='<path d="M344,236 L400,250 L430,240"/>'
    s+='<path d="M430,240 q14,-4 18,6 q-8,8 -20,4" fill="#FFE3C7"/>'
    s+=f'<rect x="470" y="300" width="70" height="38" rx="4" fill="#6BCB77"/><text x="488" y="326" font-family="Arial" font-weight="bold" font-size="20" fill="#141414" stroke="none">$20</text>'
    s+=man(560,200,"blank")+legs(560,352,14)
    s+='<path d="M546,246 L520,300"/><path d="M574,246 L600,300"/>'
    s+=f'<path d="M600,140 q0,-24 20,-24 q20,0 16,18 q-4,12 -16,16 l0,10" stroke-width="5"/>'+dot(620,170,4)
    s+=TAIL; open(OUT+"mud-would-you-pay-him.svg","w").write(s)

    # 7. The monster at the awards show: devil-horn top hat, flames, and nobody cares
    s=head(W,H,"#2B1B4F")
    s+='<rect x="100" y="320" width="480" height="90" fill="#8E5BD6"/><line x1="100" y1="320" x2="580" y2="320"/>'
    for x in range(130,560,60):
        s+=f'<path d="M{x},320 q-14,-40 6,-70 q4,30 18,18 q10,30 -4,52 Z" fill="{RED}"/><path d="M{x+6},318 q-4,-20 6,-34 q6,18 -2,34 Z" fill="{YEL}" stroke="none"/>'
    s+=monster(340,300,"bang",1.3,stink=True)
    s+=f'<rect x="306" y="190" width="68" height="40" fill="{RED}"/><rect x="292" y="226" width="96" height="10" rx="4" fill="{RED}"/>'
    s+=f'<path d="M314,192 q-14,-22 -2,-34 q0,16 12,20 Z M366,192 q14,-22 2,-34 q0,16 -12,20 Z" fill="{RED}"/>'
    s+='<circle cx="560" cy="80" r="26" fill="#fff"/><path d="M548,74 l8,0 M564,74 l8,0" stroke-width="3"/><ellipse cx="560" cy="92" rx="6" ry="8" fill="#5a1414"/>'
    s+='<text x="592" y="60" font-family="Arial" font-weight="bold" font-size="20" fill="#fff" stroke="none">z z</text>'
    s+=TAIL; open(OUT+"mud-the-monster-at-the-awards.svg","w").write(s)

    # 8. The Little Monster's duck-face selfie in a bathroom mirror
    s=head(W,H,"#FF8FB1")
    s+='<rect x="40" y="330" width="600" height="80" fill="#FFF6E5"/><line x1="40" y1="330" x2="640" y2="330"/>'
    s+='<rect x="380" y="70" width="230" height="250" rx="16" fill="#BFE3FF"/><path d="M400,110 l40,-30 M420,140 l60,-50" stroke="#fff" stroke-width="6"/>'
    s+=sexy_monster(240,300,2.2)
    s+='<g transform="translate(495,300) scale(-1.4,1.4)">'+sexy_monster(0,0,1.0,phone=True).replace('<g transform="translate(0,0) scale(1.0)">','<g>')+'</g>'
    s+=TAIL; open(OUT+"why-monster-duck-face-selfie.svg","w").write(s)

    # 9. The Little Monster's pin-up pose on a velvet chaise, with flies circling
    s=head(W,H,"#C93B6B")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M140,330 Q140,280 200,290 L520,300 Q560,300 560,340 L560,370 L140,370 Z" fill="#7B1E45"/><line x1="170" y1="370" x2="170" y2="404"/><line x1="530" y1="370" x2="530" y2="404"/>'
    s+=sexy_monster(340,292,1.9,phone=False)
    for (x,y) in [(250,120),(430,100),(470,160),(220,180)]:
        s+=f'<circle cx="{x}" cy="{y}" r="6" fill="{INK}" stroke="none"/><ellipse cx="{x-6}" cy="{y-7}" rx="6" ry="4" fill="#fff" stroke-width="2"/><ellipse cx="{x+6}" cy="{y-7}" rx="6" ry="4" fill="#fff" stroke-width="2"/>'
    s+=f'<path d="M240,110 q40,-30 80,0 q40,30 80,-10" stroke-dasharray="4 8" stroke-width="2"/>'
    s+=TAIL; open(OUT+"why-monster-pinup.svg","w").write(s)

    # 10. Scroll on: a calm man flicks past the picture with a thumb, the monster upstairs sulks
    s=head(W,H,"#33C3D6")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(220,190,"happy")+legs(220,342,16)
    s+='<path d="M234,236 L280,220 L300,196"/><path d="M206,236 L180,290"/>'
    s+=f'<rect x="282" y="140" width="56" height="96" rx="10" fill="{INK}"/><rect x="288" y="150" width="44" height="76" rx="4" fill="#fff"/>'
    s+=f'<path d="M298,170 l24,0 M298,184 l24,0 M298,198 l16,0" stroke-width="3"/><path d="M310,250 l0,-20 m-8,8 l8,-8 l8,8" stroke="{RED}" stroke-width="4"/>'
    s+='<rect x="430" y="120" width="190" height="150" fill="#FFF6E5"/><line x1="430" y1="270" x2="620" y2="270" stroke-width="7"/>'
    s+=monster(525,262,"dangle",1.05,stink=True)
    s+='<rect x="490" y="250" width="70" height="12" rx="6" fill="#fff"/>'
    s+=TAIL; open(OUT+"why-scroll-on.svg","w").write(s)

    # 11. "That's a boot": a man on the couch points at a TV where a muddy boot stomps across the screen
    s=head(W,H,"#9B7BFF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<rect x="380" y="110" width="250" height="160" rx="12" fill="{INK}"/><rect x="394" y="124" width="222" height="132" fill="#FFF6E5"/>'
    s+='<line x1="505" y1="270" x2="505" y2="300"/><line x1="460" y1="300" x2="550" y2="300" stroke-width="6"/>'
    s+='<path d="M470,150 L470,230 L560,230 Q580,230 580,212 L580,200 Q560,190 520,190 L520,150 Z" fill="#7a4a2a"/>'
    for (x,y) in [(420,244),(450,236)]:
        s+=f'<ellipse cx="{x}" cy="{y}" rx="14" ry="6" fill="#6B4423" stroke="none"/>'
    s+=f'<path d="M488,170 q10,10 20,0" stroke-width="3"/>'+dot(492,162,3)+dot(506,162,3)
    s+=sofa().replace('x="120" y="226" width="440"','x="40" y="300" width="290"')
    s+='<rect x="40" y="300" width="290" height="70" rx="22" fill="#FF7A59"/><rect x="30" y="270" width="34" height="110" rx="14" fill="#D9573B"/><rect x="306" y="270" width="34" height="110" rx="14" fill="#D9573B"/>'
    s+=man(180,230,"happy")+'<path d="M170,380 L160,408 M196,380 L210,408"/>'
    s+='<path d="M194,276 L260,240 L330,226"/><path d="M166,276 L130,320"/>'
    s+='<text x="150" y="150" font-family="Arial" font-weight="bold" font-size="26" fill="#141414" stroke="none">That\'s a boot.</text>'
    s+=TAIL; open(OUT+"why-pay-thats-a-boot.svg","w").write(s)

# ---- Fifteenth batch (The Flesh: six bent goods; The Bent Gift: one flesh). Run: python3 tools/draw_illustrations.py images/illustrations/ 15 ----
def batch15(OUT):
    W,H=680,440
    HAIR="#9C6B3C"; SKIN="#FFE3C7"
    def sweat(x,y): return f'<path d="M{x},{y} q-8,12 0,16 q8,-4 0,-16 Z" fill="#4FB3FF" stroke-width="2.5"/>'
    def sparks(lst,col=YEL,w=5): return "".join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{col}" stroke-width="{w}"/>' for a,b,c,d in lst)
    def proud(x,y):
        # head tilted back, eyes shut smugly, nose up
        o=f'<circle cx="{x}" cy="{y}" r="34" fill="#fff"/>'
        o+=f'<path d="M{x-14},{y-8} q6,-5 12,0" stroke-width="3.5"/><path d="M{x+6},{y-10} q6,-5 12,0" stroke-width="3.5"/>'
        o+=f'<path d="M{x+18},{y+2} l14,-10 l-10,14" fill="#fff" stroke-width="3.5"/><path d="M{x-6},{y+16} q10,4 18,-4" stroke-width="3.5"/>'
        return o

    # 1. Pride: drives the wrong way rather than ask; a man holds out a map
    s=head(W,H,"#FFA630")
    s+='<rect x="30" y="330" width="620" height="80" fill="#5A5A6E"/>'
    for x in range(60,640,90): s+=f'<line x1="{x}" y1="370" x2="{x+40}" y2="370" stroke="#fff" stroke-width="5"/>'
    # sign pointing back the way he came
    s+='<line x1="110" y1="330" x2="110" y2="170"/><path d="M60,150 L160,150 L160,200 L60,200 L40,175 Z" fill="#2FB36A"/><path d="M70,175 L140,175 M70,175 l16,-12 M70,175 l16,12" stroke="#fff" stroke-width="6"/>'
    # car heading right
    s+=f'<path d="M260,320 L260,270 Q262,250 290,248 L330,210 Q340,200 360,200 L440,200 Q462,200 474,216 L500,248 L540,250 Q564,252 566,276 L566,320 Z" fill="{RED}"/>'
    s+='<path d="M340,214 L440,214 Q452,214 460,226 L480,248 L320,248 Z" fill="#BFE3FF"/>'
    s+='<circle cx="310" cy="324" r="26" fill="#333"/><circle cx="310" cy="324" r="9" fill="#ccc"/><circle cx="510" cy="324" r="26" fill="#333"/><circle cx="510" cy="324" r="9" fill="#ccc"/>'
    s+=proud(400,222).replace('r="34"','r="26"')
    s+=sweat(372,200)+sweat(430,192)
    # helpful man with map on the sidewalk, right
    s+=man(612,206,"happy","#2FB36A")
    s+='<path d="M608,358 L600,406"/><path d="M624,358 L634,406"/>'
    s+='<path d="M598,250 L572,276"/><rect x="532" y="262" width="52" height="40" fill="#FFF6E5" transform="rotate(-10 558 282)"/><path d="M540,276 l12,10 l12,-8 l12,10" stroke="#FF3B30" stroke-width="3" transform="rotate(-10 558 282)"/>'
    s+=TAIL; open(OUT+"flesh-pride-wont-ask.svg","w").write(s)

    # 2. Greed: alone on a pile of coins, his truck dead, nobody coming
    s=head(W,H,"#7BC8F6")
    s+='<line x1="30" y1="400" x2="650" y2="400"/>'
    s+=f'<path d="M80,400 Q120,250 230,230 Q340,250 380,400 Z" fill="{YEL}"/>'
    for (x,y) in [(150,360),(200,330),(260,350),(230,290),(300,380),(180,385),(320,330)]:
        s+=f'<ellipse cx="{x}" cy="{y}" rx="16" ry="8" fill="#FFB800" stroke-width="3"/>'
    s+=man(230,120,"squeeze")
    s+='<path d="M210,180 Q180,220 214,236"/><path d="M250,180 Q280,220 246,236"/>'
    s+=f'<path d="M206,214 Q230,190 256,214 Q270,260 230,262 Q192,260 206,214 Z" fill="#2FB36A"/><path d="M220,214 l20,0" stroke-width="3"/>'
    s+=f'<ellipse cx="230" cy="238" rx="10" ry="6" fill="{YEL}" stroke-width="3"/>'
    # broken truck
    s+=f'<path d="M430,370 L430,300 L500,300 L520,260 L580,260 L600,300 L620,300 L620,370 Z" fill="#8E5BD6"/>'
    s+='<rect x="530" y="270" width="40" height="28" fill="#BFE3FF"/>'
    s+='<circle cx="470" cy="374" r="22" fill="#333"/><circle cx="590" cy="374" r="22" fill="#333"/>'
    for dx in (450,480,510):
        s+=f'<path d="M{dx},296 c-12,-14 12,-24 0,-40 c-12,-14 12,-24 0,-40" stroke="#fff" stroke-width="8" opacity="0.9"/>'
    s+=f'<path d="M640,240 q-16,-16 -30,0 q-16,-16 -30,0" stroke="{INK}" stroke-width="3"/>'
    s+=TAIL; open(OUT+"flesh-greed-on-the-pile.svg","w").write(s)

    # 3. Envy: scowling over the fence at the neighbor's new truck
    s=head(W,H,"#9AD0FF")
    s+='<rect x="30" y="360" width="620" height="50" fill="#6BCB77" stroke="none"/><line x1="30" y1="410" x2="650" y2="410"/>'
    # neighbor's shiny truck
    s+=f'<path d="M330,340 L330,260 L420,260 L446,212 L530,212 L556,260 L600,262 L600,340 Z" fill="{RED}"/>'
    s+='<rect x="456" y="222" width="70" height="34" fill="#BFE3FF"/><path d="M466,250 l18,-20 M486,250 l14,-16" stroke="#fff" stroke-width="5"/>'
    s+='<circle cx="380" cy="344" r="24" fill="#333"/><circle cx="380" cy="344" r="8" fill="#ccc"/><circle cx="556" cy="344" r="24" fill="#333"/><circle cx="556" cy="344" r="8" fill="#ccc"/>'
    s+=sparks([(340,236,326,222),(360,226,360,206),(612,250,630,240),(610,276,632,280)],"#fff",5)
    # happy neighbor waving
    s+=man(620,140,"happy",YEL)+'<path d="M634,180 L660,130 M606,184 L600,240"/>'
    # fence and the envious man peeking
    s+='<g>'
    s+='<circle cx="190" cy="206" r="40" fill="#C7F05A"/>'
    s+='<path d="M166,196 L186,204 M214,196 L194,204" stroke-width="4.5"/>'+dot(180,212)+dot(200,212)
    s+='</g>'
    for x in range(60,300,40):
        s+=f'<path d="M{x},400 L{x},236 L{x+17},220 L{x+34},236 L{x+34},400 Z" fill="#C98B4F"/>'
    s+='<line x1="50" y1="280" x2="304" y2="280" stroke-width="6"/><line x1="50" y1="360" x2="304" y2="360" stroke-width="6"/>'
    s+=f'<path d="M156,236 q8,-12 16,0" fill="#C7F05A" stroke-width="3.5"/><path d="M208,236 q8,-12 16,0" fill="#C7F05A" stroke-width="3.5"/>'
    s+=TAIL; open(OUT+"flesh-envy-over-the-fence.svg","w").write(s)

    # 4. Anger: a hole in the drywall and an arm in a cast
    s=head(W,H,"#FF8FB1")
    s+='<rect x="30" y="30" width="620" height="340" fill="#FFF6E5" stroke="none"/><line x1="30" y1="370" x2="650" y2="370"/><line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<path d="M420,160 L446,138 L470,150 L496,132 L512,162 L540,170 L524,198 L534,226 L502,228 L486,254 L462,234 L432,242 L430,212 L404,196 Z" fill="#3b2a20"/>'
    s+='<path d="M404,196 L370,190 M446,138 L436,104 M540,170 L578,158 M486,254 L494,290 M534,226 L566,244" stroke-width="3"/>'
    for (x,y) in [(450,400),(472,392),(500,402)]:
        s+=f'<rect x="{x}" y="{y-8}" width="14" height="10" fill="#fff" stroke-width="2.5" transform="rotate(20 {x} {y})"/>'
    s+=man(250,170,"blank")
    s+=sweat(220,140)
    s+='<path d="M246,322 L232,406"/><path d="M262,322 L282,406"/>'
    s+='<path d="M236,216 L214,280 L222,316"/>'
    s+=f'<path d="M232,206 L300,252" stroke="#4FB3FF" stroke-width="6"/><path d="M270,212 L300,252" stroke="#4FB3FF" stroke-width="6"/>'
    s+=f'<rect x="258" y="232" width="84" height="34" rx="14" fill="#fff" transform="rotate(-8 300 250)"/>'
    s+='<path d="M276,240 l4,16 M300,238 l4,16 M322,236 l4,16" stroke-width="2.5"/>'
    s+=f'<rect x="120" y="390" width="40" height="14" rx="4" fill="{INK}"/><rect x="124" y="392" width="32" height="8" fill="{RED}" stroke="none"/>'
    s+=TAIL; open(OUT+"flesh-anger-the-drywall.svg","w").write(s)

    # 5. Sloth: melted into the couch; the kid waits in the doorway with a ball
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="70" y="70" width="140" height="120" fill="#BFE3FF"/><line x1="140" y1="70" x2="140" y2="190"/><line x1="70" y1="130" x2="210" y2="130"/><circle cx="110" cy="100" r="16" fill="#FFA630"/>'
    s+='<rect x="510" y="110" width="120" height="300" fill="#FFF6E5"/>'
    # kid with ball
    s+='<circle cx="570" cy="240" r="24" fill="#fff"/>'+dot(563,236)+dot(578,236)+'<path d="M562,254 q8,-6 16,0" stroke-width="3"/>'
    s+=f'<path d="M556,264 C546,286 548,320 556,336 L586,336 C594,320 594,286 584,264 Z" fill="{RED}"/>'
    s+='<path d="M562,336 L556,404"/><path d="M580,336 L588,404"/>'
    s+=f'<circle cx="572" cy="300" r="20" fill="#FF8FB1"/><path d="M552,300 h40" stroke-width="3"/>'
    s+='<path d="M558,280 L558,300 M586,280 L586,300"/>'
    # couch with melted man
    s+='<rect x="120" y="260" width="330" height="90" rx="26" fill="#5A3E9B"/><rect x="100" y="230" width="40" height="130" rx="16" fill="#7B4FD6"/><rect x="430" y="230" width="40" height="130" rx="16" fill="#7B4FD6"/>'
    s+=f'<path d="M200,300 C200,262 236,250 270,262 L360,286 C380,292 380,318 360,322 L210,330 Z" fill="{SHIRT}"/>'
    s+='<ellipse cx="190" cy="282" rx="36" ry="30" fill="#fff"/>'+dot(182,276)+dot(202,276)+'<path d="M174,273 h16 M194,273 h16" stroke-width="3.5"/><line x1="184" y1="296" x2="198" y2="296" stroke-width="3"/>'
    s+='<path d="M360,318 L430,330 L470,404 M350,322 L412,348 L436,404"/>'
    s+=f'<rect x="262" y="270" width="40" height="22" rx="10" fill="{INK}"/>'
    s+=f'<path d="M300,232 L340,228 L338,270 L304,272 Z" fill="{RED}"/><path d="M312,246 l14,0" stroke="#fff" stroke-width="3"/>'
    s+='<line x1="140" y1="360" x2="140" y2="404"/><line x1="430" y1="360" x2="430" y2="404"/>'
    s+=TAIL; open(OUT+"flesh-sloth-the-couch.svg","w").write(s)

    # 6. Gluttony: a tower of wing bones and a face that tastes nothing
    s=head(W,H,"#6BCB77")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(300,150,"blank")
    s+=f'<path d="M282,176 q-6,8 2,12 M318,174 q8,6 2,12" stroke="#D9573B" stroke-width="5"/>'
    s+='<rect x="80" y="290" width="520" height="24" rx="6" fill="#C98B4F"/><line x1="120" y1="314" x2="120" y2="406"/><line x1="560" y1="314" x2="560" y2="406"/>'
    s+='<ellipse cx="440" cy="288" rx="90" ry="14" fill="#fff"/>'
    def bone(x,y,r):
        return f'<g transform="rotate({r} {x} {y})"><rect x="{x-26}" y="{y-5}" width="52" height="10" rx="5" fill="#FFF6E5" stroke-width="3"/><circle cx="{x-26}" cy="{y-4}" r="5" fill="#FFF6E5" stroke-width="2.5"/><circle cx="{x-26}" cy="{y+4}" r="5" fill="#FFF6E5" stroke-width="2.5"/><circle cx="{x+26}" cy="{y-4}" r="5" fill="#FFF6E5" stroke-width="2.5"/><circle cx="{x+26}" cy="{y+4}" r="5" fill="#FFF6E5" stroke-width="2.5"/></g>'
    rows=[(5,276),(4,256),(4,236),(3,216),(2,196),(1,176)]
    k=0
    for n,y in rows:
        for j in range(n):
            x=440+(j-(n-1)/2)*36
            s+=bone(x,y,[-18,12,-6,22,-25,8][k%6]); k+=1
    s+='<path d="M286,194 L240,250 L262,282"/>'
    s+='<path d="M316,194 L350,236 L330,210"/>'
    s+=f'<path d="M318,190 Q330,170 352,176 Q368,188 356,206 Q340,220 324,212 Z" fill="#D9573B"/>'
    s+=f'<ellipse cx="180" cy="286" rx="50" ry="10" fill="#fff"/><path d="M146,282 Q180,250 214,282 Z" fill="#D9573B"/>'
    s+=TAIL; open(OUT+"flesh-gluttony-the-ninth-wing.svg","w").write(s)

    # 7. The Bent Gift: one flesh. A man and his wife walk hand in hand toward a lit home
    s=head(W,H,"#FF7A59")
    s+=f'<circle cx="560" cy="120" r="52" fill="{YEL}" stroke="none"/>'
    s+='<rect x="30" y="360" width="620" height="50" fill="#2FB36A" stroke="none"/><line x1="30" y1="410" x2="650" y2="410"/>'
    s+=house_front(470,250,150,150).replace("","") if False else ""
    s+='<rect x="440" y="230" width="170" height="140" fill="#FFF6E5"/><path d="M420,236 L525,160 L630,236 Z" fill="#5A3E9B"/>'
    s+=f'<rect x="575" y="168" width="22" height="40" fill="{RED}"/><path d="M586,160 c-10,-12 10,-20 0,-34 c-10,-12 10,-20 0,-34" stroke="#fff" stroke-width="5"/>'
    s+=f'<rect x="505" y="300" width="40" height="70" fill="{RED}"/><rect x="458" y="260" width="34" height="30" fill="{YEL}"/><rect x="560" y="260" width="34" height="30" fill="{YEL}"/>'
    s+='<path d="M380,380 Q460,374 520,372" stroke="#FFF6E5" stroke-width="10" opacity="0.8"/>'
    # him (back three-quarter: just walking right)
    s+=man(200,190,"happy")+'<path d="M194,342 L172,406"/><path d="M212,342 L240,406"/>'
    s+='<path d="M186,236 L166,300"/>'
    # her: hair, dress
    s+=f'<path d="M{310-38},190 C{310-40},140 {310+40},140 {310+36},190 L{310+40},236 L{310-40},236 Z" fill="{HAIR}"/>'
    s+=f'<path d="M{296},228 C{280},260 {270},320 {262},352 L{360},352 C{352},320 {340},260 {326},228 Z" fill="{YEL}"/>'
    s+=f'<circle cx="310" cy="190" r="34" fill="#fff"/><path d="M{310-36},178 C{310-30},148 {310+30},148 {310+34},180 C{310+10},166 {310-16},168 {310-36},178 Z" fill="{HAIR}"/>'
    s+=f'<path d="M298,186 q5,-6 10,0" stroke-width="3.5"/><path d="M314,186 q5,-6 10,0" stroke-width="3.5"/><path d="M302,202 q8,9 16,0" stroke-width="3.5"/>'
    s+='<path d="M296,352 L290,406"/><path d="M324,352 L334,406"/>'
    s+='<path d="M334,240 L360,300"/>'
    # hands joined between them
    s+='<path d="M214,236 L256,282"/><path d="M290,240 L262,282"/><circle cx="259" cy="284" r="9" fill="#fff"/>'
    s+=f'<path d="M250,120 c-10,-14 -30,-4 -20,12 l20,18 l20,-18 c10,-16 -10,-26 -20,-12 Z" fill="{RED}"/>'
    s+=TAIL; open(OUT+"bent-gift-one-flesh.svg","w").write(s)

def heart(x,y,sc=1.0,fill="#FF5FA2",broken=False):
    o=f'<path transform="translate({x},{y}) scale({sc})" d="M0,10 C-20,-14 -40,4 -24,20 L0,40 L24,20 C40,4 20,-14 0,10 Z" fill="{fill}"/>'
    if broken: o+=f'<path transform="translate({x},{y}) scale({sc})" d="M0,10 L-5,20 L4,26 L-2,38" stroke-width="3"/>'
    return o
def batch14(OUT):
    W,H=680,440
    # 1. The World's Lies: a crowded trap is still a trap
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    cols=["#FF7A59","#7B4FD6","#2FB3A8","#FF5FA2","#4F7BFF","#E8A33D","#6BCB77"]
    for i,x in enumerate(range(140,560,70)):
        y=200+(i%2)*14
        s+=man(x,y,"blank",cols[i%7]).replace('r="34"','r="26"')
    s+='<path d="M100,410 L100,140 Q340,40 580,140 L580,410" fill="none" stroke-width="7"/>'
    for x in range(130,580,40):
        top=140-int(80*(1-((x-340)/240)**2)) if abs(x-340)<240 else 140
        s+=f'<line x1="{x}" y1="{top+6}" x2="{x}" y2="410" stroke-width="5"/>'
    s+=f'<rect x="300" y="20" width="80" height="20" rx="6" fill="#999"/><line x1="340" y1="40" x2="340" y2="70" stroke-width="5"/>'
    s+=TAIL; open(OUT+"worlds-lies-crowded-trap.svg","w").write(s)

    # 2. The World's Lies: in nature, pigs eat trash
    s=head(W,H,"#9AD0FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M400,410 L380,240 L560,240 L540,410 Z" fill="#8A93A8"/><rect x="370" y="226" width="200" height="20" rx="6" fill="#6B7280"/>'
    s+='<path d="M420,226 l10,-30 l20,24 M480,226 l6,-40 l16,36 M520,226 q10,-30 24,-6" stroke-width="4" fill="#fff"/>'
    s+='<ellipse cx="240" cy="330" rx="110" ry="66" fill="#FFB3C7"/><circle cx="340" cy="300" r="48" fill="#FFB3C7"/><ellipse cx="376" cy="308" rx="20" ry="16" fill="#FF8FB1"/>'
    s+=dot(370,306,3)+dot(382,306,3)+dot(340,284,4.5)+'<path d="M318,262 L312,238 L332,256 M352,256 L366,234 L364,262" fill="#FFB3C7"/>'
    s+='<path d="M170,390 L166,410 M210,394 L208,410 M270,394 L272,410 M310,390 L314,410" stroke-width="7"/>'
    s+='<path d="M130,316 q-24,-10 -14,-30 q10,10 -6,18" stroke-width="4"/>'
    s+='<path d="M392,330 q20,6 30,-6" stroke-width="4"/><path d="M410,322 l20,-4 l-4,14 Z" fill="#E8A33D"/>'
    s+=TAIL; open(OUT+"worlds-lies-pigs-eat-trash.svg","w").write(s)

    # 3. The World's Lies: a lot of armor for evicting a pipsqueak
    s=head(W,H,"#B388EB")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M200,190 C170,230 170,330 186,360 L254,360 C270,330 270,230 240,190 Z" fill="#C0C6D0"/>'
    s+='<path d="M186,140 C186,96 254,96 254,140 L254,190 L186,190 Z" fill="#C0C6D0"/><line x1="196" y1="150" x2="244" y2="150" stroke-width="6"/><path d="M220,96 q10,-30 30,-34" stroke="'+RED+'" stroke-width="10"/>'
    s+='<path d="M200,360 L190,408 M240,360 L250,408" stroke-width="10" stroke="#9AA1AD"/>'
    s+='<path d="M180,220 L130,260 L120,300" stroke-width="9" stroke="#9AA1AD"/><path d="M260,220 L320,250" stroke-width="9" stroke="#9AA1AD"/>'
    s+=f'<path d="M100,250 L150,250 L150,330 Q125,360 100,330 Z" fill="{SHIRT}"/>'
    s+='<line x1="320" y1="250" x2="470" y2="200" stroke-width="7"/><line x1="330" y1="236" x2="336" y2="268" stroke-width="7"/>'
    for (x1,y1,x2,y2) in [(150,90,136,74),(220,60,220,40),(290,90,304,74)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#4FB3FF" stroke-width="4"/>'
    s+=monster(540,404,"dangle",0.8,stink=True)
    s+=TAIL; open(OUT+"worlds-lies-armor-for-a-pipsqueak.svg","w").write(s)

    # 4. The Lies About Porn: whoever she is, she's somebody's daughter
    s=head(W,H,"#FFA630")
    s+=f'<circle cx="580" cy="80" r="40" fill="{YEL}" stroke="none"/>'
    s+='<rect x="30" y="370" width="620" height="40" fill="#6BCB77" stroke="none"/><line x1="30" y1="370" x2="650" y2="370"/>'
    s+=man(280,160,"happy","#4E7A12")+'<path d="M276,312 L262,370 M294,312 L310,370"/>'
    s+='<path d="M296,206 L330,262 L356,276"/><path d="M266,206 L244,260"/>'
    s+='<circle cx="380" cy="246" r="24" fill="#fff"/><path d="M362,236 q18,-28 36,0" fill="#9C6B3C" stroke-width="3"/>'+'<path d="M374,252 q6,5 12,0" stroke-width="3"/>'+dot(372,244,3)+dot(388,244,3)
    s+='<path d="M366,270 L356,330 L404,330 L394,270 Z" fill="#FF5FA2"/><path d="M370,330 L366,370 M390,330 L394,370"/><path d="M366,282 L356,276"/>'
    s+=heart(330,120,1.0)
    s+=TAIL; open(OUT+"porn-lies-somebodys-daughter.svg","w").write(s)


def batch15(OUT):
    W,H=680,440
    # 1. Good News, Twice: try it tonight (a timer, and the banging comes in waves)
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="30" y="130" width="620" height="16" fill="#FFF6E5"/><line x1="30" y1="130" x2="650" y2="130"/><line x1="30" y1="146" x2="650" y2="146"/>'
    s+=monster(480,130,"bang",0.7)
    s+=f'<path d="M60,90 Q100,40 140,90 T220,90 T300,90" stroke="{RED}" stroke-width="5"/><path d="M300,90 Q330,70 360,90 T420,92" stroke="{RED}" stroke-width="3"/>'
    s+='<rect x="120" y="300" width="160" height="60" rx="20" fill="#7B4FD6"/><rect x="110" y="270" width="30" height="110" rx="12" fill="#5A3E9B"/><rect x="262" y="270" width="30" height="110" rx="12" fill="#5A3E9B"/>'
    s+=man(200,226,"blank")+'<path d="M190,370 L180,408 M214,370 L226,408"/>'
    s+='<path d="M186,272 L170,316"/><path d="M216,272 L252,300 L300,290"/>'
    s+=f'<circle cx="330" cy="280" r="30" fill="#fff"/><line x1="330" y1="280" x2="330" y2="260" stroke-width="4"/><line x1="330" y1="280" x2="344" y2="288" stroke-width="4"/><rect x="322" y="242" width="16" height="8" rx="3" fill="{RED}"/>'
    s+=TAIL; open(OUT+"good-news-try-it-tonight.svg","w").write(s)

    # 2. Good News, Twice: a Friday night, later (asleep, nothing banging)
    s=head(W,H,"#1B2459")
    s+=moon(600,70,20)+stars([(80,60),(170,40),(470,50),(330,30)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+='<rect x="30" y="130" width="620" height="16" fill="#FFF6E5"/>'
    s+='<rect x="400" y="60" width="120" height="70" fill="#3b2a6b"/><path d="M400,60 L400,130" stroke="#fff"/>'
    s+=f'<rect x="150" y="300" width="340" height="50" rx="10" fill="{SHIRT}"/><rect x="130" y="250" width="30" height="160" rx="8" fill="#9C6B3C"/><rect x="480" y="290" width="24" height="120" rx="8" fill="#9C6B3C"/>'
    s+='<rect x="166" y="276" width="80" height="30" rx="12" fill="#fff"/><circle cx="210" cy="276" r="26" fill="#fff"/><path d="M198,272 q5,4 10,0 M214,272 q5,4 10,0" stroke-width="3"/><path d="M204,286 q6,4 12,0" stroke-width="3"/>'
    s+='<rect x="540" y="330" width="70" height="80" fill="#9C6B3C"/>'+clock(535,290)
    for (x,y,f) in [(260,240,22),(290,206,28),(326,168,34)]:
        s+=f'<text x="{x}" y="{y}" font-family="sans-serif" font-weight="bold" font-size="{f}" fill="#fff" stroke="none">z</text>'
    s+=TAIL; open(OUT+"good-news-friday-night-later.svg","w").write(s)

def batch16(OUT):
    W,H=680,440
    # 1. The Other Man on the Screen: outside the window, in the cheap seats
    s=head(W,H,"#1B2459")
    s+=moon(600,60,18)+stars([(80,50),(170,40),(470,40),(330,30)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+=f'<rect x="330" y="120" width="280" height="200" fill="{YEL}"/><line x1="470" y1="120" x2="470" y2="320"/><line x1="330" y1="220" x2="610" y2="220"/>'
    s+='<rect x="320" y="110" width="300" height="220" fill="none" stroke-width="8"/>'
    s+=man(410,180,"happy","#FF7A59").replace('r="34"','r="24"')
    s+='<rect x="120" y="340" width="90" height="12" fill="#FFA630"/><line x1="128" y1="352" x2="128" y2="408"/><line x1="202" y1="352" x2="202" y2="408"/><rect x="120" y="270" width="12" height="80" fill="#FFA630"/>'
    s+=man(170,230,"blank")+'<path d="M160,378 L150,408 M184,378 L196,408"/>'
    s+='<path d="M156,276 L136,320"/><path d="M186,276 L210,320"/>'
    s+=f'<path d="M150,214 q-14,10 -6,26 q10,-8 6,-26 Z" fill="#4FB3FF" stroke-width="2"/>'
    s+=TAIL; open(OUT+"other-man-outside-the-window.svg","w").write(s)

    # 2. The Other Man on the Screen: a hungry man goes out to watch a stranger eat a steak
    s=head(W,H,"#FF8C42")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="330" y="290" width="260" height="16" rx="6" fill="#9C6B3C"/><line x1="350" y1="306" x2="350" y2="408"/><line x1="570" y1="306" x2="570" y2="408"/>'
    s+=man(520,200,"happy","#2FB3A8")+'<path d="M534,246 L520,286"/><path d="M506,246 L470,280"/>'
    s+=plate(450,286,50,11)+'<path d="M418,282 C414,256 486,256 482,282 Z" fill="#B5542B"/>'
    s+=man(180,190,"squeeze")+legs(180,342,14)
    s+='<path d="M166,236 L150,300"/><path d="M196,236 L212,300"/>'
    s+=f'<path d="M210,250 q10,10 0,22" stroke="#4FB3FF" stroke-width="4"/><circle cx="208" cy="282" r="4" fill="#4FB3FF" stroke="none"/>'
    s+='<path d="M150,330 q30,-10 60,0" stroke-width="4"/>'
    s+=TAIL; open(OUT+"other-man-watching-a-stranger-eat.svg","w").write(s)

    # 3. The Men Who Believed It: the money flies into the phone
    s=head(W,H,"#6BCB77")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<rect x="440" y="120" width="120" height="220" rx="18" fill="{INK}"/><rect x="452" y="140" width="96" height="180" rx="6" fill="{GLOW}" stroke="none"/>'
    for i,(x,y,r) in enumerate([(160,260,-20),(220,200,10),(280,150,-15),(340,180,20),(380,130,-10),(250,300,15),(320,250,-25)]):
        s+=f'<g transform="rotate({r} {x} {y})"><rect x="{x-34}" y="{y-18}" width="68" height="36" rx="4" fill="#9BE39B"/><circle cx="{x}" cy="{y}" r="9" fill="none" stroke-width="3"/></g>'
    s+=man(100,200,"squeeze").replace('r="34"','r="30"')+legs(100,352,12)
    s+='<path d="M114,246 L150,250"/><path d="M86,246 L70,300"/>'
    s+=TAIL; open(OUT+"believed-money-into-the-phone.svg","w").write(s)

    # 4. The Men Who Believed It: a stranger can switch her off
    s=head(W,H,"#B388EB")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<rect x="300" y="140" width="110" height="200" rx="16" fill="{INK}"/><rect x="310" y="158" width="90" height="164" rx="6" fill="#555" stroke="none"/>'
    s+='<path d="M355,340 C355,380 470,390 520,370"/><rect x="520" y="356" width="30" height="24" rx="4" fill="#ccc"/><path d="M550,362 l16,0 M550,374 l16,0" stroke-width="4"/>'
    s+=f'<rect x="590" y="330" width="30" height="60" rx="4" fill="#fff"/>'+dot(600,350,3)+dot(610,350,3)
    s+=man(170,200,"squeeze")+'<path d="M166,352 L150,408 M184,352 L200,408"/>'
    s+='<path d="M156,246 L136,300"/><path d="M186,246 L240,270 L296,250"/>'
    s+=f'<path d="M140,190 q-10,10 -4,22 q8,-6 4,-22 Z" fill="#4FB3FF" stroke-width="2"/><path d="M200,190 q10,10 4,22 q-8,-6 -4,-22 Z" fill="#4FB3FF" stroke-width="2"/>'
    s+=TAIL; open(OUT+"believed-switched-off.svg","w").write(s)

def chef_hat(x,y): return f'<path d="M{x-18},{y} L{x-18},{y-16} C{x-34},{y-20} {x-28},{y-44} {x-12},{y-38} C{x-8},{y-54} {x+10},{y-54} {x+12},{y-38} C{x+28},{y-44} {x+34},{y-20} {x+18},{y-16} L{x+18},{y} Z" fill="#fff"/>'
def batch17(OUT):
    W,H=680,440
    # 1. Devil's Data Scientists: a whole kitchen cooking for him, and delivery is free
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="40" y="300" width="330" height="20" rx="6" fill="#ccc"/><line x1="60" y1="320" x2="60" y2="408"/><line x1="350" y1="320" x2="350" y2="408"/>'
    for i,x in enumerate((100,200,300)):
        s+=man(x,190,"happy",["#FF7A59","#2FB3A8","#7B4FD6"][i]).replace('r="34"','r="26"')+chef_hat(x,166)
        s+=plate(x,296,32,8)
    s+=f'<circle cx="470" cy="390" r="18" fill="{INK}"/><circle cx="590" cy="390" r="18" fill="{INK}"/><path d="M460,370 L600,370 L580,330 L500,330 Z" fill="{RED}"/><rect x="560" y="290" width="50" height="40" rx="6" fill="{YEL}"/>'
    s+=monster(530,330,"bang",0.6,stink=False)
    s+=TAIL; open(OUT+"data-scientists-the-kitchen.svg","w").write(s)

    # 2. Devil's Data Scientists: a tired man on his couch, outnumbered by a building of clever people
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="380" y="60" width="240" height="350" fill="#C0C6D0"/>'
    for r in range(5):
        for c in range(3):
            x=400+c*76; y=80+r*62
            s+=f'<rect x="{x}" y="{y}" width="54" height="42" fill="{YEL}"/><circle cx="{x+27}" cy="{y+22}" r="9" fill="#fff" stroke-width="3"/>'
    s+='<rect x="60" y="320" width="230" height="50" rx="18" fill="#7B4FD6"/><rect x="50" y="290" width="30" height="110" rx="12" fill="#5A3E9B"/><rect x="270" y="290" width="30" height="110" rx="12" fill="#5A3E9B"/>'
    s+=man(170,256,"blank")+'<path d="M160,390 L150,408 M184,390 L196,408"/>'
    s+=f'<path d="M184,300 L210,330"/><rect x="204" y="316" width="22" height="34" rx="4" fill="{INK}"/>'
    s+=TAIL; open(OUT+"data-scientists-outnumbered.svg","w").write(s)

    # 4. The Best Liar of All: the salesman with his foot in your door is you
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="280" y="80" width="140" height="330" fill="#5A3E9B"/><path d="M280,80 L230,96 L230,400 L280,410 Z" fill="#7B4FD6"/>'
    s+=man(160,190,"happy")+'<path d="M156,342 L150,408"/><path d="M174,342 L236,400 L262,404"/>'
    s+='<path d="M146,236 L120,290"/><path d="M176,236 L210,260 L232,250"/>'
    s+='<rect x="90" y="270" width="50" height="40" rx="5" fill="#9C6B3C"/>'
    s+=f'<path d="M150,140 L170,140" stroke="{INK}" stroke-width="5"/>'
    s+=man(510,190,"squeeze")+legs(510,342,14)+'<path d="M496,236 L470,290"/><path d="M526,236 L552,290"/>'
    s+=TAIL; open(OUT+"best-liar-foot-in-the-door.svg","w").write(s)

# ---- Batch 18: The Times We Reach for It, In Bed with the Phone, The Lonely Room ----
def bed(x,y,w=420,col="#7B4FD6"):
    o=f'<rect x="{x}" y="{y}" width="{w}" height="46" rx="10" fill="{col}"/><rect x="{x-14}" y="{y-80}" width="24" height="150" rx="8" fill="#9C6B3C"/>'
    o+=f'<line x1="{x+10}" y1="{y+46}" x2="{x+10}" y2="{y+70}"/><line x1="{x+w-10}" y1="{y+46}" x2="{x+w-10}" y2="{y+70}"/>'
    return o
def batch18(OUT):
    W,H=680,440
    # 1. The Little Monster only taps; fear turns the tap into thunder
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=monster(150,404,"bang",0.55,stink=False)
    for (x1,y1,x2,y2) in [(112,404,104,396),(188,404,196,396)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="3"/>'
    s+=man(460,190,"squeeze")+legs(460,340,14)+'<path d="M446,236 L420,200 L430,170"/><path d="M476,236 L502,200 L492,170"/>'
    s+='<path d="M330,110 C300,110 300,60 340,62 C350,24 410,24 420,52 C440,24 500,30 500,60 C540,56 560,110 520,112 Z" fill="#4A4F63"/>'
    for (x,y) in [(360,112),(450,112)]:
        s+=f'<path d="M{x},{y} L{x-14},{y+30} L{x+2},{y+30} L{x-10},{y+58}" stroke="{YEL}" stroke-width="7"/>'
    s+='<path d="M200,380 q60,-120 200,-260" stroke-dasharray="4 14" stroke-width="4"/>'
    s+=TAIL; open(OUT+"times-tap-into-thunder.svg","w").write(s)

    # 2. Two loads: the day's trouble in his arms, the monster banging on his head
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(300,200,"squeeze")+legs(300,350,22)
    s+='<rect x="300" y="250" width="150" height="100" rx="6" fill="#C9965E"/>'
    s+='<rect x="320" y="266" width="60" height="38" fill="#fff" stroke-width="4"/><path d="M320,266 L350,288 L380,266" stroke-width="4"/>'
    s+=f'<rect x="392" y="262" width="40" height="52" fill="#fff" stroke-width="4" transform="rotate(8 412 288)"/><line x1="400" y1="276" x2="424" y2="280" stroke="{RED}" stroke-width="4"/><line x1="398" y1="290" x2="420" y2="294" stroke-width="3"/>'
    s+='<path d="M286,240 L300,290 L310,300"/><path d="M316,240 L340,276"/>'
    s+=monster(300,168,"bang",0.55,stink=False)
    for (x1,y1,x2,y2) in [(266,166,254,158),(334,166,346,158)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="4"/>'
    s+=f'<path d="M230,230 q-6,10 0,14 q6,-4 0,-14 Z" fill="#4FB3FF" stroke-width="2.5"/>'
    s+=TAIL; open(OUT+"times-two-loads.svg","w").write(s)

    # 3. The phone is in his hand before his head hits the pillow
    s=head(W,H,"#1B2459")
    s+=moon(590,70,18)+stars([(80,60),(160,110),(470,50),(640,150),(300,40)])
    s+=bed(130,300)
    s+='<ellipse cx="190" cy="290" rx="52" ry="18" fill="#fff"/>'
    s+='<path d="M230,300 C260,250 470,250 540,300 Z" fill="#FF8FB1"/>'
    s+='<circle cx="200" cy="262" r="30" fill="#fff"/>'+dot(206,252)+dot(218,256)+'<line x1="202" y1="276" x2="214" y2="276" stroke-width="3.5"/>'
    s+=f'<ellipse cx="260" cy="200" rx="56" ry="34" fill="{GLOW}" stroke="none" opacity="0.8"/>'
    s+=f'<path d="M262,280 L274,232 L262,214"/><rect x="246" y="186" width="30" height="46" rx="5" fill="{INK}" transform="rotate(-20 262 210)"/>'
    s+=clock(560,250)
    s+=TAIL; open(OUT+"bed-phone-before-the-pillow.svg","w").write(s)

    # 4. Give a man a dead engine to rebuild and he isn't bored for days
    s=head(W,H,"#FF7A59")
    s+=f'<circle cx="590" cy="70" r="28" fill="{YEL}"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="320" y="260" width="200" height="130" rx="10" fill="#A7AFBD"/>'
    for i in range(3): s+=f'<rect x="{340+i*60}" y="222" width="44" height="40" rx="6" fill="#C0C6D0"/>'
    s+='<line x1="330" y1="390" x2="330" y2="408"/><line x1="510" y1="390" x2="510" y2="408"/>'
    s+='<circle cx="420" cy="326" r="26" fill="#C0C6D0"/><circle cx="420" cy="326" r="8" fill="#fff"/>'
    s+=man(200,174,"happy","#2FB3A8")+legs(200,324,16)
    s+='<path d="M186,220 L170,290"/><path d="M216,220 L270,250 L318,236"/>'
    s+=f'<path d="M312,224 l18,0 l6,8 l-6,8 l-18,0" fill="#fff" stroke-width="4"/>'
    s+=f'<circle cx="560" cy="400" r="10" fill="#fff"/><rect x="572" y="388" width="34" height="14" rx="3" fill="#C0C6D0"/>'
    for (x1,y1,x2,y2) in [(250,120,262,104),(150,126,138,110),(200,110,200,92)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"bed-engine-never-bored.svg","w").write(s)

    # 5. "It relaxes me": ear to the locked door, one eye on the stairs
    s=head(W,H,"#9BD13A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="400" y="90" width="150" height="320" fill="#5A3E9B"/>'+dot(420,260,6).replace(INK,YEL)
    s+=f'<rect x="410" y="210" width="26" height="22" rx="4" fill="{YEL}"/><path d="M414,210 q9,-22 18,0" stroke-width="4"/>'
    s+=man(360,190,"squeeze")
    s+='<path d="M354,340 L326,400 L310,406"/><path d="M374,340 L396,396 L412,394"/>'
    s+='<path d="M346,236 L300,300 L290,280"/><path d="M376,236 L396,214"/>'
    s+=f'<path d="M320,150 q-6,10 0,14 q6,-4 0,-14 Z" fill="#4FB3FF" stroke-width="2.5"/>'
    s+='<path d="M60,410 L60,370 L110,370 L110,330 L160,330 L160,290 L210,290"/>'
    s+=TAIL; open(OUT+"bed-not-relaxed.svg","w").write(s)

    # 6. The perfect end to the day is a debt collector at the door
    s=head(W,H,"#7B4FD6")
    s+=moon(600,70,18)+stars([(80,60),(160,110),(470,50)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+=house_front(70,170,250,240,"#FFF6E5","#FF5A5F")
    s+='<rect x="200" y="260" width="80" height="150" fill="#5A3E9B"/><path d="M200,260 L176,274 L176,404 L200,410 Z" fill="#FFF6E5"/>'
    s+='<circle cx="226" cy="300" r="16" fill="#fff"/>'+dot(222,296)+dot(232,296)+'<path d="M222,310 q4,-3 8,0" stroke-width="3"/>'
    s+=monster(420,404,"dangle",0.9,stink=False)
    s+=f'<path d="M396,350 L436,350 L432,336 L400,336 Z" fill="{INK}"/><rect x="390" y="348" width="52" height="6" rx="3" fill="{INK}"/>'
    s+='<path d="M450,378 L480,330"/><path d="M470,300 L520,296 L536,404 L506,410 Z" fill="#fff"/>'
    for i in range(6): s+=f'<line x1="{486+i*2}" y1="{318+i*14}" x2="{514+i*2}" y2="{316+i*14}" stroke-width="3"/>'
    s+=f'<line x1="494" y1="396" x2="526" y2="394" stroke="{RED}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"bed-debt-collector.svg","w").write(s)

    # 7. Sleeping the way he did as a boy
    s=head(W,H,"#2B3A8F")
    s+=moon(560,80,26)+stars([(80,60),(160,110),(470,50),(640,150),(300,40),(380,90)])
    s+=bed(130,300,420,"#2FB3A8")
    s+='<ellipse cx="190" cy="290" rx="52" ry="18" fill="#fff"/>'
    s+='<path d="M230,300 C260,240 480,240 550,300 Z" fill="#FFD23F"/>'
    s+='<circle cx="200" cy="262" r="30" fill="#fff"/><path d="M196,254 q5,5 10,0" stroke-width="3.5"/><path d="M212,258 q5,5 10,0" stroke-width="3.5"/><path d="M200,274 q7,6 14,0" stroke-width="3.5"/>'
    s+='<rect x="580" y="300" width="60" height="110" rx="6" fill="#9C6B3C"/>'
    s+=f'<rect x="590" y="288" width="40" height="12" rx="3" fill="{INK}"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+=TAIL; open(OUT+"bed-sleeping-like-a-boy.svg","w").write(s)

    # 8. Loneliness is a hunger for people, and the habit feeds it a photograph
    s=head(W,H,"#C0C6D0")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="260" y="300" width="300" height="18" rx="6" fill="#9C6B3C"/><line x1="280" y1="318" x2="280" y2="408"/><line x1="540" y1="318" x2="540" y2="408"/>'
    s+=man(200,206,"blank")+'<path d="M196,356 L196,408"/><path d="M214,356 L240,408"/>'
    s+='<rect x="150" y="356" width="90" height="14" rx="5" fill="#9C6B3C"/>'
    s+=plate(330,298,40,9)
    s+='<path d="M214,250 L290,236"/><rect x="286" y="170" width="96" height="76" rx="4" fill="#9C6B3C"/><rect x="296" y="180" width="76" height="56" fill="#FFF6E5" stroke-width="3"/>'
    for i,c in enumerate(("#FF7A59","#2FB3A8","#FFD23F")):
        x=312+i*22; s+=f'<circle cx="{x}" cy="204" r="8" fill="#fff" stroke-width="3"/><path d="M{x-9},234 q9,-22 18,0" fill="{c}" stroke-width="3"/>'
    for x in (440,510):
        s+=f'<path d="M{x},298 L{x},210 M{x},258 L{x+40},258 L{x+40},298" stroke="#8A8F9C"/>'
    s+=TAIL; open(OUT+"lonely-a-photograph.svg","w").write(s)

    # 9. A secret is a wall, and you're building it yourself
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    for r in range(6):
        n=4 if r<5 else 2
        for c in range(n):
            x=300+(c*30)-(15 if r%2 else 0); y=380-r*30
            if x<285: continue
            s+=f'<rect x="{max(x,285)}" y="{y}" width="30" height="30" fill="#FF5A5F" stroke-width="3.5"/>'
    s+=man(180,174,"flat")+legs(180,324,16)
    s+='<path d="M166,220 L150,290"/><path d="M196,220 L246,206 L270,196"/>'
    s+=f'<rect x="262" y="178" width="34" height="26" fill="#FF5A5F" stroke-width="3.5"/>'
    s+=man(500,190,"happy","#FF8FB1")+legs(500,340,14)+'<path d="M516,236 L556,186"/><path d="M484,236 L470,290"/>'
    s+=f'<circle cx="590" cy="300" r="22" fill="#fff"/>'+dot(584,296)+dot(596,296)+'<path d="M584,308 q6,5 12,0" stroke-width="3"/>'
    s+='<path d="M576,320 C566,340 566,370 578,382 L604,382 C612,370 612,340 602,320 Z" fill="#2FB3A8"/><path d="M584,382 L582,408"/><path d="M598,382 L602,408"/><path d="M602,330 L618,300"/>'
    s+=TAIL; open(OUT+"lonely-the-wall.svg","w").write(s)

# ---- Batch 19: What Am I Giving Up?, Getting Your Time Back ----
def batch19(OUT):
    W,H=680,440
    # 1. The habit doesn't fill a hole, it digs one
    s=head(W,H,"#7FD3FF")
    s+='<rect x="30" y="120" width="190" height="290" fill="#9C6B3C" stroke="none"/><rect x="460" y="120" width="190" height="290" fill="#9C6B3C" stroke="none"/>'
    s+='<path d="M30,120 L220,120 L220,410 M460,410 L460,120 L650,120"/><line x1="220" y1="410" x2="460" y2="410"/>'
    s+='<path d="M490,120 C510,60 610,60 630,120 Z" fill="#C9965E"/>'
    s+=man(330,174,"blank")+legs(330,324,16)
    s+='<path d="M316,220 L300,280"/><path d="M346,220 L380,270"/>'
    s+=f'<line x1="300" y1="250" x2="410" y2="340" stroke-width="6"/><rect x="396" y="328" width="34" height="46" rx="5" fill="{INK}" transform="rotate(40 413 351)"/>'
    s+=TAIL; open(OUT+"giving-up-digging-the-hole.svg","w").write(s)

    # 2. Slipping upstairs with the phone during the family dinner
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M330,410 L330,380 L370,380 L370,350 L410,350 L410,320 L450,320 L450,290 L490,290 L490,260 L530,260 L530,230 L650,230"/>'
    s+='<rect x="40" y="320" width="230" height="16" rx="5" fill="#9C6B3C"/><line x1="60" y1="336" x2="60" y2="408"/><line x1="250" y1="336" x2="250" y2="408"/>'
    for i,(x,c) in enumerate([(80,"#FF7A59"),(155,"#2FB3A8"),(230,"#FF8FB1")]):
        s+=f'<circle cx="{x}" cy="262" r="22" fill="#fff"/><path d="M{x-8},258 q4,-4 8,0" stroke-width="3"/><path d="M{x+4},258 q4,-4 8,0" stroke-width="3"/><path d="M{x-6},270 q7,6 14,0" stroke-width="3"/>'
        s+=f'<path d="M{x-16},286 C{x-24},300 {x-22},316 {x-18},320 L{x+18},320 C{x+22},316 {x+24},300 {x+16},286 Z" fill="{c}"/>'
        s+=plate(x,318,22,6)
    s+=man(470,104,"squeeze")
    s+='<path d="M466,254 L440,318"/><path d="M484,254 L506,258 L508,288"/>'
    s+=f'<path d="M456,150 L430,190"/><path d="M486,150 L520,180"/><rect x="514" y="166" width="20" height="30" rx="4" fill="{INK}"/>'
    s+=TAIL; open(OUT+"giving-up-slipping-upstairs.svg","w").write(s)

    # 3. He looks at the tube of cream and wonders how he ever thought it was medicine
    s=head(W,H,"#9BD13A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(260,174,"happy")+legs(260,324,16)
    s+='<path d="M246,220 L226,170 L232,146"/><path d="M276,220 L330,250 L390,260"/>'
    s+='<path d="M430,300 L520,300 L508,408 L442,408 Z" fill="#C0C6D0"/><line x1="460" y1="320" x2="456" y2="392"/><line x1="490" y1="320" x2="494" y2="392"/>'
    s+=f'<path d="M440,290 L470,236 L486,244 L458,298 Z" fill="#fff"/><path d="M470,236 L486,244 L494,228 L478,222 Z" fill="{RED}"/>'
    for (x1,y1,x2,y2) in [(406,256,426,246),(410,272,430,272)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="4"/>'
    for (x1,y1,x2,y2) in [(190,140,174,128),(200,110,192,92),(320,120,334,104)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"giving-up-cream-in-the-bin.svg","w").write(s)

    # 4. He keeps his eyes off the scales
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<line x1="440" y1="130" x2="440" y2="400"/><rect x="390" y="396" width="100" height="14" rx="4" fill="#9C6B3C"/>'
    s+='<line x1="340" y1="90" x2="540" y2="170" stroke-width="7"/><circle cx="440" cy="130" r="9" fill="#9C6B3C"/>'
    s+='<line x1="340" y1="90" x2="320" y2="160"/><line x1="340" y1="90" x2="360" y2="160"/><path d="M300,160 L380,160 Q340,186 300,160 Z" fill="#fff"/>'
    s+='<line x1="540" y1="170" x2="510" y2="300"/><line x1="540" y1="170" x2="570" y2="300"/><path d="M480,300 L600,300 Q540,340 480,300 Z" fill="#fff"/>'
    for i,(x,y,c) in enumerate([(515,276,"#C0C6D0"),(545,268,"#9C6B3C"),(570,282,"#C0C6D0"),(530,252,"#FF7A59")]):
        s+=f'<rect x="{x-14}" y="{y-12}" width="28" height="24" rx="4" fill="{c}" stroke-width="3.5"/>'
    s+=f'<circle cx="340" cy="150" r="8" fill="{LIME}" stroke-width="3"/>'
    s+=man(170,174,"squeeze")+legs(170,324,16)
    s+='<path d="M156,220 L196,262"/><path d="M186,220 L146,262"/>'
    s+='<path d="M120,150 q-10,-14 0,-28 M110,160 q-16,-20 0,-44" stroke-width="4"/>'
    s+=TAIL; open(OUT+"time-eyes-off-the-scales.svg","w").write(s)

    # 5. The drawer of half-started projects
    s=head(W,H,"#FF7A59")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="200" y="200" width="280" height="210" fill="#9C6B3C"/><rect x="190" y="160" width="300" height="70" fill="#C9965E"/>'
    s+='<line x1="200" y1="300" x2="480" y2="300"/><circle cx="340" cy="350" r="8" fill="#fff"/>'
    s+='<path d="M230,170 L250,70 L274,74 L258,172" fill="#FFD23F"/><circle cx="262" cy="60" r="14" fill="#FFD23F"/>'
    s+='<rect x="290" y="110" width="70" height="60" fill="#2F6BFF" transform="rotate(-10 325 140)"/><line x1="300" y1="130" x2="346" y2="122" stroke="#fff" stroke-width="3"/>'
    s+='<path d="M380,170 L392,90 L440,96 L430,172 Z" fill="#fff"/><line x1="398" y1="112" x2="430" y2="116" stroke-width="3"/><line x1="396" y1="130" x2="424" y2="134" stroke-width="3"/>'
    s+=f'<path d="M444,170 l14,-60 l16,4 l-14,60" fill="#C0C6D0"/><path d="M458,110 l6,-14 l8,2 l-2,14" fill="{RED}"/>'
    s+=TAIL; open(OUT+"time-drawer-of-projects.svg","w").write(s)

    # 6. Redeeming the time: buying back the pawned watch
    s=head(W,H,"#2FB3A8")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="340" y="260" width="300" height="150" fill="#9C6B3C"/><rect x="330" y="246" width="320" height="20" fill="#C9965E"/>'
    s+=man(530,110,"flat","#7B4FD6")+'<path d="M516,156 L490,230"/>'
    s+=man(220,174,"happy")+legs(220,324,16)
    s+='<path d="M236,220 L310,236 L380,226"/><path d="M206,220 L190,290"/>'
    s+=f'<circle cx="420" cy="214" r="26" fill="{YEL}"/><circle cx="420" cy="214" r="18" fill="#fff" stroke-width="3"/><path d="M420,202 L420,214 L430,220" stroke-width="3.5"/><path d="M420,188 L420,176 M412,176 L428,176"/>'
    s+=f'<path d="M490,230 L446,222"/>'
    for (x1,y1,x2,y2) in [(380,170,370,154),(420,160,420,142),(460,170,470,154)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"time-buying-back-the-watch.svg","w").write(s)

# ---- Batch 20: What It's Doing to You ----
def bush(x,y,r=50,col="#2FB3A8"):
    return f'<path d="M{x-r},{y} C{x-r-20},{y-50} {x-r/2},{y-90} {x},{y-80} C{x+r/2},{y-100} {x+r+20},{y-50} {x+r},{y} Z" fill="{col}"/>'
def batch20(OUT):
    W,H=680,440
    # 1. Your drive: coffee, the list, good intentions, and nothing behind them
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="300" y="300" width="300" height="16" rx="5" fill="#9C6B3C"/><line x1="320" y1="316" x2="320" y2="408"/><line x1="580" y1="316" x2="580" y2="408"/>'
    s+=man(230,206,"blank")+'<path d="M226,356 L226,408"/><path d="M244,356 L280,408"/><rect x="180" y="356" width="90" height="14" rx="5" fill="#9C6B3C"/>'
    s+='<path d="M246,250 L300,290 L340,290"/>'
    s+='<rect x="350" y="260" width="30" height="38" rx="4" fill="#fff"/><path d="M380,270 q14,6 0,16"/><path d="M358,250 q-6,-10 0,-18 M370,250 q-6,-10 0,-18" stroke-width="3"/>'
    s+='<rect x="420" y="276" width="70" height="24" fill="#fff" stroke-width="3.5"/>'
    for i in range(3): s+=f'<line x1="{400+i*0}" y1="0" x2="0" y2="0" stroke="none"/>'
    s+='<rect x="160" y="80" width="140" height="64" rx="10" fill="#fff"/><rect x="300" y="98" width="14" height="28" rx="4" fill="#fff"/>'
    s+=f'<rect x="172" y="92" width="22" height="40" rx="3" fill="{RED}" stroke="none"/>'
    s+=TAIL; open(OUT+"doing-drive-low-battery.svg","w").write(s)

    # 2. Your focus: walking out of a fog he didn't know he was in
    s=head(W,H,"#7FD3FF")
    s+=f'<circle cx="590" cy="70" r="28" fill="{YEL}"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M20,20 L330,20 C380,60 300,120 360,170 C300,220 380,280 330,330 C380,370 320,400 340,420 L20,420 Z" fill="#C0C6D0" stroke="none" opacity="0.92"/>'
    s+=man(380,174,"happy")+'<path d="M376,324 L350,408"/><path d="M394,324 L430,404"/><path d="M366,220 L340,280"/><path d="M396,220 L430,270"/>'
    for (x1,y1,x2,y2) in [(430,130,446,118),(380,112,380,94),(330,130,316,118)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"doing-out-of-the-fog.svg","w").write(s)

    # 3. Your confidence: studying his shoes while the room talks
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(420,174,"happy","#2FB3A8")+legs(420,324,14)+'<path d="M406,220 L390,290"/><path d="M436,220 L470,270"/>'
    s+=man(540,174,"happy","#FF7A59")+legs(540,324,14)+'<path d="M526,220 L490,260"/><path d="M556,220 L572,290"/>'
    s+='<g transform="rotate(22 150 330)">'+man(150,190,"blank")+'</g>'
    s+='<path d="M130,340 L120,408"/><path d="M150,340 L160,408"/>'
    s+='<path d="M120,230 L130,300"/><path d="M176,236 L170,300"/>'
    s+=TAIL; open(OUT+"doing-studying-his-shoes.svg","w").write(s)

    # 4. Adam crouching among the trees, hiding unasked
    s=head(W,H,"#9BD13A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=tree(140,410)+tree(560,410,fruit=False)
    s+='<circle cx="350" cy="320" r="30" fill="#fff"/>'+dot(358,314)+dot(370,314)+'<path d="M356,334 q6,-4 12,0" stroke-width="3"/>'
    s+=bush(340,410,90,"#2FB3A8")
    s+=f'<path d="M300,340 q10,-30 30,-20 q-6,20 -30,20 Z" fill="{LIME}"/>'
    s+=TAIL; open(OUT+"doing-adam-hiding.svg","w").write(s)

    # 5. A foot from his wife and a hundred miles away
    s=head(W,H,"#2B3A8F")
    s+=moon(590,70,18)+stars([(80,60),(160,110),(470,50),(300,40)])
    s+=bed(110,300,460,"#7B4FD6")
    s+='<ellipse cx="170" cy="290" rx="46" ry="16" fill="#fff"/><ellipse cx="520" cy="290" rx="46" ry="16" fill="#fff"/>'
    s+='<path d="M200,300 C220,250 320,250 330,300 Z" fill="#FF8FB1"/><path d="M360,300 C370,250 470,250 490,300 Z" fill="#FFD23F"/>'
    s+='<circle cx="170" cy="262" r="28" fill="#fff"/><path d="M178,256 q5,4 10,0" stroke-width="3"/><path d="M168,272 q6,-3 12,0" stroke-width="3"/>'
    s+='<circle cx="520" cy="262" r="28" fill="#fff"/>'+dot(508,256)+'<line x1="502" y1="272" x2="514" y2="272" stroke-width="3"/>'
    s+='<path d="M318,240 L372,240 L360,270 L376,300 L356,330 L366,372 L326,372 L334,330 L314,300 L330,270 Z" fill="#2B3A8F" stroke="none"/><path d="M330,270 L314,300 L334,330 L326,372"/><path d="M360,270 L376,300 L356,330 L366,372"/>'
    s+=TAIL; open(OUT+"doing-a-hundred-miles-away.svg","w").write(s)

# ---- Batch 21: What It Does to Your Body, Both Sides of the Rope ----
def ghost(x,y,sc=1.0,col="#4A4F63"):
    o=f'<g transform="translate({x},{y}) scale({sc})">'
    o+=f'<path d="M-30,0 L-30,-60 C-30,-100 30,-100 30,-60 L30,0 L20,-10 L10,0 L0,-10 L-10,0 L-20,-10 Z" fill="{col}"/>'
    o+='<circle cx="-10" cy="-62" r="7" fill="#fff" stroke-width="3"/><circle cx="10" cy="-62" r="7" fill="#fff" stroke-width="3"/>'+dot(-10,-60,3)+dot(10,-60,3)
    o+='<ellipse cx="0" cy="-38" rx="6" ry="8" fill="#141414"/>'
    return o+'</g>'
def batch21(OUT):
    W,H=680,440
    # 1. Rolling out of bed like a sack of wet sand
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=bed(120,300,380,"#2FB3A8")
    s+='<ellipse cx="180" cy="290" rx="46" ry="16" fill="#fff"/><path d="M220,300 C240,264 440,264 500,300 Z" fill="#FF8FB1"/>'
    s+='<path d="M500,330 C520,300 590,300 610,340 C630,380 610,410 560,410 C510,410 480,390 500,330 Z" fill="#C9965E"/>'
    s+='<path d="M540,318 q20,-10 40,0" stroke-width="3.5"/>'
    s+='<circle cx="560" cy="358" r="22" fill="#fff"/><path d="M548,354 q5,4 10,0" stroke-width="3"/><path d="M562,354 q5,4 10,0" stroke-width="3"/><line x1="552" y1="368" x2="566" y2="368" stroke-width="3"/>'
    s+=clock(580,250)
    s+=f'<circle cx="620" cy="80" r="26" fill="#fff" stroke="none" opacity="0.6"/>'
    s+=TAIL; open(OUT+"body-sack-of-wet-sand.svg","w").write(s)

    # 2. Salting the food a little heavier every year
    s=head(W,H,"#FF7A59")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="260" y="300" width="340" height="16" rx="5" fill="#9C6B3C"/><line x1="280" y1="316" x2="280" y2="408"/><line x1="580" y1="316" x2="580" y2="408"/>'
    s+=man(200,206,"blank")+'<path d="M196,356 L196,408"/><path d="M214,356 L250,408"/><rect x="150" y="356" width="90" height="14" rx="5" fill="#9C6B3C"/>'
    s+=plate(400,296,60,12)+'<path d="M370,292 C380,270 420,270 430,292 Z" fill="#9BD13A"/>'
    s+='<path d="M380,286 L388,280 M400,282 L406,276 M416,288 L422,282 M392,292 L398,286 M410,276 L416,270" stroke="#fff" stroke-width="4"/>'
    s+='<path d="M380,286 L388,280 M400,282 L406,276 M416,288 L422,282" stroke="#fff"/>'
    s+='<path d="M216,250 L290,220 L340,200"/>'
    s+='<g transform="rotate(150 360 190)"><rect x="344" y="160" width="32" height="50" rx="8" fill="#fff"/><path d="M344,170 C344,150 376,150 376,170" fill="#C0C6D0"/></g>'
    for (x,y) in [(372,222),(384,240),(366,252),(392,262),(378,272),(400,232)]: s+=dot(x,y,3).replace("#141414","#fff")
    s+=f'<path d="M150,180 q-4,-10 0,-16" stroke-width="3"/>'
    s+=TAIL; open(OUT+"body-salting-the-food.svg","w").write(s)

    # 3. A body that learned one thing can learn another: a sprout coming back through the cracked ground
    s=head(W,H,"#7FD3FF")
    s+=f'<circle cx="590" cy="70" r="28" fill="{YEL}"/>'
    s+='<rect x="30" y="330" width="620" height="80" fill="#9C6B3C" stroke="none"/><line x1="30" y1="330" x2="650" y2="330"/>'
    s+='<path d="M300,330 L310,360 L296,380 M360,330 L352,364 L368,390" stroke-width="4"/>'
    s+='<path d="M330,330 C330,280 336,240 330,200"/>'
    s+='<path d="M332,260 C300,250 280,230 278,210 C306,212 326,232 332,260 Z" fill="#9BD13A"/><path d="M330,230 C360,214 384,214 394,196 C366,190 340,206 330,230 Z" fill="#9BD13A"/>'
    s+='<path d="M330,200 C316,180 318,160 330,150 C342,160 344,180 330,200 Z" fill="#9BD13A"/>'
    s+=man(150,154,"happy")+legs(150,304,12).replace('86','26')
    s+='<path d="M136,200 L120,260"/><path d="M166,200 L210,240 L230,280"/><path d="M226,276 L250,300 L236,312 L218,290 Z" fill="#2F6BFF"/>'
    for (x,y) in [(244,316),(254,326),(236,328)]: s+=f'<circle cx="{x}" cy="{y}" r="4" fill="#4FB3FF" stroke="none"/>'
    s+=TAIL; open(OUT+"body-it-mends.svg","w").write(s)

    # 4. Both sides of the rope: fear on both teams
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    for x in (90,170): s+=ghost(x,404,1.0)
    for x in (510,590): s+=ghost(x,404,1.0,"#5A3E9B")
    s+=man(340,174,"squeeze")+legs(340,324,22)
    s+='<path d="M326,220 L280,270"/><path d="M356,220 L404,270"/>'
    for (a,b) in [("90,350","280,270"),("404,270","590,350")]:
        s+=f'<path d="M{a} L{b}" stroke="#C9965E" stroke-width="12"/><path d="M{a} L{b}" stroke-width="2"/>'

    s+=TAIL; open(OUT+"rope-fear-on-both-teams.svg","w").write(s)

    # 5. The shadow that goes wherever he goes
    s=head(W,H,"#9BD13A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<g opacity="0.75" fill="#3A3F50" stroke="none"><circle cx="230" cy="150" r="42"/><path d="M196,190 C176,230 176,300 192,340 L262,340 C276,300 274,230 256,190 Z"/><path d="M200,330 L176,410 L196,410 L222,340 Z M246,330 L270,410 L290,410 L262,330 Z"/></g>'
    s+=man(300,174,"happy","#2FB3A8")+'<path d="M296,324 L270,408"/><path d="M314,324 L350,404"/>'
    s+='<path d="M286,220 L260,280"/><path d="M316,220 L360,240 L380,220"/>'
    s+=man(480,174,"happy","#FF7A59")+legs(480,324,14)+'<path d="M466,220 L430,240"/><path d="M496,220 L520,280"/>'
    s+=TAIL; open(OUT+"rope-the-shadow.svg","w").write(s)

    # 6. One ordinary afternoon the shadow's gone
    s=head(W,H,"#7FD3FF")
    s+=f'<circle cx="560" cy="80" r="34" fill="{YEL}"/>'
    for i in range(8):
        import math
        a=i*math.pi/4; s+=f'<line x1="{560+44*math.cos(a):.0f}" y1="{80+44*math.sin(a):.0f}" x2="{560+60*math.cos(a):.0f}" y2="{80+60*math.sin(a):.0f}" stroke="{YEL}" stroke-width="5"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(300,174,"happy")+legs(300,324,18)
    s+='<path d="M286,220 L250,170"/><path d="M316,220 L350,170"/>'
    s+='<ellipse cx="310" cy="412" rx="50" ry="6" fill="#141414" stroke="none" opacity="0.25"/>'
    s+=TAIL; open(OUT+"rope-shadow-gone.svg","w").write(s)

# ---- Batch 22: Can You Be Trusted?, A City Without Walls ----
def lamb(x,y,sc=1.0):
    o=f'<g transform="translate({x},{y}) scale({sc})">'
    o+='<path d="M-40,-20 C-50,-50 -20,-64 0,-56 C20,-66 50,-50 40,-20 C50,0 20,10 0,4 C-20,10 -50,0 -40,-20 Z" fill="#fff"/>'
    o+='<line x1="-24" y1="2" x2="-26" y2="26"/><line x1="20" y1="2" x2="22" y2="26"/>'
    o+='<ellipse cx="46" cy="-42" rx="16" ry="13" fill="#3A3F50"/>'+dot(50,-45,3).replace("#141414","#fff")
    return o+'</g>'
def batch22(OUT):
    W,H=680,440
    # 1. A man whose yes is worth something: they rest their weight on it
    s=head(W,H,"#9BD13A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(340,174,"happy")+legs(340,324,16)
    s+='<circle cx="340" cy="96" r="22" fill="#fff"/><path d="M332,92 q4,-4 8,0" stroke-width="3"/><path d="M344,92 q4,-4 8,0" stroke-width="3"/><path d="M332,104 q8,6 16,0" stroke-width="3"/>'
    s+='<path d="M328,116 C324,128 326,140 330,146 L350,146 C354,140 356,128 352,116 Z" fill="#7B4FD6"/>'
    s+='<path d="M332,142 L300,150 L296,170"/><path d="M348,142 L380,150 L384,170"/>'
    s+='<path d="M326,212 L298,168"/><path d="M356,212 L384,168"/>'
    s+=man(470,184,"happy","#FF8FB1")+legs(470,334,10).replace('86','76')
    s+='<path d="M456,230 L380,250"/>'
    s+=man(210,234,"happy","#FFD23F").replace('r="34"','r="24"')
    s+='<path d="M206,384 L200,408"/><path d="M220,384 L226,408"/><path d="M226,270 L324,250"/>'
    s+=TAIL; open(OUT+"trusted-they-lean-on-him.svg","w").write(s)

    # 2. A city without walls: whatever shows up walks in
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="380" y="250" width="70" height="160" fill="#FFF6E5"/><path d="M370,250 L415,200 L460,250 Z" fill="#FF5A5F"/>'
    s+='<rect x="460" y="290" width="90" height="120" fill="#FFF6E5"/><path d="M450,290 L505,240 L560,290 Z" fill="#FF7A59"/>'
    s+='<rect x="560" y="210" width="60" height="200" fill="#FFF6E5"/><path d="M556,210 C556,160 624,160 624,210 Z" fill="#FFD23F"/>'
    s+='<rect x="400" y="360" width="26" height="50" fill="#5A3E9B"/><rect x="490" y="350" width="30" height="60" fill="#5A3E9B"/>'
    for (x,h) in [(300,70),(330,30),(352,50)]:
        s+=f'<path d="M{x},{410} L{x},{410-h} L{x+8},{404-h} L{x+16},{410-h} L{x+24},{406-h} L{x+24},410 Z" fill="#C0C6D0"/>'
    s+='<path d="M320,410 l10,-10 l6,6 M350,410 l8,-8" stroke-width="3"/>'
    s+=ghost(110,404,0.8)+ghost(190,404,0.7,"#5A3E9B")+ghost(260,404,0.75,"#FF5A5F")
    s+=TAIL; open(OUT+"city-without-walls.svg","w").write(s)

    # 3. Uriah wouldn't go home: he slept at the palace door
    s=head(W,H,"#2B3A8F")
    s+=moon(590,70,18)+stars([(80,60),(160,110),(470,50),(300,40)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+='<rect x="300" y="120" width="340" height="290" fill="#FFF6E5"/>'
    s+='<path d="M380,410 L380,250 C380,200 470,200 470,250 L470,410 Z" fill="#9C6B3C"/>'
    for x in (320,600): s+=f'<rect x="{x}" y="120" width="24" height="290" fill="#E8DCC4"/>'
    s+='<path d="M150,400 L360,400 C370,386 360,374 340,376 L170,378 C150,380 140,392 150,400 Z" fill="#C9965E"/>'
    s+='<circle cx="350" cy="370" r="26" fill="#fff"/><path d="M340,366 q5,4 10,0" stroke-width="3"/><path d="M354,364 q5,4 10,0" stroke-width="3"/>'
    s+='<line x1="120" y1="400" x2="220" y2="300" stroke-width="5"/><path d="M220,300 L236,272 L230,306 Z" fill="#C0C6D0"/>'
    s+='<circle cx="260" cy="360" r="20" fill="#C0C6D0"/><circle cx="260" cy="360" r="8" fill="#FFD23F"/>'
    s+=TAIL; open(OUT+"city-uriah-at-the-door.svg","w").write(s)

    # 4. Nathan's story: the poor man's one pet lamb
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(260,174,"happy","#C9965E")+legs(260,324,14)
    s+='<path d="M246,220 L300,290 L330,300"/><path d="M276,220 L310,260 L360,270"/>'
    s+=lamb(380,320,1.1)
    s+=heart(320,120,0.6)
    s+=TAIL; open(OUT+"city-the-pet-lamb.svg","w").write(s)

    # 5. His word, in his own ears, is a bounced check
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(160,174,"blank")+legs(160,324,16)+'<path d="M146,220 L130,290"/><path d="M176,220 L220,200 L240,170"/>'
    s+='<g transform="rotate(-14 420 140)"><rect x="350" y="110" width="150" height="66" rx="6" fill="#BFE3FF"/><line x1="366" y1="130" x2="440" y2="130" stroke-width="3"/><line x1="366" y1="150" x2="420" y2="150" stroke-width="3"/><path d="M450,156 q10,-14 20,0 q10,14 20,-4" stroke-width="3"/></g>'
    s+='<path d="M250,170 C290,330 320,400 330,410 C340,350 350,250 360,190" stroke-dasharray="6 12" stroke-width="4"/>'
    for (x1,y1,x2,y2) in [(320,404,304,396),(340,404,356,396)]: s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="4"/>'
    s+=TAIL; open(OUT+"city-bounced-check.svg","w").write(s)

    # 6. Walls can be rebuilt
    s=head(W,H,"#2FB3A8")
    s+=f'<circle cx="590" cy="70" r="28" fill="{YEL}"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    for r in range(5):
        for c in range(6 if r<4 else 3):
            x=300+c*56+(28 if r%2 else 0); y=370-r*40
            if x+56>650: continue
            s+=f'<rect x="{x}" y="{y}" width="56" height="40" fill="#E8DCC4" stroke-width="4"/>'
    s+=man(200,174,"happy")+legs(200,324,16)
    s+='<path d="M186,220 L240,190 L280,170"/><path d="M216,220 L260,200 L290,186"/>'
    s+='<rect x="270" y="150" width="56" height="40" fill="#E8DCC4" stroke-width="4"/>'
    s+=TAIL; open(OUT+"city-walls-rebuilt.svg","w").write(s)

# ---- Batch 23: Advantages, The Willpower Method, The Counter ----
def batch23(OUT):
    W,H=680,440
    # 1. Advantages: an empty thought bubble
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(240,174,"blank")+legs(240,324,16)
    s+='<path d="M226,220 L200,270"/><path d="M256,220 L290,190 L270,150"/>'
    s+='<circle cx="300" cy="120" r="8" fill="#fff"/><circle cx="330" cy="96" r="12" fill="#fff"/>'
    s+='<path d="M360,90 C340,40 420,10 460,40 C500,10 580,30 570,80 C610,100 590,160 540,150 C520,180 440,180 420,150 C370,160 340,120 360,90 Z" fill="#fff"/>'
    s+=TAIL; open(OUT+"advantages-empty-thought.svg","w").write(s)

    # 2. Willpower: staring up at a cliff with no rope
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M360,410 L380,300 L360,220 L400,140 L390,60 L420,20 L650,20 L650,410 Z" fill="#A7AFBD"/>'
    s+='<path d="M420,120 l30,10 M470,240 l-26,14 M440,330 l30,-6" stroke-width="4"/>'
    s+=man(220,180,"squeeze")+legs(220,330,14).replace('86','80')
    s+='<path d="M206,226 L190,290"/><path d="M236,226 L252,290"/>'
    s+=f'<path d="M180,130 q-6,10 0,14 q6,-4 0,-14 Z" fill="#4FB3FF" stroke-width="2.5"/>'
    s+=TAIL; open(OUT+"willpower-the-cliff.svg","w").write(s)

    # 3. Willpower: every night held by force, the tank runs lower
    s=head(W,H,"#FF7A59")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(200,174,"squeeze")+legs(200,324,16)+'<path d="M186,220 L176,290"/><path d="M216,220 L230,290"/>'
    s+='<path d="M180,174 l-8,0 M224,174 l8,0" stroke-width="3"/>'
    s+='<path d="M360,300 A140,140 0 0,1 640,300 Z" fill="#fff"/>'
    s+=f'<path d="M378,300 A122,122 0 0,1 410,218" stroke="{RED}" stroke-width="16"/>'
    for i in range(5):
        import math
        a=math.pi*(1-i/4); s+=f'<line x1="{500+110*math.cos(a):.0f}" y1="{300-110*math.sin(a):.0f}" x2="{500+128*math.cos(a):.0f}" y2="{300-128*math.sin(a):.0f}" stroke-width="4"/>'
    s+='<line x1="500" y1="300" x2="400" y2="280" stroke-width="7"/><circle cx="500" cy="300" r="12" fill="#141414"/>'
    s+=TAIL; open(OUT+"willpower-tank-runs-low.svg","w").write(s)

    # 4. They wanted a war: full armor against a pipsqueak
    s=head(W,H,"#9BD13A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(220,174,"squeeze","#A7AFBD")+legs(220,324,24)
    s+='<path d="M186,150 C186,120 254,120 254,150 L254,160 L186,160 Z" fill="#C0C6D0"/><line x1="220" y1="122" x2="220" y2="100" stroke="#FF3B30" stroke-width="8"/>'
    s+='<path d="M236,220 L290,250"/><line x1="280" y1="270" x2="420" y2="200" stroke-width="7"/><line x1="292" y1="240" x2="306" y2="268" stroke-width="7"/>'
    s+='<path d="M204,220 L170,270"/><path d="M130,250 L180,250 L176,310 C170,330 140,330 134,310 Z" fill="#FFD23F"/>'
    s+=monster(500,404,"dangle",0.55,stink=False)
    s+=TAIL; open(OUT+"willpower-armor-for-a-pipsqueak.svg","w").write(s)

    # 5. The counter: a man scratching lines on a cell wall
    s=head(W,H,"#5A6070")
    s+='<rect x="40" y="30" width="600" height="380" fill="#A7AFBD" stroke="none"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="480" y="60" width="120" height="100" fill="#7FD3FF"/>'
    for x in range(500,600,24): s+=f'<line x1="{x}" y1="60" x2="{x}" y2="160" stroke-width="6"/>'
    for g in range(4):
        for i in range(4): s+=f'<line x1="{200+g*50+i*9}" y1="120" x2="{200+g*50+i*9}" y2="160" stroke-width="3"/>'
        s+=f'<line x1="{196+g*50}" y1="150" x2="{234+g*50}" y2="126" stroke-width="3"/>'
    s+=man(160,200,"blank","#FF7A59")+'<path d="M156,350 L144,408"/><path d="M174,350 L190,408"/>'
    s+='<path d="M176,246 L200,200 L196,170"/><path d="M146,246 L130,300"/>'
    s+=TAIL; open(OUT+"counter-cell-wall.svg","w").write(s)

    # 6. The reset: one slip and he's at the bottom of the hill again
    s=head(W,H,"#FF8FB1")
    s+='<path d="M30,410 L650,410 L650,80 C520,120 400,300 30,410 Z" fill="#9BD13A"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<path d="M600,96 L600,40" /><path d="M600,40 L640,52 L600,64 Z" fill="{RED}"/>'
    s+='<path d="M560,110 C470,190 260,330 120,370" stroke-dasharray="6 12" stroke-width="4"/>'
    s+='<circle cx="110" cy="360" r="26" fill="#fff"/><path d="M100,352 l8,4 l-8,4 M122,352 l-8,4 l8,4" stroke-width="3"/>'
    s+='<path d="M90,386 C80,400 86,410 96,410 L130,410 C140,404 138,394 128,384 Z" fill="#2F6BFF"/>'
    s+='<rect x="170" y="330" width="50" height="76" rx="8" fill="#141414"/><rect x="178" y="340" width="34" height="56" rx="3" fill="#fff" stroke-width="3"/>'
    s+=f'<ellipse cx="195" cy="368" rx="9" ry="14" stroke="{RED}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"counter-back-to-zero.svg","w").write(s)

# ---- Batch 24: Two Wills, Beware of Cutting Down, Do Not Negotiate ----
def door(x,y,w=110,h=230,col="#5A3E9B"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>'+dot(x+w-18,y+h/2,6).replace("#141414","#FFD23F")
def batch24(OUT):
    W,H=680,440
    # 1. Willpower is a siege: holding a door shut for life
    s=head(W,H,"#FF7A59")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="380" y="60" width="270" height="350" fill="#FFF6E5"/>'+door(400,180)
    for (x1,y1,x2,y2) in [(520,200,540,190),(520,260,546,260),(520,320,540,330)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="5"/>'
    s+='<g transform="rotate(20 300 300)">'+man(300,190,"squeeze")+'</g>'
    s+='<path d="M290,340 L240,408"/><path d="M306,344 L270,408"/>'
    s+='<path d="M300,240 L398,230"/><path d="M296,262 L398,270"/>'
    s+=f'<path d="M230,190 q-6,10 0,14 q6,-4 0,-14 Z" fill="#4FB3FF" stroke-width="2.5"/>'
    s+=TAIL; open(OUT+"two-wills-the-siege.svg","w").write(s)

    # 2. A watchman who isn't afraid: the door, and nothing leaning on it
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="380" y="60" width="270" height="350" fill="#FFF6E5"/>'+door(400,180)
    s+=man(260,206,"happy")+'<path d="M256,356 L256,408"/><path d="M274,356 L310,408"/><rect x="210" y="356" width="90" height="14" rx="5" fill="#9C6B3C"/>'
    s+='<path d="M246,250 L230,300"/><path d="M276,250 L310,280 L326,262"/>'
    s+='<rect x="320" y="240" width="24" height="28" rx="4" fill="#fff"/><path d="M326,232 q-4,-8 0,-14 M336,232 q-4,-8 0,-14" stroke-width="3"/>'
    s+=TAIL; open(OUT+"two-wills-the-watchman.svg","w").write(s)

    # 3. He just learns the opening hours, and sits by the door all week
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=door(300,180,120,230,"#9C6B3C")
    s+='<rect x="440" y="100" width="150" height="130" rx="6" fill="#fff"/><rect x="440" y="100" width="150" height="26" fill="#FF3B30"/>'
    for r in range(3):
        for c in range(4):
            x=452+c*34; y=136+r*30
            s+=f'<rect x="{x}" y="{y}" width="24" height="22" fill="#fff" stroke-width="3"/>'
            if r*4+c<6: s+=f'<path d="M{x+2},{y+2} L{x+22},{y+20} M{x+22},{y+2} L{x+2},{y+20}" stroke-width="3"/>'
    s+=monster(240,404,"dangle",0.9,stink=False)
    s+='<path d="M224,392 L256,392 L252,404 L228,404 Z" fill="#fff" stroke-width="3"/>'
    s+='<line x1="190" y1="404" x2="190" y2="330" stroke-width="4"/><path d="M182,330 L198,330 M184,316 L184,330 M190,316 L190,330 M196,316 L196,330" stroke-width="3"/>'
    s+=TAIL; open(OUT+"cutting-down-opening-hours.svg","w").write(s)

    # 4. Augustine in the garden: take up and read
    s=head(W,H,"#9BD13A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=tree(520,410,fruit=False)
    s+='<rect x="30" y="250" width="200" height="160" fill="#E8DCC4"/><line x1="30" y1="250" x2="230" y2="250"/>'
    s+='<circle cx="140" cy="226" r="22" fill="#fff"/><path d="M132,222 q4,-4 8,0 M144,222 q4,-4 8,0" stroke-width="3"/><ellipse cx="142" cy="236" rx="5" ry="4" fill="#5a1414" stroke-width="2.5"/>'
    s+='<path d="M120,250 L112,236 M160,250 L168,236" stroke-width="4"/>'
    for (x1,y1,x2,y2) in [(176,214,196,204),(178,228,200,228),(176,242,196,252)]: s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fff" stroke-width="4"/>'
    s+=man(400,206,"happy","#C9965E")+'<path d="M396,356 L380,408"/><path d="M414,356 L440,408"/>'
    s+='<path d="M386,250 L380,290 L400,300"/><path d="M416,250 L430,290 L420,300"/>'
    s+='<path d="M370,290 L410,300 L450,290 L450,320 L410,330 L370,320 Z" fill="#fff"/><line x1="410" y1="300" x2="410" y2="330"/>'
    s+=TAIL; open(OUT+"cutting-down-augustine-garden.svg","w").write(s)

    # 5. He has to stand on a chair to reach the telephone
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<g transform="translate(0,70)">'
    s+='<rect x="380" y="120" width="70" height="110" rx="8" fill="#FF3B30"/><rect x="392" y="170" width="46" height="48" rx="4" fill="#fff" stroke-width="3"/>'
    for r in range(3):
        for c in range(3): s+=dot(402+c*13,180+r*13,3)
    s+='<path d="M366,118 C366,96 464,96 464,118 L452,130 L378,130 Z" fill="#141414"/></g>'
    s+='<rect x="250" y="320" width="120" height="14" rx="4" fill="#9C6B3C"/><line x1="262" y1="334" x2="262" y2="408"/><line x1="358" y1="334" x2="358" y2="408"/>'
    s+=monster(310,318,"bang",0.9,stink=False)
    s+='<path d="M346,290 L386,226" stroke-width="5"/>'
    s+=TAIL; open(OUT+"negotiate-on-a-chair.svg","w").write(s)

# ---- Batch 25: Just Once, The First Touch, Every Man in the Trap ----
def batch25(OUT):
    W,H=680,440
    import math
    # 1. Just once does not exist: it's a chain
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    for i in range(11):
        x=90+i*50; y=200+i*12
        if i%2==0:
            col=YEL if i==0 else "#A7AFBD"
            s+=f'<ellipse cx="{x}" cy="{y}" rx="34" ry="20" stroke="{INK}" stroke-width="16"/><ellipse cx="{x}" cy="{y}" rx="34" ry="20" stroke="{col}" stroke-width="9"/>'
        else:
            s+=f'<rect x="{x-32}" y="{y-7}" width="64" height="14" rx="7" fill="#A7AFBD" stroke-width="4"/>'
    s+=TAIL; open(OUT+"just-once-the-chain.svg","w").write(s)

    # 2. A poisoned cookie: you don't resist it, you just don't eat it
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="400" y="300" width="200" height="16" rx="5" fill="#9C6B3C"/><line x1="420" y1="316" x2="420" y2="408"/><line x1="580" y1="316" x2="580" y2="408"/>'
    s+=plate(500,296,50,10)+'<circle cx="500" cy="282" r="22" fill="#9BD13A"/>'+dot(492,276,4)+dot(506,286,4)+dot(500,272,3)
    for dx in (-14,0,14): s+=f'<path d="M{500+dx},254 c-6,-8 6,-14 0,-22" stroke="{STINK}" stroke-width="4"/>'
    s+=man(220,174,"happy")+'<path d="M216,324 L190,408"/><path d="M234,324 L270,404"/><path d="M206,220 L180,280"/><path d="M236,220 L270,270"/>'
    s+=TAIL; open(OUT+"just-once-poisoned-cookie.svg","w").write(s)

    # 3. Sin crouches at the door: a pipsqueak with a telephone, and he laughs at him
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="300" y="60" width="16" height="350" fill="#FFF6E5"/>'+door(316,180,110,230,"#5A3E9B")
    s+=monster(530,404,"bang",0.7,stink=False)
    s+=f'<path d="M560,370 C580,340 600,350 600,330" stroke-width="3"/><rect x="584" y="312" width="34" height="20" rx="8" fill="{RED}"/>'
    s+=man(170,174,"happy")+legs(170,324,16)+'<path d="M156,220 L130,270"/><path d="M186,220 L200,270"/>'
    for (x1,y1,x2,y2) in [(220,140,236,130),(222,160,240,160),(220,180,236,190)]: s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="4"/>'
    s+=TAIL; open(OUT+"just-once-crouching-at-the-door.svg","w").write(s)

    # 4. The first chip opens the bag
    s=head(W,H,"#FF7A59")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M360,140 L560,140 L580,400 L340,400 Z" fill="#FFD23F"/><path d="M360,140 l20,-14 l20,14 l20,-14 l20,14 l20,-14 l20,14 l20,-14 l20,14 l20,-14 l20,14" />'
    for (x,y,r) in [(410,110,0),(470,80,20),(520,110,-20),(440,60,40),(500,40,-10),(560,70,30)]:
        s+=f'<ellipse cx="{x}" cy="{y}" rx="22" ry="14" fill="#FFE08A" transform="rotate({r} {x} {y})"/>'
    s+=man(200,174,"flat")+legs(200,324,16)+'<path d="M186,220 L170,290"/><path d="M216,220 L270,200 L290,180"/>'
    s+='<ellipse cx="296" cy="172" rx="16" ry="10" fill="#FFE08A"/>'
    s+=TAIL; open(OUT+"first-touch-one-chip.svg","w").write(s)

    # 5. When you wake up, get up and make the coffee
    s=head(W,H,"#7FD3FF")
    s+=f'<circle cx="590" cy="70" r="28" fill="{YEL}"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="340" y="290" width="300" height="120" fill="#FFF6E5"/><rect x="330" y="276" width="320" height="16" fill="#C9965E"/>'
    s+='<rect x="420" y="190" width="70" height="86" rx="8" fill="#141414"/><rect x="430" y="240" width="50" height="36" fill="#fff" stroke-width="3"/>'
    s+='<rect x="510" y="244" width="30" height="32" rx="4" fill="#fff"/><path d="M540,252 q12,6 0,16"/><path d="M518,236 q-5,-9 0,-16 M530,236 q-5,-9 0,-16" stroke-width="3"/>'
    s+=man(240,174,"happy")+legs(240,324,16)+'<path d="M226,220 L210,280"/><path d="M256,220 L320,250 L350,240"/>'
    for (x1,y1,x2,y2) in [(190,130,176,118),(240,108,240,90),(290,130,304,118)]: s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"first-touch-make-the-coffee.svg","w").write(s)

    # 6. One trap: men standing at different depths
    s=head(W,H,"#9BD13A")
    s+='<path d="M30,150 L130,150 L130,190 L600,392 L600,150 L650,150 L650,410 L30,410 Z" fill="#9C6B3C"/>'

    for i,(x,c) in enumerate([(180,"#FF7A59"),(300,"#FFD23F"),(420,"#FF8FB1"),(540,"#7B4FD6")]):
        fy=190+(x-130)*220/510; y=int(fy-128)
        s+=f'<path d="M{x-6},{y+70} L{x-10},{fy:.0f} M{x+6},{y+70} L{x+10},{fy:.0f}"/>'
        s+=f'<circle cx="{x}" cy="{y}" r="22" fill="#fff"/>'+dot(x-6,y-4,3)+dot(x+6,y-4,3)
        s+=f'<path d="M{x-16},{y+22} C{x-22},{y+40} {x-20},{y+60} {x-16},{y+70} L{x+16},{y+70} C{x+20},{y+60} {x+22},{y+40} {x+16},{y+22} Z" fill="{c}"/>'
    s+=TAIL; open(OUT+"every-man-one-pit.svg","w").write(s)

    # 7. The Pharisee and the tax collector
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    for x in (80,200,480,600): s+=f'<rect x="{x}" y="60" width="34" height="350" fill="#FFF6E5"/>'
    s+='<path d="M60,60 L640,60 L620,30 L80,30 Z" fill="#E8DCC4"/>'
    s+=man(300,170,"happy","#FFFFFF")+legs(300,320,14)
    s+='<path d="M286,216 L250,160"/><path d="M316,216 L350,160"/>'
    s+=f'<path d="M286,140 L314,140" stroke-width="3"/>'
    s+='<g transform="rotate(20 560 300)">'+man(540,220,"blank","#9C6B3C")+'</g>'
    s+='<path d="M520,360 L506,408"/><path d="M540,364 L548,408"/><path d="M520,260 L500,290 L520,300"/>'
    s+=TAIL; open(OUT+"every-man-pharisee-and-tax-collector.svg","w").write(s)

# ---- Batch 26: The Screen, The Back Door, A Scroll Isn't Porn ----
def batch26(OUT):
    W,H=680,440
    # 1. The hunt: still there when the neighbors' lights go out, forty clips closed
    s=head(W,H,"#1B2459")
    s+=moon(600,60,16)+stars([(80,50),(200,90),(480,40)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    for i in range(14):
        x=80+(i*47)%480; y=300+((i*29)%90); r=(i*37)%50-25
        s+=f'<rect x="{x}" y="{y}" width="44" height="30" rx="4" fill="#C0C6D0" transform="rotate({r} {x+22} {y+15})" stroke-width="3"/>'
        s+=f'<path d="M{x+14},{y+8} l14,14 M{x+28},{y+8} l-14,14" stroke-width="3" transform="rotate({r} {x+22} {y+15})"/>'
    s+='<rect x="190" y="290" width="300" height="40" rx="10" fill="#7B4FD6"/><rect x="180" y="250" width="24" height="90" rx="8" fill="#5A3E9B"/><rect x="476" y="250" width="24" height="90" rx="8" fill="#5A3E9B"/>'
    s+=f'<ellipse cx="340" cy="170" rx="90" ry="70" fill="{GLOW}" stroke="none" opacity="0.5"/>'
    s+='<circle cx="320" cy="170" r="34" fill="#fff"/>'+dot(330,164)+dot(344,164)+'<line x1="330" y1="184" x2="344" y2="184" stroke-width="3.5"/>'
    s+=f'<rect x="374" y="150" width="26" height="42" rx="5" fill="{INK}"/>'
    s+='<path d="M290,206 C276,232 276,280 290,300 L340,300 C350,280 350,232 336,206 Z" fill="#2F6BFF"/><path d="M336,226 L370,200 L380,190"/><path d="M300,296 L380,296 L384,340"/>'
    s+=TAIL; open(OUT+"screen-the-hunt.svg","w").write(s)

    # 2. The woman who says his name: men in an office typing her messages
    s=head(W,H,"#C0C6D0")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    for i,x in enumerate((140,340,540)):
        s+=f'<rect x="{x-80}" y="300" width="160" height="14" rx="4" fill="#9C6B3C"/><line x1="{x-70}" y1="314" x2="{x-70}" y2="408"/><line x1="{x+70}" y1="314" x2="{x+70}" y2="408"/>'
        s+=f'<rect x="{x+10}" y="230" width="66" height="50" rx="4" fill="#141414"/><rect x="{x+18}" y="238" width="50" height="34" fill="#fff" stroke-width="3"/><line x1="{x+43}" y1="280" x2="{x+43}" y2="300"/>'
        s+=man(x-30,196,"flat",["#FF7A59","#2FB3A8","#7B4FD6"][i]).replace('r="34"','r="26"')
        s+=f'<path d="M{x-20},{240} L{x+20},{294}"/>'
        s+=heart(x+43,180,0.5)+heart(x+70,140,0.35)
    s+=TAIL; open(OUT+"screen-the-chatters.svg","w").write(s)

    # 3. The back door: front door bolted, back door wide open
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="140" y="140" width="400" height="270" fill="#FFF6E5"/><path d="M120,140 L340,40 L560,140 Z" fill="#FF5A5F"/>'
    s+=door(170,250,80,160)
    s+=f'<rect x="196" y="300" width="28" height="12" rx="3" fill="{YEL}"/><rect x="196" y="330" width="28" height="12" rx="3" fill="{YEL}"/><rect x="196" y="360" width="28" height="12" rx="3" fill="{YEL}"/>'
    s+='<rect x="430" y="250" width="80" height="160" fill="#2B3A8F"/><path d="M510,250 L560,264 L560,404 L510,410 Z" fill="#5A3E9B"/>'
    s+=monster(600,404,"dangle",0.75,stink=True)
    s+='<path d="M620,396 C630,404 650,404 656,396 L652,380 C642,386 630,386 622,380 Z" fill="#FF8FB1" stroke-width="4"/>'
    s+=TAIL; open(OUT+"back-door-wide-open.svg","w").write(s)

    # 4. The pilot light: on since breakfast
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="230" y="80" width="220" height="330" rx="10" fill="#A7AFBD"/><rect x="270" y="260" width="140" height="100" rx="6" fill="#141414"/>'
    s+='<path d="M340,350 C330,340 334,326 340,318 C346,326 350,340 340,350 Z" fill="#4FB3FF" stroke-width="3"/>'
    s+='<line x1="280" y1="356" x2="400" y2="356" stroke="#FFD23F" stroke-width="4"/>'
    for x in (270,310,350,390): s+=f'<line x1="{x}" y1="110" x2="{x}" y2="220" stroke-width="4"/>'
    s+='<circle cx="560" cy="170" r="50" fill="#fff"/><path d="M560,130 L560,170 L590,186" stroke-width="5"/>'
    s+=TAIL; open(OUT+"scroll-pilot-light.svg","w").write(s)

    # 5. Standing at his red line with a phone full of crumbs
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<line x1="420" y1="410" x2="420" y2="60" stroke="{RED}" stroke-width="10" stroke-dasharray="20 10"/>'
    s+='<rect x="460" y="300" width="160" height="14" rx="4" fill="#9C6B3C"/><line x1="470" y1="314" x2="470" y2="408"/><line x1="610" y1="314" x2="610" y2="408"/>'
    s+='<ellipse cx="540" cy="292" rx="60" ry="12" fill="#fff"/><path d="M490,290 C500,250 580,250 590,290 Z" fill="#C9965E"/>'
    s+=man(300,174,"blank")+legs(300,324,16)+'<path d="M286,220 L270,280"/><path d="M316,220 L360,250 L370,240"/>'
    s+=f'<rect x="354" y="230" width="44" height="66" rx="6" fill="{INK}"/><rect x="360" y="238" width="32" height="50" fill="#fff" stroke-width="2"/>'
    for (x,y) in [(368,250),(380,262),(372,276),(386,280),(376,244)]: s+=dot(x,y,2.5).replace("#141414","#C9965E")
    s+=TAIL; open(OUT+"scroll-crumbs-at-the-line.svg","w").write(s)

# ---- Batch 27: You Would If You Could, Mothers Sisters Daughters, The Chase ----
def bird(x,y,col="#141414"):
    return f'<path d="M{x-22},{y} q11,-14 22,0 q11,-14 22,0" stroke="{col}" stroke-width="5"/>'
def batch27(OUT):
    W,H=680,440
    # 1. You can't stop a bird flying over your head, but you can stop it nesting in your hair
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/><line x1="340" y1="40" x2="340" y2="400" stroke-dasharray="6 12" stroke-width="3"/>'
    s+=man(180,190,"happy")+legs(180,340,14).replace('86','70')
    s+='<path d="M166,236 L150,300"/><path d="M196,236 L212,300"/>'
    s+=bird(220,80)+'<path d="M250,80 l20,-6 M250,90 l22,4" stroke-width="3"/>'
    s+=man(500,190,"squeeze")+legs(500,340,14).replace('86','70')
    s+='<path d="M486,236 L470,300"/><path d="M516,236 L532,300"/>'
    s+='<path d="M460,160 C460,130 540,130 540,160 C530,170 470,170 460,160 Z" fill="#C9965E"/>'
    for i in range(6): s+=f'<path d="M{462+i*13},{150+(i%2)*6} l14,-8" stroke="#9C6B3C" stroke-width="3"/>'
    s+='<circle cx="490" cy="140" r="6" fill="#BFE3FF" stroke-width="3"/><circle cx="506" cy="142" r="6" fill="#BFE3FF" stroke-width="3"/>'
    s+='<path d="M520,124 C510,100 540,94 546,110 L560,112 L548,118 C546,128 530,132 520,124 Z" fill="#141414"/>'
    s+=TAIL; open(OUT+"would-bird-not-nest.svg","w").write(s)

    # 2. Coming to love the prison: a cozy cell
    s=head(W,H,"#5A6070")
    s+='<rect x="40" y="30" width="600" height="380" fill="#A7AFBD" stroke="none"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="140" y="320" width="230" height="44" rx="12" fill="#FF7A59"/><rect x="128" y="290" width="30" height="110" rx="12" fill="#E5603F"/><rect x="352" y="290" width="30" height="110" rx="12" fill="#E5603F"/>'
    s+='<ellipse cx="190" cy="408" rx="70" ry="6" fill="#FF8FB1" stroke="none"/>'
    s+=man(250,270,"happy").replace('r="34"','r="30"')
    s+='<path d="M270,360 L320,370 L330,400"/>'
    s+='<rect x="400" y="250" width="40" height="150" fill="#9C6B3C"/><path d="M420,250 L380,200 L460,200 Z" fill="#FFD23F"/>'
    s+=f'<rect x="300" y="290" width="22" height="34" rx="4" fill="{INK}"/><path d="M262,310 L300,306"/>'
    s+=heart(330,250,0.5)
    for x in range(480,630,30): s+=f'<line x1="{x}" y1="40" x2="{x}" y2="408" stroke-width="8"/>'
    s+=TAIL; open(OUT+"would-cozy-prison.svg","w").write(s)

    # 3. Mothers, sisters, daughters: holding the door, wanting nothing
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="380" y="100" width="270" height="310" fill="#FFF6E5"/><rect x="420" y="200" width="100" height="210" fill="#2B3A8F"/>'
    s+='<path d="M420,200 L370,214 L370,404 L420,410 Z" fill="#5A3E9B"/>'
    s+=man(300,174,"happy")+legs(300,324,14)+'<path d="M316,220 L370,250"/><path d="M286,220 L270,290"/>'
    s+=man(470,214,"happy","#FF8FB1").replace('r="34"','r="28"')+'<path d="M466,364 L460,408"/><path d="M480,364 L486,408"/>'
    s+='<path d="M446,206 C446,170 494,170 494,206" fill="none" stroke="#C0C6D0" stroke-width="9"/><line x1="500" y1="270" x2="520" y2="408" stroke-width="4"/>'
    s+=man(150,254,"happy","#2FB3A8").replace('r="34"','r="22"')+'<path d="M146,404 L144,408"/><path d="M160,404 L162,408"/>'
    s+='<path d="M170,300 L210,260"/>'
    s+=TAIL; open(OUT+"mothers-holding-the-door.svg","w").write(s)

    # 4. The man who waits: every favor a deposit
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M380,300 C380,230 560,230 560,300 C560,360 520,380 470,380 C420,380 380,360 380,300 Z" fill="#FF5FA2"/>'
    s+='<line x1="420" y1="372" x2="420" y2="404" stroke-width="10"/><line x1="520" y1="372" x2="520" y2="404" stroke-width="10"/>'
    s+='<ellipse cx="572" cy="296" rx="16" ry="20" fill="#FF5FA2"/>'+dot(568,292)+dot(578,292)
    s+=dot(510,276,5)+'<line x1="450" y1="242" x2="490" y2="242" stroke-width="6"/>'
    s+=man(240,174,"flat")+legs(240,324,14)+'<path d="M226,220 L210,290"/><path d="M256,220 L330,220 L400,220"/>'
    s+=f'<circle cx="416" cy="214" r="14" fill="{YEL}"/>'
    for (x,y) in [(460,200),(480,170),(450,150)]: s+=f'<circle cx="{x}" cy="{y}" r="12" fill="{YEL}"/>'
    s+=TAIL; open(OUT+"chase-favors-in-the-bank.svg","w").write(s)

    # 5. The man who swipes: a slot machine that pays in maybes
    s=head(W,H,"#7B4FD6")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="340" y="90" width="220" height="320" rx="16" fill="#FF3B30"/><rect x="360" y="150" width="180" height="80" rx="8" fill="#fff"/>'
    for i,x in enumerate((390,450,510)): s+=heart(x,190,0.5,"#FF5FA2" if i<2 else "#C0C6D0")
    s+='<line x1="420" y1="150" x2="420" y2="230" stroke-width="3"/><line x1="480" y1="150" x2="480" y2="230" stroke-width="3"/>'
    s+='<rect x="380" y="270" width="140" height="30" rx="6" fill="#141414"/><path d="M560,260 L600,250 L600,150"/><circle cx="600" cy="140" r="14" fill="#FFD23F"/>'
    s+=man(220,174,"blank")+legs(220,324,14)+'<path d="M206,220 L190,290"/><path d="M236,220 L280,250 L300,240"/>'
    s+=f'<rect x="294" y="216" width="26" height="42" rx="5" fill="{INK}"/>'
    s+=TAIL; open(OUT+"chase-slot-machine.svg","w").write(s)

# ---- Batch 28: The Man Led by a Woman, The Hookup ----
def batch28(OUT):
    W,H=680,440
    # 1. Samson grinding at the mill
    s=head(W,H,"#C9965E")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<ellipse cx="400" cy="330" rx="130" ry="40" fill="#A7AFBD"/><rect x="270" y="330" width="260" height="60" fill="#A7AFBD" stroke="none"/><path d="M270,330 L270,390 M530,330 L530,390"/><ellipse cx="400" cy="390" rx="130" ry="20" fill="none"/>'
    s+='<ellipse cx="400" cy="310" rx="90" ry="26" fill="#C0C6D0"/><line x1="400" y1="310" x2="400" y2="250" stroke-width="10"/><line x1="400" y1="250" x2="230" y2="250" stroke-width="10"/>'
    s+=man(200,190,"flat","#9C6B3C")
    s+='<rect x="168" y="172" width="64" height="16" rx="6" fill="#fff"/>'
    s+='<path d="M196,340 L170,408"/><path d="M214,340 L236,404"/><path d="M190,236 L230,252"/><path d="M212,236 L232,252"/>'
    s+='<path d="M178,162 q4,-14 10,-2 q4,-14 10,-2 q4,-14 10,-2 q4,-14 10,-2" stroke-width="3"/>'
    s+=TAIL; open(OUT+"led-samson-at-the-mill.svg","w").write(s)

    # 2. King Ahab sulking on his bed, face to the wall
    s=head(W,H,"#7B4FD6")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=bed(150,300,400,"#FF3B30")
    s+='<path d="M200,300 C220,250 480,250 540,300 Z" fill="#FFD23F"/>'
    s+='<circle cx="170" cy="266" r="28" fill="#fff"/><path d="M150,248 L156,228 L166,244 L174,224 L182,244 L192,228 L194,250 Z" fill="#FFD23F"/>'
    s+=plate(600,404,30,7)+'<path d="M584,400 C586,388 614,388 616,400 Z" fill="#C9965E"/>'
    for (x1,y1,x2,y2) in [(120,240,104,232),(122,262,104,262)]: s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="4"/>'
    s+=TAIL; open(OUT+"led-ahab-sulking.svg","w").write(s)

    # 3. The morning after: hunting for his car keys
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="360" y="330" width="250" height="40" rx="10" fill="#2FB3A8"/><rect x="350" y="290" width="26" height="90" rx="10" fill="#1E8C83"/><rect x="594" y="290" width="26" height="90" rx="10" fill="#1E8C83"/><line x1="370" y1="380" x2="370" y2="408"/><line x1="600" y1="380" x2="600" y2="408"/>'
    s+=man(220,174,"squeeze")+legs(220,324,16)+'<path d="M206,220 L180,190 L196,150"/><path d="M236,220 L270,270"/>'
    s+='<path d="M270,120 C270,96 300,96 300,116 C300,130 284,130 284,144 M284,160 L284,162" stroke-width="5"/>'
    s+=f'<circle cx="610" cy="400" r="8" fill="{YEL}"/><rect x="616" y="396" width="20" height="8" rx="2" fill="{YEL}"/>'
    s+=f'<path d="M120,404 C130,394 150,394 160,404 Z" fill="#FF8FB1"/>'
    s+=TAIL; open(OUT+"hookup-hunting-for-keys.svg","w").write(s)

    # 4. The drive home, radio off, in a flat gray quiet
    s=head(W,H,"#A7AFBD")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    for x in (60,160,560): s+=f'<rect x="{x}" y="200" width="70" height="210" fill="#8A8F9C" stroke="none"/>'
    s+='<path d="M180,370 L180,320 C190,280 220,250 280,250 L420,250 C470,250 500,290 520,320 L540,370 Z" fill="#C0C6D0"/>'
    s+='<path d="M220,320 C230,290 250,270 290,270 L300,270 L300,320 Z" fill="#E8EEF5"/><path d="M320,270 L410,270 C440,270 460,290 480,320 L320,320 Z" fill="#E8EEF5"/>'
    s+='<circle cx="240" cy="380" r="28" fill="#141414"/><circle cx="470" cy="380" r="28" fill="#141414"/><circle cx="240" cy="380" r="10" fill="#C0C6D0"/><circle cx="470" cy="380" r="10" fill="#C0C6D0"/>'
    s+='<circle cx="370" cy="296" r="18" fill="#fff"/>'+dot(374,292,2.5)+dot(382,292,2.5)+'<line x1="372" y1="304" x2="384" y2="304" stroke-width="3"/>'
    s+='<path d="M80,80 C70,50 120,40 140,60 C170,40 220,60 200,90 Z" fill="#8A8F9C"/><path d="M420,70 C410,40 470,30 490,55 C520,40 560,60 540,90 Z" fill="#8A8F9C"/>'
    s+=TAIL; open(OUT+"hookup-gray-drive-home.svg","w").write(s)

# ---- Batch 29: Where the Line Is, Marry Her, Test Drive, No Woman Will Wait ----
def batch29(OUT):
    W,H=680,440
    # 1. Nobody should write his grocery list while he's starving
    s=head(W,H,"#1B2459")
    s+=moon(600,60,16)+stars([(80,50),(200,90),(480,40)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+='<rect x="300" y="300" width="300" height="16" rx="5" fill="#9C6B3C"/><line x1="320" y1="316" x2="320" y2="408"/><line x1="580" y1="316" x2="580" y2="408"/>'
    s+=man(240,206,"squeeze")+'<path d="M236,356 L236,408"/><path d="M254,356 L290,408"/><rect x="190" y="356" width="90" height="14" rx="5" fill="#9C6B3C"/>'
    s+='<path d="M246,232 q-3,10 0,14" stroke="#4FB3FF" stroke-width="4"/>'
    s+='<path d="M256,250 L320,280 L360,280"/><rect x="350" y="200" width="90" height="96" fill="#fff" transform="rotate(-6 395 248)"/>'
    for i in range(5): s+=f'<path d="M{362},{218+i*15} q20,-6 40,0 q14,4 26,-2" stroke-width="3" transform="rotate(-6 395 248)"/>'
    s+='<path d="M210,300 q10,-8 20,0 M200,320 q10,-8 20,0" stroke="#fff" stroke-width="3"/>'
    s+=clock(500,250)
    s+=TAIL; open(OUT+"line-grocery-list-starving.svg","w").write(s)

    # 2. Test the lines like a bridge: put weight on them
    s=head(W,H,"#7FD3FF")
    s+='<rect x="30" y="330" width="620" height="80" fill="#2F6BFF" stroke="none" opacity="0.6"/><line x1="30" y1="410" x2="650" y2="410"/>'
    for i,x in enumerate((80,240,400)):
        s+=f'<path d="M{x},230 L{x+30},260 L{x+60},236 L{x+90},270" stroke="#9C6B3C" stroke-width="8"/><path d="M{x+42},250 l6,-14 l6,10" stroke="{RED}" stroke-width="4"/>'
        s+=f'<line x1="{x}" y1="230" x2="{x}" y2="410" stroke-width="5"/><line x1="{x+120}" y1="230" x2="{x+120}" y2="410" stroke-width="5"/>'
    s+='<rect x="510" y="226" width="140" height="18" fill="#C0C6D0"/><line x1="520" y1="244" x2="520" y2="410" stroke-width="10"/><line x1="640" y1="244" x2="640" y2="410" stroke-width="10"/>'
    s+=man(580,72,"happy")+'<path d="M576,222 L568,226 M594,222 L604,226"/>'
    s+='<path d="M566,118 L540,170 M596,118 L620,170"/>'
    s+=TAIL; open(OUT+"line-bridge-test.svg","w").write(s)

    # 3. A small wedding: ten guests and a sheet cake
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(260,174,"happy","#141414")+legs(260,324,12)
    s+=man(360,184,"happy","#FFFFFF")+'<path d="M330,330 L390,330 L410,408 L310,408 Z" fill="#fff"/>'
    s+='<path d="M330,170 C300,190 300,260 320,300" stroke="#E8E8E8" stroke-width="6" fill="none"/>'
    s+='<path d="M276,220 L310,250 L340,240"/><path d="M246,220 L230,290"/>'
    s+='<rect x="460" y="320" width="160" height="14" rx="4" fill="#9C6B3C"/><line x1="470" y1="334" x2="470" y2="408"/><line x1="610" y1="334" x2="610" y2="408"/>'
    s+='<rect x="490" y="286" width="100" height="34" rx="4" fill="#fff"/><path d="M500,296 q10,8 20,0 q10,8 20,0 q10,8 20,0 q10,8 20,0" stroke="#FF8FB1" stroke-width="4"/>'
    for i,(x,c) in enumerate([(80,"#FF7A59"),(140,"#2FB3A8"),(560,"#7B4FD6")]):
        if x==560: continue
        s+=f'<circle cx="{x}" cy="300" r="20" fill="#fff"/><path d="M{x-8},298 q4,-4 8,0 M{x+2},298 q4,-4 8,0" stroke-width="3"/><path d="M{x-14},320 C{x-20},340 {x-18},380 {x-14},408 L{x+14},408 C{x+18},380 {x+20},340 {x+14},320 Z" fill="{c}"/>'
    for (x,y) in [(200,80),(300,60),(420,90),(520,70)]: s+=f'<rect x="{x}" y="{y}" width="10" height="10" fill="#FF5FA2" stroke="none" transform="rotate(30 {x} {y})"/>'
    s+=TAIL; open(OUT+"marry-her-small-wedding.svg","w").write(s)

    # 4. The test spoils the result: a fogged windshield
    s=head(W,H,"#9BD13A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M60,380 L60,250 C90,180 160,140 260,140 L440,140 C520,140 580,190 620,250 L620,380 Z" fill="#FF3B30"/>'
    s+='<path d="M120,250 C150,200 200,175 260,175 L430,175 C490,175 530,205 560,250 Z" fill="#E8EEF5"/>'
    for (x,y,r) in [(200,220,22),(260,210,26),(330,224,24),(400,212,22),(470,224,26),(300,236,18)]: s+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="none" opacity="0.9"/>'
    s+='<circle cx="150" cy="390" r="34" fill="#141414"/><circle cx="530" cy="390" r="34" fill="#141414"/><circle cx="150" cy="390" r="12" fill="#C0C6D0"/><circle cx="530" cy="390" r="12" fill="#C0C6D0"/>'
    s+=TAIL; open(OUT+"test-drive-fogged-windshield.svg","w").write(s)

    # 5. Say it early and plainly, over coffee
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="240" y="290" width="200" height="14" rx="4" fill="#9C6B3C"/><line x1="340" y1="304" x2="340" y2="408"/><rect x="300" y="400" width="80" height="10" fill="#9C6B3C"/>'
    s+='<rect x="276" y="264" width="24" height="26" rx="4" fill="#fff"/><rect x="380" y="264" width="24" height="26" rx="4" fill="#fff"/>'
    s+='<path d="M282,256 q-4,-8 0,-14 M394,256 q-4,-8 0,-14" stroke-width="3"/>'
    s+=man(180,206,"happy")+'<path d="M176,356 L176,408"/><path d="M194,356 L230,408"/><rect x="130" y="356" width="90" height="14" rx="5" fill="#9C6B3C"/><path d="M196,250 L240,286"/>'
    s+=man(500,206,"happy","#FFD23F")+'<path d="M496,356 L470,408"/><path d="M514,356 L514,408"/><rect x="460" y="356" width="90" height="14" rx="5" fill="#9C6B3C"/><path d="M484,250 L440,286"/>'
    s+='<path d="M470,180 C460,150 540,150 530,180 C540,210 530,240 520,250" stroke="#9C6B3C" stroke-width="8" fill="none"/>'
    s+=TAIL; open(OUT+"wait-over-coffee.svg","w").write(s)

# ---- Batch 30: Rigged Game, Safe Road, All In, If You Never Marry ----
def batch30(OUT):
    W,H=680,440
    # 1. Check the ice before you step on it
    s=head(W,H,"#BFE3FF")
    s+='<path d="M30,300 L650,300 L650,410 L30,410 Z" fill="#E8F4FF"/><line x1="30" y1="300" x2="650" y2="300"/>'
    s+='<path d="M300,330 L340,350 L330,380 M340,350 L390,340 M450,320 l20,30 l-10,20" stroke="#5AA8E6" stroke-width="4"/>'
    s+='<rect x="30" y="250" width="160" height="50" fill="#9BD13A"/>'
    s+=man(140,90,"flat","#FF7A59")+'<path d="M136,240 L130,250"/><path d="M154,240 L170,250"/>'
    s+='<path d="M126,136 L110,190"/><path d="M156,136 L230,250 L260,300"/>'
    s+='<line x1="230" y1="250" x2="270" y2="310" stroke="#9C6B3C" stroke-width="6"/>'
    s+=TAIL; open(OUT+"rigged-check-the-ice.svg","w").write(s)

    # 2. The table is tilted
    s=head(W,H,"#FF7A59")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M120,230 L560,290 L560,320 L120,260 Z" fill="#2FB3A8"/><path d="M120,230 L560,290" stroke="#9C6B3C" stroke-width="10"/>'
    s+='<line x1="150" y1="264" x2="150" y2="408" stroke-width="8"/><line x1="530" y1="316" x2="530" y2="408" stroke-width="8"/>'
    for (x,c) in [(470,"#FFD23F"),(500,"#FF3B30"),(530,"#7B4FD6"),(512,"#fff")]:
        y=230+(x-120)*60/440-14
        s+=f'<circle cx="{x}" cy="{y:.0f}" r="13" fill="{c}"/>'
    s+=TAIL; open(OUT+"rigged-tilted-table.svg","w").write(s)

    # 3. Each keeps a packed bag in the closet
    s=head(W,H,"#C0C6D0")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="280" y="110" width="120" height="300" fill="#9C6B3C"/>'+dot(380,260,6).replace("#141414","#FFD23F")
    s+=man(180,174,"flat")+legs(180,324,14)+'<path d="M196,220 L230,320"/><path d="M164,220 L150,290"/>'
    s+='<rect x="210" y="320" width="56" height="70" rx="8" fill="#FF3B30"/><path d="M226,320 L226,308 L250,308 L250,320" />'
    s+=man(500,174,"flat","#FF8FB1")+legs(500,324,14)+'<path d="M484,220 L450,320"/><path d="M516,220 L530,290"/>'
    s+='<rect x="414" y="320" width="56" height="70" rx="8" fill="#7B4FD6"/><path d="M430,320 L430,308 L454,308 L454,320" />'
    s+=TAIL; open(OUT+"safe-road-packed-bags.svg","w").write(s)

    # 4. Thirty years in: the whole book
    s=head(W,H,"#FFD23F")
    s+=f'<circle cx="590" cy="70" r="28" fill="#fff" stroke="none" opacity="0.8"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=tree(560,410,fruit=False)
    s+='<rect x="190" y="300" width="300" height="20" rx="6" fill="#9C6B3C"/><rect x="190" y="250" width="300" height="16" rx="6" fill="#9C6B3C"/><line x1="210" y1="320" x2="210" y2="408"/><line x1="470" y1="320" x2="470" y2="408"/>'
    s+=man(290,206,"happy","#2F6BFF")+'<path d="M286,356 L270,408"/><path d="M300,356 L310,408"/>'
    s+='<path d="M270,190 q4,-12 10,-4 q6,-12 12,-2" stroke="#C0C6D0" stroke-width="5"/>'
    s+=man(390,206,"happy","#FF8FB1")+'<path d="M386,356 L376,408"/><path d="M400,356 L416,408"/>'
    s+='<path d="M360,190 C356,160 420,160 420,190" stroke="#E8E8E8" stroke-width="9" fill="none"/>'
    s+='<path d="M306,256 L340,276 L374,256"/>'+heart(340,110,0.6)
    s+=TAIL; open(OUT+"all-in-thirty-years.svg","w").write(s)

    # 5. All in: everything to the middle of the table
    s=head(W,H,"#2FB3A8")
    s+='<ellipse cx="340" cy="320" rx="300" ry="80" fill="#1E8C83"/><ellipse cx="340" cy="320" rx="270" ry="64" fill="#2FB3A8" stroke-width="3"/>'
    for i in range(6):
        for j in range(3):
            x=290+j*44; y=320-i*10
            c=["#FF3B30","#FFD23F","#fff"][j]
            s+=f'<ellipse cx="{x}" cy="{y}" rx="20" ry="7" fill="{c}" stroke-width="3"/>'
    s+=man(150,110,"happy")+'<path d="M166,156 L240,250 L270,290"/><path d="M134,156 L120,230"/>'
    s+=TAIL; open(OUT+"all-in-the-bet.svg","w").write(s)

    # 6. Two roads
    s=head(W,H,"#7FD3FF")
    s+=f'<circle cx="600" cy="70" r="28" fill="{YEL}"/>'
    s+='<rect x="30" y="200" width="620" height="210" fill="#9BD13A" stroke="none"/>'
    s+='<path d="M290,410 L320,300 L140,210 L180,210 L340,290 L360,300 L520,200 L560,200 L380,300 L400,410 Z" fill="#E8DCC4"/>'
    s+='<path d="M60,200 C60,170 100,160 120,180 C140,160 180,170 170,200 Z" fill="#4A4F63"/>'
    s+='<rect x="90" y="150" width="34" height="50" rx="5" fill="#141414" transform="rotate(-10 107 175)"/>'
    s+=tree(600,250,fruit=True).replace('410','250') if False else ''
    s+='<circle cx="580" cy="180" r="22" fill="#2FB3A8"/><circle cx="620" cy="186" r="18" fill="#2FB3A8"/>'
    s+=man(345,240,"flat").replace('r="34"','r="26"')+'<path d="M340,390 L332,408"/><path d="M356,390 L364,408"/>'
    s+=TAIL; open(OUT+"never-marry-two-roads.svg","w").write(s)

# ---- Batch 31: The Locked Door, Timing, Will I Miss It, Compartmentalize ----
def batch31(OUT):
    W,H=680,440
    # 1. A sentry on watch in his own house
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="380" y="320" width="230" height="44" rx="12" fill="#2FB3A8"/><rect x="370" y="290" width="26" height="110" rx="12" fill="#1E8C83"/><rect x="594" y="290" width="26" height="110" rx="12" fill="#1E8C83"/>'
    s+=man(520,256,"happy","#FF8FB1").replace('r="34"','r="28"')
    s+='<rect x="140" y="120" width="140" height="290" fill="#FF3B30"/><path d="M130,120 L210,70 L290,120 Z" fill="#FFF6E5"/><rect x="160" y="160" width="100" height="250" fill="#FFF6E5"/>'
    s+=man(210,200,"squeeze")+'<path d="M206,350 L200,408 M220,350 L226,408"/>'
    s+=f'<path d="M180,160 C180,130 240,130 240,160 Z" fill="#141414"/><path d="M226,246 L250,280"/><line x1="250" y1="200" x2="250" y2="330" stroke="#9C6B3C" stroke-width="6"/>'
    s+=f'<rect x="440" y="316" width="22" height="34" rx="4" fill="{INK}"/>'
    s+=TAIL; open(OUT+"locked-door-sentry.svg","w").write(s)

    # 2. The door was only ever locked from the inside
    s=head(W,H,"#2B3A8F")
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+='<path d="M380,410 L380,120 L500,120 L500,410 Z" fill="#FFE08A"/>'
    s+='<path d="M500,410 L640,410 L560,120 L500,120 Z" fill="#FFF2C2" stroke="none"/>'
    s+='<path d="M380,120 L330,136 L330,404 L380,410 Z" fill="#5A3E9B"/>'
    s+=man(260,174,"happy")+legs(260,324,16)+'<path d="M276,220 L330,260"/><path d="M246,220 L230,290"/>'
    s+='<circle cx="336" cy="262" r="6" fill="#FFD23F"/><path d="M342,262 L360,262 L360,270 M354,262 L354,268" stroke-width="3"/>'
    s+=TAIL; open(OUT+"locked-door-from-inside.svg","w").write(s)

    # 3. He who watches the clouds won't sow
    s=head(W,H,"#7FD3FF")
    s+='<rect x="30" y="320" width="620" height="90" fill="#9C6B3C" stroke="none"/><line x1="30" y1="320" x2="650" y2="320"/>'
    for i in range(6): s+=f'<path d="M{80+i*100},360 q20,-10 40,0" stroke-width="4"/>'
    s+='<path d="M400,100 C380,70 430,50 460,70 C490,50 540,70 530,100 Z" fill="#fff"/><path d="M530,150 C520,130 560,120 580,135 C600,125 630,140 620,160 Z" fill="#fff"/>'
    s+=man(220,90,"flat","#2FB3A8")+'<path d="M216,240 L200,320"/><path d="M234,240 L250,320"/>'
    s+='<path d="M206,136 L180,200"/><path d="M236,136 L270,180 L300,170"/>'
    s+='<path d="M150,190 L200,190 L206,250 C200,270 156,270 150,250 Z" fill="#E8DCC4"/>'
    s+=TAIL; open(OUT+"timing-watching-the-clouds.svg","w").write(s)

    # 4. When the chance comes, hand him this book
    s=head(W,H,"#9BD13A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(220,174,"happy")+legs(220,324,16)+'<path d="M206,220 L190,290"/><path d="M236,220 L300,240 L330,236"/>'
    s+='<rect x="320" y="210" width="56" height="70" rx="4" fill="#FF3B30" transform="rotate(-8 348 245)"/><rect x="330" y="220" width="36" height="8" fill="#fff" stroke="none" transform="rotate(-8 348 245)"/>'
    s+=man(460,174,"blank","#7B4FD6")+legs(460,324,16)+'<path d="M444,220 L380,246"/><path d="M476,220 L492,290"/>'
    s+=TAIL; open(OUT+"miss-it-hand-him-the-book.svg","w").write(s)

    # 5. The same man in every room
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="120" y="120" width="440" height="290" fill="#FFF6E5"/><path d="M100,120 L340,30 L580,120 Z" fill="#FF5A5F"/>'
    s+='<line x1="120" y1="265" x2="560" y2="265" stroke-width="6"/><line x1="340" y1="120" x2="340" y2="410" stroke-width="6"/>'
    for (x,y) in [(230,190),(450,190),(230,335),(450,335)]:
        s+=f'<circle cx="{x}" cy="{y}" r="22" fill="#fff"/><path d="M{x-10},{y-4} q4,-4 8,0 M{x+2},{y-4} q4,-4 8,0" stroke-width="3"/><path d="M{x-6},{y+6} q6,6 12,0" stroke-width="3"/>'
        s+=f'<path d="M{x-16},{y+22} C{x-22},{y+34} {x-20},{y+50} {x-16},{y+56} L{x+16},{y+56} C{x+20},{y+50} {x+22},{y+34} {x+16},{y+22} Z" fill="#2F6BFF"/>'
    s+=TAIL; open(OUT+"compartment-one-man.svg","w").write(s)

# ---- Batch 32: Wrong Reasons, The Easy Way, First Weeks, Whose Voice ----
def batch32(OUT):
    W,H=680,440
    # 1. Day twelve: a cape on, and the same face in the mirror
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="400" y="90" width="180" height="240" rx="12" fill="#9C6B3C"/><rect x="414" y="104" width="152" height="212" rx="6" fill="#E8F4FF"/>'
    s+='<circle cx="490" cy="190" r="30" fill="#fff"/>'+dot(482,184)+dot(496,184)+'<line x1="484" y1="204" x2="498" y2="204" stroke-width="3"/>'
    s+='<path d="M464,226 C456,250 456,300 466,316 L514,316 C522,300 522,250 514,226 Z" fill="#2F6BFF"/>'
    s+='<path d="M200,210 L150,390 L280,390 L240,210 Z" fill="#FF3B30"/>'
    s+=man(220,174,"blank")+legs(220,324,16)+'<path d="M236,220 L300,230 L330,210"/><path d="M206,220 L190,290"/>'
    s+=TAIL; open(OUT+"wrong-reasons-cape-in-mirror.svg","w").write(s)

    # 2. Go outside, eat a real dinner, laugh at something
    s=head(W,H,"#FFD23F")
    s+=f'<circle cx="590" cy="70" r="28" fill="#fff" stroke="none" opacity="0.8"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="150" y="290" width="380" height="16" rx="5" fill="#9C6B3C"/><line x1="170" y1="306" x2="170" y2="408"/><line x1="510" y1="306" x2="510" y2="408"/>'
    for x in (250,340,430): s+=plate(x,286,34,8)
    s+='<path d="M320,282 C326,266 354,266 360,282 Z" fill="#C9965E"/><path d="M228,282 C236,270 262,270 270,282 Z" fill="#9BD13A"/>'
    for i,(x,c,f) in enumerate([(220,"#2F6BFF","happy"),(340,"#FF7A59","happy"),(460,"#2FB3A8","happy")]):
        s+=f'<circle cx="{x}" cy="200" r="28" fill="#fff"/><path d="M{x-12},194 q5,-6 10,0 M{x+4},194 q5,-6 10,0" stroke-width="3"/><path d="M{x-10},208 q10,14 20,0 Z" fill="#5a1414" stroke-width="3"/>'
        s+=f'<path d="M{x-18},228 C{x-26},250 {x-24},276 {x-18},284 L{x+18},284 C{x+24},276 {x+26},250 {x+18},228 Z" fill="{c}"/>'
    for (x1,y1,x2,y2) in [(180,160,166,146),(260,160,274,146),(500,160,514,146)]: s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#FF3B30" stroke-width="4"/>'
    s+=TAIL; open(OUT+"easy-way-real-dinner.svg","w").write(s)

    # 3. The turn signal and the wipers
    s=head(W,H,"#7FD3FF")
    s+=f'<circle cx="590" cy="70" r="28" fill="{YEL}"/>'
    s+='<path d="M40,410 L40,180 C120,130 560,130 640,180 L640,410 Z" fill="#4A4F63"/>'
    s+='<path d="M80,330 L110,170 C200,150 480,150 570,170 L600,330 Z" fill="#BFE3FF"/>'
    s+='<path d="M200,330 L300,200" stroke-width="7"/><path d="M420,330 L520,200" stroke-width="7"/>'
    s+='<path d="M290,214 q10,-6 20,0 M510,214 q10,-6 20,0" stroke-width="3"/>'
    s+='<circle cx="340" cy="390" r="60" fill="none" stroke="#141414" stroke-width="12"/>'
    s+='<circle cx="160" cy="300" r="26" fill="#fff"/><path d="M152,296 l6,0 M166,296 l6,0" stroke-width="3"/><path d="M152,312 q8,-6 16,0" stroke-width="3"/>'
    s+='<path d="M196,260 l10,-14 M206,270 l14,-6" stroke-width="3"/>'
    s+=TAIL; open(OUT+"first-weeks-wipers.svg","w").write(s)

    # 4. Ask the urge to wiggle its fingers
    s=head(W,H,"#9BD13A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(220,174,"happy")+legs(220,324,16)+'<path d="M206,220 L190,290"/><path d="M236,220 L280,170 L290,130"/>'
    s+='<path d="M290,130 l-10,-22 M290,130 l-2,-26 M290,130 l8,-24 M290,130 l14,-18" stroke-width="4"/>'
    for (x1,y1,x2,y2) in [(270,100,262,92),(312,100,320,92)]: s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="4"/>'
    s+=monster(480,404,"bang",0.9,stink=False)
    s+=TAIL; open(OUT+"voice-wiggle-your-fingers.svg","w").write(s)

# ---- Batch 33: Body, Harder for Me, Substitutes, Avoid Temptation ----
def batch33(OUT):
    W,H=680,440
    import math
    # 1. A man with the flu doesn't run a marathon to prove his legs work
    s=head(W,H,"#BFE3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=bed(120,300,400,"#2FB3A8")
    s+='<ellipse cx="180" cy="290" rx="48" ry="16" fill="#fff"/><path d="M220,300 C240,256 460,256 520,300 Z" fill="#FFD23F"/>'
    s+='<circle cx="190" cy="262" r="28" fill="#fff"/><path d="M180,256 q4,4 8,0 M194,256 q4,4 8,0" stroke-width="3"/><path d="M186,272 q6,-3 12,0" stroke-width="3"/>'
    s+=f'<line x1="206" y1="274" x2="232" y2="290" stroke-width="4"/><circle cx="234" cy="291" r="4" fill="{RED}"/>'
    s+='<rect x="168" y="226" width="44" height="12" rx="5" fill="#BFE3FF"/>'
    s+=f'<path d="M560,404 L560,390 C560,380 580,380 590,388 L610,396 L610,404 Z" fill="{RED}"/><path d="M600,404 L600,390 C600,380 620,380 630,388 L648,396 L648,404 Z" fill="{RED}"/>'
    s+=TAIL; open(OUT+"body-flu-no-marathon.svg","w").write(s)

    # 2. The good day and the bad day, side by side
    s=head(W,H,"#7FD3FF")
    s+='<rect x="340" y="0" width="340" height="440" rx="28" fill="#A7AFBD" stroke="none"/><rect x="340" y="0" width="60" height="440" fill="#A7AFBD" stroke="none"/>'
    s+=f'<circle cx="160" cy="90" r="34" fill="{YEL}"/>'
    for i in range(8):
        a=i*math.pi/4; s+=f'<line x1="{160+44*math.cos(a):.0f}" y1="{90+44*math.sin(a):.0f}" x2="{160+58*math.cos(a):.0f}" y2="{90+58*math.sin(a):.0f}" stroke="{YEL}" stroke-width="5"/>'
    s+='<path d="M430,110 C410,80 460,60 490,80 C520,60 570,80 560,110 Z" fill="#6B7080"/>'
    for x in range(440,560,24): s+=f'<line x1="{x}" y1="124" x2="{x-8}" y2="150" stroke="#4FB3FF" stroke-width="4"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(340,174,"flat")+legs(340,324,18)+'<path d="M326,220 L300,280"/><path d="M356,220 L380,280"/>'
    s+=TAIL; open(OUT+"harder-good-day-bad-day.svg","w").write(s)

    # 3. He had his Saturdays back: the antique teapot
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="380" y="300" width="250" height="16" rx="5" fill="#9C6B3C"/><line x1="400" y1="316" x2="400" y2="408"/><line x1="610" y1="316" x2="610" y2="408"/>'
    s+='<path d="M420,300 C420,270 470,270 470,300 Z" fill="#7FD3FF"/><path d="M500,300 L500,260 L530,260 L530,300 Z" fill="#C0C6D0"/><circle cx="580" cy="286" r="14" fill="#FF8FB1"/>'
    s+=man(240,174,"happy")+legs(240,324,16)+'<path d="M226,220 L210,290"/><path d="M256,220 L300,230 L320,210"/>'
    s+='<path d="M300,210 C296,180 360,180 356,210 C356,226 300,226 300,210 Z" fill="#2FB3A8"/><path d="M356,200 L376,188" stroke-width="5"/><path d="M300,200 q-14,0 -12,12" stroke-width="4"/><circle cx="328" cy="184" r="5" fill="#2FB3A8"/>'
    s+=TAIL; open(OUT+"substitutes-teapot.svg","w").write(s)

    # 4. Charge the phone in the kitchen
    s=head(W,H,"#2B3A8F")
    s+=moon(600,60,16)
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+='<rect x="40" y="300" width="250" height="110" fill="#FFF6E5"/><rect x="30" y="286" width="270" height="16" fill="#C9965E"/>'
    s+=f'<rect x="150" y="250" width="22" height="36" rx="4" fill="{INK}"/><path d="M161,286 C161,300 200,296 210,330" stroke-width="3"/><rect x="204" y="326" width="14" height="10" fill="#fff" stroke-width="3"/>'
    s+='<path d="M380,410 L380,380 L420,380 L420,350 L460,350 L460,320 L500,320 L500,290 L540,290 L540,260 L650,260"/>'
    s+=man(470,170,"happy")+'<path d="M466,320 L460,350 M484,320 L500,290"/><path d="M456,216 L440,270"/><path d="M486,216 L500,260"/>'
    s+=TAIL; open(OUT+"temptation-phone-in-the-kitchen.svg","w").write(s)

    # 5. Joseph ran, and left his coat behind
    s=head(W,H,"#C9965E")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="40" y="80" width="40" height="330" fill="#FFF6E5"/><rect x="200" y="80" width="40" height="330" fill="#FFF6E5"/><path d="M30,80 L250,80 L240,56 L40,56 Z" fill="#E8DCC4"/>'
    s+='<path d="M120,404 C140,370 200,370 230,404 Z" fill="#7B4FD6"/><path d="M140,390 l20,-10 M180,388 l16,6" stroke="#FFD23F" stroke-width="4"/>'
    s+='<g transform="rotate(14 470 260)">'+man(470,170,"squeeze","#FFF6E5")+'</g>'
    s+='<path d="M440,320 L390,370 L370,360"/><path d="M466,322 L530,370 L540,404"/>'
    s+='<path d="M456,220 L410,250"/><path d="M490,226 L540,200"/>'
    for y in (200,250,300): s+=f'<line x1="{360}" y1="{y}" x2="{320}" y2="{y}" stroke-width="4"/>'
    s+=TAIL; open(OUT+"temptation-joseph-ran.svg","w").write(s)

# ---- Batch 34: The Moment You Know, Fit for Service, Not Drinking Bleach, The Final Step ----
def bottle(x,y,col="#fff"):
    return f'<path d="M{x-24},{y} L{x-24},{y-70} C{x-24},{y-86} {x-12},{y-90} {x-10},{y-100} L{x+10},{y-100} C{x+12},{y-90} {x+24},{y-86} {x+24},{y-70} L{x+24},{y} Z" fill="{col}"/><rect x="{x-12}" y="{y-114}" width="24" height="16" rx="3" fill="#FF3B30"/><path d="M{x-12},{y-50} l24,0 M{x-12},{y-36} l24,0" stroke="#4FB3FF" stroke-width="4"/>'
def batch34(OUT):
    W,H=680,440
    import math
    # 1. A hotel room on a business trip, and he coped perfectly well
    s=head(W,H,"#7B4FD6")
    s+=moon(600,60,16)+stars([(520,40),(560,100)])
    s+='<rect x="480" y="30" width="170" height="130" fill="#1B2459"/><line x1="565" y1="30" x2="565" y2="160"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=bed(110,310,380,"#FFF6E5")
    s+='<ellipse cx="170" cy="300" rx="46" ry="16" fill="#fff"/><path d="M220,310 C240,276 440,276 490,310 Z" fill="#7FD3FF"/>'
    s+='<circle cx="190" cy="250" r="28" fill="#fff"/><path d="M180,244 q4,-4 8,0 M194,244 q4,-4 8,0" stroke-width="3"/><path d="M184,260 q8,6 16,0" stroke-width="3"/>'
    s+='<path d="M210,270 L240,256"/><path d="M226,230 L276,226 L270,270 L222,276 Z" fill="#FF3B30"/><line x1="248" y1="228" x2="246" y2="274" stroke-width="3"/>'
    s+=f'<rect x="530" y="330" width="80" height="80" fill="#9C6B3C"/><rect x="556" y="318" width="24" height="12" rx="3" fill="{INK}"/>'
    s+=TAIL; open(OUT+"moment-hotel-room.svg","w").write(s)

    # 2. Here am I. Send me.
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    for i,(x,c) in enumerate([(100,"#C0C6D0"),(190,"#C0C6D0"),(450,"#C0C6D0"),(560,"#C0C6D0")]):
        s+=f'<circle cx="{x}" cy="230" r="24" fill="#fff"/>'+dot(x-6,226,3)+dot(x+6,226,3)+f'<path d="M{x-18},254 C{x-26},290 {x-24},340 {x-18},360 L{x+18},360 C{x+24},340 {x+26},290 {x+18},254 Z" fill="{c}"/><path d="M{x-6},360 L{x-8},408 M{x+6},360 L{x+8},408"/>'
    s+=man(320,174,"happy")+legs(320,324,16)+'<path d="M306,220 L290,290"/><path d="M336,220 L360,140 L366,90"/>'
    for (x1,y1,x2,y2) in [(340,86,326,74),(366,72,366,54),(392,86,406,74)]: s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="5"/>'
    s+=TAIL; open(OUT+"fit-here-am-i.svg","w").write(s)

    # 3. The Bleachstronaut and his medal
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="400" y="300" width="220" height="16" rx="5" fill="#9C6B3C"/><line x1="420" y1="316" x2="420" y2="408"/><line x1="600" y1="316" x2="600" y2="408"/>'
    s+=bottle(520,300)
    s+=man(240,190,"squeeze","#fff")+legs(240,340,16).replace('86','70')
    s+='<circle cx="240" cy="190" r="50" fill="#BFE3FF" opacity="0.6"/><circle cx="240" cy="190" r="50" fill="none" stroke-width="5"/>'
    s+='<path d="M226,236 L190,280"/><path d="M256,236 L300,250 L330,230"/><path d="M330,230 l-6,-14 M330,230 l12,-8" stroke-width="4"/>'
    s+=f'<path d="M230,250 L240,272 L250,250" stroke="{RED}" stroke-width="4"/><circle cx="240" cy="282" r="12" fill="{YEL}"/>'
    s+=TAIL; open(OUT+"bleach-bleachstronaut.svg","w").write(s)

    # 4. Go somewhere you can be alone and speak out loud
    s=head(W,H,"#2B3A8F")
    s+=moon(600,70,18)+stars([(80,60),(160,110),(470,50)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+='<rect x="430" y="160" width="140" height="140" fill="#1B2459"/><line x1="500" y1="160" x2="500" y2="300"/><line x1="430" y1="230" x2="570" y2="230"/>'
    s+='<circle cx="290" cy="216" r="34" fill="#fff"/><path d="M276,210 q5,4 10,0 M294,210 q5,4 10,0" stroke-width="3.5"/><line x1="284" y1="230" x2="298" y2="230" stroke-width="3.5"/>'
    s+='<path d="M270,252 C254,276 254,320 266,346 L310,346 C322,320 322,276 306,252 Z" fill="#2F6BFF"/>'
    s+='<path d="M270,346 L240,350 L236,408 M306,346 L330,404 L280,408"/>'
    s+='<path d="M276,272 L300,300 L292,272 Z" fill="#fff"/><path d="M300,270 L300,302"/>'
    s+=TAIL; open(OUT+"final-step-kneel.svg","w").write(s)

    # 5. YES! I'M FREE!
    s=head(W,H,"#9BD13A")
    s+=f'<circle cx="560" cy="80" r="34" fill="{YEL}"/>'
    for i in range(8):
        a=i*math.pi/4; s+=f'<line x1="{560+44*math.cos(a):.0f}" y1="{80+44*math.sin(a):.0f}" x2="{560+60*math.cos(a):.0f}" y2="{80+60*math.sin(a):.0f}" stroke="{YEL}" stroke-width="5"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<circle cx="320" cy="174" r="34" fill="#fff"/><path d="M306,166 q5,-6 10,0 M324,166 q5,-6 10,0" stroke-width="3.5"/><path d="M306,182 q14,22 28,0 Z" fill="#5a1414" stroke-width="3.5"/>'
    s+='<path d="M304,212 C288,238 288,298 302,326 L340,326 C350,298 348,238 334,212 Z" fill="#2F6BFF"/>'+legs(320,324,22)
    s+='<path d="M304,230 L250,160 L240,120"/><path d="M334,230 L390,160 L400,120"/>'
    for (x1,y1,x2,y2) in [(220,110,200,96),(230,140,206,140),(420,110,440,96),(410,140,434,140),(320,100,320,78)]: s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="5"/>'
    s+=monster(560,404,"dangle",0.5,stink=False)
    s+='<path d="M600,404 L640,400" stroke-dasharray="4 8" stroke-width="3"/>'
    s+=TAIL; open(OUT+"final-step-im-free.svg","w").write(s)

def batch35(OUT):
    W,H=680,440
    import math
    # 1. Drying a dish; an old thought drifts past, and he smiles
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="380" y="60" width="200" height="140" fill="#7FD3FF"/><line x1="480" y1="60" x2="480" y2="200"/><line x1="380" y1="130" x2="580" y2="130"/>'
    s+='<rect x="340" y="250" width="290" height="160" fill="#FFF6E5"/><rect x="380" y="236" width="210" height="20" rx="6" fill="#C0C6D0"/>'
    s+=man(240,180,"happy","#2FB3A8")+legs(240,330,14)
    s+='<path d="M224,220 L280,270 L300,256"/><path d="M254,222 L300,240"/>'
    s+='<ellipse cx="312" cy="250" rx="28" ry="10" fill="#fff" transform="rotate(-20 312 250)"/><path d="M296,236 L320,272" stroke="#FF8FB1" stroke-width="8"/>'
    for (x,y,r) in [(196,130,5),(176,108,8)]: s+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity="0.7"/>'
    s+='<ellipse cx="120" cy="70" rx="64" ry="40" fill="#fff" opacity="0.55"/>'
    s+='<rect x="104" y="48" width="30" height="46" rx="5" fill="#141414" opacity="0.35"/>'
    s+=TAIL; open(OUT+"ring-drying-dish.svg","w").write(s)

    # 2. Tell one man: two men on a bench with coffee
    s=head(W,H,"#9BD13A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=tree(580,410,False) if False else ''
    s+='<rect x="150" y="300" width="380" height="18" rx="6" fill="#9C6B3C"/><rect x="150" y="250" width="380" height="14" rx="6" fill="#9C6B3C"/><line x1="170" y1="318" x2="170" y2="408"/><line x1="510" y1="318" x2="510" y2="408"/>'
    s+=man(260,186,"flat","#2F6BFF")+'<path d="M256,336 L220,340 L214,408"/><path d="M274,336 L240,348 L240,408"/>'
    s+=man(420,186,"happy","#FF7A59")+'<path d="M416,336 L450,340 L456,408"/><path d="M434,336 L470,348 L466,408"/>'
    s+='<path d="M246,226 L230,280 L270,292"/><rect x="266" y="276" width="22" height="28" rx="4" fill="#fff"/>'
    s+='<path d="M406,226 L360,250 L320,232" /><path d="M434,226 L440,280 L410,292"/><rect x="392" y="276" width="22" height="28" rx="4" fill="#fff"/>'
    for (x1,y1,x2,y2) in [(300,170,316,160),(302,190,322,190)]: s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="4"/>'
    s+=f'<circle cx="590" cy="80" r="30" fill="{YEL}"/>'
    s+=TAIL; open(OUT+"tell-one-man.svg","w").write(s)

    # 3. Falls seven times and rises up again: scuffs behind, walking on
    s=head(W,H,"#7FD3FF")
    s+='<path d="M30,380 C200,370 420,390 650,370 L650,410 L30,410 Z" fill="#E8C27A"/>'
    for i,x in enumerate([60,110,160,210,260,310,360]):
        s+=f'<path d="M{x},{392-i} q10,-8 20,0 q-10,6 -20,0 Z" fill="#9C6B3C" stroke-width="3"/>'
    s+=man(500,190,"happy","#FFD23F")+'<path d="M496,340 L470,408"/><path d="M514,340 L548,404"/>'
    s+='<path d="M484,230 L452,290"/><path d="M516,230 L560,270"/>'
    s+='<path d="M470,310 l-12,6 M476,326 l-14,2" stroke="#9C6B3C" stroke-width="4"/>'
    s+=TAIL; open(OUT+"falls-seven-rises.svg","w").write(s)

    # 4. Step outside and stand in the parking lot for five minutes
    s=head(W,H,"#FF8FB1")
    s+=f'<circle cx="110" cy="80" r="34" fill="{YEL}"/>'
    s+='<rect x="30" y="330" width="620" height="80" fill="#C0C6D0" stroke="none"/><line x1="30" y1="330" x2="650" y2="330"/>'
    for x in (200,330,460,590): s+=f'<line x1="{x}" y1="340" x2="{x-20}" y2="404" stroke="#fff" stroke-width="5"/>'
    s+='<g transform="translate(0,34)"><path d="M380,320 L390,284 L430,270 L520,270 L560,290 L590,296 L590,322 Z" fill="#2FB3A8"/><circle cx="420" cy="324" r="16" fill="#141414"/><circle cx="552" cy="324" r="16" fill="#141414"/><path d="M440,278 L450,292 L500,292 L500,278 Z" fill="#fff"/></g>'
    s+=man(230,166,"blank","#7B4FD6")+legs(230,316,14)
    s+='<path d="M214,206 L196,270"/><path d="M244,206 L262,270"/>'
    for i in range(3): s+=f'<path d="M{270+i*14},{150-i*10} q12,-6 22,0" stroke="#fff" stroke-width="4"/>'
    s+=TAIL; open(OUT+"parking-lot-breathe.svg","w").write(s)

    # 5. "May as well": the pipsqueak holds up a sign; the man walks past
    s=head(W,H,"#FF7A59")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=monster(190,404,"bang",0.9)
    s+='<line x1="230" y1="380" x2="250" y2="210" stroke-width="6"/><rect x="150" y="140" width="210" height="80" rx="8" fill="#fff" transform="rotate(-6 255 180)"/>'
    s+='<text x="168" y="178" font-family="Arial" font-weight="bold" font-size="24" fill="#141414" stroke="none" transform="rotate(-6 255 180)">MAY AS WELL!</text>'
    s+='<text x="196" y="206" font-family="Arial" font-weight="bold" font-size="16" fill="#141414" stroke="none" transform="rotate(-6 255 180)">(you ruined it!)</text>'
    s+=man(510,190,"happy","#2F6BFF")+'<path d="M506,340 L480,408"/><path d="M524,340 L560,404"/>'
    s+='<path d="M494,230 L470,300"/><path d="M526,230 L560,296"/>'
    s+='<path d="M600,250 l30,0 m-10,-10 l10,10 l-10,10" stroke-width="5"/>'
    s+=TAIL; open(OUT+"may-as-well.svg","w").write(s)

    # 6. Restore him gently: a hand from the shore
    s=head(W,H,"#7FD3FF")
    s+='<g transform="translate(-10,150) rotate(18 125 155)"><path d="M60,140 L190,140 L170,170 L80,170 Z" fill="#9C6B3C"/><line x1="128" y1="140" x2="128" y2="70"/><path d="M128,74 L170,100 L128,120 Z" fill="#fff"/></g>'
    s+='<path d="M30,300 C150,290 250,310 360,300 L360,410 L30,410 Z" fill="#2F6BFF"/>'
    for x in (60,140,220,300): s+=f'<path d="M{x},320 q14,-10 28,0" stroke="#fff" stroke-width="4"/>'
    s+='<path d="M330,300 C400,280 520,300 650,280 L650,410 L330,410 Z" fill="#E8C27A"/>'
    s+='<circle cx="230" cy="290" r="26" fill="#fff"/>'+dot(224,284,3)+dot(238,284,3)+'<path d="M226,300 q6,-4 12,0" stroke-width="3"/>'
    s+='<path d="M250,300 L300,258"/>'
    s+=man(440,150,"flat","#FFD23F")+'<path d="M436,300 L420,330 L384,312"/><path d="M454,300 L470,360 L480,404"/>'
    s+='<path d="M426,190 L360,236 L306,252"/><path d="M454,190 L476,250"/>'
    s+='<circle cx="304" cy="254" r="9" fill="#fff"/>'
    s+=TAIL; open(OUT+"reach-hand.svg","w").write(s)

    # 7. Ten rules on a card in your shirt pocket
    s=head(W,H,"#2FB3A8")
    s+='<path d="M140,440 L160,120 C240,90 440,90 520,120 L540,440 Z" fill="#2F6BFF"/>'
    s+='<path d="M300,120 L340,190 L380,120"/>'
    s+='<rect x="380" y="170" width="110" height="140" rx="6" fill="#FFF6E5" transform="rotate(4 435 240)"/>'
    for i in range(6): s+=f'<line x1="{396}" y1="{204+i*16}" x2="{470-(i%3)*12}" y2="{206+i*16}" stroke-width="3" transform="rotate(4 435 240)"/>'
    s+=f'<path d="M398,186 l6,6 l12,-12" stroke="{RED}" stroke-width="5" transform="rotate(4 435 240)"/>'
    s+='<rect x="360" y="250" width="150" height="90" rx="6" fill="#2457D6"/><line x1="360" y1="250" x2="510" y2="250" stroke-width="6"/>'
    s+=TAIL; open(OUT+"pocket-card.svg","w").write(s)

    # 8. Open the windows
    s=head(W,H,"#7FD3FF")
    s+=f'<circle cx="590" cy="80" r="34" fill="{YEL}"/>'
    for i in range(8):
        a=i*math.pi/4; s+=f'<line x1="{590+44*math.cos(a):.0f}" y1="{80+44*math.sin(a):.0f}" x2="{590+58*math.cos(a):.0f}" y2="{80+58*math.sin(a):.0f}" stroke="{YEL}" stroke-width="5"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M140,190 L320,80 L500,190 Z" fill="#FF5A5F"/><rect x="160" y="190" width="320" height="220" fill="#FFF6E5"/>'
    s+='<rect x="290" y="320" width="60" height="90" fill="#5A3E9B"/>'
    for (x,y) in [(190,220),(380,220)]:
        s+=f'<rect x="{x}" y="{y}" width="70" height="70" fill="{YEL}"/>'
        s+=f'<path d="M{x},{y} L{x-26},{y+12} L{x-26},{y+64} L{x},{y+70} Z" fill="#7FD3FF"/><path d="M{x+70},{y} L{x+96},{y+12} L{x+96},{y+64} L{x+70},{y+70} Z" fill="#7FD3FF"/>'
        s+=f'<path d="M{x+10},{y+4} C{x+20},{y+30} {x+4},{y+50} {x+16},{y+66}" stroke="#FF8FB1" stroke-width="6"/><path d="M{x+60},{y+4} C{x+50},{y+30} {x+66},{y+50} {x+54},{y+66}" stroke="#FF8FB1" stroke-width="6"/>'
    for (x,y) in [(90,250),(560,260),(110,320)]: s+=f'<path d="M{x},{y} q14,-10 28,0 q14,10 28,0" stroke="#fff" stroke-width="4"/>'
    s+=bird(560,170)+bird(600,200)
    s+=TAIL; open(OUT+"open-windows.svg","w").write(s)

    # 9. A father explains, calmly, on the porch step
    s=head(W,H,"#FF8FB1")
    s+='<rect x="60" y="330" width="560" height="30" fill="#9C6B3C"/><rect x="60" y="360" width="560" height="50" fill="#7A5230"/><line x1="30" y1="410" x2="650" y2="410"/>'
    s+=door(90,100,110,230,"#5A3E9B")
    s+=man(330,184,"flat","#2F6BFF")+'<path d="M326,334 L290,340 L286,406"/><path d="M344,334 L310,350 L312,406"/>'
    s+='<path d="M316,224 L300,290 L330,310"/><path d="M344,224 L400,250"/>'
    s+=man(460,224,"happy","#FFD23F").replace('r="34"','r="26"')+'<path d="M456,374 L486,378 L490,406"/><path d="M470,374 L500,384 L502,406"/>'
    s+='<path d="M446,262 L420,300"/><path d="M472,262 L486,320"/>'
    s+=f'<circle cx="590" cy="70" r="28" fill="{YEL}"/>'
    s+=TAIL; open(OUT+"father-son-talk.svg","w").write(s)

    # 10. Mention it once, kindly, and leave it where he'll see it
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="120" y="290" width="440" height="20" rx="6" fill="#9C6B3C"/><line x1="150" y1="310" x2="150" y2="408"/><line x1="530" y1="310" x2="530" y2="408"/>'
    s+='<path d="M250,290 L270,240 L430,240 L410,290 Z" fill="#FF5A5F"/><line x1="340" y1="244" x2="330" y2="288" stroke-width="4"/>'
    s+=f'<path d="M318,250 L326,250 L326,262 L334,262 L334,270 L326,270 L326,282 L318,282 L318,270 L310,270 L310,262 L318,262 Z" fill="#fff" stroke-width="2.5" transform="translate(42,0)"/>'
    s+='<rect x="460" y="246" width="36" height="44" rx="6" fill="#fff"/><path d="M496,256 q16,4 0,22"/>'
    for i in range(3): s+=f'<path d="M{470+i*10},236 q-6,-10 0,-20" stroke="#fff" stroke-width="3"/>'
    s+='<rect x="150" y="160" width="20" height="130" fill="#C0C6D0"/><path d="M120,160 L200,160 L180,110 L140,110 Z" fill="#fff"/>'
    s+=TAIL; open(OUT+"book-on-table.svg","w").write(s)

def woman(x,y,dress="#FFD23F",hair="#9C6B3C",face="happy"):
    o=f'<path d="M{x-38},{y} C{x-40},{y-50} {x+40},{y-50} {x+36},{y} L{x+40},{y+46} L{x-40},{y+46} Z" fill="{hair}"/>'
    o+=f'<path d="M{x-14},{y+38} C{x-30},{y+70} {x-40},{y+130} {x-48},{y+162} L{x+50},{y+162} C{x+42},{y+130} {x+30},{y+70} {x+16},{y+38} Z" fill="{dress}"/>'
    o+=f'<circle cx="{x}" cy="{y}" r="34" fill="#fff"/><path d="M{x-36},{y-12} C{x-30},{y-42} {x+30},{y-42} {x+34},{y-10} C{x+10},{y-24} {x-16},{y-22} {x-36},{y-12} Z" fill="{hair}"/>'
    if face=="happy": o+=f'<path d="M{x-12},{y-4} q5,-6 10,0" stroke-width="3.5"/><path d="M{x+4},{y-4} q5,-6 10,0" stroke-width="3.5"/><path d="M{x-8},{y+12} q8,9 16,0" stroke-width="3.5"/>'
    elif face=="pout": o+=dot(x-6,y-4)+dot(x+8,y-4)+f'<ellipse cx="{x+1}" cy="{y+14}" rx="6" ry="5" fill="#FF5A7A" stroke-width="3"/>'
    else: o+=dot(x-6,y-4)+dot(x+8,y-4)+f'<line x1="{x-4}" y1="{y+14}" x2="{x+8}" y2="{y+14}" stroke-width="3.5"/>'
    return o
def T(x,y,t,size=20,col="#141414",anchor="middle",rot=None):
    r=f' transform="rotate({rot} {x} {y})"' if rot is not None else ''
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Arial" font-weight="bold" font-size="{size}" fill="{col}" stroke="none"{r}>{t}</text>'
def batch36(OUT):
    W,H=680,440
    import math
    # 1. Diagram: YOU are that bird
    s=head(W,H,"#FFF6E5")
    s+='<line x1="340" y1="30" x2="340" y2="410" stroke-dasharray="10 12" stroke-width="4"/>'
    s+=T(170,60,"THE BIRD",30)+T(510,60,"YOU",30)
    s+='<line x1="30" y1="380" x2="320" y2="380"/><line x1="360" y1="380" x2="650" y2="380"/>'
    s+='<ellipse cx="190" cy="270" rx="96" ry="84" fill="#fff"/>'
    for (x,y,r) in [(150,240,13),(210,220,10),(230,290,15),(165,305,10),(195,262,8),(255,250,8)]:
        s+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SHIRT}" stroke="none"/>'
    s+='<g transform="rotate(-25 200 180)"><ellipse cx="200" cy="180" rx="26" ry="18" fill="#FF7A59"/><circle cx="222" cy="166" r="12" fill="#FF7A59"/><path d="M233,164 L246,168 L233,172 Z" fill="#FFD23F" stroke-width="3"/>'+dot(224,163,2.6)+'</g>'
    s+='<ellipse cx="70" cy="372" rx="36" ry="10" fill="#C9A26B"/>'
    for x in (58,82): s+=f'<ellipse cx="{x}" cy="364" rx="9" ry="12" fill="#BFE3FF"/>'
    s+=T(74,338,"brr",27,"#2F6BFF")
    s+=T(230,422,"the plaster egg",27)+T(64,422,"her own",27)
    # right: a man glued to a glowing phone; a grown woman, as tall as he is, says hi beside him
    s+='<rect x="388" y="160" width="60" height="104" rx="10" fill="#141414"/><rect x="395" y="169" width="46" height="86" rx="4" fill="#FFF36B" stroke-width="3"/>'
    for i in range(10):
        a=i*math.pi/5; s+=f'<line x1="{418+54*math.cos(a):.0f}" y1="{212+54*math.sin(a):.0f}" x2="{418+68*math.cos(a):.0f}" y2="{212+68*math.sin(a):.0f}" stroke="#FFB800" stroke-width="5"/>'
    s+=heart(418,215,0.75)+'<path d="M402,182 l6,6 m0,-6 l-6,6 M432,238 l6,6 m0,-6 l-6,6" stroke="#FF5FA2" stroke-width="3"/>'
    s+=man(505,200,"blank","#7B4FD6").replace('r="34"','r="28"')+'<path d="M501,352 L485,380"/><path d="M517,352 L535,380"/><path d="M491,236 L448,226"/><path d="M515,236 L452,246"/>'
    s+='<g transform="translate(598,212) scale(0.8)">'+woman(0,0,"#FFD23F","#3B2A1A","flat")
    s+='<path d="M-20,162 L-24,210 M20,162 L24,210"/><path d="M-30,212 L-18,212 M18,212 L30,212" stroke-width="6"/>'
    s+='<path d="M12,40 L-34,120" stroke-width="4"/><rect x="-52" y="114" width="34" height="28" rx="6" fill="#FF5A5F"/></g>'
    s+=T(424,422,"the screen",27)+T(592,422,"real life",27)
    s+=T(598,166,"hi?",27)
    s+=TAIL; open(OUT+"egg-bird-and-real-woman.svg","w").write(s)

    # 2. Take two hundred: ring light, photographer, editing sliders
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=woman(170,170,"#7FD3FF","#3B2A1A","pout")+'<path d="M146,332 L136,408"/><path d="M190,332 L210,408"/>'
    s+='<path d="M156,214 L120,250 L150,270"/><path d="M186,214 L214,160 L200,140"/>'
    s+='<circle cx="320" cy="150" r="54" fill="none" stroke="#fff" stroke-width="16"/><circle cx="320" cy="150" r="54" fill="none"/><circle cx="320" cy="150" r="38" fill="none"/><line x1="320" y1="204" x2="320" y2="408"/><path d="M290,408 L320,370 L350,408"/>'
    s+=man(470,190,"squeeze","#2FB3A8").replace('r="34"','r="28"')+'<path d="M466,342 L450,408"/><path d="M482,342 L500,408"/>'
    s+='<rect x="400" y="200" width="50" height="34" rx="6" fill="#141414"/><circle cx="414" cy="217" r="10" fill="#7FD3FF"/><path d="M456,230 L440,222 M480,232 L452,210"/>'
    s+='<rect x="520" y="90" width="130" height="50" rx="8" fill="#fff"/>'+T(585,124,"TAKE 214",22,"#FF3B30")
    s+='<rect x="530" y="290" width="120" height="80" rx="6" fill="#141414"/><rect x="538" y="298" width="104" height="64" fill="#fff" stroke-width="2"/>'
    for i,(lab,pos) in enumerate([("smooth",0.9),("slim",0.8),("glow",0.95)]):
        y=312+i*18; s+=f'<line x1="548" y1="{y}" x2="632" y2="{y}" stroke-width="3"/><circle cx="{548+84*pos:.0f}" cy="{y}" r="5" fill="#FF3B30" stroke-width="2"/>'
    s+=TAIL; open(OUT+"egg-take-two-hundred.svg","w").write(s)

    # 3. You're the lab rat: a little man in a maze, a phone at the end, two white coats with clipboards
    s=head(W,H,"#9BD13A")
    s+='<rect x="60" y="200" width="400" height="200" fill="#FFF6E5"/>'
    for d in ["M60,250 L160,250","M200,200 L200,300","M120,300 L280,300 L280,350","M240,250 L360,250","M320,300 L420,300","M400,200 L400,260","M160,350 L160,400","M360,350 L460,350"]:
        s+=f'<path d="{d}" stroke-width="7"/>'
    s+='<rect x="60" y="200" width="400" height="200" fill="none" stroke-width="7"/>'
    s+='<rect x="420" y="364" width="22" height="32" rx="4" fill="#141414"/><rect x="424" y="368" width="14" height="22" fill="#FFF36B" stroke-width="2"/>'
    s+='<circle cx="100" cy="330" r="12" fill="#fff"/>'+dot(97,328,2.2)+dot(104,328,2.2)+'<path d="M100,342 L100,372 M100,352 L90,346 M100,352 L112,358 M100,372 L92,388 M100,372 L108,388" stroke-width="4"/>'
    for (x,lab) in [(520,"A"),(610,"B")]:
        s+=man(x,140,"flat","#fff").replace('r="34"','r="26"')+f'<path d="M{x-4},290 L{x-12},404"/><path d="M{x+10},290 L{x+18},404"/>'
        s+=f'<rect x="{x-30}" y="196" width="34" height="44" rx="4" fill="#9C6B3C"/><rect x="{x-26}" y="204" width="26" height="32" fill="#fff" stroke-width="2"/>'+T(x-13,228,lab,18,"#FF3B30")
    s+=TAIL; open(OUT+"egg-lab-rat.svg","w").write(s)

    # 4. The beetle in love with a beer bottle
    s=head(W,H,"#FFD23F")
    s+='<path d="M30,380 C200,370 420,390 650,372 L650,410 L30,410 Z" fill="#E8C27A"/>'
    s+='<g transform="rotate(-8 360 330)"><path d="M180,300 L420,300 C450,300 470,310 480,320 L560,326 L560,346 L480,350 C470,360 450,370 420,370 L180,370 C170,370 164,360 164,335 C164,310 170,300 180,300 Z" fill="#8B4A1C"/>'
    s+='<rect x="556" y="322" width="18" height="28" rx="3" fill="#C0C6D0"/>'
    for i in range(7): s+=f'<circle cx="{186+i*0+0}" cy="{306+i*9}" r="3.5" fill="#5a2a0c" stroke="none"/>'
    s+='<path d="M230,312 L400,312" stroke="#fff" stroke-width="5" opacity="0.6"/></g>'
    s+='<g transform="translate(320,270) rotate(-10)"><ellipse cx="0" cy="0" rx="46" ry="24" fill="#B5651D"/><line x1="-40" y1="0" x2="40" y2="0" stroke-width="3"/><circle cx="52" cy="-6" r="14" fill="#B5651D"/>'+dot(56,-10,3)+'<path d="M60,-18 q14,-14 26,-10 M58,-14 q16,-4 24,6" stroke-width="3"/>'
    for dx in (-24,0,24): s+=f'<path d="M{dx},20 L{dx-8},40"/>'
    s+='</g>'
    s+=heart(390,190,0.8)+heart(430,150,0.55)+heart(360,140,0.45)
    s+='<g transform="translate(120,360) scale(0.6)"><ellipse cx="0" cy="0" rx="46" ry="24" fill="#B5651D"/><line x1="-40" y1="0" x2="40" y2="0" stroke-width="3"/><circle cx="-52" cy="-4" r="14" fill="#B5651D"/>'+dot(-56,-8,3)+'</g>'
    s+=T(120,320,"hello?",18)
    for x in (560,590): s+=f'<circle cx="{x}" cy="392" r="5" fill="#141414"/><circle cx="{x+10}" cy="392" r="4" fill="#141414"/>'
    s+=TAIL; open(OUT+"egg-beetle-bottle.svg","w").write(s)

    # 5. Cartoons: a grown man walks past the TV with his coffee
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="80" y="250" width="200" height="30" fill="#9C6B3C"/><line x1="100" y1="280" x2="100" y2="408"/><line x1="260" y1="280" x2="260" y2="408"/>'
    s+='<rect x="90" y="120" width="180" height="130" rx="12" fill="#141414"/><rect x="104" y="134" width="152" height="102" fill="#FFF36B" stroke-width="3"/>'
    s+='<circle cx="150" cy="190" r="22" fill="#FF7A59"/>'+dot(144,186,3)+dot(156,186,3)+'<path d="M142,198 q8,8 16,0" stroke-width="3"/><path d="M134,170 L128,150 L144,166 M166,166 L172,150 L156,170" fill="#FF7A59" stroke-width="3"/>'
    s+='<circle cx="212" cy="196" r="16" fill="#2FB3A8"/>'+dot(208,192,2.5)+dot(217,192,2.5)+T(232,168,"BOING!",16,"#FF3B30")
    s+=man(460,170,"blank","#fff")+'<path d="M456,320 L430,406"/><path d="M474,320 L504,404"/>'
    s+='<path d="M444,210 L420,286"/><path d="M474,210 L500,250 L520,240"/><rect x="514" y="222" width="22" height="28" rx="4" fill="#fff"/>'
    s+='<path d="M454,208 L462,230 L470,208" fill="#FF3B30" stroke-width="3"/>'
    s+='<rect x="400" y="290" width="44" height="34" rx="4" fill="#9C6B3C"/>'
    s+=door(560,180,80,230,"#5A3E9B")
    s+=TAIL; open(OUT+"stolen-cartoons.svg","w").write(s)

    # 6. Put away childish things: a man boxes up his old toys
    s=head(W,H,"#FF7A59")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<path d="M330,300 L530,300 L520,408 L340,408 Z" fill="#C9A26B"/><path d="M330,300 L300,260 L360,260 L370,300 M530,300 L560,260 L500,260 L490,300" fill="#E8C27A"/>'
    s+=T(430,366,"CHILDISH THINGS",17)
    s+='<rect x="380" y="270" width="36" height="36" fill="#FF3B30"/>'+T(398,296,"A",22,"#fff")
    s+='<circle cx="460" cy="282" r="20" fill="#FFD23F"/><circle cx="446" cy="264" r="8" fill="#FFD23F"/><circle cx="474" cy="264" r="8" fill="#FFD23F"/>'+dot(454,280,2.5)+dot(466,280,2.5)
    s+='<path d="M494,290 L510,240" stroke-width="5"/><circle cx="512" cy="232" r="10" fill="#7FD3FF"/>'
    s+=man(200,170,"happy","#2F6BFF")+legs(200,320,16)
    s+='<path d="M186,210 L240,250 L280,240"/><path d="M214,210 L270,226"/>'
    s+='<path d="M262,226 L272,206 L304,206 L316,226 Z" fill="#FF3B30"/><rect x="256" y="224" width="68" height="18" rx="5" fill="#FF3B30"/><circle cx="272" cy="244" r="8" fill="#141414"/><circle cx="308" cy="244" r="8" fill="#141414"/>'
    s+='<rect x="560" y="110" width="80" height="14" fill="#9C6B3C"/><rect x="570" y="70" width="18" height="40" fill="#2FB3A8"/><rect x="592" y="76" width="16" height="34" fill="#FFD23F"/><rect x="612" y="66" width="18" height="44" fill="#FF8FB1"/>'
    s+=TAIL; open(OUT+"stolen-childish-things.svg","w").write(s)

def batch37(OUT):
    W,H=680,440
    # 1. A fish would tell you the worm was delicious (But It Feels Good)
    s=head(W,H,"#33C3D6")
    s+='<path d="M30,110 q40,-14 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0" stroke="#fff" stroke-width="4"/>'
    s+='<line x1="430" y1="20" x2="430" y2="250" stroke-width="3"/>'
    s+='<path d="M430,250 L430,300 q0,26 -22,26 q-20,0 -20,-20" stroke="#999" stroke-width="6"/><path d="M388,306 l-10,-14 l16,4" stroke="#999" stroke-width="5"/>'
    s+='<path d="M424,262 q-24,10 -6,22 q20,12 -2,24 q-18,10 0,20" stroke="#FF8FA3" stroke-width="12"/>'
    s+='<g transform="translate(296,300)"><path d="M-120,0 C-90,-60 40,-60 90,0 C40,60 -90,60 -120,0 Z" fill="#FF7A59"/><path d="M-120,0 L-170,-40 L-160,0 L-170,40 Z" fill="#FF7A59"/>'
    s+='<circle cx="50" cy="-12" r="14" fill="#fff"/>'+dot(55,-12,5)+'<path d="M40,-30 l18,4" stroke-width="3"/>'
    s+='<path d="M76,8 q10,6 18,-2" stroke-width="4"/><path d="M-40,-30 q10,30 0,60 M-10,-34 q10,34 0,68" stroke-width="3"/></g>'
    s+='<circle cx="330" cy="230" r="8" fill="#fff"/><circle cx="318" cy="206" r="6" fill="#fff"/><circle cx="326" cy="184" r="4" fill="#fff"/>'
    s+=T(250,200,"YUM!",34,"#FFD23F")
    s+=TAIL; open(OUT+"feels-good-fish-and-worm.svg","w").write(s)

    # 2. One little vice: candy eaten in the open vs the locked door
    s=head(W,H,"#FFF6E5")
    s+='<line x1="340" y1="30" x2="340" y2="410" stroke-dasharray="10 12" stroke-width="4"/>'
    s+=T(170,60,"CANDY",30)+T(510,60,"THIS",30)
    s+='<line x1="30" y1="400" x2="320" y2="400"/><rect x="70" y="300" width="200" height="22" fill="#9C6B3C"/><line x1="90" y1="322" x2="90" y2="398"/><line x1="250" y1="322" x2="250" y2="398"/>'
    s+=man(170,170,"happy","#2FB3A8")
    s+='<path d="M154,210 L130,280"/><path d="M186,210 L214,188"/><rect x="206" y="160" width="40" height="18" rx="4" fill="#FF3B30" transform="rotate(-30 226 169)"/>'
    s+='<circle cx="110" cy="290" r="9" fill="#FFD23F"/><circle cx="132" cy="292" r="9" fill="#FF8FB1"/><circle cx="230" cy="292" r="9" fill="#7FD3FF"/>'
    s+='<line x1="360" y1="400" x2="650" y2="400"/>'+door(440,150,150,250,"#5A3E9B")
    s+='<rect x="470" y="190" width="90" height="40" rx="6" fill="#fff"/>'+T(515,218,"LOCKED",18,"#FF3B30")
    s+='<rect x="572" y="262" width="16" height="22" rx="3" fill="#FFD23F"/><path d="M576,262 v-8 a4,4 0 0 1 8,0 v8" stroke-width="3"/>'
    s+=T(400,330,"shh",18)
    s+=TAIL; open(OUT+"feels-good-candy-and-the-locked-door.svg","w").write(s)

    # 3. Diagram: what the evening is made of (six bright seconds in a long grey bar)
    s=head(W,H,"#2B3A8F")
    s+=T(340,70,"ONE EVENING",30,"#fff")
    s+='<rect x="40" y="170" width="300" height="80" fill="#8A8FA8"/>'+T(190,218,"THE HUNT: 40 MIN",20,"#fff")
    s+='<rect x="340" y="170" width="14" height="80" fill="#FFD23F"/>'
    s+='<rect x="354" y="170" width="130" height="80" fill="#5C6178"/>'+T(419,218,"FLAT",20,"#fff")
    s+='<rect x="484" y="170" width="156" height="80" fill="#3E4256"/>'+T(562,218,"THE ITCH",20,"#fff")
    s+='<path d="M347,166 L347,120 L300,120" stroke="#FFD23F" stroke-width="4"/>'+T(292,127,"THE RUSH: 6 SEC",20,"#FFD23F","end")
    s+='<path d="M640,280 q30,20 0,40 l-24,-8" stroke="#fff" stroke-width="4"/>'+T(560,340,"and again tomorrow",18,"#fff")
    s+=TAIL; open(OUT+"feels-good-one-evening-diagram.svg","w").write(s)

    # 4. The first time, at least: BOOM, pop, fizzle
    s=head(W,H,"#141E3C")
    def burst(cx,cy,r,col,n):
        import math
        o=''
        for i in range(n):
            a=2*math.pi*i/n
            o+=f'<line x1="{cx+r*0.3*math.cos(a):.0f}" y1="{cy+r*0.3*math.sin(a):.0f}" x2="{cx+r*math.cos(a):.0f}" y2="{cy+r*math.sin(a):.0f}" stroke="{col}" stroke-width="6"/>'
        return o
    s+=burst(130,170,100,"#FFD23F",16)+T(130,350,"1st: BOOM",26,"#FFD23F")
    s+=burst(350,200,48,"#FF8FB1",10)+T(350,350,"2nd: pop",24,"#FF8FB1")
    s+='<path d="M560,220 q6,-12 0,-24 q-6,-12 0,-24" stroke="#8A8FA8" stroke-width="4"/>'+'<circle cx="560" cy="232" r="5" fill="#8A8FA8" stroke="none"/>'+T(560,350,"3rd: fzzt",24,"#8A8FA8")
    s+=TAIL; open(OUT+"feels-good-boom-pop-fizzle.svg","w").write(s)

    # 5. Why quit? A man feeding coins into a QUIET machine; next door, a man has it free
    s=head(W,H,"#9BD13A")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="40" y="110" width="110" height="200" rx="10" fill="#FF3B30"/>'+T(95,150,"QUIET",22,"#fff")+T(95,176,"6 SEC",18,"#FFD23F")
    s+='<rect x="80" y="200" width="30" height="8" fill="#141414"/><rect x="60" y="250" width="70" height="30" rx="4" fill="#fff"/>'+T(95,272,"$$$",16)
    s+='<line x1="70" y1="310" x2="70" y2="408"/><line x1="120" y1="310" x2="120" y2="408"/>'
    s+=man(230,180,"squeeze","#2F6BFF")+legs(230,330,14)
    s+='<path d="M214,220 L150,206"/><circle cx="146" cy="204" r="8" fill="#FFD23F"/><path d="M244,220 L270,290"/>'
    s+=monster(300,150,"bang",0.55)
    s+='<line x1="360" y1="40" x2="360" y2="410" stroke-width="4" stroke-dasharray="10 12"/>'
    s+=f'<rect x="420" y="320" width="200" height="40" rx="10" fill="#FFD23F"/><rect x="416" y="290" width="26" height="70" rx="10" fill="#FFD23F"/><rect x="598" y="290" width="26" height="70" rx="10" fill="#FFD23F"/>'
    s+=man(510,250,"happy","#fff")
    s+='<path d="M494,290 L470,330"/><path d="M526,290 L556,330"/>'
    s+='<rect x="440" y="80" width="170" height="70" rx="10" fill="#fff"/>'+T(525,110,"QUIET",22)+T(525,138,"FREE, ALL DAY",16,"#2F6BFF")
    s+=TAIL; open(OUT+"feels-good-quiet-machine.svg","w").write(s)

def batch38(OUT):
    W,H=680,440
    # Helen of Troy walks by; the screen-fried man shrugs "She's mid!" (The Plaster Egg)
    s=head(W,H,"#7FD3FF")
    s+='<rect x="0" y="330" width="680" height="110" fill="#2B6CB0" stroke="none"/>'
    for sx in (10,262,340):
        s+=f'<path d="M{sx},322 L{sx+70},322 L{sx+58},338 L{sx+12},338 Z" fill="#9C6B3C"/><line x1="{sx+35}" y1="322" x2="{sx+35}" y2="272" stroke-width="3"/><path d="M{sx+37},276 L{sx+37},314 L{sx+64},312 Z" fill="#fff" stroke-width="3"/>'
    s+=T(330,258,"1,000 SHIPS",18,"#141414")
    # Helen
    hx,hy=200,150
    s+=f'<circle cx="{hx}" cy="{hy}" r="78" fill="#FFF3B0" stroke="none"/>'
    s+=f'<path d="M{hx-30},{hy-6} C{hx-44},{hy+50} {hx-30},{hy+70} {hx-20},{hy+74} L{hx+20},{hy+74} C{hx+30},{hy+70} {hx+44},{hy+50} {hx+30},{hy-6} Z" fill="#8B5A2B"/>'
    s+=f'<path d="M{hx-22},{hy+34} C{hx-50},{hy+120} {hx-56},{hy+200} {hx-60},{hy+230} L{hx+60},{hy+230} C{hx+56},{hy+200} {hx+50},{hy+120} {hx+22},{hy+34} Z" fill="#fff"/>'
    s+=f'<path d="M{hx-20},{hy+90} L{hx+20},{hy+90}" stroke="#FFD23F" stroke-width="6"/>'
    s+=f'<circle cx="{hx}" cy="{hy}" r="32" fill="#F6D2B8"/>'
    s+=f'<path d="M{hx-28},{hy-14} q28,-30 56,0" fill="#8B5A2B"/><path d="M{hx-26},{hy-18} q26,-12 52,0" stroke="#FFD23F" stroke-width="4"/>'
    s+=f'<path d="M{hx-14},{hy-2} q5,-5 10,0" stroke-width="3"/><path d="M{hx+6},{hy-2} q5,-5 10,0" stroke-width="3"/><path d="M{hx-6},{hy+14} q7,5 14,0" stroke="#D0473A" stroke-width="3"/>'
    s+=T(hx,hy-96,"HELEN",22,"#141414")
    # Degenerate man, slouched, shrugging, phone in hand
    mx,my=500,190
    s+=f'<path d="M{mx-30},{my+30} C{mx-56},{my+70} {mx-52},{my+140} {mx-34},{my+170} L{mx+34},{my+170} C{mx+52},{my+140} {mx+56},{my+70} {mx+30},{my+30} Z" fill="#9AA0A6"/>'
    s+=f'<ellipse cx="{mx+10}" cy="{my+100}" rx="12" ry="8" fill="#C9A227" stroke="none"/><ellipse cx="{mx-14}" cy="{my+130}" rx="8" ry="6" fill="#C9A227" stroke="none"/>'
    s+=f'<path d="M{mx-14},{my+170} L{mx-24},{my+250}"/><path d="M{mx+14},{my+170} L{mx+24},{my+250}"/>'
    s+=f'<path d="M{mx-34},{my+60} L{mx-80},{my+50} L{mx-86},{my+14}"/><path d="M{mx+34},{my+60} L{mx+80},{my+50} L{mx+86},{my+14}"/>'
    s+=f'<rect x="{mx+76}" y="{my-14}" width="22" height="36" rx="4" fill="#141414"/><rect x="{mx+79}" y="{my-10}" width="16" height="26" fill="#BFE3FF" stroke="none"/>'
    s+=f'<circle cx="{mx}" cy="{my}" r="36" fill="#fff"/>'
    s+=f'<path d="M{mx-34},{my-12} l6,-18 l8,12 l6,-20 l8,14 l8,-18 l6,16 l8,-12 l6,18" stroke-width="4"/>'
    s+=f'<path d="M{mx-30},{my+16} q30,42 60,0" fill="#fff" stroke-width="3"/>'
    s+=f'<path d="M{mx-18},{my+20} q18,8 36,0 q-4,16 -18,16 q-14,0 -18,-16 Z" fill="#7A1E1E"/>'
    s+=f'<path d="M{mx-20},{my-2} L{mx-4},{my}" stroke-width="4"/><path d="M{mx+4},{my} L{mx+20},{my-2}" stroke-width="4"/>'
    s+=dot(mx-12,my+2,3)+dot(mx+12,my+2,3)
    s+=f'<path d="M{mx-46},{my-30} q6,-14 0,-24" stroke="#9BD13A" stroke-width="3"/><path d="M{mx+46},{my-30} q-6,-14 0,-24" stroke="#9BD13A" stroke-width="3"/>'
    # speech bubble
    s+=f'<path d="M{mx-120},{my-150} L{mx+120},{my-150} Q{mx+140},{my-150} {mx+140},{my-130} L{mx+140},{my-88} Q{mx+140},{my-68} {mx+120},{my-68} L{mx+10},{my-68} L{mx-6},{my-44} L{mx-14},{my-68} L{mx-120},{my-68} Q{mx-140},{my-68} {mx-140},{my-88} L{mx-140},{my-130} Q{mx-140},{my-150} {mx-120},{my-150} Z" fill="#fff"/>'
    s+=T(mx,my-96,"SHE&#8217;S MID!",36,"#FF3B30")
    s+=TAIL; open(OUT+"plaster-egg-helen-is-mid.svg","w").write(s)


def batch39(OUT):
    W,H=680,440
    # The world's medical advice: a quack doctor cheering a man scratching himself raw (The World's Lies)
    s=head(W,H,"#E8F7F0")
    s+='<line x1="30" y1="400" x2="650" y2="400"/>'
    s+='<rect x="24" y="56" width="164" height="90" rx="6" fill="#fff"/>'+T(106,92,"DR.",18,"#141414")+T(106,124,"SCRATCHMORE",20,"#FF3B30")
    # doctor
    dx,dy=200,170
    s+=f'<path d="M{dx-22},{dy+36} C{dx-46},{dy+70} {dx-46},{dy+160} {dx-30},{dy+200} L{dx+30},{dy+200} C{dx+46},{dy+160} {dx+46},{dy+70} {dx+22},{dy+36} Z" fill="#fff"/>'
    s+=f'<path d="M{dx-10},{dy+40} q-14,40 4,60 q18,0 16,-20" stroke="#555" stroke-width="4"/><circle cx="{dx+10}" cy="{dy+80}" r="7" fill="#999"/>'
    s+=legs(dx-6,dy+200,16)
    s+=f'<path d="M{dx-30},{dy+70} L{dx-70},{dy+20} L{dx-74},{dy-20}"/><path d="M{dx+30},{dy+70} L{dx+70},{dy+20} L{dx+74},{dy-20}"/>'
    s+=f'<circle cx="{dx}" cy="{dy}" r="34" fill="#fff"/><circle cx="{dx}" cy="{dy-34}" r="10" fill="#C9D3DA"/><line x1="{dx-30}" y1="{dy-30}" x2="{dx+30}" y2="{dy-30}" stroke-width="5"/>'
    s+=f'<circle cx="{dx-12}" cy="{dy-6}" r="9" fill="#fff" stroke-width="3"/><circle cx="{dx+12}" cy="{dy-6}" r="9" fill="#fff" stroke-width="3"/>'+dot(dx-12,dy-6,3)+dot(dx+12,dy-6,3)
    s+=f'<path d="M{dx-16},{dy+12} q16,22 32,0 Z" fill="#7A1E1E"/>'
    s+=T(345,90,"MORE! MORE!",36,"#FF3B30")
    # man scratching himself raw
    mx,my=490,180
    s+=f'<path d="M{mx-26},{my+34} C{mx-50},{my+70} {mx-50},{my+150} {mx-32},{my+190} L{mx+32},{my+190} C{mx+50},{my+150} {mx+50},{my+70} {mx+26},{my+34} Z" fill="#FFB199"/>'
    for (x,y) in [(-20,70),(-6,100),(10,80),(20,120),(-24,130),(4,150)]:
        s+=f'<path d="M{mx+x},{my+y} l8,-12 M{mx+x+6},{my+y+2} l8,-12 M{mx+x+12},{my+y+4} l8,-12" stroke="#FF3B30" stroke-width="3"/>'
    s+=legs(mx-4,my+190,16)
    s+=f'<path d="M{mx-30},{my+60} L{mx+4},{my+96}"/><path d="M{mx+30},{my+60} L{mx-6},{my+120}"/>'
    s+=f'<path d="M{mx-6},{my+90} l14,10 M{mx-12},{my+116} l14,8" stroke-width="3"/>'
    s+=f'<circle cx="{mx}" cy="{my}" r="34" fill="#fff"/>'
    s+=f'<path d="M{mx-16},{my-10} l9,4 l-9,4" stroke-width="3.5"/><path d="M{mx+18},{my-10} l-9,4 l9,4" stroke-width="3.5"/><path d="M{mx-10},{my+16} l4,-3 l4,3 l4,-3 l4,3 l4,-3" stroke-width="3"/>'
    s+=f'<path d="M{mx+40},{my-20} q6,8 0,16" stroke="#33A3D6" stroke-width="4"/>'
    s+=T(mx+95,my+120,"scratch",18,"#141414","middle",-20)+T(mx-95,my+150,"scratch",18,"#141414","middle",20)
    s+=f'<path d="M{mx-60},{my-60} l-10,-14 M{mx+60},{my-60} l10,-14 M{mx},{my-60} l0,-18" stroke="#FF3B30" stroke-width="4"/>'
    s+=TAIL; open(OUT+"worlds-lies-keep-scratching.svg","w").write(s)

def batch40(OUT):
    W,H=680,440
    # The map: the house in your head, the itch upstairs, the lies downstairs, the world at the door, the devil behind it (A Master, Not a Habit)
    s=head(W,H,"#BFE3FF")
    s+='<line x1="10" y1="404" x2="670" y2="404"/>'
    # house
    s+='<rect x="300" y="150" width="340" height="254" fill="#FFF6E5"/><path d="M280,150 L470,50 L660,150 Z" fill="#FF3B30"/>'
    s+='<rect x="400" y="84" width="140" height="34" rx="6" fill="#fff"/>'+T(470,108,"YOUR HEAD",18)
    s+='<line x1="300" y1="276" x2="640" y2="276"/><line x1="470" y1="150" x2="470" y2="276"/>'
    s+='<rect x="300" y="300" width="0" height="0"/><rect x="304" y="316" width="44" height="88" fill="#5A3E9B"/>'
    # upstairs back room: the itch
    s+=monster(555,262,"bang",0.8)
    s+=T(555,176,"THE ITCH",16,"#141414")+T(555,196,"(the flesh)",14,"#141414")
    s+='<path d="M512,266 l-10,6 M598,266 l10,6" stroke="#FF3B30" stroke-width="3"/>'
    # downstairs: the Big Monster, a grey cloud of lies
    s+='<path d="M380,370 q-30,0 -26,-26 q-20,-24 10,-38 q6,-24 36,-18 q20,-20 50,-4 q34,-10 44,16 q30,6 22,34 q10,30 -24,36 Z" fill="#8A8FA8"/>'
    s+=T(450,330,"you need it",16,"#fff")+T(450,352,"you earned it",16,"#fff")
    s+=T(560,330,"BIG",16)+T(560,350,"MONSTER",16)
    # outside: the world, a salesman with a megaphone
    wx,wy=200,250
    s+=f'<path d="M{wx-60},{wy-150} C{wx-120},{wy-150} {wx-130},{wy+80} {wx-100},{wy+154} L{wx+80},{wy+154} C{wx+90},{wy+60} {wx+60},{wy-150} {wx},{wy-150} Z" fill="#4A4F63" stroke="none" opacity="0.55"/>'
    s+=f'<path d="M{wx-70},{wy-150} l-14,-30 l26,18 M{wx+2},{wy-150} l14,-30 l-26,18" fill="#4A4F63" stroke="#4A4F63" stroke-width="4" opacity="0.7"/>'
    s+=T(wx-30,wy-110,"THE DEVIL",16,"#fff")
    s+=man(wx,wy-30,"happy","#FFD23F")
    s+=legs(wx-4,wy+120,14)
    s+=f'<path d="M{wx+16},{wy+30} L{wx+60},{wy+10}"/><path d="M{wx+58},{wy+2} L{wx+90},{wy-14} L{wx+96},{wy+28} L{wx+62},{wy+20} Z" fill="#FF3B30"/>'
    s+=T(wx+150,wy-40,"FEED HIM!",22,"#FF3B30")
    s+=T(wx-90,wy+80,"THE WORLD",16)
    s+=TAIL; open(OUT+"master-the-map.svg","w").write(s)

def batch37(OUT):
    W,H=680,440
    import math
    # 1. Dr. Scratchmore and his doctor-approved bottle
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(250,160,"happy","#fff")+legs(250,310,16)
    s+='<path d="M236,200 L246,240 L256,200" fill="#7FD3FF" stroke-width="3"/><path d="M220,240 L232,300 M280,240 L270,300" stroke-width="3"/>'
    s+='<circle cx="250" cy="124" r="10" fill="#C0C6D0"/><path d="M220,150 C210,190 232,206 250,200" stroke-width="3"/>'
    s+='<path d="M234,200 L180,250 L160,226"/><rect x="128" y="170" width="44" height="64" rx="8" fill="#FF5A5F"/><rect x="138" y="156" width="24" height="16" fill="#fff"/>'+T(150,210,"OK!",16,"#fff")
    s+='<path d="M266,200 L330,240"/><rect x="326" y="200" width="70" height="90" rx="6" fill="#9C6B3C"/><rect x="334" y="212" width="54" height="70" fill="#fff" stroke-width="2"/>'
    s+=T(361,236,"KEEP",13)+T(361,254,"SCRATCH",11)+T(361,272,"-ING!",13)
    s+=monster(540,404,"bang",0.9)
    s+='<rect x="490" y="300" width="100" height="30" rx="6" fill="#fff"/>'+T(540,322,"MORE!",18,"#FF3B30")
    s+=TAIL; open(OUT+"doctor-scratchmore-bottle.svg","w").write(s)

    # 2. The scoreboard
    s=head(W,H,"#2B3A8F")
    s+='<rect x="90" y="50" width="500" height="300" rx="14" fill="#141414" stroke="#fff"/>'
    s+=T(340,92,"SCOREBOARD",26,"#FFD23F")
    for i,(lab,h,col,up) in enumerate([("friends",80,"#2FB3A8",False),("dates",60,"#FF8FB1",False),("babies",50,"#9BD13A",False),("screen",230,"#FF5A5F",True)]):
        x=130+i*115
        s+=f'<rect x="{x}" y="{320-h}" width="70" height="{h}" fill="{col}" stroke="#fff" stroke-width="4"/>'
        s+=T(x+35,342,lab,15,"#fff")
        if up: s+=f'<path d="M{x+35},{80} l-16,22 m16,-22 l16,22" stroke="#FFD23F" stroke-width="6"/>'
        else: s+=f'<path d="M{x+35},{300-h} l-12,-16 m12,16 l12,-16 m-12,16 l0,-40" stroke="#fff" stroke-width="5"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+=monster(600,404,"dangle",0.7,stink=True)
    s+=TAIL; open(OUT+"world-scoreboard.svg","w").write(s)

    # 3. The calendar that never has a right week, and the pipsqueak's sign
    s=head(W,H,"#FFD23F")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="90" y="50" width="340" height="310" rx="10" fill="#fff"/><rect x="90" y="50" width="340" height="50" rx="10" fill="#FF5A5F"/>'+T(260,84,"THIS MONTH",22,"#fff")
    for r in range(4):
        y=112+r*62
        lab,col=("TOO STRESSFUL","#FF3B30") if r%2==0 else ("TOO CALM","#2F6BFF")
        s+=f'<line x1="100" y1="{y+56}" x2="420" y2="{y+56}" stroke-width="2"/>'
        s+=f'<rect x="120" y="{y+8}" width="280" height="38" rx="6" fill="none" stroke="{col}" stroke-width="4" transform="rotate({-3 if r%2 else 3} 260 {y+27})"/>'+T(260,y+36,lab,22,col,rot=(-3 if r%2 else 3))
    s+=monster(540,404,"bang",1.0)
    s+='<line x1="580" y1="390" x2="600" y2="250" stroke-width="5"/><rect x="530" y="200" width="120" height="56" rx="8" fill="#fff"/>'+T(590,238,"LATER!",24,"#FF3B30")
    s+=TAIL; open(OUT+"timing-calendar-later.svg","w").write(s)

    # 4. A very large boat, full of men with phones
    s=head(W,H,"#7FD3FF")
    s+='<path d="M30,330 C200,320 450,340 650,325 L650,410 L30,410 Z" fill="#2F6BFF"/>'
    s+='<path d="M70,240 L610,240 L560,330 L120,330 Z" fill="#9C6B3C"/>'
    for i in range(14):
        x=100+i*36; y=232
        s+=f'<circle cx="{x}" cy="{y-18}" r="13" fill="#fff"/><rect x="{x-6}" y="{y-14}" width="10" height="14" rx="2" fill="#141414" stroke-width="2"/>'
    for i in range(10):
        x=120+i*42
        s+=f'<circle cx="{x}" cy="{196}" r="13" fill="#fff"/>'+dot(x-4,193,2.2)+dot(x+4,193,2.2)
    s+='<line x1="340" y1="240" x2="340" y2="80"/><path d="M340,90 L440,180 L340,180 Z" fill="#fff"/>'
    for x in (90,250,470): s+=f'<path d="M{x},360 q14,-10 28,0" stroke="#fff" stroke-width="4"/>'
    s+=TAIL; open(OUT+"author-very-large-boat.svg","w").write(s)

    # 5. A gift is given, and you stay. A hit is taken, and you leave.
    s=head(W,H,"#FFF6E5")
    s+='<line x1="340" y1="30" x2="340" y2="410" stroke-dasharray="10 12" stroke-width="4"/>'
    s+=T(170,56,"A GIFT",26,"#2FB3A8")+T(510,56,"A HIT",26,"#FF3B30")
    s+='<line x1="30" y1="400" x2="320" y2="400"/><line x1="360" y1="400" x2="650" y2="400"/>'
    s+=man(110,180,"happy","#2F6BFF").replace('r="34"','r="28"')+'<path d="M106,332 L94,398"/><path d="M122,332 L136,398"/>'
    s+='<path d="M124,220 L170,240"/><path d="M170,240 l10,-30 M170,240 l26,-18 M170,240 l28,4" stroke="#2FB3A8" stroke-width="4"/>'
    for (x,y,c) in [(180,206,"#FF5A5F"),(198,218,"#FFD23F"),(200,244,"#FF8FB1")]: s+=f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" stroke-width="3"/>'
    s+='<g transform="translate(250,186) scale(0.8)">'+woman(0,0,"#FFD23F","#3B2A1A","happy")+'<path d="M-20,162 L-24,260 M20,162 L24,260"/></g>'
    s+=heart(180,120,0.6)
    s+='<rect x="430" y="300" width="160" height="40" rx="12" fill="#7B4FD6"/>'
    s+=man(510,210,"blank","#C0C6D0").replace('r="34"','r="28"')+'<path d="M506,362 L490,398"/><path d="M522,362 L540,398"/>'
    s+='<rect x="470" y="250" width="22" height="34" rx="4" fill="#141414"/><rect x="474" y="254" width="14" height="24" fill="#FFF36B" stroke-width="2"/><path d="M496,250 L480,262 M524,250 L490,270"/>'
    s+=monster(580,206,"bang",0.55)
    s+='<path d="M600,140 l30,0 m-10,-10 l10,10 l-10,10" stroke-width="4"/>'
    s+=TAIL; open(OUT+"backdoor-gift-or-hit.svg","w").write(s)

    # 6. The caller has stopped calling: an unplugged phone, and a pipsqueak holding the cord
    s=head(W,H,"#2B3A8F")
    s+=moon(600,70,18)+stars([(90,60),(170,100),(500,50)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+=bed(80,300,330,"#7FD3FF")
    s+='<ellipse cx="130" cy="290" rx="44" ry="15" fill="#fff"/><path d="M180,300 C200,268 380,268 410,300 Z" fill="#FFD23F"/>'
    s+='<circle cx="150" cy="248" r="26" fill="#fff"/><path d="M140,244 q4,-4 8,0 M154,244 q4,-4 8,0" stroke-width="3"/><path d="M146,258 q6,4 12,0" stroke-width="3"/>'
    s+=T(196,214,"z",22,"#fff")+T(214,192,"z",18,"#fff")
    s+='<rect x="440" y="300" width="90" height="110" fill="#9C6B3C"/>'
    s+='<path d="M456,300 L462,276 L508,276 L514,300 Z" fill="#FF5A5F"/><path d="M452,276 C452,262 518,262 518,276" stroke-width="7"/><rect x="448" y="270" width="16" height="10" rx="4" fill="#FF5A5F"/><rect x="506" y="270" width="16" height="10" rx="4" fill="#FF5A5F"/>'
    s+='<path d="M514,296 C560,300 560,360 590,380" stroke-width="4"/>'
    s+=monster(600,404,"dangle",0.6,stink=False)
    s+='<rect x="580" y="372" width="14" height="10" fill="#C0C6D0" stroke-width="2"/>'
    s+=TAIL; open(OUT+"body-quiet-phone.svg","w").write(s)

def batch41(OUT):
    W,H=680,440
    # Same film, bigger screen: the film in your head and the film on the phone (The World's Lies)
    s=head(W,H,"#FFF6E5")
    s+=T(340,56,"SAME FILM.",30,"#141414")+T(340,92,"BIGGER SCREEN.",30,"#FF3B30")
    # left: man with thought bubble holding a small screen
    s+=man(150,300,"blank","#2F6BFF")
    s+='<circle cx="196" cy="252" r="6" fill="#fff"/><circle cx="212" cy="228" r="9" fill="#fff"/>'
    s+='<path d="M120,210 q-40,-10 -30,-50 q-10,-40 40,-44 q20,-30 70,-12 q50,-10 60,30 q30,20 0,56 q-10,26 -60,20 q-40,20 -80,0 Z" fill="#fff"/>'
    s+='<rect x="120" y="140" width="110" height="64" rx="6" fill="#3E4256"/>'+T(175,170,"&#9733; NOW SHOWING",11,"#FFD23F")+T(175,190,"not your wife",12,"#fff")
    s+=T(62,330,"in your",16,"#141414")+T(62,350,"head",16,"#141414")
    # equals
    s+=T(340,250,"=",70,"#141414")
    # right: big phone with same screen
    s+='<rect x="440" y="130" width="170" height="290" rx="22" fill="#141414"/><rect x="452" y="150" width="146" height="250" rx="8" fill="#3E4256"/>'
    s+=T(525,250,"&#9733; NOW SHOWING",16,"#FFD23F")+T(525,282,"not your wife",18,"#fff")
    s+='<circle cx="525" cy="410" r="5" fill="#555"/>'
    s+=T(525,122,"on the screen",16,"#141414")
    s+=TAIL; open(OUT+"worlds-lies-same-film.svg","w").write(s)

def batch42(OUT):
    W,H=680,440
    # The devil as an overworked clerk buried in files, one marked YOU (The Devil's Data Scientists)
    s=head(W,H,"#FFF6E5")
    s+='<line x1="20" y1="400" x2="660" y2="400"/>'
    # mountains of files
    import random
    random.seed(7)
    for col,(x0,n) in enumerate([(30,9),(110,12),(470,11),(560,8)]):
        for k in range(n):
            y=392-k*24
            dx=random.randint(-6,6)
            s+=f'<rect x="{x0+dx}" y="{y-20}" width="80" height="22" rx="3" fill="#F2C14E"/>'
    # desk
    s+='<rect x="220" y="300" width="240" height="20" fill="#9C6B3C"/><line x1="240" y1="320" x2="240" y2="398"/><line x1="440" y1="320" x2="440" y2="398"/>'
    # devil clerk
    dx,dy=340,210
    s+=f'<path d="M{dx-30},{dy+34} C{dx-50},{dy+60} {dx-46},{dy+90} {dx-36},{dy+92} L{dx+36},{dy+92} C{dx+46},{dy+90} {dx+50},{dy+60} {dx+30},{dy+34} Z" fill="#E0463A"/>'
    s+=f'<circle cx="{dx}" cy="{dy}" r="34" fill="#E0463A"/>'
    s+=f'<path d="M{dx-26},{dy-24} l-8,-26 l20,16 Z M{dx+26},{dy-24} l8,-26 l-20,16 Z" fill="#E0463A"/>'
    s+=f'<circle cx="{dx-12}" cy="{dy-4}" r="8" fill="#fff"/><circle cx="{dx+12}" cy="{dy-4}" r="8" fill="#fff"/>'+dot(dx-12,dy-2,3)+dot(dx+12,dy-2,3)
    s+=f'<path d="M{dx-22},{dy-16} l14,6 M{dx+22},{dy-16} l-14,6" stroke-width="3"/>'
    s+=f'<path d="M{dx-10},{dy+18} q10,-8 20,0" stroke-width="3"/>'
    s+=f'<path d="M{dx+40},{dy-20} q6,8 0,16" stroke="#33A3D6" stroke-width="4"/><path d="M{dx-42},{dy-14} q-6,8 0,16" stroke="#33A3D6" stroke-width="4"/>'
    s+=f'<path d="M{dx-34},{dy+60} L{dx-70},{dy+88}"/><path d="M{dx+34},{dy+60} L{dx+70},{dy+88}"/>'
    # folder YOU on desk
    s+='<rect x="380" y="282" width="70" height="20" rx="3" fill="#FF3B30"/>'+T(415,297,"YOU",14,"#fff")
    s+='<rect x="236" y="282" width="70" height="20" rx="3" fill="#F2C14E"/>'
    s+=T(340,70,"BILLIONS OF FILES.",28,"#141414")+T(340,104,"EVERY NIGHT.",24,"#FF3B30")
    s+=TAIL; open(OUT+"data-scientists-devil-clerk.svg","w").write(s)

def batch43(OUT):
    W,H=680,440
    # The feast they promised: one man with a heaped table, a row of men with empty plates and phones (The World It Made)
    s=head(W,H,"#FFF6E5")
    s+='<line x1="20" y1="400" x2="660" y2="400"/>'
    s+='<rect x="30" y="300" width="620" height="18" fill="#9C6B3C"/><line x1="50" y1="318" x2="50" y2="398"/><line x1="630" y1="318" x2="630" y2="398"/>'
    # the one man, behind the table at left, with a towering heap
    s+=man(110,190,"happy",RED)
    for k,(w,c) in enumerate([(120,"#F2C14E"),(104,"#E0463A"),(90,"#9BD13A"),(76,"#F2C14E"),(60,"#E0463A"),(44,"#9BD13A")]):
        y=286-k*26
        s+=f'<ellipse cx="200" cy="{y}" rx="{w/2}" ry="13" fill="{c}"/>'
    s+=f'<ellipse cx="200" cy="296" rx="70" ry="10" fill="#fff"/>'
    s+=f'<path d="M150,250 L176,262" stroke-width="6"/>'
    # the row of men with empty plates and phones
    for x in (360,460,560):
        s+=man(x,200,"blank")
        s+=f'<ellipse cx="{x}" cy="296" rx="34" ry="9" fill="#fff"/>'
        s+=f'<rect x="{x+18}" y="248" width="22" height="36" rx="5" fill="{GLOW}"/>'
        s+=f'<path d="M{x+16},{y_} " stroke="none"/>'.replace("{y_}","260") if False else ""
    s+=T(340,62,"THE FEAST THEY PROMISED",30,"#141414")
    s+=T(140,120,"A FEW",22,"#FF3B30")+T(460,120,"EVERYBODY ELSE",22,"#2F6BFF")
    s+=TAIL; open(OUT+"world-the-feast.svg","w").write(s)

def bubble(x,y,w,h,txt,size,col):
    o=f'<ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="{h/2}" fill="#fff"/>'
    return o+T(x,y+size*0.35,txt,size,col)
def batch44(OUT):
    W,H=680,440
    # Two panels: the world's voices yelling MORE at a calm man; then silence once he knows it's a lie (The Men Who Believed It)
    s=head(W,H,"#FFF6E5")
    s+='<line x1="340" y1="20" x2="340" y2="420" stroke-width="4"/>'
    # left panel: angry bg, many bubbles
    s+='<rect x="24" y="24" width="300" height="392" rx="18" fill="#FFD9D2" stroke="none"/>'
    for (x,y,w,h,t,sz) in [(90,70,130,46,"MORE!",22),(250,64,130,46,"MORE!!",22),(80,140,120,44,"FEED HIM!",17),(262,138,124,44,"SCRATCH!",17),(66,196,104,40,"JUST ONCE",14),(274,194,110,40,"YOU EARNED IT",12)]:
        s+=bubble(x,y,w,h,t,sz,RED)
    s+=man(170,236,"happy")
    s+='<path d="M150,276 l-40,20 M194,276 l40,20" stroke-width="5"/>'
    s+=T(170,409,"LET THEM YELL",19,"#141414")
    # right panel: calm, sun, no bubbles
    s+='<rect x="356" y="24" width="300" height="392" rx="18" fill="#DFF3D4" stroke="none"/>'
    s+=f'<circle cx="590" cy="84" r="34" fill="{YEL}"/>'
    s+='<path d="M590,30 l0,-6 M640,84 l8,0 M540,84 l-8,0 M626,48 l6,-6 M554,48 l-6,-6" stroke-width="4"/>'
    s+=T(450,90,"...",30,"#9a9a9a") if False else T(450,96,"quiet.",24,"#7a7a7a")
    s+=man(506,236,"happy")
    s+='<path d="M486,276 l-40,20 M530,276 l40,20" stroke-width="5"/>'
    s+=T(506,409,"ONCE YOU KNOW IT'S A LIE",16,"#141414")
    s+=TAIL; open(OUT+"believed-let-them-yell.svg","w").write(s)

def batch45(OUT):
    W,H=680,440
    # The voice note at midnight, and the hired typist on the other side of the world (The Men Who Believed It)
    s=head(W,H,"#FFF6E5")
    s+='<line x1="340" y1="20" x2="340" y2="420" stroke-width="4" stroke-dasharray="10 12"/>'
    s+='<rect x="24" y="24" width="300" height="392" rx="18" fill="#2B2D5C" stroke="none"/>'
    s+=moon(70,70)
    s+=man(170,200,"blank")
    s+=f'<rect x="196" y="222" width="26" height="42" rx="6" fill="{GLOW}"/>'
    s+=bubble(150,104,170,44,"I miss you...",17,"#141414") if False else bubble(140,108,180,44,"How was your day?",15,"#141414")
    s+=T(170,395,"HIS MIDNIGHT",20,"#fff")
    s+='<rect x="356" y="24" width="300" height="392" rx="18" fill="#FFF0B8" stroke="none"/>'
    s+=f'<circle cx="610" cy="70" r="26" fill="{YEL}"/>'
    s+='<rect x="400" y="290" width="230" height="16" fill="#9C6B3C"/>'
    s+='<rect x="430" y="230" width="90" height="60" rx="4" fill="#cfd8e3"/>'
    s+=man(560,200,"flat","#7a7a7a")
    s+='<path d="M528,196 q32,-56 64,0" stroke-width="5"/><rect x="522" y="190" width="10" height="20" rx="3" fill="#141414"/>'
    s+=bubble(470,108,150,44,"SALE #47",18,RED)
    s+=T(506,395,"HER $2 AN HOUR",20,"#141414")
    s+=TAIL; open(OUT+"believed-the-chatter.svg","w").write(s)

def batch46(OUT):
    W,H=680,440
    # The bill torn up: a man and his wife laughing as the pieces of THE BILL flutter away (The Men Who Believed It)
    s=head(W,H,"#E4F4FF")
    s+=f'<circle cx="600" cy="80" r="38" fill="{YEL}"/>'
    s+='<path d="M600,24 l0,-8 M656,80 l10,0 M544,80 l-10,0 M640,40 l7,-7 M560,40 l-7,-7" stroke-width="4"/>'
    s+='<path d="M20,400 L660,400" /><rect x="24" y="360" width="632" height="40" fill="#9BD13A" stroke="none"/>'
    s+=man(230,200,"happy")
    s+=woman(380,200)
    # his arms up, tossing pieces
    s+='<path d="M214,240 L170,170 M246,240 L290,170" stroke-width="5"/>'
    # torn pieces of the bill
    import random
    random.seed(3)
    for (x,y,r) in [(150,120,-20),(200,90,15),(260,70,-8),(320,100,25),(120,170,10),(300,140,-30)]:
        s+=f'<rect x="{x-18}" y="{y-12}" width="36" height="24" fill="#fff" transform="rotate({r} {x} {y})"/>'
    s+=T(200,94,"BI",12,RED)+T(260,74,"LL",12,RED)
    s+=T(340,50,"BILL CANCELED",30,"#141414")
    s+=T(470,150,"Ha!",22,"#FF3B30")+T(140,240,"Ha!",22,"#2F6BFF")
    s+=TAIL; open(OUT+"believed-bill-cancelled.svg","w").write(s)

if __name__=="__main__":
    which=sys.argv[2:] or ["5","6","7","8","9","10","11","12","13","14","15","16","17","18","19","20","21","22","23","24","25","26","27","28","29","30","31","32","33","34","35","36","37","38","39","40","41","42","43","44","45","46"]
    for b in which: globals()["batch"+b](OUT)
