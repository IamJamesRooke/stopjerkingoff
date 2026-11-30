# Drawings for the walls of text in the later chapters (batch C), in the style of tools/draw_illustrations.py.
# Usage: python3 tools/draw_later_chapters_c.py images/illustrations/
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
def standing(x,face="flat",shirt=SHIRT,y=176,spread=14): return man(x,y,face,shirt)+legs(x,y+152,spread)
def couch(x,y,w,col="#FF8C42"): return f'<rect x="{x}" y="{y}" width="{w}" height="70" rx="16" fill="{col}"/><rect x="{x}" y="{y+50}" width="{w}" height="50" rx="12" fill="{col}"/><rect x="{x-20}" y="{y+30}" width="34" height="74" rx="12" fill="{col}"/><rect x="{x+w-14}" y="{y+30}" width="34" height="74" rx="12" fill="{col}"/><line x1="{x+10}" y1="{y+100}" x2="{x+10}" y2="410"/><line x1="{x+w-10}" y1="{y+100}" x2="{x+w-10}" y2="410"/>'
def table(x,y,w,col=WOOD): return f'<rect x="{x}" y="{y}" width="{w}" height="18" rx="6" fill="{col}"/><line x1="{x+20}" y1="{y+18}" x2="{x+20}" y2="410"/><line x1="{x+w-20}" y1="{y+18}" x2="{x+w-20}" y2="410"/>'
def plate(x,y,food=None):
    o=f'<ellipse cx="{x}" cy="{y}" rx="34" ry="9" fill="#fff"/>'
    if food: o+=f'<path d="M{x-20},{y-2} Q{x},{y-26} {x+20},{y-2} Z" fill="{food}"/>'
    return o
def sun(x,y,r=40): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{YEL}" stroke="none"/>'+"".join(f'<line x1="{x+(r+10)*c}" y1="{y+(r+10)*s}" x2="{x+(r+26)*c}" y2="{y+(r+26)*s}" stroke="{YEL}" stroke-width="6"/>' for c,s in [(1,0),(-1,0),(0,1),(0,-1),(.7,.7),(-.7,.7),(.7,-.7),(-.7,-.7)])
def window(x,y,w,h,sky="#1F2A5A"): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{sky}"/><line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}"/><line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}"/>'
def ring(x,y,r=10): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{YEL}" stroke-width="6"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke-width="2"/>'
def gift(x,y,s=60,col=RED): return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="4" fill="{col}"/><rect x="{x+s/2-7}" y="{y}" width="14" height="{s}" fill="{YEL}" stroke-width="3"/><path d="M{x+s/2},{y} C{x+s/2-30},{y-30} {x+s/2-30},{y} {x+s/2},{y} C{x+s/2+30},{y-30} {x+s/2+30},{y} {x+s/2},{y}" fill="{YEL}" stroke-width="3"/>'

def draw(OUT):
    W,H=680,440
    def save(name,s): open(OUT+name+".svg","w").write(s+TAIL)

    # 1. Lies About Porn: try it the other way around
    s=floor(head(W,H,"#FF8FB1"))
    s+=couch(300,250,300,"#5C7AEA")
    s+=scaled(woman(0,0,"#FFD23F",HAIR,"flat"),450,230,0.7)+phone(470,262,26,40,10)
    s+='<path d="M486,262 L520,240 L560,250 L530,290 Z" fill="#BFE3FF" fill-opacity="0.55" stroke="none"/>'
    s+='<rect x="60" y="90" width="130" height="320" fill="#FFF6E5"/><rect x="60" y="90" width="130" height="320" fill="none"/>'
    s+=standing(125,"squeeze","#2F6BFF")+'<path d="M111,222 L90,280 M139,222 L170,200 L188,190"/>'
    s+=f'<g transform="translate(200,110)">{heart(0,0,1.1)}<path d="M0,10 L-6,22 L6,28 L0,40" stroke-width="4"/></g>'
    save("lies-the-other-way-around",s)

    # 2. Devil's Data Scientists: the feast that never came
    s=floor(head(W,H,"#7FD8BE"))
    s+=table(60,300,560)
    for x in (140,240,440,540): s+=plate(x,296)
    s+=f'<rect x="320" y="226" width="44" height="70" rx="6" fill="#fff"/><path d="M342,226 L342,206" stroke-width="4"/><path d="M342,206 q-8,-14 0,-22 q8,8 0,22" fill="{YEL}" stroke-width="3"/>'
    s+=scaled(man(0,0,"blank","#6B6B6B"),480,170,0.75)+phone(500,230,26,40,-6)+'<path d="M500,236 L470,190 L520,180 Z" fill="#BFE3FF" fill-opacity="0.5" stroke="none"/>'
    save("data-the-empty-feast",s)

    # 3. Beware of Cutting Down: dinner by appointment
    s=floor(head(W,H,"#FFB347"))
    s+='<rect x="70" y="70" width="170" height="150" rx="8" fill="#fff"/><rect x="70" y="70" width="170" height="34" rx="8" fill="'+RED+'"/>'
    for i in range(7):
        cx=86+i*22; s+=f'<rect x="{cx}" y="124" width="16" height="16" fill="#FFF6E5" stroke-width="2.5"/><rect x="{cx}" y="160" width="16" height="16" fill="#FFF6E5" stroke-width="2.5"/>'
    s+='<circle cx="226" cy="168" r="16" fill="none" stroke="'+RED+'" stroke-width="5"/>'
    s+=table(300,300,300)+plate(450,296)
    s+=f'<rect x="420" y="250" width="60" height="44" fill="none"/>'
    s+=monster(450,276,"bang",0.85,stink=True)+f'<path d="M430,286 L470,286 L450,306 Z" fill="#fff" stroke-width="3"/>'
    s+=f'<path d="M380,296 L384,250 M376,250 L376,264 M384,250 L384,264 M392,250 L392,264" stroke-width="4"/><path d="M522,296 L522,250" stroke-width="4"/>'
    save("cutting-down-dinner-by-appointment",s)

    # 4. Do Not Negotiate: the caller who can't take no
    s=floor(head(W,H,"#9AD0FF"))
    s+=table(80,300,200)+f'<rect x="130" y="262" width="100" height="38" rx="10" fill="{RED}"/><path d="M120,262 Q180,226 240,262" fill="{RED}" stroke-width="5"/><circle cx="180" cy="281" r="10" fill="#fff"/>'
    s+='<path d="M110,220 l-20,-16 M130,206 l-8,-24 M250,220 l20,-16 M230,206 l8,-24" stroke-width="5"/>'
    s+=standing(470,"happy","#6BCB77")+'<path d="M456,222 L430,276 M484,222 L520,270"/>'
    s+='<path d="M560,140 L600,140 M560,170 L620,170" stroke="#fff" stroke-width="5"/>'
    save("negotiate-let-the-caller-call",s)

    # 5. Every Man in the Trap: one jar
    s=floor(head(W,H,"#FFD23F"))
    s+='<path d="M200,110 L480,110 L500,150 L500,400 Q500,410 490,410 L190,410 Q180,410 180,400 L180,150 Z" fill="#E8F7FF" fill-opacity="0.8"/><rect x="190" y="90" width="300" height="24" rx="6" fill="#9C6B3C"/>'
    for i,(x,c,f) in enumerate([(230,"#FF5A5F","squeeze"),(290,"#2F6BFF","flat"),(350,"#6BCB77","blank"),(410,"#FF8C42","flat"),(460,"#9B5DE5","squeeze")]):
        s+=scaled(man(0,0,f,c)+legs(0,152,8),x,250,0.45)
    s+='<g transform="translate(560,98)"><ellipse cx="0" cy="0" rx="14" ry="9" fill="#141414"/><ellipse cx="-6" cy="-10" rx="9" ry="6" fill="#fff" fill-opacity="0.8" stroke-width="3"/><ellipse cx="6" cy="-10" rx="9" ry="6" fill="#fff" fill-opacity="0.8" stroke-width="3"/></g>'
    save("types-one-jar",s)

    # 6. Man Led by a Woman: free at the party
    s=floor(head(W,H,"#C3A6FF"))
    s+='<path d="M60,90 Q180,130 300,90 Q420,130 540,90 Q600,110 630,96" stroke="#fff" stroke-width="3"/>'
    for x,c in [(90,"#FF5A5F"),(150,YEL),(210,"#6BCB77"),(270,"#33C3D6"),(330,"#FF8C42"),(390,"#FF8FB1"),(450,"#5C7AEA"),(510,"#FFD23F"),(570,"#FF5A5F")]: s+=f'<circle cx="{x}" cy="{110 if x%120 else 104}" r="9" fill="{c}" stroke-width="3"/>'
    s+=scaled(woman(0,0,"#FF5A5F",HAIR,"happy")+legs(0,152,10),140,190,0.85)+scaled(woman(0,0,"#FFD23F",BLOND,"happy")+legs(0,152,10),250,200,0.8)
    s+=standing(450,"happy","#2F6BFF")+'<path d="M436,222 L420,290 M464,222 L496,250 L500,236"/><path d="M494,236 L508,236 L504,212 L490,212 Z" fill="#fff" stroke-width="3"/>'
    s+=f'<path d="M520,404 C560,380 600,404 620,396" stroke="{RED}" stroke-width="5"/><circle cx="516" cy="404" r="9" fill="none" stroke="{RED}" stroke-width="5"/>'
    save("led-free-at-the-party",s)

    # 7. The Hookup: one long night
    s=floor(head(W,H,"#1F2A5A"),"#fff")
    s+=window(420,70,180,120,"#0E1638")+moon(500,110,18)+stars([(450,90),(570,100),(540,160),(470,170)])
    s+=couch(120,250,300,"#9B5DE5")
    s+=scaled(man(0,0,"blank","#FF8C42"),200,230,0.7)+scaled(woman(0,0,"#33C3D6",HAIR,"flat"),340,230,0.7)
    for i,(x,y,r) in enumerate([(80,100,-14),(150,80,10),(230,120,-6),(300,90,16)]):
        s+=f'<g transform="rotate({r} {x} {y})"><rect x="{x-20}" y="{y-24}" width="40" height="48" rx="3" fill="#fff"/><rect x="{x-20}" y="{y-24}" width="40" height="12" fill="{RED}"/></g>'
    save("hookup-one-long-night",s)

    # 8. Where the Line Is: a gift or a hit
    s=head(W,H,"#FFF3B0")+'<line x1="340" y1="40" x2="340" y2="400" stroke-dasharray="14 12"/>'
    s+=f'<rect x="20" y="20" width="300" height="400" rx="20" fill="#FFB347" stroke="none"/>'
    s+=scaled(man(0,0,"happy","#2F6BFF")+legs(0,152,10),90,160,0.8)+scaled(woman(0,0,"#FF5A5F",HAIR,"happy")+legs(0,152,10),250,160,0.8)
    s+=gift(140,230,52)+'<path d="M102,206 L140,250 M238,206 L192,250"/>'+ring(170,320,9)+ring(186,320,9)
    s+=f'<rect x="360" y="20" width="300" height="400" rx="20" fill="#2B2F4A" stroke="none"/>'
    s+=scaled(man(0,0,"blank","#6B6B6B")+legs(0,152,10),510,160,0.8)+phone(530,220,26,40,-8)+'<path d="M530,226 L490,170 L560,160 Z" fill="#BFE3FF" fill-opacity="0.5" stroke="none"/>'
    save("line-gift-or-hit",s)

    # 9. Where the Line Is: water from your own well
    s=floor(head(W,H,"#9AD0FF"))+sun(580,90,34)
    s+='<path d="M60,410 L60,220 L200,140 L340,220 L340,410 Z" fill="#FFF6E5"/><rect x="170" y="300" width="60" height="110" fill="#FF5A5F"/>'
    s+='<ellipse cx="470" cy="330" rx="70" ry="20" fill="#B0B0B0"/><path d="M400,330 L400,400 Q470,420 540,400 L540,330" fill="#B0B0B0"/><path d="M410,330 L410,220 M530,330 L530,220 M396,220 L544,220"/><path d="M470,220 L470,290"/><rect x="456" y="290" width="28" height="26" fill="#9C6B3C"/>'
    s+=scaled(man(0,0,"happy","#6BCB77")+legs(0,152,10),600,224,0.72)+'<path d="M586,268 L574,250 L566,252"/><path d="M556,236 l10,0 l-2,20 l-8,0 Z" fill="#4FB3FF" stroke-width="3"/>'
    save("line-your-own-well",s)

    # 10. Test Drive: a long drive with your clothes on
    s=head(W,H,"#FFB347")+sun(560,110,40)
    s+='<path d="M0,330 L680,330 L680,412 Q680,440 652,440 L28,440 Q0,440 0,412 Z" fill="#6B6B6B" stroke="none"/><line x1="0" y1="330" x2="680" y2="330"/>'+"".join(f'<line x1="{x}" y1="385" x2="{x+50}" y2="385" stroke="#fff" stroke-width="6"/>' for x in range(30,680,110))
    s+=f'<path d="M150,330 L150,270 Q160,240 200,236 L260,200 L400,200 L450,240 L520,250 Q540,256 540,290 L540,330 Z" fill="#33C3D6"/><path d="M272,212 L330,212 L330,246 L240,246 Z M342,212 L396,212 L430,246 L342,246 Z" fill="#E8F7FF"/>'
    s+=f'<circle cx="230" cy="334" r="26" fill="#141414"/><circle cx="460" cy="334" r="26" fill="#141414"/><circle cx="230" cy="334" r="8" fill="#ccc"/><circle cx="460" cy="334" r="8" fill="#ccc"/>'
    s+=scaled(face_(0,0,"happy"),300,230,0.5)+f'<circle cx="300" cy="230" r="17" fill="#fff"/>'+dot(296,228,2)+dot(306,228,2)+'<path d="M294,236 q6,5 12,0" stroke-width="3"/>'
    s+=f'<path d="M370,214 C366,200 404,200 400,214 L400,236 L370,236 Z" fill="{HAIR}" stroke-width="3"/><circle cx="386" cy="230" r="17" fill="#fff"/>'+dot(380,228,2)+dot(390,228,2)+'<path d="M380,236 q6,5 12,0" stroke-width="3"/>'
    save("test-drive-the-long-drive",s)

    # 11. Test Drive: who stays
    s=floor(head(W,H,"#FF8FB1"))+window(470,60,150,110,"#BFE3FF")
    s+=table(180,290,320)
    s+=scaled(man(0,0,"happy","#2F6BFF"),150,200,0.85)+scaled(woman(0,0,"#FFD23F",HAIR,"happy"),530,200,0.85)
    s+=f'<rect x="250" y="262" width="30" height="28" rx="4" fill="#fff"/><path d="M280,270 q12,0 10,10 q-2,8 -10,6" stroke-width="3"/><rect x="400" y="262" width="30" height="28" rx="4" fill="#fff"/><path d="M400,270 q-12,0 -10,10 q2,8 10,6" stroke-width="3"/>'
    s+=heart(340,190,0.9,"#FF5A5F")
    save("test-drive-who-stays",s)

    # 12. Safe Road: moving the odds
    s=floor(head(W,H,"#7FD8BE"))
    s+='<path d="M340,410 L340,150 M300,410 L380,410"/><circle cx="340" cy="140" r="12" fill="#141414"/>'
    s+='<g transform="rotate(-12 340 150)"><line x1="160" y1="150" x2="520" y2="150"/><path d="M160,150 L130,220 L190,220 Z M520,150 L490,220 L550,220 Z" fill="none" stroke-width="3"/><path d="M120,220 Q160,250 200,220 Z" fill="#fff"/><path d="M480,220 Q520,250 560,220 Z" fill="#fff"/></g>'
    s+=f'<rect x="132" y="206" width="40" height="34" rx="4" fill="{YEL}" transform="rotate(-12 340 150)"/>'
    s+=scaled(man(0,0,"happy","#FF8C42")+legs(0,152,10),90,250,0.62)+'<path d="M98,300 L130,280"/>'
    save("safe-road-moving-the-odds",s)

    # 13. Safe Road: lust is the drink
    s=floor(head(W,H,"#2FB3A8"))
    s+=f'<ellipse cx="340" cy="300" rx="240" ry="40" fill="#1E7B4A"/><line x1="200" y1="336" x2="200" y2="410"/><line x1="480" y1="336" x2="480" y2="410"/>'
    for i,(x,r) in enumerate([(250,-8),(290,6),(410,12)]): s+=f'<g transform="rotate({r} {x} 296)"><rect x="{x-14}" y="276" width="28" height="40" rx="3" fill="#fff"/></g>'
    s+=scaled(man(0,0,"happy","#2F6BFF"),340,190,0.8)+'<path d="M352,226 L420,280 L470,276"/>'
    s+=f'<path d="M480,250 L520,250 L512,290 L488,290 Z" fill="#FFB347" fill-opacity="0.8"/><path d="M530,252 l20,-10 M534,272 l24,0" stroke="#fff" stroke-width="5"/>'
    save("safe-road-push-away-the-drink",s)

    # 14. Compartmentalise: the finish line
    s=floor(head(W,H,"#9AD0FF"))
    s+='<line x1="300" y1="160" x2="300" y2="410"/><line x1="300" y1="160" x2="300" y2="410"/>'+f'<path d="M300,260 C280,280 270,300 260,330" stroke="{RED}" stroke-width="6"/><path d="M300,260 C330,250 360,270 380,262" stroke="{RED}" stroke-width="6"/>'
    s+='<rect x="292" y="150" width="16" height="16" fill="#fff"/>'
    s+=standing(200,"happy","#FFD23F")+'<path d="M186,222 L150,170 M214,222 L250,170"/>'+f'<circle cx="200" cy="250" r="20" fill="{YEL}"/><circle cx="200" cy="250" r="9" fill="none" stroke-width="3"/>'
    s+=monster(470,400,"bang",0.9)+f'<path d="M440,330 L500,330 L470,354 Z" fill="#fff" stroke-width="3"/><path d="M520,400 L540,320 M512,320 L512,340 M520,320 L520,340 M528,320 L528,340" stroke-width="4"/>'
    save("comp-past-the-finish-line",s)

    # 15. Easy Way to Stop: phone face down on the cushion
    s=floor(head(W,H,"#FFB347"))+window(470,60,150,110,"#BFE3FF")+sun(545,115,22)
    s+=couch(140,250,320,"#5C7AEA")
    s+=scaled(man(0,0,"flat","#FF8C42"),240,220,0.75)+'<path d="M226,268 Q236,250 252,240"/>'
    s+=f'<rect x="340" y="282" width="50" height="16" rx="5" fill="#141414"/>'
    s+=bubble(150,120,110,70,210,180)+f'<rect x="120" y="102" width="20" height="34" rx="4" fill="#141414"/><path d="M118,136 L178,102" stroke="{RED}" stroke-width="6"/><circle cx="168" cy="122" r="8" fill="#FFD23F"/>'
    save("easy-way-face-down",s)

    # 16. What Your Body Will Do: stopping has broken him
    s=floor(head(W,H,"#5C7AEA"))+bed(260,300,340,"#FFD23F")+f'<rect x="260" y="320" width="340" height="40" fill="#FFD23F"/>'
    s+=scaled(man(0,0,"squeeze","#FF8C42"),200,200,0.85)+'<path d="M190,330 L180,410 M214,330 L230,410"/>'
    s+='<ellipse cx="200" cy="96" rx="70" ry="30" fill="#B0B0B0"/>'+"".join(f'<line x1="{x}" y1="136" x2="{x-6}" y2="156" stroke="#4FB3FF" stroke-width="5"/>' for x in (160,190,220,250))
    s+='<rect x="560" y="80" width="80" height="210" fill="#FFF6E5"/>'+monster(600,270,"tantrum",0.6,stink=True)
    save("body-he-thinks-it-broke-him",s)

    # 17. Harder for Me: use none of them
    s=floor(head(W,H,"#FF8FB1"))
    s+=standing(170,"flat","#2F6BFF")+'<path d="M184,222 L250,210 L262,190 M262,190 L262,226"/><path d="M156,222 L140,290"/>'
    s+=table(320,300,300)
    s+=phone(350,240,34,56,-10)+f'<circle cx="450" cy="276" r="22" fill="#E2A24E"/><circle cx="450" cy="276" r="8" fill="#FF8FB1"/>'
    s+=f'<rect x="510" y="262" width="70" height="34" rx="16" fill="#3b3b3b"/><circle cx="530" cy="278" r="5" fill="#fff" stroke="none"/><circle cx="562" cy="278" r="5" fill="#fff" stroke="none"/>'
    s+=f'<path d="M500,160 L560,160 L550,230 L510,230 Z" fill="#FFB347" fill-opacity="0.8"/>'
    save("harder-use-none-of-them",s)

    # 18. Fit for Service: the devil's shop
    s=floor(head(W,H,"#3D2B56"),"#fff")
    s+='<rect x="60" y="80" width="560" height="160" fill="#5A3F7A"/>'+"".join(f'<line x1="60" y1="{y}" x2="620" y2="{y}"/>' for y in (130,190))
    for i in range(9): s+=phone(80+i*60,90,26,36)+(f'<rect x="{84+i*60}" y="150" width="28" height="36" rx="3" fill="#FFB347"/>' if i%2 else f'<circle cx="{96+i*60}" cy="170" r="16" fill="{RED}"/>')
    s+=f'<rect x="60" y="270" width="560" height="140" fill="#9C6B3C"/>'
    s+=f'<ellipse cx="300" cy="256" rx="14" ry="8" fill="{RED}" stroke="none"/><ellipse cx="380" cy="256" rx="14" ry="8" fill="{RED}" stroke="none"/>'
    s+=f'<rect x="420" y="296" width="140" height="70" rx="8" fill="#FFF6E5"/><rect x="440" y="312" width="100" height="18" fill="#BFE3FF"/><circle cx="510" cy="350" r="7" fill="{YEL}"/>'
    save("fit-the-devils-shop",s)

    # 19. Final Step: on his knees
    s=floor(head(W,H,"#FFB347"))+window(460,60,170,120,"#FFE8A3")+sun(545,130,26)
    s+=bed(120,300,280,"#33C3D6")+f'<rect x="120" y="320" width="280" height="40" fill="#33C3D6"/>'
    s+=man(460,250,"squeeze","#6BCB77")+'<path d="M450,400 L420,404 L410,410 M470,400 L470,410"/>'
    s+='<path d="M446,296 L428,330 L440,330 M474,296 L452,330 L440,330"/>'
    save("final-step-on-his-knees",s)

    # 20. Let It Ring: already free
    s=floor(head(W,H,"#9AD0FF"))+sun(520,120,46)
    s+='<path d="M0,330 L680,330 L680,412 Q680,440 652,440 L28,440 Q0,440 0,412 Z" fill="#6BCB77" stroke="none"/><line x1="0" y1="330" x2="680" y2="330"/>'
    s+=man(250,150,"happy","#FF5A5F")+legs(250,302,24)+'<path d="M236,196 L180,120 M264,196 L320,120"/>'
    s+='<path d="M100,250 q10,-10 20,0 q10,-10 20,0 M560,250 q10,-10 20,0 q10,-10 20,0" stroke-width="4"/>'
    save("ring-already-free",s)

    # 21. If You Slip: get up and face forward
    s=floor(head(W,H,"#FFD23F"))
    s+=scaled(man(0,0,"flat","#2F6BFF"),150,250,0.7,0.35)+'<path d="M110,404 L190,404" stroke-opacity="0.35"/>'
    s+=standing(380,"happy","#2F6BFF")+'<path d="M366,222 L340,290 M394,222 L430,280"/><path d="M472,250 L560,250 M540,230 L560,250 L540,270" stroke-width="7"/>'
    s+='<path d="M330,400 l-14,-4 M440,400 l14,-4" stroke-width="3"/><circle cx="310" cy="390" r="5" fill="#C9A26B" stroke="none"/><circle cx="300" cy="380" r="4" fill="#C9A26B" stroke="none"/>'
    save("slip-face-forward",s)

if __name__=="__main__":
    draw(sys.argv[1])
