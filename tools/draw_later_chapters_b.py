# Drawings for the walls of text in the later chapters (batch B), in the style of tools/draw_illustrations.py.
# Usage: python3 tools/draw_later_chapters_b.py images/illustrations/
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



HAIR="#9C6B3C"; BLOND="#FFC93C"; SKIN="#FFE3C7"; COAT="#fff"; WOOD="#9C6B3C"
def woman(x,y,dress,hair=HAIR,face="flat",back=False):
    o=f'<path d="M{x-38},{y} C{x-40},{y-50} {x+40},{y-50} {x+36},{y} L{x+36},{y+30} L{x-38},{y+30} Z" fill="{hair}"/>'
    o+=man(x,y,face,dress)
    if back: o+=f'<circle cx="{x}" cy="{y}" r="34" fill="{hair}"/>'
    else: o+=f'<path d="M{x-36},{y-12} C{x-30},{y-42} {x+30},{y-42} {x+34},{y-10} C{x+10},{y-24} {x-16},{y-22} {x-36},{y-12} Z" fill="{hair}"/>'
    return o
def whead(x,y,hair=HAIR,face="flat",back=False):
    o=f'<path d="M{x-38},{y} C{x-40},{y-50} {x+40},{y-50} {x+36},{y} L{x+36},{y+30} L{x-38},{y+30} Z" fill="{hair}"/><circle cx="{x}" cy="{y}" r="34" fill="{hair if back else "#fff"}"/>'
    if not back:
        o+=face_(x,y,face)+f'<path d="M{x-36},{y-12} C{x-30},{y-42} {x+30},{y-42} {x+34},{y-10} C{x+10},{y-24} {x-16},{y-22} {x-36},{y-12} Z" fill="{hair}"/>'
    return o
def face_(x,y,face):
    if face=="happy": return f'<path d="M{x-12},{y-6} q5,-6 10,0" stroke-width="3.5"/><path d="M{x+6},{y-6} q5,-6 10,0" stroke-width="3.5"/><path d="M{x-6},{y+10} q8,9 16,0" stroke-width="3.5"/>'
    if face=="sleep": return f'<path d="M{x-12},{y-4} q5,5 10,0" stroke-width="3.5"/><path d="M{x+6},{y-4} q5,5 10,0" stroke-width="3.5"/>'
    if face=="sick": return f'<path d="M{x-12},{y-4} q5,5 10,0" stroke-width="3.5"/><path d="M{x+6},{y-4} q5,5 10,0" stroke-width="3.5"/><path d="M{x-4},{y+14} q6,-4 12,0" stroke-width="3.5"/>'
    return dot(x-6,y-6)+dot(x+10,y-6)+f'<line x1="{x-4}" y1="{y+14}" x2="{x+10}" y2="{y+14}" stroke-width="3.5"/>'
def scaled(svg,x,y,sc,op=1): return f'<g transform="translate({x},{y}) scale({sc})" opacity="{op}">{svg}</g>'
def stetho(x,y): return f'<path d="M{x-14},{y+40} L{x-10},{y+70} Q{x},{y+96} {x+12},{y+70} L{x+16},{y+40}" stroke-width="4"/><circle cx="{x+1}" cy="{y+82}" r="7" fill="#D9D9D9" stroke-width="3"/>'
def heart(x,y,sc=1.0,fill=None): return f'<path transform="translate({x},{y}) scale({sc})" d="M0,10 C-20,-14 -40,4 -24,20 L0,40 L24,20 C40,4 20,-14 0,10 Z" fill="{fill or RED}"/>'
def sweat(x,y): return f'<path d="M{x},{y} q-8,12 0,16 q8,-4 0,-16 Z" fill="#4FB3FF" stroke-width="2.5"/>'
def phone(x,y,w=30,h=50,rot=0): return f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{INK}"/><rect x="{x+4}" y="{y+6}" width="{w-8}" height="{h-12}" rx="2" fill="{GLOW}" stroke="none"/></g>'
def cloud(x,y,w,h): 
    return f'<ellipse cx="{x}" cy="{y}" rx="{w/2}" ry="{h/2}" fill="#fff"/>'
def bubble(x,y,w,h,tx,ty):
    o=cloud(x,y,w,h)
    o+=f'<circle cx="{(x+tx)/2}" cy="{(y+h/2+ty)/2}" r="9" fill="#fff"/><circle cx="{tx}" cy="{ty}" r="6" fill="#fff"/>'
    return o
def reel(x,y,r=26):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3b3b3b"/>'+"".join(f'<circle cx="{x+dx*r/44}" cy="{y+dy*r/44}" r="{r*0.22}" fill="#FFF6E5" stroke-width="2.5"/>' for dx,dy in [(0,-24),(0,24),(-24,0),(24,0)])

def book(x,y,col="#FF5A5F",rot=0): return f'<g transform="rotate({rot} {x+25} {y+17})"><rect x="{x}" y="{y}" width="50" height="34" rx="3" fill="{col}"/><line x1="{x+6}" y1="{y+4}" x2="{x+6}" y2="{y+30}" stroke-width="3"/></g>'
def floor(s,col=None): return s+(f'<line x1="30" y1="410" x2="650" y2="410" stroke="{col}"/>' if col else '<line x1="30" y1="410" x2="650" y2="410"/>')
def bed(x,y,w,blanket,pillow="#fff",legcol=None):
    lc=f' stroke="{legcol}"' if legcol else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="70" rx="10" fill="#FFF6E5"/><line x1="{x+20}" y1="{y+70}" x2="{x+20}" y2="408"{lc}/><line x1="{x+w-20}" y1="{y+70}" x2="{x+w-20}" y2="408"{lc}/><rect x="{x+16}" y="{y-28}" width="110" height="46" rx="16" fill="{pillow}"/>'
def child(x,y,face="flat",shirt="#FF8C42"): return scaled(man(0,0,face,shirt)+legs(0,152,10),x,y,0.62)
def draw(OUT):
    W,H=680,440
    def save(name,s): open(OUT+name+".svg","w").write(s+TAIL)

    # 1. The Locked Door: the man people meet and the man behind the door
    s=head(W,H,"#9AD0FF")
    s+='<path d="M60,410 L60,170 L340,60 L620,170 L620,410 Z" fill="#FFF6E5"/><line x1="340" y1="170" x2="340" y2="410"/><line x1="60" y1="170" x2="620" y2="170"/>'
    s+='<rect x="342" y="172" width="276" height="236" fill="#1B2459"/>'
    s+=man(200,240,"happy")+'<path d="M196,392 L186,408 M212,392 L222,408"/><path d="M214,286 L250,240 L262,210"/><path d="M186,286 L170,330"/>'
    s+=f'<ellipse cx="480" cy="330" rx="50" ry="30" fill="{GLOW}" fill-opacity="0.4" stroke="none"/>'
    s+=f'<g transform="rotate(14 480 360)">'+man(480,270,"blank")+'</g><path d="M470,330 L486,346 L500,330"/>'+phone(472,318,24,36)
    s+='<path d="M60,410 L620,410"/>'
    save("locked-door-two-men",s)

    # 2. The Locked Door: in the light it's a small, dull thing
    s=head(W,H,"#2B3A8F")
    s+='<defs><filter id="shadow"><feColorMatrix type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.45 0"/></filter></defs>'
    s+='<g filter="url(#shadow)">'+monster(500,400,"dangle",4.2,stink=False)+'</g>'
    s+=f'<path d="M120,250 L330,190 L330,410 Z" fill="#FFF3B0" fill-opacity="0.55" stroke="none"/>'
    s+=f'<rect x="60" y="232" width="70" height="36" rx="8" fill="#6B6B6B"/><rect x="122" y="226" width="16" height="48" rx="4" fill="{YEL}"/><circle cx="60" cy="250" r="14" fill="{SKIN}"/>'
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+=monster(300,404,"dangle",0.8,stink=False)
    save("locked-door-small-in-the-light",s)

    # 3. Timing: the quiet hotel room, and he strolls straight through
    s=floor(head(W,H,"#FFB347"))
    s+=bed(60,300,300,"#7B4FD6")+f'<rect x="60" y="320" width="300" height="50" fill="#7B4FD6"/>'
    s+=f'<rect x="80" y="100" width="180" height="110" rx="6" fill="#141414"/><rect x="92" y="112" width="156" height="86" fill="#3b3b3b"/>'
    s+=man(480,180,"happy")+'<path d="M476,332 L450,406"/><path d="M494,332 L530,402"/><path d="M466,226 L444,272"/><path d="M494,226 L540,270 L560,300"/>'
    s+=f'<rect x="548" y="300" width="70" height="90" rx="10" fill="{RED}"/><line x1="560" y1="390" x2="560" y2="404"/><line x1="606" y1="390" x2="606" y2="404"/>'
    s+='<path d="M520,150 l0,-30 l14,-4 l0,26" stroke-width="4"/><circle cx="516" cy="150" r="6" fill="#141414"/><circle cx="530" cy="146" r="6" fill="#141414"/>'
    save("timing-the-hotel-room",s)

    # 4. Timing: the sell looks cheap
    s=floor(head(W,H,"#7FD3FF"))
    s+='<line x1="220" y1="260" x2="200" y2="408" stroke-width="8"/><line x1="460" y1="260" x2="480" y2="408" stroke-width="8"/>'
    s+=f'<path d="M140,60 L540,60 L540,260 L140,260 Z" fill="#FF5FA2"/><path d="M540,60 L540,140 L470,60 Z" fill="#fff"/><path d="M470,60 L540,140 L500,150 Z" fill="#E04A8C"/>'
    s+=heart(300,110,2.2,"#FFD23F")+"".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="none"/>' for x,y in [(190,100),(230,210),(430,110),(470,220),(200,160)])
    s+=man(580,240,"blank")+'<path d="M576,392 L566,408 M592,392 L602,408"/><path d="M566,286 L556,330 M594,286 L604,330"/>'
    s+='<path d="M570,256 q10,8 20,0" stroke-width="3"/>'
    save("timing-the-cheap-sell",s)

    # 5. Timing: if he knew you'd walked out, he would envy you
    s=floor(head(W,H,"#6BCB77"))
    s+=man(170,190,"squeeze")+legs(170,342,14)+'<path d="M156,236 L200,250 M184,236 L210,240"/>'
    s+='<rect x="70" y="120" width="220" height="290" rx="6" fill="none" stroke-width="6"/>'+"".join(f'<line x1="{x}" y1="120" x2="{x}" y2="410" stroke-width="6"/>' for x in (114,158,202,246))
    s+=f'<circle cx="560" cy="90" r="40" fill="{YEL}"/>'
    s+=man(480,190,"happy")+'<path d="M476,342 L450,406"/><path d="M494,342 L530,402"/><path d="M466,236 L440,280 M494,236 L520,280"/>'
    save("timing-he-would-envy-you",s)

    # 6. The Easy Way to Stop: let your sorrow look up, then get up
    s=floor(head(W,H,"#5C7AEA"))
    s+='<path d="M380,0 L520,0 L420,410 L260,410 Z" fill="#FFF3B0" fill-opacity="0.45" stroke="none"/>'
    s+=man(330,220,"happy")+'<path d="M324,372 L300,408 L250,408"/><path d="M344,372 L370,408"/><path d="M316,266 L290,300 M346,266 L380,230 L400,200"/>'
    save("easy-way-get-up",s)

    # 7. The Easy Way to Stop: you can believe your own promises
    s=floor(head(W,H,"#FF8FB1"))
    s+=man(230,190,"happy")+legs(230,342,14)+'<path d="M244,236 L300,270 L340,262"/><path d="M216,236 L200,290"/>'
    s+=man(450,190,"happy")+legs(450,342,14)+'<path d="M436,236 L380,270 L340,262"/><path d="M464,236 L480,290"/>'
    s+=f'<circle cx="340" cy="262" r="12" fill="{SKIN}"/>'
    s+='<path d="M320,220 l-6,-14 M340,214 l0,-16 M360,220 l6,-14" stroke="#fff" stroke-width="4"/>'
    save("easy-way-shake-on-it",s)

    # 8. Isn't It Marvelous?: nearly rid of him
    s=floor(head(W,H,"#FFD23F"))
    s+=man(260,190,"happy")+legs(260,342,16)+'<path d="M246,236 L190,180 L170,150"/><path d="M274,236 L330,180 L350,150"/>'
    s+=monster(520,404,"dangle",1.0,stink=False)+'<ellipse cx="590" cy="402" rx="30" ry="8" fill="#fff"/>'
    save("marvelous-nearly-rid-of-him",s)

    # 9. Isn't It Marvelous?: falling asleep by staring at the clock
    s=head(W,H,"#1B2459")+moon(590,70,18)
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+=bed(60,300,360,"#7B4FD6",legcol="#fff")
    s+='<circle cx="130" cy="280" r="34" fill="#fff"/><circle cx="122" cy="276" r="7" fill="#fff"/><circle cx="142" cy="276" r="7" fill="#fff"/>'+dot(124,276,3.5)+dot(144,276,3.5)+'<circle cx="132" cy="296" r="5" fill="#fff"/>'
    s+=f'<path d="M170,310 L420,310 L420,370 L170,370 Z" fill="{SHIRT}"/>'
    s+='<rect x="470" y="320" width="120" height="88" fill="#FFF6E5" stroke="#141414"/>'+clock(490,280)
    s+='<path d="M170,264 L460,290" stroke="#FFF3B0" stroke-width="3" stroke-dasharray="6 10"/>'
    save("marvelous-staring-at-the-clock",s)

    # 10. Will It Be Harder for Me?: no bigger at fifty than at fifteen
    s=floor(head(W,H,"#FF8C42"))
    s+='<rect x="240" y="40" width="70" height="370" fill="#FFF6E5"/>'+"".join(f'<line x1="240" y1="{y}" x2="{262 if i%2 else 276}" y2="{y}" stroke-width="3"/>' for i,y in enumerate(range(60,410,25)))
    s+='<line x1="290" y1="330" x2="340" y2="330" stroke="#FF3B30" stroke-width="5"/><line x1="290" y1="334" x2="340" y2="334" stroke="#2F6BFF" stroke-width="5"/>'
    s+=monster(390,404,"tantrum",1.0,stink=False)
    save("harder-no-bigger",s)

    # 11. Will It Be Harder for Me?: nobody's born needing it
    s=floor(head(W,H,"#9AD0FF"))
    s+='<line x1="340" y1="0" x2="340" y2="70" stroke-width="3"/><line x1="280" y1="70" x2="400" y2="70" stroke-width="4"/>'+"".join(f'<line x1="{x}" y1="70" x2="{x}" y2="100" stroke-width="2"/><circle cx="{x}" cy="108" r="10" fill="{c}"/>' for x,c in [(290,"#FFD23F"),(340,"#FF5FA2"),(390,"#6BCB77")])
    s+='<rect x="200" y="260" width="280" height="90" rx="8" fill="#FFF6E5"/>'+"".join(f'<line x1="{x}" y1="200" x2="{x}" y2="350" stroke-width="5"/>' for x in range(210,480,30))+'<line x1="200" y1="200" x2="480" y2="200" stroke-width="6"/><line x1="220" y1="350" x2="220" y2="408"/><line x1="460" y1="350" x2="460" y2="408"/>'
    s+=f'<circle cx="280" cy="250" r="26" fill="#fff"/><path d="M268,248 q5,5 10,0 M284,248 q5,5 10,0" stroke-width="3"/><path d="M300,246 L430,246 L430,280 L300,280 Z" fill="#7FD3FF"/>'
    s+='<path d="M420,180 q10,-10 20,0 M450,160 q8,-8 16,0" stroke="#fff" stroke-width="4"/>'
    save("harder-the-crib",s)

    # 12. The Final Step: failed fifty times, same step
    s=floor(head(W,H,"#7B4FD6"))
    s+='<rect x="120" y="340" width="440" height="70" fill="#FFF6E5"/>'
    s+=man(240,170,"happy")+'<path d="M236,322 L226,410 M252,322 L270,340"/><path d="M226,216 L206,270 M254,216 L274,270"/>'
    s+='<rect x="210" y="232" width="34" height="12" fill="#fff" transform="rotate(-20 227 238)"/><rect x="246" y="280" width="30" height="12" fill="#fff" transform="rotate(25 261 286)"/><rect x="230" y="150" width="20" height="10" fill="#fff"/>'
    s+=man(440,170,"happy")+'<path d="M436,322 L426,410 M452,322 L470,340"/><path d="M426,216 L406,270 M454,216 L474,270"/>'
    save("final-step-same-step",s)

    # 13. The Final Step: walking out through an open door
    s=floor(head(W,H,"#2B3A8F"),"#fff")
    s+='<rect x="380" y="90" width="200" height="320" fill="#FFF3B0"/><path d="M380,90 L330,110 L330,404 L380,410 Z" fill="#9C6B3C"/>'
    s+=f'<circle cx="520" cy="160" r="30" fill="{YEL}"/><path d="M430,150 q8,-8 16,0 q8,-8 16,0 M470,220 q6,-6 12,0 q6,-6 12,0" stroke-width="3"/>'
    s+=man(470,240,"happy")+'<path d="M466,392 L446,408 M484,392 L500,408"/><path d="M456,286 L436,330 M484,286 L506,330"/>'
    save("final-step-the-open-door",s)

    # 14. Questions Men Ask: "Is it gone yet?"
    s=floor(head(W,H,"#33C3D6"))
    s+=bed(220,280,380,"#FF5A5F")+f'<rect x="220" y="300" width="380" height="50" fill="#FF5A5F"/>'
    s+='<circle cx="150" cy="370" r="30" fill="#fff"/>'+dot(162,366)+dot(174,366)
    s+=f'<path d="M120,360 C90,360 70,380 70,404 L150,404"/><rect x="170" y="380" width="40" height="18" rx="4" fill="#6B6B6B"/><path d="M210,370 L330,350 L330,408 L210,398 Z" fill="#FFF3B0" fill-opacity="0.6" stroke="none"/>'
    save("questions-is-it-gone-yet",s)

    # 15. Questions Men Ask: against the counterfeit
    s=head(W,H,"#6BCB77")
    s+='<rect x="60" y="130" width="250" height="140" rx="10" fill="#C7F0B0"/><rect x="74" y="144" width="222" height="112" rx="6" fill="none" stroke-width="3"/>'
    s+=f'<circle cx="168" cy="200" r="22" fill="none" stroke="{YEL}" stroke-width="9"/><circle cx="200" cy="200" r="22" fill="none" stroke="{YEL}" stroke-width="9"/><circle cx="168" cy="200" r="22"/><circle cx="200" cy="200" r="22"/>'
    s+='<g transform="rotate(8 495 200)"><rect x="370" y="130" width="250" height="140" rx="10" fill="#E8E8A0"/><rect x="384" y="144" width="222" height="112" rx="6" fill="none" stroke-width="3" stroke-dasharray="10 8"/></g>'
    s+=monster(495,236,"tantrum",0.8,stink=False)
    s+='<path d="M600,130 l20,-20 M610,150 l26,-6" stroke="#fff" stroke-width="4"/>'
    save("questions-the-counterfeit",s)

    # 16. Now: what you've been given is today
    s=floor(head(W,H,"#FFB347"))
    s+='<ellipse cx="560" cy="200" rx="110" ry="80" fill="#fff" fill-opacity="0.7" stroke="none"/><ellipse cx="620" cy="280" rx="80" ry="60" fill="#fff" fill-opacity="0.6" stroke="none"/>'
    for (x,y) in [(80,390),(120,396),(60,370)]: s+=f'<path d="M{x},{y} l20,-14 l18,10 l-4,16 l-24,4 Z" fill="#fff" stroke-width="3"/>'
    s+=man(320,190,"happy")+legs(320,342,16)+'<path d="M306,236 L290,290 L304,300 M334,236 L350,290 L356,300"/>'
    s+=f'<rect x="300" y="250" width="60" height="70" rx="4" fill="#fff"/><rect x="300" y="250" width="60" height="16" fill="{RED}"/><circle cx="330" cy="292" r="10" fill="{YEL}"/>'
    s+='<path d="M290,256 l-16,-6 M370,256 l16,-6 M282,284 l-18,0 M378,284 l18,0" stroke="#fff" stroke-width="5"/>'
    save("now-today",s)

    # 17. Now: the people in front of you
    s=floor(head(W,H,"#FF8FB1"))
    s+=man(180,190,"happy")+woman(500,190,"#2FB3A8",HAIR,"happy")+child(290,230,"happy","#FFD23F")+child(390,230,"happy","#6BCB77")
    s+='<rect x="120" y="300" width="440" height="20" rx="6" fill="#9C6B3C"/><line x1="150" y1="320" x2="150" y2="408"/><line x1="530" y1="320" x2="530" y2="408"/>'
    s+=f'<ellipse cx="340" cy="294" rx="50" ry="12" fill="#fff"/><path d="M310,292 Q340,262 370,292 Z" fill="#E2A24E"/>'
    save("now-the-people-in-front-of-you",s)

    # 18. Now: tell one man
    s=floor(head(W,H,"#5C7AEA"))
    s+=man(220,190,"happy")+legs(220,342,14)+'<path d="M234,236 L290,260 L320,250"/><path d="M206,236 L190,290"/>'
    s+=man(460,190,"flat","#FF8C42")+legs(460,342,14)+'<path d="M446,236 L390,260 L370,250"/><path d="M474,236 L490,290"/>'
    s+=book(320,232,"#FFD23F",-6)
    save("now-tell-one-man",s)

    # 19. Parents: tell him your own story
    s=head(W,H,"#FF8C42")+f'<circle cx="540" cy="250" r="70" fill="{YEL}" stroke="none"/>'
    s+='<path d="M0,300 L680,300 L680,412 Q680,440 652,440 L28,440 Q0,440 0,412 Z" fill="#6BCB77" stroke="none"/><line x1="0" y1="300" x2="680" y2="300"/>'
    s+='<rect x="160" y="300" width="300" height="18" rx="6" fill="#9C6B3C"/><line x1="180" y1="318" x2="180" y2="380"/><line x1="440" y1="318" x2="440" y2="380"/>'
    s+=man(240,150,"flat")+'<path d="M236,302 L276,304 L280,380 M252,302 L290,300 L296,378"/><path d="M254,196 L300,220"/><path d="M226,196 L216,250"/>'
    s+=scaled(man(0,0,"happy","#FFD23F"),370,200,0.62)+'<path d="M366,294 L392,298 L394,350 M376,294 L400,292 L404,348"/>'
    save("parents-his-fathers-story",s)

    # 20. Pastors: thank him first
    s=floor(head(W,H,"#9AD0FF"))
    s+='<rect x="380" y="100" width="150" height="310" fill="#FFF6E5"/><path d="M380,100 L340,120 L340,404 L380,410 Z" fill="#9C6B3C"/>'
    s+=man(460,190,"happy","#141414")+legs(460,342,14)+'<rect x="452" y="226" width="16" height="10" fill="#fff"/>'
    s+=man(240,190,"squeeze","#FF8C42")+legs(240,342,14)+sweat(200,174)
    s+='<path d="M254,236 L310,262 L350,256"/><path d="M446,236 L390,262 L350,256"/><circle cx="350" cy="256" r="12" fill="'+SKIN+'"/><path d="M226,236 L210,290 M474,236 L490,290"/>'
    save("pastors-thank-him-first",s)

if __name__=="__main__":
    draw(sys.argv[1])
