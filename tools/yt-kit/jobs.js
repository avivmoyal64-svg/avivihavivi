// node jobs.js <index.html>  -> t.json ([id,query]) + keys.json ({id:[YT keys]}) for every chip/fighter WITHOUT a YT entry
const fs=require('fs');const h=fs.readFileSync(process.argv[2]||'index.html','utf8');
const grab=(name)=>{const i=h.indexOf('const '+name+'=');let j=i+name.length+7,d=0;for(;j<h.length;j++){const c=h[j];if(c=='{')d++;else if(c=='}'){d--;if(d==0){j++;break}}}return JSON.parse(h.slice(i+name.length+7,j))};
const D=grab('D'),YT=grab('YT');
const norm=s=>s.normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/[^a-z0-9 ]/g,'').replace(/\s+/g,' ').trim();
const jobs=new Map(),gen=[];
for(const arr of Object.values(D))for(const f of arr){
 const chips=[...(f.hl||[]).map(c=>['hl',c]),...(f.ff||[]).map(c=>['ff',c])].filter(([t,c])=>c!=='General Highlights');
 if(!chips.length){if(!YT[f.n+'|*'])gen.push(f.n);continue}
 for(const [t,c] of chips){if(YT[f.n+'|'+c])continue;let a=f.n,b=c,m='';
  if(c.includes(' vs. '))[a,b]=c.split(' vs. ');const mm=b.match(/^(.*) (\d)$/);if(mm){b=mm[1];m=mm[2]}
  const key=[norm(a),norm(b)].sort().join('|')+'#'+m;if(!jobs.has(key))jobs.set(key,{a,b,m,ff:false,keys:[]});
  const J=jobs.get(key);J.keys.push(f.n+'|'+c);if(t=='ff')J.ff=true}}
// invisible pending list: fights chosen by the weekly task, shown on the site only once an official video is found
const P=JSON.parse(fs.readFileSync(require('path').join(__dirname,'pending.json'),'utf8'));
P.forEach((p,i)=>{const key=[norm(p.fighter),norm(p.opp)].sort().join('|')+'#'+(p.m||'');
 if(!jobs.has(key))jobs.set(key,{a:p.fighter,b:p.opp,m:p.m||'',ff:p.list==='ff',keys:[]});
 const J=jobs.get(key);if(p.list==='ff')J.ff=true;(J.pend=J.pend||[]).push(i)});
const T=[],K={},PK={};let n=0;
for(const j of jobs.values()){const id=String(n++);T.push([id,`${j.a} vs ${j.b}${j.m&&j.m!=='1'?' '+j.m:''}${j.ff?' full fight':''}`]);K[id]=j.keys;if(j.pend)PK[id]=j.pend}
gen.forEach((g,k)=>{T.push(['G'+k,g+' highlights']);K['G'+k]=[g+'|*']});
fs.writeFileSync('t.json',JSON.stringify(T));fs.writeFileSync('keys.json',JSON.stringify(K));fs.writeFileSync('pkeys.json',JSON.stringify(PK));
console.log('pending',P.length,'missing jobs',T.length,'(fights',jobs.size+', general',gen.length+')');
