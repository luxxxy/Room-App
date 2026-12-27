import {persistentWorkerSource93} from './ddgi93/persistent_worker_factory93.mjs';import {makeDependency93} from './ddgi93/transport_dependencies93.mjs';
import {indexedTransportPersistent93} from './ddgi93/indexed_transport_persistent93.mjs';import {makeTieRefitter93} from './ddgi93/tie_refit93.mjs';import {indexedIdentity93,indexedMatrixDelta93,indexedMatrices93} from './ddgi93/indexed_identity93.mjs';
import fs from 'node:fs/promises';import path from 'node:path';import http from 'node:http';import {createHash} from 'node:crypto';import {createRequire} from 'node:module';
const qa=path.resolve('.room91qa'),root=path.join(qa,'candidate'),require=createRequire(path.join(qa,'package.json')),{chromium}=require('playwright');
const sha=x=>createHash('sha256').update(x).digest('hex'),raw=await fs.readFile(path.join(root,'combined-qa.html'));
if(sha(raw)!=='aee2cce2b08fd927b98bb5c9aafee2867e10349fb67e75d601021699201598c8')throw Error('wrong exact source');
const settings={scale:50,sun:512,lamp:256,tvShadow:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,giAtlas:50,lampAtlas:50,giGrid:100,giSamples:1,giBounces:2,giAlbedoSize:32,geometryDetail:1,textureDetail:1,horizonAO:true,horizonSteps:2,giIdle:false,fpsLimit:30,adaptive:false};
const report={sha:sha(raw),scope:'Actual semantic combined source; continuously update persistent indexed geometry, legacy tie BVH bounds, and exact occupancy while doors/wardrobe/rack actually move; compare final actual full world BVH bounds and occupancy. Numeric only.',settings,errors:[],phases:{},checks:{}};
const save=()=>fs.writeFile(path.join(qa,'ddgi93-persistent-worker.json'),JSON.stringify(report,null,2));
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
 function aim93(p,t,ui=true){camera.position.copy(p);player132.x=p.x;player132.z=p.z;player132.feetY=0;player132.height=p.y>1.3?PLAYER132.stand:PLAYER132.crouch;player132.stance=p.y>1.3?'stand':'crouch';player132.grounded=true;camera.lookAt(t);yaw=camera.rotation.y;pitch=camera.rotation.x;camera.updateMatrixWorld(true);if(ui){elapsed341=1;updateAction341(0);}}
 function ward93(){refreshPlayerCollision132();const f=furniture34[10],pts=[];f.g.traverse(o=>{if(o.isMesh){const b=new T.Box3().setFromObject(o);if(!b.isEmpty())pts.push(b.getCenter(new T.Vector3()));}});for(const t of pts)for(const y of [1.55,.93])for(const d of [.65,.95,1.25,1.55])for(let i=0;i<12;i++){const a=i*Math.PI/6,p=new T.Vector3(t.x+Math.cos(a)*d,y,t.z+Math.sin(a)*d);if(!playerWorld132.free(p.x,p.z,0,p.y>1.3?PLAYER132.stand:PLAYER132.crouch)||p.distanceTo(t)>2.2)continue;aim93(p,t,false);if(select341()?.key==='front-10'){aim93(p,t);perform341('front-10');return true;}}return false;}
 function rack93(){devices342.find(d=>d.roots.includes(rackWings299[0].wing)).get().run();return true;}
 window.qa93={startService:()=>window.qaServiceAPI93.start(),full:label=>window.qaServiceAPI93.full(label),stop:()=>window.qaServiceAPI93.stop(),historyService:()=>window.qaServiceAPI93.stats(),begin:()=>{cache358=null;window.qaPersistentRun93=true;},ward:ward93,rack:rack93,history:()=>window.qaOccHistory93??[],startMotion:()=>{window.qaPersistentRun93=true;},tieHistory:()=>window.qaTieHistory93??[],motion:()=>window.qaPersistentMotionStats93??null};window.qa78={state,optionalRead,optionalPersist,invalidTuple,acceptedTuple,expected,switchLamp,switchTV,tune,doorToggle,packed,points,capture};
}
let s=raw.toString('utf8');function inject(a,b){if(s.split(a).length!==2)throw Error('missing unique QA anchor '+a);s=s.replace(a,b);}
inject('const bvh320=await workerBVH850(validTris850);','const bvh320=await workerBVH850(validTris850);window.qa78Ray=ray320;');
inject('start277().catch(e=>',makeDependency93.toString()+'\n'+persistentWorkerSource93.toString()+'\n'+makeTieRefitter93.toString()+'\n'+indexedTransportPersistent93.toString()+'\n'+indexedIdentity93.toString()+'\n'+indexedMatrixDelta93.toString()+'\n'+indexedMatrices93.toString()+'\n('+install.toString()+')();\nstart277().catch(e=>');
inject('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* Actual shaders linked on diagnostic render, no initial full-window startup cost. */');
inject('for(let i=0;i<3;i++){if(i===0)r.shadowMap.needsUpdate=true;r.render(scene,camera);await new Promise(resolve=>requestAnimationFrame(resolve));}','/* No full-window startup draws for this transport-only QA. */');
inject('reflections350(t);render368();','reflections350(t);if(!window.qa78Manual)render368();');
inject('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qa78Manual)weatherClock363+=Math.min(dt,.1)*wind363;');
inject("await optional92(giRead883(completeGIKey91,signature),'complete')","await optional92(window.qa78.optionalRead(giRead883(completeGIKey91,signature)),'complete')");
inject("await optional92(giWrite883(completeGIKey91,entry),'persist')","await optional92(window.qa78.optionalPersist(giWrite883(completeGIKey91,entry)),'persist')");
inject("if(!validPart92(e.data,job,stride))throw Error('GI worker tuple');const part886=","e=window.qa78.invalidTuple(e,job,stride);if(!validPart92(e.data,job,stride))throw Error('GI worker tuple');window.qa78.acceptedTuple(e,job);const part886=");
const collector93=`
const idxInput93={geometries:new Map(),objects:[],materials:[],matMap:new Map(),roots:new Set(contactObjects114())};
function registerIndexed93(o,g,instance,worldMatrix,n,family,solidId,wardId){
 if(n%3)throw Error('indexed non-triangle index count');
 if(!idxInput93.geometries.has(g.id)){
  const a=g.attributes.position,u=g.attributes.uv;
  const p=(!a.isInterleavedBufferAttribute&&!a.normalized&&a.itemSize===3)?a.array.slice():Float64Array.from({length:a.count*3},(_,i)=>[a.getX(Math.floor(i/3)),a.getY(Math.floor(i/3)),a.getZ(Math.floor(i/3))][i%3]);
  const uv=u?(!u.isInterleavedBufferAttribute&&!u.normalized&&u.itemSize===2?u.array.slice():Float64Array.from({length:u.count*2},(_,i)=>i%2?u.getY(Math.floor(i/2)):u.getX(Math.floor(i/2)))):null;
  idxInput93.geometries.set(g.id,{id:g.id,p,index:g.index?g.index.array.slice():null,uv});
 }
 let movable=false;for(let p=o;p;p=p.parent)if(idxInput93.roots.has(p)){movable=true;break;}
 const rec={id:o.id+':'+instance,gid:g.id,matrix:worldMatrix.elements.slice(),inv:worldMatrix.clone().invert().elements.slice(),active:new Int32Array(n/3).fill(-1),tieCode:new Int32Array(n/3).fill(-1),ordinal:idxInput93.objects.length,objectRef:o,instance,movable,family,solidId,wardId};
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
inject('audit.instances++;\n   const pts=[];','audit.instances++;const indexRec93=registerIndexed93(o,g,instance,worldMatrix,n,family151,solidID151,ward129?o.id:null);\n   const pts=[];');
inject('tris320.push({p,e:[ex,ey,ez],f:[fx,fy,fz],','if(i%3)throw Error("indexed triangle span offset");const im93=indexMaterial93(span);if(indexRec93.active[i/3]!==-1&&indexRec93.active[i/3]!==im93)throw Error("indexed overlapping material spans");indexRec93.active[i/3]=im93;tris320.push({idxOwner93:indexRec93.ordinal,idxTri93:i/3,p,e:[ex,ey,ez],f:[fx,fy,fz],');
inject('const progress=new Array(count).fill(0), stride=gx317*gy317*3;','(window.qaServiceCapture93??={}).daySource=source;window.qaServiceCapture93.day={...payload,bvh320:null,regions:null};const progress=new Array(count).fill(0), stride=gx317*gy317*3;');
inject('worker.postMessage({bvh320:packed91,gfx610:{giBounces:gfx610.giBounces,giAdaptiveSampling:gfx610.giAdaptiveSampling},surfaces317,probeMask129:lampMask129,lx611,ly611,lz611,lampSamples611,giTexSize611,focus115:region114?(region114.lo[2]+region114.hi[2])*.5:camera.position.z});','const p93={bvh320:packed91,gfx610:{giBounces:gfx610.giBounces,giAdaptiveSampling:gfx610.giAdaptiveSampling},surfaces317,probeMask129:lampMask129,lx611,ly611,lz611,lampSamples611,giTexSize611,focus115:region114?(region114.lo[2]+region114.hi[2])*.5:camera.position.z};(window.qaServiceCapture93??={}).artSource=source;window.qaServiceCapture93.art={...p93,bvh320:null};worker.postMessage(p93);');
inject('if(![result.lampNext374,result.tvNext376].every','window.qaServiceCapture93.rawArt={lamp:result.lampNext374.slice(),tv:result.tvNext376.slice(),valid:result.lampValid375.slice()};if(![result.lampNext374,result.tvNext376].every');
const occupancyCode=`

function buildReferenceTie93(){
 const queue=[bvh320],parents=[-1],sides=[0],boundArray=[];let triangles=0;
 for(let i=0;i<queue.length;i++){const node=queue[i];boundArray.push(...node.mn,...node.mx);if(node.a){if(node.a.length>8)throw Error('reference tie leaf count');for(let j=0;j<node.a.length;j++){const t=node.a[j],o=idxInput93.objects[t.idxOwner93],k=t.idxTri93;if(!o||!Number.isInteger(k)||o.active[k]<0||o.tieCode[k]!==-1)throw Error('reference accepted tie membership');o.tieCode[k]=i*16+j;triangles++;}}else{if(node.left){parents.push(i);sides.push(0);queue.push(node.left);}if(node.right){parents.push(i);sides.push(1);queue.push(node.right);}}}
 return {bounds:Float64Array.from(boundArray),parent:Int32Array.from(parents),side:Uint8Array.from(sides),baselineCost:topologyCache117?.baselineCost??null,triangles};
}

let worker93=null,serial93=0,sent93=null,serviceRev93=null,serviceBusy93=false,serviceRunning93=false,serviceStats93={updates:0,commands:0,samples:[],failures:[],actualChanges:0},lastSample93=null;
function workerRequest93(q){return new Promise((resolve,reject)=>{const id=++serial93;const timer=setTimeout(()=>reject(Error("persistent worker deadline "+q.type)),120000);const handler=e=>{if(e.data.id!==id)return;clearTimeout(timer);worker93.removeEventListener('message',handler);if(e.data.type==='error')reject(Error(e.data.error));else resolve(e.data);};worker93.addEventListener('message',handler);worker93.postMessage({...q,id});});}
async function serviceStart93(){
 const c=window.qaServiceCapture93;if(!c?.daySource||!c?.artSource||!window.qaServiceInput93)throw Error('missing actual capture');
 const blob=URL.createObjectURL(new Blob([persistentWorkerSource93(c.daySource,c.artSource)],{type:'text/javascript'}));worker93=new Worker(blob);URL.revokeObjectURL(blob);
 worker93.addEventListener('error',e=>serviceStats93.failures.push(String(e.message)));const q=window.qaOccService93;
 const ready=await workerRequest93({type:'init',input:window.qaServiceInput93,day:c.day,art:c.art,blockers:blockers313,expected:['bed','sofa','displayCabinet','wardrobe','wardrobe','dresser']});
 if(ready.type!=='ready')throw Error('worker initialization');serviceRev93=ready.revision;sent93=indexedMatrices93(q.motionRecords);serviceStats93.ready=ready;
 return ready;
}
async function syncService93(){
 const q=window.qaOccService93,delta=indexedMatrixDelta93(sent93,q.motionRecords);if(!delta)throw Error('persistent delta unsupported');
 if(!delta.length)return false;
 const snapshot=indexedMatrices93(q.motionRecords),started=performance.now(),reply=await workerRequest93({type:'update',revision:serviceRev93+1,entries:delta});
 if(reply.type!=='updated')throw Error('persistent rebuild required');serviceRev93=reply.revision;sent93=snapshot;serviceStats93.updates++;serviceStats93.commands++;serviceStats93.updateMs=(serviceStats93.updateMs??0)+(performance.now()-started);return true;
}
async function motionService93(){
 if(!worker93||!serviceRunning93||serviceBusy93)return;serviceBusy93=true;
 try{if(!await syncService93())return;const c=window.qaServiceCapture93.day;const x=Math.max(0,Math.floor(c.gx317*.35)),z=Math.max(0,Math.floor(c.gz317*.7)),indices=[];for(let dz=0;dz<2;dz++)for(let dx=0;dx<2;dx++)for(let y=1;y<Math.min(3,c.gy317);y++)indices.push(x+dx+c.gx317*(y+c.gy317*(z+dz)));
 const w=await workerRequest93({type:'trace',kind:'day',revision:serviceRev93,indices});if(w.revision!==serviceRev93||w.type!=='result')throw Error('stale worker result');serviceStats93.commands++;if(lastSample93&&w.a.some((v,i)=>!Object.is(v,lastSample93[i])))serviceStats93.actualChanges++;lastSample93=w.a;serviceStats93.samples.push({revision:w.revision,workerMs:w.workerMs,valid:Array.from(w.valid),indices:w.indices});
 }catch(e){serviceStats93.failures.push(String(e));serviceRunning93=false;}finally{serviceBusy93=false;}
}
async function serviceFull93(label){
 serviceRunning93=false;while(serviceBusy93)await new Promise(r=>setTimeout(r,20));await syncService93();const c=window.qaServiceCapture93,results={label,revision:serviceRev93,fields:{},ms:{}};
 const digest=async a=>Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',a.buffer))).map(x=>x.toString(16).padStart(2,'0')).join('');
 async function cmp(a,b){if(!b||a.length!==b.length)throw Error('reference array mismatch');let count=0,max=0,rmse=0,nonzeroDelta=0;for(let i=0;i<a.length;i++){if(!Object.is(a[i],b[i])){count++;if(Math.abs(a[i])>=Math.pow(2,-25)||Math.abs(b[i])>=Math.pow(2,-25))nonzeroDelta++;}const d=Math.abs(a[i]-b[i]);max=Math.max(max,d);rmse+=d*d;}return {count,nonzeroDelta,max,rmse:Math.sqrt(rmse/a.length),a:await digest(a),b:await digest(b),length:a.length};}
 for(const kind of ['day','art']){
 const ctx=kind==='day'?c.day:c.art,dims=kind==='day'?[ctx.gx317,ctx.gy317,ctx.gz317]:[ctx.lx611,ctx.ly611,ctx.lz611],total=dims[0]*dims[1]*dims[2],stride=kind==='day'?3:4,cap=kind==='day'?128:64;
 const a=new Float32Array(total*stride),b=new Float32Array(total*stride),valid=new Uint8Array(total);let ms=0,working=0;
 for(let j=0;j<total;j+=cap){const indices=Array.from({length:Math.min(cap,total-j)},(_,i)=>j+i),w=await workerRequest93({type:'trace',kind,revision:serviceRev93,indices});if(w.revision!==serviceRev93||w.type!=='result'||w.indices.length!==indices.length)throw Error('persistent result coverage');a.set(w.a,j*stride);b.set(w.b,j*stride);valid.set(w.valid,j);ms+=w.workerMs;working++;serviceStats93.commands++;}
 const ref=kind==='day'?[cache358.rgb,cache358.mom,c.day.probeMask129]:[c.rawArt.lamp,c.rawArt.tv,c.rawArt.valid];results.fields[kind]=[await cmp(a,ref[0]),await cmp(b,ref[1]),await cmp(valid,ref[2])];results.ms[kind]={workerMs:ms,working,total};
 }
 serviceRunning93=true;return results;
}
function serviceStop93(){serviceRunning93=false;worker93?.terminate();}
function liveMotion93(){
 const q=window.qaOccService93,stats=window.qaPersistentMotionStats93??={updates:0,matrices:0,ms:0,maxMs:0,failures:[],frames:0,samples:[]};if(!q||q.rebuild||!window.qaPersistentRun93)return;
 const entries=[],nextRecords=[];
 for(const a of q.motionRecords){const o=a.objectRef;if(!a.movable){nextRecords.push(a);continue;}o.updateWorldMatrix(true,false);let w=o.matrixWorld;if(o.isInstancedMesh){const m=new T.Matrix4();o.getMatrixAt(a.instance,m);w=new T.Matrix4().multiplyMatrices(o.matrixWorld,m);}const matrix=w.elements.slice(),inv=w.clone().invert().elements.slice();const next={...a,matrix,inv};nextRecords.push(next);if(a.matrix.some((v,i)=>!Object.is(v,matrix[i])))entries.push(next);}
 if(!entries.length){void motionService93();return;}const start=performance.now();stats.frames++;
 if(!q.service.update(q.service.revision+1,entries)){q.rebuild=true;stats.failures.push({rev:q.service.revision,changed:entries.length,reason:'unsupported or original topology cost threshold'});return;}
 q.motionRecords=nextRecords;q.records=indexedMatrices93(nextRecords);const ms=performance.now()-start;stats.updates++;stats.matrices+=entries.length;stats.ms+=ms;stats.maxMs=Math.max(stats.maxMs,ms);stats.samples.push({rev:q.service.revision,changed:entries.length,ms,tie:q.service.tieRefitStats?.ratio,leaves:q.service.tieRefitStats?.changedLeaves});if(stats.samples.length>200)stats.samples.shift();void motionService93();
}
async function setupIndexedOccupancy93(){
 if(!window.qaServiceAPI93)window.qaServiceAPI93={start:serviceStart93,full:serviceFull93,stop:serviceStop93,stats:()=>serviceStats93};
 const ref=buildReferenceTie93(),objects=idxInput93.objects.filter(o=>o.active.some(v=>v>=0)),input={geometries:Array.from(idxInput93.geometries.values()),objects,materials:idxInput93.materials,tieMeta:ref};
 if(!window.qaServiceInput93){window.qaServiceInput93={...input,objects:objects.map(({objectRef,instance,...o})=>o)};}const ident=await indexedIdentity93(input,{schema:'solid151-indexed-world-tie',tags:objects.map(o=>[o.id,o.family,o.solidId,o.wardId])},yield323);if(!ident)throw Error('indexed identity unavailable');
 let old=window.qaOccService93,service,mode='build',updated=0,reason=null,start=performance.now(),tieEqual=false;
 const same=(a,b)=>a?.length===b?.length&&a.every((v,i)=>Object.is(v,b[i]));
 const topologyMatches=old&&!old.rebuild&&same(old.tie.parent,ref.parent)&&same(old.tie.side,ref.side)&&old.originalCodes.length===objects.length&&old.originalCodes.every((a,i)=>same(a,objects[i].tieCode));
 if(old&&old.identity===ident.identity&&topologyMatches){const delta=indexedMatrixDelta93(old.records,objects);if(delta&&old.service.update(old.service.revision+1,delta)){service=old.service;mode='matrix';updated=delta.length;tieEqual=same(old.tie.bounds,ref.bounds);}else reason='matrix unsupported';}else if(old)reason=old.rebuild?'motion required rebuild':!topologyMatches?'original topology rebuilt':'identity changed';
 if(!service){service=indexedTransportPersistent93(input,t=>t.mat,undefined,{tieCapBytes:16*1024*1024,tieTempBytes:8*1024*1024});if(old)mode='rebuild';tieEqual=true;}
 const tie=mode==='matrix'?old.tie:ref;
 const familyBounds=Array.from(service.families).sort((a,b)=>a[0].localeCompare(b[0])),reference=Array.from(solidBounds151,([k,v])=>[k,{lo:v.lo,hi:v.hi}]).sort((a,b)=>a[0].localeCompare(b[0]));
 window.qaOccService93={identity:ident.identity,records:indexedMatrices93(objects),motionRecords:objects,originalCodes:objects.map(o=>o.tieCode.slice()),tie,service,mode,updated,reason,tieEqual,buildOrRefitMs:performance.now()-start,boundsEqual:JSON.stringify(familyBounds)===JSON.stringify(reference),metrics:service.metrics};
 (window.qaTieHistory93??=[]).push({mode,updated,reason,tieEqual,referenceMode:window.roomBVH850?.mode,triangles:ref.triangles,nodes:ref.parent.length,refit:service.tieRefitStats??null});
 if(!window.qaPersistentRAF93){window.qaPersistentRAF93=true;const loop=()=>{try{liveMotion93();}catch(e){window.qaOccService93.rebuild=true;(window.qaPersistentMotionStats93??={failures:[]}).failures.push({reason:String(e)});}requestAnimationFrame(loop);};requestAnimationFrame(loop);}
}
function checkIndexedOccupancy93(dims,position,kind,result){
 const q=window.qaOccService93,start=performance.now(),[nx,ny,nz]=dims;let mismatch=0,valid=0,first=[];
 for(let z=0;z<nz;z++)for(let y=0;y<ny;y++)for(let x=0;x<nx;x++){const i=x+nx*(y+ny*z),p=position(x,y,z),got=q.service.validAt(p,blockers313);valid+=got;if(got!==result[i]){mismatch++;if(first.length<10)first.push({i,expected:result[i],actual:got});}}
 (window.qaOccHistory93??=[]).push({kind,dims,valid,mismatch,first,mode:q.mode,updated:q.updated,reason:q.reason,boundsEqual:q.boundsEqual,tieEqual:q.tieEqual,ms:performance.now()-start,buildOrRefitMs:q.buildOrRefitMs,metrics:q.metrics});
}
`;
inject('async function probeValidity129(dims,position,kind){',occupancyCode+'\nasync function probeValidity129(dims,position,kind){');
inject('const bvh320=await workerBVH850(validTris850);window.qa78Ray=ray320;','const bvh320=await workerBVH850(validTris850);window.qa78Ray=ray320;await setupIndexedOccupancy93();');
inject(' return result;\n}\n\nwindow.roomLightingProgress800={stage:dynamicOnly348?"artificial":"daylight"',' checkIndexedOccupancy93(dims,position,kind,result);return result;\n}\n\nwindow.roomLightingProgress800={stage:dynamicOnly348?"artificial":"daylight"');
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
 const ready=async(name,g)=>wait(name,old=>{const a=qa78.state();return (!old||a.keys.geometry!==old)&&a.status.valid&&!a.status.busy&&a.ready.every(v=>v>=.999)&&a.contact.valid;},g,600000);
 const cold=await ready('actual initial exact GI',null);report.phases.closed=cold;report.serviceReady=await page.evaluate(()=>qa93.startService());report.serviceClosed=await page.evaluate(()=>qa93.full('closed'));await page.evaluate(()=>qa93.begin());await save();
 await page.evaluate(()=>qa78.doorToggle());await wait('real opened door dirty',g=>{const a=qa78.state();return a.keys.geometry!==g&&!a.status.valid;},cold.keys.geometry,30000);
 const opened=await ready('actual opened door exact GI',cold.keys.geometry);report.phases.opened=opened;report.serviceOpened=await page.evaluate(()=>qa93.full('opened'));await save();
 if(!await page.evaluate(()=>{qa93.begin();return qa93.ward();}))throw Error('actual wardrobe action unreachable');await wait('wardrobe geometry dirty',g=>{const a=qa78.state();return a.keys.geometry!==g&&!a.status.valid;},opened.keys.geometry,30000);
 const ward=await ready('actual opened wardrobe exact GI',opened.keys.geometry);report.phases.wardrobe=ward;report.serviceWardrobe=await page.evaluate(()=>qa93.full('wardrobe'));await save();
 await page.evaluate(()=>{qa93.begin();return qa93.rack();});await wait('rack geometry dirty',g=>{const a=qa78.state();return a.keys.geometry!==g&&!a.status.valid;},ward.keys.geometry,30000);
 const rack=await ready('actual rack exact GI',ward.keys.geometry);report.phases.rack=rack;report.serviceRack=await page.evaluate(()=>qa93.full('rack'));report.workerService=await page.evaluate(()=>qa93.historyService());await page.evaluate(()=>qa93.stop());
 report.occupancy=await page.evaluate(()=>qa93.history());report.tieHistory=await page.evaluate(()=>qa93.tieHistory());report.motion=await page.evaluate(()=>qa93.motion());report.checks.coverage=report.occupancy.length===8&&report.occupancy.every(x=>x.dims.reduce((a,b)=>a*b,1)>0);
 report.checks.exact=report.occupancy.every(x=>x.mismatch===0&&x.boundsEqual&&x.tieEqual)&&report.tieHistory.every(x=>x.tieEqual);
 report.checks.real=report.tieHistory.filter(x=>x.mode==='matrix').length>=1&&report.motion?.updates>5&&report.motion?.matrices>20;
 report.checks.serviceCoverage=[report.serviceClosed,report.serviceOpened,report.serviceWardrobe,report.serviceRack].every(x=>x?.fields.day[2].count===0&&x.fields.art[2].count===0);report.rawStrict=[report.serviceClosed,report.serviceOpened,report.serviceWardrobe,report.serviceRack].every(x=>x?.fields.day[0].count===0&&x.fields.day[1].count===0&&x.fields.art[1].count===0&&x.fields.art[0].count===0);report.checks.serviceExactPhysical=[report.serviceClosed,report.serviceOpened,report.serviceWardrobe,report.serviceRack].every(x=>x?.fields.day[0].count===0&&x.fields.day[1].count===0&&x.fields.art[1].count===0&&x.fields.art[0].nonzeroDelta===0);report.checks.liveService=report.workerService.updates>3&&report.workerService.samples.length>3&&report.workerService.failures.length===0;report.checks.gpu=rack.gpu.shaderErrors===0&&!rack.gpu.contextLost&&!report.errors.length;report.ok=Object.values(report.checks).every(Boolean);
 console.log('PERSISTENT_WORKER93',JSON.stringify({closed:report.serviceClosed,opened:report.serviceOpened,wardrobe:report.serviceWardrobe,rack:report.serviceRack,worker:report.workerService,checks:report.checks}));console.log('PERSISTENT_REFIT93',JSON.stringify({results:report.occupancy,tieHistory:report.tieHistory,motion:{...report.motion,samples:undefined},checks:report.checks}));await save();if(!report.ok)process.exitCode=1;await ctx.close();
}catch(e){report.failure=String(e.stack||e);console.error(report.failure);try{report.occupancy=await page.evaluate(()=>qa93.history());}catch{}process.exitCode=1;await save();}finally{await browser.close();await new Promise(r=>server.close(r));}
