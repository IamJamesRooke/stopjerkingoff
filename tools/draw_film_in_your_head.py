# Draws five drawings for The Film in Your Head, in the style of tools/draw_illustrations.py.
# Kept in its own file so it doesn't collide with the numbered batches there.
# Usage: python3 tools/draw_film_in_your_head.py images/illustrations/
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


HAIR="#9C6B3C"; SKIN="#FFE3C7"; COAT="#fff"
def woman(x,y,dress,hair=HAIR,face="flat"):
    o=f'<path d="M{x-38},{y} C{x-40},{y-50} {x+40},{y-50} {x+36},{y} L{x+36},{y+30} L{x-38},{y+30} Z" fill="{hair}"/>'
    o+=man(x,y,face,dress)
    o+=f'<path d="M{x-36},{y-12} C{x-30},{y-42} {x+30},{y-42} {x+34},{y-10} C{x+10},{y-24} {x-16},{y-22} {x-36},{y-12} Z" fill="{hair}"/>'
    return o
def scaled(svg,x,y,sc,op=1): return f'<g transform="translate({x},{y}) scale({sc})" opacity="{op}">{svg}</g>'
def stetho(x,y): return f'<path d="M{x-14},{y+40} L{x-10},{y+70} Q{x},{y+96} {x+12},{y+70} L{x+16},{y+40}" stroke-width="4"/><circle cx="{x+1}" cy="{y+82}" r="7" fill="#D9D9D9" stroke-width="3"/>'
def doctor(x,y,face="flat"): return man(x,y,face,COAT)+stetho(x,y)+legs(x,y+152,14)

def draw(OUT):
    W,H=680,440
    # 1. The chain runs straight: the hand, the film, a woman who isn't yours
    s=head(W,H,"#FFB347")
    links=[(130,"#FFF6E5"),(340,"#FFF6E5"),(550,"#FFF6E5")]
    for i,(x,c) in enumerate(links):
        s+=f'<rect x="{x-90}" y="140" width="180" height="160" rx="70" fill="none" stroke="#6B6B6B" stroke-width="22"/>'
        s+=f'<rect x="{x-90}" y="140" width="180" height="160" rx="70" fill="none"/><rect x="{x-68}" y="162" width="136" height="116" rx="52" fill="{c}"/>'
    for x in (235,445):
        s+=f'<rect x="{x-30}" y="196" width="60" height="48" rx="20" fill="none" stroke="#6B6B6B" stroke-width="16"/><rect x="{x-30}" y="196" width="60" height="48" rx="20" fill="none" stroke-width="3"/>'
    # hand
    s+=f'<path d="M100,250 L100,206 Q100,198 108,198 Q116,198 116,206 L116,226 L116,196 Q116,188 124,188 Q132,188 132,196 L132,226 L132,200 Q132,192 140,192 Q148,192 148,200 L148,230 L148,212 Q148,204 156,206 Q164,208 162,218 L158,250 Q150,264 128,264 Q104,264 100,250 Z" fill="{SKIN}"/>'
    # film reel
    s+='<circle cx="340" cy="220" r="44" fill="#3b3b3b"/>'+"".join(f'<circle cx="{340+dx}" cy="{220+dy}" r="10" fill="#FFF6E5" stroke-width="3"/>' for dx,dy in [(0,-24),(0,24),(-24,0),(24,0)])+'<circle cx="340" cy="220" r="6" fill="#FFF6E5" stroke-width="3"/>'
    s+=scaled(woman(0,0,"#FF5FA2"),550,206,0.42)
    s+=TAIL; open(OUT+"film-the-chain.svg","w").write(s)

    # 2. None of this is a ban: the pipsqueak upstairs, and he's hungry
    s=head(W,H,"#7B4FD6")
    s+='<line x1="30" y1="390" x2="650" y2="390"/>'
    s+=monster(330,388,"bang",2.0,stink=True)
    s+='<ellipse cx="200" cy="384" rx="70" ry="12" fill="#fff"/><ellipse cx="200" cy="382" rx="46" ry="6" fill="#FFF6E5" stroke-width="3"/>'
    s+=f'<path d="M418,372 L448,300" stroke-width="6"/><ellipse cx="454" cy="288" rx="14" ry="18" fill="#D9D9D9" transform="rotate(22 454 288)"/>'
    for (x1,y1,x2,y2) in [(478,276,502,264),(480,300,506,302),(440,268,432,246)]:
        s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{YEL}" stroke-width="6"/>'
    s+=TAIL; open(OUT+"film-hungry-pipsqueak.svg","w").write(s)

    # 3. Which experts? Two white coats pointing opposite ways
    s=head(W,H,"#6BCB77")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=doctor(250,170)+'<path d="M236,216 L180,200 L120,186"/><path d="M264,216 L276,280 L262,310"/>'
    s+=doctor(430,170)+'<path d="M444,216 L500,200 L560,186"/><path d="M416,216 L404,280 L418,310"/>'
    s+=f'<rect x="250" y="270" width="34" height="46" rx="4" fill="#9C6B3C"/><rect x="255" y="278" width="24" height="32" fill="#fff" stroke-width="3"/>'
    s+=f'<rect x="398" y="270" width="34" height="46" rx="4" fill="#9C6B3C"/><rect x="403" y="278" width="24" height="32" fill="#fff" stroke-width="3"/>'
    s+=TAIL; open(OUT+"film-which-experts.svg","w").write(s)

    # 4. Expert verdicts move with the times: a weathervane in a white coat
    s=head(W,H,"#7FD3FF")
    s+='<path d="M120,440 L120,330 L340,250 L560,330 L560,440 Z" fill="#FF5A5F"/><path d="M100,338 L340,250 L580,338" stroke-width="7"/>'
    s+='<line x1="340" y1="250" x2="340" y2="110" stroke-width="6"/><line x1="300" y1="180" x2="380" y2="180" stroke-width="4"/><line x1="340" y1="150" x2="340" y2="210" stroke-width="4"/>'
    s+=scaled(doctor(0,0,"squeeze"),340,60,0.42)
    s+='<path d="M368,74 L420,64 M368,84 L428,92" stroke-width="4"/>'
    for (y,l) in [(90,90),(140,130),(200,100)]:
        s+=f'<path d="M{40},{y} q{l/2},-16 {l},0" stroke="#fff" stroke-width="5"/><path d="M{560},{y+20} q{l/2},-16 {l},0" stroke="#fff" stroke-width="5"/>'
    s+='<path d="M440,120 a26,26 0 1,1 20,30" stroke="#fff" stroke-width="5"/><path d="M200,120 a26,26 0 1,0 -20,30" stroke="#fff" stroke-width="5"/>'
    s+=TAIL; open(OUT+"film-weathervane.svg","w").write(s)

    # 5. Forgiveness has a door: the counselor, the doctor and you
    s=head(W,H,"#2B3A8F")
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+='<rect x="490" y="120" width="130" height="290" fill="#FFF3B0"/><path d="M490,120 L450,140 L450,404 L490,410 Z" fill="#9C6B3C"/>'
    s+=man(130,190,"flat","#8E5BD6")+legs(130,342,14)
    s+=doctor(250,190,"flat")
    s+=man(370,190,"flat")+legs(370,342,14)
    for x in (130,250,370):
        s+=f'<path d="M{x-14},{x and 236} L{x-24},{290} M{x+16},236 L{x+26},290"/>'
    s+=TAIL; open(OUT+"film-the-door.svg","w").write(s)

if __name__=="__main__":
    draw(sys.argv[1])
