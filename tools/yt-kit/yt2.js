// usage: node yt.js jobs.json out.json  — searches YouTube for every job, keeps top 12 results with channel/length/date
const fs=require('fs');const [,,inp,outp]=process.argv;
const T=JSON.parse(fs.readFileSync(inp));
const tasks=T.map(([id,q])=>({id,q}));
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function search(q){for(let t=0;t<3;t++){try{
 const h=require('child_process').execFileSync('curl',['-s','-m','25','-H','accept-language: en-US,en','-A','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36','https://www.youtube.com/results?hl=en&gl=US&search_query='+encodeURIComponent(q)],{maxBuffer:1e8}).toString();const resp={status:0};
 const m=h.match(/var ytInitialData = (\{.*?\});<\/script>/s);if(!m){console.log('nodata',resp.status,q,h.length,h.slice(0,120).replace(/\s+/g,' '));throw new Error('nodata')}
 const out=[];JSON.stringify(JSON.parse(m[1]),(k,v)=>{if(k==='videoRenderer'&&v&&v.videoId)out.push({v:v.videoId,t:(v.title?.runs||[]).map(r=>r.text).join(''),c:v.ownerText?.runs?.[0]?.text,cid:v.ownerText?.runs?.[0]?.navigationEndpoint?.browseEndpoint?.browseId,h:v.ownerText?.runs?.[0]?.navigationEndpoint?.browseEndpoint?.canonicalBaseUrl,ver:JSON.stringify(v.ownerBadges||[]).includes('VERIFIED'),len:v.lengthText?.simpleText||'',ago:v.publishedTimeText?.simpleText||'',views:v.viewCountText?.simpleText||''});return v});
 return out.slice(0,12)}catch(e){console.log('err',q,String(e).slice(0,80));await sleep(3000)}}return null}
(async()=>{let res={};try{res=JSON.parse(fs.readFileSync(outp))}catch(e){};for(const k in res)if(!res[k].r)delete res[k];const todo=tasks.filter(t=>!res[t.id]);let i=0;
 const worker=async()=>{while(i<todo.length){const t=todo[i++];res[t.id]={q:t.q,r:await search(t.q)};if(Object.keys(res).length%25==0){console.log('progress',Object.keys(res).length);fs.writeFileSync(outp,JSON.stringify(res))}await sleep(300)}};
 await worker();
 fs.writeFileSync(outp,JSON.stringify(res));
 console.log('done',Object.keys(res).length,'failed',Object.values(res).filter(x=>!x.r).length)})();
