import numpy as np
from PIL import Image
import os;D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../img/')
def load(f): return np.asarray(Image.open(D+f).convert('RGB')).astype(float)
H,W=120,240
yy,xx=np.mgrid[0:H,0:W]; X=xx/W; Y=yy/H
A=np.stack([np.ones_like(X),X,Y,X*X,Y*Y,X*Y],-1).reshape(-1,6)
def fitbg(a):
    m=np.zeros((H,W),bool); m[:8,:]=m[-8:,:]=m[:,:10]=m[:,-10:]=True
    co=np.linalg.lstsq(A[m.ravel()],a.reshape(-1,3)[m.ravel()],rcond=None)[0]
    return (A@co).reshape(H,W,3)
def item(f):
    a=load(f); bg=fitbg(a); d=np.sqrt(((a-bg)**2).sum(-1))
    al=np.clip((d-14)/22,0,1)
    from PIL import ImageFilter
    am=Image.fromarray((al*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.6))
    rgba=Image.fromarray(a.astype('uint8')).convert('RGBA'); rgba.putalpha(am)
    bb=am.point(lambda v:255 if v>40 else 0).getbbox(); return rgba.crop(bb)
base=fitbg(load('hoshizora-gyoniku.webp'))
def mix(f1,f2,out):
    bg=Image.fromarray(np.clip(base,0,255).astype('uint8')).convert('RGBA')
    a,b=item(f1),item(f2)
    for k,(im,cx) in enumerate([(a,64),(b,176)]):
        s=min(108/im.width,84/im.height); im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.LANCZOS)
        bg.alpha_composite(im,(cx-im.width//2,60-im.height//2))
    bg.convert('RGB').save(D+out,'WEBP',quality=90); return bg
x=mix('hoshizora-gyoniku.webp','otoro-hoshipink-v1.webp','mix-hoshizora-otoro-v1.webp')
y=mix('gyoou-gyoniku-v3.webp','ikageso-ougon-v1.webp','mix-gyoou-ikageso-v1.webp')

