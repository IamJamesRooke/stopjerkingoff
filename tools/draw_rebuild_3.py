# Drawings for the walls of text in the later chapters (rebuild, set 3), in the style of tools/draw_illustrations.py.
# Usage: python3 tools/draw_rebuild_3.py images/illustrations/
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

    # 1. What Am I Giving Up: if you're married, you get it back
    s=floor(head(W,H,"#FF8FB1"))+sun(570,100,34)
    s+=standing(260,"happy","#2F6BFF")+standing(400,"happy","#FFD23F").replace('fill="#fff"/>','fill="#fff"/>',1)
    s+=f'<path d="M366,190 C366,140 434,140 434,190 L434,220 L366,220 Z" fill="{HAIR}"/>'+f'<circle cx="400" cy="176" r="34" fill="#fff"/>'+dot(388,172)+dot(410,172)+'<path d="M386,186 q14,12 28,0"/>'
    s+='<path d="M274,222 L330,262 L386,222"/><path d="M246,222 L230,290 M414,222 L430,290"/>'
    s+=heart(330,120,1.0)+heart(290,90,0.6,"#FF5A5F")+heart(372,84,0.5,"#FF5A5F")
    save("giving-up-get-it-back",s)

    # 2. Just Once: he picked up
    s=floor(head(W,H,"#9AD0FF"))
    s+=table(60,300,220)+f'<rect x="110" y="270" width="100" height="30" rx="10" fill="{RED}"/><path d="M160,270 L160,240 L230,200" stroke-width="4"/>'
    s+=standing(300,"squeeze","#FF8C42")+f'<path d="M314,222 L340,190 L320,160"/><path d="M300,150 q30,-10 40,10 l-6,8 q-14,-10 -28,-4 Z" fill="{RED}"/><path d="M286,222 L260,280"/>'
    s+=bubble(520,140,200,140,400,220)+monster(520,190,"bang",0.75,stink=True)+f'<rect x="560" y="140" width="40" height="20" rx="6" fill="{RED}" transform="rotate(-20 580 150)"/>'
    save("just-once-he-picked-up",s)

    # 3. Every Man in the Trap: shallow end to deep, one pool
    s=head(W,H,"#FFD23F")
    s+='<path d="M40,150 L640,150 L640,410 L40,410 Z" fill="#FFF6E5"/>'
    for i,(x,c,f) in enumerate([(100,"#FF5A5F","flat"),(195,"#2F6BFF","flat"),(290,"#6BCB77","squeeze"),(385,"#FF8C42","squeeze"),(480,"#9B5DE5","blank"),(575,"#141414","squeeze")]):
        s+=scaled(man(0,0,f,c),x,196+i*14,0.42)
    s+='<path d="M50,250 L630,250 L630,400 L50,400 Z" fill="#4FB3FF" fill-opacity="0.6" stroke="none"/><path d="M50,250 L630,250" stroke="#fff" stroke-width="4"/>'
    save("trap-shallow-to-deep",s)

    # 4. You Would If You Could: faithful because nobody offered
    s=floor(head(W,H,"#3D2B56"),"#fff")
    s+='<rect x="60" y="230" width="560" height="40" rx="8" fill="#9C6B3C"/><rect x="60" y="270" width="560" height="140" fill="#7A5230"/>'
    for x in (80,140,200,260): s+=f'<rect x="{x}" y="120" width="26" height="60" rx="6" fill="#FFB347"/>'
    s+=f'<rect x="80" y="180" width="200" height="10" fill="#9C6B3C"/>'
    s+=scaled(man(0,0,"flat","#2F6BFF"),400,200,0.7)+f'<rect x="440" y="206" width="22" height="26" rx="4" fill="#FFB347"/>'
    for x in (400,520): s+=f'<rect x="{x-30}" y="300" width="60" height="14" rx="5" fill="{RED}"/><line x1="{x}" y1="314" x2="{x}" y2="408" stroke="#fff"/>'
    save("would-nobody-offered",s)

    # 5. The Hookup: once is the whole promise broken
    s=head(W,H,"#C3A6FF")
    s+=f'<g transform="rotate(-14 280 230)"><path d="M280,140 A90,90 0 0,0 280,320" fill="none" stroke="{YEL}" stroke-width="26"/><path d="M280,140 A90,90 0 0,0 280,320" fill="none" stroke-width="4"/></g>'
    s+=f'<g transform="rotate(18 400 230)"><path d="M400,140 A90,90 0 0,1 400,320" fill="none" stroke="{YEL}" stroke-width="26"/><path d="M400,140 A90,90 0 0,1 400,320" fill="none" stroke-width="4"/></g>'
    s+='<path d="M340,150 l-14,-24 M340,310 l-14,24 M348,230 l24,0" stroke="#fff" stroke-width="5"/>'
    save("hookup-the-whole-promise",s)

    # 6. Where the Line Is: every man who ever lived stood on the wrong side
    s=floor(head(W,H,"#7FD8BE"))
    s+='<line x1="420" y1="120" x2="420" y2="408" stroke-dasharray="16 12" stroke="'+RED+'" stroke-width="7"/>'
    for i,(x,y,c) in enumerate([(80,250,"#FF5A5F"),(150,240,"#FFD23F"),(220,250,"#9B5DE5"),(290,240,"#FF8C42"),(115,300,"#33C3D6"),(185,300,"#6B6B6B"),(255,300,"#FF8FB1")]):
        s+=scaled(man(0,0,"flat",c),x,y,0.5)
    s+=standing(500,"happy","#2F6BFF",spread=30)+'<path d="M486,222 L450,260 M514,222 L560,190"/>'
    s+='<path d="M560,140 l22,-12 l-2,24 Z" fill="#FFD23F" stroke-width="3"/>'
    save("line-every-man-who-ever-lived",s)

    # 7. A Secret Habit: tell her once, and tell her whole
    s=floor(head(W,H,"#FFB347"))+window(470,60,150,110,"#BFE3FF")
    s+=table(180,300,320)
    s+=scaled(man(0,0,"squeeze","#2F6BFF"),150,206,0.85)+'<path d="M166,250 L230,290"/>'
    s+=scaled(woman(0,0,"#FF5A5F",HAIR,"flat"),530,206,0.85)+'<path d="M514,250 L470,290"/>'
    s+=f'<rect x="320" y="270" width="30" height="30" rx="4" fill="#fff"/><rect x="380" y="270" width="30" height="30" rx="4" fill="#fff"/>'
    save("secret-tell-her-whole",s)

    # 8. Decide, and Be Glad: the old loop
    s=floor(head(W,H,"#FF8FB1"))
    s+='<circle cx="340" cy="240" r="150" fill="#FFF6E5"/><circle cx="340" cy="240" r="130" fill="none" stroke-dasharray="20 14"/><circle cx="340" cy="240" r="12" fill="#141414"/>'
    s+='<path d="M340,240 L340,90 M340,240 L470,315 M340,240 L210,315" stroke-width="4"/><path d="M240,400 L340,250 L440,400" stroke-width="7"/>'
    s+=scaled(man(0,0,"squeeze","#FF8C42")+'<path d="M-4,152 L-30,230 M14,152 L44,224"/><path d="M-14,46 L-40,90 M14,46 L40,80"/>',340,250,0.55)+sweat(374,236)
    s+='<path d="M180,110 a180,180 0 0,1 120,-60" stroke="#fff" stroke-width="5"/><path d="M296,40 l8,12 l-14,4" stroke="#fff" stroke-width="5"/>'
    save("decide-the-old-loop",s)

    # 9. The First Weeks: a bell rang and nobody got up
    s=floor(head(W,H,"#7FD8BE"))
    s+=f'<rect x="200" y="260" width="160" height="90" rx="20" fill="#9B5DE5"/><rect x="190" y="230" width="40" height="120" rx="16" fill="#9B5DE5"/><rect x="330" y="230" width="40" height="120" rx="16" fill="#9B5DE5"/><line x1="220" y1="350" x2="220" y2="408"/><line x1="340" y1="350" x2="340" y2="408"/>'
    s+=scaled(man(0,0,"happy","#2F6BFF"),280,200,0.75)+f'<path d="M262,250 L290,270" /><rect x="282" y="250" width="56" height="38" rx="3" fill="#FFD23F" transform="rotate(-8 310 270)"/>'
    s+=f'<path d="M520,110 C520,70 580,70 580,110 L590,160 L510,160 Z" fill="{YEL}"/><circle cx="550" cy="168" r="9" fill="{YEL}"/><path d="M490,90 l-18,-10 M486,124 l-22,0 M610,90 l18,-10 M614,124 l22,0" stroke-width="5"/>'
    save("first-weeks-nobody-got-up",s)

    # 10. The Moment You Know: one plate, and he's back at the top of the stairs
    s=floor(head(W,H,"#C3A6FF"))
    for i in range(6): s+=f'<rect x="{120+i*70}" y="{340-i*44}" width="{420-i*70}" height="44" fill="#FFF6E5"/>'
    s+=monster(520,120,"bang",1.0)+plate(560,120)+'<path d="M545,112 l8,-8 M570,110 l6,-10" stroke-width="3"/>'
    s+=scaled(man(0,0,"squeeze","#FF8C42")+legs(0,152,10),140,190,0.7)
    save("revelation-back-at-the-top-of-the-stairs",s)

    # 11. Not Drinking Bleach: sugar in the glass, still bleach
    s=floor(head(W,H,"#FFD23F"))+table(140,300,400)
    s+='<path d="M290,140 L390,140 L376,300 L304,300 Z" fill="#fff" fill-opacity="0.7"/><path d="M296,200 L384,200 L376,300 L304,300 Z" fill="#E8F79A"/>'
    s+=f'<path d="M330,220 l20,40 l-40,0 Z" fill="{RED}" stroke-width="3"/><line x1="330" y1="232" x2="330" y2="246" stroke="#fff" stroke-width="3"/>'
    s+=f'<path d="M430,120 L370,190" stroke-width="6"/><ellipse cx="364" cy="196" rx="16" ry="10" fill="#C9CED6"/>'+"".join(f'<rect x="{x}" y="{y}" width="6" height="6" fill="#fff" stroke-width="1.5"/>' for x,y in [(354,214),(366,226),(352,236)])
    s+=f'<rect x="450" y="230" width="60" height="70" rx="6" fill="#fff"/><rect x="450" y="230" width="60" height="18" fill="#33C3D6"/>'
    save("bleach-sugar-in-the-glass",s)

    # 12. The Sinking Ship: tell him what the shore is like
    s=head(W,H,"#9AD0FF")+sun(600,80,30)
    s+='<path d="M0,280 L680,280 L680,412 Q680,440 652,440 L28,440 Q0,440 0,412 Z" fill="#4FB3FF" stroke="none"/>'
    s+='<path d="M430,280 Q560,250 680,250 L680,412 Q680,440 652,440 L430,440 Z" fill="#F4D58D"/><path d="M600,250 L600,170 M600,170 q-30,-10 -50,10 M600,170 q30,-10 50,10 M600,170 q-20,-30 -40,-30 M600,170 q20,-30 40,-30" stroke="#2E8B57" stroke-width="6"/>'
    s+=f'<g transform="rotate(16 180 270)"><path d="M60,260 L300,260 L270,320 L90,320 Z" fill="#9C6B3C"/><line x1="180" y1="260" x2="180" y2="140"/><path d="M184,150 L250,210 L184,220 Z" fill="#fff"/></g>'
    for x,c in [(120,"#FF5A5F"),(170,"#FFD23F"),(230,"#6BCB77")]: s+=scaled(man(0,0,"squeeze",c),x,190,0.4)
    s+=scaled(man(0,0,"happy","#2F6BFF")+legs(0,152,12),520,160,0.6)+'<path d="M528,190 L560,150 M510,190 L480,170"/>'
    s+='<path d="M0,280 q30,-12 60,0 q30,-12 60,0 q30,-12 60,0 q30,-12 60,0 q30,-12 60,0 q30,-12 60,0 q30,-12 60,0 q40,-12 60,0" stroke="#fff" stroke-width="4"/>'
    save("sinking-ship-the-shore",s)

if __name__=="__main__":
    draw(sys.argv[1])
