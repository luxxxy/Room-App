import {indexedTransport93} from './ddgi93/indexed_transport93.mjs';
import fs from 'node:fs/promises';import path from 'node:path';import http from 'node:http';import {createHash} from 'node:crypto';import {createRequire} from 'node:module';
const qa=path.resolve('.room91qa'),root=path.join(qa,'candidate'),require=createRequire(path.join(qa,'package.json')),{chromium}=require('playwright');
const sha=x=>createHash('sha256').update(x).digest('hex'),raw=await fs.readFile(path.join(root,'room.html'));
if(sha(raw)!=='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220')throw Error('wrong exact source');
const settings={scale:50,sun:512,lamp:256,tvShadow:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,giAtlas:50,lampAtlas:50,giGrid:50,giSamples:1,giBounces:2,giAlbedoSize:32,geometryDetail:1,textureDetail:1,horizonAO:true,horizonSteps:2,giIdle:false,fpsLimit:30,adaptive:false};
const report={sha:sha(raw),scope:'Actual exact stage78 packed vs shared indexed BLAS/TLAS; active triangles and materials from real accepted world collection. Real door movement matrix refit, actual texture reflectance. Numeric only.',settings,errors:[],phases:{},checks:{}};
const save=()=>fs.writeFile(path.join(qa,'ddgi93-indexed-ray.json'),JSON.stringify(report,null,2));
function install(){
 window.qa78Manual=true;
 const fault={readArmed:false,readEntered:false,readUnderlyingDone:false,readRelease:null,workerArmed:false,workerRejected:null,workerAccepted:null,persistArmed:false,persistEntered:false,persistRelease:null,persistUnderlyingDone:false};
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
inject('start277().catch(e=>',indexedTransport93.toString()+'\n('+install.toString()+')();\nstart277().catch(e=>');
inject('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* Actual shaders linked on diagnostic render, no initial full-window startup cost. */');
inject('for(let i=0;i<3;i++){if(i===0)r.shadowMap.needsUpdate=true;r.render(scene,camera);await new Promise(resolve=>requestAnimationFrame(resolve));}','/* No full-window startup draws for this transport-only QA. */');
inject('reflections350(t);render368();','reflections350(t);if(!window.qa78Manual)render368();');
inject('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qa78Manual)weatherClock363+=Math.min(dt,.1)*wind363;');
inject("await optional92(giRead883(completeGIKey91,signature),'complete')","await optional92(window.qa78.optionalRead(giRead883(completeGIKey91,signature)),'complete')");
inject("await optional92(giWrite883(completeGIKey91,entry),'persist')","await optional92(window.qa78.optionalPersist(giWrite883(completeGIKey91,entry)),'persist')");
inject("if(!validPart92(e.data,job,stride))throw Error('GI worker tuple');const part886=","e=window.qa78.invalidTuple(e,job,stride);if(!validPart92(e.data,job,stride))throw Error('GI worker tuple');window.qa78.acceptedTuple(e,job);const part886=");
const collector93=`
const idxInput93={geometries:new Map(),objects:[],materials:[],matMap:new Map(),roots:new Set(contactObjects114())};
function registerIndexed93(o,g,instance,worldMatrix,n){
 if(n%3)throw Error('indexed non-triangle index count');
 if(!idxInput93.geometries.has(g.id)){
  const a=g.attributes.position,u=g.attributes.uv;
  const p=(!a.isInterleavedBufferAttribute&&!a.normalized&&a.itemSize===3)?a.array.slice():Float64Array.from({length:a.count*3},(_,i)=>[a.getX(Math.floor(i/3)),a.getY(Math.floor(i/3)),a.getZ(Math.floor(i/3))][i%3]);
  const uv=u?(!u.isInterleavedBufferAttribute&&!u.normalized&&u.itemSize===2?u.array.slice():Float64Array.from({length:u.count*2},(_,i)=>i%2?u.getY(Math.floor(i/2)):u.getX(Math.floor(i/2)))):null;
  idxInput93.geometries.set(g.id,{id:g.id,p,index:g.index?g.index.array.slice():null,uv});
 }
 let movable=false;for(let p=o;p;p=p.parent)if(idxInput93.roots.has(p)){movable=true;break;}
 const rec={id:o.id+':'+instance,gid:g.id,matrix:worldMatrix.elements.slice(),inv:worldMatrix.clone().invert().elements.slice(),active:new Int32Array(n/3).fill(-1),movable};
 idxInput93.objects.push(rec);return rec;
}
function indexMaterial93(span){
 let by=idxInput93.matMap.get(span.mat);if(!by){by=new Map();idxInput93.matMap.set(span.mat,by);}
 const key=span.data&&span.tex?span.tex:null;if(by.has(key))return by.get(key);
 const tex=key?{matrix:Array.from(key.matrix.elements),wrapS:key.wrapS,wrapT:key.wrapT,flipY:key.flipY,colorSpace:key.colorSpace}:null;
 const i=idxInput93.materials.length;idxInput93.materials.push({mat:span.mat,base:span.base,tex,data:key?span.data:null});by.set(key,i);return i;
}
`;
inject('const collectStart117=performance.now();window.roomGIGeometry91=collectGI91(scene);',collector93+'\nconst collectStart117=performance.now();window.roomGIGeometry91=collectGI91(scene);');
inject('audit.instances++;\n   const pts=[];','audit.instances++;const indexRec93=registerIndexed93(o,g,instance,worldMatrix,n);\n   const pts=[];');
inject('tris320.push({p,e:[ex,ey,ez],f:[fx,fy,fz],','if(i%3)throw Error("indexed triangle span offset");const im93=indexMaterial93(span);if(indexRec93.active[i/3]!==-1&&indexRec93.active[i/3]!==im93)throw Error("indexed overlapping material spans");indexRec93.active[i/3]=im93;tris320.push({p,e:[ex,ey,ez],f:[fx,fy,fz],');
const reflectionStart=s.indexOf(' function wrap(v,mode){',s.indexOf('async function daylightWorker850')),reflectionEnd=s.indexOf(' for(let z=zStart;z<zEnd;z++)',reflectionStart);if(reflectionStart<0||reflectionEnd<0)throw Error('reflect source');const reflectCode=s.slice(reflectionStart,reflectionEnd);
const auditCode=`
async function indexedAudit93(packed91){
 ${reflectCode}
 const exact=makePackedRay91(packed91,reflect345),bytes=p=>p.bounds.byteLength+p.links.byteLength+p.geom.byteLength+p.uvs.byteLength+p.refs.byteLength;
 let state=window.qa93Indexed,updated=0,updateMs=0;
 const actualObjects=idxInput93.objects.filter(o=>o.active.some(v=>v>=0));
 const digest=async a=>a?Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',a)),x=>x.toString(16).padStart(2,'0')).join(''):null;
 const gs=[],ms=[],seen=new Map();for(const g of idxInput93.geometries.values())gs.push([g.id,await digest(g.p),await digest(g.index),await digest(g.uv)]);for(const m of idxInput93.materials){let h=null;if(m.data){if(!seen.has(m.data))seen.set(m.data,await digest(m.data));h=seen.get(m.data);}ms.push([m.mat,m.base,m.tex,h]);}const localSignature=JSON.stringify([gs,ms]);
 if(!state){
  const service=indexedTransport93({geometries:Array.from(idxInput93.geometries.values()),objects:actualObjects,materials:idxInput93.materials},reflect345);
  state=window.qa93Indexed={service,records:actualObjects,materials:idxInput93.materials,localSignature,worldBytes:bytes(packed91),triangles:packed91.triangles,results:[]};
 }else{
  const prev=new Map(state.records.map(o=>[o.id,o])),changes=[];
  if(localSignature!==state.localSignature||actualObjects.length!==state.records.length||idxInput93.materials.length!==state.materials.length)throw Error('indexed changed active layout');
  for(const o of actualObjects){const old=prev.get(o.id);if(!old||old.gid!==o.gid||old.active.length!==o.active.length||old.active.some((v,i)=>v!==o.active[i]))throw Error('indexed changed active triangles');if(old.matrix.some((v,i)=>v!==o.matrix[i]))changes.push(o);}
  const started=performance.now();if(!state.service.update(state.service.revision+1,changes))throw Error('indexed refused actual rigid matrix update '+changes.map(o=>o.id).join(','));updateMs=performance.now()-started;updated=changes.length;
 }
 let seed=84758;const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296),rays=[];
 const b=new T.Box3().setFromObject(door),center=b.getCenter(new T.Vector3()).toArray();
 for(let i=0;i<3200;i++){const p=[-2.45+4.9*rnd(),.06+2.55*rnd(),-2.98+5.9*rnd()];let v;if(i<1600){const target=center.map((a,k)=>a+(rnd()-.5)*(k===1?2.0:1.1));v=target.map((a,k)=>a-p[k]);}else v=[rnd()-.5,rnd()-.5,rnd()-.5];const l=Math.hypot(...v);if(l<1e-8)continue;rays.push([p,v.map(a=>a/l),.5+7.5*rnd()]);}
 let ref=[],got=[],t0=performance.now();for(const [p,d,max] of rays)ref.push([exact(p,d,max,true),!!exact(p,d,max,false)]);const fullMs=performance.now()-t0;t0=performance.now();for(const [p,d,max] of rays)got.push([state.service.ray(p,d,max,true),!!state.service.ray(p,d,max,false)]);const indexedMs=performance.now()-t0;
 let hits=0,hitMismatch=0,visMismatch=0,normalMismatch=0,materialMismatch=0,maxT=0,maxMat=0;const bad=[];
 for(let i=0;i<rays.length;i++){const [a,av]=ref[i],[c,cv]=got[i];if(av!==cv)visMismatch++;if(!!a!==!!c){hitMismatch++;if(bad.length<8)bad.push([i,'hit',a?.t,c?.t]);continue;}if(!a)continue;hits++;const dt=Math.abs(a.t-c.t);maxT=Math.max(maxT,dt);if(dt>2e-6){hitMismatch++;if(bad.length<8)bad.push([i,'t',a.t,c.t]);continue;}const dot=a.n.reduce((v,k,j)=>v+k*c.n[j],0);if(dot<.99999){normalMismatch++;if(bad.length<8)bad.push([i,'normal',a.n,c.n]);}const dm=Math.max(...a.mat.map((v,k)=>Math.abs(v-c.mat[k])));maxMat=Math.max(maxMat,dm);if(dm>2e-5){materialMismatch++;if(bad.length<8)bad.push([i,'mat',a.mat,c.mat]);}}
 state.results.push({rays:rays.length,hits,hitMismatch,visMismatch,normalMismatch,materialMismatch,maxT,maxMat,fullMs,indexedMs,updated,updateMs,doorBounds:[b.min.toArray(),b.max.toArray()],bad});
}
`;
inject('async function daylightWorker850(){',auditCode+'\nasync function daylightWorker850(){');
inject('const packed91=await getTransportPacket91();\n const source=`let scene;self.onmessage=e=>{try{if(e.data.init)','const packed91=await getTransportPacket91();await indexedAudit93(packed91);\n const source=`let scene;self.onmessage=e=>{try{if(e.data.init)');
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
 const cold=await wait('actual initial exact GI',()=>{const a=qa78.state();return a.status.valid&&!a.status.busy&&a.ready.every(v=>v>=.999)&&a.contact.valid;},null,600000);
 report.phases.closed=cold;await save();
 await page.evaluate(()=>qa78.doorToggle());
 await wait('real opened door dirty',g=>{const a=qa78.state();return a.keys.geometry!==g&&!a.status.valid;},cold.keys.geometry,30000);
 const opened=await wait('actual opened door exact GI',g=>{const a=qa78.state();return a.keys.geometry!==g&&a.status.valid&&!a.status.busy&&a.ready.every(v=>v>=.999)&&a.contact.valid;},cold.keys.geometry,600000);
 report.phases.opened=opened;report.indexed=await page.evaluate(()=>{const q=window.qa93Indexed;return {worldBytes:q.worldBytes,triangles:q.triangles,metrics:q.service.metrics,results:q.results};});
 const p=report.indexed;report.checks.real=p.results.length===2&&p.results[1].updated>0&&p.results.every(x=>x.rays>=3000&&x.hits>1000);
 report.checks.rays=p.results.every(x=>x.hitMismatch===0&&x.visMismatch===0&&x.normalMismatch===0&&x.materialMismatch===0);
 report.checks.gpu=opened.gpu.shaderErrors===0&&!opened.gpu.contextLost&&!report.errors.length;report.ok=Object.values(report.checks).every(Boolean);
 console.log('INDEXED93',JSON.stringify({indexed:p,checks:report.checks}));await save();if(!report.ok)process.exitCode=1;await ctx.close();
}catch(e){report.failure=String(e.stack||e);console.error(report.failure);process.exitCode=1;await save();}finally{await browser.close();await new Promise(r=>server.close(r));}
