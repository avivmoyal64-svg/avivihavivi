import sys; sys.path.insert(0,'/home/claude/work')
from photokit import *
img=Image.open('/home/claude/avivihavivi/r/israel-adesanya.jpg').convert('RGB')
a=np.asarray(img).copy(); m=np.zeros(a.shape[:2],np.uint8); m[846:880,282:378]=255
a=cv2.inpaint(a[...,::-1].copy(),m,7,cv2.INPAINT_TELEA)[...,::-1]; img=Image.fromarray(a)
TW,TH=108,136
X=[16,138,262,386,506]; Y=[148,329,516,703]
old=[(x,Y[0]) for x in X[:4]]+[(x,y) for y in Y[1:] for x in X]
NEWY=890; EXT=1065-880
H=img.height
ext=img.crop((0,H-EXT,img.width,H)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(18)); ext=Image.eval(ext,lambda v:int(v*0.55))
e=np.asarray(ext).astype(float); xs=np.arange(img.width); w=(np.clip((xs-470)/90,0,1)*np.clip((630-xs)/50,0,1))[None,:,None]
e=e*w+np.array([20,21,21])*(1-w)
big=Image.new('RGB',(img.width,H+EXT)); big.paste(img,(0,0)); big.paste(Image.fromarray(e.clip(0,255).astype('uint8')),(0,H))
seam=big.crop((0,H-8,img.width,H+8)).filter(ImageFilter.GaussianBlur(4)); big.paste(seam,(0,H-8))
new=old+[(16,NEWY)]
GA=(40,205,45); RA=(225,30,30)
N=[('L','KOPYLOV'),('L','PYFER'),('L','IMAVOV'),('L','DU PLESSIS'),('L','STRICKLAND'),('W','PEREIRA'),('L','PEREIRA'),('W','CANNONIER'),('W','WHITTAKER'),('W','VETTORI'),
   ('L','BLACHOWICZ'),('W','COSTA'),('W','ROMERO'),('W','WHITTAKER'),('W','GASTELUM'),('W','SILVA'),('W','BRUNSON'),('W','TAVARES'),('W','VETTORI'),('W','WILKINSON')]
names=[(l,GA if l=='W' else RA,n) for l,n in N]
face=grey_rgba(face_local('roman-kopylov',crop=(60,0,260,200)))
t=make_tile(img,old[0],TW,TH,(4,5,102,119),(27,107,76,134),(30,110,73,132),face,'DEC',21,face_scale=1.08,face_top=0.0,bgcols=[6,TW-9])
nb=lambda s:(max(0,s[0]-16),s[1]+TH+1,s[0]+TW+14,s[1]+TH+31)
relayout(big,old,new,TW,TH,t,[nb(s) for s in old],names,21,lambda s:(s[0]-14,s[1]+TH+2,s[0]+TW+14,s[1]+TH+28))
big.save('/home/claude/work/out_israel-adesanya.jpg',quality=92)
