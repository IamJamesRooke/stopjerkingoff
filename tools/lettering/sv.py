import re,sys
from PIL import ImageFont
F=ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",100) if False else None
import glob
_fp=(glob.glob("/usr/share/fonts/**/LiberationSans-Bold.ttf",recursive=True) or [None])[0]
def tw(t,size):
    t=t.replace("&#9733;","*").replace("&amp;","&")
    return ImageFont.truetype(_fp,int(size)).getlength(t)
def split(svg):
    """Return (head, [children of the main filter group], tail)."""
    i=svg.index('<g filter="url(#r)"'); j=svg.index('>',i)+1
    k=svg.rindex('</g>')
    body=svg[j:k]; els=[]; depth=0; cur=""; pos=0
    for m in re.finditer(r'<(/?)([a-zA-Z]+)[^>]*?(/?)>',body):
        tag=m.group(0)
        if depth==0:
            # text between elements
            pass
        start=m.start()
        if depth==0: cur_start=start
        if m.group(1)=='/': depth-=1
        elif m.group(3)=='/': pass
        else: depth+=1
        if depth==0: els.append(body[cur_start:m.end()])
    return svg[:j],els,svg[k:]
def join(h,els,t): return h+"".join(els)+t
def show(path):
    h,els,t=split(open(path).read())
    for i,e in enumerate(els):
        e2=re.sub(r'font-family="[^"]*"','',e)
        print(i,e2[:170])
if __name__=="__main__": show(sys.argv[1])
