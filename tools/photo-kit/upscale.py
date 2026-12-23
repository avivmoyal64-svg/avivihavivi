# p/<slug>.webp (320 px) -> $WORK/up/<slug>.png (1280 px). Mostly the upscaler, partly a plain enlargement, so skin stays natural and nobody's face changes.
import cv2,numpy as np,os,sys
from upscale_model import SR
W=os.environ['WORK']; P=os.environ['REPO']+'/p/'; n=None
for s in sys.argv[1:]:
    o=f'{W}/up/{s}.png'
    if os.path.exists(o): continue
    a=cv2.imread(f'{P}{s}.webp')
    if a.shape[:2]!=(320,320): a=cv2.resize(a,(320,320),interpolation=cv2.INTER_AREA)
    if n is None: n=SR(320,320)
    x=n(a).astype(np.float32); c=cv2.resize(a,(1280,1280),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    x+=cv2.GaussianBlur(c,(0,0),14)-cv2.GaussianBlur(x,(0,0),14)
    cv2.imwrite(o,np.clip(.62*x+.38*c+.5,0,255).astype(np.uint8)); print('sharpened',s,flush=True)
