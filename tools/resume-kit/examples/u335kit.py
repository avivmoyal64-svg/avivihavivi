import sys; sys.path.insert(0,'/home/claude/work')
from tilekit import *
import cv2
R='/home/claude/avivihavivi/r/'
def frames(img, cond, minw, maxw, minh, maxh):
    a=np.asarray(img).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    m=cond(r,g,b).astype('uint8')
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(m,8)
    out=[]
    for i in range(1,n):
        x,y,w,h,ar=st[i]
        if minw<=w<=maxw and minh<=h<=maxh: out.append((x,y,x+w,y+h))
    out.sort(key=lambda t:(round(t[1]/20),t[0]))
    return out
def runs(v):
    out=[];s=None
    for i,x in enumerate(list(v)+[False]):
        if x and s is None: s=i
        if not x and s is not None: out.append((s,i-1)); s=None
    return out
def scan(img, cond, y=None, x=None, minrun=1):
    a=np.asarray(img).astype(int)
    line=a[y] if y is not None else a[:,x]
    m=cond(line[:,0],line[:,1],line[:,2])
    return [r for r in runs(m) if r[1]-r[0]+1>=minrun]
def grid(rows):
    """rows: list of (x0, pitch, n, y0); returns top-left list"""
    return [(round(x0+i*p), y0) for x0,p,n,y0 in rows for i in range(n)]
def preview(img, slots, uw, uh, out, scale=2, crop=None):
    c=img.copy(); d=ImageDraw.Draw(c)
    for i,(x,y) in enumerate(slots): d.rectangle([x,y,x+uw-1,y+uh-1],outline=(0,255,255)); d.text((x+2,y+2),str(i),fill=(255,255,0))
    if crop: c=c.crop(crop)
    c.resize((c.width*scale,c.height*scale)).save(out)
DL='/home/claude/work/dl/'
def espn_face(fid, grey=False, cw=0.62, top=0.0):
    f=Image.open(DL+fid+'.png').convert('RGBA')
    if grey:
        L,A=f.convert('L'),f.split()[3]; f=Image.merge('RGBA',(L,L,L,A))
    W,H=f.size; c=int(W*cw); y0=int(H*top); f=f.crop(((W-c)//2,y0,(W-c)//2+c,y0+c))
    return f
def fill_inner(t, inner, cols=2):
    a=np.asarray(t).copy(); x0,y0,x1,y1=inner
    for y in range(y0,y1):
        e=np.concatenate([a[y,x0:x0+cols],a[y,x1-cols:x1]]).astype(float)
        a[y,x0:x1]=np.median(e,axis=0)
    return Image.fromarray(a)
def new_unit(tpl, inner, lab_out, lab_in, method, lab_size, face, name_box, letter, lcol, name, nsize,
             ncol=(240,240,240), scale=1.0, top_off=0.0, stroke=0, lab_txt=(12,12,12), font_kind='anton', lab_fill=None, dy=0):
    t=fill_inner(tpl, inner)
    (put_face2 if face.height!=face.width else put_face)(t, inner, face, scale=scale, top_off=top_off)
    t.paste(tpl.crop(lab_out), lab_out[:2])
    d=ImageDraw.Draw(t)
    fc=lab_fill or tuple(int(v) for v in np.median(np.asarray(tpl.crop(lab_in)).reshape(-1,3),axis=0))
    d.rectangle([lab_in[0],lab_in[1],lab_in[2]-1,lab_in[3]-1], fill=fc)
    text_center(t, lab_in, method, lab_size, lab_txt, kind=font_kind)
    inpaint_text(t, name_box)
    draw_name(t, name_box, letter, lcol, name, size=nsize, stroke=stroke, gap=3, ncolor=ncol, dy=dy)
    return t
def shift_in(img, slots, uw, uh, n_units, unit0, bg_fix=None):
    src=img.copy(); out=img.copy()
    crops=[src.crop((x,y,x+uw,y+uh)) for x,y in slots[:n_units]]
    out.paste(unit0, slots[0])
    for i,c in enumerate(crops):
        if i+1<len(slots): out.paste(c, slots[i+1])
    return out
def fill_inner(t, inner, cols=2, mode='red'):
    a=np.asarray(t).copy(); x0,y0,x1,y1=inner
    reg=a[y0:y1,x0:x1].astype(int)
    if mode=='edges':
        for i,y in enumerate(range(y0,y1)):
            e=np.concatenate([reg[i,:3],reg[i,-3:]]); a[y,x0:x1]=np.median(e,axis=0)
        out=Image.fromarray(a); out.paste(out.crop(inner).filter(ImageFilter.GaussianBlur(1.5)),inner[:2]); return out
    if mode=='red': m=(reg[...,0]-np.maximum(reg[...,1],reg[...,2]))>70
    elif callable(mode): m=mode(reg)
    else: m=None
    glob=np.median(reg[m],axis=0) if m is not None and m.sum()>20 else np.median(reg.reshape(-1,3),axis=0)
    prev=glob
    for i,y in enumerate(range(y0,y1)):
        if m is not None and m[i].sum()>=3: c=np.median(reg[i][m[i]],axis=0); prev=c
        else: c=prev
        a[y,x0:x1]=c
    out=Image.fromarray(a)
    blur=out.crop(inner).filter(ImageFilter.GaussianBlur(1.5)); out.paste(blur,inner[:2])
    return out
def new_unit(tpl, inner, lab_out, lab_in, method, lab_size, face, name_box, letter, lcol, name, nsize,
             ncol=(240,240,240), scale=1.0, top_off=0.0, stroke=0, lab_txt=(12,12,12), font_kind='anton', lab_fill=None, dy=0,
             bgmode='red', name_bg=None, gap=3):
    t=fill_inner(tpl, inner, mode=bgmode)
    (put_face2 if face.height!=face.width else put_face)(t, inner, face, scale=scale, top_off=top_off)
    t.paste(tpl.crop(lab_out), lab_out[:2])
    d=ImageDraw.Draw(t)
    fc=lab_fill or tuple(int(v) for v in np.median(np.asarray(tpl.crop(lab_in)).reshape(-1,3),axis=0))
    d.rectangle([lab_in[0],lab_in[1],lab_in[2]-1,lab_in[3]-1], fill=fc)
    text_center(t, lab_in, method, lab_size, lab_txt, kind=font_kind)
    if name_bg=='solid':
        reg=np.asarray(t.crop(name_box)).reshape(-1,3); dark=reg[reg.max(1)<70]
        c=tuple(int(v) for v in (np.median(dark,axis=0) if len(dark) else [10,10,10]))
        d.rectangle([name_box[0],name_box[1],name_box[2]-1,name_box[3]-1],fill=c)
    elif name_bg=='interp': erase_interp(t, name_box, blur=1)
    else: inpaint_text(t, name_box)
    draw_name(t, name_box, letter, lcol, name, size=nsize, stroke=stroke, gap=gap, ncolor=ncol, dy=dy)
    return t
def textmask(a, thr=150, sat_thr=80):
    a=a.astype(int); mx=a.max(2); sat=mx-a.min(2)
    return (mx>thr)|((sat>sat_thr)&(mx>100))
def clear_names(img, boxes, r=4, thr=140, sat_thr=55):
    a=np.asarray(img)[..., ::-1].copy(); M=np.zeros(a.shape[:2],'uint8')
    for b in boxes:
        b=(max(0,b[0]),max(0,b[1]),min(img.width,b[2]),min(img.height,b[3]))
        a0=np.asarray(img.crop(b)).astype(int); mx=a0.max(2); sat=mx-a0.min(2); m=(mx>thr)|((sat>sat_thr)&(mx>75))
        M[b[1]:b[3],b[0]:b[2]]|=(m*255).astype('uint8')
    M=cv2.dilate(M,np.ones((5,5),np.uint8))
    return Image.fromarray(cv2.inpaint(a,M,r,cv2.INPAINT_TELEA)[..., ::-1].copy())
GAP=9
def shift2(img, slots, tile_rel, name_rel, n_units, new_tile, new_name_draw, extend=None, tmf=None, clear=None):
    """slots: unit origins in order. tile_rel=(x0,y0,x1,y1) of the tile rectangle inside a unit; name_rel likewise for the name text.
    new_tile: tile image (tile_rel size). new_name_draw(img, box): draws the new name into the box."""
    src=img.copy()
    tiles=[src.crop((x+tile_rel[0],y+tile_rel[1],x+tile_rel[2],y+tile_rel[3])) for x,y in slots[:n_units]]
    nb=lambda s:(s[0]+name_rel[0],s[1]+name_rel[1],s[0]+name_rel[2],s[1]+name_rel[3])
    names=[]
    for s in slots[:n_units]:
        c=src.crop(nb(s)); a=np.asarray(c).astype(int); mx=a.max(2); sat=mx-a.min(2)
        tm=tmf(a) if tmf else ((mx>140)|((sat>55)&(mx>75)))
        cols=tm.sum(0)>0; segs=runs(cols); cx=c.width/2
        # merge segments separated by small gaps, keep the group around the centre
        groups=[]
        for a0,b0 in segs:
            if groups and a0-groups[-1][1]<=GAP: groups[-1][1]=b0
            else: groups.append([a0,b0])
        keep=np.zeros_like(cols)
        best=min(groups,key=lambda g:0 if g[0]<=cx<=g[1] else min(abs(g[0]-cx),abs(g[1]-cx))) if groups else None
        if best: keep[best[0]:best[1]+1]=True
        tm=tm&keep[None,:]
        mk=Image.fromarray((tm*255).astype('uint8')).filter(ImageFilter.MaxFilter(3))
        names.append((c,mk))
    out=clear(src,[nb(s) for s in slots[:min(len(slots),n_units+1)]]) if clear else clear_names(src,[nb(s) for s in slots[:min(len(slots),n_units+1)]])
    for i,s in enumerate(slots):
        if i>n_units: break
        if i==0: t=new_tile
        else: t=tiles[i-1]
        out.paste(t,(s[0]+tile_rel[0],s[1]+tile_rel[1]))
        if i==0: new_name_draw(out, nb(s))
        else: c,mk=names[i-1]; out.paste(c,nb(s)[:2],mk)
    return out
def espn_face(fid, grey=False, cw=0.42, top=0.04):
    f=Image.open(DL+fid+'.png').convert('RGBA')
    if grey:
        L,A=f.convert('L'),f.split()[3]; f=Image.merge('RGBA',(L,L,L,A))
    W,H=f.size; c=int(W*cw); y0=int(H*top); f=f.crop(((W-c)//2,y0,(W-c)//2+c,y0+c))
    return f
def retext(img, box, txt, size, color=(245,245,245), fill=None, shear=0.0, kind='anton', inpaint=False, align='center', dy=0):
    """replace the text in box: fill (or inpaint) the box, then draw txt"""
    if inpaint: inpaint_text(img, box)
    elif fill is not None or True:
        if fill is None:
            reg=np.asarray(img.crop(box)).reshape(-1,3).astype(int); mn=reg.min(1)
            fill=tuple(int(v) for v in np.median(reg[mn<90],axis=0))
        ImageDraw.Draw(img).rectangle([box[0],box[1],box[2]-1,box[3]-1],fill=fill)
    if kind=='carlito':
        f=ImageFont.truetype('/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf',size)
    elif kind=='rob':
        f=ImageFont.truetype(ROBOTO,size); f.set_variation_by_axes([800,80])
    else: f=font(size,kind)
    d0=ImageDraw.Draw(Image.new('L',(1,1)))
    b=d0.textbbox((0,0),txt,font=f); w,h=b[2]-b[0],b[3]-b[1]
    pad=int(h*abs(shear))+4
    m=Image.new('L',(w+2*pad,h+4),0); ImageDraw.Draw(m).text((pad-b[0],2-b[1]),txt,font=f,fill=255)
    if shear: m=m.transform(m.size,Image.AFFINE,(1,shear,-shear*m.height/2,0,1,0),Image.BICUBIC)
    bw,bh=box[2]-box[0],box[3]-box[1]
    x=box[0]+(bw-m.width)//2 if align=='center' else box[0]-pad
    y=box[1]+(bh-m.height)//2+dy
    img.paste(Image.new('RGB',m.size,color),(x,y),m)

def put_face2(img, inner, face, scale=1.0, top_off=0.0, xshift=0):
    x0,y0,x1,y1=inner; w=x1-x0; h=y1-y0
    fw=int(w*scale); fh=int(face.height*fw/face.width)
    f=face.resize((fw,fh),Image.LANCZOS)
    layer=Image.new('RGBA',img.size,(0,0,0,0)); layer.paste(f,(x0+(w-fw)//2+xshift,y0+int(h*top_off)),f)
    clip=Image.new('L',img.size,0); ImageDraw.Draw(clip).rectangle([x0,y0,x1-1,y1-1],fill=255)
    layer.putalpha(Image.fromarray(np.minimum(np.asarray(layer.split()[3]),np.asarray(clip))))
    base=img.convert('RGBA'); base.alpha_composite(layer); img.paste(base.convert('RGB'))
def espn_face2(fid, grey=False, cw=0.42, top=0.04, aspect=1.3):
    f=Image.open(DL+fid+'.png').convert('RGBA')
    if grey:
        L,A=f.convert('L'),f.split()[3]; f=Image.merge('RGBA',(L,L,L,A))
    W,H=f.size; c=int(W*cw); y0=int(H*top); ch=min(H-y0,int(c*aspect)); f=f.crop(((W-c)//2,y0,(W-c)//2+c,y0+ch))
    return f
