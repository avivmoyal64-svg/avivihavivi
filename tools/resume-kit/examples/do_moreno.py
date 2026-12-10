import sys; sys.path.insert(0,'/home/claude/work')
from photokit import *
img=load('brandon-moreno'); src=img.copy()
TW,TH=96,124
X=[33,141,248,356,461]
rows=[193,348,513,680,863]
old=[(33,193),(141,193)]+[(x,y) for y in rows[1:4] for x in X]+[(33,863)]
new=[(33,193),(141,193)]+[(x,y) for y in rows[1:4] for x in X]+[(x,863) for x in X[:4]]
crops=[src.crop((x,y,x+TW,y+TH)) for x,y in old]
def tile(face_slug, grey, method):
    t=crops[0].copy()     # Morales tile as template (green, gold frame, DEC label)
    inner=(5,5,TW-6,108)
    h=inner[3]-inner[1]; tt=np.linspace(0,1,h)[:,None,None]
    grad=np.array([15,105,31])*(1-tt)+np.array([0,40,6])*tt
    t.paste(Image.fromarray(np.repeat(grad,inner[2]-inner[0],axis=1).clip(0,255).astype('uint8')),inner[:2])
    f=face_local(face_slug,crop=(78,2,242,166))
    if grey: f=grey_rgba(f)
    put_face(t,inner,f,scale=1.16,top_off=-0.08)
    src_lab={'DEC':crops[0],'TKO':crops[4]}[method]
    t.paste(src_lab.crop((20,99,76,124)),(20,99))
    return t
T=[tile('lone-er-kavanagh',True,'DEC'),tile('tatsuro-taira',True,'TKO'),tile('steve-erceg',False,'DEC')]
units=[crops[0]]+T+crops[1:]
# clear old names (strip under each tile row)
for y in rows:
    erase_text(img,(18,y+123,250 if y==193 else 572,y+151),k=25)
# clear the area where row 5 tiles will go (dark photo background)
for (x,y),u in zip(new,units): img.paste(u,(x,y))
G=(74,178,74);Rd=(172,48,48);D=(230,140,40)
N=[('W','MORALES'),('L','KAVANAGH'),('L','TAIRA'),('W','ERCEG'),('W','ALBAZI'),('L','ROYVAL'),('L','PANTOJA'),('W','FIGUEIREDO'),('W','FRANCE'),('L','FIGUEIREDO'),
   ('W','FIGUEIREDO'),('D','FIGUEIREDO'),('W','ROYVAL'),('W','FORMIGA'),('W','FRANCE'),('D','ASKAROV'),('L','PANTOJA'),('L','PETTIS'),('W','ORTIZ'),('W','BENOIT'),('W','SMOLKA')]
for (x,y),(l,n) in zip(new,N):
    draw_name(img,(x-10,y+126,x+TW+10,y+148),l,{'W':G,'L':Rd,'D':D}[l],n,size=17 if len(n)<10 else 15,stroke=0,gap=4,ncolor=(239,239,239))
# stats: 24 wins, 8 by decision
inpaint_box(img,(258,232,306,270),dil=5); inpaint_box(img,(434,232,462,270),dil=5)
d=ImageDraw.Draw(img); F=font(34)
for txt,cx in [('24',282),('8',448)]:
    b=d.textbbox((0,0),txt,font=F); d.text((cx-(b[0]+b[2])/2,252-(b[1]+b[3])/2),txt,font=F,fill=(245,245,245))
# record badge
ImageDraw.Draw(img).rectangle([576,820,648,846],fill=(5,57,31))
italic=Image.new('L',(90,34),0); ImageDraw.Draw(italic).text((4,2),'24-10-2',font=font(22),fill=255)
italic=italic.transform(italic.size,Image.AFFINE,(1,0.22,-4,0,1,0),Image.BICUBIC)
img.paste(Image.new('RGB',italic.size,(240,240,240)),(574,818),italic)
img.save('/home/claude/work/out_brandon-moreno.jpg',quality=92)
