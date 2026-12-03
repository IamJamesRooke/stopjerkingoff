# Drawings for the walls of text in the later chapters (3 AM: the thrown voice at your ear), in the style of tools/draw_illustrations.py.
# Usage: python3 tools/draw_rebuild_5.py images/illustrations/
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

DRED="#E0463A"; CAPE="#7B3FBF"; HORN="#FFE9B0"; TUX="#2B2B33"
PAPER='<defs><filter id="p" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="4" dy="5" stdDeviation="0" flood-color="#000" flood-opacity="0.18"/></filter></defs>'
def devil_face(expr):
    o=f'<ellipse cx="0" cy="-104" rx="48" ry="42" fill="{DRED}" stroke-width="3.5"/>'
    o+=f'<path d="M-28,-138 L-24,-156 L-14,-142 Z M28,-138 L24,-156 L14,-142 Z" fill="{HORN}" stroke-width="3"/>'
    o+='<path d="M-40,-126 C-20,-150 16,-152 42,-130 M-38,-120 C-16,-142 18,-144 44,-124 M-36,-114 C-12,-134 20,-136 46,-118" stroke-width="3"/>'
    o+='<ellipse cx="-13" cy="-104" rx="13" ry="16" fill="#fff" stroke-width="3"/><ellipse cx="13" cy="-104" rx="13" ry="16" fill="#fff" stroke-width="3"/>'
    if expr=="caught":
        o+=dot(-8,-104,3.4)+dot(8,-104,3.4)+'<path d="M-26,-126 l14,-6 M26,-126 l-14,-6" stroke-width="3.5"/>'
        o+='<ellipse cx="0" cy="-74" rx="7" ry="9" fill="#141414" stroke-width="2.5"/>'+sweat(52,-130)+sweat(-56,-120)
    else:
        o+=dot(-6,-99,3.2)+dot(6,-99,3.2)
        o+=f'<path d="M-26,-104 a13,14 0 0,1 26,0 Z M0,-104 a13,14 0 0,1 26,0 Z" fill="{DRED}" stroke-width="3"/>'
        if expr=="smug": o+='<path d="M-14,-78 Q2,-70 18,-82" stroke-width="3.5"/>'
        elif expr=="talk":
            o+='<path d="M-16,-82 Q0,-86 16,-82 Q12,-64 0,-62 Q-12,-64 -16,-82 Z" fill="#141414" stroke-width="2.5"/><path d="M-7,-68 Q0,-64 7,-68" stroke="#FF8FB1" stroke-width="4"/>'
            o+='<path d="M-30,-74 l-14,-4 M-30,-64 l-16,2 M30,-74 l14,-4 M30,-64 l16,2" stroke-width="3"/>'
        elif expr=="sulk":
            o+='<path d="M-12,-70 Q0,-80 12,-70" stroke-width="3.5"/><path d="M-20,-92 q-4,8 0,12 q4,-4 0,-12 Z" fill="#4FB3FF" stroke-width="2.5"/>'
    return o
def devil(x,y,sc=1.0,expr="smug",arms="down",extra="",hat=""):
    """Feet at (x,y). Cut-paper style: big round head on a squat body, about 160 tall at sc=1."""
    o=f'<g transform="translate({x},{y}) scale({sc})" filter="url(#p)" stroke-width="3.5">'
    o+=f'<path d="M26,-24 C56,-24 60,-56 74,-50" stroke-width="4"/><path d="M68,-60 L86,-52 L72,-42 Z" fill="{DRED}" stroke-width="3"/>'
    o+='<ellipse cx="-16" cy="-5" rx="14" ry="6" fill="#141414"/><ellipse cx="16" cy="-5" rx="14" ry="6" fill="#141414"/>'
    o+=f'<path d="M-36,-8 Q-42,-46 -24,-64 L24,-64 Q42,-46 36,-8 Z" fill="{TUX}"/>'
    o+=f'<ellipse cx="0" cy="-30" rx="22" ry="25" fill="{DRED}"/>'
    o+='<path d="M-10,-64 L10,-64 L0,-50 Z" fill="#fff" stroke-width="2.5"/>'
    o+=f'<path d="M0,-60 L-22,-72 L-22,-48 Z M0,-60 L22,-72 L22,-48 Z" fill="{YEL}" stroke-width="3"/><circle cx="0" cy="-60" r="5" fill="{YEL}" stroke-width="3"/>'
    H=lambda x,y: f'<circle cx="{x}" cy="{y}" r="8" fill="{DRED}" stroke-width="3"/>'
    if arms=="down": o+='<path d="M-32,-48 L-44,-22 M32,-48 L44,-22" stroke-width="6"/>'+H(-44,-20)+H(44,-20)
    elif arms=="hips": o+='<path d="M-32,-48 L-50,-36 L-36,-26 M32,-48 L50,-36 L36,-26" stroke-width="6"/>'
    elif arms=="up": o+='<path d="M-32,-48 L-56,-84 M32,-48 L56,-84" stroke-width="6"/>'+H(-56,-86)+H(56,-86)
    elif arms=="mirror": o+='<path d="M-32,-48 L-44,-22 M32,-48 L52,-80" stroke-width="6"/>'+H(-44,-20)+'<line x1="54" y1="-84" x2="58" y2="-104" stroke-width="4"/><ellipse cx="60" cy="-122" rx="14" ry="18" fill="#BFE3FF"/>'+H(53,-82)
    elif arms=="cup": o+='<path d="M-32,-48 L-44,-22 M32,-48 L50,-66 L38,-78" stroke-width="6"/>'+H(-44,-20)+f'<path d="M30,-88 q16,2 16,14 q-4,8 -16,6" fill="{DRED}" stroke-width="3"/>'
    elif arms=="pockets": o+='<path d="M-24,-20 l-14,20 l16,-4 Z M24,-20 l14,20 l-16,-4 Z" fill="#fff" stroke-width="3"/><path d="M-32,-48 L-64,-44 M32,-48 L64,-44" stroke-width="6"/>'+H(-66,-44)+H(66,-44)
    elif arms=="file": o+=f'<g transform="rotate(-8 0 -36)"><rect x="-34" y="-56" width="68" height="44" rx="3" fill="{RED}" stroke-width="3.5"/><rect x="-34" y="-62" width="24" height="8" rx="2" fill="{RED}" stroke-width="3"/></g>'+H(-30,-30)+H(30,-36)
    o+=extra+devil_face(expr)+hat+'</g>'
    return o
def devil_side(x,y,sc=1.0):
    o=f'<g transform="translate({x},{y}) scale({sc})" filter="url(#p)" stroke-width="3.5">'
    o+=f'<path d="M-26,-24 C-56,-24 -60,-56 -74,-50" stroke-width="4"/><path d="M-68,-60 L-86,-52 L-72,-42 Z" fill="{DRED}" stroke-width="3"/>'
    o+='<ellipse cx="0" cy="-5" rx="16" ry="6" fill="#141414"/><ellipse cx="14" cy="-5" rx="14" ry="6" fill="#141414"/>'
    o+=f'<path d="M-30,-8 Q-36,-46 -20,-64 L20,-64 Q30,-46 26,-8 Z" fill="{TUX}"/><ellipse cx="22" cy="-30" rx="22" ry="25" fill="{DRED}"/>'
    o+=f'<path d="M14,-60 L4,-70 L4,-50 Z M14,-60 L24,-70 L24,-50 Z" fill="{YEL}" stroke-width="3"/>'
    o+='<path d="M0,-48 L30,-34" stroke-width="6"/>'+f'<circle cx="32" cy="-33" r="8" fill="{DRED}" stroke-width="3"/>'
    o+=f'<ellipse cx="6" cy="-104" rx="44" ry="42" fill="{DRED}" stroke-width="3.5"/>'
    o+=f'<path d="M6,-140 L12,-158 L20,-140 Z" fill="{HORN}" stroke-width="3"/>'
    o+='<path d="M-34,-122 C-14,-148 20,-148 46,-126 M-32,-116 C-10,-140 22,-140 48,-120" stroke-width="3"/>'
    o+='<ellipse cx="30" cy="-104" rx="11" ry="16" fill="#fff" stroke-width="3"/>'+dot(36,-99,3.2)+f'<path d="M19,-104 a11,14 0 0,1 22,0 Z" fill="{DRED}" stroke-width="3"/>'
    o+='<path d="M28,-78 Q38,-74 46,-82" stroke-width="3.5"/>'
    return o+'</g>'

def squiggle(x1,y1,x2,y2,n=6,amp=10,col="#141414"):
    import math
    dx,dy=(x2-x1)/n,(y2-y1)/n; L=math.hypot(dx,dy); nx,ny=-dy/L*amp,dx/L*amp
    d=f"M{x1},{y1}"
    for i in range(n):
        sgn=1 if i%2 else -1
        d+=f" Q{x1+dx*(i+0.5)+nx*sgn},{y1+dy*(i+0.5)+ny*sgn} {x1+dx*(i+1)},{y1+dy*(i+1)}"
    return f'<path d="{d}" stroke="{col}" stroke-width="5" stroke-dasharray="2 0"/>'

def clock3(x,y):
    s=9; o=f'<rect x="{x}" y="{y}" width="80" height="40" rx="7" fill="{INK}"/>'
    def sg(x,y,ch):
        a=(x,y,x+s,y); b=(x+s,y,x+s,y+s); c=(x+s,y+s,x+s,y+2*s); d=(x,y+2*s,x+s,y+2*s); e=(x,y+s,x,y+2*s); f=(x,y,x,y+s); g=(x,y+s,x+s,y+s)
        m={'3':[a,b,g,c,d],'0':[a,b,c,d,e,f]}
        return "".join(f'<line x1="{p[0]}" y1="{p[1]}" x2="{p[2]}" y2="{p[3]}" stroke="{RED}" stroke-width="3.4"/>' for p in m[ch])
    o+=sg(x+11,y+10,'3')+f'<circle cx="{x+30}" cy="{y+15}" r="2" fill="{RED}" stroke="none"/><circle cx="{x+30}" cy="{y+25}" r="2" fill="{RED}" stroke="none"/>'+sg(x+38,y+10,'0')+sg(x+56,y+10,'0')
    return o
def draw(OUT):
    W,H=680,440
    def save(name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)
    # 3 AM in bed with the phone; the devil outside the window throws his voice, and it arrives at your ear like a ghost
    s=head(W,H,"#1B2148")
    s+='<defs><clipPath id="w3"><rect x="470" y="70" width="170" height="170"/></clipPath></defs>'
    s+=f'<rect x="470" y="70" width="170" height="170" fill="#0E1638"/><g clip-path="url(#w3)">'+moon(600,100,14)+stars([(500,90),(620,160)])+'</g><rect x="470" y="70" width="170" height="170" fill="none"/><line x1="470" y1="155" x2="640" y2="155" stroke-width="3"/><line x1="460" y1="240" x2="650" y2="240" stroke-width="8"/>'
    s+=f'<rect x="490" y="290" width="110" height="60" rx="6" fill="#3D2B56"/>'+clock3(505,300)
    s+='<rect x="50" y="300" width="400" height="60" rx="12" fill="#FFF6E5"/><line x1="70" y1="360" x2="70" y2="408"/><line x1="430" y1="360" x2="430" y2="408"/>'
    s+='<rect x="60" y="262" width="110" height="44" rx="16" fill="#fff"/>'
    s+='<path d="M150,300 L150,288 Q300,250 440,290 L440,330 L150,330 Z" fill="#5C7AEA"/>'
    s+='<path d="M286,250 L150,290 L140,248 Z" fill="#FFF3B0" fill-opacity="0.4" stroke="none"/>'
    s+='<circle cx="130" cy="262" r="30" fill="#E8F0FF"/>'+dot(140,256)+dot(150,262)+'<path d="M136,280 L150,276" stroke-width="4"/>'
    s+=f'<path d="M190,292 L272,266"/><g transform="translate(86,30) rotate(-20 200 222)"><rect x="186" y="200" width="30" height="46" rx="6" fill="{INK}"/><rect x="190" y="206" width="22" height="34" rx="2" fill="#fff" stroke="none"/><path d="M192,212 L198,218 L202,214 L210,236" stroke="{RED}" stroke-width="3"/></g>'
    s+='<defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0.6" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="gm"><rect x="0" y="60" width="680" height="196" fill="url(#fade)"/></mask></defs>'
    s+='<g opacity="0.65" mask="url(#gm)"><g transform="translate(430,0) scale(-1,1)">'+devil(252,252,0.95,"talk","cup")+'</g></g>'
    s+='<path d="M160,250 q-10,10 4,18 M184,254 q-10,10 4,16 M206,250 q8,8 -2,16" stroke="#BFE3FF" stroke-width="3" opacity="0.6"/>'
    def sb(x,y,w,txt,tx,ty):
        o=f'<path d="M{x+20},{y+40} L{tx},{ty} L{x+44},{y+40} Z" fill="#fff" stroke-width="3"/><rect x="{x}" y="{y}" width="{w}" height="44" rx="20" fill="#fff" stroke-width="3"/><path d="M{x+21},{y+40} L{x+43},{y+40}" stroke="#fff" stroke-width="5"/>'
        return o+f'<text x="{x+w/2}" y="{y+29}" text-anchor="middle" font-family="Comic Sans MS, Chalkboard SE, Arial Rounded MT Bold, Arial, sans-serif" font-weight="700" font-size="21" fill="#141414" stroke="none">{txt}</text>'
    s+=sb(270,40,170,"I earned this.",215,180)
    s+=sb(300,104,150,"Just tonight.",218,186)
    s+=sb(250,166,250,"Rough day. I deserve it.",220,192)
    save("bed-3am-voice-at-your-ear",s)
if __name__=="__main__":
    draw(sys.argv[1])
