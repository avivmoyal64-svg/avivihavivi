from u335kit import *
im=Image.open('/home/claude/work/u335/ewing_orig.jpg').convert('RGB')
tpl=im.crop((8,716,150,886))     # Estevam tile (TKO)
GRN=(40,200,60)
u=new_unit(tpl,(10,8,131,150),(40,140,102,170),(46,145,97,166),'DEC',24,espn_face2('e4237015',False,cw=0.42,top=0.04,aspect=1.17),(0,0,1,1),'W',GRN,'',1,
           scale=1.0,top_off=0.0,bgmode='edges',name_bg='solid',lab_fill=(250,250,250))
im.paste(u,(8,496))
src=Image.open('/home/claude/work/u335/ewing_orig.jpg').convert('RGB')
# name strip: clear '? BASHARAT' and write 'W PHILLIPS'
b=(4,670,160,716); inpaint_text(im,b)
draw_name(im,(0,672,162,714),'W',GRN,'PHILLIPS',size=31,stroke=0,gap=7,ncolor=(242,242,242))
im.save('/home/claude/work/u335/ethyn-ewing.jpg',quality=93)
im.crop((0,480,360,936)).save('/home/claude/work/u335/z.png')
retext(im,(50,234,98,272),'11',44,(245,245,245),fill=(0,0,0),kind='carlito')
retext(im,(298,234,327,272),'3',44,(245,245,245),kind='carlito',inpaint=True)
retext(im,(193,109,244,124),'11-2-0',14,(12,4,4),fill=tuple(int(v) for v in np.asarray(src)[121,240]),kind='anton')
im.save('/home/claude/work/u335/ethyn-ewing.jpg',quality=93)
im.crop((0,100,340,280)).resize((1020,540),Image.NEAREST).save('/home/claude/work/u335/z.png')
