# One-off 2026-12-06: enlarges lettering in drawings to at least 4% of width (27 px on 680). Edits the committed SVGs in place.
# Usage: python3 tools/lettering/fix_all.py OUTDIR/ [names]
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from fx import D
OUT=sys.argv[1]; ONLY=sys.argv[2:]
T=27
FONT='font-family="Arial"'
def T_(x,y,t,size=T,fill="#141414",anchor="middle",extra=""):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {FONT} font-weight="bold" font-size="{size}" fill="{fill}" stroke="none"{extra}>{t}</text>'
fixes={}
def fix(f): fixes[f.__name__.replace("_","-")]=f; return f

@fix
def worlds_lies_same_film():
    d=D("worlds-lies-same-film")
    d.rep(0,f'<text x="340" y="50" text-anchor="middle" {FONT} font-weight="bold" font-size="30" fill="#141414" stroke="none">SAME FILM. <tspan fill="#FF3B30">BIGGER SCREEN.</tspan></text>').rep(1,"")
    d.wrap([2,3,4,5,6],"translate(0,70)")
    d.rep(7,'<circle cx="188" cy="322" r="6" fill="#fff"/>').rep(8,'<circle cx="204" cy="304" r="9" fill="#fff"/>')
    d.a(9,transform="translate(180,190) scale(1.55,1.78) translate(-175,-172)",vector_effect="non-scaling-stroke")
    d.rep(10,'<rect x="104" y="112" width="152" height="142" rx="8" fill="#3E4256"/>')
    d.rep(11,T_(180,144,"&#9733; NOW",fill="#FFD23F")+T_(180,176,"SHOWING",fill="#FFD23F"))
    d.rep(12,T_(180,214,"not your",fill="#fff")+T_(180,246,"wife",fill="#fff"))
    d.rep(13,T_(272,388,"in your")).rep(14,T_(272,420,"head"))
    d.a(15,x="388")
    d.rep(18,T_(525,212,"&#9733; NOW",fill="#FFD23F")+T_(525,246,"SHOWING",fill="#FFD23F"))
    d.rep(19,T_(525,298,"not your",fill="#fff")+T_(525,332,"wife",fill="#fff"))
    d.rep(21,T_(525,118,"on the screen"))
    d.save(OUT)

@fix
def believed_the_chatter():
    d=D("believed-the-chatter")
    d.rep(9,'<ellipse cx="178" cy="122" rx="148" ry="30" fill="#fff"/>').rep(10,T_(178,131,"How was your day?"))
    d.a(11,font_size=T)
    d.rep(23,'<ellipse cx="470" cy="118" rx="90" ry="30" fill="#fff"/>').rep(24,T_(470,127,"SALE #47",fill="#FF3B30"))
    d.a(25,font_size=T)
    d.save(OUT)

@fix
def egg_you_are_that_bird():
    d=D("egg-you-are-that-bird")
    d.rep(16,T_(74,338,"brr",fill="#2F6BFF"))
    d.rep(17,T_(230,422,"the plaster egg")).rep(18,T_(64,422,"her own"))
    d.rep(43,T_(450,422,"the screen")).rep(44,T_(600,422,"real life")).rep(45,T_(626,240,"hi?"))
    d.save(OUT)

@fix
def feels_good_quiet_machine():
    d=D("feels-good-quiet-machine")
    d.a(2,font_size=T,y="152").a(3,font_size=T,y="184")
    d.a(6,font_size="27",y="275")
    d.rep(31,'<rect x="415" y="70" width="220" height="86" rx="10" fill="#fff"/>')
    d.a(32,font_size=T,y="104").a(33,font_size=T,y="140")
    d.save(OUT)

@fix
def may_as_well():
    d=D("may-as-well")
    d.rep(3,'<rect x="128" y="124" width="254" height="104" rx="8" fill="#fff" transform="rotate(-6 255 180)"/>')
    d.rep(4,T_(255,170,"MAY AS WELL!",size=30,extra=' transform="rotate(-6 255 180)"'))
    d.rep(5,T_(255,210,"(you ruined it!)",extra=' transform="rotate(-6 255 180)"'))
    d.a(2,y2="228")
    d.save(OUT)

@fix
def stolen_cartoons():
    d=D("stolen-cartoons")
    d.rep(14,T_(186,106,"BOING!",fill="#FF3B30",extra=' transform="rotate(-6 186 106)"'))
    d.save(OUT)

def bubble(x,y,w,h,tx,ty):
    cx=x+w/2
    return (f'<path d="M{cx-12},{y+h-4} L{tx},{ty} L{cx+12},{y+h-4} Z" fill="#fff" stroke-width="3"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(24,h/2)}" fill="#fff" stroke-width="3"/>'
            f'<path d="M{cx-11},{y+h-1.5} L{cx+11},{y+h-1.5}" stroke="#fff" stroke-width="5"/>')

@fix
def feels_good_question_at_the_peak():
    d=D("feels-good-question-at-the-peak")
    d.rep(23,bubble(34,120,190,92,100,280)).rep(24,"").rep(25,"")
    d.rep(26,T_(129,158,"Why would I")).rep(27,T_(129,192,"ever quit?"))
    d.save(OUT)

@fix
def first_touch_free_sample():
    d=D("first-touch-free-sample")
    d.rep(18,'<rect x="48" y="268" width="144" height="76" rx="4" fill="#D9A066"/>')
    d.rep(19,T_(120,301,"FREE")).rep(20,T_(120,333,"SAMPLE"))
    d.rep(23,bubble(56,52,236,48,262,190)).rep(24,"").rep(25,"").rep(26,T_(174,85,"First one's free!"))
    d.save(OUT)

@fix
def voice_caught_at_the_window():
    d=D("voice-caught-at-the-window")
    d.rep(19,bubble(28,62,246,48,190,170)).rep(20,"").rep(21,"").rep(22,T_(151,95,"You've earned it."))
    d.save(OUT)

@fix
def sorry_hide_the_keys():
    d=D("sorry-hide-the-keys")
    d.rep(22,bubble(226,34,244,94,238,150)).rep(23,"").rep(24,"")
    d.rep(25,T_(348,72,"Saturday I'll feel")).rep(26,T_(348,106,"terrible!"))
    d.save(OUT)

@fix
def one_way_mirror_door_open():
    d=D("one-way-mirror-door-open")
    d.rep(28,'<rect x="536" y="26" width="92" height="38" rx="6" fill="#3DBE6B" stroke-width="3.5"/>').rep(29,T_(582,55,"EXIT",fill="#fff"))
    d.rep(32,'<rect x="16" y="18" width="396" height="54" rx="27" fill="#fff" stroke-width="3"/>').rep(33,T_(214,54,"The door was never locked."))
    d.save(OUT)

@fix
def feels_good_one_evening_diagram():
    d=D("feels-good-one-evening-diagram")
    for i in (2,5,7,9): d.a(i,font_size=T,y="221" if i!=9 else "128")
    d.a(11,font_size=T,x="514",y="352")
    d.save(OUT)

@fix
def worlds_lies_keep_scratching():
    d=D("worlds-lies-keep-scratching")
    d.rep(1,'<rect x="14" y="48" width="232" height="100" rx="6" fill="#fff"/>')
    d.rep(2,T_(130,86,"DR.")).rep(3,T_(130,128,"SCRATCHMORE",fill="#FF3B30"))
    d.a(19,x="420")
    d.a(37,font_size=T).a(38,font_size=T)
    d.save(OUT)

@fix
def empty_house_protection_money():
    d=D("empty-house-protection-money")
    d.e[19]=d.e[19].replace('font-size="20"',f'font-size="{T}"')
    d.save(OUT)

@fix
def egg_take_two_hundred():
    d=D("egg-take-two-hundred")
    d.rep(27,'<rect x="506" y="86" width="150" height="56" rx="8" fill="#fff"/>').rep(28,T_(581,124,"TAKE 214",fill="#FF3B30"))
    d.save(OUT)

for name,f in fixes.items():
    if not ONLY or name in ONLY: f()
