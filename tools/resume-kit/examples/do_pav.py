from u335kit import *
im=load('sergei-pavlovich'); a=np.asarray(im).astype(int).copy()
X0,X1,Y0,Y1=26,97,150,263
reg=a[Y0:Y1,X0:X1]; r,g,b=reg[...,0],reg[...,1],reg[...,2]
bg=((r-g>95)&(g<90))|(b>r+25)
gry=reg.mean(2,keepdims=True).repeat(3,2)
reg2=np.where(bg[...,None],reg,gry)
a[Y0:Y1,X0:X1]=reg2
im=Image.fromarray(a.astype('uint8')); d=ImageDraw.Draw(im)
d.rectangle([46,266,78,280],fill=(250,250,250))
text_center(im,(44,264,80,282),'KO',16,(12,12,12))
c=tuple(int(v) for v in np.asarray(im)[298,24])
d.rectangle([26,289,38,306],fill=c)
fl=font(19); bb=d.textbbox((0,0),'L',font=fl); d.text((29-bb[0],305-bb[3]),'L',font=fl,fill=(222,40,40))
im.save('/home/claude/work/u335/sergei-pavlovich.jpg',quality=93)
im.crop((0,140,130,310)).resize((520,680),Image.NEAREST).save('/home/claude/work/u335/z.png')
retext(im,(278,137,289,154),'4',17,(245,245,245),kind='rob',shear=0.2)
im.save('/home/claude/work/u335/sergei-pavlovich.jpg',quality=93)
im.crop((200,120,400,170)).resize((800,200),Image.NEAREST).save('/home/claude/work/u335/z.png')
