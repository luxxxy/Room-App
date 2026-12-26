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
const report={sceneSha256:sha(scene),profile:'unmodified default production graphics settings, cold Chromium software',cold:null,seed:null,waits:[]};
// Keep production scene, default profile and all exact acceptance predicates.
// A labeled periodic read prevents a generic 90s failure from hiding whether
// persistence failed, contact is stale, or software rendering is blocking RAF.
async function snapshot(page,errors){
 let timer;try{return await Promise.race([page.evaluate(()=>{
  const safe=f=>{try{return f();}catch(e){return {queryError:String(e).slice(0,200)};}};
  const contact=safe(()=>window.roomContact108?.()),dynamic=safe(()=>window.roomDynamicSources44?.()),gpu=safe(()=>window.roomGPUHealth42?.()),p=window.roomLightingProgress800||{};
  return {build:window.roomEngineBuild,progress:{stage:p.stage,done:p.done,total:p.total,elapsedMs:p.elapsedMs,foregroundMs:p.foregroundMs,hiddenMs:p.hiddenMs,error:p.error,stale:p.stale},gi:window.roomGI870,cacheAudit:safe(()=>window.roomGICacheAudit64?.()),persist:window.roomGICompletePersist91,seed:window.roomGISeed104,cache:window.roomGIFast91,contact:contact&&{valid:contact.valid,strength:contact.strength,shelterReady:contact.shelterReady,retained:contact.retained,dirtyRegion:contact.dirtyRegion,stats:contact.stats,queryError:contact.queryError},dynamic:dynamic&&{frame:dynamic.frame,clockPatches:dynamic.clock?.patches,clockLit:dynamic.clock?.receivers?.some(r=>r.nonzero>0),ddgi:dynamic.ddgi,motion:dynamic.motion,motionSupported:dynamic.motionSupported,motionWorker:dynamic.motionWorker,motionError:dynamic.motionError,solarSupported:dynamic.solarSupported,solarWorker:dynamic.solarWorker,solarError:dynamic.solarError,queryError:dynamic.queryError},gpu:gpu&&{shaderErrors:gpu.shaderErrors,contextLost:gpu.contextLost,queryError:gpu.queryError}};
 }),new Promise(resolve=>{timer=setTimeout(()=>resolve({snapshotUnavailable:'renderer evaluation exceeded 15s'}),15000);})]);}catch(e){return {snapshotUnavailable:String(e).slice(0,220),errors:errors.slice(-3)};}finally{clearTimeout(timer);}
}
async function waitLabeled(page,phase,label,predicate,timeout,errors){
 const entry={phase,label,timeoutMs:timeout,elapsedMs:0,ok:false,snapshots:[]};report.waits.push(entry);const begin=performance.now();
 console.log('SEED_WAIT_BEGIN '+JSON.stringify({phase,label,timeoutMs:timeout}));
 let last;
 try{
  for(;;){const remaining=timeout-(performance.now()-begin);if(remaining<=0)throw Error('deadline exceeded');
   try{await page.waitForFunction(predicate,null,{timeout:Math.min(30000,Math.ceil(remaining)),polling:1000});entry.ok=true;break;}
   catch(e){if(e.name!=='TimeoutError')throw e;last=await snapshot(page,errors);entry.snapshots.push(last);console.log('SEED_WAIT_SNAPSHOT '+JSON.stringify({phase,label,elapsedMs:Math.round(performance.now()-begin),state:last,errors:errors.slice(-3)}));if(errors.length||last?.gpu?.shaderErrors>0||last?.gpu?.contextLost)throw Error('GPU/JS before completion');}
  }
  entry.complete=await snapshot(page,errors);if(errors.length||entry.complete?.gpu?.shaderErrors>0||entry.complete?.gpu?.contextLost){entry.ok=false;throw Error('GPU/JS at completion');}
  console.log('SEED_WAIT_END '+JSON.stringify({phase,label,elapsedMs:Math.round(performance.now()-begin),state:entry.complete}));
 }catch(e){entry.ok=false;entry.failure=String(e);entry.complete=last||await snapshot(page,errors);throw Error('['+phase+'/'+label+'] '+String(e)+' state='+JSON.stringify(entry.complete)+' errors='+JSON.stringify(errors.slice(-3)));}
 finally{entry.elapsedMs=Math.round(performance.now()-begin);}
}

async function setup(seed,deferDynamic=false){
 const context=await browser.newContext({viewport:{width:720,height:480},deviceScaleFactor:1});
 const page=await context.newPage(),errors=[];
 page.on('pageerror',e=>errors.push(String(e.message).slice(0,350)));
 page.on('console',m=>{if(m.type()==='error')errors.push(m.text().replace(/data:[^\s]+/g,'[data omitted]').slice(0,350));});
 if(seed)await page.addInitScript(v=>{globalThis.roomGITestSeed104=v;},seed);
 await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
 const started=performance.now(),phase=seed?'warm':'cold';
 console.log('SEED_CONTEXT_BEGIN '+phase);
 try{await page.goto(base+'/room.html',{waitUntil:'domcontentloaded',timeout:120000});}catch(e){throw Error('['+phase+'/navigation] '+String(e));}
 await waitLabeled(page,phase,'gi-ready',()=>window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid&&window.roomLightingProgress800?.stage==='ready',600000,errors);
 if(!seed){
  // The actual full bake is awaited by run348 before both validity flags are
  // published. An explicit completed failed persistence with no active bake is
  // terminal, not a reason to burn another 90s. Only a genuinely pending/new
  // bake or blocked observer gets the bounded 180s grace.
  await waitLabeled(page,phase,'complete-persistence',()=>{const p=window.roomGICompletePersist91,a=window.roomGICacheAudit64?.();return p?.ok===true||(p?.ok===false&&!p.pending&&!!p.reason&&a&&!a.busy);},180000,errors);
  const persisted=await page.evaluate(()=>window.roomGICompletePersist91);
  if(persisted?.ok!==true)throw Error('[cold/complete-persistence] exact full cache failed: '+JSON.stringify({persist:persisted,state:await snapshot(page,errors)}));
 }
 // Contact strength is applied by the rendering loop after the field is ready;
 // software Chromium may spend a long frame finishing shader/reflection work.
 await waitLabeled(page,phase,'world-contact',()=>window.roomContact108?.().valid&&window.roomContact108?.().strength>0&&window.roomContact108?.().shelterReady===1,180000,errors);
 const result={context,page,errors,phase,started};
 if(!deferDynamic)await finishDynamic(result);else await readState(result);
 return result;
}
async function readState(result){const {page,errors,started}=result;
 const state=await page.evaluate(()=>({build:window.roomEngineBuild,gpu:window.roomGPUHealth42?.(),gi:window.roomLightingProgress800,cache:window.roomGIFast91,seed:window.roomGISeed104,persist:window.roomGICompletePersist91,pass:window.roomRenderPasses894,audit:window.roomGIAudit34?.(),contact:window.roomContact108?.(),dynamic:window.roomDynamicSources44?.()}));
 if(errors.length||state.gpu?.shaderErrors!==0||state.gpu?.contextLost)throw Error('GPU/JS: '+JSON.stringify({errors,gpu:state.gpu}));
 result.state=state;result.elapsedMs=Math.round(performance.now()-started);
}
async function finishDynamic(result){const {page,phase,errors}=result;
 await waitLabeled(page,phase,'dynamic-sources',()=>{const d=window.roomDynamicSources44?.();return d&&d.clock?.patches>0&&d.clock.receivers.some(r=>r.nonzero>0)&&d.ddgi&&d.motion&&(!d.motionSupported||d.motionWorker)&&!d.motionError&&(!d.solarSupported||d.solarWorker)&&!d.solarError;},420000,errors);
 await readState(result);
}
try{
 const retained=process.env.ROOM92_RETAINED_STAGE76_DIR;
 if(retained){
  const old=JSON.parse(await fs.readFile(path.join(retained,'gi-seed-report.json'),'utf8'));
  const seedBytes=await fs.readFile(path.join(retained,'gi-seed91.json')),entry=JSON.parse(seedBytes.toString('utf8')),fingerprint=old.cold?.persist?.fingerprint,v=old.seed,c=old.cold;
  const exactOld='23fceeb11db6fab7c4ffe793130f4921cd15e5b23f4ed824edc62319f2cfdc52',exactNew='a7a4882354711ac02c6c8ba0e6778241eb13fdf8342bcafe5eaee3ed83ca9dba';
  const warmMatches=q=>!!(q?.seed?.hit&&q.seed.fingerprint===fingerprint&&q.cache?.hit&&q.cache?.geometrySkipped&&q.cache.fingerprint===fingerprint&&q.gi?.cacheHit&&q.contact?.valid&&q.contact?.shelterReady===1&&q.dynamic?.clock?.patches&&q.dynamic?.ddgi&&q.dynamic?.motion&&q.dynamic?.solarWorker&&q.dynamic?.motionWorker&&q.gpu?.shaderErrors===0&&q.gpu?.contextLost===false);
  if(!(old.ok===true&&old.sceneSha256===exactOld&&report.sceneSha256===exactNew&&c?.build?.stage===76&&v?.build?.stage===76&&c.persist?.ok&&c.gi?.stage==='ready'&&c.gpu?.shaderErrors===0&&c.gpu?.contextLost===false&&c.contact?.valid&&c.contact?.shelterReady===1&&c.dynamic?.ddgi&&c.dynamic?.motion&&c.dynamic?.solarWorker&&c.dynamic?.motionWorker&&warmMatches(v)&&Number.isInteger(fingerprint)&&v.sha256===sha(seedBytes)&&v.bytes===seedBytes.length&&typeof entry.signature==='string'&&Number.isInteger(entry.checksum)&&Object.keys(entry).length===10))throw Error('Prior exact stage76 proof/identity mismatch');
  report.profile='stage76 exact verified cold transport reused: tuple representation and read-only version metadata solely changed; actual fresh stage77 warm verification';
  report.priorColdProof={sourceSha256:exactOld,runId:52010374297,reportSha256:sha(await fs.readFile(path.join(retained,'gi-seed-report.json'))),fingerprint,seedSha256:sha(seedBytes),actualStage:76};
  report.cold={...c,provenance:'actual stage76 cold proof, identical transport; not stage77 cold run'};
  const warm=await setup(entry);
  if(warm.state.build?.stage!==77||warm.state.build?.version!=='9.2-realism'||!warmMatches(warm.state))throw Error('Stage77 retained cache refused or warm actual gates failed');
  report.seed={elapsedMs:warm.elapsedMs,...warm.state,sha256:sha(seedBytes),bytes:seedBytes.length,verifiedFreshStage77:true};
  await warm.context.close();
  await fs.writeFile(path.join(qa,'gi-seed91.json'),seedBytes);report.ok=true;
  console.log('FINAL77_VERIFIED_REUSE '+JSON.stringify({fingerprint,sourceSha256:report.sceneSha256,seedSha256:sha(seedBytes),cacheMs:report.seed.cache.elapsedMs}));
 }else{
 const cold=await setup(null,true);report.cold={elapsedMs:cold.elapsedMs,...cold.state};
 const fingerprint=cold.state.persist.fingerprint;
 const entry=await cold.page.evaluate(()=>new Promise((resolve,reject)=>{
  const req=indexedDB.open('room-gi-88',1);req.onerror=()=>reject(req.error);req.onsuccess=()=>{
   const db=req.result,tx=db.transaction('entries'),r=tx.objectStore('entries').getAll();
   r.onerror=()=>{db.close();reject(r.error);};r.onsuccess=()=>{const rows=r.result.filter(v=>v.id.startsWith('room.completeGI91.v1|'));db.close();if(rows.length!==1)reject(Error('Expected one exact complete cache, got '+rows.length));else resolve(rows[0].entry);};
  };
 }));
 if(!entry||typeof entry.signature!=='string'||!Number.isInteger(entry.checksum)||Object.keys(entry).length!==10)throw Error('Invalid seed schema');
 const seedBytes=Buffer.from(JSON.stringify(entry),'utf8');
 // Retain actual cold persisted bytes immediately, before any late worker gate.
 await fs.writeFile(path.join(qa,'gi-seed-candidate91.json'),seedBytes);report.candidateSeed={sha256:sha(seedBytes),bytes:seedBytes.length,fingerprint,quarantined:true};
 await fs.writeFile(path.join(qa,'gi-seed-report.json'),JSON.stringify(report,null,2));
 const warmMatches=v=>!!(v?.seed?.hit&&v.seed.fingerprint===fingerprint&&v.cache?.hit&&v.cache?.geometrySkipped&&v.cache.fingerprint===fingerprint&&v.gi?.cacheHit&&v.contact?.shelterReady===1&&v.dynamic?.clock?.patches&&v.dynamic?.ddgi&&v.dynamic?.motion&&v.dynamic?.solarWorker&&v.dynamic?.motionWorker);
 let prior=null;const proofPath=process.env.ROOM91_STAGE74_PRIOR_SEED_PROOF;
 if(proofPath){try{const q=JSON.parse(await fs.readFile(proofPath,'utf8'));const v=q.seed,c=q.cold;const exactSource='3088ea3a5024995482a443291a63a9bfc11d703f47833a684f316bc8453d2e1a',exactSeed='c09a48e50a50a003ff3c42cb1d1e21920c1f091e314eda1dc26c3d9fddb5990c';
  if(q.ok===true&&q.runId===51996074196&&q.jobId===160765127662&&q.artifactId===17932076961&&q.commit==='ce61877261b1520ea11f0d0a26d23078892d804e'&&q.originalReportSha256==='ac50d166c6287b61b5f289de77b2b08fd875f2703826aad5a1f994abcd55ab97'&&q.sceneSha256===exactSource&&report.sceneSha256===exactSource&&q.coldFingerprint===fingerprint&&v?.build?.stage===74&&v.sha256===exactSeed&&sha(seedBytes)===exactSeed&&v.bytes===seedBytes.length&&v.gpu?.shaderErrors===0&&v.gpu?.contextLost===false&&v.gi?.stage==='ready'&&v.contact?.valid&&v.contact?.strength>0&&v.dynamic?.clock?.receivers?.some(r=>r.nonzero>0)&&!v.dynamic?.solarError&&!v.dynamic?.motionError&&warmMatches(v)&&c?.build?.stage===74&&c.gpu?.shaderErrors===0&&c.gpu?.contextLost===false&&c.gi?.stage==='ready'&&c.persist?.ok===true&&c.persist.fingerprint===fingerprint&&c.contact?.valid&&c.contact?.strength>0&&c.contact?.shelterReady===1&&c.dynamic?.clock?.patches>0&&c.dynamic?.clock?.receivers?.some(r=>r.nonzero>0)&&c.dynamic?.ddgi&&c.dynamic?.motion&&c.dynamic?.solarWorker&&c.dynamic?.motionWorker&&!c.dynamic?.solarError&&!c.dynamic?.motionError)prior=q;
  else console.log('SEED_PRIOR_PROOF_MISS '+JSON.stringify({sceneSha256:report.sceneSha256,actualSeedSha256:sha(seedBytes),fingerprint,reason:'identity or verified warm proof mismatch; full warm gate follows'}));
 }catch(e){console.log('SEED_PRIOR_PROOF_MISS '+String(e));}}
 if(prior){report.cold.reusedExactColdDynamicProof={runId:prior.runId,jobId:prior.jobId,artifactId:prior.artifactId,dynamic:prior.cold.dynamic};report.seed={...prior.seed,reusedExactWarmProof:true,proofRunId:prior.runId,proofJobId:prior.jobId,proofArtifactId:prior.artifactId};await cold.context.close();console.log('SEED_PRIOR_PROOF_HIT '+JSON.stringify({sourceSha256:report.sceneSha256,seedSha256:sha(seedBytes),fingerprint,run:prior.runId,artifact:prior.artifactId}));}
 else{await finishDynamic(cold);report.cold={elapsedMs:cold.elapsedMs,...cold.state};await cold.context.close();const warm=await setup(entry);report.seed={elapsedMs:warm.elapsedMs,...warm.state,bytes:seedBytes.length,sha256:sha(seedBytes)};if(!warmMatches(warm.state))throw Error('Fresh-context seed did not match exactly');await warm.context.close();}
 await fs.writeFile(path.join(qa,'gi-seed91.json'),seedBytes);report.candidateSeed.quarantined=false;report.ok=true;
 console.log(JSON.stringify({ok:true,coldBakeMs:cold.state.gi.elapsedMs,seedRestoreMs:report.seed.cache.elapsedMs,reusedExactWarmProof:!!prior,fingerprint,seedBytes:seedBytes.length,sha256:sha(seedBytes),sceneSha256:report.sceneSha256}));
 }
}catch(e){report.ok=false;report.failure=String(e);console.error(String(e));process.exitCode=1;}
finally{await fs.writeFile(path.join(qa,'gi-seed-report.json'),JSON.stringify(report,null,2));await browser.close();await new Promise(r=>server.close(r));}
