# Drawings for the walls of text in the later chapters (The Empty House opening), in the style of tools/draw_illustrations.py.
# Usage: python3 tools/draw_rebuild_4.py images/illustrations/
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
    # The Empty House: you threw him out, swept up, and felt clean
    s=floor(head(W,H,"#9AD0FF"))+sun(600,70,28)
    s+='<path d="M0,330 L680,330 L680,412 Q680,440 652,440 L28,440 Q0,440 0,412 Z" fill="#6BCB77" stroke="none"/>'
    s+='<path d="M60,410 L60,170 L230,80 L400,170 L400,410 Z" fill="#FFF6E5"/><rect x="250" y="250" width="90" height="160" fill="#3D2B56"/><path d="M340,250 L380,262 L380,410 L340,410 Z" fill="#FF5A5F"/>'
    s+=window(100,200,90,70,"#BFE3FF")
    s+=scaled(man(0,0,"happy","#2F6BFF")+legs(0,152,10),296,272-0,0.55).replace('','')
    s+=f'<path d="M288,322 L262,300 M306,322 L330,300"/><line x1="262" y1="300" x2="244" y2="404" stroke="#9C6B3C" stroke-width="6"/><path d="M230,404 L258,404 L262,384 L236,384 Z" fill="{YEL}" stroke-width="3"/>'
    s+=f'<g transform="rotate(10 336 296)">{phone(324,276,24,40)}</g><path d="M332,288 L344,288 L342,304 L334,304 Z M330,286 L346,286" stroke-width="2.5" fill="#fff"/>'
    s+=''.join(f'<path d="M{x},{y-10} L{x},{y+10} M{x-10},{y} L{x+10},{y}" stroke="#fff" stroke-width="4"/>' for x,y in [(230,240),(372,226),(214,300)])
    s+=monster(520,404,"tantrum",0.85)
    s+='<path d="M460,380 q-14,-10 -24,4 M440,360 q-10,-6 -18,0" stroke-width="3"/>'
    save("empty-house-thrown-out",s)
def draw_phone(OUT):
    W,H=680,440
    def save(name,s): open(OUT+name+".svg","w").write(s+TAIL)
    # The Empty House: a close-up of the phone, the bad apps shaking with their X badges
    s=head(W,H,"#FFB347")
    s+='<defs><linearGradient id="ig" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#FEDA75"/><stop offset="0.45" stop-color="#FA7E1E"/><stop offset="0.7" stop-color="#D62976"/><stop offset="1" stop-color="#4F5BD5"/></linearGradient></defs>'
    s+='<rect x="200" y="24" width="280" height="440" rx="34" fill="#141414"/><rect x="214" y="44" width="252" height="420" rx="20" fill="#5C7AEA"/>'
    s+='<rect x="300" y="32" width="80" height="8" rx="4" fill="#3b3b3b" stroke="none"/>'
    xs=[226,286,346,406]; ys=[64,134,204,274]
    plain=[("#6BCB77",'<circle cx="{c}" cy="{m}" r="12" fill="#fff" stroke="none"/>'),("#FFD23F",'<path d="M{a},{m} l12,-12 l12,12 l-12,12 Z" fill="#fff" stroke="none"/>'),
           ("#33C3D6",'<rect x="{a}" y="{b}" width="26" height="18" rx="3" fill="#fff" stroke="none"/>'),("#FF8FB1",'<circle cx="{c}" cy="{m}" r="6" fill="#fff" stroke="none"/>'),
           ("#9B5DE5",'<path d="M{a},{b} l26,9 l-26,9 Z" fill="#fff" stroke="none"/>'),("#2FB3A8",'<rect x="{a}" y="{b}" width="26" height="18" rx="9" fill="#fff" stroke="none"/>')]
    bad={(1,1):"tube",(2,1):"lock",(1,2):"flame",(3,0):"camera",(0,2):"note",(2,3):"alien",(3,2):"ghost"}
    k=0
    for r,y in enumerate(ys):
        for c,x in enumerate(xs):
            cx,cy=x+24,y+24
            if (c,r) in bad:
                kind=bad[(c,r)]; rot=-7 if (c+r)%2 else 7
                g=f'<g transform="rotate({rot} {cx} {cy})">'
                if kind=="tube": g+=f'<rect x="{x}" y="{y}" width="48" height="48" rx="11" fill="#141414" stroke="#fff" stroke-width="3"/><rect x="{x+20}" y="{y+14}" width="22" height="20" rx="5" fill="#FF9900" stroke="none"/><rect x="{x+6}" y="{y+20}" width="11" height="8" rx="2" fill="#fff" stroke="none"/>'
                if kind=="lock": g+=f'<rect x="{x}" y="{y}" width="48" height="48" rx="11" fill="#00AFF0"/><path d="M{cx-8},{cy-2} v-6 a8,8 0 0,1 16,0 v6" stroke="#fff" stroke-width="4"/><rect x="{cx-12}" y="{cy-3}" width="24" height="18" rx="3" fill="#fff" stroke="none"/>'
                if kind=="camera": g+=f'<rect x="{x}" y="{y}" width="48" height="48" rx="11" fill="url(#ig)"/><rect x="{cx-14}" y="{cy-14}" width="28" height="28" rx="8" fill="none" stroke="#fff" stroke-width="3.5"/><circle cx="{cx}" cy="{cy}" r="7" fill="none" stroke="#fff" stroke-width="3.5"/><circle cx="{cx+8}" cy="{cy-8}" r="2" fill="#fff" stroke="none"/>'
                if kind=="note":
                    g+=f'<rect x="{x}" y="{y}" width="48" height="48" rx="11" fill="#141414"/>'
                    for dx,col in ((-2,"#25F4EE"),(2,"#FE2C55"),(0,"#fff")): g+=f'<path d="M{cx+2+dx},{cy-14} v20 a6,6 0 1,1 -4,-5 M{cx+2+dx},{cy-14} q4,8 12,8" stroke="{col}" stroke-width="4" fill="none"/>'
                if kind=="alien": g+=f'<rect x="{x}" y="{y}" width="48" height="48" rx="11" fill="#FF4500"/><ellipse cx="{cx}" cy="{cy+4}" rx="15" ry="11" fill="#fff" stroke="none"/><circle cx="{cx+10}" cy="{cy-14}" r="3.5" fill="#fff" stroke="none"/><path d="M{cx},{cy-6} L{cx+3},{cy-15} L{cx+10},{cy-14}" stroke="#fff" stroke-width="2.5"/><circle cx="{cx-5}" cy="{cy+3}" r="2.6" fill="#FF4500" stroke="none"/><circle cx="{cx+5}" cy="{cy+3}" r="2.6" fill="#FF4500" stroke="none"/>'
                if kind=="ghost": g+=f'<rect x="{x}" y="{y}" width="48" height="48" rx="11" fill="#FFFC00"/><path d="M{cx-13},{cy+12} L{cx-13},{cy-2} a13,13 0 0,1 26,0 L{cx+13},{cy+12} l-5,-3 l-4,4 l-4,-4 l-4,4 l-4,-4 Z" fill="#fff" stroke-width="2.5"/>'
                if kind=="flame": g+=f'<rect x="{x}" y="{y}" width="48" height="48" rx="11" fill="#FD5068"/><path d="M{cx},{cy-16} C{cx+16},{cy-2} {cx+14},{cy+16} {cx},{cy+16} C{cx-14},{cy+16} {cx-14},{cy} {cx-6},{cy-6} C{cx-4},{cy} {cx},{cy} {cx},{cy-16} Z" fill="#fff" stroke="none"/>'
                g+=f'<circle cx="{x+2}" cy="{y+2}" r="11" fill="{RED}" stroke-width="3"/><path d="M{x-3},{y-3} l10,10 M{x+7},{y-3} l-10,10" stroke="#fff" stroke-width="3.5"/></g>'
                g+=f'<path d="M{x-6},{y+30} q-6,-6 0,-12 M{x+54},{y+18} q6,6 0,12" stroke="#fff" stroke-width="3"/>'
                s+=g
            else:
                col,glyph=plain[k%len(plain)]; k+=1
                s+=f'<rect x="{x}" y="{y}" width="48" height="48" rx="11" fill="{col}"/>'+glyph.format(a=cx-13,b=cy-9,c=cx,m=cy)
    s+='<path d="M200,440 Q150,400 170,330 L200,320" fill="#fff"/><path d="M480,440 Q540,410 520,330 L480,320" fill="#fff"/>'
    s+='<path d="M580,440 C560,370 470,290 430,240 Q418,226 408,234 Q400,246 412,258 L466,330 C470,380 486,420 500,440 Z" fill="#fff"/>'
    save("empty-house-deleting-the-apps",s)

if __name__=="__main__":
    draw_phone(sys.argv[1])
