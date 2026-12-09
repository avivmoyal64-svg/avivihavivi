import sys; sys.path.insert(0,'/home/claude/work')
from photokit import *
img=load('ian-garry'); H=img.height
X1=[10,118,225,330]; X3=[11,136,257]
R12=[(x,y) for y in (165,350) for x in X1]
R34=[(x,y) for y in (528,700) for x in X3]
old=R12+R34
NEW5=(11,872)
new=old+[NEW5]
def geom(s):  # unit box (relative) and name centre
    if s[1] in (165,350): return (s[0]-3,s[1]-2,s[0]+97,s[1]+147), s[1]+160
    return (s[0]-3,s[1]-2,s[0]+97,s[1]+137), s[1]+152
EXT=1040-H
# canvas extension: mirrored body on the right, flat dark green on the left
ext=img.crop((0,H-EXT,img.width,H)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(14)); ext=Image.eval(ext,lambda v:int(v*0.6))
e=np.asarray(ext).astype(float); xs=np.arange(img.width); w=np.clip((xs-390)/70,0,1)[None,:,None]
e=e*w+np.array([8,24,13])*(1-w)
big=Image.new('RGB',(img.width,H+EXT)); big.paste(img,(0,0)); big.paste(Image.fromarray(e.clip(0,255).astype('uint8')),(0,H))
seam=big.crop((0,H-8,img.width,H+8)).filter(ImageFilter.GaussianBlur(4)); big.paste(seam,(0,H-8))
src=img.copy()
import cv2
bb=np.asarray(big).copy(); mm=np.zeros(bb.shape[:2],np.uint8); mm[842:880,286:425]=255
bb=cv2.inpaint(bb[...,::-1].copy(),mm,7,cv2.INPAINT_TELEA)[...,::-1]; big=Image.fromarray(bb)
units=[src.crop(geom(s)[0]) for s in old]
# new tile from Prates (win, green)
face=face_local('yaroslav-amosov',crop=(60,0,260,200))
tx,ty=R12[1]
t=make_tile(src,(tx,ty),94,146,(3,3,91,111),(20,113,76,145),(20,113,76,145),face,'TKO',22,face_scale=1.45,face_top=-0.06,bgcols=[4,89],
            lab_fill=(6,124,9),lab_txt=(235,240,235))
unit_new=Image.new('RGB',(100,149)); unit_new.paste(src.crop(geom((tx,ty))[0]),(0,0)); unit_new.paste(t,(3,2))
# clear old units' names; clear old unit areas where nothing will be pasted (none: every old slot gets a unit)
for s in old:
    b,cy=geom(s)
    inpaint_box(big,(max(0,b[0]-12),cy-14,b[2]+12,cy+14),dil=5)
def umask(s):
    b,_=geom(s); m=Image.new('L',(b[2]-b[0],b[3]-b[1]),0); d=ImageDraw.Draw(m)
    if s[1] in (165,350): d.rectangle([1,1,98,116],fill=255); d.rectangle([21,112,79,146],fill=255)
    else: d.rectangle([1,1,98,112],fill=255); d.rectangle([21,104,79,136],fill=255)
    return m
def place(u,s,srcslot):
    m=umask(srcslot)
    b,_=geom(s); sz=(b[2]-b[0],b[3]-b[1])
    if u.size!=sz: u=u.resize(sz,Image.LANCZOS); m=m.resize(sz,Image.LANCZOS)
    big.paste(u,b[:2],m)
# clear the area behind the moved units with dark bg first (row3/4 units are shorter; avoid stale pixels)
place(unit_new,new[0],R12[1])
for s,u,o in zip(new[1:],units,old): place(u,s,o)
GW=(40,200,50); RL=(215,25,30)
N=[('W','AMOSOV'),('L','MAKACHEV'),('W','PRATES'),('L','RAKHMONOV'),('W','PAGE'),('W','NEAL'),('W','MAGNY'),('W','RODRIGUEZ'),('W','KENAN'),
   ('W','RAMOS'),('W','BONNAR'),("W","O'BRIEN"),('W','WEEKS'),('W','WILLIAMS'),('W','GUSMAO')]
for s,(l,n) in zip(new,N):
    b,cy=geom(s)
    draw_name(big,(b[0]-12,cy-14,b[2]+12,cy+14),l,GW if l=='W' else RL,n,size=19,stroke=0,gap=5,ncolor=(240,240,240))
big.save('/home/claude/work/out_ian-garry.jpg',quality=92)
