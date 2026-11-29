# Draws four drawings for The World's Lies (the film, the best-friend test, simping alone) and
# My Doctor Says It's Okay (experts have monsters too), in the style of tools/draw_illustrations.py.
# Kept in its own file so it doesn't collide with the batches there.
# Usage: python3 tools/draw_film_and_doctor.py images/illustrations/
import sys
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


def legs(x,y,spread=18):
    return f'<path d="M{x-4},{y} L{x-spread},{y+86}"/><path d="M{x+14},{y} L{x+14+spread},{y+86}"/>'


HAIR="#9C6B3C"; BLOND="#FFC93C"; SKIN="#FFE3C7"
def woman(x,y,dress,hair=HAIR,face="flat",back=False):
    o=f'<path d="M{x-38},{y} C{x-40},{y-50} {x+40},{y-50} {x+36},{y} L{x+36},{y+30} L{x-38},{y+30} Z" fill="{hair}"/>'
    o+=man(x,y,face,dress)
    if back:
        o+=f'<circle cx="{x}" cy="{y}" r="34" fill="{hair}"/>'
    else:
        o+=f'<path d="M{x-36},{y-12} C{x-30},{y-42} {x+30},{y-42} {x+34},{y-10} C{x+10},{y-24} {x-16},{y-22} {x-36},{y-12} Z" fill="{hair}"/>'
    return o
def scaled(svg,x,y,sc,op=1):
    return f'<g transform="translate({x},{y}) scale({sc})" opacity="{op}">{svg}</g>'
def heart(x,y,sc=1.0): return f'<path transform="translate({x},{y}) scale({sc})" d="M0,10 C-20,-14 -40,4 -24,20 L0,40 L24,20 C40,4 20,-14 0,10 Z" fill="{RED}"/>'
def sweat(x,y): return f'<path d="M{x},{y} q-8,12 0,16 q8,-4 0,-16 Z" fill="#4FB3FF" stroke-width="2.5"/>'

def draw(OUT):
    W,H=680,440
    # 1. The World's Lies: one film behind his eyes, the same film on a screen, brighter
    s=head(W,H,"#2B3A8F")
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+='<path d="M160,182 L232,64 L232,176 Z" fill="#FFF3B0" fill-opacity="0.6" stroke="none"/>'
    s+='<rect x="230" y="50" width="180" height="128" rx="10" fill="#FFF6E5" fill-opacity="0.55"/>'
    s+=scaled(woman(0,0,"#FF5FA2"),320,96,0.42,0.45)
    s+='<rect x="70" y="300" width="110" height="20" rx="6" fill="#9C6B3C"/><line x1="80" y1="320" x2="80" y2="408" stroke="#fff"/><line x1="170" y1="320" x2="170" y2="408" stroke="#fff"/>'
    s+=man(130,190,"blank")+'<path d="M126,342 L170,346 L176,408"/><path d="M144,342 L184,336 L196,404"/>'
    s+='<path d="M116,236 L104,290 L124,312"/><path d="M144,236 L160,290 L140,312"/>'
    s+='<rect x="450" y="200" width="190" height="140" rx="12" fill="#141414"/><rect x="464" y="214" width="162" height="112" rx="4" fill="#BFE3FF"/>'
    s+=scaled(woman(0,0,"#FF5FA2"),545,256,0.4)
    s+='<path d="M545,340 L545,370 M500,370 L590,370" stroke="#fff" stroke-width="6"/>'
    for (x1,y1,x2,y2) in [(440,196,420,180),(650,196,664,180),(436,270,414,270),(654,270,668,270),(545,186,545,164)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="6"/>'
    s+=TAIL; open(OUT+"worlds-lies-one-film-two-screens.svg","w").write(s)

    # 2. The World's Lies: tonight it starred her best friend
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(210,200,"squeeze")+legs(210,352,16)+sweat(168,182)+sweat(252,180)
    s+='<path d="M196,246 L172,300 L188,330"/><path d="M224,246 L250,300 L232,330"/>'
    for (x,y,r) in [(196,148,7),(176,122,10)]:
        s+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>'
    s+='<path d="M60,90 C40,40 110,10 150,40 C180,6 260,20 256,64 C300,70 296,130 250,128 C230,160 150,150 140,124 C90,140 50,120 60,90 Z" fill="#fff"/>'
    s+=scaled(woman(0,0,"#7B4FD6",BLOND,"happy"),160,64,0.5)
    s+=woman(470,190,"#2F6BFF")
    s+='<path d="M454,180 l12,4 M486,180 l-12,4" stroke-width="4"/>'
    s+='<path d="M456,236 L420,266 L452,290"/><path d="M486,236 L522,266 L490,290"/>'
    s+='<path d="M458,342 L446,408"/><path d="M482,342 L496,408"/>'
    s+=TAIL; open(OUT+"worlds-lies-her-best-friend.svg","w").write(s)

    # 3. The World's Lies: simping, alone in the dark
    s=head(W,H,"#1B2459")
    s+=stars([(80,60),(170,40),(470,50),(330,30),(620,90)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+=man(230,200,"happy")
    s+='<path d="M226,352 L290,360 L292,408"/><path d="M244,352 L250,406 L196,408"/>'
    s+='<path d="M216,246 L270,270 L320,262"/><path d="M244,246 L290,282 L322,276"/>'
    s+=heart(338,246,1.1)
    s+='<ellipse cx="520" cy="300" rx="110" ry="80" fill="#BFE3FF" fill-opacity="0.35" stroke="none"/>'
    s+='<rect x="460" y="190" width="120" height="210" rx="16" fill="#141414"/><rect x="472" y="206" width="96" height="176" rx="6" fill="#BFE3FF"/>'
    s+=scaled(woman(0,0,"#FF5FA2",HAIR,"flat",back=True),520,262,0.5)
    s+=TAIL; open(OUT+"worlds-lies-simping-alone.svg","w").write(s)

    # 4. My Doctor Says It's Okay: a white coat doesn't keep the Little Monster out
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="470" y="80" width="130" height="90" rx="6" fill="#FFF6E5"/><rect x="486" y="96" width="98" height="58" stroke-width="3"/>'
    s+='<rect x="430" y="280" width="200" height="20" rx="6" fill="#9C6B3C"/><line x1="450" y1="300" x2="450" y2="408"/><line x1="610" y1="300" x2="610" y2="408"/>'
    s+=man(280,200,"blank","#fff")+legs(280,352,16)
    s+='<path d="M266,240 L270,270 Q280,296 292,270 L296,240" stroke-width="4"/><circle cx="281" cy="282" r="7" fill="#D9D9D9" stroke-width="3"/>'
    s+='<path d="M266,246 L240,300 L262,322"/><path d="M296,246 L330,290 L316,320"/>'
    s+='<rect x="300" y="290" width="40" height="54" rx="4" fill="#9C6B3C"/><rect x="306" y="300" width="28" height="38" fill="#fff" stroke-width="3"/>'
    s+=monster(282,168,"tantrum",0.9,stink=False)
    s+=TAIL; open(OUT+"doctor-experts-have-monsters-too.svg","w").write(s)

if __name__=="__main__":
    draw(sys.argv[1])
