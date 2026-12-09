import sys; sys.path.insert(0,'/home/claude/work')
import tilekit
from tilekit import *
PAD=4
src=Image.open('/home/claude/avivihavivi/r/roman-kopylov.jpg').convert('RGB')
p=Image.new('RGB',(src.width+PAD,src.height)); p.paste(src,(PAD,0))
edge=src.crop((0,0,PAD,src.height)).transpose(Image.FLIP_LEFT_RIGHT); p.paste(edge,(0,0))
import cv2
a=np.asarray(p).copy(); m=np.zeros(a.shape[:2],np.uint8); m[838:880,262+PAD:402+PAD]=255
a[m>0]=(2,1,2)
p=Image.fromarray(a)
p.save('/home/claude/work/src/roman-kopylov.jpg',quality=97)
tilekit.R='/home/claude/work/src/'
# coordinates in padded image (x+4)
X=[1,106,214,322]; Y=[212,372,532,692]
TW,TH=104,130
slots=[(X[0],Y[0])]+[(x,y) for y in Y[1:] for x in X]
order=[(X[0],Y[0])]+[(x,y) for y in Y[1:]+[852] for x in X][:13]
GK=(125,195,60); RK=(205,22,30)
N=[('W','ADESANYA'),('W','GAUTIER'),('W','TULIO'),('L','RODRIGUES'),('L','COSTA'),('W','CURTIS'),('W','ALMEIDA'),('L','HERNANDEZ'),('W','FREMD'),('W','RIBEIRO'),('W','SORIANO'),('W','CHIRICO'),('L','DURAEV'),('L','ROBERSON')]
names=[(l,GK if l=='W' else RK,n) for l,n in N]
tx,ty=slots[1]   # Tulio tile (colour, DEC) as template
inner=(tx+7,ty+6,tx+TW-7,ty+121)
label=(tx+30,ty+100,tx+76,ty+128)
face=face_local('israel-adesanya',crop=(70,0,250,180))
rebuild('roman-kopylov',TW,TH,slots,1,inner,label,face,'DEC',names,-1,27,21,None,150,
        lab_size=19,lab_inset=3,face_scale=1.3,face_top=-0.04,bgcols=[2,TW-17],name_pad=6,order=order+[(X[0],852)],
        ncolor=(240,240,240),gap=5,out='/home/claude/work/out_roman-kopylov_p.jpg')
o=Image.open('/home/claude/work/out_roman-kopylov_p.jpg'); o.crop((PAD,0,o.width,o.height)).save('/home/claude/work/out_roman-kopylov.jpg',quality=92)


o=Image.open('/home/claude/work/out_roman-kopylov.jpg').convert('RGB')
a=np.asarray(o).astype(float).copy()
Y0=846
xs=np.arange(a.shape[1]); w=np.clip((xs-400)/70,0,1)[None,:,None]
reg=a[Y0:]
black=np.zeros_like(reg)+np.array([2,1,2])
newreg=reg*w+black*(1-w)
# keep the moved Roberson tile; keep its name via 'lighter'
newreg[852-Y0:980-Y0,0:106]=reg[852-Y0:980-Y0,0:106]
nm=reg[980-Y0:1012-Y0,0:130]
newreg[980-Y0:1012-Y0,0:130]=np.maximum(newreg[980-Y0:1012-Y0,0:130],nm*((nm.max(axis=2,keepdims=True)>150)|((nm.max(axis=2,keepdims=True)-nm.min(axis=2,keepdims=True))>110)))
a[Y0:]=newreg
Image.fromarray(a.clip(0,255).astype('uint8')).save('/home/claude/work/out_roman-kopylov.jpg',quality=92)
o=Image.open('/home/claude/work/out_roman-kopylov.jpg').convert('RGB')
ImageDraw.Draw(o).rectangle([0,981,140,1012],fill=(2,1,2))
draw_name(o,(3,980,3+120,1008),'L',RK,'ROBERSON',size=21,stroke=0,gap=5,ncolor=(240,240,240))
o.save('/home/claude/work/out_roman-kopylov.jpg',quality=92)
