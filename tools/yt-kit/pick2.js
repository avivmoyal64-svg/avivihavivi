// node pick2.js t.json out2.json [extra.json] -> final.json ; picks only from official channel IDs
const fs=require('fs');const [,,tf,of,xf]=process.argv;
const T=JSON.parse(fs.readFileSync(tf));const O=JSON.parse(fs.readFileSync(of));const X=xf&&fs.existsSync(xf)?JSON.parse(fs.readFileSync(xf)):{};
const OFF={'UCvgfXK4nTYKudb0rFR6noLA':'UFC','UCYXJFtx4SUkrb2p_8mhLPzQ':'UFC Español','UCU8bQExxd38i-mnn-GLOtfA':'UFC Eurasia','UCS-uZIRjDlmyYHw2jUyCxzQ':'UFC on Paramount+','UCO4AcsPKEkIqDmbeiZLfd1A':'ESPN MMA','UCnkMTsKYqhHm6l6GQzg4szg':'Bellator MMA','UCEq0KM_11rCTFee-ummB3Vw':'UFC India','UCPQDDlGe7lbgmEJ0ge7a_JA':'UFC Fight Pass','UCk8XGxi7fsTqQQRVq9LSraw':'UFC Brasil','UCiormkBf3jm6mfb7k0yPbKA':'ONE Championship','UCPrONRG9hO1f-OrxW-WH-xg':'PFL MMA','UCos8j6dB44G_nlNpdJdP8SQ':'BRAVE CF','UCv_s-FKXBwsq1zy4GCR3Ycw':'UFC on FOX','UC-hWvVvE-crFl5vg5G8QbqA':'TNT Fight Sports','UCrRttZIypNTA1Mrfwo745Sg':'Paramount+','UCMssVoZVgjD4pyeG6Ic-_Nw':'LFA','UCRqvJVpMT9dzhX5UzRXPQbg':'KSW','UCg5E4hWlXrJX7Ukx80941FA':'Cage Warriors','UC5tRjFcBEfw6pPbPRueTZ_w':'CFFC','UCZZ0UGjWsRdM8_5bsqtxYaQ':'RIZIN'};
const PRI={'UFC':10,'UFC on Paramount+':9,'UFC Fight Pass':9,'ESPN MMA':8,'PFL MMA':10,'Bellator MMA':10,'ONE Championship':10,'RIZIN':10,'KSW':10,'Cage Warriors':10,'LFA':10,'CFFC':9,'BRAVE CF':10,'UFC on FOX':8,'TNT Fight Sports':7,'Paramount+':6,'UFC Eurasia':6,'UFC Brasil':6,'UFC Español':5,'UFC India':5,'UFC (collab)':9};
const N=s=>(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
const BAD=/face ?off|weigh|press conference|presser|preview|embedded|countdown|react|breakdown|interview|post.?fight|walkout|#shorts|predict|simulation|recap|analysis|scrum|media day|open workout|staredown|tribute|documentary|all access|fight week|backstage|octagon interview|pre.?fight|look ahead|by the numbers|top \d+|fight night (in )?\d+ minutes|full event|full card|prelims|main card|watch party|\blive\b|heated|in depth|full blast|two champs|talks|says|explains|reveals|responds|call ?out|speaks|mic |ceremonial|press|hype|promo|trailer|announce|vlog|podcast|pelea completa del evento|full event|event recap|greatest moments|top finishes|best moments|breaks? down|eyes |get into|slaps|hall of fame|for the interim title|fight or die|still has|swinging big|la trilog|the fight that|anniversary|reaction|kids|training|camp|stare|behind the scenes|journey|counterpunch|desaf|risk it all|\bevery\b|domination|is within|flashback|full blast|in depth|best moments|re-?watch|excerpt|aftermath|destined|co-?stream/i;
const POS=/full fight|free fight|pelea gratis|luta gr[aá]tis|highlights?|\bko\b|tko|\bsub\b|\bdec\b|knock|finish|submission|round|\bwins?\b|beats|defeats|stops|flattens|destroys|no commentary|🚨|fight/i;

const W=s=>N(s).replace(/[.'’]/g,'').replace(/[^a-z0-9' ]/g,' ').split(/\s+/).filter(Boolean);
function nameOk(nm,title){const p=W(nm);if(p.length<2)return true;const last=p[p.length-1],first=p[0];
 const raw=title.normalize('NFD').replace(/[̀-ͯ]/g,'');const toks=raw.replace(/[|:()\[\],!?]/g,' | ').split(/\s+/).filter(Boolean);
 let seen=false;for(let i=0;i<toks.length;i++){const t=toks[i].toLowerCase().replace(/[^a-z0-9']/g,'');if(t!==last&&t!==last+"'s")continue;seen=true;
  const prev=i>0?toks[i-1]:'';const pl=prev.toLowerCase().replace(/[^a-z0-9]/g,'');
  if(!prev||prev==='|'||/^(vs|v|x|and|y|e|e|contra)$/.test(pl)||/^['"‘“]/.test(prev)||pl===first||p.slice(0,-1).includes(pl)||!/^[A-Z]/.test(prev)||/^(ufc|pfl|one|bellator|rizin|ksw|lfa)/i.test(prev)||/^(jr|sr)$/.test(pl))continue;
  if(p.length>2&&p.slice(1,-1).includes(pl))continue;
  if(W(title).includes(first))continue;return false}
 return true}
const sec=l=>l?l.split(':').reduce((a,b)=>a*60+ +b,0):0;
const last=n=>{const p=N(n).replace(/[^a-z' -]/g,'').split(/[ -]/).filter(Boolean);const skip=new Set(['jr','ii','iii']);const q=p.filter(x=>!skip.has(x));return q[q.length-1]};
const out={};const cnt={};
for(const [id,q] of T){const isG=id.startsWith('G');const ff=/ full fight$/.test(q);
 let base=q.replace(/ full fight$| highlights$/,'');let m='';const mm=base.match(/ (\d)$/);if(mm&&!isG){m=mm[1];base=base.slice(0,-2)}
 const names=isG?[base]:base.split(' vs ');const lns=names.map(last);
 const seen=new Set(),res=[];for(const src of [O[id],X[id]])for(const v of (src&&src.r)||[])if(!seen.has(v.v)){seen.add(v.v);res.push(v)}
 const cands=[];
 for(const v of res){let ch=OFF[v.cid];if(!ch&&!v.cid&&/^UFC and \d+ more$|^UFC and /.test(v.c||''))ch='UFC (collab)';if(!ch)continue;
  const t=N(v.t);const fl=[];if(!lns.every(l=>t.includes(l)))continue;if(BAD.test(v.t)||(!POS.test(v.t)&&!/pelea completa|luta completa|noquea|finaliza|gana|vence|nocaute|en este d|^[^|]*vs\.? [^|]*( [1-4])?$/i.test(v.t)))continue;if(!names.every(nm=>nameOk(nm,v.t)))continue;const L=sec(v.len);if(L<40)continue;
  let s=PRI[ch]*10;const full=/full fight|free fight|full match|full bout/i.test(v.t)&&L>=300;
  if(L>7200)continue;if(L>3000){if(!/marathon/i.test(v.t))continue;s-=40;fl.push('marathon')}
  if(ff){if(full)s+=40;else fl.push('highlights-not-full')}else{if(!full&&L<=1200)s+=15;else s+=5}
  if(!isG){const tt=v.t.replace(/ufc \d+|\b\d{3,}\b|round \d|\br\d\b|\d+:\d+/gi,'');const nums=(tt.match(/\b[1-4]\b/g)||[]);const rem=/rematch|trilogy|tetralogy|\bii+\b/i.test(tt);
   const want=m||'1';const other=nums.filter(x=>x!==want);
   if(other.length)continue;
   if(want==='1'&&rem)continue;
   if(want!=='1'){if(nums.includes(want)||(want==='2'&&/rematch|\bii\b/i.test(tt))||(want==='3'&&/trilogy|\biii\b/i.test(tt)))s+=20;else fl.push('meeting?')}}
  if(isG){if(/career|highlights|best|knockouts|finishes|every/i.test(v.t))s+=15;}
  cands.push({v:v.v,t:v.t,ch,len:v.len,ago:v.ago,s,fl,kind:full?'full':'hl'})}
 cands.sort((a,b)=>b.s-a.s);const b=cands[0];
 let conf=!b?'NONE':b.fl.length?'CHECK':'OK';cnt[conf]=(cnt[conf]||0)+1;
 out[id]={q,conf,...(b||{}),alts:cands.slice(1,4).map(c=>({v:c.v,t:c.t,ch:c.ch,len:c.len,ago:c.ago,fl:c.fl}))}}
fs.writeFileSync('final.json',JSON.stringify(out));console.log(JSON.stringify(cnt));
