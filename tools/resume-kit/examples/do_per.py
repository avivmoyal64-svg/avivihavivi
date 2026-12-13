from u335kit import *
im=load('alex-pereira')
S=grid([(18,105.7,2,160),(18,105.7,3,312),(18,105.7,4,472),(18,105.7,4,638)])
uw,uh=106,145
x,y=S[1]; tpl=im.crop((x,y,x+uw,y+uh))
GOLD=(214,196,138); GRN=(66,200,60)
gm=lambda reg:(reg[...,1]-np.maximum(reg[...,0],reg[...,2]))>60
u=new_unit(tpl,(7,4,90,100),(27,94,69,119),(30,97,66,116),'KO',21,espn_face2('e4217395',False,cw=0.42,top=0.07,aspect=1.16),(0,122,uw,143),'W',GRN,'PAVLOVICH',19,
           ncol=GOLD,scale=1.0,top_off=0.0,bgmode=gm,name_bg=None)
TR=(2,0,97,121); NR=(-24,122,128,143)
def nd(img,box): draw_name(img,box,'W',GRN,'PAVLOVICH',size=19,stroke=0,gap=4,ncolor=GOLD)
out=shift2(im,S,TR,NR,len(S)-1,u.crop(TR),nd)
retext(out,(247,127,299,146),'14-4-0',19,(224,196,120),kind='rob',shear=0.2,inpaint=True)
oa=np.asarray(out).copy()
for y in range(148,161): oa[y,20:118]=np.median(oa[y,4:16],axis=0)   # remove the old head poking above the first frame
out=Image.fromarray(oa)
out.save('/home/claude/work/u335/alex-pereira.jpg',quality=93)
out.crop((0,100,460,783)).save('/home/claude/work/u335/z.png')
