# Builds site/cover/cover.html (the book cover). Run: python3 site/cover/cover_art.py, then node site/cover/shot.js cover.html 1600 2560 images/cover.png
import sys; import os; import re; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','tools'))
from draw_devil_v3 import *
from draw_devil_v3 import soy, monster, PAPER
W,H=1600,2560; INK="#141414"; Y="#FFD23F"; HOR=2150
D='''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121937"/><stop offset=".55" stop-color="#1F2A5A"/><stop offset="1" stop-color="#34407E"/></linearGradient>
<linearGradient id="spill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD23F" stop-opacity=".55"/><stop offset="1" stop-color="#FFD23F" stop-opacity="0"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#FFE9A0" stop-opacity=".45"/><stop offset="1" stop-color="#FFE9A0" stop-opacity="0"/></radialGradient>
<radialGradient id="mglow"><stop offset="0" stop-color="#FFF3C4" stop-opacity=".22"/><stop offset="1" stop-color="#FFF3C4" stop-opacity="0"/></radialGradient>
</defs>'''
def star(x,y,r=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFF7E8" stroke="none"/>'
def spark(x,y,s=14): return f'<path d="M{x},{y-s} Q{x+2},{y-2} {x+s},{y} Q{x+2},{y+2} {x},{y+s} Q{x-2},{y+2} {x-s},{y} Q{x-2},{y-2} {x},{y-s} Z" fill="#FFF7E8" stroke="none"/>'
def man(x,y,sc):
    o=f'<g transform="translate({x},{y}) scale({sc})" stroke-width="4.2">'
    o+='<path d="M-18,54 L-50,88 L-74,76" stroke-width="7"/><circle cx="-76" cy="75" r="6" fill="#fff" stroke-width="3.5"/>'           # back arm out for balance
    o+='<path d="M-4,150 L-12,234" stroke-width="7"/><path d="M-30,236 Q-30,224 -10,226 L6,228 Q14,236 6,242 L-26,242 Q-32,242 -30,236 Z" fill="#141414" stroke-width="3"/>'  # standing leg + shoe
    o+='<path d="M14,148 L58,176 L104,150" stroke-width="7"/><g transform="rotate(-28 112 146)"><path d="M98,140 Q100,130 118,132 L132,134 Q140,142 132,150 L102,150 Q96,148 98,140 Z" fill="#141414" stroke-width="3"/></g>'  # kicking leg + shoe
    o+='<path d="M-16,38 C-32,64 -32,124 -18,152 L20,152 C30,124 28,64 14,38 Z" fill="#2F6BFF"/>'
    o+='<path d="M16,56 L44,94 L40,124" stroke-width="7"/><circle cx="40" cy="126" r="6" fill="#fff" stroke-width="3.5"/>'              # front arm
    o+='<circle cx="0" cy="0" r="34" fill="#fff"/><path d="M-4,-8 q5,-6 10,0" stroke-width="3.5"/><path d="M12,-8 q5,-6 10,0" stroke-width="3.5"/><path d="M0,10 q9,10 18,0" stroke-width="3.5"/>'
    return o+'</g>'
def liar_run(x,y,sc):
    s=soy(0,0,1.0,"caught","up",tail=True)
    s=s.replace('<path d="M-32,-22 L-32,-6 L-6,-6 L-6,-22 Z M32,-22 L32,-6 L6,-6 L6,-22 Z" fill="#3B3F55" stroke-width="3"/>','')
    s=s.replace('<ellipse cx="-20" cy="-4" rx="15" ry="5" fill="#141414"/><ellipse cx="20" cy="-4" rx="15" ry="5" fill="#141414"/>','')
    legs=''
    for d in ('M-16,-24 L-30,-10 L-48,-14','M16,-24 L34,-8 L40,4'):
        legs+=f'<path d="{d}" stroke="#141414" stroke-width="20" fill="none"/><path d="{d}" stroke="#3B3F55" stroke-width="13" fill="none"/>'
    legs+='<ellipse cx="-54" cy="-16" rx="13" ry="6" fill="#141414" transform="rotate(-25 -54 -16)"/><ellipse cx="46" cy="6" rx="15" ry="6" fill="#141414"/>'
    s=s.replace('<g transform="translate(0,0) scale(1.0)" filter="url(#p)" stroke-width="3.5">','<g transform="translate(0,0) scale(1.0)" filter="url(#p)" stroke-width="3.5">'+legs,1)
    return f'<g transform="translate({x},{y}) rotate(9) scale({sc})">{s}</g>'
def art():
    b=D
    b+=f'<circle cx="1380" cy="1330" r="190" fill="url(#mglow)" stroke="none"/>'+moon(1380,1330,62)
    for x,y,r in [(140,1240,3),(330,1320,2.5),(560,1250,3),(820,1290,2.5),(1060,1260,3),(1520,1400,3),(250,1500,2.5),(980,1420,2.5),(1480,1720,2.5),(90,860,2.5),(1520,880,2.5),(760,1560,2),(1200,1640,2.5)]: b+=star(x,y,r)
    b+=spark(700,1360)+spark(1460,1100,12)+spark(150,1000,10)+spark(1130,1830,10)
    # far hill + lawn
    b+=f'<path d="M0,{HOR-60} Q400,{HOR-120} 900,{HOR-70} T1600,{HOR-90} L1600,{HOR} L0,{HOR} Z" fill="#1C3A2C" stroke="none"/>'
    b+=f'<rect x="0" y="{HOR}" width="{W}" height="{H-HOR}" fill="#2F6B33" stroke="none"/><line x1="-10" y1="{HOR}" x2="{W+10}" y2="{HOR}" stroke-width="8"/>'
    # path with light spilling from the door
    b+=f'<path d="M470,{HOR} L660,{HOR} C860,2290 1260,2410 1600,2460 L1600,2560 L820,2560 C700,2420 560,2290 470,{HOR} Z" fill="#E8D6B0" stroke="none"/>'
    b+=f'<path d="M466,{HOR} L664,{HOR} L1420,2560 L840,2560 Z" fill="url(#spill)" stroke="none"/>'
    # house: two stories, door sized for a man
    b+='<rect x="140" y="1200" width="80" height="150" fill="#8E3A2C" stroke-width="8"/><rect x="128" y="1188" width="104" height="28" fill="#8E3A2C" stroke-width="7"/>'
    b+=f'<path d="M-30,1440 L-30,{HOR} L770,{HOR} L770,1440 Z" fill="#FFF3DC" stroke-width="9"/>'
    b+='<path d="M-90,1452 L340,1150 L830,1452 Z" fill="#B5402F" stroke-width="9" stroke-linejoin="round"/>'
    b+='<path d="M80,1380 L620,1380 M180,1310 L510,1310 M260,1240 L420,1240" stroke="#8E3A2C" stroke-width="5"/>'
    # upstairs window: the back room, dark and empty now
    b+='<rect x="110" y="1500" width="170" height="150" rx="6" fill="#1F2A5A" stroke-width="8"/><path d="M195,1500 L195,1650 M110,1575 L280,1575" stroke-width="6"/><rect x="98" y="1650" width="194" height="16" rx="4" fill="#FFF3DC" stroke-width="6"/>'
    b+='<rect x="470" y="1500" width="170" height="150" rx="6" fill="#1F2A5A" stroke-width="8"/><path d="M555,1500 L555,1650 M470,1575 L640,1575" stroke-width="6"/><rect x="458" y="1650" width="194" height="16" rx="4" fill="#FFF3DC" stroke-width="6"/>'
    # downstairs window, lit
    b+='<circle cx="195" cy="1880" r="200" fill="url(#glow)" stroke="none"/><rect x="100" y="1800" width="190" height="170" rx="6" fill="#FFD23F" stroke-width="8"/><path d="M195,1800 L195,1970 M100,1885 L290,1885" stroke-width="6"/><rect x="88" y="1970" width="214" height="16" rx="4" fill="#FFF3DC" stroke-width="6"/>'
    # front door, open
    b+='<circle cx="565" cy="1960" r="300" fill="url(#glow)" stroke="none"/>'
    b+=f'<rect x="452" y="1682" width="226" height="{HOR-1682}" fill="#FFF3DC" stroke-width="7"/>'
    b+=f'<rect x="470" y="1700" width="190" height="{HOR-1700}" fill="#FFD23F" stroke-width="8"/><path d="M470,1700 L395,1660 L395,{HOR+32} L470,{HOR} Z" fill="#9C6B3C" stroke-width="8"/><circle cx="414" cy="1940" r="8" fill="#FFD23F" stroke-width="3"/>'
    b+=f'<rect x="440" y="{HOR-4}" width="250" height="26" rx="4" fill="#B9B4A8" stroke-width="7"/>'
    # man mid-kick in the doorway
    b+=man(560,1763,1.6)
    # kick burst + arc + flying monster
    b+='<path d="M770,1975 l34,-22 M778,2004 l42,-2 M768,2032 l34,16" stroke="#FFF7E8" stroke-width="8"/>'
    b+='<path d="M800,1960 C880,1720 990,1570 1110,1500" stroke="#FFF7E8" stroke-opacity=".7" stroke-dasharray="2 28" stroke-width="10"/>'
    b+=f'<g transform="rotate(-24 1190 1450)">{monster(1190,1490,"bang",2.2,stink=False)}</g>'
    b+='<path d="M1060,1420 l-60,10 M1070,1470 l-70,24 M1090,1380 l-50,-6" stroke="#FFF7E8" stroke-opacity=".85" stroke-width="7"/>'
    # Liar running off down the path, snack bag tumbling behind
    b+=liar_run(1215,2405,2.2)
    b+='<path d="M955,2250 l-100,0 M935,2310 l-120,0 M960,2370 l-90,0" stroke="#FFF7E8" stroke-opacity=".85" stroke-width="7"/>'
    def curl(x,y,r):
        d=f"M{x-12},{y+4} Q{x},{y-12} {x+12},{y+2}"
        return f'<g transform="rotate({r} {x} {y})"><path d="{d}" stroke="#141414" stroke-width="15" fill="none"/><path d="{d}" stroke="#F58A1F" stroke-width="9" fill="none"/><path d="M{x-4},{y-3} l2,0 M{x+5},{y-2} l2,1" stroke="#FFC46B" stroke-width="3"/></g>'
    # snack bag tumbling behind him, curls spilling out
    zz=lambda x0,x1,y,up: "".join(f" L{x0+(x1-x0)*i/8:.0f},{y+(-7 if (i%2)==up else 0)}" for i in range(1,9))
    bag=f'M846,2150{zz(846,946,2150,1)} Q956,2200 946,2250{zz(946,846,2250,0)} Q836,2200 846,2150 Z'
    b+=f'<g transform="rotate(-34 896 2200)"><path d="{bag}" fill="#F58A1F" stroke-width="5" stroke-linejoin="round"/><ellipse cx="896" cy="2200" rx="30" ry="22" fill="#FFF7E8" stroke-width="4"/>{curl(896,2202,0).replace("stroke-width=\"15\"","stroke-width=\"11\"").replace("stroke-width=\"9\"","stroke-width=\"6\"")}</g>'
    b+=''.join(curl(x,y,r) for x,y,r in [(860,2290,20),(810,2335,-30),(770,2385,60),(845,2380,-10),(730,2440,15),(900,2320,80)])
    return b
svg=head(W,H,"url(#sky)").replace('rx="28"','rx="0"',1).replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+art()+TAIL
# Title: The Liar and the Little Monster (2026-12-06). The two names carry the characters' colors.
FONTS='<link href="https://fonts.googleapis.com/css2?family=Anton&family=Literata:ital,opsz,wght@0,7..72,500;1,7..72,500;1,7..72,600;1,7..72,700&family=Inter:wght@500;700;800&display=block" rel="stylesheet">'
def front(colored):
    liar='<span style="color:#FF5A4E">Liar</span>' if colored else 'Liar'
    mon='<span style="color:#A8DE4A">Little Monster</span>' if colored else 'Little Monster'
    return f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
html,body{{margin:0}}body{{width:{W}px;height:{H}px;position:relative;overflow:hidden;background:#121937}}
.art{{position:absolute;inset:0}}
h1{{position:absolute;top:110px;left:0;right:0;margin:0;text-align:center;color:#FFF7E8;text-transform:uppercase;text-shadow:0 6px 0 rgba(0,0,0,.28)}}
h1 .a{{display:block;font:400 290px/.9 Anton,sans-serif;letter-spacing:.012em}}
h1 .and{{display:block;font:italic 600 96px/1 Literata,serif;text-transform:none;color:{Y};margin:18px 0 22px}}
h1 .b{{display:block;font:400 222px/.9 Anton,sans-serif;letter-spacing:.012em}}
.kick{{position:absolute;top:812px;left:0;right:0;text-align:center;font:800 50px Inter,sans-serif;letter-spacing:.32em;padding-left:.32em;color:{Y}}}
.rule{{position:absolute;top:892px;left:50%;width:120px;margin-left:-60px;height:5px;background:{Y};border-radius:3px}}
.sub{{position:absolute;top:915px;left:0;right:0;text-align:center;font:italic 700 90px/1.06 Literata,serif;color:#FFF7E8}}
</style></head><body><div class="art">{svg}</div>
<h1><span class="a">The {liar}</span><span class="and">and the</span><span class="b">{mon}</span></h1><div class="kick">THE LAZY WAY TO</div><div class="rule"></div><div class="sub">Quit Porn and the<br>Dirty Little Habits<br>That Come with It</div></body></html>'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cover.html'),'w').write(front(True))
# The same picture with no lettering, for the phone homepage (the title is set in HTML type there).
_scene=re.sub(r'</div>\n<h1>.*</body>', '</div></body>', front(True), flags=re.S)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cover-scene.html'),'w').write(_scene)
