import cv2,numpy as np,os
from PIL import Image
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
EL=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
W=os.environ.get('WORK','/tmp/photo-kit')+'/'
def cutout(slug,src=W+'up/',msk=W+'mask/'):
    """fighter photo on white -> colour + soft alpha, without a white rim"""
    C=cv2.imread(f'{src}{slug}.png').astype(np.float32); M=np.asarray(Image.open(f'{msk}{slug}.png').convert('L')).astype(np.float32)/255.
    mn=C.min(2)/255.; key=1-mn                                   # how much of the pixel cannot be white background
    near=cv2.GaussianBlur(cv2.dilate((M>.3).astype(np.uint8),EL(27)).astype(np.float32),(0,0),4)
    a=np.clip((M-.12)/.76,0,1)
    wh=(mn>.93).astype(np.uint8); wh=cv2.copyMakeBorder(wh,1,1,1,1,cv2.BORDER_CONSTANT,value=0); wh[0,:]=1; wh[1:-1,0]=wh[1:-1,1]; wh[1:-1,-1]=wh[1:-1,-2]
    n,lab=cv2.connectedComponents(wh,connectivity=4); bgm=(lab==lab[0,wh.shape[1]//2])
    for x in (0,-1):
        for l in np.unique(lab[:,x]):
            if l: bgm|=lab==l
    d=cv2.distanceTransform((~bgm).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]
    a=np.maximum(a,np.where((M>.35)|(d>9),sm((key-.20)/.20),0))  # skin the mask left half transparent
    a=np.maximum(a,np.where(M<.9,np.clip((key-.26)/.56,0,1),0)*near)  # loose hair and beard outside the mask
    band=cv2.dilate((M<.5).astype(np.uint8),EL(13)).astype(bool)
    a=np.where(band,a*(1-np.clip((mn-.955)/.04,0,1)),a)          # near the edge, practically white = background
    n,lab,st,_=cv2.connectedComponentsWithStats((a>.10).astype(np.uint8),connectivity=8)   # drop specks that do not touch him
    keep=np.zeros(n,bool); big=1+int(np.argmax(st[1:,4])) if n>1 else 0; keep[big]=True
    for i in range(1,n):
        if st[i,4]>1500 and M[lab==i].mean()>.5: keep[i]=True
    k=cv2.GaussianBlur(cv2.dilate(keep[lab].astype(np.uint8),EL(5)).astype(np.float32),(0,0),1.2); a=a*np.clip(k*1.4,0,1)
    a=cv2.GaussianBlur(a,(0,0),.8)
    A=a[...,None]; F=np.where(A>.02,(C-(1-A)*255.)/np.maximum(A,.02),C); F=np.clip(F,0,255)
    solid=(a>.93).astype(np.float32); w=cv2.GaussianBlur(solid,(0,0),7)[...,None]+1e-4; inner=np.minimum(cv2.GaussianBlur(F*solid[...,None],(0,0),7)/w,255)
    q=(np.clip((.93-a)/.5,0,1)[...,None]*np.clip(w*12,0,1))*.75; F=F*(1-q)+inner*q      # edge colours come from the inside
    return F,a
