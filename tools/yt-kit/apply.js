// node apply.js <index.html>  -> adds new picks from final2.json (via keys.json) into const YT; prints a summary
const fs=require('fs');const file=process.argv[2]||'index.html';let h=fs.readFileSync(file,'utf8');
const F=JSON.parse(fs.readFileSync('final2.json'));const K=JSON.parse(fs.readFileSync('keys.json'));const T=Object.fromEntries(JSON.parse(fs.readFileSync('t.json')));
const i=h.indexOf('const YT=');const j=h.indexOf(';\n',i);const YT=JSON.parse(h.slice(i+9,j));
const PK=fs.existsSync('pkeys.json')?JSON.parse(fs.readFileSync('pkeys.json')):{};
const pfile=require('path').join(__dirname,'pending.json');const P=JSON.parse(fs.readFileSync(pfile,'utf8'));const done=new Set();
// insert a chip into fighter's hl/ff array in const D by text edit (keeps the file's formatting)
function addChip(name,list,chip){const at=h.indexOf('"n": '+JSON.stringify(name)+',');if(at<0)return false;const end=h.indexOf('}',at);
 const k=h.indexOf('"'+list+'": [',at);if(k<0||k>end)return false;const s=k+list.length+5;const close=h.indexOf(']',s);
 const cur=JSON.parse(h.slice(s-1,close+1));if(cur.includes(chip))return true;
 h=h.slice(0,s)+JSON.stringify(chip)+(cur.length?', ':'')+h.slice(s);return true}
const added=[],skipped=[];
for(const [id,x] of Object.entries(F)){if(!x.v){skipped.push(T[id]+' (no official video)');continue}
 const m=(T[id].replace(/ full fight$| highlights$/,'').match(/ (\d)$/)||[])[1];
 if(x.conf!=='OK'&&m&&m!=='1'&&!/marathon/.test((x.fl||[]).join())){skipped.push(T[id]+' (rematch meeting not confirmed)');continue}
 for(const k of K[id]){YT[k]=x.v}
 for(const pi of (PK[id]||[])){const p=P[pi];if(addChip(p.fighter,p.list,p.chip)){YT[p.fighter+'|'+p.chip]=x.v;done.add(pi);added.push('NEW CHIP '+p.fighter+' ['+p.list+'] '+p.chip+' ('+p.why+')')}}
 added.push(`${T[id]} -> https://youtu.be/${x.v} [${x.ch}] ${x.t}`)}
const i2=h.indexOf('const YT=');const j2=h.indexOf(';\n',i2);h=h.slice(0,i2+9)+JSON.stringify(YT)+h.slice(j2);
fs.writeFileSync(pfile,JSON.stringify(P.filter((p,k)=>!done.has(k)),null,1)+'\n');fs.writeFileSync(file,h);
fs.writeFileSync('summary.txt','ADDED '+added.length+'\n'+added.join('\n')+'\n\nSTILL MISSING '+skipped.length+'\n'+skipped.join('\n')+'\n');
console.log('added',added.length,'missing',skipped.length);
