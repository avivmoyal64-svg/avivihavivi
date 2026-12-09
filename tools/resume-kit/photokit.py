import sys; sys.path.insert(0,'/home/claude/work')
from tilekit import *
import cv2

def inpaint_box(img, box, thr_bright=150, thr_sat=90, dil=5, r=5):
    reg = np.asarray(img.crop(box)).copy()
    a = reg.astype(int); mx = a.max(axis=2); sat = mx - a.min(axis=2)
    m = ((mx > thr_bright) | ((sat > thr_sat) & (mx > 100))).astype('uint8') * 255
    m = cv2.dilate(m, np.ones((dil, dil), np.uint8))
    out = cv2.inpaint(reg[..., ::-1].copy(), m, r, cv2.INPAINT_TELEA)[..., ::-1]
    img.paste(Image.fromarray(out), box[:2])

def make_tile(img, slot, TW, TH, inner_rel, lab_rel, lab_in_rel, face, method, lab_size, face_scale=1.2, face_top=0.0,
              bgcols=None, xshift=0, lab_fill=(250, 250, 248), lab_txt=(10, 10, 10), lab_dy=0, bg=None):
    x, y = slot
    t = img.crop((x, y, x + TW, y + TH)).copy()
    lab = t.crop(lab_rel)
    if bg is None:
        bg_fill(t, inner_rel, sample_x=bgcols)
    else:
        bg(t, inner_rel)
    put_face(t, inner_rel, face, scale=face_scale, top_off=face_top, xshift=xshift)
    t.paste(lab, lab_rel[:2])
    solid(t, lab_in_rel, lab_fill); text_center(t, lab_in_rel, method, lab_size, lab_txt, dy=lab_dy)
    return t

def relayout(img, old_slots, new_slots, TW, TH, new_tile, name_boxes_old, names, fsize, name_box_fn, ncolor=(242,242,242), gap=5, stroke=0, clear_tiles=None):
    """old_slots: tile positions in reading order; new_slots: positions for new order (len old+1).
    name_boxes_old: boxes to clean (inpaint text). name_box_fn(slot)->box to draw name."""
    src = img.copy()
    crops = [src.crop((x, y, x + TW, y + TH)) for x, y in old_slots]
    for b in name_boxes_old:
        inpaint_box(img, b)
    if clear_tiles:
        clear_tiles(img)
    img.paste(new_tile, new_slots[0])
    for s, c in zip(new_slots[1:], crops):
        img.paste(c, s)
    for s, (l, lc, n) in zip(new_slots, names):
        draw_name(img, name_box_fn(s), l, lc, n, size=fsize, stroke=stroke, gap=gap, ncolor=ncolor)
    return img
