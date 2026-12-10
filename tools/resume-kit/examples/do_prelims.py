import sys; sys.path.insert(0, '/home/claude/work')
exec(open('/home/claude/work/gen_profile.py').read())

def flag_australia(w, h):
    im = Image.new('RGB', (w, h), (1, 33, 105)); d = ImageDraw.Draw(im)
    cw, ch = w // 2, h // 2
    lw = max(2, ch // 5)
    d.line([(0, 0), (cw, ch)], fill=(255, 255, 255), width=lw); d.line([(cw, 0), (0, ch)], fill=(255, 255, 255), width=lw)
    d.line([(0, 0), (cw, ch)], fill=(200, 16, 46), width=max(1, lw // 3)); d.line([(cw, 0), (0, ch)], fill=(200, 16, 46), width=max(1, lw // 3))
    d.rectangle([cw // 2 - lw // 2 - 1, 0, cw // 2 + lw // 2 + 1, ch], fill=(255, 255, 255)); d.rectangle([0, ch // 2 - lw // 2 - 1, cw, ch // 2 + lw // 2 + 1], fill=(255, 255, 255))
    d.rectangle([cw // 2 - lw // 4, 0, cw // 2 + lw // 4, ch], fill=(200, 16, 46)); d.rectangle([0, ch // 2 - lw // 4, cw, ch // 2 + lw // 4], fill=(200, 16, 46))
    star(d, cw // 2, int(h * 0.75), h * 0.12, (255, 255, 255))
    for fx, fy, r in [(0.75, 0.25, 0.05), (0.62, 0.5, 0.05), (0.88, 0.45, 0.05), (0.75, 0.8, 0.055), (0.82, 0.6, 0.03)]:
        star(d, int(w * fx), int(h * fy), h * r, (255, 255, 255))
    return im
FLAGS['AUSTRALIA'] = flag_australia

def F(rows, hdr=False):
    out = []
    for r in rows:
        res, m, name, face = r[:4]
        d = dict(res=res, m=m, name=name, face=face)
        if len(r) > 4: d['hdr'] = r[4]
        out.append(d)
    return out

hooper = dict(first='Chase', last='Hooper', nick='The Dream', flag='USA', rec='17-5-1', sub='LIGHTWEIGHT · USA · UFC 9-5',
    stats=[('17','WINS'),('4','KO/TKO'),('9','SUB'),('4','DEC')],
    fights=F([('W','SUB','RAMIREZ','ramirez'),('L','KO/TKO','GIBSON JR.','gibson'),('L','KO/TKO','HERNANDEZ','ahernandez'),('W','DEC','MILLER','miller'),
              ('W','SUB','GUIDA','guida'),('W','SUB','BORSHCHEV','borshchev'),('W','SUB','LEAVITT','leavitt'),('W','DEC','FIORE','fiore'),
              ('L','KO/TKO','GARCIA','sgarcia'),('W','KO/TKO','COLARES','colares'),('L','DEC','PETERSON','peterson'),('W','SUB','BARRETT','barrett'),
              ('L','DEC','CACERES','caceres'),('W','KO/TKO','TEYMUR','teymur')]))
padilla = dict(first='Chris', last='Padilla', nick='Taco', flag='USA', rec='18-6-1', sub='LIGHTWEIGHT · USA · UFC 5-0-1',
    stats=[('18','WINS'),('9','KO/TKO'),('6','SUB'),('3','DEC')],
    fights=F([('W','SUB','HAQPARAST','haqparast'),('D','DRAW','MEDEROS','mederos'),('W','KO/TKO','BONFIM','ibonfim'),('W','DEC','HERBERT','herbert'),
              ('W','KO/TKO','RONGZHU','rongzhu'),('W','SUB','LLONTOP','llontop')]))
pasley = dict(first='Quentin', last='Pasley', nick='', flag='USA', rec='4-0-0', sub='LIGHT HEAVYWEIGHT · USA · UFC DEBUT',
    stats=[('4','WINS'),('4','KO/TKO'),('0','SUB'),('0','DEC')],
    fights=F([('W','KO/TKO','BERISHA','berisha','CONTENDER SERIES'),('W','KO/TKO','NETTLES',None,'CES'),('W','KO/TKO','GRACIE',None,'LFA'),('W','KO/TKO','WILLIAMS',None,'CES')]))
tafa = dict(first='Junior', last='Tafa', nick='The Juggernaut', flag='AUSTRALIA', rec='7-6-0', sub='LIGHT HEAVYWEIGHT · AUSTRALIA · UFC 3-6',
    stats=[('7','WINS'),('7','KO/TKO'),('0','SUB'),('0','DEC')],
    fights=F([('L','KO/TKO','BARANIEWSKI','baraniewski'),('W','KO/TKO','CHRISTIAN','christian'),('L','SUB','ELEKANA','elekana'),('L','SUB','TOKKOS','tokkos'),
              ('W','KO/TKO','SHARAF','sharaf'),('L','SUB','WALKER','vwalker'),('L','KO/TKO','DE LIMA','delima'),('W','KO/TKO','PORTER','porter'),('L','DEC','USMAN','musman')]))
wellmaker = dict(first='Malcolm', last='Wellmaker', nick='The Machine', flag='USA', rec='10-3-0', sub='FEATHERWEIGHT · USA · UFC 2-3',
    stats=[('10','WINS'),('6','KO/TKO'),('2','SUB'),('2','DEC')],
    fights=F([('L','KO/TKO','TANZILOVI','tanzilovi'),('L','SUB','DIAZ','jdiaz'),('L','DEC','EWING','ewing'),('W','KO/TKO','MOUTINHO','moutinho'),('W','KO/TKO','SAAIMAN','saaiman')]))
yannis = dict(first='John', last='Yannis', nick='The Juice', flag='USA', rec='10-5-0', sub='FEATHERWEIGHT · USA · UFC 1-2',
    stats=[('10','WINS'),('6','KO/TKO'),('0','SUB'),('4','DEC')],
    fights=F([('L','DEC','MCGHEE','mcghee'),('W','KO/TKO','SIRAJ','siraj'),('L','SUB','BASHI','bashi'),('W','KO/TKO','AGUIRRE',None,'FURY FC')]))
for slug, P in [('chase-hooper', hooper), ('chris-padilla', padilla), ('quentin-pasley', pasley), ('junior-tafa', tafa), ('malcolm-wellmaker', wellmaker), ('john-yannis', yannis)]:
    build(P, f'/home/claude/work/out_{slug}.jpg')
print('ok')
