from u335kit import *
im=load('charles-johnson'); a0=np.asarray(im)
S=[(26,200)]+[(round(26+i*143.7),yy) for yy in (368,540,713) for i in range(4)]
uw,uh=125,160
x,y=S[1]; tpl=im.crop((x,y,x+uw,y+uh))
def tmf(a):
    mx=a.max(2); mn=a.min(2); sat=mx-mn
    r,g,b=a[...,0],a[...,1],a[...,2]
    navy=(mx<80)&(r<=b+10)
    grn=(g>r+50)&(g>b+20)
    red=(r>g+90)&(r>b+70)
    return navy|grn|red
def clear(img, boxes):
    a=np.asarray(img)[..., ::-1].copy(); M=np.zeros(a.shape[:2],'uint8')
    for b in boxes:
        b=(max(0,b[0]),max(0,b[1]),min(img.width,b[2]),min(img.height,b[3]))
        m=tmf(np.asarray(img.crop(b)).astype(int)); M[b[1]:b[3],b[0]:b[2]]|=(m*255).astype('uint8')
    M=cv2.dilate(M,np.ones((7,7),np.uint8))
    return Image.fromarray(cv2.inpaint(a,M,4,cv2.INPAINT_TELEA)[..., ::-1].copy())
blue=lambda reg:(reg[...,2]-reg[...,0])>90
NAV=(18,28,58); RED=(214,40,40)
u=new_unit(tpl,(9,9,106,131),(30,114,86,139),(34,117,83,137),'DEC',17,espn_face2('e3027545',True,cw=0.5,top=0.05,aspect=1.3),(0,140,uw,158),'L',RED,'MORENO',18,
           ncol=NAV,lab_fill=(250,250,250),scale=1.0,top_off=0.0,bgmode=blue,name_bg='interp')
TR=(4,4,113,138); NR=(-14,139,139,159)
def nd(img,box): draw_name(img,box,'L',RED,'MORENO',size=18,stroke=0,gap=3,ncolor=NAV)
out=shift2(im,S,TR,NR,len(S)-1,u.crop(TR),lambda i,b:None,tmf=lambda a:np.zeros(a.shape[:2],bool),clear=lambda img,b:img.copy())
GRN=(28,150,40)
N=[('L','MORENO'),('W','CHAPOLIN'),('L','ALMABAYEV'),('W','SILVA'),('L','PEREZ'),('W','KAVANAGH'),('L','TEMIROV'),('W','SUMURDAERJI'),('W','VAN'),('W','HADLEY'),('W','MAKSUM'),('L','ESTEVAM'),('L','DURDEN')]
for (x,y),(l,n) in zip(S,N):
    oy={200:140,368:141,540:145,713:147}[y]
    box=(max(0,x-8),y+max(139,oy-1),min(out.width,x+133),min(out.height-1,y+oy+22))
    erase_interp(out,box,blur=1)
    draw_name(out,(x,y+oy,x+uw,y+oy+17),l,GRN if l=='W' else RED,n,size=18 if len(n)<10 else 16,stroke=0,gap=3,ncolor=(10,14,24))
out.save('/home/claude/work/u335/charles-johnson.jpg',quality=93)
u.resize((uw*4,uh*4),Image.NEAREST).save('/home/claude/work/u335/z3.png')
out.crop((0,180,720,891)).save('/home/claude/work/u335/z.png')
retext(out,(353,62,480,102),'20-10-0',32,(250,250,250),fill=(224,0,2),kind='rob')
out.save('/home/claude/work/u335/charles-johnson.jpg',quality=93)
out.crop((300,40,560,110)).resize((780,210)).save('/home/claude/work/u335/z.png')
