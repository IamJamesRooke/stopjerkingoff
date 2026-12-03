# Drawings for the walls of text in the later chapters (the devil v3: a weak loser whose act casts a big shadow), in the style of tools/draw_illustrations.py.
# Usage: python3 tools/draw_devil_v3.py images/illustrations/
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
GREY="#B8BCC6"; SHAD="#2A1F3D"
def big_act(x,y,sc=1.0,col=SHAD):
    """The act: a huge, top-heavy, muscled silhouette. Feet at (x,y), about 262 tall at sc=1. Flat, no face."""
    o=f'<g transform="translate({x},{y}) scale({sc})" fill="{col}" stroke="none">'
    o+='<path d="M24,-64 C70,-60 84,-110 104,-100" stroke="'+col+'" stroke-width="6" fill="none"/><path d="M98,-112 L120,-102 L102,-88 Z"/>'
    o+='<path d="M-32,-66 L-30,0 L-4,0 L-6,-66 Z M32,-66 L30,0 L4,0 L6,-66 Z"/>'
    o+='<path d="M-38,-74 L-78,-150 Q-82,-180 -46,-184 L46,-184 Q82,-180 78,-150 L38,-74 Z"/>'
    for s in (-1,1): o+=f'<path d="M{64*s},-166 L{104*s},-200 L{96*s},-250" stroke="{col}" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="{96*s}" cy="-252" r="18"/>'
    o+='<path d="M-30,-196 Q-32,-232 0,-234 Q32,-232 30,-196 L28,-176 Q20,-162 0,-162 Q-20,-162 -28,-176 Z"/>'
    o+='<path d="M-22,-218 Q-34,-244 -48,-262 Q-22,-250 -8,-226 Z M22,-218 Q34,-244 48,-262 Q22,-250 8,-226 Z"/>'
    return o+'</g>'
def soy_face(expr):
    o=f'<path d="M-14,-150 L-20,-166 L-6,-156 Z M14,-150 L20,-166 L6,-156 Z" fill="{HORN}" stroke-width="3"/>'
    o+=f'<path d="M-30,-118 Q-34,-160 0,-162 Q34,-160 30,-118 Q30,-82 0,-80 Q-30,-82 -30,-118 Z" fill="{DRED}" stroke-width="3.5"/>'
    o+='<path d="M-16,-152 q4,-6 8,0 M2,-154 q4,-6 8,0" stroke-width="2"/>'
    if expr=="sulk": o+='<path d="M-24,-134 L-6,-130 M24,-134 L6,-130" stroke-width="3"/>'
    else: o+='<path d="M-24,-138 Q-16,-146 -6,-138 M24,-138 Q16,-146 6,-138" stroke-width="3"/>'
    o+='<circle cx="-13" cy="-124" r="10" fill="#fff" fill-opacity="0.85" stroke-width="3"/><circle cx="13" cy="-124" r="10" fill="#fff" fill-opacity="0.85" stroke-width="3"/><line x1="-3" y1="-124" x2="3" y2="-124" stroke-width="3"/>'
    if expr=="caught": o+=dot(-13,-124,2.4)+dot(13,-124,2.4)+sweat(34,-140)+sweat(-38,-128)
    elif expr=="sulk": o+=dot(-12,-121,3)+dot(12,-121,3)+'<path d="M-24,-112 q-4,8 0,12 q4,-4 0,-12 Z" fill="#4FB3FF" stroke-width="2.5"/>'
    else: o+=dot(-10,-123,3)+dot(10,-123,3)
    if expr in ("gape","talk"): o+='<path d="M-14,-108 Q0,-114 14,-108 Q16,-86 0,-84 Q-16,-86 -14,-108 Z" fill="#141414" stroke-width="2.5"/><path d="M-8,-90 Q0,-96 8,-90" stroke="#FF8FB1" stroke-width="5"/><path d="M-10,-106 L10,-106" stroke="#fff" stroke-width="3"/>'
    elif expr=="caught": o+='<ellipse cx="0" cy="-98" rx="6" ry="8" fill="#141414" stroke-width="2.5"/>'
    elif expr=="sulk": o+='<path d="M-10,-94 Q0,-102 10,-94" stroke-width="3"/>'
    elif expr=="smug": o+='<path d="M-12,-100 Q2,-94 14,-104" stroke-width="3"/>'
    o+="".join(f'<circle cx="{bx}" cy="{by}" r="1.8" fill="#141414" stroke="none"/>' for bx,by in [(-22,-96),(-18,-88),(-12,-84),(14,-84),(20,-90),(24,-98),(-6,-81),(6,-81),(-26,-104)])
    return o
DUST="#F58A1F"
def crumbs():
    pts=[(-56,-2),(-46,4),(-38,-1),(42,2),(52,-3),(60,3),(-62,5),(30,6),(-28,7)]
    return "".join(f'<path d="M{x-3},{y} L{x+2},{y-3} L{x+4},{y+2} Z" fill="{DUST}" stroke-width="1.5"/>' for x,y in pts)
def soy(x,y,sc=1.0,expr="gape",arms="down",extra="",hat="",crumb=False):
    """The real devil: a soft flabby slob, too-small tee riding up over his gut, stubby legs, glasses, patchy beard. Feet at (x,y), about 166 tall at sc=1."""
    o=f'<g transform="translate({x},{y}) scale({sc})" filter="url(#p)" stroke-width="3.5">'
    if crumb: o+=crumbs()
    o+=f'<path d="M34,-22 C58,-18 62,-44 76,-40" stroke-width="3"/><path d="M72,-50 L86,-42 L74,-34 Z" fill="{DRED}" stroke-width="2.5"/>'
    PANTS="#3B3F55"
    o+=f'<path d="M-32,-22 L-32,-6 L-6,-6 L-6,-22 Z M32,-22 L32,-6 L6,-6 L6,-22 Z" fill="{PANTS}" stroke-width="3"/>'
    o+='<ellipse cx="-20" cy="-4" rx="15" ry="5" fill="#141414"/><ellipse cx="20" cy="-4" rx="15" ry="5" fill="#141414"/>'
    o+=f'<path d="M-38,-30 L-36,-16 L36,-16 L38,-30 Z" fill="{PANTS}" stroke-width="3"/>'
    o+=f'<path d="M-40,-56 Q-60,-32 -38,-22 Q0,-12 38,-22 Q60,-32 40,-56 Z" fill="{DRED}"/>'
    o+='<path d="M-3,-26 q3,4 6,0" stroke-width="2.5"/><path d="M-30,-26 Q0,-18 30,-26" stroke-width="2" stroke-opacity="0.5"/>'
    o+=f'<path d="M-12,-80 Q-36,-80 -42,-62 Q-46,-52 -44,-46 Q0,-38 44,-46 Q46,-52 42,-62 Q36,-80 12,-80 Z" fill="{GREY}"/>'
    def a(pts):
        d="M"+" L".join(f"{p[0]},{p[1]}" for p in pts)
        return f'<path d="{d}" stroke="#141414" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" stroke="{DRED}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="{pts[-1][0]}" cy="{pts[-1][1]}" r="6.5" fill="{DUST}" stroke-width="2.5"/>'
    o+=f'<path d="M-30,-60 q6,-4 10,2 q-2,6 -8,4 Z M18,-66 q8,-2 10,4 q-4,5 -10,2 Z M-6,-52 q5,-2 7,2 q-3,3 -7,1 Z" fill="{DUST}" stroke="none"/><path d="M24,-52 l10,-6 M27,-49 l10,-6 M30,-46 l9,-5" stroke="{DUST}" stroke-width="3"/>'
    L,R=(-36,-70),(36,-70)
    if arms=="down": o+=a([L,(-52,-52),(-54,-36)])+a([R,(52,-52),(54,-36)])
    elif arms=="up": o+=a([L,(-52,-92),(-52,-116)])+a([R,(52,-92),(52,-116)])
    elif arms=="cup": o+=a([L,(-52,-52),(-54,-36)])+a([R,(50,-90),(36,-100)])
    elif arms=="point": o+=a([L,(-52,-52),(-54,-36)])+a([R,(58,-80),(76,-88)])
    o+=extra+soy_face(expr)+hat+'</g>'
    return o
def lamp(x,y): return f'<line x1="{x}" y1="{y}" x2="{x}" y2="410" stroke-width="5"/><path d="M{x-22},{y} L{x+22},{y} L{x+12},{y-26} L{x-12},{y-26} Z" fill="{YEL}"/><line x1="{x-24}" y1="410" x2="{x+24}" y2="410" stroke-width="6"/>'

def draw_sheet(OUT):
    def save(name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)
    W,H=1360,700
    s=head(W,H,"#FFF3B0")
    # the act: a little loser in front of a lamp, a giant muscled shadow on the wall behind him
    s+='<rect x="30" y="30" width="620" height="640" rx="24" fill="#C3A6FF"/><line x1="30" y1="600" x2="650" y2="600"/>'
    s+=big_act(360,600,2.1,"#4B3A6B")
    s+=lamp(560,470).replace('y2="410"','y2="600"').replace('y1="410" x2="584" y2="410"','y1="600" x2="584" y2="600"')
    s+=soy(380,600,1.25,"smug","up")
    # the real him
    s+=soy(775,620,1.75,"gape","down",crumb=True)+soy(1020,620,1.75,"smug","down",crumb=True).replace('cx="-13" cy="-124"','cx="-5" cy="-124"').replace('cx="13" cy="-124"','cx="19" cy="-124"')
    for i,(e,a,bg) in enumerate([("talk","cup","#9AD0FF"),("caught","up","#FF8FB1"),("sulk","down","#7FD8BE")]):
        cx=1230; cy=40+i*215
        s+=f'<rect x="{cx-95}" y="{cy}" width="200" height="200" rx="20" fill="{bg}"/>'
        s+=f'<clipPath id="ep{i}"><rect x="{cx-95}" y="{cy}" width="200" height="200" rx="20"/></clipPath>'
        s+=f'<g clip-path="url(#ep{i})">'+soy(cx+5,cy+250,1.3,e,a)+'</g>'
        s+=f'<rect x="{cx-95}" y="{cy}" width="200" height="200" rx="20" fill="none"/>'
    save("devil-character-sheet",s)
if __name__=="__main__":
    draw_sheet(sys.argv[1])
