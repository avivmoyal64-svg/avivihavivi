import sys; sys.path.insert(0, '/home/claude/work')
exec(open('/home/claude/work/gen_profile.py').read())
K = [('L','DEC','JOURDAIN','jourdain'),('L','DEC','OLIVEIRA','voliveira'),('L','DEC','FONT','font'),('W','DEC','MUNHOZ','munhoz'),
     ('W','DEC','BARCELOS','barcelos'),('W','SUB','ROJO','rojo'),('L','DEC','PAIVA','paiva'),('W','DEC','SONG','song'),
     ('W','KO/TKO','ELSE','else'),('W','DEC','SILVA','gsilva')]
P = dict(first='Kyler', last='Phillips', nick='The Matrix', flag='USA', rec='12-5-0',
         sub='BANTAMWEIGHT · USA · UFC 6-4',
         stats=[('12','WINS'),('5','KO/TKO'),('2','SUB'),('5','DEC')],
         fights=[dict(res=r, m=m, name=n, face=f) for r, m, n, f in K])
build(P, '/home/claude/work/out_kyler-phillips.jpg')
