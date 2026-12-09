import sys; sys.path.insert(0, '/home/claude/work')
from tilekit import *

def rob(size, wght=400):
    f = ImageFont.truetype(ROBOTO, size); f.set_variation_by_axes([wght, 100]); return f

def add_top_row(slug, IY, RH, xs0, cols, out, size=14, nrows_flip=40):
    """IY: top of first data row; RH: row height; xs0: x where row shading starts.
    New row goes in white; every old row's shading flips (white<->245) so stripes keep alternating."""
    img = load(slug)
    Wd, H = img.size
    new = Image.new('RGB', (Wd, H + RH), (255, 255, 255))
    new.paste(img.crop((0, 0, Wd, IY)), (0, 0))
    new.paste(img.crop((0, IY, Wd, H)), (0, IY + RH))
    # new row = copy of the first (white) row band, text cleared
    band = img.crop((0, IY, Wd, IY + RH)).copy()
    ImageDraw.Draw(band).rectangle([xs0, 0, Wd - 1, RH - 1], fill=(255, 255, 255))
    new.paste(band, (0, IY))
    # flip shading of old rows
    a = np.asarray(new).astype(int).copy()
    i = 0
    y = IY + RH
    while y < H + RH:
        y1 = min(y + RH, H + RH)
        delta = -10 if i % 2 == 0 else 10   # old row0 was white -> now shaded, etc.
        a[y:y1, xs0:] = np.clip(a[y:y1, xs0:] + delta, 0, 255)
        i += 1; y += RH
    new = Image.fromarray(a.astype('uint8'))
    d = ImageDraw.Draw(new)
    for x, t, c, w in cols:
        f = rob(size, w)
        b = d.textbbox((0, 0), 'Hd', font=f)
        d.text((x, IY + RH / 2 - (b[1] + b[3]) / 2), t, font=f, fill=c)
    new.save(out, quality=95)
    return new

TXT = (18, 18, 18); GRN = (60, 130, 60); RED = (205, 30, 30); DEC = (70, 70, 70)
add_top_row('luke-riley', 322, 33, 43,
            [(48, 'Dec 5, 2026', TXT, 400), (172, 'Gabriel Santos', TXT, 400), (326, 'W', GRN, 400), (373, 'Decision - Unanimous', DEC, 400)],
            '/home/claude/work/out_luke-riley.jpg')
add_top_row('akbar-abdullaev', 314, 33, 41,
            [(46, 'Dec 5, 2026', TXT, 400), (148, 'Mairon Santos', TXT, 400), (313, 'L', RED, 400), (352, 'KO/TKO', DEC, 400)],
            '/home/claude/work/out_akbar-abdullaev.jpg')
