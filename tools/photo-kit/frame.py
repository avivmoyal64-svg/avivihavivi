"""Cut-out fighter -> f/<slug>.webp, 600x600, transparent. Every face comes out the same height (FH) with the eyes at the same place (EY),
so nobody looks zoomed in next to the others. adjust.json can nudge single fighters: {"slug": [size, right, down]}, 1 = no change."""
import cv2,numpy as np,json,os,sys
from PIL import Image
from cut import cutout
K=os.path.dirname(os.path.abspath(__file__)); REPO=os.environ.get('REPO',K+'/../..')
N=600; FH=.405; EY=.395       # picture size; face height (hairline to chin) and eye height as a share of the picture
MAXS=1.62                     # fighters photographed from far away are enlarged at most this much
J=json.load(open(K+'/faces.json')); A=json.load(open(K+'/adjust.json')) if os.path.exists(K+'/adjust.json') else {}
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def frame(s):
    F,a=cutout(s); f=J[s]; k=F.shape[0]/f['w']; z,dx,dy=A.get(s,[1,0,0])
    S=min(FH*N/(f['fh']*k),MAXS*N/320/k)*z; tx=N*(.5+dx)-f['x']*k*S; ty=N*(EY+dy)-f['eye'][1]*k*S
    M=np.float32([[S,0,tx],[0,S,ty]]); P=np.dstack([F*a[...,None],a*255.])
    if S<.5: P=cv2.resize(P,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); M=np.float32([[S*2,0,tx],[0,S*2,ty]])
    o=cv2.warpAffine(P,M,(N,N),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    al=o[...,3]/255.; rgb=o[...,:3]/np.maximum(al,.004)[...,None]
    # fade the shoulders where the original photo was cut off, so nobody ends in a straight line
    H=F.shape[0]*S; x0,x1,y1=tx,tx+H,ty+H; yy,xx=np.mgrid[:N,:N].astype(np.float32); m=np.ones((N,N),np.float32); low=yy>N*(EY+.10)
    if y1<N+6: m*=sm((y1-yy)/(N*.105))
    if x0>-6 and a[:,:6].max(1).mean()>.004: m*=np.where(low,sm((xx-x0)/(N*.11)),1)
    if x1<N+6 and a[:,-6:].max(1).mean()>.004: m*=np.where(low,sm((x1-xx)/(N*.11)),1)
    return np.clip(rgb,0,255),np.clip(al*m,0,1),S*k/(N/320)
if __name__=='__main__':
    for s in sys.argv[1:]:
        rgb,al,z=frame(s); o=f'{REPO}/f/{s}.webp'
        Image.fromarray(np.clip(np.dstack([rgb[:,:,::-1],al*255])+.5,0,255).astype(np.uint8),'RGBA').save(o,quality=82,alpha_quality=88,method=6); print(f'{s}: x{z:.2f}, {os.path.getsize(o)//1024} KB')
