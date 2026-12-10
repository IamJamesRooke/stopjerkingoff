# Drawings for passages added in the December rewrites (tight shoes, the director, the soldier, the single man's
# chapter, hard days, the lonely room). Usage: python3 tools/draw_new_passages.py images/illustrations/ [names...]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_liar_lies import *   # draw_devil_v3 helpers plus say, house, hand, grass, phone_in

def arm(pts,col=INK,w=5): return '<path d="M'+" L".join(f"{a},{b}" for a,b in pts)+f'" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
def zs(x,y): return f'<text x="{x}" y="{y}" font-family="Arial" font-weight="bold" font-size="30" fill="#141414" stroke="none">z</text><text x="{x+22}" y="{y-24}" font-family="Arial" font-weight="bold" font-size="24" fill="#141414" stroke="none">z</text>'
D2={}
def d2(f): D2[f.__name__.replace("_","-")]=f; return f

@d2
def feels_good_tight_shoes(OUT):
    # But It Feels Good: the man who wears shoes two sizes too small for the joy of taking them off
    s=floor(head(W,H,"#FFE0B5"))+window(470,60,130,100,"#1F2A5A")+moon(560,86,12)
    s+=bed(150,300,360,"#7FA8D8")+'<path d="M160,306 L500,306 L500,340 L160,340 Z" fill="#7FA8D8"/>'
    x,y=300,170
    s+=man(x,y,"squeeze","#2F6BFF")+'<path d="M296,322 L250,330 L236,404 M314,322 L370,334 L392,402" stroke-width="5"/>'
    s+=f'<circle cx="{x}" cy="{y}" r="34" fill="#fff"/><path d="M{x-14},{y-8} q6,-6 12,0 M{x+6},{y-8} q6,-6 12,0" stroke-width="3.5"/><ellipse cx="{x+2}" cy="{y+14}" rx="9" ry="8" fill="#141414"/>'
    # bare feet, toes spread
    s+='<path d="M222,404 Q236,394 250,404 Z" fill="#fff"/><path d="M226,398 l-4,-6 M232,396 l-2,-7 M238,396 l0,-7 M244,397 l2,-6" stroke-width="2.5"/>'
    s+='<path d="M380,402 Q396,392 410,402 Z" fill="#fff"/><path d="M384,396 l-2,-6 M390,394 l0,-7 M396,394 l2,-7 M402,396 l4,-6" stroke-width="2.5"/>'
    # the tiny shoes kicked off
    s+='<path d="M90,404 L94,388 L122,386 L130,404 Z" fill="#8C4A2B"/><path d="M540,404 L546,390 L572,388 L578,404 Z" fill="#8C4A2B"/>'
    s+='<path d="M214,380 l-12,-6 M206,394 l-14,0 M420,380 l12,-6 M426,394 l14,0" stroke-width="3"/>'
    s+=arm([(318,230),(346,200),(352,170)])+arm([(282,230),(254,200),(248,170)])
    save(OUT,"feels-good-tight-shoes",s)

@d2
def only_head_the_director(OUT):
    # Only in My Head: he sits in a director's chair with a megaphone; the "actress" is a flat cutout on a stick who never agreed
    s=floor(head(W,H,"#3E3550"),"#fff")
    s+='<path d="M380,40 L380,330 L660,330 L660,40 Z" fill="#5A4B78" stroke="none"/><path d="M380,40 L420,60 L420,330 M660,40 L620,60 L620,330" stroke="#8C3A3A" stroke-width="10"/>'
    s+='<path d="M400,330 L640,330 L660,350 L380,350 Z" fill="#9C6B3C"/>'
    s+='<path d="M500,200 L560,200 L470,60 L590,60 Z" fill="#FFF3B0" stroke="none" opacity="0.35"/>'
    # cardboard cutout of a woman, sad, on a stick
    s+='<g transform="rotate(-3 530 260)">'+scaled(woman(0,0,"#FF8FB1",face="flat")+legs(0,152,10),530,170,0.62)+'</g>'
    s+='<path d="M514,166 q8,-6 16,0" stroke-width="2.5"/><path d="M500,190 l0,0" stroke-width="0"/><line x1="530" y1="300" x2="530" y2="330" stroke="#9C6B3C" stroke-width="6"/>'
    s+='<path d="M512,184 q6,4 12,0" stroke-width="0"/>'
    # director's chair
    s+='<path d="M120,300 L250,300 M130,300 L240,404 M240,300 L130,404" stroke="#9C6B3C" stroke-width="7"/><rect x="118" y="230" width="132" height="40" fill="#141414"/><rect x="116" y="294" width="136" height="12" fill="#141414"/>'
    x,y=185,190
    s+=man(x,y,"flat","#2F6BFF")
    s+=f'<circle cx="{x}" cy="{y}" r="34" fill="#fff"/>'+dot(x-6,y-6)+dot(x+10,y-6)+f'<path d="M{x-6},{y+12} q8,6 16,-2" stroke-width="3.5"/>'
    s+=arm([(205,240),(240,220),(262,206)])+'<path d="M258,196 L300,176 L304,232 L262,218 Z" fill="#FF3B30"/>'
    s+='<path d="M316,190 l20,-6 M318,206 l24,0 M316,222 l20,6" stroke="#fff" stroke-width="3"/>'
    # clapperboard on the floor
    s+='<rect x="40" y="370" width="60" height="38" fill="#141414"/><path d="M40,370 L100,356 L100,366 L40,380 Z" fill="#fff"/><path d="M52,367 l8,-2 M70,363 l8,-2 M88,359 l8,-2" stroke-width="4"/>'
    save(OUT,"only-head-the-director",s)

@d2
def only_head_lunch_tomorrow(OUT):
    # Only in My Head: could you look her in the eye at lunch tomorrow, if she knew?
    s=floor(head(W,H,"#D6E4F0"))+window(270,40,140,100,"#BFE3FF")
    s+=table(150,290,380)
    s+=man(230,180,"squeeze","#2F6BFF")+sweat(270,160)+sweat(186,176)
    s+='<circle cx="230" cy="180" r="34" fill="#fff"/><path d="M214,168 l10,4 l-10,4 M246,168 l-10,4 l10,4" stroke-width="3"/><path d="M222,198 l4,-3 l4,3 l4,-3 l4,3" stroke-width="3"/>'
    s+=woman(450,180,"#7FD8BE",face="happy")+arm([(426,240),(400,276)])
    s+='<ellipse cx="300" cy="286" rx="36" ry="8" fill="#fff"/><path d="M284,282 q16,-14 32,0" fill="#E8A13A" stroke-width="2.5"/><ellipse cx="400" cy="286" rx="36" ry="8" fill="#fff"/><path d="M384,282 q16,-12 32,0" fill="#6BCB77" stroke-width="2.5"/>'
    s+='<rect x="340" y="262" width="20" height="26" rx="3" fill="#fff"/>'
    save(OUT,"only-head-lunch-tomorrow",s)

@d2
def liar_says_years_on_nothing(OUT):
    # Nobody Goes Years on Nothing: he holds up forty years of calendar pages for the man to carry tonight
    s=grass(floor(head(W,H,"#9AD0FF")))+sun(380,56,18)
    s+=house(face="flat",win="#FFF3B0",cid="yn")
    s+=soy(200,410,1.25,"smug","up",crumb=True)
    for i in range(9):
        s+=f'<rect x="{196-46+i*2}" y="{258-i*16}" width="90" height="64" fill="#fff" stroke-width="3"/><rect x="{196-46+i*2}" y="{258-i*16}" width="90" height="14" fill="#FF3B30" stroke-width="3"/>'
    s+=say(24,30,"Nobody goes years\non nothing.",210,110)
    save(OUT,"liar-says-years-on-nothing",s)

@d2
def nothing_seventeen_the_worn_path(OUT):
    # Seventeen: these are the years the path gets worn
    s=head(W,H,"#C9E7A7")+sun(600,56,22)
    s+='<rect x="30" y="200" width="620" height="210" fill="#8BC56A" stroke="none"/><line x1="30" y1="200" x2="650" y2="200" stroke-width="3"/>'
    s+='<path d="M120,410 C160,340 300,330 420,270 C470,246 520,236 560,232" fill="none" stroke="#C9A27A" stroke-width="40" stroke-linecap="round"/>'
    s+='<path d="M120,410 C160,340 300,330 420,270 C470,246 520,236 560,232" fill="none" stroke="#B08A60" stroke-width="2" stroke-dasharray="6 10"/>'
    s+='<rect x="540" y="130" width="64" height="104" rx="10" fill="#141414"/><rect x="548" y="142" width="48" height="80" rx="3" fill="#BFE3FF" stroke="none"/>'
    s+='<path d="M528,150 l-12,-8 M524,182 l-14,0 M616,150 l12,-8 M620,182 l14,0" stroke="#FFD23F" stroke-width="3"/>'
    s+=child(250,236,"blank","#FF8C42")
    s+=''.join(f'<path d="M{x},{y} l6,-10 l6,10" stroke="#5A8A3A" stroke-width="2.5"/>' for x,y in [(60,240),(90,300),(300,230),(380,380),(470,360),(600,300),(200,250)])
    save(OUT,"nothing-seventeen-the-worn-path",s)

@d2
def nothing_soldier_salutes_the_pest(OUT):
    # The soldier: the one order in his day that no sergeant gave, from a pipsqueak with no rank
    s=floor(head(W,H,"#C8C2A8"))
    s+='<rect x="40" y="250" width="240" height="20" fill="#5B7F3A"/><rect x="40" y="170" width="240" height="20" fill="#5B7F3A"/><path d="M50,270 L50,410 M270,270 L270,410 M50,190 L50,250 M270,190 L270,250" stroke-width="6"/>'
    s+='<rect x="54" y="152" width="70" height="20" rx="8" fill="#fff"/><rect x="54" y="232" width="70" height="20" rx="8" fill="#fff"/>'
    s+='<rect x="420" y="330" width="170" height="80" fill="#5B7F3A"/><line x1="420" y1="350" x2="590" y2="350" stroke-width="3"/><rect x="494" y="358" width="22" height="12" fill="#FFD23F"/>'
    s+=monster(505,330,"bang",1.0,stink=False)
    s+='<path d="M482,262 L505,236 L528,262 Z" fill="#fff" stroke-width="3"/>'
    s+='<path d="M470,240 l-10,-10 M540,240 l10,-10" stroke-width="3"/>'
    x,y=330,170
    s+=man(x,y,"flat","#5B7F3A")+legs(x,y+152,10)
    s+=f'<path d="M{x-30},{y-14} Q{x},{y-50} {x+30},{y-14} Z" fill="#5B7F3A" stroke-width="3"/>'
    s+=arm([(x+18,y+50),(x+40,y+12),(x+22,y-14)])
    save(OUT,"nothing-soldier-salutes-the-pest",s)

@d2
def nothing_trucker_walks_the_lot(OUT):
    # Twenty-five, on the road: climb down and walk one lap of the lot, phone left in the cab
    s=floor(head(W,H,"#1F2A5A"),"#fff")+moon(600,56,16)+stars([(80,50),(260,40),(440,70)])
    s+='<rect x="30" y="380" width="620" height="30" fill="#3E4256" stroke="none"/><path d="M80,396 l40,0 M200,396 l40,0 M320,396 l40,0 M440,396 l40,0 M560,396 l40,0" stroke="#FFD23F" stroke-width="4"/>'
    s+='<rect x="60" y="210" width="230" height="150" fill="#E8E8EE"/><path d="M290,250 L360,250 L380,300 L380,360 L290,360 Z" fill="#FF3B30"/><rect x="300" y="260" width="50" height="40" fill="#BFE3FF"/>'
    s+='<circle cx="120" cy="366" r="22" fill="#141414"/><circle cx="230" cy="366" r="22" fill="#141414"/><circle cx="340" cy="366" r="22" fill="#141414"/>'
    s+='<rect x="318" y="282" width="12" height="18" rx="2" fill="#141414"/><path d="M314,272 l-4,-6 M334,272 l4,-6" stroke="#9AD8FF" stroke-width="2.5"/>'
    s+='<line x1="560" y1="160" x2="560" y2="380" stroke-width="5" stroke="#fff"/><path d="M530,160 L590,160 L580,176 L540,176 Z" fill="#FFD23F"/><path d="M540,176 L500,380 L620,380 L580,176 Z" fill="#FFF3B0" opacity="0.25" stroke="none"/>'
    x,y=480,170
    s+=man(x,y,"flat","#6BCB77")+f'<path d="M{x-4},{y+150} L{x-24},{y+232} M{x+14},{y+150} L{x+34},{y+232}" stroke="#fff" stroke-width="6"/>'
    s+=f'<path d="M{x-40},{y+40} l-16,0 M{x-40},{y+60} l-22,0 M{x-40},{y+80} l-16,0" stroke="#fff" stroke-width="3"/>'
    save(OUT,"nothing-trucker-walks-the-lot",s)

@d2
def nothing_widower_radio(OUT):
    # The widower: give the worst hour a job. Radio on, phone in the kitchen, her picture on the shelf
    s=floor(head(W,H,"#FFD6A5"))+window(60,60,120,100,"#1F2A5A")+moon(140,84,10)
    s+='<rect x="430" y="150" width="180" height="12" fill="#9C6B3C"/><rect x="480" y="96" width="60" height="54" fill="#fff" stroke-width="4"/>'
    s+=scaled(woman(0,0,"#FF8FB1",hair="#B0B0B0",face="happy"),510,128,0.38)
    s+=couch(200,300,240,"#B5735A")
    x,y=300,226
    s+=man(x,y,"flat","#8C8C96")+'<path d="M296,378 L290,410 M314,378 L322,410"/>'
    s+=f'<circle cx="{x}" cy="{y}" r="34" fill="#fff"/><path d="M{x-24},{y-20} q24,-24 48,0" fill="#D9D9D9" stroke-width="3"/>'+dot(x-6,y-4)+dot(x+10,y-4)+f'<path d="M{x-4},{y+14} q6,4 14,0" stroke-width="3.5"/>'
    s+='<rect x="460" y="330" width="110" height="80" fill="#9C6B3C"/><rect x="474" y="290" width="80" height="40" rx="6" fill="#FF8C42"/><circle cx="494" cy="310" r="10" fill="#fff" stroke-width="3"/><path d="M516,302 l28,0 M516,312 l28,0 M516,322 l20,0" stroke-width="2.5"/>'
    s+='<path d="M560,278 q10,-12 0,-24 M576,282 q16,-18 0,-38" stroke-width="3"/><circle cx="596" cy="248" r="5" fill="#141414"/><path d="M601,248 l0,-20 l10,4" stroke-width="3"/>'
    save(OUT,"nothing-widower-radio",s)

@d2
def liar_says_who_cares_now(OUT):
    # The Times We Reach for It: the call from the hospital, and the Liar's short line
    s=grass(floor(head(W,H,"#1F2A5A"),"#fff"),"#3D5A4C")+moon(380,56,16)+stars([(70,60),(300,36)])
    s+=house(face="squeeze",win="#BFE3FF",cid="wc")
    s+='<rect x="568" y="196" width="12" height="20" rx="2" fill="#141414" stroke="none"/>'
    s+=soy(220,410,1.3,"smug","cup",crumb=True)
    s+=say(28,40,"Who cares now?",200,196)
    save(OUT,"liar-says-who-cares-now",s)

@d2
def liar_says_better_than_the_bottle(OUT):
    # It keeps me from something worse: the Liar plays security guard at the door
    s=grass(floor(head(W,H,"#9AD0FF")))+sun(380,56,18)
    s+=house(face="blank",win="#FFF3B0",cid="bb")
    s+='<rect x="450" y="300" width="60" height="110" fill="#9C6B3C"/><circle cx="500" cy="356" r="4" fill="#FFD23F"/>'
    cap='<path d="M-30,-150 Q0,-178 30,-150 L36,-142 L-36,-142 Z" fill="#2F3B66" stroke-width="3"/><rect x="-6" y="-166" width="12" height="10" fill="#FFD23F" stroke-width="2"/>'
    s+=soy(250,410,1.3,"smug","hips",crumb=True,hat=cap)
    s+='<path d="M70,404 L76,346 L96,346 L102,404 Z" fill="#8FBF6F"/><rect x="80" y="330" width="12" height="18" fill="#8FBF6F"/>'
    s+='<path d="M56,370 l40,-40 M56,330 l40,40" stroke="#FF3B30" stroke-width="5"/>'
    s+=say(24,40,"Better this than\nthe bottle.",230,200)
    save(OUT,"liar-says-better-than-the-bottle",s)

@d2
def lonely_same_table_every_week(OUT):
    # The Lonely Room: one place where the same people turn up every week
    s=floor(head(W,H,"#C9E7A7"))+sun(600,56,20)
    s+=table(200,300,280)
    s+='<rect x="290" y="270" width="100" height="30" fill="#fff" stroke-width="3"/>'+"".join(f'<rect x="{290+i*25}" y="{270}" width="12.5" height="15" fill="#141414" stroke="none"/><rect x="{302.5+i*25}" y="285" width="12.5" height="15" fill="#141414" stroke="none"/>' for i in range(4))
    s+=man(150,190,"happy","#2F6BFF")+legs(150,342,10)
    s+=man(530,190,"happy","#FF8C42")+legs(530,342,10)
    s+=scaled(man(0,0,"happy","#8C8C96")+legs(0,152,10),390,200,0.7)
    s+='<rect x="40" y="60" width="130" height="90" fill="#fff" stroke-width="3"/>'+"".join(f'<rect x="{46+c*18}" y="{82+r*16}" width="14" height="12" fill="{"#FF3B30" if (r,c)==(1,3) else "none"}" stroke-width="1.5"/>' for r in range(4) for c in range(7))+'<rect x="40" y="60" width="130" height="18" fill="#FF3B30" stroke-width="3"/>'
    save(OUT,"lonely-same-table-every-week",s)

@d2
def liar_says_gets_you_to_morning(OUT):
    # The black nights: the habit doesn't get you to morning. Morning comes anyway
    s=grass(floor(head(W,H,"#1F2A5A"),"#fff"),"#3D5A4C")+stars([(70,60),(300,36),(160,110)])
    s+='<path d="M250,384 A80,80 0 0 1 410,384 Z" fill="#FFB35A"/>'+''.join(f'<path d="M{330+c*100},{384-s_*100} l{c*24},{-s_*24}" stroke="#FFB35A" stroke-width="5"/>' for c,s_ in [(-0.7,0.7),(0,1),(0.7,0.7)])
    s+=house(face="flat",win="#BFE3FF",cid="gm")
    s+=soy(220,410,1.3,"smug","point",crumb=True)
    s+=say(24,36,"This is what gets\nyou to morning.",210,196)
    save(OUT,"liar-says-gets-you-to-morning",s)

# ---- batch 2: the other long stretches ----
@d2
def liar_says_nobody_on_the_other_side(OUT):
    s=grass(floor(head(W,H,"#1F2A5A"),"#fff"),"#3D5A4C")+moon(380,56,16)+stars([(70,60),(300,36)])
    s+=house(face="blank",win="#BFE3FF",cid="no")
    hx,hy=hand(230,410,1.3)
    s+=soy(230,410,1.3,"smug","point",crumb=True)+phone_in(hx+14,hy-18,-12,glow="#FFB3C7")+heart(hx+10,hy-30,0.55)
    s+=say(24,36,"Nobody's on the\nother side.",210,196)
    save(OUT,"liar-says-nobody-on-the-other-side",s)

@d2
def paid_voice_letter_at_the_table(OUT):
    s=floor(head(W,H,"#FFE0B5"))+window(460,50,140,100,"#1F2A5A")+moon(560,76,10)
    s+=table(160,300,340)+'<path d="M300,250 L330,206 L370,206 L376,250 Z" fill="#FFD23F" stroke-width="3"/><line x1="336" y1="250" x2="336" y2="300" stroke-width="4"/>'
    s+=man(250,190,"flat","#2F6BFF")
    s+='<rect x="380" y="282" width="80" height="16" fill="#fff" transform="rotate(-6 420 290)"/><path d="M388,286 l60,-6 M390,292 l40,-4" stroke-width="1.5" transform="rotate(-6 420 290)"/>'
    s+=arm([(270,250),(330,276),(386,284)])+'<path d="M386,284 l18,-14" stroke="#2F6BFF" stroke-width="4"/>'
    s+='<rect x="520" y="372" width="70" height="38" fill="#B0B0B0"/><rect x="540" y="352" width="22" height="20" rx="3" fill="#141414"/>'
    save(OUT,"paid-voice-letter-at-the-table",s)

@d2
def liar_says_keeping_quiet_is_kind(OUT):
    s=grass(floor(head(W,H,"#FFD6A5")),"#B5D98A")
    s+=house(face="flat",win="#FFF3B0",cid="kq")
    s+='<path d="M370,400 L370,250 M310,250 L430,250 M310,250 L292,300 L328,300 Z M430,250 L412,290 L448,290 Z" fill="#B0B0B0" stroke-width="3"/><path d="M292,300 Q310,312 328,300 M412,290 Q430,302 448,290" fill="#B0B0B0" stroke-width="3"/><path d="M350,400 L390,400" stroke-width="5"/>'
    s+=soy(200,410,1.3,"smug","point",crumb=True)
    s+=say(24,36,"Keeping quiet is\nthe kind thing.",190,196)
    save(OUT,"liar-says-keeping-quiet-is-kind",s)

@d2
def first_weeks_driver_light_on(OUT):
    s=floor(head(W,H,"#1F2A5A"),"#fff")+moon(600,56,16)+stars([(80,50),(260,40)])
    s+='<rect x="120" y="90" width="440" height="300" rx="20" fill="#FF3B30"/><rect x="150" y="120" width="380" height="230" rx="10" fill="#FFF3B0"/>'
    s+='<path d="M150,120 L230,120 L220,350 L150,350 Z" fill="#7FA8D8" stroke-width="3"/>'
    s+='<rect x="380" y="250" width="140" height="40" rx="8" fill="#7FA8D8"/>'
    x,y=330,190
    s+=man(x,y,"flat","#6BCB77")+arm([(x+18,y+60),(x+56,y+40),(x+48,y+20)])+'<circle cx="378" cy="206" r="10" fill="#fff" stroke-width="3"/><path d="M378,206 l0,-6 M378,206 l5,2" stroke-width="2"/>'
    s+='<path d="M440,130 l0,20 M424,150 L456,150 L450,170 L430,170 Z" fill="#FFD23F" stroke-width="3"/><path d="M420,180 l-10,10 M460,180 l10,10" stroke="#FFD23F" stroke-width="3"/>'
    s+='<circle cx="200" cy="390" r="24" fill="#141414"/><circle cx="480" cy="390" r="24" fill="#141414"/>'
    save(OUT,"first-weeks-driver-light-on",s)

@d2
def cold_bed_tell_her_in_daylight(OUT):
    s=floor(head(W,H,"#BFE3FF"))+sun(600,60,22)
    s+='<rect x="30" y="330" width="620" height="80" fill="#C9A27A" stroke="none"/><line x1="30" y1="330" x2="650" y2="330" stroke-width="3"/>'
    s+='<path d="M200,330 L200,250 M480,330 L480,250" stroke-width="0"/>'
    s+=man(250,180,"flat","#2F6BFF")+legs(250,332,8)+woman(430,180,"#FF8FB1",face="flat")+legs(430,332,8)
    s+=arm([(268,240),(300,250)])+'<rect x="296" y="236" width="20" height="24" rx="3" fill="#fff"/><rect x="380" y="236" width="20" height="24" rx="3" fill="#FF8C42"/>'+arm([(412,240),(394,248)])
    save(OUT,"cold-bed-tell-her-in-daylight",s)

@d2
def line_a_child_can_come(OUT):
    s=floor(head(W,H,"#FFF3B0"))+sun(80,60,20)
    s+=man(300,170,"happy","#2F6BFF")+legs(300,322,12)+child(380,250,"happy","#FF8C42")
    s+=arm([(316,230),(352,276),(372,284)])
    s+=woman(470,170,"#FF8FB1",face="happy")+legs(470,322,12)+arm([(452,230),(410,276),(392,282)])
    save(OUT,"line-a-child-can-come",s)

@d2
def chase_the_tally(OUT):
    s=floor(head(W,H,"#E6DCF5"))
    s+='<rect x="60" y="60" width="360" height="200" fill="#fff" stroke-width="3"/>'
    for g in range(7):
        x0=80+g*48
        s+="".join(f'<line x1="{x0+i*8}" y1="90" x2="{x0+i*8}" y2="140" stroke-width="3"/>' for i in range(4))+f'<line x1="{x0-4}" y1="136" x2="{x0+30}" y2="94" stroke-width="3"/>'
    for g in range(5):
        x0=80+g*48
        s+="".join(f'<line x1="{x0+i*8}" y1="170" x2="{x0+i*8}" y2="220" stroke-width="3"/>' for i in range(4))+f'<line x1="{x0-4}" y1="216" x2="{x0+30}" y2="174" stroke-width="3"/>'
    s+=man(520,190,"blank","#8C8C96")+legs(520,342,10)
    s+='<path d="M560,140 C590,110 640,120 630,150 C650,170 610,190 590,170" fill="#fff" stroke-width="3"/><text x="602" y="162" font-family="Arial" font-weight="bold" font-size="30" fill="#141414" stroke="none">?</text>'
    s+=arm([(500,250),(450,200)])+'<line x1="450" y1="200" x2="420" y2="180" stroke="#141414" stroke-width="4"/>'
    save(OUT,"chase-the-tally",s)

@d2
def look_first_and_second(OUT):
    # The first look and the second: a grown woman walks past in a store; one man notices and moves on, the other twists to stare
    s=floor(head(W,H,"#FFE0B5"))
    s+='<line x1="340" y1="40" x2="340" y2="410" stroke-width="3" stroke-dasharray="10 8"/>'
    def cart(x): return f'<path d="M{x},300 L{x+80},300 L{x+70},350 L{x+10},350 Z" fill="none" stroke-width="4"/><circle cx="{x+16}" cy="364" r="8" fill="#141414"/><circle cx="{x+64}" cy="364" r="8" fill="#141414"/><path d="M{x+80},300 l14,-20" stroke-width="4"/>'
    def bag(back=False):
        # a shoulder bag on a strap: she is a grown woman out shopping
        x0=34 if back else -52
        return f'<path d="M{-12 if back else 12},40 L{48 if back else -34},120" stroke-width="4"/><rect x="{x0}" y="114" width="34" height="28" rx="6" fill="#FF5A5F"/>'
    def her(back=False): return woman(0,0,"#7FD8BE",face="flat",back=back)+legs(0,152,10)+bag(back)
    s+=man(100,180,"flat","#2F6BFF")+legs(100,332,12)+cart(122)+scaled(her(),278,190,0.92)
    s+='<path d="M150,150 l50,0" stroke-width="3"/>'
    s+=f'<g transform="rotate(24 440 330)">{man(440,180,"blank","#2F6BFF")}</g>'+legs(450,332,12)+cart(352)
    s+=scaled(her(True),594,190,0.92)
    s+='<path d="M480,140 q46,-40 80,6" fill="none" stroke-width="3" stroke-dasharray="6 6"/>'
    save(OUT,"look-second-glance",s)

@d2
def parents_ten_minute_car_ride(OUT):
    s=head(W,H,"#BFE3FF")+sun(600,50,20)
    s+='<rect x="30" y="360" width="620" height="50" fill="#5A5A66" stroke="none"/><path d="M60,385 l40,0 M180,385 l40,0 M300,385 l40,0 M420,385 l40,0 M540,385 l40,0" stroke="#fff" stroke-width="4"/>'
    s+='<path d="M120,330 L170,220 L470,210 L540,290 L600,300 L600,350 L120,350 Z" fill="#2F6BFF"/>'
    s+='<path d="M190,230 L310,226 L310,300 L170,300 Z" fill="#BFE3FF"/><path d="M330,226 L460,222 L520,300 L330,300 Z" fill="#BFE3FF"/>'
    s+=f'<g clip-path="url(#cw)"></g>'
    s+=scaled(man(0,0,"flat","#FF8C42"),250,268,0.55)+scaled(man(0,0,"flat","#6BCB77"),410,262,0.68)
    s+='<circle cx="460" cy="290" r="18" fill="none" stroke-width="5"/>'
    s+='<circle cx="200" cy="350" r="28" fill="#141414"/><circle cx="520" cy="350" r="28" fill="#141414"/>'
    save(OUT,"parents-ten-minute-car-ride",s)

@d2
def final_step_name_a_benefit(OUT):
    s=floor(head(W,H,"#FFF3B0"))
    s+='<line x1="340" y1="120" x2="340" y2="400" stroke-width="8"/><path d="M290,400 L390,400" stroke-width="8"/><path d="M180,140 L500,140" stroke-width="6"/>'
    s+='<path d="M180,140 L140,240 M180,140 L220,240 M500,140 L460,190 M500,140 L540,190" stroke-width="2.5"/>'
    s+='<path d="M120,240 Q180,280 240,240 Z" fill="#FFD23F"/><path d="M440,190 Q500,230 560,190 Z" fill="#FFD23F"/>'
    s+=''.join(f'<rect x="{130+i*24}" y="{196+(i%2)*6}" width="20" height="40" rx="4" fill="#FF8C42" stroke-width="2.5"/>' for i in range(4))
    s+='<path d="M490,176 l-6,-12 M504,172 l0,-14 M518,176 l6,-12" stroke-width="0"/>'
    s+='<text x="486" y="176" font-family="Arial" font-weight="bold" font-size="34" fill="#141414" stroke="none">?</text>'
    save(OUT,"final-step-name-a-benefit",s)

@d2
def in_bed_hour_two_lamp(OUT):
    s=floor(head(W,H,"#1F2A5A"),"#fff")+window(80,60,110,90,"#14193A")+moon(160,84,10)
    s+='<rect x="30" y="40" width="620" height="370" fill="#3E4256" stroke="none" opacity="0.4"/>'
    s+='<path d="M460,400 L460,170 M420,170 L500,170 L486,130 L434,130 Z" fill="#FFD23F" stroke="#fff" stroke-width="5"/><path d="M420,170 L340,410 L600,410 L500,170 Z" fill="#FFF3B0" opacity="0.3" stroke="none"/>'
    s+='<rect x="250" y="290" width="160" height="40" rx="10" fill="#B5735A"/><rect x="250" y="220" width="30" height="110" rx="10" fill="#B5735A"/><path d="M270,330 L270,400 M400,330 L400,400" stroke="#fff" stroke-width="5"/>'
    s+=man(330,220,"flat","#2F6BFF")
    s+='<path d="M330,272 L300,286 L330,300 L360,286 Z" fill="#fff" stroke-width="3"/><path d="M330,272 L330,300" stroke-width="2"/>'
    s+=arm([(316,280),(304,286)])+arm([(346,280),(356,286)])
    save(OUT,"in-bed-hour-two-lamp",s)

@d2
def worlds_lies_the_menu_written_for_you(OUT):
    s=floor(head(W,H,"#FFD6A5"))
    s+=table(80,300,300)
    s+=man(160,190,"blank","#2F6BFF")
    s+=man(520,140,"flat","#141414").replace('fill="#141414"/>','fill="#2B2B33"/>',1)+legs(520,292,8)+'<path d="M512,186 l8,8 l8,-8 Z" fill="#FF3B30"/>'
    s+='<g transform="rotate(-8 330 230)"><rect x="280" y="150" width="110" height="150" rx="6" fill="#FFF6E5" stroke-width="4"/>'
    s+=''.join(f'<rect x="{296+c*44}" y="{166+r*42}" width="22" height="34" rx="4" fill="#141414"/><rect x="{299+c*44}" y="{171+r*42}" width="16" height="24" fill="#BFE3FF" stroke="none"/>' for r in range(3) for c in range(2))+'</g>'
    s+=arm([(500,210),(400,224)])
    save(OUT,"worlds-lies-the-menu-written-for-you",s)

@d2
def just_once_no_through_the_door(OUT):
    s=floor(head(W,H,"#9AD0FF"))+sun(600,56,20)
    s+='<path d="M30,410 L30,110 L360,110 L360,410 Z" fill="#FFF6E5" stroke="none"/><line x1="360" y1="110" x2="360" y2="410"/>'
    s+='<rect x="300" y="230" width="60" height="180" fill="#9C6B3C"/><circle cx="310" cy="320" r="4" fill="#FFD23F"/>'
    s+=man(200,190,"flat","#2F6BFF")+legs(200,342,12)+arm([(220,250),(270,230),(296,210)])
    s+='<rect x="360" y="384" width="290" height="26" fill="#7FD8BE" stroke="none"/>'
    s+=monster(440,404,"bang",0.85,stink=True)+'<path d="M396,350 l-14,-6 M394,370 l-16,0" stroke-width="3"/>'
    s+='<rect x="488" y="378" width="34" height="26" rx="4" fill="#C97B5A"/><path d="M498,378 q7,-10 14,0" fill="none" stroke-width="3"/>'
    save(OUT,"just-once-no-through-the-door",s)

@d2
def hookup_breakfast_for_good(OUT):
    s=floor(head(W,H,"#FFF3B0"))+window(270,40,140,100,"#BFE3FF")+sun(340,90,14)
    s+=table(150,290,380)
    s+=man(230,180,"squeeze","#2F6BFF")+sweat(270,160)+sweat(188,176)
    s+=woman(450,180,"#FF8FB1",face="happy")
    s+='<ellipse cx="300" cy="286" rx="34" ry="8" fill="#fff"/><ellipse cx="300" cy="282" rx="12" ry="6" fill="#FFD23F" stroke-width="2"/><ellipse cx="400" cy="286" rx="34" ry="8" fill="#fff"/><ellipse cx="400" cy="282" rx="12" ry="6" fill="#FFD23F" stroke-width="2"/>'
    s+=ring(450,250,8)+arm([(428,240),(446,250)])
    save(OUT,"hookup-breakfast-for-good",s)

@d2
def harder_prayed_ten_years(OUT):
    s=floor(head(W,H,"#1F2A5A"),"#fff")
    s+='<path d="M30,410 L30,60 L650,60 L650,410 Z" fill="#3E4256" stroke="none"/><line x1="30" y1="200" x2="650" y2="200" stroke="#fff" stroke-width="5"/>'
    s+='<rect x="380" y="90" width="120" height="110" fill="#5A3E2B"/>'+monster(440,198,"bang",0.8,stink=False)+'<path d="M370,120 l-14,-6 M370,150 l-18,0 M510,120 l14,-6 M510,150 l18,0" stroke="#fff" stroke-width="3"/>'
    s+=bed(80,330,300,"#5C7AEA")+'<path d="M96,336 L364,336 L364,372 L96,372 Z" fill="#5C7AEA"/>'
    x,y=440,300
    s+=f'<circle cx="{x}" cy="{y}" r="30" fill="#fff"/>'+f'<path d="M{x-12},{y-4} q5,4 10,0 M{x+4},{y-4} q5,4 10,0" stroke-width="3"/>'
    s+=f'<path d="M{x-16},{y+28} C{x-30},{y+50} {x-30},{y+90} {x-16},{y+100} L{x+20},{y+100} C{x+30},{y+80} {x+28},{y+50} {x+14},{y+28} Z" fill="#2F6BFF"/><path d="M{x-16},{y+100} L{x+40},{y+108} L{x+40},{y+110}" stroke-width="5"/>'
    s+=f'<path d="M{x+10},{y+50} L{x-30},{y+40} L{x-40},{y+30}" stroke-width="5"/><path d="M{x-44},{y+20} l6,14 l6,-12 Z" fill="#fff" stroke-width="3"/>'
    save(OUT,"harder-prayed-ten-years",s)

if __name__=="__main__":
    only=sys.argv[2:]
    for k,f in D2.items():
        if not only or k in only: f(sys.argv[1])
