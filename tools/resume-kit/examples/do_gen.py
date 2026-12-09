"""Generated-template pictures (Santos/Dulatov/... style): dark bg, white-framed tiles, silhouette placeholders."""
import sys; sys.path.insert(0, '/home/claude/work')
from tilekit import *

BG = (7, 8, 12)
GREEN = (60, 200, 90); RED = (225, 55, 60); NAMEC = (237, 238, 239)


def label_box(tile_img, y_from, y_to):
    a = np.asarray(tile_img).astype(int)
    m = a[y_from:y_to].min(axis=2) > 235
    rows = np.where(m.sum(axis=1) > 15)[0]
    r = rows[0] + 1
    xs = np.where(m[r])[0]
    # central run
    mid = tile_img.width // 2
    l = mid; rr = mid
    while l > 0 and m[r, l - 1]: l -= 1
    while rr < tile_img.width - 1 and m[r, rr + 1]: rr += 1
    return (l, y_from + rows[0], rr + 1, y_from + rows[-1] + 1)


def photo_tile(template, face_slug, grey, inset, lab_rows):
    """template: a tile crop (any). Fill inside with ESPN-style headshot on white, keep frame, re-add label from template."""
    t = template.copy()
    TW, TH = t.size
    lb = label_box(t, *lab_rows)
    lab = t.crop(lb)
    src = Image.open(W + f'pics/{face_slug}.webp').convert('RGB')
    a = np.asarray(src).astype(int)
    nonw = a.min(axis=2) < 225
    rows = np.where(nonw.any(axis=1))[0]; top = rows[0]
    head = nonw[top:top + 60]
    cx = int(np.mean(np.where(head.any(axis=0))[0]))
    iw, ih = TW - 2 * inset, TH - 2 * inset
    s = 0.62 * (TH / 183)          # head ~60px tall in a 183px tile
    cw, ch = iw / s, ih / s
    x0 = cx - cw / 2; y0 = top - 22 / s * (TH / 183)
    crop = Image.new('RGB', (int(cw), int(ch)), (255, 255, 255))
    crop.paste(src, (int(-x0), int(-y0)))
    crop = crop.resize((iw, ih), Image.LANCZOS)
    if grey: crop = crop.convert('L').convert('RGB')
    crop = Image.eval(crop, lambda v: int(v * 0.96 + 2))  # match slightly off-white photo bg (~245)
    t.paste(crop, (inset, inset))
    t.paste(lab, lb[:2])
    return t


def new_label(tile, lab_rows, text, size):
    """Replace the label text (white box, black Anton) - box width fitted to text."""
    lb = label_box(tile, *lab_rows)
    d = ImageDraw.Draw(tile)
    f = font(size)
    b = d.textbbox((0, 0), text, font=f)
    pad = 10
    w = b[2] - b[0] + 2 * pad
    cx = tile.width // 2
    box = (cx - w // 2, lb[1], cx - w // 2 + w, lb[3])
    d.rectangle([box[0], box[1], box[2] - 1, box[3] - 1], fill=(250, 250, 250))
    text_center(tile, box, text, size, (12, 12, 14))
    return tile


def draw_label_name(img, cx, cy, letter, name, size):
    d = ImageDraw.Draw(img); f = font(size)
    lb = d.textbbox((0, 0), letter, font=f); nb = d.textbbox((0, 0), name, font=f)
    gap = 6
    tot = (lb[2] - lb[0]) + gap + (nb[2] - nb[0]); x = cx - tot / 2
    y = cy - (nb[1] + nb[3]) / 2
    d.text((x - lb[0], y), letter, font=f, fill=GREEN if letter == 'W' else RED)
    d.text((x + (lb[2] - lb[0]) + gap - nb[0], y), name, font=f, fill=NAMEC)


def update(slug, xs, y0, TW, TH, pitch, n, new_tile, letter, name, name_dy, name_size, ncols=None, out=None):
    img = load(slug)
    ncols = len(xs)
    slots = [(xs[i % ncols], y0 + (i // ncols) * pitch) for i in range(n + 1)]
    rows_needed = (n + 1 + ncols - 1) // ncols
    last_bottom = y0 + (rows_needed - 1) * pitch + TH + (img.height - (y0 + ((n - 1) // ncols) * pitch + TH))
    H2 = max(img.height, last_bottom)
    out_img = Image.new('RGB', (img.width, H2), BG); out_img.paste(img, (0, 0))
    half = 7
    units = [img.crop((x - half, y, x + TW + half, y + pitch - 1 if y + pitch - 1 <= img.height else img.height)) for x, y in slots[:n]]
    uh = min(pitch - 1, img.height - slots[0][1])
    units = [img.crop((x - half, y, x + TW + half, y + uh)) for x, y in slots[:n]]
    for x, y in slots[:n]:
        ImageDraw.Draw(out_img).rectangle([x - half, y, x + TW + half - 1, y + uh - 1], fill=BG)
    for (x, y), u in zip(slots[1:], units):
        out_img.paste(u, (x - half, y))
    x, y = slots[0]
    out_img.paste(new_tile, (x, y))
    draw_label_name(out_img, x + TW / 2, y + name_dy, letter, name, name_size)
    out_img.save(out or f'{W}out_{slug}.jpg', quality=93)
    return out_img


X4 = [26, 187, 347, 508]; TW4, TH4 = 147, 183; P4 = 236
LAB4 = (150, 183)
src_gs = load('gabriel-santos')
tmpl_dec4 = src_gs.crop((187, 433, 187 + TW4, 433 + TH4))        # silhouette, DEC, no header
tmpl_ko4 = load('mairon-santos').crop((26, 433, 26 + TW4, 433 + TH4))  # silhouette, KO/TKO, no header

# Gabriel Santos: L DEC to Luke Riley (loss -> greyscale photo, like Murphy)
t = photo_tile(tmpl_dec4, 'luke-riley', True, 3, LAB4)
update('gabriel-santos', X4, 433, TW4, TH4, P4, 4, t, 'L', 'RILEY', 204.5, 21)

# Mairon Santos: W KO/TKO over Akbar Abdullaev (win -> colour photo)
t = photo_tile(tmpl_ko4, 'akbar-abdullaev', False, 3, LAB4)
update('mairon-santos', X4, 433, TW4, TH4, P4, 4, t, 'W', 'ABDULLAEV', 204.5, 21)

# Dulatov: L DEC (split) to Levan Chokheli - no local headshot -> silhouette like the rest of the picture
update('islam-dulatov', X4, 433, TW4, TH4, P4, 4, tmpl_dec4.copy(), 'L', 'CHOKHELI', 204.5, 21)
# Chokheli: W DEC (split) over Islam Dulatov
update('levan-chokheli', X4, 393, TW4, TH4, P4, 4, tmpl_dec4.copy(), 'W', 'DULATOV', 204.5, 21)
# Tuchalov: W DEC (split) over Ion Cutelaba
update('magomed-tuchalov', X4, 433, TW4, TH4, P4, 4, tmpl_dec4.copy(), 'W', 'CUTELABA', 204.5, 21)

# Cutelaba (6-wide, smaller tiles): L DEC (split) to Magomed Tuchalov
X6 = [26, 170, 313, 457, 601, 744]; TW6, TH6 = 130, 162
tmpl_dec6 = load('ion-cutelaba').crop((313, 433, 313 + TW6, 433 + TH6))
update('ion-cutelaba', X6, 433, TW6, TH6, 210, 21, tmpl_dec6, 'L', 'TUCHALOV', 180.5, 17)


def update_bgaware(slug, xs, y0, TW, TH, pitch, n, new_tile, letter, name, name_dy, name_size, name_h=(166, 196)):
    """Like update(), but for pictures whose background is not flat: rebuild background under the units by
    inpainting, then paste tiles as exact rectangles and names with 'lighter' blending."""
    import cv2
    img = load(slug); Wd, H = img.size
    ncols = len(xs)
    slots = [(xs[i % ncols], y0 + (i // ncols) * pitch) for i in range(n + 1)]
    half = 8
    a = np.asarray(img).astype(float).copy()
    hm = 6
    for x, y in slots:
        x0, x1 = max(1, x - hm), min(Wd - 1, x + TW + hm)
        ya, yb = max(0, y - 3), min(H, y + name_h[1] + 3)
        L = a[ya:yb, x0 - 1]; Rr = a[ya:yb, x1] if x1 < Wd else L
        t = np.linspace(0, 1, x1 - x0)[None, :, None]
        a[ya:yb, x0:x1] = L[:, None] * (1 - t) + Rr[:, None] * t
    a = a.clip(0, 255).astype('uint8')
    out = Image.fromarray(a)
    tiles = [img.crop((x, y, x + TW, y + TH)) for x, y in slots[:n]]
    names = [isolate_name(img.crop((x - half, y + name_h[0], x + TW + half, y + name_h[1]))) for x, y in slots[:n]]
    for (x, y), t, nm in zip(slots[1:], tiles, names):
        out.paste(t, (x, y))
        reg = out.crop((x - half, y + name_h[0], x + TW + half, y + name_h[1]))
        out.paste(ImageChops.lighter(reg, nm), (x - half, y + name_h[0]))
    x, y = slots[0]
    out.paste(new_tile, (x, y))
    draw_label_name(out, x + TW / 2, y + name_dy, letter, name, name_size)
    out.save(f'{W}out_{slug}.jpg', quality=93)
    return out

update_bgaware('ion-cutelaba', X6, 433, TW6, TH6, 210, 21, tmpl_dec6, 'L', 'TUCHALOV', 180.5, 17)
