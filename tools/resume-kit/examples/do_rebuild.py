"""Rebuild every table-style resume picture as a photo-tile picture from hist/data*.txt"""
import sys, re, json, os, subprocess, math
sys.path.insert(0, '/home/claude/work')
exec(open('/home/claude/work/do_prelims.py').read().split('def F(rows')[0])   # gen_profile + AUSTRALIA

# ---------------- flags ----------------
def hstripes(cols):
    def f(w, h):
        im = Image.new('RGB', (w, h)); d = ImageDraw.Draw(im)
        tot = sum(c[1] for c in cols); y = 0
        for c, part in cols:
            y2 = y + h * part / tot; d.rectangle([0, int(y), w, int(y2) + 1], fill=c); y = y2
        return im
    return f

def vstripes(cols):
    def f(w, h):
        im = Image.new('RGB', (w, h)); d = ImageDraw.Draw(im)
        tot = sum(c[1] for c in cols); x = 0
        for c, part in cols:
            x2 = x + w * part / tot; d.rectangle([int(x), 0, int(x2) + 1, h], fill=c); x = x2
        return im
    return f

def flag_brazil(w, h):
    im = Image.new('RGB', (w, h), (0, 151, 57)); d = ImageDraw.Draw(im)
    mx, my = w * 0.085, h * 0.12
    d.polygon([(w / 2, my), (w - mx, h / 2), (w / 2, h - my), (mx, h / 2)], fill=(254, 221, 0))
    r = h * 0.26; d.ellipse([w / 2 - r, h / 2 - r, w / 2 + r, h / 2 + r], fill=(1, 33, 105))
    return im

def flag_uzbekistan(w, h):
    im = hstripes([((0, 153, 181), 10), ((206, 17, 38), 1), ((255, 255, 255), 8), ((206, 17, 38), 1), ((30, 181, 58), 10)])(w, h)
    d = ImageDraw.Draw(im); r = h * 0.11; cx, cy = w * 0.12, h * 0.17
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    d.ellipse([cx - r + r * 0.45, cy - r, cx + r + r * 0.45, cy + r], fill=(0, 153, 181))
    return im

def flag_moldova(w, h):
    im = vstripes([((0, 70, 174), 1), ((255, 210, 0), 1), ((204, 9, 47), 1)])(w, h)
    d = ImageDraw.Draw(im); d.ellipse([w / 2 - h * 0.12, h * 0.33, w / 2 + h * 0.12, h * 0.67], fill=(150, 100, 40))
    return im

def flag_kyrgyzstan(w, h):
    im = Image.new('RGB', (w, h), (232, 17, 45)); d = ImageDraw.Draw(im)
    cx, cy, R = w / 2, h / 2, h * 0.32
    for i in range(40):
        a = i * math.pi / 20
        d.line([(cx, cy), (cx + R * math.cos(a), cy + R * math.sin(a))], fill=(255, 239, 0), width=max(1, h // 25))
    r = h * 0.2; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 239, 0))
    r = h * 0.14; d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(232, 17, 45))
    return im

def flag_palestine(w, h):
    im = hstripes([((0, 0, 0), 1), ((255, 255, 255), 1), ((0, 122, 61), 1)])(w, h)
    ImageDraw.Draw(im).polygon([(0, 0), (w * 0.33, h / 2), (0, h)], fill=(206, 17, 38))
    return im

def flag_england(w, h):
    im = Image.new('RGB', (w, h), (255, 255, 255)); d = ImageDraw.Draw(im); t = h * 0.1
    d.rectangle([w / 2 - t, 0, w / 2 + t, h], fill=(206, 17, 36)); d.rectangle([0, h / 2 - t, w, h / 2 + t], fill=(206, 17, 36))
    return im

def flag_dominican(w, h):
    im = Image.new('RGB', (w, h), (255, 255, 255)); d = ImageDraw.Draw(im); t = h * 0.08
    B, R = (0, 45, 98), (206, 17, 38)
    d.rectangle([0, 0, w / 2 - t, h / 2 - t], fill=B); d.rectangle([w / 2 + t, h / 2 + t, w, h], fill=B)
    d.rectangle([w / 2 + t, 0, w, h / 2 - t], fill=R); d.rectangle([0, h / 2 + t, w / 2 - t, h], fill=R)
    return im

def flag_morocco(w, h):
    im = Image.new('RGB', (w, h), (193, 39, 45)); d = ImageDraw.Draw(im)
    R = h * 0.3; cx, cy = w / 2, h / 2
    pts = [(cx + R * math.cos(-math.pi / 2 + i * 4 * math.pi / 5), cy + R * math.sin(-math.pi / 2 + i * 4 * math.pi / 5)) for i in range(6)]
    d.line(pts, fill=(0, 98, 51), width=max(1, h // 18))
    return im

def flag_portugal(w, h):
    im = vstripes([((0, 102, 0), 2), ((255, 0, 0), 3)])(w, h)
    d = ImageDraw.Draw(im); r = h * 0.2; cx, cy = w * 0.4, h / 2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 221, 0)); r *= 0.6
    d.rectangle([cx - r * 0.8, cy - r, cx + r * 0.8, cy + r], fill=(255, 255, 255)); d.rectangle([cx - r * 0.6, cy - r * 0.8, cx + r * 0.6, cy + r * 0.8], fill=(206, 17, 38))
    return im

def flag_ecuador(w, h):
    im = hstripes([((255, 221, 0), 2), ((3, 78, 162), 1), ((237, 28, 36), 1)])(w, h)
    d = ImageDraw.Draw(im); r = h * 0.13; d.ellipse([w / 2 - r, h / 2 - r, w / 2 + r, h / 2 + r], fill=(120, 160, 70))
    return im

FLAGS.update({
    'BRAZIL': flag_brazil, 'RUSSIA': hstripes([((255, 255, 255), 1), ((0, 57, 166), 1), ((213, 43, 30), 1)]),
    'UZBEKISTAN': flag_uzbekistan, 'MOLDOVA': flag_moldova, 'KYRGYZSTAN': flag_kyrgyzstan,
    'SERBIA': hstripes([((198, 54, 60), 1), ((12, 64, 118), 1), ((255, 255, 255), 1)]),
    'PALESTINE': flag_palestine, 'ENGLAND': flag_england, 'DOMINICAN REPUBLIC': flag_dominican,
    'MOROCCO': flag_morocco, 'PORTUGAL': flag_portugal, 'ECUADOR': flag_ecuador,
    'POLAND': hstripes([((255, 255, 255), 1), ((220, 20, 60), 1)]),
})

# ------------- text fitting patches -------------
_name_line = name_line
def name_line(img, cx, cy, letter, name, size):
    d = ImageDraw.Draw(img)
    maxw = 140 if size < 19 else 156
    while size > 11:
        f = font(size); tw = d.textbbox((0, 0), letter + ' ' + name, font=f)
        if tw[2] - tw[0] <= maxw: break
        size -= 1
    _name_line(img, cx, cy, letter, name, size)

src = open('/home/claude/work/gen_profile.py').read().split('def build(P, out):')[1]
src = src.replace("text_top(d, (26, 75), P['last'].upper(), font(100), WHITE)",
                  "ls = 100\n    while ls > 44 and d.textbbox((0,0), P['last'].upper(), font=font(ls))[2] > W - 52: ls -= 2\n"
                  "    _fl = font(ls); _bh = d.textbbox((0,0), 'H', font=_fl); _bt = d.textbbox((0,0), P['last'].upper(), font=_fl)\n"
                  "    if _bt[1] < _bh[1] - 3: ls = min(ls, 78); _fl = font(ls); _bh = d.textbbox((0,0), 'H', font=_fl); _bt = d.textbbox((0,0), P['last'].upper(), font=_fl)\n"
                  "    _h100 = d.textbbox((0,0), 'H', font=font(100)); d.text((26 - _bt[0], 75 + (_h100[3]-_h100[1]) - (_bh[3]-_bh[1]) - _bh[1]), P['last'].upper(), font=_fl, fill=WHITE)")
src = src.replace("f = font(30); b = d.textbbox((0, 0), P['rec'], font=f)",
                  "f = font(30); b = d.textbbox((0, 0), P['rec'], font=f)\n    pass")
exec('def build(P, out):' + src)

# ---------------- data ----------------
SUFFIX = {'JR.', 'JR', 'SR.', 'II', 'III'}
def short(name):
    p = name.upper().split()
    if len(p) > 1 and p[-1] in SUFFIX: return ' '.join(p[-2:])
    if len(p) > 2 and p[-2] in ('DOS', 'DA', 'DE', 'DI', 'VAN', 'DER', 'LA', 'EL'): return ' '.join(p[-2:])
    return p[-1]

def promo(ev):
    e = ev.lower()
    for k, v in [("contender series", 'CONTENDER SERIES'), ('rizin', 'RIZIN'), ('bellator', 'BELLATOR'), ('pfl', 'PFL'), ('lfa', 'LFA'),
                 ('cage warriors', 'CAGE WARRIORS'), ('one fight', 'ONE'), ('uae warriors', 'UAE WARRIORS'), ('fury', 'FURY FC'),
                 ('hex', 'HEX'), ('mma series', 'MMA SERIES'), ('amc', 'AMC'), ('russian cage', 'RCC'), ('pettis', 'APFC'),
                 ('xfc', 'XFC'), ('levels', 'LFL'), ('stealth', 'SFL'), ('supremacy', 'SUPREMACY'), ('mfl', 'MFL')]:
        if k in e: return v
    return ev.split(':')[0].upper()[:14]

def load():
    out, cur = [], None
    for fn in ['data1.txt', 'data2.txt', 'data3.txt']:
        for l in open('/home/claude/work/hist/' + fn):
            p = l.rstrip('\n').split('|')
            if p[0] == 'FIGHTER':
                cur = dict(slug=p[1], id=p[2], nick='' if p[3] in ('-', '') else p[3], country=p[4], wc=p[5], rec=p[6], ko=p[7], sub=p[8], dec=p[9], fights=[])
                out.append(cur)
            elif p[0] == 'F' and len(p) >= 8:
                cur['fights'].append(dict(date=p[1], opp=p[2], oid=p[3], res=p[4], m=p[5], rnd=p[6], ev=p[7]))
    return out

idx = open('/home/claude/avivihavivi/index.html').read()
def site_name(slug):
    m = re.search(r'"n": "([^"]+)", "nick": "([^"]*)"[^{}]*?"res": "r/' + re.escape(slug) + r'\.jpg"', idx)
    return (m.group(1), m.group(2)) if m else (None, None)

def face(oid):
    if not oid or not oid.isdigit(): return None
    fn = f'/home/claude/work/dl/e{oid}.png'
    if os.path.exists(fn + '.none'): return None
    if not os.path.exists(fn):
        r = subprocess.run(['curl', '-sf', '-o', fn, f'https://a.espncdn.com/i/headshots/mma/players/full/{oid}.png'])
        if r.returncode or not os.path.exists(fn) or os.path.getsize(fn) < 2000:
            if os.path.exists(fn): os.remove(fn)
            open(fn + '.none', 'w').close(); return None
    return f'e{oid}'

def is_ufc(ev): return ev.startswith('UFC') or ev.startswith('Noche UFC')

def profile(F):
    n, nick = site_name(F['slug'])
    n = n or F['slug'].replace('-', ' ').title()
    parts = n.split()
    first, last = parts[0], ' '.join(parts[1:]) or parts[0]
    nick = nick or F['nick']
    fs = F['fights']
    ufc = [f for f in fs if is_ufc(f['ev'])]
    if len(ufc) >= 8: show = ufc[:24]
    else: show = fs[:max(8, len(ufc))]
    w = sum(f['res'] == 'W' for f in ufc); l = sum(f['res'] == 'L' for f in ufc); dr = sum(f['res'] == 'D' for f in ufc)
    urec = (f'UFC {w}-{l}' + (f'-{dr}' if dr else '')) if ufc else 'UFC DEBUT'
    country = F['country'].upper()
    tiles = []
    for f in show:
        m = 'DRAW' if f['res'] == 'D' else 'NC' if f['res'] == 'NC' else f['m']
        t = dict(res=f['res'], m=m, name=short(f['opp']), face=face(f['oid']))
        if not is_ufc(f['ev']): t['hdr'] = promo(f['ev'])
        tiles.append(t)
    wins = F['rec'].split('-')[0]
    return dict(first=first, last=last, nick=nick, flag=country, rec=F['rec'], photo=face(F['id']),
                sub=f"{F['wc'].upper()} · {country} · {urec}",
                stats=[(wins, 'WINS'), (F['ko'], 'KO/TKO'), (F['sub'], 'SUB'), (F['dec'], 'DEC')], fights=tiles)

if __name__ == '__main__':
    os.makedirs('/home/claude/work/tab', exist_ok=True)
    only = sys.argv[1:]
    for F in load():
        if only and F['slug'] not in only: continue
        P = profile(F)
        build(P, f'/home/claude/work/bg/{F["slug"]}.jpg')
        print(F['slug'], len(P['fights']), sum(1 for t in P['fights'] if not t['face']), 'no-face', P['first'], '|', P['last'])
