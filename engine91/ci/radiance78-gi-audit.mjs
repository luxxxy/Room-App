import fs from 'node:fs/promises';import path from 'node:path';import http from 'node:http';import {createHash} from 'node:crypto';import {createRequire} from 'node:module';
const qa=path.resolve('.room91qa'),root=path.join(qa,'candidate'),require=createRequire(path.join(qa,'package.json')),{chromium}=require('playwright');
const sha=x=>createHash('sha256').update(x).digest('hex'),raw=await fs.readFile(path.join(root,'room.html'));
if(sha(raw)!=='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220')throw Error('wrong exact source');
const settings={scale:50,sun:512,lamp:256,tvShadow:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,giAtlas:50,lampAtlas:50,giGrid:50,giSamples:1,giBounces:2,giAlbedoSize:32,geometryDetail:1,textureDetail:1,horizonAO:true,horizonSteps:2,giIdle:false,fpsLimit:30,adaptive:false};
const report={sha:sha(raw),scope:'Actual stage78 private source and original textures; fresh browser/no shipped or stage77 seed. Reduced QA GI/raster quality for two bounded actual bakes. Main RAF, real transport, actual controls. QA fault injection delays optional storage and modifies one real day-worker result tuple only, production validation/retry/rollback untouched. Numeric receivers only, no screenshots.',settings,errors:[],phases:{},checks:{}};
const save=()=>fs.writeFile(path.join(qa,'radiance78-gi-report.json'),JSON.stringify(report,null,2));
function install(){
 window.qa78Manual=true;
 const fault={readArmed:true,readEntered:false,readUnderlyingDone:false,readRelease:null,workerArmed:true,workerRejected:null,workerAccepted:null,persistArmed:false,persistEntered:false,persistRelease:null,persistUnderlyingDone:false};
 const F=window.qa78Fault=fault;
 function hash(a){if(!a)return null;let h=2166136261;for(let i=0;i<a.length;i++){h^=a[i];h=Math.imul(h,16777619);}return h>>>0;}
 function hs(){return {day:hash(atlas313),dir:hash(dirData346),lamp:hash(lampData374),tv:hash(tvData376),visibility:hash(dyn334),contact:hash(contactData108)};}
 function keys(){return {day:fullState357,art:baked348,vis:appliedVisibility884,contact:contactKey108,geometry:state348()};}
 function expected(){const t=tx92,b=t?.backup;return b?{hashes:{day:hash(b.day),dir:hash(b.dir??dirData346),lamp:hash(b.lamp),tv:hash(b.tv),visibility:hash(t.visibility?.data??dyn334),contact:hash(t.contact?.data??contactData108)},keys:{day:b.full,art:b.baked,vis:t.visibility?.key??appliedVisibility884,contact:t.contact?.key??contactKey108},remembered:{visibility:!!t.visibility,contact:!!t.contact},epoch:t.epoch}:null;}
 function state(){const p=window.roomLightingProgress800||{},c=window.roomContact108(),d=window.roomDynamicSources44();return {build:window.roomEngineBuild,status:window.roomGIStatus92(),progress:{stage:p.stage,done:p.done,total:p.total,elapsed:p.elapsedMs,stale:p.stale,error:p.error},ui:document.getElementById('lightProgress800')?.textContent,cache:window.roomGICacheAudit64(),seed:window.roomGISeed104,fast:window.roomGIFast91,persist:window.roomGICompletePersist91,contact:{valid:c.valid,retained:c.retained,strength:c.strength,ready:c.shelterReady,dirty:c.dirtyRegion},ready:[daylightReady832.value,lampReady374.value,tvReady840.value],weights:{on,lamp:lampLevel278,light:light.intensity,lampGI:spatial281.lampGI.value,day:spatial281.day.value,tv:spatial281.tv.value,tvGI:spatial281.tvGI.value,tvOn:tvOn292,hour:hour361},hashes:hs(),keys:keys(),tx:{active:!!tx92,bytes:window.roomGIBackupBytes38??0,contact:!!tx92?.contact,visibility:!!tx92?.visibility},rollback:window.roomGIRollbacks36||0,cancel:window.roomGICancel113??null,worker:window.roomGIWorker850??null,ddgi:window.roomDDGI115??null,dynamic:{motion:d.motionWorker,solar:d.solarWorker,motionError:d.motionError,solarError:d.solarError},gpu:window.roomGPUHealth42(),audit:window.roomGIAudit34(),fault:{readEntered:F.readEntered,readUnderlyingDone:F.readUnderlyingDone,workerRejected:F.workerRejected,workerAccepted:F.workerAccepted,persistEntered:F.persistEntered,persistUnderlyingDone:F.persistUnderlyingDone}};}
 function optionalRead(p){if(!F.readArmed)return p;F.readArmed=false;F.readEntered=true;const original=Promise.resolve(p);original.then(()=>{F.readUnderlyingDone=true},()=>{F.readUnderlyingDone=true});return new Promise((resolve,reject)=>{F.readRelease=()=>original.then(resolve,reject);});}
 function optionalPersist(p){if(!F.persistArmed)return p;F.persistArmed=false;F.persistEntered=true;F.expected=expected();F.published={hashes:hs(),keys:keys(),status:state()};const original=Promise.resolve(p);original.then(()=>{F.persistUnderlyingDone=true},()=>{F.persistUnderlyingDone=true});return new Promise((resolve,reject)=>{F.persistRelease=()=>original.then(resolve,reject);});}
 function invalidTuple(e,job,stride){if(!F.workerArmed)return e;F.workerArmed=false;const bad={...e.data,zStart:job.zStart+1};F.workerRejected={actual:[e.data.zStart,e.data.zEnd],wrong:[bad.zStart,bad.zEnd],expected:[job.zStart,job.zEnd],originalValid:validPart92(e.data,job,stride),wrongValid:validPart92(bad,job,stride)};return {data:bad};}
 function acceptedTuple(e,job){if(F.workerRejected&&!F.workerAccepted&&job.zStart===F.workerRejected.expected[0]&&job.zEnd===F.workerRejected.expected[1])F.workerAccepted={z:[e.data.zStart,e.data.zEnd],valid:true};}
 function switchLamp(v){if(on!==v)document.querySelector('#light').click();return state();}
 function switchTV(v){if(tvOn292!==v)document.querySelector('#tv').click();return state();}
 function tune(){auto361=false;const e=document.getElementById('hour361');e.value='720';e.dispatchEvent(new Event('input',{bubbles:true}));}
 function doorToggle(){db.click();return state();}
 function packed(){let bad=0;for(const [a,x,w] of [[dirData346,0,nx313],[lampData374,lampX121,lx611],[tvData376,tvX121,lx611]])for(let i=0;i<a.length;i++){const j=4*(Math.floor(i/(w*4))*dirWidth121+x)+i%(w*4);if(a[i]!==dirPacked346[j])bad++;}return {bad,nonzeroLamp:lampData374.some((v,i)=>i%4!==3&&v>0),nonzeroTV:tvData376.some((v,i)=>i%4!==3&&v>0),bytes:dirPacked346.byteLength};}
 function points(){
  if(!window.qa78Ray)throw Error('actual BVH unavailable');
  const candidates=[{kind:'floorOpen',p:[0,.0185,-.15],n:[0,1,0]},{kind:'floorGap',p:[-1.2,.0185,-1.95],n:[0,1,0]},{kind:'wallGap',p:[2.449,1.43,1.42],n:[-1,0,0]},{kind:'wallOpen',p:[2.449,1.43,.65],n:[-1,0,0]}];
  return candidates.map(p=>{const origin=p.p.map((x,k)=>x+.008*p.n[k]),h=window.qa78Ray(origin,p.n,1.5,true),clearance=h?.t??1.5,lp=light.getWorldPosition(new T.Vector3()).toArray(),v=lp.map((x,k)=>x-origin[k]),d=Math.hypot(...v),ray=v.map(x=>x/d),hit=window.qa78Ray(origin,ray,d-.02,true);return {...p,clearance,lampBlocked:!!hit,lampHit:hit?.t??null,lampFacing:ray.reduce((a,x,k)=>a+x*p.n[k],0)};});
 }
 function capture(points,all){
  if(!r.extensions.has('EXT_color_buffer_float'))throw Error('required float receiver unavailable');const target=new T.WebGLRenderTarget(24,24,{type:T.FloatType,minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:true});target.texture.colorSpace=T.LinearSRGBColorSpace;
  const old={target:r.getRenderTarget(),view:lightView840.value,shadow:r.shadowMap.autoUpdate,bg:scene.background};
  const hidden=[],lights=[];scene.traverse(o=>{if(o.isLight&&o.shadow)lights.push([o,o.shadow.autoUpdate,o.shadow.needsUpdate]);if(o.isReflector||o===volume365||o===dust365){hidden.push([o,o.visible]);o.visible=false;}});
  const rows=[];try{scene.background=new T.Color(0);
   let first=true;for(const p of points){const cam=new T.OrthographicCamera(-.018,.018,.018,-.018,.002,.35),q=new T.Vector3(...p.p),n=new T.Vector3(...p.n);cam.position.copy(q).addScaledVector(n,Math.min(.15,p.clearance*.42));if(p.n[1])cam.up.set(0,0,-1);cam.lookAt(q);cam.updateMatrixWorld(true);
    const trace=new T.Raycaster(cam.position,n.clone().negate(),.002,.35),hits=trace.intersectObjects(scene.children,true).filter(h=>{let o=h.object;while(o){if(!o.visible)return false;o=o.parent;}const m=Array.isArray(h.object.material)?h.object.material[h.face?.materialIndex??0]:h.object.material;return h.object.isMesh&&m?.visible!==false;});const mr=hits[0],mat=mr&&(Array.isArray(mr.object.material)?mr.object.material[mr.face.materialIndex]:mr.object.material);
    const row={...p,receiver:{name:mr?.object.name||'',distance:mr?.distance??null,diagnostic:!!mat&&lightAuditMaterials840.has(mat),gi:!!mat&&interior281.has(mat),shaderKey:mat?.customProgramCacheKey()}};
    for(const mode of all?[5,1,2,0]:[1,2,0]){lightView840.value=mode;r.setRenderTarget(target);r.shadowMap.autoUpdate=first;r.shadowMap.needsUpdate=first;for(const [l] of lights){l.shadow.autoUpdate=first;if(l.castShadow)l.shadow.needsUpdate=first;}r.clear();r.render(scene,cam);const a=new Float32Array(24*24*4);r.readRenderTargetPixels(target,0,0,24,24,a);let sum=0;for(let y=6;y<18;y++)for(let x=6;x<18;x++){const i=4*(x+y*24),v=.2126*a[i]+.7152*a[i+1]+.0722*a[i+2];if(!Number.isFinite(v))throw Error('nonfinite actual receiver');sum+=v;}row[['normal','direct','indirect','specular','emissive','albedo'][mode]]=sum/144;first=false;}
    rows.push(row);}
   return rows;
  }finally{for(const [o,v] of hidden)o.visible=v;lightView840.value=old.view;scene.background=old.bg;r.setRenderTarget(old.target);r.shadowMap.autoUpdate=old.shadow;r.shadowMap.needsUpdate=true;for(const [l,a,p] of lights){l.shadow.autoUpdate=a;l.shadow.needsUpdate=l.castShadow||p;}target.dispose();}
 }
 window.qa78={state,optionalRead,optionalPersist,invalidTuple,acceptedTuple,expected,switchLamp,switchTV,tune,doorToggle,packed,points,capture};
}
let s=raw.toString('utf8');function inject(a,b){if(s.split(a).length!==2)throw Error('missing unique QA anchor '+a);s=s.replace(a,b);}
inject('const bvh320=await workerBVH850(validTris850);','const bvh320=await workerBVH850(validTris850);window.qa78Ray=ray320;');
inject('start277().catch(e=>','('+install.toString()+')();\nstart277().catch(e=>');
inject('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* Actual shaders linked on diagnostic render, no initial full-window startup cost. */');
inject('for(let i=0;i<3;i++){if(i===0)r.shadowMap.needsUpdate=true;r.render(scene,camera);await new Promise(resolve=>requestAnimationFrame(resolve));}','/* No full-window startup draws for this transport-only QA. */');
inject('reflections350(t);render368();','reflections350(t);if(!window.qa78Manual)render368();');
inject('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qa78Manual)weatherClock363+=Math.min(dt,.1)*wind363;');
inject("await optional92(giRead883(completeGIKey91,signature),'complete')","await optional92(window.qa78.optionalRead(giRead883(completeGIKey91,signature)),'complete')");
inject("await optional92(giWrite883(completeGIKey91,entry),'persist')","await optional92(window.qa78.optionalPersist(giWrite883(completeGIKey91,entry)),'persist')");
inject("if(!validPart92(e.data,job,stride))throw Error('GI worker tuple');const part886=","e=window.qa78.invalidTuple(e,job,stride);if(!validPart92(e.data,job,stride))throw Error('GI worker tuple');window.qa78.acceptedTuple(e,job);const part886=");
await fs.writeFile(path.join(root,'radiance78-gi-audit.html'),s);
const server=http.createServer(async(req,res)=>{try{const p=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));if(!p.startsWith(root+path.sep)||!['.html','.js'].includes(path.extname(p)))throw Error('path');res.writeHead(200,{'Content-Type':p.endsWith('.html')?'text/html; charset=utf-8':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(await fs.readFile(p));}catch{res.writeHead(404);res.end('not found');}});await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
const brief=a=>({status:a.status,progress:a.progress,ui:a.ui,cache:a.cache,contact:a.contact,ready:a.ready,weights:a.weights,tx:a.tx,rollback:a.rollback,cancel:a.cancel,worker:a.worker,fault:a.fault,gpu:a.gpu});
try{
 const ctx=await browser.newContext({viewport:{width:720,height:405},deviceScaleFactor:1}),page=await ctx.newPage();
 page.on('pageerror',e=>report.errors.push(String(e.message).slice(0,500)));page.on('console',m=>{if(m.type()==='error')report.errors.push(m.text().replace(/data:[^\s]+/g,'[data omitted]').slice(0,500));});
 await page.addInitScript(settings=>{localStorage.setItem('room.graphics610',JSON.stringify(settings));},settings);
 await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
 await page.goto(base+'/radiance78-gi-audit.html',{waitUntil:'domcontentloaded',timeout:120000});
 async function snapshot(){return await page.evaluate(()=>qa78.state());}
 async function wait(name,pred,arg=null,timeout=420000){const start=Date.now();let last=null;while(Date.now()-start<timeout){try{await page.waitForFunction(pred,arg,{timeout:Math.min(15000,Math.max(1,timeout-(Date.now()-start))),polling:1000});const a=await snapshot();console.log('PASS',name,JSON.stringify(brief(a)));return a;}catch(e){if(e.name!=='TimeoutError')throw e;try{last=await snapshot();console.log('WAIT',name,JSON.stringify(brief(last)));}catch(e){console.log('WAIT',name,String(e));}if(report.errors.length)throw Error('actual JS/GPU '+JSON.stringify(report.errors));}}throw Error(name+' deadline '+JSON.stringify(last&&brief(last)));}
 await wait('initial transaction',()=>window.qa78&&qa78.state().status.busy,null,120000);
 await page.evaluate(()=>qa78.tune());
 const start=await snapshot();report.phases.coldStart=start;await save();
 await page.evaluate(()=>qa78.switchLamp(false));const offBusy=await wait('cold source off',()=>{const a=qa78.state();return a.weights.lamp===0&&a.weights.light===0&&a.weights.lampGI===0;},null,60000);
 await page.evaluate(()=>qa78.switchLamp(true));const onBusy=await wait('cold source on',()=>{const a=qa78.state();return a.weights.lamp===1&&a.weights.lampGI===1&&a.weights.light>9.6;},null,60000);
 report.phases.coldToggles={off:offBusy,on:onBusy};await save();
 const cold=await wait('fresh actual GI ready',()=>{const a=qa78.state();return a.status.valid&&!a.status.busy&&a.status.stage==='ready'&&a.contact.valid&&a.contact.strength>0&&a.ready.every(v=>v>=.999)&&window.qa78Ray;},null,600000);
 report.phases.cold=cold;report.packed=await page.evaluate(()=>qa78.packed());await page.evaluate(()=>window.qa78Fault.readRelease?.());report.phases.lateRead=await snapshot();report.points=await page.evaluate(()=>qa78.points());await save();
 report.checks.fresh=!cold.seed?.hit&&cold.cache.runs===start.cache.runs&&cold.build.stage===78&&cold.build.version==='9.3-radiance'&&cold.audit.ok&&report.packed.bad===0&&report.packed.nonzeroLamp&&report.packed.nonzeroTV;
 report.checks.optionalTimeout=cold.status.io.timeouts>=1&&cold.fault.readEntered&&cold.fault.readUnderlyingDone&&report.phases.lateRead.status.valid;
 report.checks.invalidWorker=cold.fault.workerRejected?.originalValid===true&&cold.fault.workerRejected?.wrongValid===false&&cold.fault.workerAccepted?.valid===true&&cold.worker?.active===true;
 report.checks.coldSwitch=offBusy.status.busy&&onBusy.status.busy&&offBusy.cache.runs===start.cache.runs&&onBusy.cache.runs===start.cache.runs&&offBusy.keys.geometry===start.keys.geometry&&onBusy.keys.geometry===start.keys.geometry;
 console.log('COLD',JSON.stringify({checks:report.checks,points:report.points,packed:report.packed,worker:cold.worker,io:cold.status.io}));await save();
 // Actual UI source changes on the committed field, real direct/indirect floor & gap render.
 async function source(name,l,t,all){const a=await page.evaluate(([l,t])=>{qa78.switchLamp(l);qa78.switchTV(t);return qa78.state();},[l,t]);const b=await wait(name,([l,t])=>{const a=qa78.state();return a.weights.lamp===(l?1:0)&&a.weights.tv===(t?1:0)&&a.weights.lampGI===(l?1:0)&&a.status.valid&&!a.status.busy&&a.ready.every(v=>v>=.999);},[l,t],60000);const rows=await page.evaluate(([p,all])=>qa78.capture(p,all),[report.points,all]);report.phases[name]={action:a,settled:b,rows};await save();console.log('RECEIVERS',name,JSON.stringify(rows));}
 await source('dayOff',false,false,true);await source('dayLamp',true,false,true);await source('dayOffAgain',false,false,false);
 const R=report.phases;report.delta=R.dayLamp.rows.map((r,i)=>({kind:r.kind,direct:r.direct-R.dayOff.rows[i].direct,indirect:r.indirect-R.dayOff.rows[i].indirect,normal:r.normal-R.dayOff.rows[i].normal,restored:R.dayOffAgain.rows[i].indirect-R.dayOff.rows[i].indirect}));
 report.checks.receivers=report.delta.some((r,i)=>report.points[i].kind==='floorOpen'&&!report.points[i].lampBlocked&&r.direct>.003&&r.normal>.003)&&report.delta.every((r,i)=>!report.points[i].lampBlocked||Math.abs(r.direct)<.003)&&report.delta.every(r=>Math.abs(r.restored)<.004)&&R.dayLamp.rows.every(r=>r.receiver.diagnostic&&r.receiver.gi);
 report.checks.sourceNoRebake=[R.dayOff,R.dayLamp,R.dayOffAgain].every(x=>x.settled.cache.runs===cold.cache.runs&&x.settled.status.valid&&x.settled.contact.valid&&x.settled.ready.every(v=>v>=.999));
 // Rapid actual UI moves, same cached transport and correct independently weighted source state.
 const rapid=await page.evaluate(async()=>{const rows=[],g=qa78.state().keys.geometry;for(const [l,t] of [[true,true],[false,true],[true,false],[false,false],[true,true]]){qa78.switchLamp(l);qa78.switchTV(t);await new Promise(r=>setTimeout(r,45));const a=qa78.state();rows.push({l,t,weights:a.weights,geom:a.keys.geometry,runs:a.cache.runs,valid:a.status.valid});}return rows;});
 report.phases.rapid=rapid;await page.evaluate(()=>{qa78.switchLamp(false);qa78.switchTV(false);});const rapidEnd=await wait('rapid sources settle off',()=>{const a=qa78.state();return a.weights.light===0&&a.weights.lampGI===0&&a.weights.tvGI===0&&a.status.valid&&!a.status.busy;},null,60000);report.phases.rapidEnd=rapidEnd;
 report.checks.rapid=rapid.every(x=>x.geom===cold.keys.geometry&&x.runs===cold.cache.runs&&x.valid&&Math.abs(x.weights.lampGI-x.weights.lamp)<1e-8)&&rapidEnd.cache.runs===cold.cache.runs;await save();
 // Trigger actual door interaction and allow the new geometry to reach its normal complete write.
 const before=await snapshot();report.phases.preMotion=before;await page.evaluate(()=>{window.qa78Fault.persistArmed=true;qa78.doorToggle();});
 const dirty=await wait('actual door dirties prior transport',g=>{const a=qa78.state();return a.keys.geometry!==g&&!a.status.valid&&a.contact.retained;},before.keys.geometry,30000);report.phases.dirty=dirty;await save();
 report.checks.dirtyUI=dirty.status.stage!=='ready'&&dirty.contact.strength>0;
 await wait('late persistence real publication',()=>window.qa78Fault.persistEntered,null,600000);const gate=await page.evaluate(()=>({expected:qa78Fault.expected,published:qa78Fault.published}));report.phases.lateGate=gate;await save();
 report.checks.lateBackups=gate.expected.remembered.contact&&gate.expected.remembered.visibility&&gate.published.keys.contact!==gate.expected.keys.contact&&gate.published.keys.vis!==gate.expected.keys.vis&&gate.published.status.status.stage==='finishing92';
 console.log('LATE GATE',JSON.stringify({expected:gate.expected,published:{hashes:gate.published.hashes,keys:gate.published.keys,status:gate.published.status.status}}));
 // Return door through its real button while optional storage wait is held; allow production 12s foreground timeout.
 await page.evaluate(()=>qa78.doorToggle());
 const canceled=await wait('late stale rollback',n=>{const a=qa78.state();return a.rollback>n&&!a.status.busy;},before.rollback,120000);report.phases.canceled=canceled;await save();
 const restored=await wait('exact original scene reused',g=>{const a=qa78.state();return a.keys.geometry===g&&a.status.valid&&!a.status.busy&&a.contact.valid&&a.ready.every(v=>v>=.999);},before.keys.geometry,180000);
 report.phases.restored=restored;
 const exp=gate.expected,hashMatch=Object.keys(exp.hashes).every(k=>exp.hashes[k]===restored.hashes[k]),keyMatch=Object.keys(exp.keys).every(k=>exp.keys[k]===restored.keys[k]);
 report.checks.rollback=hashMatch&&keyMatch&&restored.contact.retained&&restored.contact.strength>0&&restored.status.io.timeouts>cold.status.io.timeouts&&restored.status.io.last==='persist'&&restored.tx.bytes===0;
 report.checks.reused=restored.status.stage==='reused92'||restored.status.stage==='ready';
 await page.evaluate(()=>window.qa78Fault.persistRelease?.());await page.waitForTimeout(2000);const late=await snapshot();report.phases.afterLatePersist=late;report.checks.lateNoPublish=Object.keys(exp.hashes).every(k=>exp.hashes[k]===late.hashes[k])&&Object.keys(exp.keys).every(k=>exp.keys[k]===late.keys[k])&&late.status.valid&&!late.status.busy&&late.cache.runs===restored.cache.runs;
 report.checks.gpu=late.gpu.shaderErrors===0&&!late.gpu.contextLost&&!report.errors.length;report.ok=Object.values(report.checks).every(Boolean);
 console.log('FINAL',JSON.stringify({checks:report.checks,delta:report.delta,hashMatch,keyMatch,restored:brief(restored),late:brief(late),errors:report.errors}));await save();if(!report.ok)process.exitCode=1;await ctx.close();
}catch(e){report.failure=String(e.stack||e);console.error(report.failure);process.exitCode=1;await save();}finally{await browser.close();await new Promise(r=>server.close(r));}
