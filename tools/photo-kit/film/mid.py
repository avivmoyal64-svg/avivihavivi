import cv2,numpy as np
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setUseSpatialPropagation(True); dis.setFinestScale(1); dis.setVariationalRefinementIterations(8)
clahe=cv2.createCLAHE(2.5,(8,8))
def flow(a,b,W=1280,H=720):
    g=[clahe.apply(cv2.cvtColor(cv2.resize(i,(W,H),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)) for i in (a,b)]
    f=dis.calc(g[0],g[1],None); r=dis.calc(g[1],g[0],None); return f,r
def middle(a,b,t=.5):
    """a real in-between picture: both neighbours are moved half way along the motion and joined"""
    H,W=a.shape[:2]; f,r=flow(a,b); fh,fw=f.shape[:2]; yy,xx=np.mgrid[:fh,:fw].astype(np.float32)
    F0=-(1-t)*t*f+t*t*r; F1=(1-t)**2*f-t*(1-t)*r
    for F in (F0,F1): F[:]=cv2.GaussianBlur(F,(0,0),1.6)
    # where do the two directions disagree? (hidden or uncovered areas)
    e0=np.linalg.norm(f+cv2.remap(r,xx+f[...,0],yy+f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),axis=2)
    e1=np.linalg.norm(r+cv2.remap(f,xx+r[...,0],yy+r[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),axis=2)
    e0=cv2.remap(e0,xx+F0[...,0],yy+F0[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); e1=cv2.remap(e1,xx+F1[...,0],yy+F1[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    w0=np.exp(-cv2.GaussianBlur(e0,(0,0),4)/3.)+1e-3; w1=np.exp(-cv2.GaussianBlur(e1,(0,0),4)/3.)+1e-3; w=w0/(w0+w1)
    s=np.array([W/fw,H/fh],np.float32); up=lambda m:cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)
    Y,X=np.mgrid[:H,:W].astype(np.float32); G0=up(F0)*s; G1=up(F1)*s; w=up(w)[...,None]
    A=cv2.remap(a,X+G0[...,0],Y+G0[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); B=cv2.remap(b,X+G1[...,0],Y+G1[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    return np.clip(A*w+B*(1-w)+.5,0,255).astype(np.uint8)
