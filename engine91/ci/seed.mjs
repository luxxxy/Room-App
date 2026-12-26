/** Bake exact initial/default GI in the real renderer and prove a new browser
 * context restores it (not an existing IndexedDB entry). No screenshots. */
import fs from 'node:fs/promises';
import path from 'node:path';
import http from 'node:http';
import {createHash} from 'node:crypto';
import {createRequire} from 'node:module';
import {performance} from 'node:perf_hooks';
const qa=path.resolve('.room91qa'),root=path.join(qa,'candidate'),require=createRequire(path.join(qa,'package.json'));
const {chromium}=require('playwright');
const sha=x=>createHash('sha256').update(x).digest('hex');
const scene=await fs.readFile(path.join(root,'room.html'));
const server=http.createServer(async(req,res)=>{
 try{
  const p=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));
  if(!p.startsWith(root+path.sep)||!['.html','.js'].includes(path.extname(p)))throw Error('invalid path');
  res.writeHead(200,{'Content-Type':p.endsWith('.html')?'text/html; charset=utf-8':'text/javascript; charset=utf-8','Cache-Control':'no-store'});
  res.end(await fs.readFile(p));
 }catch(e){res.writeHead(404);res.end('not found');}
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
const report={sceneSha256:sha(scene),profile:'unmodified default production graphics settings, cold Chromium software',cold:null,seed:null};
async function setup(seed){
 const context=await browser.newContext({viewport:{width:720,height:480},deviceScaleFactor:1});
 const page=await context.newPage(),errors=[];
 page.on('pageerror',e=>errors.push(String(e.message).slice(0,350)));
 page.on('console',m=>{if(m.type()==='error')errors.push(m.text().replace(/data:[^\s]+/g,'[data omitted]').slice(0,350));});
 if(seed)await page.addInitScript(v=>{globalThis.roomGITestSeed104=v;},seed);
 await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
 const started=performance.now();
 await page.goto(base+'/room.html',{waitUntil:'domcontentloaded',timeout:120000});
 await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid&&window.roomLightingProgress800?.stage==='ready',null,{timeout:600000});
 if(!seed)await page.waitForFunction(()=>window.roomGICompletePersist91?.ok===true,null,{timeout:90000});
 await page.waitForFunction(()=>window.roomContact108?.().valid&&window.roomContact108?.().strength>0&&window.roomContact108?.().shelterReady===1,null,{timeout:90000});
 await page.waitForFunction(()=>{const d=window.roomDynamicSources44?.();return d&&d.clock?.patches>0&&d.clock.receivers.some(r=>r.nonzero>0)&&d.ddgi&&d.motion&&(!d.motionSupported||d.motionWorker)&&!d.motionError&&(!d.solarSupported||d.solarWorker)&&!d.solarError;},null,{timeout:240000});
 const state=await page.evaluate(()=>({build:window.roomEngineBuild,gpu:window.roomGPUHealth42?.(),gi:window.roomLightingProgress800,cache:window.roomGIFast91,seed:window.roomGISeed104,persist:window.roomGICompletePersist91,pass:window.roomRenderPasses894,audit:window.roomGIAudit34?.(),contact:window.roomContact108?.(),dynamic:window.roomDynamicSources44?.()}));
 if(errors.length||state.gpu?.shaderErrors!==0||state.gpu?.contextLost)throw Error('GPU/JS: '+JSON.stringify({errors,gpu:state.gpu}));
 return {context,page,state,elapsedMs:Math.round(performance.now()-started)};
}
try{
 const cold=await setup(null);report.cold={elapsedMs:cold.elapsedMs,...cold.state};
 const fingerprint=cold.state.persist.fingerprint;
 const entry=await cold.page.evaluate(()=>new Promise((resolve,reject)=>{
  const req=indexedDB.open('room-gi-88',1);req.onerror=()=>reject(req.error);req.onsuccess=()=>{
   const db=req.result,tx=db.transaction('entries'),r=tx.objectStore('entries').getAll();
   r.onerror=()=>{db.close();reject(r.error);};r.onsuccess=()=>{const rows=r.result.filter(v=>v.id.startsWith('room.completeGI91.v1|'));db.close();if(rows.length!==1)reject(Error('Expected one exact complete cache, got '+rows.length));else resolve(rows[0].entry);};
  };
 }));
 if(!entry||typeof entry.signature!=='string'||!Number.isInteger(entry.checksum)||Object.keys(entry).length!==10)throw Error('Invalid seed schema');
 const seedBytes=Buffer.from(JSON.stringify(entry),'utf8');
 await cold.context.close();
 const warm=await setup(entry);report.seed={elapsedMs:warm.elapsedMs,...warm.state,bytes:seedBytes.length,sha256:sha(seedBytes)};
 if(!warm.state.seed?.hit||warm.state.seed.fingerprint!==fingerprint||!warm.state.cache?.hit||!warm.state.cache?.geometrySkipped||warm.state.cache.fingerprint!==fingerprint||!warm.state.gi?.cacheHit||warm.state.contact?.shelterReady!==1||!warm.state.dynamic?.clock?.patches||!warm.state.dynamic?.ddgi||!warm.state.dynamic?.motion||!warm.state.dynamic?.solarWorker||!warm.state.dynamic?.motionWorker)throw Error('Fresh-context seed did not match exactly');
 await warm.context.close();
 await fs.writeFile(path.join(qa,'gi-seed91.json'),seedBytes);report.ok=true;
 console.log(JSON.stringify({ok:true,coldBakeMs:cold.state.gi.elapsedMs,seedRestoreMs:warm.state.cache.elapsedMs,fingerprint,seedBytes:seedBytes.length,sha256:sha(seedBytes),sceneSha256:report.sceneSha256}));
}catch(e){report.ok=false;report.failure=String(e);console.error(String(e));process.exitCode=1;}
finally{await fs.writeFile(path.join(qa,'gi-seed-report.json'),JSON.stringify(report,null,2));await browser.close();await new Promise(r=>server.close(r));}
