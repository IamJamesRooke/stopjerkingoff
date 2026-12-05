# Drawings for the walls of text in the later chapters (rebuild, set 1), in the style of tools/draw_illustrations.py.
# Usage: python3 tools/draw_rebuild_1.py images/illustrations/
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

    # 1. I Could Stop Any Time: skip a show for a month, and he shrugs
    s=floor(head(W,H,"#FFB347"))
    s+=table(380,300,240,"#9C6B3C")+'<rect x="400" y="170" width="200" height="130" rx="10" fill="#141414"/><rect x="414" y="184" width="172" height="102" rx="4" fill="#BFE3FF"/>'
    s+='<circle cx="470" cy="226" r="16" fill="#FFD23F" stroke-width="3"/><path d="M430,286 L470,240 L510,270 L540,246 L586,286 Z" fill="#6BCB77" stroke-width="3"/>'
    s+=standing(220,"happy","#2F6BFF")+'<path d="M206,222 L170,214 L160,194 M234,222 L270,214 L280,194"/>'
    save("stop-any-time-the-shrug",s)

    # 2. The time he never picks: a calendar with no date circled
    s=floor(head(W,H,"#9AD0FF"))
    s+='<rect x="320" y="60" width="300" height="250" rx="10" fill="#fff"/><rect x="320" y="60" width="300" height="50" rx="10" fill="'+RED+'"/>'
    for r in range(4):
        for c in range(7): s+=f'<rect x="{336+c*40}" y="{126+r*44}" width="28" height="30" fill="#FFF6E5" stroke-width="2.5"/>'
    for i,(x,y,rot) in enumerate([(560,330,-12),(600,350,8),(520,360,18)]):
        s+=f'<g transform="rotate({rot} {x} {y})"><rect x="{x-24}" y="{y-20}" width="48" height="40" rx="3" fill="#fff"/><rect x="{x-24}" y="{y-20}" width="48" height="10" fill="{RED}"/></g>'
    s+=standing(180,"flat","#FF8C42")+'<path d="M194,222 L250,200 L280,190"/><path d="M276,196 L300,176" stroke="'+RED+'" stroke-width="8"/><path d="M166,222 L150,290"/>'
    save("stop-any-time-no-date-circled",s)

    # 3. The man proud of two weeks without toast (2026-12-05 redraw: a trophy and a crossed-off calendar, so it no longer looks like the shrug)
    s=floor(head(W,H,"#9AD0FF"))
    s+='<rect x="400" y="50" width="220" height="190" rx="10" fill="#fff"/><rect x="400" y="50" width="220" height="40" rx="10" fill="'+RED+'"/>'
    for i in range(21):
        r,c=divmod(i,7); x=414+c*29; y=102+r*42
        s+=f'<rect x="{x}" y="{y}" width="22" height="30" fill="#FFF6E5" stroke-width="2.5"/>'
        if i<14: s+=f'<path d="M{x+3},{y+4} L{x+19},{y+26} M{x+19},{y+4} L{x+3},{y+26}" stroke="{RED}" stroke-width="4"/>'
    s+=table(400,330,220,"#9C6B3C")+'<rect x="450" y="270" width="110" height="60" rx="16" fill="#C9CED6"/><rect x="474" y="262" width="20" height="12" rx="3" fill="#E2A24E"/><rect x="516" y="262" width="20" height="12" rx="3" fill="#E2A24E"/>'
    s+=standing(200,"happy","#5C7AEA")+'<path d="M186,222 L160,280"/><path d="M214,222 L262,170 L270,140"/>'
    s+='<path d="M246,96 L294,96 Q294,140 270,146 Q246,140 246,96 Z" fill="#FFD23F"/><path d="M246,104 q-18,6 0,24 M294,104 q18,6 0,24" stroke-width="4"/><line x1="270" y1="146" x2="270" y2="158"/><rect x="254" y="156" width="32" height="10" rx="3" fill="#9C6B3C"/>'
    s+="".join(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#FFD23F" stroke-width="5"/>' for x1,y1,x2,y2 in [(232,90,220,78),(308,90,320,78),(270,80,270,64)])
    save("stop-any-time-two-weeks-without-toast",s)

    # 4. A happy man downstairs, and the pest fed behind a locked door
    s=floor(head(W,H,"#7FD8BE"))
    s+='<path d="M40,410 L40,160 L340,40 L640,160 L640,410 Z" fill="#FFF6E5"/><line x1="40" y1="250" x2="640" y2="250"/>'
    s+='<rect x="420" y="130" width="70" height="120" fill="#9C6B3C"/><circle cx="478" cy="194" r="6" fill="#FFD23F"/><rect x="456" y="180" width="18" height="22" rx="3" fill="#C9CED6" stroke-width="3"/><path d="M460,180 q5,-12 10,0" stroke-width="3"/>'
    s+="".join(f'<path d="M{x},126 c-7,-9 7,-15 0,-24 c-7,-9 7,-15 0,-24" stroke="{STINK}" stroke-width="4"/>' for x in (436,455,474))
    s+=plate(540,244)+'<circle cx="530" cy="238" r="3" fill="#E2A24E" stroke="none"/><circle cx="548" cy="240" r="3" fill="#E2A24E" stroke="none"/>'
    s+=table(120,350,260)+plate(190,346,"#E2A24E")+plate(320,346,"#E2A24E")
    s+=scaled(man(0,0,"happy","#2F6BFF"),160,280,0.55)+scaled(woman(0,0,"#FF5A5F",HAIR,"happy"),350,280,0.55)
    save("stop-any-time-the-locked-door",s)

    # 5. The Moving Line: last year's dinner shoved off the plate
    s=floor(head(W,H,"#C3A6FF"))
    s+=table(160,300,360)
    s+=monster(330,296,"bang",1.0)
    s+=f'<g transform="rotate(30 470 330)">{plate(470,330,"#E2A24E")}</g><path d="M500,360 l14,12 M520,350 l18,4" stroke-width="4"/>'
    s+='<path d="M230,220 l-20,-14 M226,250 l-24,0 M430,220 l20,-14 M434,250 l24,0" stroke="#fff" stroke-width="5"/>'
    save("moving-line-shoves-the-plate",s)

    # 6. The Moving Line: a real pleasure holds still
    s=head(W,H,"#FFE8A3")+sun(140,130,36)
    s+='<path d="M0,290 L680,290 L680,412 Q680,440 652,440 L28,440 Q0,440 0,412 Z" fill="#4FB3FF" stroke="none"/><line x1="0" y1="290" x2="680" y2="290"/>'
    s+='<path d="M80,330 q20,-8 40,0 M220,370 q20,-8 40,0 M120,400 q20,-8 40,0" stroke="#fff" stroke-width="4"/>'
    s+='<path d="M360,290 L680,290 L680,330 L360,330 Z" fill="#9C6B3C"/><line x1="400" y1="330" x2="400" y2="420"/><line x1="620" y1="330" x2="620" y2="420"/>'
    s+=man(520,150,"happy","#6BCB77")+'<path d="M512,302 L470,300 L470,340 M528,302 L490,304 L494,342"/>'
    s+='<path d="M506,196 L470,230 L300,110"/><path d="M300,110 L280,330" stroke-width="2"/><circle cx="280" cy="334" r="6" fill="'+RED+'" stroke-width="3"/>'
    s+='<path d="M480,120 C470,110 470,96 480,96 L520,96 C530,96 530,110 520,120 Z" fill="#E2A24E"/><rect x="474" y="116" width="52" height="8" rx="3" fill="#E2A24E"/>'
    save("moving-line-same-quiet-water",s)

if __name__=="__main__":
    draw(sys.argv[1])
