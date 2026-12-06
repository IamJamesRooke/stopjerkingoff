# Builds header.html (1500x500) and avatar.html (400x400) for @ConquerLust from the cover drawing.
# Run: python3 x_art.py <repo>/site/cover ; then node <repo>/site/cover/shot.js <abs html> W H out.png
import sys, os
sys.path.insert(0, sys.argv[1]); HERE=os.path.dirname(os.path.abspath(__file__))
import og_art  # writes og.html in repo as side effect (harmless; same content)
from og_art import scene, FONTS
W,H=1500,500
y0,h=1230,1300; w=h*W/H; x0=1600-w
css=f'''html,body{{margin:0}}body{{width:{W}px;height:{H}px;position:relative;overflow:hidden;background:#121937;color:#FFF7E8;font-family:Inter,sans-serif}}
.art{{position:absolute;inset:0}} .y{{color:#FFD23F}}
.t{{position:absolute;left:150px;top:80px;white-space:nowrap;font-weight:900;font-size:58px;line-height:1.08;letter-spacing:-.02em;width:620px;text-shadow:0 3px 0 rgba(0,0,0,.3)}}
.n{{position:absolute;left:153px;top:225px;font-weight:700;font-size:32px;color:#C9CFEA}}'''
body=f'<div class="art">{scene(x0,y0,w,h,True)}</div><div class="t">Lust lies to you.<br><span class="y">See the lies.</span> Walk free.</div><div class="n">No willpower. No shame.</div>'
open(os.path.join(HERE,'header.html'),'w').write(f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>{css}</style></head><body>{body}</body></html>')
logo=open(os.path.join(sys.argv[1],'..','..','images','logo.svg')).read()
open(os.path.join(HERE,'avatar.html'),'w').write('<!doctype html><html><head><style>html,body{margin:0}body{width:400px;height:400px;background:radial-gradient(circle at 50% 45%,#2B3770,#121937 75%);display:flex;align-items:center;justify-content:center}svg{width:290px;height:290px;margin-top:20px}</style></head><body>'+logo[logo.find('<svg'):]+'</body></html>')
