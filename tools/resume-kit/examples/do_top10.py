import sys; sys.path.insert(0, '/home/claude/work')
exec(open('/home/claude/work/gen_profile.py').read())
def flag_mexico(w, h):
    im = Image.new('RGB', (w, h), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w // 3, h], fill=(0, 104, 71)); d.rectangle([2 * w // 3, 0, w, h], fill=(206, 17, 38))
    r = h * 0.16; cx, cy = w / 2, h / 2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(140, 95, 45)); return im
def flag_brazil(w, h):
    im = Image.new('RGB', (w, h), (0, 156, 59)); d = ImageDraw.Draw(im)
    m = w * 0.08
    d.polygon([(m, h / 2), (w / 2, h * 0.1), (w - m, h / 2), (w / 2, h * 0.9)], fill=(254, 223, 0))
    r = h * 0.24; cx, cy = w / 2, h / 2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0, 39, 118))
    d.arc([cx - r * 1.6, cy - r * 0.2, cx + r * 1.6, cy + r * 2.6], 228, 312, fill=(255, 255, 255), width=max(1, int(h * 0.04))); return im
def flag_iraq(w, h):
    im = Image.new('RGB', (w, h), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, h // 3], fill=(206, 17, 38)); d.rectangle([0, 2 * h // 3, w, h], fill=(0, 0, 0))
    lw = max(1, int(h * 0.05)); y = h / 2
    pts = [(w * 0.22, y + h * 0.04), (w * 0.30, y - h * 0.06), (w * 0.36, y + h * 0.05), (w * 0.47, y - h * 0.07), (w * 0.53, y + h * 0.05), (w * 0.62, y - h * 0.05), (w * 0.70, y + h * 0.04), (w * 0.78, y - h * 0.04)]
    d.line(pts, fill=(0, 122, 61), width=lw); return im
FLAGS.update({'MEXICO': flag_mexico, 'BRAZIL': flag_brazil, 'IRAQ': flag_iraq})
def T(rows): return [dict(res=r, m=m, name=n, face='e' + i) for r, m, n, i in rows]
PEOPLE = {
 'amir-albazi': dict(first='Amir', last='Albazi', nick='The Prince', flag='IRAQ', rec='18-3-0', sub='FLYWEIGHT · IRAQ · UFC 6-2', photo='e4684848',
   stats=[('18','WINS'),('5','KO/TKO'),('10','SUB'),('3','DEC')],
   fights=T([('W','SUB','COSTA','5074121'),('L','DEC','HORIGUCHI','2613374'),('L','DEC','MORENO','3027545'),('W','DEC','KARA-FRANCE','4243885'),
             ('W','KO/TKO','COSTA','5074121'),('W','SUB','FIGUEIREDO','4708819'),('W','DEC','ZHUMAGULOV','4321051'),('W','SUB','GORDON','3153250')])),
 'david-martinez': dict(first='David', last='Martinez', nick='', flag='MEXICO', rec='15-1-0', sub='BANTAMWEIGHT · MEXICO · UFC 4-0', photo='e4503229',
   stats=[('15','WINS'),('10','KO/TKO'),('0','SUB'),('5','DEC')],
   fights=T([('W','DEC','IGE','4074001'),('W','DEC','VERA','3155424'),('W','DEC','FONT','3090451'),('W','KO/TKO','OLIVEIRA','4875505')])),
 'marcus-mcghee': dict(first='Marcus', last='McGhee', nick='The Maniac', flag='USA', rec='12-2-0', sub='BANTAMWEIGHT · USA · UFC 6-1', photo='e4895760',
   stats=[('12','WINS'),('9','KO/TKO'),('1','SUB'),('2','DEC')],
   fights=T([('W','KO/TKO','ROMERO','4684470'),('W','DEC','YANNIS','5145575'),('L','DEC','YAN','4293517'),('W','DEC','MARTINEZ','3928690'),
             ('W','KO/TKO','BOLAÑOS','4393818'),('W','KO/TKO','BUYS','4249185'),('W','SUB','NEWSON','4251462')])),
 'pat-sabatini': dict(first='Pat', last='Sabatini', nick='', flag='USA', rec='22-5-0', sub='FEATHERWEIGHT · USA · UFC 9-2', photo='e4085967',
   stats=[('22','WINS'),('2','KO/TKO'),('12','SUB'),('8','DEC')],
   fights=T([('W','DEC','GOMIS','4324623'),('W','DEC','MARISCAL','4040926'),('W','DEC','BRITO','4422355'),('W','SUB','PEARCE','4245092'),
             ('L','KO/TKO','LOPES','4881999'),('W','SUB','ALMEIDA','4863328'),('L','KO/TKO','JACKSON','3099187'),('W','DEC','LARAMIE','4422029'),
             ('W','DEC','LUTZ','4684678'),('W','SUB','EMMERS','3915502'),('W','DEC','CONNELLY','4585587')])),
 'anthony-hernandez': dict(first='Anthony', last='Hernandez', nick='Fluffy', flag='USA', rec='15-4-0', sub='MIDDLEWEIGHT · USA · UFC 9-4', photo='e4290956',
   stats=[('15','WINS'),('3','KO/TKO'),('9','SUB'),('3','DEC')],
   fights=T([('L','DEC','RODRIGUES','4690541'),('L','KO/TKO','STRICKLAND','3093653'),('W','SUB','DOLIDZE','4411508'),('W','DEC','ALLEN','4025699'),
             ('W','KO/TKO','PEREIRA','4418962'),('W','SUB','KOPYLOV','4300149'),('W','KO/TKO','SHAHBAZYAN','4354318'),('W','SUB','BARRIAULT','4415883'),
             ('W','DEC','FREMD','4523403'),('W','SUB','VIEIRA','4426250'),('L','KO/TKO','HOLLAND','3943695'),('W','SUB','PARK','4275043'),('L','SUB','PEREZ','4246212')])),
 'alonzo-menifield': dict(first='Alonzo', last='Menifield', nick='Atomic', flag='USA', rec='19-6-1', sub='LIGHT HEAVYWEIGHT · USA · UFC 12-5-1', photo='e3948876',
   stats=[('19','WINS'),('11','KO/TKO'),('3','SUB'),('5','DEC')],
   fights=T([('W','DEC','BARANIEWSKI','5307810'),('W','KO/TKO','ZHANG','4845284'),('L','KO/TKO','OEZDEMIR','3110836'),('W','DEC','SY','5074120'),
             ('W','DEC','WALKER','5264398'),('L','KO/TKO','MURZAKANOV','4227265'),('L','KO/TKO','ULBERG','4695736'),('W','DEC','JACOBY','2594871'),
             ('W','SUB','CRUTE','4354420'),('D','DRAW','CRUTE','4354420'),('W','KO/TKO','CIRKUNOV','2504818'),('W','KO/TKO','MOZHAROV','4217396'),
             ('L','DEC','KNIGHT','4255766'),('W','DEC','HERMAN','2335754'),('W','SUB','CHERANT','4426301'),('L','DEC','CLARK','3971496'),
             ('W','KO/TKO','CRAIG','3946951'),('W','KO/TKO','MOREIRA','4372196')])),
 'vitor-petrino': dict(first='Vitor', last='Petrino', nick='', flag='BRAZIL', rec='15-2-0', sub='HEAVYWEIGHT · BRAZIL · UFC 8-2', photo='e5060483',
   stats=[('15','WINS'),('8','KO/TKO'),('2','SUB'),('5','DEC')],
   fights=T([('W','DEC','SPIVAC','4421246'),('W','DEC','ASPLUND','5239615'),('W','KO/TKO','PETERSEN','4869702'),('W','SUB','LANE','2223033'),
             ('L','KO/TKO','JACOBY','2594871'),('L','SUB','SMITH','2512976'),('W','DEC','PEDRO','4071969'),('W','KO/TKO','BUKAUSKAS','4279621'),
             ('W','SUB','PRACHNIO','3998068'),('W','DEC','TURKALJ','4875513')])),
}
only = sys.argv[1:] or list(PEOPLE)
for slug in only:
    build(PEOPLE[slug], f'/home/claude/work/bg/{slug}.jpg'); print(slug, len(PEOPLE[slug]['fights']))
