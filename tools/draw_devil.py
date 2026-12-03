# Drawings for the walls of text in the later chapters (the devil: a cheap act, drawn to be mocked), in the style of tools/draw_illustrations.py.
# Usage: python3 tools/draw_devil.py images/illustrations/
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

def draw(OUT):
    def save(name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)

    # Character sheet: front, side, and four faces of the act
    W,H=1360,700
    s=head(W,H,"#FFF3B0")
    s+='<line x1="40" y1="600" x2="820" y2="600"/>'
    s+=devil(240,600,2.6,"smug","hips")+devil_side(680,600,2.6)
    for i,(e,a,bg) in enumerate([("talk","up","#9AD0FF"),("caught","down","#FF8FB1"),("sulk","down","#C3A6FF"),("smug","mirror","#7FD8BE")]):
        cx=960+(i%2)*230; cy=40+(i//2)*320
        s+=f'<rect x="{cx-100}" y="{cy}" width="210" height="300" rx="22" fill="{bg}"/>'
        s+=devil(cx+5,cy+280,1.45,e,a)
    save("devil-character-sheet",s)

    # The File on You: the devil as a clerk buried in files
    W,H=680,440
    s=floor(head(W,H,"#FFF6E5"))
    import random
    random.seed(7)
    for (x0,n) in [(30,11),(110,13),(500,12),(580,9)]:
        for k in range(n):
            y=404-k*24; dx=random.randint(-6,6)
            s+=f'<rect x="{x0+dx}" y="{y-20}" width="76" height="22" rx="3" fill="#F2C14E" stroke-width="4"/>'
    s+=devil(340,372,1.4,"caught","up")
    s+=table(200,300,280,"#9C6B3C")
    s+=f'<rect x="230" y="270" width="70" height="30" rx="3" fill="#F2C14E" stroke-width="4"/><rect x="236" y="250" width="70" height="22" rx="3" fill="#F2C14E" stroke-width="4"/><rect x="380" y="276" width="70" height="24" rx="3" fill="{RED}" stroke-width="4"/>'
    for (x,y,r) in [(170,120,-20),(520,100,24),(440,60,-8)]: s+=f'<rect x="{x}" y="{y}" width="56" height="18" rx="3" fill="#F2C14E" stroke-width="4" transform="rotate({r} {x+28} {y+9})"/>'
    save("data-scientists-devil-clerk",s)

def draw_spots(OUT):
    def save(name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)
    W,H=680,440

    # 1. The map: the pet bangs, the devil talks, you carry the plate
    s=floor(head(W,H,"#9AD0FF"))+sun(80,70,26)
    s+='<path d="M260,410 L260,130 L450,50 L640,130 L640,410 Z" fill="#FFF6E5"/><line x1="260" y1="250" x2="640" y2="250"/>'
    s+='<line x1="520" y1="130" x2="520" y2="250"/><rect x="510" y="180" width="20" height="70" fill="#9C6B3C" stroke-width="3"/>'
    s+='<rect x="250" y="160" width="20" height="60" fill="#BFE3FF"/>'
    st=""
    for k in range(8): st+=f'<rect x="{300+k*22}" y="{390-k*20}" width="{(8-k)*22+30}" height="20" fill="#E8D6B0" stroke-width="3"/>'
    s+=st
    s+=monster(585,248,"bang",0.75)
    s+=scaled(man(0,0,"blank","#FF8C42")+legs(0,152,10),390,322-238*0.55,0.55)+plate(418,276,"#E2A24E")+'<path d="M396,262 L410,274"/>'
    s+=devil(130,410,1.1,"talk","cup")
    s+=squiggle(176,328,246,196,5,9)
    save("map-pet-devil-plate",s)

    # 2. The devil walks his pet, and turns out his empty pockets
    s=floor(head(W,H,"#FFB347"))
    s+=devil(240,410,1.45,"sulk","pockets")
    s+=f'<path d="M336,346 C380,400 420,330 470,350" stroke="{RED}" stroke-width="4"/>'
    s+=monster(500,404,"tantrum",0.85)+f'<circle cx="474" cy="352" r="8" fill="none" stroke="{RED}" stroke-width="5"/>'
    s+=f'<ellipse cx="610" cy="398" rx="36" ry="12" fill="#5C7AEA"/><path d="M574,398 L580,380 L640,380 L646,398" fill="#5C7AEA"/>'
    s+=f'<path d="M268,370 q10,-14 20,0 q10,-14 20,0" stroke-width="3"/><ellipse cx="298" cy="360" rx="8" ry="5" fill="#B0B0B0" stroke-width="3"/>'
    save("devil-walks-his-pet",s)

    # 3. The File on You: reading the file under your window
    s=floor(head(W,H,"#7FD8BE"))
    s+='<path d="M430,410 L430,110 L680,110 L680,410 Z" fill="#FFF6E5" stroke="none"/><line x1="430" y1="110" x2="430" y2="410"/><line x1="430" y1="110" x2="680" y2="110"/>'
    s+=window(500,150,110,90,"#FFD23F")
    s+=devil(230,410,1.45,"talk","file")
    s+=squiggle(290,304,496,200,7,10)
    save("file-reads-under-your-window",s)

    # 4. Caught in the beam with his lips moving
    s=floor(head(W,H,"#1F2A5A"),"#fff")+moon(600,70,20)+stars([(80,60),(200,40),(520,50),(640,130)])
    s+=scaled(man(0,0,"happy","#2F6BFF")+legs(0,152,10),110,180,0.8)+'<path d="M122,232 L180,240"/><rect x="176" y="230" width="40" height="18" rx="4" fill="#B0B0B0"/>'
    s+='<path d="M216,232 L620,140 L620,420 L216,248 Z" fill="#FFF3B0" fill-opacity="0.75" stroke="none"/>'
    s+=devil(470,404,1.6,"caught","up")
    save("devil-caught-in-the-beam",s)

    # 5. Wiggle your fingers: the pet pounds, the devil talks, neither has a hand
    s=floor(head(W,H,"#FF8FB1"))
    s+='<defs><clipPath id="win"><rect x="470" y="70" width="170" height="170"/></clipPath></defs>'
    s+=f'<rect x="470" y="70" width="170" height="170" fill="#9AD0FF"/><g clip-path="url(#win)">{devil(555,330,1.25,"talk","down")}</g><rect x="470" y="70" width="170" height="170" fill="none"/><line x1="460" y1="240" x2="650" y2="240" stroke-width="8"/>'
    s+=standing(200,"happy","#6BCB77")+'<path d="M186,222 L170,290 M214,222 L250,170"/>'
    s+=''.join(f'<line x1="250" y1="170" x2="{250+dx}" y2="{148+dy}" stroke-width="5"/>' for dx,dy in [(-14,4),(-6,-6),(4,-8),(14,-4),(20,8)])
    s+='<path d="M230,140 l-10,-10 M272,138 l10,-10 M282,160 l14,0" stroke="#fff" stroke-width="4"/>'
    s+=monster(420,404,"bang",0.75)
    save("wiggle-pet-and-devil",s)

    # 6. If You Slip: the same cheap act in new costumes
    s=floor(head(W,H,"#C3A6FF"))
    s+=devil(340,350,1.45,"smug","hips",hat='<g transform="translate(0,16)"><path d="M-40,-164 Q0,-180 40,-164 L30,-168 L24,-190 L-24,-190 L-30,-168 Z" fill="#6B8E23"/><path d="M-50,-162 Q0,-152 50,-162" stroke-width="5"/></g>')
    s+='<path d="M200,260 L290,250 L290,410 L200,410 Z M290,250 L390,260 L390,410 L290,410 Z M390,260 L480,250 L480,410 L390,410 Z" fill="#FFF6E5"/>'
    s+='<rect x="210" y="200" width="44" height="60" fill="#141414"/><rect x="196" y="252" width="72" height="12" rx="4" fill="#141414"/><rect x="210" y="236" width="44" height="8" fill="#6B6B6B" stroke="none"/>'
    s+='<path d="M440,250 C450,280 470,300 500,330 L520,320 C496,296 476,270 470,246 Z" fill="#141414"/>'
    s+='<line x1="560" y1="200" x2="560" y2="410"/><line x1="530" y1="410" x2="590" y2="410"/><path d="M560,200 l24,0"/>'
    s+=f'<path d="M570,206 L600,206 L604,300 L566,300 Z" fill="#FF5A5F"/><circle cx="586" cy="230" r="10" fill="{YEL}"/>'
    save("slip-devil-changes-costume",s)


def draw_intro(OUT):
    def save(name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)
    W,H=680,440
    # Introduction: two in the morning. The pet bangs upstairs, the devil talks from the yard, the man in bed hears it in his own voice.
    s=floor(head(W,H,"#1F2A5A"),"#fff")+moon(80,64,20)+stars([(170,40),(240,90),(130,150),(330,46)])
    s+='<path d="M380,410 L380,150 L530,60 L680,150 L680,410 Z" fill="#FFF6E5"/><line x1="380" y1="270" x2="680" y2="270"/>'
    s+='<defs><clipPath id="up"><rect x="560" y="160" width="90" height="90"/></clipPath><clipPath id="dn"><rect x="410" y="300" width="130" height="90"/></clipPath></defs>'
    s+='<rect x="560" y="160" width="90" height="90" fill="#FFD23F"/><g clip-path="url(#up)">'+monster(605,252,"bang",0.7,stink=False)+'</g><rect x="560" y="160" width="90" height="90" fill="none"/>'
    s+='<path d="M570,150 l-10,-12 M605,146 l0,-16 M640,150 l10,-12" stroke-width="4"/>'
    s+='<rect x="410" y="300" width="130" height="90" fill="#BFE3FF"/><g clip-path="url(#dn)">'
    s+='<rect x="420" y="352" width="120" height="40" rx="8" fill="#5C7AEA"/><circle cx="452" cy="346" r="18" fill="#fff"/>'+dot(446,344,2.6)+dot(456,344,2.6)+'<line x1="446" y1="354" x2="458" y2="354" stroke-width="3"/>'
    s+='</g><rect x="410" y="300" width="130" height="90" fill="none"/>'
    s+=devil(170,410,1.35,"talk","cup")
    s+=squiggle(222,300,404,330,6,9,"#FFD23F")
    save("intro-voice-under-the-window",s)

def draw_3am(OUT):
    def save(name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)
    W,H=680,440
    # Three in the morning: a man in bed on his phone, the devil hovering like a ghost, whispering in his ear (In Bed with the Phone)
    s=floor(head(W,H,"#1F2A5A"),"#fff")
    s+=window(540,40,100,90)+moon(590,82,16)
    # bedside clock 3:00
    s+='<rect x="40" y="300" width="90" height="108" fill="#9C6B3C"/><rect x="50" y="262" width="72" height="38" rx="7" fill="#141414"/>'
    s+='<text x="86" y="290" font-family="Arial, Helvetica, sans-serif" font-weight="700" font-size="24" fill="#FF3B30" stroke="none" text-anchor="middle">3:00</text>'
    # bed with man lying down, phone glow on his face
    s+=bed(150,300,480,"#5C7AEA")
    s+='<rect x="150" y="300" width="480" height="70" rx="10" fill="#FFF6E5"/>'
    s+='<rect x="166" y="272" width="110" height="46" rx="16" fill="#fff"/>'
    s+='<circle cx="226" cy="268" r="34" fill="#fff"/>'+dot(220,262)+dot(236,262)+'<line x1="220" y1="282" x2="234" y2="282" stroke-width="3.5"/>'
    s+='<path d="M250,300 C320,262 520,262 620,290 L620,330 L250,330 Z" fill="#5C7AEA"/>'
    s+='<path d="M262,300 L300,236" stroke-width="7"/>'+phone(290,196,30,50,-10)
    s+='<path d="M296,240 L246,262 L262,282 Z" fill="#BFE3FF" opacity="0.35" stroke="none"/>'
    # the devil as a ghost, hovering by his ear
    s+='<g opacity="0.62">'
    s+='<path d="M140,196 C120,220 150,236 172,256 C176,236 196,232 214,240 C200,222 214,206 200,196 Z" fill="#E8E2FF" stroke-width="3"/>'
    s+=devil(168,208,0.95,"talk","cup")
    s+='</g>'
    s+=squiggle(210,140,200,250,4,7,"#C3A6FF")
    s+='<text x="246" y="80" font-family="Arial, Helvetica, sans-serif" font-style="italic" font-size="22" fill="#E8E2FF" stroke="none">"I earned this. Just tonight."</text>'
    save("bed-devil-whispers",s)

if __name__=="__main__":
    draw(sys.argv[1]); draw_spots(sys.argv[1]); draw_intro(sys.argv[1]); draw_3am(sys.argv[1])
