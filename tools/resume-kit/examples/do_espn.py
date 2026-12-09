"""Put ESPN headshots (transparent PNG) into silhouette tiles of the generated-style pictures. Run after do_gen.py."""
import sys; sys.path.insert(0, '/home/claude/work')
exec(open('/home/claude/work/do_gen.py').read().split('X4 = ')[0])   # helpers: label_box, etc.
DL = '/home/claude/work/dl/'
BGC = (245, 245, 245)

def headshot(name, iw, ih, grey):
    im = Image.open(DL + name + '.png').convert('RGBA')
    im = im.resize((600, int(im.height * 600 / im.width)), Image.LANCZOS) if im.width != 600 else im
    Z = 1.0                                 # zoom out so framing matches the site's other headshot tiles
    ch = int(im.height * Z); cw = int(ch * iw / ih)
    canvas = Image.new('RGBA', (max(cw, im.width), ch), (0, 0, 0, 0))
    canvas.paste(im, ((canvas.width - im.width) // 2, ch - im.height), im)
    x0 = (canvas.width - cw) // 2
    im = canvas.crop((x0, 0, x0 + cw, ch)).resize((iw, ih), Image.LANCZOS)
    bg = Image.new('RGBA', (iw, ih), BGC + (255,)); bg.alpha_composite(im)
    out = bg.convert('RGB')
    return out.convert('L').convert('RGB') if grey else out

def put(img, slot, TW, TH, lab_rows, name, grey, inset=3):
    x, y = slot
    t = img.crop((x, y, x + TW, y + TH))
    lb = label_box(t, *lab_rows); lab = t.crop(lb)
    a = np.asarray(t).astype(int)
    hdr = (a[inset + 2:inset + 20, 10:TW - 10].max(axis=2) > 150).sum() > 15   # promo header text at the top?
    head = t.crop((inset, inset, TW - inset, inset + 20)) if hdr else None
    iw, ih = TW - 2 * inset, TH - 2 * inset
    t.paste(headshot(name, iw, ih, grey), (inset, inset))
    if head is not None: t.paste(head, (inset, inset))
    t.paste(lab, lb[:2])
    img.paste(t, (x, y))

X4 = [26, 187, 347, 508]; TW4, TH4 = 147, 183
s4 = lambda i, y0=433: (X4[i % 4], y0 + 236 * (i // 4))
X6 = [26, 170, 313, 457, 601, 744]; TW6, TH6 = 130, 162
s6 = lambda i: (X6[i % 6], 433 + 210 * (i // 6))

jobs = {
 'ion-cutelaba': (s6, TW6, TH6, (130, 162), [(0,'tuchalov',True),(2,'sy',False),(3,'bukauskas',True),(4,'aslan',False),(5,'erslan',False),(6,'lins',True),
     (7,'boser',False),(8,'nzechukwu',True),(10,'spann',True),(11,'clark',False),(12,'jacoby',False),(17,'antigulov',False),(18,'dasilva',False),(20,'wilson',False),(21,'cirkunov',True)]),
 'magomed-tuchalov': (s4, TW4, TH4, (150, 183), [(0,'cutelaba',False)]),
 'mairon-santos': (s4, TW4, TH4, (150, 183), [(1,'naimov',False),(2,'yusuff',False),(3,'marshall',False),(4,'ofli',False)]),
 'gabriel-santos': (s4, TW4, TH4, (150, 183), [(1,'jenkins',False),(2,'yizha',False),(3,'onama',True)]),
 'islam-dulatov': (s4, TW4, TH4, (150, 183), [(0,'chokheli',True),(1,'fugitt',False)]),
 'levan-chokheli': (lambda i: s4(i, 393), TW4, TH4, (150, 183), [(0,'dulatov',False),(1,'shahbazyan',False),(3,'larkin',True),(4,'homasi',False)]),
}
for slug, (sf, TW, TH, lr, items) in jobs.items():
    img = Image.open(W + f'out_{slug}.jpg').convert('RGB')
    for i, n, g in items:
        put(img, sf(i), TW, TH, lr, n, g)
    img.save(W + f'out_{slug}.jpg', quality=93)
