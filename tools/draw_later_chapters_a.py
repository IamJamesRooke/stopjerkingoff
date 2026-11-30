# Drawings for the walls of text in the later chapters (batch A), in the style of tools/draw_illustrations.py.
# Usage: python3 tools/draw_later_chapters_a.py images/illustrations/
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

def draw(OUT):
    W,H=680,440
    def save(name,s): open(OUT+name+".svg","w").write(s+TAIL)

    # 1. You Would If You Could: "See? I'm a faithful man."
    s=head(W,H,"#2B3A8F")+stars([(80,50),(200,30),(600,60),(420,40)])
    s+='<line x1="30" y1="410" x2="650" y2="410" stroke="#fff"/>'
    s+=f'<rect x="40" y="170" width="180" height="240" fill="#5A3E9B"/><rect x="100" y="290" width="60" height="120" fill="{YEL}"/><rect x="60" y="200" width="50" height="50" fill="{YEL}"/><rect x="150" y="200" width="50" height="50" fill="{YEL}"/>'
    s+='<line x1="560" y1="410" x2="560" y2="150" stroke="#fff" stroke-width="6"/><path d="M560,150 L520,150" stroke="#fff" stroke-width="6"/><ellipse cx="520" cy="166" rx="22" ry="12" fill="#FFF3B0"/>'
    s+=f'<g transform="rotate(-10 380 400)">'+man(380,190,"happy")+'<path d="M374,342 L344,406"/><path d="M394,342 L432,402"/><path d="M362,236 L330,262 L352,282"/><path d="M398,236 L428,262 L408,282"/></g>'
    save("would-faithful-man",s)

    # 2. You Would If You Could: could he tell her at lunch?
    s=head(W,H,"#FFB347")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(200,200,"flat")+sweat(160,184)+sweat(240,180)
    s+=woman(480,200,"#2FB3A8",HAIR,"happy")
    s+=f'<rect x="150" y="320" width="380" height="18" rx="6" fill="{WOOD}"/><line x1="180" y1="338" x2="180" y2="408"/><line x1="500" y1="338" x2="500" y2="408"/>'
    s+='<path d="M240,312 L300,312 L296,302 L244,302 Z" fill="#FFD9A0"/><path d="M390,312 L450,312 L446,302 L394,302 Z" fill="#FFD9A0"/>'
    s+=bubble(120,80,190,100,180,150)+'<rect x="50" y="56" width="140" height="48" fill="#3b3b3b"/>'+"".join(f'<rect x="{58+i*22}" y="60" width="10" height="7" fill="#fff" stroke="none"/><rect x="{58+i*22}" y="93" width="10" height="7" fill="#fff" stroke="none"/>' for i in range(6))+'<rect x="64" y="70" width="40" height="20" fill="#FF8FB1" stroke-width="2"/><rect x="112" y="70" width="40" height="20" fill="#FF8FB1" stroke-width="2"/>'
    save("would-lunch-test",s)

    # 3. You Would If You Could: his own private movie theater
    s=head(W,H,"#1B2459")
    s+='<rect x="120" y="40" width="440" height="170" rx="8" fill="#FFF6E5" fill-opacity="0.85"/>'
    s+=scaled(woman(0,0,"#FF5FA2"),340,110,0.55,0.6)
    for row,y in enumerate((300,360)):
        for x in range(80,620,80):
            s+=f'<rect x="{x}" y="{y}" width="64" height="50" rx="12" fill="#C0303A"/>'
    s+=man(360,230,"happy")
    s+='<rect x="320" y="300" width="64" height="50" rx="12" fill="#C0303A"/>'
    s+='<path d="M346,276 L310,250 L290,236"/><path d="M290,226 L262,210 L262,250 L290,236 Z" fill="#FFD23F"/>'
    s+='<path d="M380,276 L410,296"/><path d="M400,288 L440,288 L434,330 L406,330 Z" fill="#fff"/><path d="M406,288 l4,8 l6,-8 l6,8 l6,-8 l6,8 l4,-8" stroke="#FF3B30" stroke-width="3"/>'+"".join(f'<circle cx="{x}" cy="282" r="6" fill="#FFF3B0" stroke-width="2"/>' for x in (410,422,434))
    save("would-private-theater",s)

    # 4. The Chase: a man waiting for a test result
    s=head(W,H,"#9AD0FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<circle cx="540" cy="100" r="40" fill="#fff"/><line x1="540" y1="100" x2="540" y2="74" stroke-width="4"/><line x1="540" y1="100" x2="560" y2="110" stroke-width="4"/>'
    for x in (100,420,520):
        s+=f'<rect x="{x}" y="300" width="80" height="20" rx="6" fill="#FF8C42"/><rect x="{x}" y="230" width="14" height="90" rx="6" fill="#FF8C42"/><line x1="{x+10}" y1="320" x2="{x+10}" y2="408"/><line x1="{x+70}" y1="320" x2="{x+70}" y2="408"/>'
    s+=f'<rect x="240" y="300" width="80" height="20" rx="6" fill="#FF8C42"/><rect x="240" y="230" width="14" height="90" rx="6" fill="#FF8C42"/><line x1="250" y1="320" x2="250" y2="408"/><line x1="310" y1="320" x2="310" y2="408"/>'
    s+=man(290,160,"flat")+sweat(250,144)+sweat(330,140)
    s+='<path d="M288,312 L330,316 L334,408"/><path d="M302,312 L346,306 L352,404"/>'
    s+='<path d="M276,206 L262,250 L292,262"/><path d="M304,206 L322,250 L300,262"/>'+phone(282,240,26,40)
    save("chase-waiting-for-a-result",s)

    # 5. The Chase: texting the picture
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(220,200,"happy")+legs(220,352,14)
    s+='<path d="M206,246 L196,290 L222,304"/><path d="M234,246 L248,290 L226,304"/>'+phone(212,280,26,40)
    for i,(x,y) in enumerate([(270,160),(300,130)]): s+=f'<circle cx="{x}" cy="{y}" r="{6+i*4}" fill="#fff"/>'
    s+='<rect x="340" y="30" width="250" height="210" rx="10" fill="#FFF6E5"/>'
    s+=f'<rect x="380" y="56" width="170" height="160" rx="6" fill="#E2A24E"/><rect x="396" y="72" width="138" height="128" fill="#BFE3FF"/>'
    s+=scaled(woman(0,0,"#7B4FD6"),465,120,0.5)
    s+=heart(312,40,0.6)+heart(600,60,0.5)
    save("chase-texting-the-picture",s)

    # 6. The Hookup: lonelier beside a stranger
    s=head(W,H,"#1B2459")+moon(580,70,20)+stars([(90,60),(200,40),(470,50)])
    s+='<rect x="470" y="40" width="160" height="110" fill="#2B3A8F"/><line x1="550" y1="40" x2="550" y2="150"/>'
    s+=f'<rect x="60" y="250" width="560" height="110" rx="12" fill="#FFF6E5"/><line x1="80" y1="360" x2="80" y2="408" stroke="#fff"/><line x1="600" y1="360" x2="600" y2="408" stroke="#fff"/>'
    s+=f'<rect x="80" y="220" width="200" height="50" rx="18" fill="#fff"/><rect x="400" y="220" width="200" height="50" rx="18" fill="#fff"/>'
    s+='<circle cx="180" cy="228" r="34" fill="#fff"/>'+dot(172,222)+dot(190,222)+'<line x1="174" y1="244" x2="188" y2="244" stroke-width="3.5"/>'
    s+=whead(500,228,HAIR,back=True)+f'<circle cx="500" cy="186" r="14" fill="{HAIR}"/>'
    s+=f'<path d="M60,262 L620,262 L620,350 L60,350 Z" fill="{SHIRT}"/>'
    s+='<path d="M190,180 l0,-24 M210,186 l14,-18" stroke="#fff" stroke-width="4"/>'
    save("hookup-lonelier-beside-her",s)

    # 7. The Hookup: would you have kept her?
    s=head(W,H,"#6BCB77")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=man(150,200,"flat")+legs(150,352,14)+'<path d="M136,246 L120,300 M164,246 L180,300"/>'
    for (x,y,r) in [(196,150,8),(224,124,12)]: s+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>'
    s+='<ellipse cx="440" cy="130" rx="200" ry="100" fill="#fff"/>'
    s+=f'<circle cx="320" cy="130" r="22" fill="none" stroke="{YEL}" stroke-width="9"/><circle cx="350" cy="130" r="22" fill="none" stroke="{YEL}" stroke-width="9"/><circle cx="320" cy="130" r="22"/><circle cx="350" cy="130" r="22"/>'
    s+=f'<path d="M400,120 Q440,80 480,120 Z" fill="#7FD3FF"/><path d="M400,120 L480,120 L476,150 L404,150 Z" fill="#7FD3FF"/><circle cx="414" cy="160" r="10" fill="#fff"/><circle cx="468" cy="160" r="10" fill="#fff"/>'
    s+=f'<rect x="510" y="86" width="80" height="80" rx="6" fill="#fff"/><rect x="510" y="86" width="80" height="20" fill="{RED}"/>'+"".join(f'<circle cx="{526+16*(i%4)}" cy="{122+16*(i//4)}" r="3" fill="{INK}" stroke="none"/>' for i in range(12))
    save("hookup-would-you-keep-her",s)

    # 8. But I'm Going to Marry Her: a picture belongs to whoever holds the phone
    s=head(W,H,"#FFD23F")
    for i,x in enumerate((90,250,410,570)):
        y=260 if i%2==0 else 220
        s+=f'<path d="M{x-40},440 L{x-20},{y+40} L{x+20},{y+40} L{x+40},440 Z" fill="{["#2F6BFF","#FF5A5F","#6BCB77","#7B4FD6"][i]}"/>'
        s+=f'<ellipse cx="{x}" cy="{y+20}" rx="30" ry="26" fill="{SKIN}"/>'
    for i,x in enumerate((90,250,410,570)):
        y=260 if i%2==0 else 220
        if i<3: s+=f'<path d="M{x+30},{y+4} q50,{-40 if i%2==0 else 30} 120,{-30 if i%2==0 else 40}" stroke="#fff" stroke-width="4" stroke-dasharray="6 10"/>'
    s+=phone(555,190,30,50,12)
    save("marry-her-the-phone-passed-on",s)

    # 9. But I'm Going to Marry Her: the year she's sick in bed
    s=head(W,H,"#7FD3FF")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<rect x="60" y="260" width="320" height="100" rx="12" fill="#FFF6E5"/><line x1="80" y1="360" x2="80" y2="408"/><line x1="360" y1="360" x2="360" y2="408"/><rect x="40" y="200" width="30" height="210" rx="8" fill="{WOOD}"/>'
    s+=f'<rect x="80" y="230" width="110" height="50" rx="18" fill="#fff"/>'+whead(140,230,HAIR,"sick")
    s+=f'<path d="M110,270 L380,270 L380,350 L110,350 Z" fill="#FF8FB1"/>'
    s+='<path d="M150,200 q-6,-12 0,-20 M132,206 q-6,-12 0,-20" stroke="#4FB3FF" stroke-width="3"/>'
    s+=man(500,180,"flat")+legs(500,332,14)
    s+='<path d="M486,226 L440,270 M514,226 L470,272"/><rect x="400" y="262" width="100" height="16" rx="4" fill="'+WOOD+'"/>'
    s+='<path d="M424,262 Q424,240 446,240 Q468,240 468,262 Z" fill="#fff"/><path d="M436,234 q-4,-10 2,-18 M452,234 q-4,-10 2,-18" stroke="#fff" stroke-width="3"/>'
    save("marry-her-the-sick-year",s)

    # 10. Fit for Service: the man with a house to frame, and the bait
    s=head(W,H,"#FFB347")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    for x in (300,380,460,540,620):
        s+=f'<line x1="{x}" y1="200" x2="{x}" y2="408" stroke="{WOOD}" stroke-width="12"/>'
    s+=f'<path d="M290,200 L460,110 L630,200" stroke="{WOOD}" stroke-width="12"/><line x1="290" y1="200" x2="630" y2="200" stroke="{WOOD}" stroke-width="12"/>'
    s+=man(180,200,"blank")+legs(180,352,14)
    s+='<path d="M194,246 L240,260 L262,240"/><rect x="250" y="222" width="40" height="18" rx="4" fill="#6B6B6B" transform="rotate(-30 270 231)"/>'
    s+='<path d="M166,246 L130,200 L120,170"/>'
    s+='<line x1="100" y1="0" x2="100" y2="120" stroke="#fff" stroke-width="3"/>'+phone(86,118,30,50)
    save("fit-the-house-and-the-bait",s)

    # 11. Fit for Service: turning down a pest's dinner order
    s=head(W,H,"#7B4FD6")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=monster(170,400,"bang",1.7)
    s+='<rect x="236" y="250" width="70" height="90" rx="6" fill="#fff" transform="rotate(10 271 295)"/>'+"".join(f'<line x1="{248}" y1="{270+i*16}" x2="{292}" y2="{274+i*16}" stroke-width="3" transform="rotate(10 271 295)"/>' for i in range(4))
    s+=f'<rect x="540" y="130" width="100" height="280" fill="{YEL}"/><path d="M540,130 L506,146 L506,404 L540,410 Z" fill="{WOOD}"/>'
    s+=man(440,200,"happy")+'<path d="M436,352 L410,406"/><path d="M454,352 L486,402"/><path d="M426,246 L404,292"/><path d="M454,246 L482,286"/>'
    save("fit-the-pests-order",s)

    # 12. For the People Beside Him: a suitcase he never unpacked
    s=head(W,H,"#FF8FB1")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+=f'<path d="M420,410 L420,180 Q520,60 620,180 L620,410" stroke="#fff" stroke-width="14"/>'+"".join(heart(x,y,0.5,"#FF5FA2") for (x,y) in [(440,150),(520,90),(600,150),(420,250),(620,250)])
    s+=man(240,170,"flat","#3b3b3b")+'<path d="M236,322 L222,408"/><path d="M252,322 L270,408"/><path d="M234,212 l6,10 l6,-10 Z" fill="#fff"/>'
    s+='<path d="M226,216 L210,270 L230,300"/><path d="M254,216 L290,262 L300,300"/>'
    s+=f'<rect x="270" y="300" width="120" height="84" rx="10" fill="#B07A44"/><path d="M310,300 q20,-20 40,0" stroke-width="5"/><path d="M276,320 L384,368 M384,320 L276,368" stroke="#D9D9D9" stroke-width="10"/><rect x="290" y="330" width="26" height="18" fill="#FFD23F" transform="rotate(-12 303 339)"/>'
    save("beside-him-the-suitcase",s)

    # 13. For the People Beside Him: he's preached himself that sermon
    s=head(W,H,"#33C3D6")
    s+='<line x1="30" y1="410" x2="650" y2="410"/>'
    s+='<rect x="360" y="60" width="220" height="300" rx="14" fill="#9C6B3C"/><rect x="376" y="76" width="188" height="268" rx="6" fill="#D6F2FF"/>'
    s+=man(220,180,"squeeze")+legs(220,332,14)+'<path d="M206,226 L190,280"/><path d="M234,226 L300,200 L340,170"/>'
    s+=scaled(man(0,0,"squeeze")+'<path d="M14,46 L-52,20 L-92,-10"/><path d="M-14,46 L-30,100"/>',470,180,0.8,0.75)
    save("beside-him-his-own-sermon",s)

if __name__=="__main__":
    draw(sys.argv[1])
