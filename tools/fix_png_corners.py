# Make the corners outside each drawing's rounded panel transparent, so no white wedges show in dark-mode readers.
# Every panel is a 680-wide SVG rect with rx=28, rendered at 2x, so the corner radius is 56 px at 1360 wide.
# Skips PNGs that already have an alpha channel. Usage: python3 tools/fix_png_corners.py images/illustrations/*.png
import sys
import numpy as np
from PIL import Image
for f in sys.argv[1:]:
    im=Image.open(f)
    if im.mode!='RGB': continue
    a=np.asarray(im).astype(np.float32); h,w,_=a.shape
    R=56.0; r=int(R)+1
    yy,xx=np.mgrid[0:r,0:r].astype(np.float32)+0.5
    cov=np.clip(R-np.hypot(xx-R,yy-R)+0.5,0,1); cov[(xx>R)|(yy>R)]=1
    al=np.ones((h,w),np.float32)
    al[:r,:r]=cov; al[:r,w-r:]=cov[:,::-1]; al[h-r:,:r]=cov[::-1,:]; al[h-r:,w-r:]=cov[::-1,::-1]
    A=al[...,None]; m=(A>0)&(A<1)
    a=np.where(m,np.clip((a-(1-A)*255)/np.maximum(A,1e-3),0,255),a)
    Image.fromarray(np.dstack([a,al*255]).round().astype(np.uint8),'RGBA').save(f,optimize=True)
    print("fixed",f)
