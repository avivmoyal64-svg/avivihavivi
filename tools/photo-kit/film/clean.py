import cv2,numpy as np,os,time
from ovsr import SR
H,W=531,944
n=SR(H,W); M=np.zeros((1080,1920),np.uint8); cv2.fillPoly(M,[np.array([[347,657],[368,680],[360,690],[347,684]])],255); M=cv2.dilate(M,np.ones((5,5)))
for i in range(72):
    o=f'sr/{i:03d}.png'
    if os.path.exists(o): continue
    t=time.time(); a=cv2.imread(f'uniq/{i:03d}.png'); a=cv2.inpaint(a,M,5,cv2.INPAINT_TELEA)[6:1068,4:1892]
    x=n(cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA))
    s=cv2.resize(x,(2560,1440),interpolation=cv2.INTER_AREA).astype(np.float32)
    c=cv2.resize(a,(2560,1440),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    # keep the overall colour of the original: match low frequencies
    s+=cv2.GaussianBlur(c,(0,0),24)-cv2.GaussianBlur(s,(0,0),24)
    cv2.imwrite(o+'.tmp.png',np.clip(.78*s+.22*c+.5,0,255).astype(np.uint8)); os.rename(o+'.tmp.png',o)
    print(i,round(time.time()-t,1),flush=True)
