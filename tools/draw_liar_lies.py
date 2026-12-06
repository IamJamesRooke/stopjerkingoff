# The Liar saying each chapter's lie, for the back half of the book (James 12-06: "keep reminding the reader that the Liar
# is always there, he is the one telling the lies"). He stays outside the house; the lie is in the reader's own words.
# Usage: python3 tools/draw_liar_lies.py images/illustrations/ [names...]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_devil_v3 import *

W,H=680,440
def save(OUT,name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)
FS=27
def say(x,y,txt,tx,ty): return speech(x,y,txt,tx,ty,FS)
def hand(x,y,sc,which="point"):
    """Global position of the Liar's right hand for soy(x,y,sc,arms=which)."""
    loc={"point":(76,-88),"cup":(36,-100),"up":(52,-116),"thumb":(68,-106)}[which]
    return x+loc[0]*sc, y+loc[1]*sc
def house(x0=440,face="flat",shirt="#2F6BFF",win="#FFD23F",cid="hw",wall="#FFF6E5"):
    """Side wall of the house from x0 to the right edge, with the man at a window."""
    o=f'<path d="M{x0},410 L{x0},110 L680,110 L680,410 Z" fill="{wall}" stroke="none"/><line x1="{x0}" y1="110" x2="{x0}" y2="410"/><line x1="{x0}" y1="110" x2="680" y2="110"/>'
    wx=x0+50
    o+=f'<defs><clipPath id="{cid}"><rect x="{wx}" y="150" width="130" height="100"/></clipPath></defs>'
    o+=f'<rect x="{wx}" y="150" width="130" height="100" fill="{win}"/><g clip-path="url(#{cid})">'+scaled(man(0,0,face,shirt),wx+65,190,0.6)+'</g>'
    o+=f'<rect x="{wx}" y="150" width="130" height="100" fill="none"/><line x1="{wx-10}" y1="250" x2="{wx+140}" y2="250" stroke-width="8"/>'
    return o
def grass(s,col="#7FD8BE"): return s+f'<rect x="30" y="384" width="620" height="26" fill="{col}" stroke="none"/>'
def phone_in(x,y,rot=-10,glow="#BFE3FF"):
    return f'<g transform="rotate({rot} {x} {y})"><rect x="{x-14}" y="{y-24}" width="28" height="48" rx="6" fill="{INK}"/><rect x="{x-10}" y="{y-18}" width="20" height="36" rx="2" fill="{glow}" stroke="none"/></g>'
def heart(x,y,sc=1.0,col="#FF5A7A"): return f'<path transform="translate({x},{y}) scale({sc})" d="M0,6 C-4,-4 -16,-2 -14,8 C-12,16 0,22 0,22 C0,22 12,16 14,8 C16,-2 4,-4 0,6 Z" fill="{col}" stroke-width="2.5"/>'

D={}
def d(f): D[f.__name__.replace("_","-")]=f; return f

@d
def liar_says_the_hand_is_natural(OUT):
    # The Back Door: he holds the back door open, smug, "the hand on its own is natural"
    s=grass(floor(head(W,H,"#9AD0FF")))+sun(600,60,22)
    s+='<path d="M380,410 L380,120 L680,120 L680,410 Z" fill="#FFF6E5" stroke="none"/><line x1="380" y1="120" x2="380" y2="410"/><line x1="380" y1="120" x2="680" y2="120"/>'
    s+='<rect x="430" y="230" width="90" height="180" fill="#141414"/><path d="M430,230 L380,250 L380,402 L430,410 Z" fill="#9C6B3C"/><circle cx="392" cy="330" r="5" fill="#FFD23F"/>'
    s+='<g transform="translate(476,338)">'+monster(0,60,"bang",0.55,stink=False)+'</g>'
    s+=soy(250,410,1.25,"smug","point",crumb=True)
    s+=say(40,50,"The hand on its own\nis natural.",230,214)
    save(OUT,"liar-says-the-hand-is-natural",s)

@d
def liar_says_ten_minutes(OUT):
    # Getting Your Time Back: he holds up a kitchen timer, "It's ten minutes", while the clock on the wall says otherwise
    s=grass(floor(head(W,H,"#1F2A5A"),"#fff"),"#3D5A4C")+moon(380,60,16)+stars([(60,60),(300,40)])
    s+=house(face="blank",win="#BFE3FF")
    hx,hy=hand(220,410,1.3)
    s+=soy(220,410,1.3,"smug","point",crumb=True)
    s+=f'<circle cx="{hx+18}" cy="{hy-10}" r="26" fill="#FF8FB1"/><path d="M{hx+18},{hy-10} L{hx+18},{hy-30} M{hx+18},{hy-10} L{hx+32},{hy-4}" stroke-width="4"/><rect x="{hx+10}" y="{hy-44}" width="16" height="8" rx="3" fill="#141414"/>'
    s+='<circle cx="620" cy="300" r="34" fill="#fff"/><path d="M620,300 L620,276 M620,300 L640,316" stroke-width="5"/>'+''.join(f'<path d="M{620+30*c},{300+30*s_} l{-6*c},{-6*s_}" stroke-width="3"/>' for c,s_ in [(1,0),(-1,0),(0,1),(0,-1)])
    s+=say(28,40,"It's ten minutes.",210,200)
    save(OUT,"liar-says-ten-minutes",s)

@d
def liar_says_its_mine(OUT):
    # What Am I Giving Up?: he hugs the pet's dirty plate like a treasure
    s=grass(floor(head(W,H,"#FFD6A5")),"#B5D98A")
    s+=house(face="blank",shirt="#6BCB77",win="#FFF3B0")
    plate='<ellipse cx="0" cy="-58" rx="40" ry="14" fill="#fff" stroke-width="3.5"/><path d="M-18,-62 q6,-6 12,0 M6,-60 q6,-6 12,0" stroke="#8C6B4F" stroke-width="3"/><path d="M-30,-70 q-6,-10 0,-18 M30,-70 q6,-10 0,-18" stroke="#C7F05A" stroke-width="3"/>'
    s+=soy(230,410,1.35,"smug","down",crumb=True,extra=plate)+heart(300,250,1.1)+heart(160,236,0.8)
    s+=say(36,40,"I'd be giving up the\none thing that's mine.",220,206)
    save(OUT,"liar-says-its-mine",s)

@d
def liar_says_dont_break_the_streak(OUT):
    # The Counter: he taps a wall calendar of crossed-off days, sweating, "Don't break the streak."
    s=grass(floor(head(W,H,"#C3A6FF")),"#9C88D8")
    s+=house(face="flat",win="#FFF3B0")
    s+='<rect x="300" y="170" width="120" height="120" fill="#fff" stroke-width="4"/><rect x="300" y="170" width="120" height="22" fill="#FF3B30" stroke-width="4"/>'
    for r in range(4):
        for c in range(4):
            x=308+c*28; y=200+r*22
            s+=f'<rect x="{x}" y="{y}" width="22" height="18" fill="none" stroke-width="2"/>'
            if r*4+c<14: s+=f'<path d="M{x+3},{y+3} L{x+19},{y+15} M{x+19},{y+3} L{x+3},{y+15}" stroke="#FF3B30" stroke-width="2.5"/>'
    s+=soy(200,410,1.3,"caught","point",crumb=True,hat=sweat(-36,-150))
    s+=say(28,40,"Don't break the streak.",200,200)
    save(OUT,"liar-says-dont-break-the-streak",s)

@d
def liar_says_saturdays_only(OUT):
    # Saturdays Only: he holds up a week with Saturday circled, and the pet licks his lips upstairs
    s=grass(floor(head(W,H,"#9AD0FF")))
    s+=house(face="blank",win="#FFF3B0")
    s+='<g transform="rotate(-4 330 250)"><rect x="250" y="210" width="190" height="64" fill="#fff" stroke-width="4"/>'
    s+="".join(f'<line x1="{250+i*27}" y1="210" x2="{250+i*27}" y2="274" stroke-width="2"/>' for i in range(1,7))
    s+='<ellipse cx="400" cy="242" rx="18" ry="26" fill="none" stroke="#FF3B30" stroke-width="5"/></g>'
    s+=soy(190,410,1.3,"smug","point",crumb=True)
    s+=say(28,48,"Saturdays only.",180,204)
    save(OUT,"liar-says-saturdays-only",s)

@d
def liar_says_sorry_in_the_morning(OUT):
    # I'll Be Sorry in the Morning: he holds out a long receipt, guilt on credit
    s=floor(head(W,H,"#1F2A5A"),"#fff")+moon(380,60,16)+stars([(80,50),(240,40),(640,110)])
    s+=house(face="flat",cid="sw2")+sweat(600,190)
    s+='<path d="M262,282 L284,284 L282,392 C300,404 340,404 380,398 L430,392 L432,406 L380,412 C330,418 290,418 266,404 Z" fill="#fff" stroke-width="3.5"/>'
    s+="".join(f'<line x1="266" y1="{y}" x2="{278 if i%3==2 else 280}" y2="{y}" stroke-width="2.5" stroke="#8C8C8C"/>' for i,y in enumerate(range(296,388,10)))
    s+=f'<g transform="translate(170,410) scale(1.4)"><path d="M-34,-22 C-58,-18 -62,-44 -76,-40" stroke-width="3"/><path d="M-72,-50 L-86,-42 L-74,-34 Z" fill="{DRED}" stroke-width="2.5"/></g>'
    s+=soy(170,410,1.4,"smug","point",crumb=True,tail=False)
    s+=say(24,36,"I'll be sorry in the morning.\nThat'll make it even.",176,190)
    save(OUT,"liar-says-sorry-in-the-morning",s)

@d
def liar_says_at_least_not_him(OUT):
    # Types of User: he points at a worse wreck down the street, whispering to the man
    s=grass(floor(head(W,H,"#FFE0B5")),"#B5D98A")
    s+=scaled(man(0,0,"flat","#2F6BFF")+legs(0,152,12),110,176,0.85)
    s+='<g transform="translate(560,250)">'+scaled(man(0,0,"squeeze","#8C8C96")+'<path d="M-4,150 L-24,236 M14,150 L30,236"/>',0,0,0.7)+'</g>'
    s+='<path d="M532,264 l-8,-14 M590,262 l10,-12 M520,300 q-10,10 0,20" stroke-width="3"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#8C6B4F" stroke="none"/>' for x,y in [(540,330),(580,320),(560,360)])
    s+=soy(330,410,1.25,"smug","point",crumb=True)
    s+=say(160,40,"At least I'm not him.",320,212)
    save(OUT,"liar-says-at-least-not-him",s)

@d
def liar_says_looking_is_free(OUT):
    # A Scroll Isn't Porn: he holds a phone up to the window like a free sample
    s=grass(floor(head(W,H,"#9AD0FF")))+sun(380,56,20)
    s+=house(face="blank",win="#FFF3B0")
    hx,hy=hand(250,410,1.3)
    s+=soy(250,410,1.3,"smug","point",crumb=True)+phone_in(hx+16,hy-18,-14)
    s+=f'<path d="M{hx+40},{hy-40} l14,-10 M{hx+44},{hy-22} l18,-2" stroke="#FFD23F" stroke-width="4"/>'
    s+=say(40,46,"Looking is free.",230,200)
    save(OUT,"liar-says-looking-is-free",s)

@d
def liar_says_real_women_now(OUT):
    # The Chase: he juggles phones full of hearts and chat bubbles
    s=grass(floor(head(W,H,"#FF8FB1")),"#E07AA0")
    s+=house(face="blank",win="#FFF3B0")
    s+=soy(230,410,1.3,"gape","up",crumb=True)
    for (x,y,r) in [(150,230,-20),(230,180,0),(310,230,20)]:
        s+=phone_in(x,y,r)+heart(x+16,y-46,0.7)
    s+=say(24,30,"I'm talking to\nreal women now.",230,150)
    save(OUT,"liar-says-real-women-now",s)

@d
def liar_says_shes_real(OUT):
    # The Hookup: he waves a phone with a flame on it, "She's real, so it's not the same thing."
    s=grass(floor(head(W,H,"#1F2A5A"),"#fff"),"#3D5A4C")+moon(380,56,16)+stars([(60,70),(300,40)])
    s+=house(face="blank",win="#BFE3FF")
    hx,hy=hand(230,410,1.3)
    s+=soy(230,410,1.3,"smug","point",crumb=True)+phone_in(hx+14,hy-18,-12,glow="#FFD6A5")
    s+=f'<path d="M{hx+14},{hy-8} C{hx+2},{hy-20} {hx+10},{hy-34} {hx+14},{hy-40} C{hx+20},{hy-30} {hx+28},{hy-22} {hx+14},{hy-8} Z" fill="#FF8C42" stroke-width="2"/>'
    s+=say(24,40,"She's real, so it's\nnot the same thing.",210,200)
    save(OUT,"liar-says-shes-real",s)

@d
def liar_says_draw_your_own_line(OUT):
    # Where the Line Is: he drags a chalk line along the ground with a stick, old lines behind him
    s=floor(head(W,H,"#FFF3B0"))
    for i,x in enumerate((560,500,440)): s+=f'<line x1="{x}" y1="300" x2="{x-30}" y2="408" stroke="#B0B0B0" stroke-width="5" stroke-dasharray="10 10" opacity="{0.4+0.2*i}"/>'
    s+='<line x1="380" y1="300" x2="350" y2="408" stroke="#fff" stroke-width="8"/>'
    s+=scaled(man(0,0,"blank","#2F6BFF")+legs(0,152,12),600,176,0.85)
    s+=soy(220,410,1.3,"smug","point",crumb=True)+'<path d="M318,296 L352,404" stroke="#9C6B3C" stroke-width="6"/>'
    s+=say(24,40,"A grown man draws\nhis own line.",210,200)
    save(OUT,"liar-says-draw-your-own-line",s)

@d
def liar_says_test_drive(OUT):
    # But I'm Going to Marry Her: he leans on a car like a salesman, in a tie two sizes too small
    s=grass(floor(head(W,H,"#9AD0FF")))+sun(600,60,22)
    s+='<path d="M360,330 L380,276 L470,270 L500,310 L620,316 L630,376 L360,380 Z" fill="#FF3B30"/><rect x="392" y="282" width="70" height="30" rx="4" fill="#BFE3FF"/><circle cx="410" cy="384" r="22" fill="#141414"/><circle cx="580" cy="384" r="22" fill="#141414"/><circle cx="410" cy="384" r="8" fill="#B0B0B0"/><circle cx="580" cy="384" r="8" fill="#B0B0B0"/>'
    tie=f'<path d="M-4,-80 L4,-80 L8,-56 L0,-46 L-8,-56 Z" fill="#2F6BFF" stroke-width="2.5"/>'
    s+=soy(250,410,1.3,"smug","point",crumb=True,extra=tie)
    s+=say(24,40,"Nobody buys a car\nwithout a test drive.",230,200)
    save(OUT,"liar-says-test-drive",s)

@d
def liar_says_the_screen_is_your_share(OUT):
    # If You Never Marry: he serves a phone on a plate, like a meal, through the window
    s=grass(floor(head(W,H,"#C9E7A7")),"#9BC77A")
    s+=house(face="flat",win="#FFF3B0")
    hx,hy=hand(250,410,1.3)
    s+=soy(250,410,1.3,"smug","point",crumb=True)
    s+=f'<ellipse cx="{hx+20}" cy="{hy+6}" rx="40" ry="10" fill="#fff" stroke-width="3.5"/>'+phone_in(hx+20,hy-12,80)
    s+=say(24,44,"The screen is my share.",230,200)
    save(OUT,"liar-says-the-screen-is-your-share",s)

# ---- batch 2 ----
@d
def liar_says_list_of_cant_haves(OUT):
    # All In: he unrolls a long scroll of losses down to the grass, sulking
    s=grass(floor(head(W,H,"#FFE0B5")),"#B5D98A")
    s+=house(face="blank",win="#FFF3B0")
    hx,hy=hand(220,410,1.3)
    s+=f'<path d="M{hx-6},{hy-6} L{hx+34},{hy-6} L{hx+40},400 L{hx+90},404 L{hx+92},412 L{hx-2},412 Z" fill="#fff" stroke-width="3.5"/>'
    s+="".join(f'<path d="M{hx+4},{y} l22,0" stroke="#8C8C8C" stroke-width="2.5"/><path d="M{hx+0},{y-4} l4,6 M{hx+4},{y-4} l-4,6" stroke="#FF3B30" stroke-width="2"/>' for y in range(int(hy+10),396,16))
    s+=soy(220,410,1.3,"sulk","point",crumb=True)
    s+=say(20,36,"So all I get is a list\nof things I can't have.",210,200)
    save(OUT,"liar-says-list-of-cant-haves",s)

@d
def liar_says_nobody_can_know(OUT):
    # A Secret Habit: night, finger to his lips under the window
    s=grass(floor(head(W,H,"#1F2A5A"),"#fff"),"#3D5A4C")+moon(380,56,16)+stars([(70,60),(300,36),(620,80)])
    s+=house(face="flat",win="#BFE3FF",cid="nk")
    s+='<rect x="600" y="300" width="40" height="34" rx="4" fill="#FFD23F"/><path d="M608,300 L608,284 Q620,268 632,284 L632,300" fill="none" stroke-width="5"/>'
    s+=soy(230,410,1.35,"smug","cup",crumb=True)
    s+=say(30,40,"Nobody can ever know.",220,196)
    save(OUT,"liar-says-nobody-can-know",s)

@d
def liar_says_not_tonight_anyway(OUT):
    # Timing: a door-to-door salesman with a briefcase, happy to hear "not tonight"
    s=grass(floor(head(W,H,"#FFB38A")),"#B5D98A")+sun(380,60,18)
    s+=house(face="blank",win="#FFF3B0")
    tie='<path d="M-4,-80 L4,-80 L8,-56 L0,-46 L-8,-56 Z" fill="#6BCB77" stroke-width="2.5"/>'
    s+='<rect x="80" y="352" width="70" height="52" rx="6" fill="#8C5A2B"/><path d="M102,352 L102,340 L128,340 L128,352" fill="none" stroke-width="4"/><line x1="80" y1="372" x2="150" y2="372" stroke-width="3"/>'
    s+=soy(240,410,1.3,"smug","thumb",crumb=True,extra=tie)
    s+=say(30,40,"Not tonight, anyway.",230,196)
    save(OUT,"liar-says-not-tonight-anyway",s)

@d
def liar_says_built_this_way(OUT):
    # Will It Be Harder for Me?: he points at a blueprint of a man, as if the habit came factory-fitted
    s=grass(floor(head(W,H,"#C9E7A7")),"#9BC77A")
    s+='<path d="M440,400 L470,160 M600,400 L570,160 M520,400 L520,170" stroke="#9C6B3C" stroke-width="6"/>'
    s+='<rect x="410" y="120" width="220" height="190" fill="#2F6BFF" stroke-width="4"/>'
    s+='<g stroke="#fff" stroke-width="3" fill="none"><circle cx="520" cy="170" r="22"/><path d="M500,192 L494,260 L546,260 L540,192 Z M494,214 L470,244 M546,214 L570,244 M506,260 L502,296 M534,260 L538,296"/><path d="M424,134 l20,0 M424,134 l0,20 M616,296 l-20,0 M616,296 l0,-20" stroke-dasharray="4 4"/></g>'
    s+=soy(250,410,1.3,"smug","point",crumb=True)
    s+=say(30,40,"I'm just built\nthis way.",240,196)
    save(OUT,"liar-says-built-this-way",s)

@d
def liar_says_cant_be_that_simple(OUT):
    # The Easy Way to Stop: hands on hips beside a huge tangled knot he'd rather you untie
    s=grass(floor(head(W,H,"#9AD0FF")))+sun(600,60,22)
    import math
    pts=[(500+90*math.cos(t*0.7)*math.sin(t*0.31)+20*math.sin(t*2.3), 280+80*math.sin(t*0.53)*math.cos(t*0.21)+16*math.cos(t*1.9)) for t in [i*0.35 for i in range(120)]]
    s+='<path d="M'+" L".join(f"{x:.0f},{y:.0f}" for x,y in pts)+'" fill="none" stroke="#FF8C42" stroke-width="6" stroke-linejoin="round"/>'
    s+='<path d="M'+" L".join(f"{x:.0f},{y:.0f}" for x,y in pts)+'" fill="none" stroke="#141414" stroke-width="1.5" stroke-linejoin="round"/>'
    s+=soy(220,410,1.35,"smug","hips",crumb=True)
    s+=say(30,40,"It can't be\nthat simple.",216,194)
    save(OUT,"liar-says-cant-be-that-simple",s)

@d
def liar_says_banging_never_stops(OUT):
    # The First Weeks: he cups his mouth up at the house while the pet bangs in the little upstairs window
    s=grass(floor(head(W,H,"#C3A6FF")),"#9C88D8")
    s+=house(face="flat",win="#FFF3B0",cid="bn")
    s+='<path d="M440,110 L560,30 L680,110 Z" fill="#B0563A"/><rect x="520" y="54" width="80" height="50" fill="#FFF3B0"/>'
    s+='<defs><clipPath id="bnw"><rect x="520" y="54" width="80" height="50"/></clipPath></defs><g clip-path="url(#bnw)">'+monster(560,104,"bang",0.75,stink=False)+'</g><rect x="520" y="54" width="80" height="50" fill="none"/>'
    s+='<path d="M610,62 l14,-8 M612,80 l16,0 M510,62 l-14,-8 M508,80 l-16,0" stroke-width="3.5"/>'
    s+=soy(220,410,1.3,"gape","cup",crumb=True)
    s+=say(24,36,"What if the banging\nnever stops?",214,196)
    save(OUT,"liar-says-banging-never-stops",s)

@d
def liar_says_keep_a_way_back(OUT):
    # Should I Avoid Temptation?: he props a ladder up to the window, just in case
    s=grass(floor(head(W,H,"#9AD0FF")))+sun(380,56,18)
    s+=house(face="blank",win="#FFF3B0",cid="kw")
    s+='<g stroke-width="5"><line x1="330" y1="408" x2="486" y2="246"/><line x1="370" y1="408" x2="520" y2="252"/>'+"".join(f'<line x1="{330+156*t:.0f}" y1="{408-162*t:.0f}" x2="{370+150*t:.0f}" y2="{408-156*t:.0f}"/>' for t in [0.15,0.32,0.49,0.66,0.83])+'</g>'
    s+=soy(220,410,1.3,"smug","point",crumb=True)
    s+=say(24,36,"Keep a way back,\njust in case.",210,196)
    save(OUT,"liar-says-keep-a-way-back",s)

@d
def liar_says_my_own_business(OUT):
    # Fit for Service: hands in pockets, whistling, as the man in uniform sits at the window off duty
    s=grass(floor(head(W,H,"#FFF3B0")),"#B5D98A")
    s+=house(face="blank",shirt="#5B7F3A",win="#BFE3FF",cid="mb")
    s+='<path d="M541,166 Q555,138 569,166 Z" fill="#5B7F3A" stroke-width="3"/>'
    s+=soy(230,410,1.3,"smug","pockets",crumb=True)
    s+='<path d="M268,232 l12,-6 M272,244 l14,0" stroke-width="3"/><path d="M300,214 q4,-12 10,-4 l0,-14" stroke-width="3" fill="none"/><circle cx="300" cy="216" r="4" fill="#141414"/>'
    s+=say(24,36,"It's my own business\nwhat I do alone.",220,196)
    save(OUT,"liar-says-my-own-business",s)

@d
def liar_says_takes_courage(OUT):
    # Not Drinking Bleach: he dangles a hero's medal at the window, as if stopping needed one
    s=grass(floor(head(W,H,"#FFD6A5")),"#B5D98A")
    s+=house(face="flat",win="#FFF3B0",cid="tc")
    hx,hy=hand(230,410,1.3)
    s+=f'<path d="M{hx-4},{hy+2} L{hx+8},{hy+44} L{hx+26},{hy+44} L{hx+12},{hy+2} Z" fill="#FF3B30" stroke-width="2.5"/><circle cx="{hx+17}" cy="{hy+62}" r="20" fill="#FFD23F" stroke-width="3.5"/><path d="M{hx+17},{hy+50} l4,8 l9,1 l-7,6 l2,9 l-8,-5 l-8,5 l2,-9 l-7,-6 l9,-1 Z" fill="#fff" stroke-width="2"/>'
    s+=soy(230,410,1.3,"smug","point",crumb=True)
    s+=say(24,36,"Stopping takes\ncourage.",220,196)
    save(OUT,"liar-says-takes-courage",s)

@d
def liar_says_one_now_and_then(OUT):
    # Let It Ring: he holds up a ringing old telephone to the window
    s=grass(floor(head(W,H,"#FF8FB1")),"#E07AA0")
    s+=house(face="blank",win="#FFF3B0",cid="rg")
    hx,hy=hand(220,410,1.3)
    s+=f'<path d="M{hx-8},{hy-6} L{hx+52},{hy-6} L{hx+46},{hy-40} L{hx-2},{hy-40} Z" fill="#FF3B30" stroke-width="3.5"/><path d="M{hx-10},{hy-44} Q{hx+22},{hy-64} {hx+54},{hy-44} L{hx+48},{hy-36} Q{hx+22},{hy-50} {hx-4},{hy-36} Z" fill="#141414"/><circle cx="{hx+22}" cy="{hy-22}" r="9" fill="#fff" stroke-width="2.5"/>'
    s+=f'<path d="M{hx+64},{hy-58} l12,-10 M{hx+70},{hy-36} l16,-2 M{hx-20},{hy-58} l-12,-10 M{hx-26},{hy-36} l-16,-2" stroke-width="4"/>'
    s+=soy(220,410,1.3,"smug","point",crumb=True)
    s+=say(20,30,"One now and then\nwon't hurt.",200,190)
    save(OUT,"liar-says-one-now-and-then",s)

@d
def liar_says_better_check(OUT):
    # What Your Body Will Do: a fake doctor with a stethoscope and clipboard
    s=grass(floor(head(W,H,"#BFE3FF")),"#7FD8BE")
    s+=house(face="squeeze",win="#FFF3B0",cid="bc")
    coat='<path d="M-44,-46 Q-46,-60 -40,-74 L-12,-82 L0,-50 L12,-82 L40,-74 Q46,-60 44,-46 L30,-30 L-30,-30 Z" fill="#fff" stroke-width="3"/>'
    s+=soy(230,410,1.3,"smug","file",crumb=True,extra=stetho(0,-120))
    s+=say(24,36,"Better check it\nstill works.",220,196)
    save(OUT,"liar-says-better-check",s)

@d
def liar_says_who_are_you_to_talk(OUT):
    # Help Those on the Sinking Ship: a man walks a life ring toward the ship; the Liar heckles from behind
    s=floor(head(W,H,"#BFE3FF"))
    s+='<rect x="380" y="330" width="300" height="80" fill="#4FA3E0" stroke="none"/><path d="M380,330 q20,-8 40,0 t40,0 t40,0 t40,0 t40,0 t40,0 t40,0" fill="none" stroke-width="3"/>'
    s+='<g transform="rotate(14 560 300)"><path d="M470,300 L650,300 L630,350 L490,350 Z" fill="#8C5A2B"/><rect x="520" y="250" width="70" height="50" fill="#fff"/><rect x="545" y="216" width="18" height="34" fill="#FF3B30"/></g>'
    s+=''.join(scaled(man(0,0,"squeeze","#8C8C96"),x,y,0.3) for x,y in [(520,258),(570,272)])
    s+='<rect x="30" y="384" width="350" height="26" fill="#C9A27A" stroke="none"/>'
    s+=standing(330,"flat","#2F6BFF",y=200,spread=16).replace('<g','<g')
    s+=f'<circle cx="368" cy="270" r="22" fill="none" stroke="#FF3B30" stroke-width="12"/><circle cx="368" cy="270" r="28" fill="none" stroke-width="2"/><circle cx="368" cy="270" r="16" fill="none" stroke-width="2"/>'
    s+=soy(130,410,1.2,"smug","point",crumb=True)
    s+=say(20,40,"Who are you\nto talk?",130,206)
    save(OUT,"liar-says-who-are-you-to-talk",s)

@d
def liar_says_whole_lifetime(OUT):
    # Now: he's still in the yard shouting at an open window, but the couple inside are laughing and not listening
    s=grass(floor(head(W,H,"#FFE0B5")),"#B5D98A")+sun(380,56,18)
    s+='<path d="M400,410 L400,110 L680,110 L680,410 Z" fill="#FFF6E5" stroke="none"/><line x1="400" y1="110" x2="400" y2="410"/><line x1="400" y1="110" x2="680" y2="110"/>'
    s+='<defs><clipPath id="wl"><rect x="430" y="150" width="220" height="120"/></clipPath></defs><rect x="430" y="150" width="220" height="120" fill="#FFF3B0"/>'
    s+='<g clip-path="url(#wl)">'+scaled(man(0,0,"happy","#2F6BFF"),500,196,0.6)+scaled(woman(0,0,"#FF8FB1",face="happy"),584,196,0.6)+'</g><rect x="430" y="150" width="220" height="120" fill="none"/><line x1="420" y1="270" x2="660" y2="270" stroke-width="8"/>'
    s+='<path d="M430,150 L400,140 L400,282 L430,270 Z" fill="#BFE3FF"/><path d="M650,150 L680,140 L680,282 L650,270 Z" fill="#BFE3FF"/>'
    s+='<path d="M528,150 q6,-14 14,-6 M548,140 q8,-10 14,0" stroke-width="3"/>'
    s+=soy(200,410,1.25,"gape","cup",crumb=True)
    s+=say(20,36,"How will I manage\na whole lifetime?",196,202)
    save(OUT,"liar-says-whole-lifetime",s)

@d
def liar_says_just_tonight(OUT):
    # A City Without Walls: he holds up one finger beside a wall full of gaps
    s=grass(floor(head(W,H,"#1F2A5A"),"#fff"),"#3D5A4C")+moon(330,56,16)+stars([(80,60),(250,40),(620,50)])
    for r in range(8):
        for c in range(6):
            x=420+c*44+(22 if r%2 else 0); y=380-r*30
            if (r,c) in [(3,2),(4,2),(4,3),(5,1),(5,2),(5,3),(6,2),(7,1),(7,2),(7,3),(7,4),(6,4)] or x>660: continue
            s+=f'<rect x="{x}" y="{y}" width="44" height="30" fill="#C97B5A" stroke-width="3"/>'
    s+=''.join(f'<rect x="{x}" y="{y}" width="30" height="20" fill="#C97B5A" stroke-width="3" transform="rotate({a} {x+15} {y+10})"/>' for x,y,a in [(380,388,-12),(350,392,20),(400,370,8)])
    s+=soy(220,410,1.3,"smug","point",crumb=True,hat='<path d="M76,-90 L78,-116" stroke="#141414" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M76,-90 L78,-116" stroke="'+DUST+'" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    s+=say(30,40,"Just tonight.",200,196)
    save(OUT,"liar-says-just-tonight",s)

@d
def liar_says_half_of_me_loves_it(OUT):
    # Both Sides of the Rope: tug of war through the window, the Liar on one end grinning
    s=grass(floor(head(W,H,"#9AD0FF")))+sun(380,56,18)
    s+=house(face="squeeze",win="#FFF3B0",cid="hr")
    hx,hy=hand(220,410,1.3)
    s+=f'<path d="M{hx},{hy} Q{(hx+555)/2},{hy+30} 555,232" fill="none" stroke="#C9A27A" stroke-width="9"/><path d="M{hx},{hy} Q{(hx+555)/2},{hy+30} 555,232" fill="none" stroke-width="1.5" stroke-dasharray="6 6"/>'
    s+=soy(220,410,1.3,"smug","point",crumb=True)
    s+=say(24,36,"Half of me\nloves it.",210,196)
    save(OUT,"liar-says-half-of-me-loves-it",s)

if __name__=="__main__":
    only=sys.argv[2:]
    for k,f in D.items():
        if not only or k in only: f(sys.argv[1])
