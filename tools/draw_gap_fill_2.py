# The last five long imageless stretches (450-490 words), James 12-06: "images are cheap".
# Usage: python3 tools/draw_gap_fill_2.py images/illustrations/ [names...]
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_devil_v3 import *

W,H=680,440
def save(OUT,name,s): open(OUT+name+".svg","w").write(s.replace('<g filter="url(#r)"',PAPER+'<g filter="url(#r)"',1)+TAIL)
def arm(pts,col=INK,w=5): return '<path d="M'+" L".join(f"{a},{b}" for a,b in pts)+f'" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
D={}
def d(f): D[f.__name__.replace("_","-")]=f; return f

@d
def secret_telling_her_whole(OUT):
    # A Secret Habit: tell her once and tell her whole, at the kitchen table, no prize, his phone face up between them
    s=floor(head(W,H,"#E6DCF5"))+window(280,50,120,100,"#9AD0FF")
    s+=table(160,290,360)
    s+=man(220,180,"flat","#2F6BFF")+arm([(240,240),(280,270),(310,280)])+arm([(200,240),(196,270)])
    s+='<circle cx="220" cy="180" r="34" fill="#fff"/>'+dot(212,174,3.4)+dot(230,174,3.4)+'<path d="M206,164 l12,-5 M234,164 l-12,-5" stroke-width="3"/><ellipse cx="222" cy="198" rx="7" ry="5" fill="#141414"/>'
    s+=woman(460,180,"#FF8FB1",face="flat")+'<path d="M424,250 L500,250" stroke-width="10" stroke="#FF8FB1"/><path d="M424,250 L500,250" stroke-width="2"/>'
    s+='<rect x="320" y="270" width="40" height="22" rx="4" fill="#141414"/><rect x="324" y="274" width="32" height="14" rx="2" fill="#BFE3FF" stroke="none"/>'
    s+='<rect x="410" y="262" width="34" height="28" rx="4" fill="#fff"/><path d="M420,262 q6,-14 12,0" fill="#fff" stroke-width="2.5"/>'
    save(OUT,"secret-telling-her-whole",s)

@d
def monster_bent_arrow(OUT):
    # The Little Monster: the drive was built to point at a woman; lust bends it down to the screen
    s=floor(head(W,H,"#FFF3B0"))
    s+='<line x1="360" y1="40" x2="360" y2="410" stroke-width="3" stroke-dasharray="10 8"/>'
    s+=standing(70,"happy","#2F6BFF",y=200,spread=12)
    s+='<path d="M110,250 L240,250" stroke="#FF3B30" stroke-width="10"/><path d="M236,232 L268,250 L236,268 Z" fill="#FF3B30"/>'
    s+=woman(296,200,"#FF8FB1",face="happy")+legs(296,352,12)
    s+=standing(420,"flat","#8C8C96",y=200,spread=12)
    s+='<path d="M460,250 L530,250 Q580,250 580,300 L580,350" fill="none" stroke="#FF3B30" stroke-width="10"/><path d="M562,346 L580,378 L598,346 Z" fill="#FF3B30"/>'
    s+=phone(560,382,40,26)+'<path d="M548,384 l-10,-6 M612,384 l10,-6" stroke="#FFD23F" stroke-width="3"/>'
    save(OUT,"monster-bent-arrow",s)

@d
def feels_good_not_candy(OUT):
    # But It Feels Good: candy gets eaten in the open; this one gets a locked door and a hidden screen
    s=head(W,H,"#BFE3FF")+sun(80,60,22)+'<line x1="30" y1="410" x2="340" y2="410"/>'
    s+='<rect x="30" y="384" width="310" height="26" fill="#9BC77A" stroke="none"/>'
    s+=standing(140,"happy","#6BCB77",y=210,spread=12)+standing(260,"happy","#FF8C42",y=210,spread=12)
    s+=arm([(156,270),(184,246)])+'<rect x="180" y="226" width="12" height="26" rx="2" fill="#8C4A2B" stroke-width="2.5" transform="rotate(20 186 239)"/>'
    s+='<rect x="340" y="22" width="320" height="396" rx="0" fill="#1F2A5A"/><line x1="340" y1="22" x2="340" y2="418" stroke-width="4"/>'
    s+='<rect x="580" y="120" width="70" height="290" fill="#5A3E2B"/><rect x="584" y="250" width="22" height="12" rx="3" fill="#FFD23F"/>'
    s+=man(450,210,"squeeze","#2F6BFF").replace('#fff','#E8EEF8',1)+'<path d="M446,362 L430,410 M464,362 L480,410" stroke="#fff"/>'
    s+=phone(474,250,26,42,10)+'<path d="M470,240 l-8,-8 M500,236 l6,-10" stroke="#BFE3FF" stroke-width="3"/>'
    s+='<path d="M412,180 q-8,12 0,16 q8,-4 0,-16 Z" fill="#4FB3FF" stroke-width="2.5"/>'
    save(OUT,"feels-good-not-candy",s)

@d
def just_once_three_times(OUT):
    # Just Once: the boy's first time, the rough week, and once to prove he's cured. Same plate every time
    s=floor(head(W,H,"#FFD6A5"))
    s+='<line x1="230" y1="40" x2="230" y2="410" stroke-width="3" stroke-dasharray="10 8"/><line x1="450" y1="40" x2="450" y2="410" stroke-width="3" stroke-dasharray="10 8"/>'
    def plate_in(x,y): return arm([(x+16,y+70),(x+44,y+64)])+f'<ellipse cx="{x+66}" cy="{y+62}" rx="26" ry="7" fill="#fff"/><path d="M{x+52},{y+60} q6,-10 12,-1 q6,-9 12,1" fill="#8C6B4F" stroke-width="2.5"/>'
    s+=child(110,250,"blank","#FF8C42")+plate_in(110-10,250-34)
    s+='<path d="M272,92 C262,70 292,56 306,70 C316,52 352,56 352,80 C370,84 366,108 346,108 L284,108 C264,108 262,92 272,92 Z" fill="#8C8C96"/><path d="M290,116 l-6,14 M314,116 l-6,14 M338,116 l-6,14" stroke="#4FA3E0" stroke-width="3"/>'
    s+=man(320,220,"squeeze","#2F6BFF")+'<path d="M316,372 L304,410 M334,372 L346,410"/>'+plate_in(320,220)
    s+=man(540,220,"happy","#6BCB77")+'<path d="M536,372 L524,410 M554,372 L566,410"/>'+plate_in(540,220)
    s+='<path d="M500,130 L520,130 L516,150 L504,150 Z M496,134 q-10,4 0,12 M524,134 q10,4 0,12 M510,150 L510,160 M500,162 L520,162" fill="#FFD23F" stroke-width="3"/>'
    save(OUT,"just-once-three-times",s)

@d
def voice_sounds_like_you(OUT):
    # The Voice Under the Window: the line arrives as his own thought, but the dotted line runs out the window to the slob
    s=head(W,H,"#1F2A5A")+moon(620,50,14)+stars([(400,40),(520,70)])
    s+='<path d="M30,410 L30,150 L420,150 L420,410 Z" fill="#3E4256" stroke="none"/>'
    s+=window(330,200,90,90,"#14193A")
    s+=bed(50,320,280,"#5C7AEA")+'<path d="M60,330 L320,330 L320,370 L60,370 Z" fill="#5C7AEA"/>'
    s+=man(110,300,"blank","#2F6BFF").split('<circle',1)[0].replace('<path','<path opacity="0"',1)+'<circle cx="110" cy="300" r="30" fill="#fff"/>'+dot(102,296,3.2)+dot(118,296,3.2)+'<path d="M104,312 q6,3 12,0" stroke-width="3"/>'
    s+='<circle cx="146" cy="262" r="6" fill="#fff"/><circle cx="160" cy="240" r="9" fill="#fff"/>'
    s+=speech(40,118,"You've earned it.",None,None,27).replace('rx="24.5"','rx="12"')
    s+='<circle cx="150" cy="196" r="7" fill="#fff"/><path d="M346,206 Q350,160 330,148" fill="none" stroke="#FFD23F" stroke-width="3" stroke-dasharray="6 6"/>'
    s+=soy(540,410,1.05,"talk","cup",crumb=True)
    s+='<path d="M500,280 Q440,260 410,250" fill="none" stroke="#FFD23F" stroke-width="3" stroke-dasharray="6 6"/>'
    save(OUT,"voice-sounds-like-you",s)

if __name__=="__main__":
    only=sys.argv[2:]
    for k,f in D.items():
        if not only or k in only: f(sys.argv[1])
