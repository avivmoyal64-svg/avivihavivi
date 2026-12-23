"""72 clean frames -> 145 frames for the site (even = real, odd = in-between), graded, for phones (h/m) and wide screens (h/d)."""
import os,sys,time
from film import *
from mid import middle
N=72; T={}
for n in range(N): T[n if n<20 else n+1]=n          # the clip skipped one frame after number 19
os.makedirs(R+'m',exist_ok=True); os.makedirs(R+'d',exist_ok=True); size={'m':0,'d':0}
def real(t):
    if t in T: return cv2.imread(f'sr/{T[t]:03d}.png')
    return middle(cv2.imread(f'sr/{T[t-1]:03d}.png'),cv2.imread(f'sr/{T[t+1]:03d}.png'))
def out(i,a,q):
    g=grade(a); H,W=g.shape[:2]; w=810; x=int(round(np.clip(fx(i/2)*W-w/2,0,W-w)))
    for k,im,qq in (('m',g[:,x:x+w],q),('d',cv2.resize(g,(1920,1080),interpolation=cv2.INTER_AREA),q+2)):
        f=f'{R}{k}/{i:03d}.webp'; Image.fromarray(im[:,:,::-1]).save(f,quality=qq,method=6); size[k]+=os.path.getsize(f)
a=real(0); t0=time.time()
for t in range(73):
    out(2*t,a,74)
    if t<72: b=real(t+1); out(2*t+1,middle(a,b),58); a=b
    if t%8==0: print(t,round(time.time()-t0),{k:round(v/1e6,2) for k,v in size.items()},flush=True)
print('done',{k:round(v/1e6,2) for k,v in size.items()})
