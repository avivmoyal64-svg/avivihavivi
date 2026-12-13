import sys; sys.path.insert(0,'/home/claude/work')
exec(open('/home/claude/work/gen_profile.py').read())
R='/home/claude/avivihavivi/r/'
for s in ['gabriel-santos','ion-cutelaba','islam-dulatov','levan-chokheli','magomed-tuchalov','mairon-santos']:
    Image.open(f'/home/claude/avivihavivi/p/{s}.webp').convert('RGB').save(DL+f'own_{s}.png')
    im=Image.open(R+s+'.jpg').convert('RGB'); a=np.asarray(im).astype(int)
    rows=[y for y in range(300,im.height) if (a[y].min(1)>200).sum()>100]
    Y0=rows[0]
    # photo goes under the existing picture: only blend where the picture is background (dark), so text stays on top
    base=im.copy(); hero(base,{'photo':f'own_{s}'},Y0)
    b=np.asarray(base).astype(float)
    lum=a.max(2); keep=(lum>120)[...,None]                       # bright text / flag stripes / badges stay
    out=np.where(keep,a,b).astype('uint8')
    Image.fromarray(out).save(f'/home/claude/work/bg/{s}.jpg',quality=93)
    print(s,Y0)
