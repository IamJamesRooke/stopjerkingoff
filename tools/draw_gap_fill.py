# Drawings for the longest imageless stretches left in the book (James 12-06: "too much text = usually time to insert
# another image -- images are cheap"). No words except the sleep z's.
# Usage: python3 tools/draw_gap_fill.py images/illustrations/ [names...]
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_devil_v3 import *

W,H=680,440
def save(OUT,name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)
def coin(x,y,r=12): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFD23F" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{r*0.55}" fill="none" stroke-width="2"/>'
def arm(pts,col=INK,w=5): return f'<path d="M'+" L".join(f"{a},{b}" for a,b in pts)+f'" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
def zs(x,y): return f'<text x="{x}" y="{y}" font-family="Arial" font-weight="bold" font-size="30" fill="#141414" stroke="none">z</text><text x="{x+22}" y="{y-24}" font-family="Arial" font-weight="bold" font-size="24" fill="#141414" stroke="none">z</text>'

D={}
def d(f): D[f.__name__.replace("_","-")]=f; return f

@d
def mirror_the_customer(OUT):
    # The One-Way Mirror, "He's the customer": every click flies off as a coin to the factory that makes the next one
    s=floor(head(W,H,"#D6E4F0"))
    s+='<rect x="60" y="300" width="150" height="14" rx="5" fill="#9C6B3C"/><line x1="80" y1="314" x2="80" y2="410"/><line x1="190" y1="314" x2="190" y2="410"/>'
    s+=man(110,200,"blank","#6BCB77")+'<path d="M106,352 L96,410 M124,352 L140,410"/>'
    s+='<rect x="130" y="244" width="78" height="56" rx="4" fill="#8C8C96"/><rect x="138" y="250" width="62" height="44" fill="#BFE3FF" stroke="none"/><rect x="120" y="296" width="98" height="8" rx="3" fill="#6B6B72"/>'
    s+=arm([(128,260),(150,282)])
    for i,t in enumerate([0.12,0.3,0.48,0.66,0.84]):
        x=210+t*240; y=230-math.sin(t*math.pi)*130
        s+=coin(x,y)
    s+='<path d="M222,214 Q330,60 440,190" fill="none" stroke-width="2.5" stroke-dasharray="8 8"/>'
    s+='<path d="M450,410 L450,220 L500,250 L500,220 L550,250 L550,220 L600,250 L600,410 Z" fill="#8C8C96"/><rect x="610" y="140" width="30" height="270" fill="#6B6B72"/>'
    s+='<circle cx="628" cy="112" r="18" fill="#B0B0B0" stroke-width="3"/><circle cx="604" cy="84" r="22" fill="#C8C8C8" stroke-width="3"/><circle cx="636" cy="58" r="16" fill="#D8D8D8" stroke-width="3"/>'
    s+='<rect x="474" y="290" width="40" height="30" fill="#FFD23F"/><rect x="536" y="290" width="40" height="30" fill="#FFD23F"/><rect x="500" y="350" width="40" height="60" fill="#3E2E22"/>'
    s+='<rect x="430" y="392" width="230" height="14" rx="7" fill="#6B6B72"/>'+reel(626,370,18)+reel(586,370,18)
    save(OUT,"mirror-the-customer",s)

@d
def parents_hook_in_the_phone(OUT):
    # Parents: the stranger who asks for a picture is a hooded man fishing with a heart for bait
    s=floor(head(W,H,"#FFE0B5"))
    s+=child(150,250,"happy","#FF8C42")
    s+='<rect x="250" y="150" width="170" height="250" rx="22" fill="#141414"/><rect x="264" y="172" width="142" height="206" rx="6" fill="#BFE3FF" stroke="none"/>'
    s+='<path transform="translate(335,250)" d="M0,10 C-20,-14 -40,4 -24,20 L0,40 L24,20 C40,4 20,-14 0,10 Z" fill="#FF8FB1" stroke-width="3.5"/>'
    s+='<path d="M335,262 L335,250 M335,296 q0,14 -12,14 q-10,0 -10,-10" stroke-width="4" fill="none"/>'
    s+='<line x1="335" y1="60" x2="335" y2="262" stroke-width="2"/>'
    s+='<path d="M335,60 L520,110" stroke="#9C6B3C" stroke-width="7"/>'
    s+='<path d="M490,410 L496,200 Q540,150 584,200 L590,410 Z" fill="#5A5A66"/><ellipse cx="540" cy="222" rx="30" ry="34" fill="#141414"/><circle cx="530" cy="220" r="3.5" fill="#fff" stroke="none"/><circle cx="550" cy="220" r="3.5" fill="#fff" stroke="none"/>'
    s+=arm([(510,250),(518,112)],"#5A5A66",12)
    s+=arm([(200,330),(250,300)])
    save(OUT,"parents-hook-in-the-phone",s)

@d
def first_weeks_loud_whiny_quiet(OUT):
    # The First Weeks: like a toddler at bedtime, loud, then whiny, then quiet
    s=floor(head(W,H,"#C3A6FF"))
    s+='<line x1="230" y1="40" x2="230" y2="410" stroke-width="3" stroke-dasharray="10 8"/><line x1="450" y1="40" x2="450" y2="410" stroke-width="3" stroke-dasharray="10 8"/>'
    s+=monster(120,380,"bang",1.4,stink=False)+'<path d="M40,250 l-16,-12 M36,290 l-20,0 M200,250 l16,-12 M204,290 l20,0" stroke-width="4"/>'
    s+=monster(340,380,"dangle",1.0,stink=False)+'<path d="M300,330 q-10,10 -2,20 M384,330 q10,10 2,20" stroke="#4FB3FF" stroke-width="3"/>'
    s+=f'<ellipse cx="560" cy="380" rx="80" ry="22" fill="#7FA8D8"/><path d="M520,372 C520,340 600,336 604,370 Z" fill="{LIME}"/><path d="M540,358 q6,4 12,0 M566,356 q6,4 12,0" stroke-width="3"/><path d="M490,378 C520,350 620,350 640,378 L640,392 L490,392 Z" fill="#9AC0E8"/>'
    s+=zs(600,310)
    save(OUT,"first-weeks-loud-whiny-quiet",s)

@d
def final_step_said_out_loud(OUT):
    # The Final Step: on his feet in the morning, saying it out loud
    s=floor(head(W,H,"#FFF3B0"))
    s+=window(470,80,150,130,"#BFE3FF")+sun(545,120,18)
    s+='<path d="M470,210 L360,410 L620,410 L620,210 Z" fill="#FFE68A" stroke="none" opacity="0.6"/>'
    s+=man(300,170,"flat","#2F6BFF")+'<path d="M296,322 L278,410 M314,322 L332,410"/>'
    s+='<circle cx="300" cy="170" r="34" fill="#fff"/>'+dot(292,162,3.6)+dot(310,162,3.6)+'<ellipse cx="302" cy="186" rx="8" ry="9" fill="#141414"/>'
    s+=arm([(286,232),(300,250),(318,246)])+arm([(316,226),(352,200),(360,170)])
    s+='<path d="M348,150 l16,-10 M352,174 l20,0 M348,196 l16,10" stroke-width="4"/>'
    s+=plate(170,402)
    save(OUT,"final-step-said-out-loud",s)

@d
def button_not_my_son(OUT):
    # The Button: hardly a man in the trap wants his son in it
    s=head(W,H,"#BFE3FF")+sun(600,60,26)
    s+='<path d="M30,330 L250,330 Q260,410 380,410 Q500,410 510,330 L650,330 L650,410 L30,410 Z" fill="#9BC77A" stroke="none"/>'
    s+='<path d="M250,330 Q260,420 380,420 Q500,420 510,330 Z" fill="#5A3E2B"/>'
    s+='<line x1="30" y1="330" x2="250" y2="330"/><line x1="510" y1="330" x2="650" y2="330"/>'
    s+=man(380,300,"flat","#2F6BFF")+'<path d="M262,372 Q300,360 340,372 Q380,384 420,372 Q460,360 498,372 L506,440 L254,440 Z" fill="#5A3E2B"/>'
    s+='<circle cx="380" cy="300" r="34" fill="#fff"/><path d="M366,290 l8,4 M398,290 l-8,4" stroke-width="3"/>'+dot(370,298,3.4)+dot(392,298,3.4)+'<path d="M370,320 q10,-8 20,0" stroke-width="3.5"/>'
    s+=arm([(404,340),(450,290),(470,250)])+'<path d="M460,240 l-6,-16 M470,236 l0,-18 M480,240 l6,-16" stroke-width="5" stroke-linecap="round"/>'
    s+=phone(220,304,24,38,-20)+'<path d="M206,300 l-10,-8 M232,290 l0,-12 M256,300 l10,-8" stroke="#FFD23F" stroke-width="3"/>'
    s+=child(120,226,"flat","#FF8C42")
    s+='<path d="M60,280 l-20,0 M64,300 l-24,0" stroke-width="3"/>'
    save(OUT,"button-not-my-son",s)

@d
def never_marry_picture_of_dinner(OUT):
    # If You Never Marry: a man can stare at a picture of dinner for thirty years and stay hungry
    s=floor(head(W,H,"#1F2A5A"),"#fff")+moon(600,60,18)+stars([(80,50),(300,40),(480,70)])
    s+=couch(150,280,380,"#7FA8D8")
    s+=man(340,210,"flat","#8C8C96")+'<path d="M336,362 L330,410 M354,362 L362,410" stroke="#fff"/>'
    s+='<circle cx="340" cy="210" r="34" fill="#fff"/>'+dot(332,204,3.4)+dot(350,204,3.4)+'<path d="M330,226 q10,6 20,0" stroke-width="3"/>'
    s+='<rect x="380" y="170" width="74" height="120" rx="12" fill="#141414"/><rect x="388" y="182" width="58" height="96" rx="4" fill="#BFE3FF" stroke="none"/>'
    s+='<path d="M398,236 Q417,206 436,236 Z" fill="#E8A13A" stroke-width="2.5"/><rect x="398" y="236" width="38" height="8" fill="#6BCB77" stroke-width="2"/><rect x="398" y="244" width="38" height="10" fill="#8C4A2B" stroke-width="2"/><path d="M398,254 L436,254 L432,262 L402,262 Z" fill="#E8A13A" stroke-width="2.5"/>'
    s+=arm([(352,270),(380,250)])+arm([(326,270),(360,230),(390,226)])+'<path d="M390,226 L408,214 M392,230 L412,220 M394,234 L414,226" stroke="#B0B0B0" stroke-width="3"/>'
    s+='<path d="M300,320 q-10,6 0,12 q10,6 0,12 M284,320 q-10,6 0,12 q10,6 0,12" stroke="#fff" stroke-width="3"/>'
    save(OUT,"never-marry-picture-of-dinner",s)

@d
def all_in_burnt_eggs(OUT):
    # All In: an ordinary morning years from now. Burnt eggs, her hair squashed on one side, both laughing
    s=floor(head(W,H,"#FFF3B0"))+window(500,60,130,110,"#BFE3FF")
    s+=table(150,300,380)
    s+=man(240,190,"happy","#2F6BFF")
    s+=woman(440,190,"#FF8FB1",face="happy")+'<path d="M404,170 C396,150 416,150 418,160" fill="#141414" stroke-width="3"/><path d="M470,176 l18,-18 l6,14" fill="none" stroke-width="4"/>'
    s+='<ellipse cx="340" cy="296" rx="50" ry="10" fill="#555"/><rect x="390" y="290" width="60" height="8" rx="3" fill="#333"/><ellipse cx="326" cy="292" rx="16" ry="7" fill="#141414"/><ellipse cx="354" cy="292" rx="16" ry="7" fill="#141414"/>'
    s+='<path d="M326,280 c-8,-10 8,-16 0,-28 M354,280 c-8,-10 8,-16 0,-28" stroke="#8C8C8C" stroke-width="3.5"/>'
    s+='<path d="M200,170 l-14,-8 M196,192 l-16,0 M480,140 l14,-10" stroke-width="3"/>'
    s+='<rect x="190" y="276" width="22" height="24" rx="4" fill="#fff"/><rect x="470" y="276" width="22" height="24" rx="4" fill="#fff"/>'
    save(OUT,"all-in-burnt-eggs",s)

@d
def good_news_he_shrivels(OUT):
    # Good News, Twice: stop carrying the plate and the pest shrivels fast
    s=floor(head(W,H,"#C9E7A7"))
    s+=monster(130,400,"bang",1.4,stink=False)
    s+=monster(350,400,"dangle",0.9,stink=False)
    s+=monster(530,402,"dangle",0.45,stink=False)
    s+='<path d="M230,330 l30,0 l-8,-8 M260,330 l-8,8 M430,350 l30,0 l-8,-8 M460,350 l-8,8" stroke-width="4" fill="none"/>'
    s+=plate(610,404)+'<path d="M586,370 q4,-6 8,0 M620,364 q4,-6 8,0" stroke-width="2"/>'
    save(OUT,"good-news-he-shrivels",s)

@d
def wife_coffee_with_a_friend(OUT):
    # Advice to Non-Users: get support of your own, someone wise who's yours and not his
    s=floor(head(W,H,"#FFE0B5"))+window(270,50,140,110,"#BFE3FF")
    s+='<ellipse cx="340" cy="300" rx="130" ry="18" fill="#9C6B3C"/><line x1="340" y1="318" x2="340" y2="410" stroke-width="6"/><path d="M300,410 L380,410" stroke-width="6"/>'
    s+=woman(200,180,"#7FD8BE",face="flat")+woman(480,180,"#FF8FB1",hair="#8C4A2B",face="happy")
    s+='<rect x="276" y="270" width="26" height="28" rx="4" fill="#fff"/><path d="M302,278 q10,0 10,8 q0,8 -10,8" fill="none" stroke-width="3"/><rect x="384" y="270" width="26" height="28" rx="4" fill="#FF8C42"/>'
    s+='<path d="M286,262 c-4,-6 4,-10 0,-16 M394,262 c-4,-6 4,-10 0,-16" stroke="#8C8C8C" stroke-width="2.5"/>'
    s+=arm([(456,250),(330,250),(240,262)])
    s+='<path d="M154,176 l-12,-4 M154,192 l-14,4" stroke-width="3"/>'
    save(OUT,"wife-coffee-with-a-friend",s)

if __name__=="__main__":
    only=sys.argv[2:]
    for k,f in D.items():
        if not only or k in only: f(sys.argv[1])
