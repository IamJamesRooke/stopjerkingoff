# The devil, final design: a flabby snack-dusted slob whose act casts a big muscled shadow. His words drift in at the window as speech bubbles; he stays outside.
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
def soy(x,y,sc=1.0,expr="gape",arms="down",extra="",hat="",crumb=False,tail=True):
    """The real devil: a soft flabby slob, too-small tee riding up over his gut, stubby legs, glasses, patchy beard. Feet at (x,y), about 166 tall at sc=1."""
    o=f'<g transform="translate({x},{y}) scale({sc})" filter="url(#p)" stroke-width="3.5">'
    if crumb: o+=crumbs()
    if tail: o+=f'<path d="M34,-22 C58,-18 62,-44 76,-40" stroke-width="3"/><path d="M72,-50 L86,-42 L74,-34 Z" fill="{DRED}" stroke-width="2.5"/>'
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
    elif arms=="thumb":
        o+=f'<path d="M-24,-48 L24,-48 L20,-18 L-20,-18 Z" fill="{DUST}" stroke-width="3"/><path d="M-12,-40 L12,-40" stroke="#fff" stroke-width="3"/>'
        o+=a([L,(-50,-60),(-22,-92)])+f'<path d="M-30,-102 L-16,-98 L-24,-88 Z" fill="{DUST}" stroke-width="2"/>'
        o+=a([R,(62,-84),(68,-104)])+f'<circle cx="68" cy="-106" r="9" fill="{DUST}" stroke-width="2.5"/><path d="M66,-112 L64,-132" stroke="#141414" stroke-width="12" stroke-linecap="round"/><path d="M66,-112 L64,-132" stroke="{DUST}" stroke-width="6" stroke-linecap="round"/>'
    elif arms=="hips": o+=a([L,(-62,-58),(-46,-42)])+a([R,(62,-58),(46,-42)])
    elif arms=="pockets": o+=f'<path d="M-40,-28 L-50,-14 L-36,-12 Z M40,-28 L50,-14 L36,-12 Z" fill="#fff" stroke-width="3"/>'+a([L,(-54,-60),(-62,-44)])+a([R,(54,-60),(62,-44)])
    elif arms=="file": o+=f'<rect x="-34" y="-82" width="68" height="46" rx="3" fill="#F2C14E" stroke-width="3.5"/><path d="M-24,-70 L20,-70 M-24,-60 L24,-60 M-24,-50 L10,-50" stroke-width="2.5"/>'+a([L,(-50,-56),(-34,-58)])+a([R,(50,-56),(34,-58)])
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
def clock3(x,y):
    s=9; o=f'<rect x="{x}" y="{y}" width="80" height="40" rx="7" fill="{INK}"/>'
    def sg(x,y,ch):
        a=(x,y,x+s,y); b=(x+s,y,x+s,y+s); c=(x+s,y+s,x+s,y+2*s); d=(x,y+2*s,x+s,y+2*s); e=(x,y+s,x,y+2*s); f=(x,y,x,y+s); g=(x,y+s,x+s,y+s)
        m={'3':[a,b,g,c,d],'0':[a,b,c,d,e,f]}
        return "".join(f'<line x1="{p[0]}" y1="{p[1]}" x2="{p[2]}" y2="{p[3]}" stroke="{RED}" stroke-width="3.4"/>' for p in m[ch])
    o+=sg(x+11,y+10,'3')+f'<circle cx="{x+30}" cy="{y+15}" r="2" fill="{RED}" stroke="none"/><circle cx="{x+30}" cy="{y+25}" r="2" fill="{RED}" stroke="none"/>'+sg(x+38,y+10,'0')+sg(x+56,y+10,'0')
    return o
def speech(x,y,txt,tx,ty,fs=19):
    """A speech bubble with its tail pointing back at the speaker (tx,ty); (x,y) is the bubble's top left. A newline in txt makes two lines."""
    lines=txt.split("\n")
    if len(lines)>1:
        w=int(max(len(l) for l in lines)*fs*0.56+34); h=len(lines)*(fs+6)+22; cx=x+w/2
        o=f'<path d="M{cx-12},{y+h-4} L{tx},{ty} L{cx+12},{y+h-4} Z" fill="#fff" stroke-width="3"/>' if tx is not None else ''
        o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#fff" stroke-width="3"/>'
        if tx is not None: o+=f'<path d="M{cx-11},{y+h-1.5} L{cx+11},{y+h-1.5}" stroke="#fff" stroke-width="5"/>'
        for i,l in enumerate(lines): o+=f'<text x="{cx}" y="{y+11+fs+i*(fs+6)}" text-anchor="middle" font-family="Comic Sans MS, Chalkboard SE, Arial Rounded MT Bold, Arial, sans-serif" font-weight="700" font-size="{fs}" fill="#141414" stroke="none">{l}</text>'
        return o
    w=int(len(txt)*fs*0.56+30); h=fs+22; cx=x+w/2
    o=f'<path d="M{cx-12},{y+h-4} L{tx},{ty} L{cx+12},{y+h-4} Z" fill="#fff" stroke-width="3"/>' if tx is not None else ''
    o+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="#fff" stroke-width="3"/>'
    if tx is not None: o+=f'<path d="M{cx-11},{y+h-1.5} L{cx+11},{y+h-1.5}" stroke="#fff" stroke-width="5"/>'
    return o+f'<text x="{cx}" y="{y+h/2+fs*0.36}" text-anchor="middle" font-family="Comic Sans MS, Chalkboard SE, Arial Rounded MT Bold, Arial, sans-serif" font-weight="700" font-size="{fs}" fill="#141414" stroke="none">{txt}</text>'
def puffs(pts): return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke-width="2.5"/>' for x,y,r in pts)

def draw_scenes(OUT):
    def save(name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)
    W,H=680,440

    # The map: the pet bangs upstairs, the slob talks from the yard, his words drift in at the window, you carry the plate
    s=floor(head(W,H,"#9AD0FF"))+sun(600,60,24)
    s+='<path d="M300,410 L300,130 L470,56 L640,130 L640,410 Z" fill="#FFF6E5"/><line x1="300" y1="250" x2="640" y2="250"/>'
    s+='<line x1="540" y1="130" x2="540" y2="250"/><rect x="530" y="180" width="20" height="70" fill="#9C6B3C" stroke-width="3"/>'
    s+='<rect x="292" y="280" width="16" height="70" fill="#BFE3FF"/>'
    for k in range(8): s+=f'<rect x="{336+k*20}" y="{390-k*20}" width="{(8-k)*20+30}" height="20" fill="#E8D6B0" stroke-width="3"/>'
    s+=monster(595,248,"bang",0.7)
    s+=scaled(man(0,0,"blank","#FF8C42")+legs(0,152,10),420,322-238*0.55,0.55)+plate(448,276,"#E2A24E")+'<path d="M426,262 L440,274"/>'
    s+=soy(120,410,1.15,"talk","cup",crumb=True)
    s+=speech(150,140,"Feed him.",150,272,27)+speech(176,212,"Just once.",None,None,27)
    save("map-pet-devil-plate",s)

    # The slob walks his pet, and turns out his empty pockets
    s=floor(head(W,H,"#FFB347"))
    s+=soy(250,410,1.45,"sulk","pockets",crumb=True,tail=False)+f'<path d="M-34,-22 C-58,-18 -62,-44 -76,-40" stroke-width="3" transform="translate(250,410) scale(1.45)"/><path d="M-72,-50 L-86,-42 L-74,-34 Z" fill="{DRED}" stroke-width="2.5" transform="translate(250,410) scale(1.45)"/>'
    s+=f'<path d="M340,346 C384,400 420,330 470,350" stroke="{RED}" stroke-width="4"/>'
    s+=monster(500,404,"tantrum",0.85)+f'<circle cx="474" cy="352" r="8" fill="none" stroke="{RED}" stroke-width="5"/>'
    s+=f'<ellipse cx="610" cy="398" rx="36" ry="12" fill="#5C7AEA"/><path d="M574,398 L580,380 L640,380 L646,398" fill="#5C7AEA"/>'
    s+='<path d="M60,320 q10,-14 20,0 q10,-14 20,0" stroke-width="3"/><ellipse cx="90" cy="310" rx="8" ry="5" fill="#B0B0B0" stroke-width="3"/>'
    save("devil-walks-his-pet",s)

    # The File on You: he reads your file under the window, and the lines float up into the room
    s=floor(head(W,H,"#7FD8BE"))
    s+='<path d="M440,410 L440,110 L680,110 L680,410 Z" fill="#FFF6E5" stroke="none"/><line x1="440" y1="110" x2="440" y2="410"/><line x1="440" y1="110" x2="680" y2="110"/>'
    s+=window(510,150,110,90,"#FFD23F")
    s+=soy(200,410,1.45,"talk","file",crumb=True)
    s+=speech(230,70,"You always cave.",236,236,27)+speech(300,150,"Rough day?",None,None,27)
    save("file-reads-under-your-window",s)

    # Caught in the beam: sweaty, hands up, crumbs everywhere
    s=floor(head(W,H,"#1F2A5A"),"#fff")+moon(600,70,20)+stars([(80,60),(200,40),(520,50),(640,130)])
    s+=scaled(man(0,0,"happy","#2F6BFF")+legs(0,152,10),110,180,0.8)+'<path d="M122,232 L180,240"/><rect x="176" y="230" width="40" height="18" rx="4" fill="#B0B0B0"/>'
    s+='<path d="M216,232 L640,130 L640,420 L216,248 Z" fill="#FFF3B0" fill-opacity="0.75" stroke="none"/>'
    s+=soy(470,404,1.55,"caught","up",crumb=True)
    save("devil-caught-in-the-beam",s)

    # Wiggle your fingers: the pet pounds, the slob talks through the glass, neither has a hand on you
    s=floor(head(W,H,"#FF8FB1"))
    s+='<defs><clipPath id="win"><rect x="470" y="70" width="170" height="170"/></clipPath></defs>'
    s+=f'<rect x="470" y="70" width="170" height="170" fill="#9AD0FF"/><g clip-path="url(#win)">{soy(555,330,1.25,"talk","down")}</g><rect x="470" y="70" width="170" height="170" fill="none"/><line x1="460" y1="240" x2="650" y2="240" stroke-width="8"/>'
    s+=standing(200,"happy","#6BCB77")+'<path d="M186,222 L170,290 M214,222 L250,170"/>'
    s+=''.join(f'<line x1="250" y1="170" x2="{250+dx}" y2="{148+dy}" stroke-width="5"/>' for dx,dy in [(-14,4),(-6,-6),(4,-8),(14,-4),(20,8)])
    s+='<path d="M230,140 l-10,-10 M272,138 l10,-10 M282,160 l14,0" stroke="#fff" stroke-width="4"/>'
    s+=monster(420,404,"bang",0.75)
    save("wiggle-pet-and-devil",s)

    # If You Slip: the same cheap slob in new costumes
    s=floor(head(W,H,"#C3A6FF"))
    s+='<path d="M200,260 L290,250 L290,410 L200,410 Z M290,250 L390,260 L390,410 L290,410 Z M390,260 L480,250 L480,410 L390,410 Z" fill="#FFF6E5"/>'
    s+=soy(340,404,1.45,"smug","hips",crumb=True,hat='<g transform="translate(0,6)"><path d="M-40,-164 Q0,-180 40,-164 L30,-168 L24,-190 L-24,-190 L-30,-168 Z" fill="#6B8E23"/><path d="M-50,-162 Q0,-152 50,-162" stroke-width="5"/></g>')
    s+='<rect x="90" y="200" width="44" height="60" fill="#141414"/><rect x="76" y="252" width="72" height="12" rx="4" fill="#141414"/><rect x="90" y="236" width="44" height="8" fill="#6B6B6B" stroke="none"/>'
    s+='<path d="M140,300 C150,330 170,350 200,380 L220,370 C196,346 176,320 170,296 Z" fill="#141414"/>'
    s+='<line x1="560" y1="200" x2="560" y2="410"/><line x1="530" y1="410" x2="590" y2="410"/><path d="M560,200 l24,0"/>'
    s+=f'<path d="M570,206 L600,206 L604,300 L566,300 Z" fill="#FF5A5F"/><circle cx="586" cy="230" r="10" fill="{YEL}"/>'
    save("slip-devil-changes-costume",s)

    # The File on You: the slob as a clerk buried in files, caught
    s=floor(head(W,H,"#FFF6E5"))
    import random
    random.seed(7)
    for (x0,n) in [(30,11),(110,13),(500,12),(580,9)]:
        for k in range(n):
            y=404-k*24; dx=random.randint(-6,6)
            s+=f'<rect x="{x0+dx}" y="{y-20}" width="76" height="22" rx="3" fill="#F2C14E" stroke-width="4"/>'
    s+=soy(340,372,1.4,"caught","up")
    s+=table(200,300,280,"#9C6B3C")
    s+=f'<rect x="230" y="270" width="70" height="30" rx="3" fill="#F2C14E" stroke-width="4"/><rect x="236" y="250" width="70" height="22" rx="3" fill="#F2C14E" stroke-width="4"/><path d="M380,300 L392,276 Q420,262 446,276 L458,300 Z" fill="{DUST}"/><path d="M394,276 L444,276" stroke-width="3"/>'
    for (x,y,r) in [(170,120,-20),(520,100,24),(440,60,-8)]: s+=f'<rect x="{x}" y="{y}" width="56" height="18" rx="3" fill="#F2C14E" stroke-width="4" transform="rotate({r} {x+28} {y+9})"/>'
    save("data-scientists-devil-clerk",s)

    # Introduction: two in the morning. The pet bangs upstairs, the slob talks from the yard, his words drift in at the bedroom window.
    s=floor(head(W,H,"#1F2A5A"),"#fff")+moon(80,64,20)+stars([(170,40),(240,90),(130,150),(330,46)])
    s+='<path d="M380,410 L380,150 L530,60 L680,150 L680,410 Z" fill="#FFF6E5"/><line x1="380" y1="270" x2="680" y2="270"/>'
    s+='<defs><clipPath id="up"><rect x="560" y="160" width="90" height="90"/></clipPath><clipPath id="dn"><rect x="410" y="300" width="130" height="90"/></clipPath></defs>'
    s+='<rect x="560" y="160" width="90" height="90" fill="#FFD23F"/><g clip-path="url(#up)">'+monster(605,252,"bang",0.7,stink=False)+'</g><rect x="560" y="160" width="90" height="90" fill="none"/>'
    s+='<path d="M570,150 l-10,-12 M605,146 l0,-16 M640,150 l10,-12" stroke-width="4"/>'
    s+='<rect x="410" y="300" width="130" height="90" fill="#BFE3FF"/><g clip-path="url(#dn)">'
    s+='<rect x="420" y="352" width="120" height="40" rx="8" fill="#5C7AEA"/><circle cx="452" cy="346" r="18" fill="#fff"/>'+dot(446,344,2.6)+dot(456,344,2.6)+'<line x1="446" y1="354" x2="458" y2="354" stroke-width="3"/>'
    s+='</g><rect x="410" y="300" width="130" height="90" fill="none"/>'
    s+=soy(150,410,1.3,"talk","cup",crumb=True)
    s+=speech(150,150,"You deserve it.",170,262,27)+speech(226,226,"Just once.",None,None,27)
    save("intro-voice-under-the-window",s)

    # 3 AM in bed with the phone: the slob's voice reaches your ear like a ghost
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
    s+='<defs><linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0.55" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="gm"><rect x="0" y="40" width="680" height="214" fill="url(#fade)"/></mask></defs>'
    s+='<g opacity="0.65" mask="url(#gm)"><g transform="translate(430,0) scale(-1,1)">'+soy(244,262,0.95,"talk","cup")+'</g></g>'
    s+='<path d="M160,250 q-10,10 4,18 M184,254 q-10,10 4,16 M206,250 q8,8 -2,16" stroke="#BFE3FF" stroke-width="3" opacity="0.6"/>'
    s+=speech(280,40,"I earned this.",222,150,20)+speech(306,104,"Just tonight.",226,158,20)+speech(256,168,"Rough day. I deserve it.",230,170,20)
    save("bed-3am-voice-at-your-ear",s)

def draw_cheer(OUT,withphone=False):
    def save(name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)
    W,H=680,440
    # Only in My Head: the man rehearses in bed under the covers; in the corner, the slob's see-through copy watches from a chair, eating snacks and cheering him on
    s=head(W,H,"#2A2550")+'<line x1="30" y1="410" x2="650" y2="410" stroke="#8C86B8"/><line x1="560" y1="40" x2="560" y2="410" stroke="#8C86B8" stroke-width="3"/>'
    s+=window(60,60,90,80,"#0E1638")+moon(118,92,12)
    s+='<rect x="40" y="300" width="380" height="60" rx="12" fill="#FFF6E5"/><line x1="60" y1="360" x2="60" y2="408"/><line x1="400" y1="360" x2="400" y2="408"/>'
    s+='<rect x="50" y="262" width="110" height="44" rx="16" fill="#fff"/>'
    s+='<path d="M140,300 L140,284 Q260,248 410,286 L410,330 L140,330 Z" fill="#5C7AEA"/>'
    s+='<circle cx="112" cy="262" r="30" fill="#E8F0FF"/>'+dot(110,254)+dot(124,252)+'<path d="M108,276 Q116,272 124,276" stroke-width="3.5"/>'+sweat(86,236)
    if withphone:
        s+='<path d="M150,228 L88,256 L132,280 Z" fill="#BFE3FF" fill-opacity="0.5" stroke="none"/>'
        s+='<path d="M196,292 L194,248 L172,222" stroke-width="7"/>'
        s+=f'<g transform="rotate(-30 160 200)"><rect x="143" y="172" width="34" height="56" rx="6" fill="{INK}"/><rect x="147" y="179" width="26" height="42" rx="2" fill="#BFE3FF" stroke="none"/><ellipse cx="160" cy="200" rx="9" ry="13" fill="#E9D8FF" stroke="none" opacity="0.8"/></g>'
    else:
        s+=puffs([(150,226,6),(170,206,9)])
        s+='<path d="M150,190 C120,190 118,150 146,146 C146,110 196,104 210,128 C226,100 276,108 274,138 C304,138 306,180 276,186 C270,206 230,210 218,194 C204,210 160,212 150,190 Z" fill="#C9C6DA" stroke-width="4"/>'
        s+='<path d="M156,160 q14,-10 28,0 t28,0 t28,0 t28,0 M166,178 q14,-10 28,0 t28,0 t28,0 M176,142 q14,-10 28,0 t28,0" stroke="#9A96B4" stroke-width="4"/>'
    # the see-through copy in the corner chair
    g='<g transform="translate(540,410) scale(1.35)">'
    g+='<path d="M-50,-104 L50,-104 L54,-20 L-54,-20 Z" fill="#7FD8BE" stroke-width="4"/><path d="M-50,-84 L52,-84 M-52,-64 L52,-64 M-52,-44 L54,-44" stroke="#5FB89E" stroke-width="6"/>'
    g+='<path d="M-60,-22 L60,-22 M-56,-22 L-62,0 M56,-22 L62,0" stroke-width="5"/></g>'
    s+='<ellipse cx="530" cy="300" rx="120" ry="150" fill="#C3A6FF" opacity="0.18" stroke="none"/>'
    s+='<g opacity="0.72">'+g+'<g transform="translate(1080,0) scale(-1,1)">'+'<g transform="rotate(-8 540 410)">'+soy(540,410,1.35,"gape","thumb",crumb=True,hat='<path d="M6,-84 Q8,-76 6,-68" stroke="#7FC8FF" stroke-width="3"/><circle cx="6" cy="-66" r="2.5" fill="#7FC8FF" stroke="none"/>'+sweat(34,-150)+sweat(-40,-136))+'</g></g></g>'
    s+=f'<path d="M500,140 q-8,-12 0,-24 q8,-12 0,-24 M530,132 q-8,-12 0,-24 q8,-12 0,-24 M560,140 q-8,-12 0,-24 q8,-12 0,-24" stroke="{STINK}" stroke-width="4" opacity="0.8"/>'
    s+=speech(400,22,"Do it!",520,190,20)+speech(330,76,"Yeah, keep going!",525,200,19)+speech(312,132,"I earned this. I mean,\nYOU earned this.",528,236,16)
    save("bed-phone-cheering-section" if withphone else "only-in-my-head-cheering-section",s)

def draw_sorry(OUT):
    def save(name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)
    W,H=680,440
    # I'll Be Sorry in the Morning: the slob in the yard holds out a long receipt; the guilt is sold on credit
    s=floor(head(W,H,"#1F2A5A"),"#fff")+moon(560,60,18)+stars([(80,50),(240,40),(380,70),(640,110)])
    s+='<path d="M440,410 L440,120 L680,120 L680,410 Z" fill="#FFF6E5" stroke="none"/><line x1="440" y1="120" x2="440" y2="410"/><line x1="440" y1="120" x2="680" y2="120"/>'
    s+='<defs><clipPath id="sw"><rect x="490" y="160" width="130" height="100"/></clipPath></defs>'
    s+='<rect x="490" y="160" width="130" height="100" fill="#FFD23F"/><g clip-path="url(#sw)">'
    s+=scaled(man(0,0,"flat","#2F6BFF"),555,200,0.6)+'</g><rect x="490" y="160" width="130" height="100" fill="none"/><line x1="480" y1="260" x2="630" y2="260" stroke-width="8"/>'
    # the receipt: from his hand, down, and curling across the grass to the wall
    s+='<path d="M262,282 L284,284 L282,392 C300,404 340,404 380,398 L430,392 L432,406 L380,412 C330,418 290,418 266,404 Z" fill="#fff" stroke-width="3.5"/>'
    s+="".join(f'<line x1="266" y1="{y}" x2="{278 if i%3==2 else 280}" y2="{y}" stroke-width="2.5" stroke="#8C8C8C"/>' for i,y in enumerate(range(296,388,10)))
    s+="".join(f'<line x1="{x}" y1="{402+(x-300)*0.0}" x2="{x+14}" y2="{402}" stroke-width="2.5" stroke="#8C8C8C"/>' for x in range(310,420,24))
    s+=f'<g transform="translate(170,410) scale(1.4)"><path d="M-34,-22 C-58,-18 -62,-44 -76,-40" stroke-width="3"/><path d="M-72,-50 L-86,-42 L-74,-34 Z" fill="{DRED}" stroke-width="2.5"/></g>'
    s+=soy(170,410,1.4,"smug","point",crumb=True,tail=False)
    s+=speech(150,96,"Buy now. Feel sorry later!",208,262,18)+speech(24,36,"No payment till morning.",None,None,15)+sweat(600,190)
    save("sorry-guilt-on-credit",s)

if __name__=="__main__":
    draw_sheet(sys.argv[1]); draw_scenes(sys.argv[1]); draw_cheer(sys.argv[1]); draw_cheer(sys.argv[1],True); draw_sorry(sys.argv[1])
