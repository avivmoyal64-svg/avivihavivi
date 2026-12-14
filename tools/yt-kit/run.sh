#!/bin/sh
# Runs inside a Vercel Sandbox that can reach youtube.com. Needs t.json + keys.json (from jobs.js) in this folder.
set -e
node yt2.js t.json out2.json
node pick2.js t.json out2.json > /dev/null
node -e "const f=require('./final.json');const T=require('./t.json');const t2=[];for(const [id,q] of T){if(f[id].conf==='OK')continue;const base=q.replace(/ full fight$| highlights$/,'');if(id[0]==='G'){t2.push([id+'#a',base+' UFC highlights'],[id+'#b',base+' knockout'],[id+'#c',q]);continue}t2.push([id+'#a',base+(/ full fight$/.test(q)?' highlights':' full fight')],[id+'#b',base.replace(/ (\d)$/,'')+' UFC'],[id+'#c',q])}require('fs').writeFileSync('t2.json',JSON.stringify(t2.length?t2:[['x','ufc']]))"
node yt2.js t2.json extra_raw.json
node fin.js
echo RUN-DONE
