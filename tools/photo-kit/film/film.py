"""sr/ (72 clean 2560x1440 frames) -> h/m (portrait, tracked) and h/d (wide), 145 frames: even = real, odd = in-between."""
import cv2,numpy as np,sys,os,json
from PIL import Image
R='/home/claude/avivihavivi/h/'
# where the fighter stands (0-1 of the width) at real frame t (0..72): measured from the film, smoothed
KX=[(0,.539),(6,.534),(12,.531),(24,.531),(30,.523),(36,.516),(42,.55),(48,.586),(54,.594),(60,.602),(66,.59),(72,.523)]
def fx(t): return float(np.interp(t,[k for k,_ in KX],[v for _,v in KX]))
def grade(a):
    """cinema look: deeper blacks, warm golds, calmer blue floor"""
    x=a.astype(np.float32)/255.
    hsv=cv2.cvtColor(x,cv2.COLOR_BGR2HSV); h,s,v=cv2.split(hsv)
    blue=np.exp(-((h-205)/38)**2); gold=np.exp(-((h-46)/20)**2)
    s=s*(1-.42*blue+.16*gold); v=v*(1-.24*blue*np.clip(v*1.6,0,1))
    x=cv2.cvtColor(cv2.merge([h,np.clip(s,0,1),np.clip(v,0,1)]),cv2.COLOR_HSV2BGR)
    l=x.mean(2,keepdims=True); c=np.clip(x,0,1); c=c*c*(3-2*c)*.42+c*.58       # gentle S curve
    c*=np.array([.955,.99,1.03],np.float32)*(.0+1)                               # a touch of warmth
    return np.clip(c*255+.5,0,255).astype(np.uint8)
