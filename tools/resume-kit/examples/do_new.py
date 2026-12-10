import sys; sys.path.insert(0, '/home/claude/work')
exec(open('/home/claude/work/gen_profile.py').read())
G = [('L','DEC','COSTA','costa'),('L','SUB','MILLER','miller'),('L','KO/TKO','GARCIA','rgarcia'),('W','KO/TKO','MOISES','moises'),
     ('L','DEC','HAQPARAST','haqparast'),('W','KO/TKO','MADSEN','madsen'),('NC','NC','GREEN','green'),('L','DEC','PIMBLETT','pimblett'),
     ('W','DEC','SANTOS','lsantos'),('L','SUB','DAWSON','dawson'),('W','DEC','SOLECKI','solecki'),('W','DEC','CHAVEZ','dchavez'),
     ('W','DEC','FISHGOLD','fishgold'),('L','KO/TKO','OLIVEIRA','oliveira'),('W','DEC','MORET','moret'),('L','KO/TKO','SILVA','jsilva'),
     ('L','KO/TKO','FERREIRA','ferreira'),('W','DEC','DIAS','hdias'),('W','KO/TKO','QUINONES',None)]
gordon = dict(first='Jared', last='Gordon', nick='Flash', flag='USA', rec='21-10-0',
              sub='LIGHTWEIGHT · USA · UFC 9-9 · 1 NC',
              stats=[('21','WINS'),('8','KO/TKO'),('2','SUB'),('11','DEC')],
              fights=[dict(res=r, m=m, name=n, face=f) for r, m, n, f in G])
build(gordon, '/home/claude/work/out_jared-gordon.jpg')
E = [('W','KO/TKO','CHAVEZ',None,'MFL'),('W','KO/TKO','LUNA',None,'MFL'),('L','KO/TKO','STEWART',None,'LFA'),('L','DEC','PANFEROV','panferov','CONTENDER SERIES')]
ewert = dict(first='Chris', last='Ewert', nick='El Tanke', flag='CHILE', rec='9-2-0',
             sub='MIDDLEWEIGHT · CHILE · UFC DEBUT',
             stats=[('9','WINS'),('7','KO/TKO'),('0','SUB'),('2','DEC')],
             fights=[dict(res=r, m=m, name=n, face=f, hdr=h) for r, m, n, f, h in E])
build(ewert, '/home/claude/work/out_chris-ewert.jpg')
