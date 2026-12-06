import re,sys,os
sys.path.insert(0,os.path.dirname(__file__))
from sv import split, join, tw
IL=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","images","illustrations")+"/"
class D:
    def __init__(s,name): s.name=name; s.h,s.e,s.t=split(open(IL+name+".svg").read())
    def a(s,i,**kw):
        e=s.e[i]
        for k,v in kw.items():
            k=k.replace("_","-")
            if re.search(rf'\s{k}="[^"]*"',e): e=re.sub(rf'(\s){k}="[^"]*"',rf'\g<1>{k}="{v}"',e,1)
            else: e=e.replace(e[:e.index(' ')+1],e[:e.index(' ')+1]+f'{k}="{v}" ',1)
        s.e[i]=e; return s
    def txt(s,i,t): s.e[i]=re.sub(r'>[^<]*</text>',f'>{t}</text>',s.e[i]); return s
    def wrap(s,idx,tr):
        idx=sorted(idx); s.e[idx[0]]=f'<g transform="{tr}">'+s.e[idx[0]]; s.e[idx[-1]]=s.e[idx[-1]]+'</g>'; return s
    def zoom(s,idx,cx,cy,f): return s.wrap(idx,f"translate({cx},{cy}) scale({f}) translate({-cx},{-cy})")
    def rep(s,i,new): s.e[i]=new; return s
    def add(s,i,new): s.e[i]=s.e[i]+new; return s
    def save(s,out): open(out+s.name+".svg","w").write(join(s.h,s.e,s.t))
    def text_of(s,i): return re.search(r'>([^<]*)</text>',s.e[i]).group(1)
    def dup_text(s,i,t2,dy):
        """turn text i into two lines: keep first text, add a second one dy below."""
        e=s.e[i]; y=float(re.search(r'\sy="([^"]*)"',e).group(1))
        e2=re.sub(r'(\s)y="[^"]*"',rf'\g<1>y="{y+dy}"',e,1); e2=re.sub(r'>[^<]*</text>',f'>{t2}</text>',e2)
        s.e[i]=e+e2; return s
