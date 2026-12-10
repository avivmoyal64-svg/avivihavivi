import sys; sys.path.insert(0,'/home/claude/work')
from PIL import Image, ImageDraw
import numpy as np, cv2
R='/home/claude/avivihavivi/r/'; O='/home/claude/work/soon/'
def inpaint_rects(img, rects, r=9):
    a=np.asarray(img)[..., ::-1].copy(); m=np.zeros(a.shape[:2],'uint8')
    for b in rects: m[b[1]:b[3], b[0]:b[2]]=255
    out=cv2.inpaint(a,m,r,cv2.INPAINT_TELEA)[..., ::-1]
    # soften the fill a bit so it reads as background, not streaks
    bl=cv2.GaussianBlur(out,(0,0),6); mm=cv2.GaussianBlur(m.astype(float)/255,(0,0),3)[...,None]
    return Image.fromarray((out*(1-mm)+bl*mm).astype('uint8'))
def move(img, src, cells, moves, vacate):
    """cells: list of boxes in src; moves: list of (from_idx,to_idx); vacate: indexes to inpaint"""
    pieces={i:src.crop(cells[i]) for i,_ in moves}
    img=inpaint_rects(img,[cells[i] for i in set([m[1] for m in moves])|set(vacate)])
    for f,t in moves: img.paste(pieces[f], cells[t][:2])
    return img
# Ewing: drop the Basharat tile
im=Image.open(R+'ethyn-ewing.jpg').convert('RGB')
inpaint_rects(im,[(6,494,162,716)]).save(O+'ethyn-ewing.jpg',quality=93)

def textmask(a, box):
    x0,y0,x1,y1=box; r=a[y0:y1,x0:x1].astype(int)
    mx=r.max(2); m=(mx>135)|((r[...,1]>140)&(r[...,0]<130))
    return m
def shift_grid(slug, tiles, names, order, out, ndy=None):
    """order: list of source slot index for each target slot (None = empty)"""
    im=Image.open(R+slug+'.jpg').convert('RGB'); a=np.asarray(im)
    M=np.zeros(a.shape[:2],'uint8')
    for t in tiles: M[t[1]-2:t[3]+3, t[0]-2:t[2]+3]=255
    tm={}
    for i,b in enumerate(names):
        m=textmask(a,b); tm[i]=m
        mm=np.zeros(a.shape[:2],'uint8'); mm[b[1]:b[3],b[0]:b[2]]=m*255
        M|=cv2.dilate(mm,np.ones((7,7),np.uint8))
    out_a=cv2.inpaint(a[..., ::-1].copy(),M,9,cv2.INPAINT_TELEA)[..., ::-1]
    bl=cv2.GaussianBlur(out_a,(0,0),5); mf=cv2.GaussianBlur(M.astype(float)/255,(0,0),2)[...,None]
    res=Image.fromarray((out_a*(1-mf)+bl*mf).astype('uint8'))
    for ti,si in enumerate(order):
        if si is None: continue
        st,dt=tiles[si],tiles[ti]
        res.paste(im.crop((st[0]-2,st[1]-2,st[2]+3,st[3]+3)),(dt[0]-2,dt[1]-2))
        dx,dy=dt[0]-st[0],dt[1]-st[1]
        if ndy: dy+=ndy.get(ti,0)
        b=names[si]; crop=im.crop(b); m=Image.fromarray((tm[si]*255).astype('uint8')).filter(__import__('PIL.ImageFilter',fromlist=['x']).MaxFilter(3))
        res.paste(crop,(b[0]+dx,b[1]+dy),m)
    res.save(O+slug+'.jpg',quality=93); return res
shift_grid('damian-pinas',
   [(23,404,163,583),(204,404,345,583),(22,655,164,835),(204,656,345,835)],
   [(12,588,196,636),(196,588,352,636),(12,838,196,880),(196,838,352,880)],
   [1,2,3,None],'',None)
shift_grid('baisangur-susurkaev',
   [(9,418,143,589),(179,418,313,589),(9,640,143,811),(180,639,315,811)],
   [(2,594,172,636),(172,594,325,636),(2,816,172,874),(172,816,325,874)],
   [1,2,3,None],'',{1:-10})
