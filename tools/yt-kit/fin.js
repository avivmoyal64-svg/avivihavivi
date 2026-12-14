const fs=require('fs'),cp=require('child_process');
const raw=JSON.parse(fs.readFileSync('extra_raw.json'));const X={};
for(const [k,v] of Object.entries(raw)){const b=k.split('#')[0];(X[b]=X[b]||{r:[]}).r.push(...(v.r||[]))}
fs.writeFileSync('extra.json',JSON.stringify(X));
cp.execFileSync('node',['pick2.js','t.json','out2.json','extra.json'],{stdio:'inherit'});
const F=JSON.parse(fs.readFileSync('final.json'));
const OKA=/^(UFC|ufcespanol|UFC Español|UFC Eurasia|UFC on Paramount\+|ESPN MMA|BellatorMMA|Bellator MMA|UFC India|UFC FIGHT PASS|UFC Brasil|ONE Championship|PFL MMA|BRAVE Combat Federation|UFC ON FOX|TNT Fight Sports|Paramount Plus|LFA Fights ?|KSW International|Cage Warriors|CFFC.*|RIZIN FIGHTING FEDERATION)$/;
let n=0;const cnt={};
for(const [id,x] of Object.entries(F)){if(!x.v)continue;
 let tries=[x,...(x.alts||[])];let chosen=null;
 for(const c of tries){let code='',a='';try{const o=cp.execFileSync('curl',['-s','-m','15','-w','\n%{http_code}','https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+c.v]).toString();const i=o.lastIndexOf('\n');code=o.slice(i+1);if(code==='200')a=JSON.parse(o.slice(0,i)).author_name}catch(e){code='err'}
  if(code==='200'&&!OKA.test(a)){c.reject='oembed author '+a;continue}
  if(code!=='200'){c.reject='not public/available (oEmbed '+code+')';continue} // private, deleted or blocked videos never pass
  c.oe=code==='200'?'ok:'+a:'embed-off('+code+')';chosen=c;break}
 if(!chosen){x.conf='NONE';x.v=null}else if(chosen!==x){Object.assign(x,{v:chosen.v,t:chosen.t,ch:chosen.ch,len:chosen.len,fl:[...(chosen.fl||[]),'alt'],conf:'CHECK'});x.oe=chosen.oe}else x.oe=chosen.oe;
 cnt[x.conf]=(cnt[x.conf]||0)+1}
fs.writeFileSync('final2.json',JSON.stringify(F));console.log('after oembed',JSON.stringify(cnt));
