"""Generate a new-profile resume picture in the site's generated dark template
(same look as r/gabriel-santos.jpg / r/ion-cutelaba.jpg)."""
import sys; sys.path.insert(0, '/home/claude/work')
from tilekit import *
exec(open('/home/claude/work/do_gen.py').read().split('X4 = ')[0])   # label_box, draw_label_name, colours
from PIL import ImageChops

BG = (7, 8, 12)
WHITE = (240, 240, 241); BLUE = (98, 152, 214); REDC = (212, 50, 56); GREY = (158, 163, 172); DIV = (78, 80, 88)
GOLD = (232, 182, 50)
DL = '/home/claude/work/dl/'
TM = '/home/claude/work/tmpl/'


def rob(size, wght=700):
    f = ImageFont.truetype(ROBOTO, size); f.set_variation_by_axes([wght, 100]); return f


def text_top(d, xy, txt, f, fill, **kw):
    """draw so that the glyph box's top-left lands at xy"""
    b = d.textbbox((0, 0), txt, font=f)
    d.text((xy[0] - b[0], xy[1] - b[1]), txt, font=f, fill=fill, **kw)
    return b[2] - b[0], b[3] - b[1]


def spaced(d, xy, txt, f, fill, sp):
    x, y = xy
    b0 = d.textbbox((0, 0), 'H', font=f)
    for ch in txt:
        if ch == ' ':
            x += f.size * 0.3 + sp; continue
        b = d.textbbox((0, 0), ch, font=f)
        d.text((x - b[0], y - b0[1]), ch, font=f, fill=fill)
        x += (b[2] - b[0]) + sp
    return x - xy[0] - sp


def italic_text(img, xy, txt, f, fill, shear=0.2):
    """render text, shear it to fake italics, paste with top-left at xy"""
    d0 = ImageDraw.Draw(img)
    b = d0.textbbox((0, 0), txt, font=f)
    w, h = b[2] - b[0] + int((b[3] - b[1]) * shear) + 4, b[3] - b[1] + 2
    m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).text((-b[0] + int(h * shear), -b[1]), txt, font=f, fill=255)
    m = m.transform(m.size, Image.AFFINE, (1, shear, 0, 0, 1, 0), Image.BICUBIC)
    col = Image.new('RGB', m.size, fill)
    img.paste(col, xy, m)
    return w, h


# ---------- flags ----------
def flag_usa(w, h):
    im = Image.new('RGB', (w, h), (255, 255, 255)); d = ImageDraw.Draw(im)
    sh = h / 13
    for i in range(13):
        if i % 2 == 0: d.rectangle([0, int(i * sh), w, int((i + 1) * sh)], fill=(178, 34, 52))
    cw, ch = int(w * 0.4), int(sh * 7)
    d.rectangle([0, 0, cw, ch], fill=(60, 59, 110))
    for r in range(9):
        for c in range(11 if r % 2 == 0 else 10):
            if c >= (6 if r % 2 == 0 else 5): continue
            x = cw * (c + (0.5 if r % 2 == 0 else 1.0)) / 6.0; y = ch * (r + 0.5) / 9
            rr = max(1, int(ch / 30)); d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255))
    return im


def star(d, cx, cy, R, fill):
    import math
    pts = []
    for i in range(10):
        r = R if i % 2 == 0 else R * 0.4
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


def flag_chile(w, h):
    im = Image.new('RGB', (w, h), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, h // 2, w, h], fill=(213, 43, 30))
    d.rectangle([0, 0, h // 2, h // 2], fill=(0, 57, 166))
    star(d, h // 4, h // 4, h * 0.13, (255, 255, 255))
    return im


FLAGS = {'USA': flag_usa, 'CHILE': flag_chile}


def background(W, H, flag):
    bg = Image.new('RGB', (W, H), BG)
    a = np.zeros((H, W, 3), float) + BG
    yy, xx = np.mgrid[0:H, 0:W]
    glow = np.exp(-(((xx - W * 0.75) / (W * 0.45)) ** 2 + ((yy - 120) / 260) ** 2))
    a += glow[..., None] * np.array([10, 10, 14])
    bg = Image.fromarray(a.clip(0, 255).astype('uint8'))
    fw, fh = int(W * 0.62), int(W * 0.62 * 0.62)
    fl = FLAGS[flag](fw, fh).rotate(-9, resample=Image.BICUBIC, expand=True, fillcolor=(0, 0, 0)).filter(ImageFilter.GaussianBlur(6))
    m = Image.new('L', fl.size, 0)
    mm = FLAGS[flag](fw, fh).convert('L').point(lambda v: 255).rotate(-9, resample=Image.BICUBIC, expand=True)
    al = np.asarray(mm).astype(float) / 255
    fx, fy = W - fl.width + int(W * 0.06), -int(fl.height * 0.12)
    X = np.arange(fl.width)[None, :] + fx; Y = np.arange(fl.height)[:, None] + fy
    fade = np.clip((X - W * 0.42) / (W * 0.35), 0, 1) * np.clip((440 - Y) / 260, 0, 1)
    alpha = (al * fade * 0.30 * 255).astype('uint8')
    bg.paste(fl, (fx, fy), Image.fromarray(alpha))
    return bg


def silhouette_tile(TW, TH, kind):
    """clean silhouette tile with a DEC label, cut from the original template pictures"""
    if kind == 6:
        return Image.open(TM + 'cutelaba_orig.jpg').convert('RGB').crop((313, 433, 313 + TW, 433 + TH))
    return Image.open(TM + 'gsantos_orig.jpg').convert('RGB').crop((187, 433, 187 + TW, 433 + TH))


def set_label(t, text, size, lab_rows):
    lb = label_box(t, *lab_rows)
    d = ImageDraw.Draw(t)
    # restore what's under the old label: repaint from the same rows of a clean tile column outside the label
    src = t.copy()
    for x in range(lb[0], lb[2]):
        pass
    f = font(size); b = d.textbbox((0, 0), text, font=f)
    pad = 9 if size > 19 else 7
    w = b[2] - b[0] + 2 * pad
    cx = t.width // 2
    box = (cx - w // 2, lb[1], cx - w // 2 + w, lb[3])
    d.rectangle([box[0], box[1], box[2] - 1, box[3] - 1], fill=(250, 250, 250))
    text_center(t, box, text, size, (12, 12, 14))


def headshot(name, iw, ih, grey):
    im = Image.open(DL + name + '.png').convert('RGBA')
    if im.width != 600: im = im.resize((600, int(im.height * 600 / im.width)), Image.LANCZOS)
    cw = int(im.height * iw / ih); x0 = (im.width - cw) // 2
    im = im.crop((x0, 0, x0 + cw, im.height)).resize((iw, ih), Image.LANCZOS)
    bg = Image.new('RGBA', (iw, ih), (245, 245, 245, 255)); bg.alpha_composite(im)
    out = bg.convert('RGB')
    return out.convert('L').convert('RGB') if grey else out


def make_tile(TW, TH, kind, method, face, grey, header, lab_rows, lab_size):
    base = silhouette_tile(TW, TH, kind)
    t = base.copy()
    lb = label_box(base, *lab_rows)
    if face:
        inset = 3
        t.paste(headshot(face, TW - 2 * inset, TH - 2 * inset, grey), (inset, inset))
        t.paste(base.crop(lb), lb[:2])        # keep the white label box shape, text replaced below
    else:
        # silhouette: widen the area behind the label using the silhouette body colour row-by-row
        pass
    # clear the old label (DEC) and draw the new one
    d = ImageDraw.Draw(t)
    if not face:
        # paint old label area with the pixels of the silhouette body (sampled just above the label)
        for y in range(lb[1], lb[3]):
            row = np.asarray(base.crop((0, lb[1] - 2, TW, lb[1] - 1))).copy()
            t.paste(Image.fromarray(row), (0, y))
        # keep frame rows at the bottom intact
        t.paste(base.crop((0, TH - 3, TW, TH)), (0, TH - 3))
        t.paste(base.crop((0, lb[1], 3, TH)), (0, lb[1])); t.paste(base.crop((TW - 3, lb[1], TW, TH)), (TW - 3, lb[1]))
    f = font(lab_size); b = d.textbbox((0, 0), method, font=f)
    pad = 9 if lab_size > 19 else 7
    w = b[2] - b[0] + 2 * pad; cx = TW // 2
    box = (cx - w // 2, lb[1], cx - w // 2 + w, lb[3])
    d.rectangle([box[0], box[1], box[2] - 1, box[3] - 1], fill=(250, 250, 250))
    text_center(t, box, method, lab_size, (12, 12, 14))
    if header:
        if face:
            hb = base.crop((3, 3, TW - 3, 22)); t.paste(hb, (3, 3))
        F = rob(11 if kind == 4 else 10, 700)
        wtxt = spaced(ImageDraw.Draw(Image.new('RGB', (1, 1))), (0, 0), header, F, (0, 0, 0), 1.4)
        spaced(d, ((TW - wtxt) / 2, 11), header, F, (206, 210, 222), 1.4)
    return t


def name_line(img, cx, cy, letter, name, size):
    d = ImageDraw.Draw(img); f = font(size)
    lc = GREEN if letter == 'W' else RED if letter == 'L' else GOLD
    lb = d.textbbox((0, 0), letter, font=f); nb = d.textbbox((0, 0), name, font=f)
    gap = 6 if size > 18 else 5
    tot = (lb[2] - lb[0]) + gap + (nb[2] - nb[0]); x = cx - tot / 2
    y = cy - (nb[1] + nb[3]) / 2
    d.text((x - lb[0], y), letter, font=f, fill=lc)
    d.text((x + (lb[2] - lb[0]) + gap - nb[0], y), name, font=f, fill=NAMEC)


def hero_img(key):
    """the profiled fighter's own photo: transparent ESPN png (dl/<key>.png) or a white-background site photo (knocked out)"""
    im = Image.open(DL + key + '.png').convert('RGBA')
    a = np.asarray(im).copy()
    if a[..., 3].min() > 250:      # no transparency: remove the white background by flood fill from the edges
        rgb = a[..., :3].astype(int); white = rgb.min(2) > 232
        h, w = white.shape; mask = np.zeros((h, w), bool)
        from collections import deque
        q = deque([(y, x) for y in range(h) for x in (0, w - 1) if white[y, x]] + [(y, x) for x in range(w) for y in (0,) if white[y, x]])
        for y, x in q: mask[y, x] = True
        while q:
            y, x = q.popleft()
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                yy, xx = y + dy, x + dx
                if 0 <= yy < h and 0 <= xx < w and white[yy, xx] and not mask[yy, xx]: mask[yy, xx] = True; q.append((yy, xx))
        a[..., 3] = np.where(mask, 0, 255)
        im = Image.fromarray(a); im.putalpha(im.split()[3].filter(ImageFilter.GaussianBlur(1)))
    bb = im.split()[3].getbbox()
    return im.crop(bb) if bb else im


def hero(img, P, Y0):
    """big photo of the fighter in the top-right of the background, fading into the dark at its left and bottom edges"""
    if not P.get('photo'): return
    try: f = hero_img(P['photo'])
    except Exception as e: print('no hero photo', P.get('photo'), e); return
    W = img.width
    th = int(Y0 - 10) if W > 700 else int(Y0 - 8)          # photo reaches down to the first row of tiles
    tw = int(f.width * th / f.height)
    if tw > W * 0.72: tw = int(W * 0.72); th = int(f.height * tw / f.width)
    f = f.resize((tw, th), Image.LANCZOS)
    x = W - tw + int(tw * 0.06); y = Y0 - th - 4
    al = np.asarray(f.split()[3]).astype(float) / 255
    xx = np.arange(tw)[None, :] / tw; yy = np.arange(th)[:, None] / th
    fade = np.clip(xx / 0.28, 0, 1) * np.clip((1 - yy) / 0.22, 0, 1)
    rgb = np.asarray(f.convert('RGB')).astype(float) * 0.92
    base = np.asarray(img.crop((x, max(0, y), x + tw, y + th))).astype(float)
    if y < 0: rgb = rgb[-y:]; al = al[-y:]; fade = fade[-y:]
    m = (al * fade)[..., None]
    out = (rgb[:base.shape[0], :base.shape[1]] * m[:base.shape[0], :base.shape[1]] + base * (1 - m[:base.shape[0], :base.shape[1]])).clip(0, 255).astype('uint8')
    img.paste(Image.fromarray(out), (x, max(0, y)))


def build(P, out):
    six = len(P['fights']) > 8
    if six:
        W = 900; X = [26, 170, 313, 457, 601, 744]; TW, TH = 130, 162; pitch = 210; ncy = 180.5; nsize = 17; lab_rows = (130, 162); lsz = 17; kind = 6
    else:
        W = 680; X = [26, 187, 347, 508]; TW, TH = 147, 183; pitch = 236; ncy = 204.5; nsize = 21; lab_rows = (150, 183); lsz = 20; kind = 4
    n = len(P['fights']); cols = len(X); rows = (n + cols - 1) // cols
    Y0 = 433 if P.get('nick') else 403
    H = Y0 + (rows - 1) * pitch + TH + (685 - 433 - TH)
    img = background(W, H, P['flag'])
    hero(img, P, Y0)
    d = ImageDraw.Draw(img)
    off = 0 if P.get('nick') else -30
    text_top(d, (26, 28), P['first'].upper(), font(47), WHITE)
    text_top(d, (26, 75), P['last'].upper(), font(100), WHITE)
    if P.get('nick'):
        text_top(d, (26, 178), '«' + P['nick'].upper() + '»', font(21), BLUE)
    y = 220 + off
    w1, _ = text_top(d, (26, y), 'UFC', font(40), REDC)
    w2, _ = text_top(d, (26 + w1 + 10, y), 'CAREER', font(40), WHITE)
    fx = 26 + w1 + 10 + w2 + 13
    fl = FLAGS[P['flag']](49, 31)
    d.rectangle([fx, y, fx + 52, y + 34], fill=(245, 245, 245)); img.paste(fl, (fx + 2, y + 2))
    px = fx + 52 + 14
    f = font(30); b = d.textbbox((0, 0), P['rec'], font=f)
    pw = b[2] - b[0] + 30
    d.rectangle([px, y + 1, px + pw, y + 34], fill=(212, 46, 52))
    italic_text(img, (px + 11, y + 6), P['rec'], f, (250, 250, 250), 0.18)
    spaced(d, (27, 267 + off), P['sub'], rob(15, 700), GREY, 2.4)
    italic_text(img, (27, 307 + off), 'THROUGHOUT CAREER', font(23), BLUE, 0.2)
    x = 26
    for i, (num, lab) in enumerate(P['stats']):
        fn, fl_ = font(44), font(19)
        bn = d.textbbox((0, 0), num, font=fn); bl = d.textbbox((0, 0), lab, font=fl_)
        cw = max(bn[2] - bn[0], bl[2] - bl[0])
        text_top(d, (x + (cw - (bn[2] - bn[0])) / 2, 343 + off), num, fn, WHITE)
        text_top(d, (x + (cw - (bl[2] - bl[0])) / 2, 389 + off), lab, fl_, BLUE)
        x += cw
        if i < len(P['stats']) - 1:
            d.rectangle([x + 17, 340 + off, x + 18, 410 + off], fill=DIV)
            x += 35
    for i, fgt in enumerate(P['fights']):
        sx, sy = X[i % cols], Y0 + (i // cols) * pitch
        t = make_tile(TW, TH, kind, fgt['m'], fgt.get('face'), fgt['res'] == 'L', fgt.get('hdr'), lab_rows, lsz)
        img.paste(t, (sx, sy))
        name_line(img, sx + TW / 2, sy + ncy, fgt['res'], fgt['name'], nsize)
    img.save(out, quality=93)
    return img
