// node apply.js <index.html>  -> adds new picks from final2.json (via keys.json) into const YT; prints a summary
const fs=require('fs');const file=process.argv[2]||'index.html';let h=fs.readFileSync(file,'utf8');
const F=JSON.parse(fs.readFileSync('final2.json'));const K=JSON.parse(fs.readFileSync('keys.json'));const T=Object.fromEntries(JSON.parse(fs.readFileSync('t.json')));
const i=h.indexOf('const YT=');const j=h.indexOf(';\n',i);const YT=JSON.parse(h.slice(i+9,j));
const added=[],skipped=[];
for(const [id,x] of Object.entries(F)){if(!x.v){skipped.push(T[id]+' (no official video)');continue}
 const m=(T[id].replace(/ full fight$| highlights$/,'').match(/ (\d)$/)||[])[1];
 if(x.conf!=='OK'&&m&&m!=='1'&&!/marathon/.test((x.fl||[]).join())){skipped.push(T[id]+' (rematch meeting not confirmed)');continue}
 for(const k of K[id]){YT[k]=x.v}added.push(`${T[id]} -> https://youtu.be/${x.v} [${x.ch}] ${x.t}`)}
h=h.slice(0,i+9)+JSON.stringify(YT)+h.slice(j);fs.writeFileSync(file,h);
fs.writeFileSync('summary.txt','ADDED '+added.length+'\n'+added.join('\n')+'\n\nSTILL MISSING '+skipped.length+'\n'+skipped.join('\n')+'\n');
console.log('added',added.length,'missing',skipped.length);
