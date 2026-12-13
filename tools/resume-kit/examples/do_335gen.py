import sys; sys.path.insert(0, '/home/claude/work')
src = open('/home/claude/work/do_prelims.py').read().split("for slug, P in")[0]
exec(src)
G = [('L','DEC','COSTA','costa'),('L','SUB','MILLER','miller'),('L','KO/TKO','GARCIA','rgarcia'),('W','KO/TKO','MOISES','moises'),
     ('L','DEC','HAQPARAST','haqparast'),('W','KO/TKO','MADSEN','madsen'),('NC','NC','GREEN','green'),('L','DEC','PIMBLETT','pimblett'),
     ('W','DEC','SANTOS','lsantos'),('L','SUB','DAWSON','dawson'),('W','DEC','SOLECKI','solecki'),('W','DEC','CHAVEZ','dchavez'),
     ('W','DEC','FISHGOLD','fishgold'),('L','KO/TKO','OLIVEIRA','oliveira'),('W','DEC','MORET','moret'),('L','KO/TKO','SILVA','jsilva'),
     ('L','KO/TKO','FERREIRA','ferreira'),('W','DEC','DIAS','hdias'),('W','KO/TKO','QUINONES',None)]
gordon = dict(first='Jared', last='Gordon', nick='Flash', flag='USA', rec='22-10-0', sub='LIGHTWEIGHT · USA · UFC 10-9 · 1 NC',
              stats=[('22','WINS'),('8','KO/TKO'),('2','SUB'),('12','DEC')],
              fights=[dict(res='W', m='DEC', name='GREEN', face='e2502364')] + [dict(res=r, m=m, name=n, face=f) for r, m, n, f in G])
E = [('W','KO/TKO','CHAVEZ',None,'MFL'),('W','KO/TKO','LUNA',None,'MFL'),('L','KO/TKO','STEWART',None,'LFA'),('L','DEC','PANFEROV','panferov','CONTENDER SERIES')]
ewert = dict(first='Chris', last='Ewert', nick='El Tanke', flag='CHILE', rec='9-3-0', sub='LIGHT HEAVYWEIGHT · CHILE · UFC 0-1',
             stats=[('9','WINS'),('7','KO/TKO'),('0','SUB'),('2','DEC')],
             fights=[dict(res='L', m='KO/TKO', name='PINAS', face='e5292022')] + [dict(res=r, m=m, name=n, face=f, hdr=h) for r, m, n, f, h in E])
K = [('L','DEC','JOURDAIN','jourdain'),('L','DEC','OLIVEIRA','voliveira'),('L','DEC','FONT','font'),('W','DEC','MUNHOZ','munhoz'),
     ('W','DEC','BARCELOS','barcelos'),('W','SUB','ROJO','rojo'),('L','DEC','PAIVA','paiva'),('W','DEC','SONG','song'),
     ('W','KO/TKO','ELSE','else'),('W','DEC','SILVA','gsilva')]
phillips = dict(first='Kyler', last='Phillips', nick='The Matrix', flag='USA', rec='12-6-0', sub='BANTAMWEIGHT · USA · UFC 6-5',
         stats=[('12','WINS'),('5','KO/TKO'),('2','SUB'),('5','DEC')],
         fights=[dict(res='L', m='DEC', name='EWING', face='e4917037')] + [dict(res=r, m=m, name=n, face=f) for r, m, n, f in K])
def add(P, tile, rec=None, sub=None, stats=None):
    P = dict(P); P['fights'] = [tile] + P['fights']
    if rec: P['rec'] = rec
    if sub: P['sub'] = sub
    if stats: P['stats'] = stats
    return P
hooper2 = add(hooper, dict(res='NC', m='NC', name='PADILLA', face='e3163772'), sub='LIGHTWEIGHT · USA · UFC 9-5 · 1 NC')
padilla2 = add(padilla, dict(res='NC', m='NC', name='HOOPER', face='e4354421'), sub='LIGHTWEIGHT · USA · UFC 5-0-1 · 1 NC')
pasley2 = add(pasley, dict(res='L', m='KO/TKO', name='TAFA', face='e5122234'), rec='4-1-0', sub='LIGHT HEAVYWEIGHT · USA · UFC 0-1')
tafa2 = add(tafa, dict(res='W', m='KO/TKO', name='PASLEY', face='pasley_own'), rec='8-6-0', sub='LIGHT HEAVYWEIGHT · AUSTRALIA · UFC 4-6',
            stats=[('8','WINS'),('8','KO/TKO'),('0','SUB'),('0','DEC')])
wellmaker2 = add(wellmaker, dict(res='L', m='DEC', name='YANNIS', face='e5145575'), rec='10-4-0', sub='FEATHERWEIGHT · USA · UFC 2-4')
yannis2 = add(yannis, dict(res='W', m='DEC', name='WELLMAKER', face='e5212854'), rec='11-5-0', sub='FEATHERWEIGHT · USA · UFC 2-2',
              stats=[('11','WINS'),('6','KO/TKO'),('0','SUB'),('5','DEC')])
import os
PH = {'jared-gordon':'e3894823','chris-ewert':'e5282842','kyler-phillips':'e4237015','chase-hooper':'e4354421','chris-padilla':'e3163772',
      'quentin-pasley':'pasley_own','junior-tafa':'e5122234','malcolm-wellmaker':'e5212854','john-yannis':'e5145575'}
for slug, P in [('jared-gordon', gordon), ('chris-ewert', ewert), ('kyler-phillips', phillips), ('chase-hooper', hooper2), ('chris-padilla', padilla2),
                ('quentin-pasley', pasley2), ('junior-tafa', tafa2), ('malcolm-wellmaker', wellmaker2), ('john-yannis', yannis2)]:
    P = dict(P, photo=PH[slug]); build(P, f'/home/claude/work/bg/{slug}.jpg'); print(slug, len(P['fights']))
