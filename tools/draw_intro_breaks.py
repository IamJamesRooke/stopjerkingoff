# Five drawings to break up the long stretches of the Introduction (James 12-09: "a lot of walls of text").
# 1. intro-two-am-phone: the man in bed at two in the morning, phone glowing over his blank face.
# 2. intro-fed-and-quiet: upstairs the pest snores beside an empty plate; downstairs the man sags in the silence.
# 3. intro-sleep-then-and-now: a boy asleep with no help; the grown man awake while the pest bangs on the ceiling.
# 4. intro-catch-his-lips-moving: the man leans out the window and catches the Liar mid-sentence; only the shadow is big.
# 5. intro-only-the-phone: after the No, the pest sits outside the shut front door, ringing a phone nobody answers.
# Usage: python3 tools/draw_intro_breaks.py images/illustrations/   then render with tools/render_png.js
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_liar_lies import *   # draw_devil_v3 helpers plus say, house, grass, phone_in

def zs(x,y,col="#fff",sc=1.0):
    return (f'<text x="{x}" y="{y}" font-family="Arial" font-weight="bold" font-size="{30*sc}" fill="{col}" stroke="none">z</text>'
            f'<text x="{x+22*sc}" y="{y-24*sc}" font-family="Arial" font-weight="bold" font-size="{24*sc}" fill="{col}" stroke="none">z</text>')

def lying_man(x,y,face,shirt="#2F6BFF",blanket="#5C7AEA",w=230):
    """Head at (x,y) on a pillow; body under a blanket running right."""
    o=f'<path d="M{x+30},{y+6} L{x+w},{y+6} Q{x+w+16},{y+30} {x+w},{y+50} L{x+30},{y+50} Z" fill="{blanket}"/>'
    o+=f'<path d="M{x+24},{y+2} Q{x+40},{y-4} {x+60},{y+6} L{x+60},{y+20} L{x+24},{y+20} Z" fill="{shirt}"/>'
    o+=f'<circle cx="{x}" cy="{y}" r="30" fill="#fff"/>'
    if face=="sleep": o+=f'<path d="M{x-12},{y-4} q5,5 10,0 M{x+4},{y-4} q5,5 10,0" stroke-width="3.5"/><path d="M{x-4},{y+12} q5,3 10,0" stroke-width="3"/>'
    elif face=="awake": o+=f'<circle cx="{x-8}" cy="{y-6}" r="8" fill="#fff" stroke-width="3"/><circle cx="{x+10}" cy="{y-6}" r="8" fill="#fff" stroke-width="3"/>'+dot(x-8,y-8,3)+dot(x+10,y-8,3)+f'<line x1="{x-4}" y1="{y+14}" x2="{x+8}" y2="{y+14}" stroke-width="3"/>'
    else: o+=dot(x-7,y-4)+dot(x+9,y-4)+f'<line x1="{x-4}" y1="{y+13}" x2="{x+8}" y2="{y+13}" stroke-width="3.5"/>'
    return o

def two_am_phone(OUT):
    s=head(W,H,"#1F2A5A")+stars([(80,60),(140,90),(600,70),(560,120),(620,150)])+window(250,40,150,110,"#0E1530")+moon(360,72,12)
    s+='<path d="M30,410 L650,410" stroke="#fff"/>'
    s+=bed(130,300,380,"#5C7AEA")+lying_man(190,290,"blank",w=300)
    # phone held up over his face, glow cone on his face
    s+='<path d="M196,250 L170,284 L226,284 Z" fill="#BFE3FF" stroke="none" opacity="0.45"/>'
    s+='<path d="M240,300 L232,262 L212,244" stroke-width="5"/>'+phone(182,214,30,44,0).replace(GLOW,"#BFE3FF")
    # nightstand with the 2:00 clock
    s+='<rect x="540" y="330" width="90" height="80" rx="6" fill="#9C6B3C"/>'+clock(545,288)
    # yesterday's T-shirt on the floor
    s+='<path d="M60,404 Q70,384 92,388 L104,380 L118,392 L110,404 Z" fill="#FF8C42" stroke-width="3"/>'
    save(OUT,"intro-two-am-phone",s)

def fed_and_quiet(OUT):
    s=head(W,H,"#FFE6C7")
    s+='<line x1="30" y1="210" x2="650" y2="210" stroke-width="8"/><line x1="30" y1="410" x2="650" y2="410"/>'
    # upstairs: back room door open, the pest asleep on his back beside an empty plate
    s+='<rect x="380" y="70" width="230" height="140" fill="#F2D9A6" stroke="none"/><rect x="380" y="70" width="230" height="140" fill="none"/>'
    # the pest slumped asleep, fat and quiet (body from monster(), face drawn shut)
    s+=f'<g transform="translate(470,206) scale(0.95)"><path d="M-34,-8 C-38,-38 -21,-56 0,-56 C21,-56 38,-38 34,-8 C31,4 -31,4 -34,-8 Z" fill="{LIME}"/>'
    s+='<path d="M-4,-55 q1,-12 6,-3 q3,-11 7,1" stroke-width="4"/><path d="M-16,-34 q5,5 10,0 M6,-34 q5,5 10,0" stroke-width="3.5"/><ellipse cx="0" cy="-18" rx="5" ry="4" fill="#5a1414" stroke-width="2.5"/>'
    s+='<path d="M-20,-6 q20,10 40,0" stroke-width="2.5" stroke-opacity="0.5"/></g>'
    s+=plate(560,202)+'<path d="M548,196 q4,-4 8,0" stroke-width="2"/>'+zs(500,120,"#141414",0.9)
    # downstairs: the man on the couch, eyes shut, shoulders dropped, a long breath out
    s+=couch(120,300,220,"#FF8C42")
    x,y=230,262
    s+=man(x,y,"flat","#2F6BFF")
    s+=f'<circle cx="{x}" cy="{y}" r="34" fill="#fff"/><path d="M{x-14},{y-4} q5,5 10,0 M{x+6},{y-4} q5,5 10,0" stroke-width="3.5"/><path d="M{x-4},{y+14} q6,3 12,0" stroke-width="3"/>'
    s+=f'<path d="M{x+44},{y+6} q20,-4 30,6 q12,10 30,2" stroke-width="3" stroke-dasharray="2 8"/>'
    s+='<path d="M420,330 l40,0 M410,356 l56,0" stroke-width="3" stroke-opacity="0.4"/>'
    save(OUT,"intro-fed-and-quiet",s)

def sleep_then_and_now(OUT):
    s=head(W,H,"#1F2A5A")
    s+='<line x1="340" y1="40" x2="340" y2="420" stroke="#fff" stroke-width="4" stroke-dasharray="10 10"/>'
    # left: a boy out cold, no help
    s+=moon(100,80,16)+stars([(160,60),(220,100),(60,140)])
    s+=bed(60,320,240,"#FF8C42")+'<path d="M30,410 L330,410" stroke="#fff"/>'
    s+=scaled(lying_man(0,0,"sleep",shirt="#FF8C42",blanket="#FFB25C",w=150),110,316,0.85)+zs(150,250,"#fff")
    # right: the grown man awake; a floor above him, the pest banging
    s+='<path d="M350,170 L650,170" stroke="#fff" stroke-width="8"/><rect x="350" y="40" width="300" height="130" fill="#3E4256" stroke="none"/>'
    s+=monster(500,168,"bang",0.8,stink=True)+'<path d="M430,140 l-16,-6 M428,160 l-20,0 M570,140 l16,-6 M572,160 l20,0" stroke="#fff" stroke-width="3"/>'
    s+='<path d="M470,190 l-6,14 M500,192 l0,16 M530,190 l6,14" stroke="#FFD23F" stroke-width="4"/>'
    s+=bed(380,320,250,"#5C7AEA")+'<path d="M350,410 L650,410" stroke="#fff"/>'
    s+=lying_man(440,310,"awake",w=170)
    save(OUT,"intro-sleep-then-and-now",s)

def catch_his_lips(OUT):
    s=grass(floor(head(W,H,"#1F2A5A"),"#fff"),"#3E7D5A")+moon(330,70,16)+stars([(80,60),(200,90),(260,50)])
    s+=house(440,face="happy",win="#FFD23F",cid="cl")
    # the big act: a huge shadow thrown on the house wall, under the window
    s+=big_act(560,404,0.55)
    # the man's arm pointing down out of the window
    # the Liar under the window, caught with his mouth open
    s+=soy(300,404,1.35,"caught","down",crumb=True)
    s+='<path d="M218,200 l-14,-8 M214,222 l-18,0 M386,200 l14,-8 M390,222 l18,0" stroke="#fff" stroke-width="3"/>'
    save(OUT,"intro-catch-his-lips-moving",s)

def only_the_phone(OUT):
    s=grass(floor(head(W,H,"#1F2A5A"),"#fff"),"#3E7D5A")+moon(90,70,16)+stars([(160,60),(230,100),(40,120)])
    # the front of the house: door shut, warm window, no plate anywhere
    s+='<path d="M380,410 L380,150 L520,70 L660,150 L660,410 Z" fill="#FFF6E5"/>'
    s+='<rect x="470" y="270" width="80" height="140" fill="#9C3D2E"/><circle cx="536" cy="344" r="6" fill="#FFD23F"/>'
    s+=window(570,190,70,60,"#FFD23F")
    s+='<rect x="450" y="404" width="120" height="10" fill="#B8BCC6" stroke-width="3"/>'
    # the pest out on the grass with an old phone, ringing and ringing
    s+=monster(220,400,"tantrum",1.0,stink=True)
    s+='<rect x="120" y="356" width="60" height="44" rx="8" fill="#FF3B30"/><path d="M128,356 Q150,334 172,356" stroke-width="6"/><circle cx="150" cy="378" r="9" fill="#fff" stroke-width="3"/>'
    s+='<path d="M180,386 C196,392 200,380 206,372" stroke-width="3"/>'
    s+='<path d="M100,330 l-14,-10 M96,350 l-18,0 M300,320 l14,-10 M304,340 l18,0" stroke="#FFD23F" stroke-width="4"/>'
    s+=f'<text x="230" y="270" font-family="Arial" font-weight="bold" font-size="30" fill="#FFD23F" stroke="none">RING</text>'
    s+=f'<text x="270" y="232" font-family="Arial" font-weight="bold" font-size="24" fill="#FFD23F" stroke="none">RING</text>'
    save(OUT,"intro-only-the-phone",s)

if __name__=="__main__":
    OUT=sys.argv[1]
    for f in (two_am_phone,fed_and_quiet,sleep_then_and_now,catch_his_lips,only_the_phone): f(OUT)
