from u335kit import *
im=load('diego-lopes'); orig=im.copy(); a=np.asarray(im).copy()
# green inner background
green=np.array([42,192,52])
a[221:296,9:83]=green
im=Image.fromarray(a)
f=Image.open(DL+'e2504169.png').convert('RGBA')
sc=0.36; f=f.resize((int(600*sc),int(436*sc)),Image.LANCZOS)
ox=int(45.5-300*sc); oy=int(204-47*sc)
layer=Image.new('RGBA',im.size,(0,0,0,0)); layer.paste(f,(ox,oy),f)
clip=Image.new('L',im.size,0); ImageDraw.Draw(clip).rectangle([9,200,82,295],fill=255)
al=np.minimum(np.asarray(layer.split()[3]),np.asarray(clip)); layer.putalpha(Image.fromarray(al))
base=im.convert('RGBA'); base.alpha_composite(layer); im=base.convert('RGB')
# keep the belt and label from the original
bm=np.asarray(orig.crop((0,288,100,330))).astype(int); keep=(bm.max(2)-bm.min(2)<40)&(bm.max(2)>60)   # belt metal + label
keep[8:,:]=True
im.paste(orig.crop((0,288,100,330)),(0,288),Image.fromarray((keep*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)))
d=ImageDraw.Draw(im)
d.rectangle([30,310,60,325],fill=(248,248,246))
text_center(im,(29,308,62,327),'KO',15,(12,12,12))
d.rectangle([0,331,14,350],fill=tuple(int(v) for v in np.asarray(orig)[340,1]))
fw=font(17); b=d.textbbox((0,0),'W',font=fw); d.text((3-b[0],347-b[3]),'W',font=fw,fill=(52,196,62))
im.save('/home/claude/work/u335/diego-lopes.jpg',quality=93)
im.crop((0,195,100,360)).resize((500,825),Image.NEAREST).save('/home/claude/work/u335/z.png')
retext(im,(56,164,139,195),'8-4-0',29,(245,245,245),kind='rob',dy=1)
for box,t in [((121,262,140,294),'8'),((167,262,191,294),'5')]:
    retext(im,box,t,33,(245,245,245),kind='rob',inpaint=True)
im.save('/home/claude/work/u335/diego-lopes.jpg',quality=93)
im.crop((40,160,300,310)).resize((1040,600),Image.NEAREST).save('/home/claude/work/u335/z.png')
