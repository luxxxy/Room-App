import {persistentWorkerSource93v3} from './persistent_worker_factory93_v3.mjs';
import {liveProbeQueue93v3} from './live_probe_queue93_v3.mjs';
import {indexedMatrices93,indexedMatrixDelta93} from './indexed_identity93.mjs';
import {makeDependency93} from './transport_dependencies93.mjs';

/** Runtime adapter for the verified exact worker protocol.
 * Does not modify a renderer, cache fingerprint, geometry or source weights.
 * The caller supplies actual immutable scene snapshots and owns the existing
 * renderer transaction/contact/visibility/solar pipeline and fallback.
 * Certified current outputs and lagged exact preview snapshots are separate.
 */
export async function createPersistentDDGI93(config){
 const {input,identity,daySource,artSource,day,art,atlasDims,blockers,expected,half,initialSnapshot,
  onCurrent=()=>{},onPreview=null,onStatus=()=>{},onFallback=()=>{},hidden=()=>document.hidden,
  now=()=>performance.now(),workerFactory=null,limits={}}=config;
 if(typeof identity!=='string'||typeof half?.toHalf!=='function'||typeof half?.fromHalf!=='function')throw Error('runtime source/half schema');
 const dep=makeDependency93(),budgets={day:8,art:4},dims={day:[day.gx317,day.gy317,day.gz317],art:[art.lx611,art.ly611,art.lz611]};
 const stats={updates:0,rawAccepted:0,rawRejected:0,staleCertified:0,dayPublished:0,artPublished:0,preview:0,previewDiscarded:0,workerMs:0,occupancyMs:0,failures:0};
 let serial=0,sceneSeq=0,revision=0,lastInputSnapshot=null,closed=false,busy=false,worker=null,activeRequest=null,latest=null,applied=null,snapshotTime=now(),queue=null,workFlip=0,previewFlip=0,lastPreview=-Infinity,camera=[0,1.55,0],moving=false;
 const output={day:{dims:atlasDims,records:[],dirty:null},art:{dims:dims.art,records:[],dirty:null}};
 for(const q of Object.values(output)){const n=q.dims.reduce((a,b)=>a*b,1);q.records=new Array(n);q.dirty=new Uint8Array(n).fill(1);q.dirtyCount=n;q.positions=new Float64Array(3*n);for(let j=0;j<n;j++){const [x,y,z]=q.dims;q.positions.set([-2.5+5*(j%x)/(x-1),2.65*(Math.floor(j/x)%y)/(y-1),-3.04+5.9*Math.floor(j/(x*y))/(z-1)],3*j);}}
 function copySnapshot(s){if(s.identity!==identity||typeof s.opticsKey!=='string'||!Array.isArray(s.records))throw Error('runtime geometry/source identity changed');return {identity:s.identity,opticsKey:s.opticsKey,dayOptics:s.dayOptics?structuredClone(s.dayOptics):null,artOptics:s.artOptics?structuredClone(s.artOptics):null,records:indexedMatrices93(s.records),seq:++sceneSeq,time:now()};}
 function status(){const q=queue?.snapshot();return {revision,latest:latest?.seq,applied:applied?.seq,busy,closed,raw:q?.grids??null,output:Object.fromEntries(Object.entries(output).map(([k,v])=>[k,{dirty:v.dirtyCount,total:v.dirty.length}])),current:!!q&&!busy&&!closed&&latest?.seq===applied?.seq&&Object.values(q.grids).every(v=>v.dirty===0)&&Object.values(output).every(v=>v.dirtyCount===0),stats:{...stats}};}
 function notify(){onStatus(status());}
 function fail(err){if(closed)return;closed=true;stats.failures++;if(activeRequest){activeRequest.reject(Error(String(err)));activeRequest=null;}worker?.terminate();notify();onFallback(String(err));}
 function request(q){if(closed||activeRequest)return Promise.reject(Error('runtime command overlap or closed'));return new Promise((resolve,reject)=>{const id=++serial;let foreground=0,last=now();const timer=setInterval(()=>{const t=now();if(!hidden())foreground+=Math.max(0,Math.min(1000,t-last));last=t;if(foreground>120000){clearInterval(timer);activeRequest=null;reject(Error('persistent worker foreground timeout '+q.type));}},250);
  const done=(value,error=false)=>{clearInterval(timer);activeRequest=null;error?reject(value):resolve(value);};
  activeRequest={id,resolve:v=>done(v),reject:e=>done(e,true)};try{worker.postMessage({...q,id});}catch(e){done(e,true);}
 });}
 function position(kind,j){const [x,y,z]=dims[kind],o=kind==='day'?.5:0,d=kind==='day'?0:1;return [-2.5+5*(j%x+o)/(x-d),2.65*(Math.floor(j/x)%y+o)/(y-d),-3.04+5.9*(Math.floor(j/(x*y))+o)/(z-d)];}
 function spec(kind,valid){const n=dims[kind].reduce((a,b)=>a*b,1),p=new Float64Array(3*n);for(let j=0;j<n;j++)p.set(position(kind,j),3*j);return {count:n,stride:kind==='day'?3:4,positions:p,valid};}
 const intersects=(a,b)=>{if(!a||!b)return true;for(let k=0;k<a.length;k++)if((a[k]&b[k])!==0)return true;return false;};
 function invalidate(reply){for(const [kind,o] of Object.entries(output)){const g=queue.grid(kind);for(let j=0;j<o.dirty.length;j++){const v=o.records[j];if((reply.force||!v||intersects(v.deps,reply.mask)||v.rawIndices.some(k=>g.dirty[k]))&&!o.dirty[j]){o.dirty[j]=1;o.dirtyCount++;}}}}
 let lastChange=null;
 async function sync(){if(closed||latest.seq===applied.seq)return false;const target=latest,delta=indexedMatrixDelta93(applied.records,target.records);if(!delta)throw Error('runtime geometry topology changed');
  const optics=target.opticsKey!==applied.opticsKey;if(!delta.length&&!optics){applied=target;return false;}
  const q={type:'update',revision:revision+1,entries:delta,withOccupancy:true};if(optics){if(!target.dayOptics)throw Error('missing current optical snapshot');q.dayOptics=target.dayOptics;if(target.artOptics)q.artOptics=target.artOptics;}
  const reply=await request(q);if(reply.type!=='updated'||reply.revision!==revision+1)throw Error('runtime exact BVH rebuild required');
  revision=reply.revision;applied=target;snapshotTime=target.time;queue.change(revision,{mask:reply.mask,valid:reply.valid,force:reply.force});lastChange=reply;invalidate(reply);stats.updates++;stats.occupancyMs+=reply.occupancyMs??0;return true;
 }
 function near(kind,cap){const o=output[kind];if(!o.dirtyCount)return [];const p=[],pos=o.positions;for(let j=0;j<o.dirty.length;j++)if(o.dirty[j]){const k=j*3,dist=(pos[k]-camera[0])**2+(pos[k+1]-camera[1])**2+(pos[k+2]-camera[2])**2;p.push({j,dist});}p.sort((a,b)=>a.dist-b.dist||a.j-b.j);return p.slice(0,cap).map(x=>x.j);}
 function cohort(kind,targets){const d=dims[kind],o=output[kind].dims,stride=[1,d[0],d[0]*d[1]],raw=new Set(),base=new Set();
  if(kind==='art'){for(const j of targets)base.add(j);}else for(const j of targets){const A=[j%o[0],Math.floor(j/o[0])%o[1],Math.floor(j/(o[0]*o[1]))],q=A.map((v,k)=>Math.max(0,Math.min(d[k]-1,v/(o[k]-1)*d[k]-.5))),lo=q.map(Math.floor),f=q.map((v,k)=>v-lo[k]);for(let dz=0;dz<2;dz++)for(let dy=0;dy<2;dy++)for(let dx=0;dx<2;dx++){if(dx&&f[0]===0||dy&&f[1]===0||dz&&f[2]===0)continue;base.add(Math.min(d[0]-1,lo[0]+dx)+d[0]*(Math.min(d[1]-1,lo[1]+dy)+d[1]*Math.min(d[2]-1,lo[2]+dz)));}}
  for(const j of base){raw.add(j);const p=[j%d[0],Math.floor(j/d[0])%d[1],Math.floor(j/(d[0]*d[1]))];for(let k=0;k<3;k++)for(const sign of [-1,1])if(p[k]+sign>=0&&p[k]+sign<d[k])raw.add(j+sign*stride[k]);}return [...raw];
 }
 function toHalfRaw(a,valid){const h=new Uint16Array(a.length);for(let j=0;j<valid.length;j++)if(valid[j])for(let u=0;u<4;u++)h[4*j+u]=half.toHalf(Math.min(65504,Math.max(0,a[4*j+u])));return h;}
 function reconstructionRequest(kind,rev,a,b,valid,current,indices){return kind==='day'?{type:'reconstructDay',revision:rev,dims:dims.day,atlasDims,a,b,valid,current,indices}:{type:'reconstructArt',revision:rev,dims:dims.art,a:toHalfRaw(a,valid),b:toHalfRaw(b,valid),valid,current,indices};}
 function convert(kind,v){return kind==='day'?{index:v.index,rgb:Uint16Array.from(v.rgb,half.toHalf),direction:Uint16Array.from(v.direction,half.toHalf)}:{index:v.index,lamp:Uint16Array.from(v.lamp,half.toHalf),tv:Uint16Array.from(v.tv,half.toHalf)};}
 async function trace(){let kind=(workFlip++%2)?'art':'day';if(!queue.grid(kind).dirtyCount)kind=kind==='day'?'art':'day';
  // During movement use smaller fully traced jobs rather than reducing rays;
  // when settled, larger jobs make full coverage faster.
  budgets.day=moving?8:128;budgets.art=moving?4:64;
  const preferred=near(kind,3).flatMap(j=>output[kind].records[j]?.rawIndices??cohort(kind,[j])),job=queue.next(camera,kind,preferred);if(!job)return;
  const w=await request({type:'trace',kind,revision:job.revision,indices:job.indices});if(w.type!=='result'||w.revision!==job.revision)throw Error('runtime wrong trace revision');stats.workerMs+=w.workerMs;
  await sync();const r=queue.result({...w,id:job.id});if(r.invalid||r.ignored)throw Error('runtime invalid trace tuple');stats.rawAccepted+=r.accepted.length;stats.rawRejected+=r.rejected.length;if(r.stale)stats.staleCertified+=r.accepted.length;
 }
 async function reconstruct(kind){const indices=near(kind,moving?(kind==='day'?12:8):128);if(!indices.length)return;const g=queue.grid(kind),rev=revision,a=g.a.slice(),b=g.b.slice(),valid=g.currentValid.slice(),current=Uint8Array.from(g.dirty,x=>x?0:1),reply=await request(reconstructionRequest(kind,rev,a,b,valid,current,indices));stats.workerMs+=reply.workerMs;if(reply.type!=='reconstruct'||reply.revision!==rev)throw Error('runtime wrong reconstruction revision');
  await sync();if(latest.seq!==applied.seq)return;const accepted=[];
  for(const v of reply.outputs){if(revision!==rev){if(revision!==rev+1||lastChange?.force||intersects(v.deps,lastChange?.mask)||v.rawIndices.some(j=>g.currentValid[j]!==valid[j]||(valid[j]&&(g.dirty[j]||Array.from({length:g.w},(_,k)=>k).some(k=>!Object.is(g.a[g.w*j+k],a[g.w*j+k])||!Object.is(g.b[g.w*j+k],b[g.w*j+k]))))))continue;}
   output[kind].records[v.index]={rawIndices:v.rawIndices,deps:v.deps};if(output[kind].dirty[v.index]){output[kind].dirty[v.index]=0;output[kind].dirtyCount--;}accepted.push(convert(kind,v));
  }
  if(accepted.length){stats[kind==='day'?'dayPublished':'artPublished']+=accepted.length;onCurrent({kind,revision,sceneSeq:applied.seq,stale:false,outputs:accepted});}
 }
 async function preview(){if(!onPreview||!moving||now()-lastPreview<75)return;lastPreview=now();const kind=(previewFlip++%2)?'art':'day',targets=near(kind,kind==='day'?2:3);if(!targets.length)return;
  const rev=revision,seq=applied.seq,stamp=snapshotTime,g=queue.grid(kind),indices=cohort(kind,targets);if(indices.length>(kind==='day'?128:64))return;
  const w=await request({type:'trace',kind,revision:rev,indices});if(w.type!=='result'||w.revision!==rev)throw Error('runtime preview trace revision');
  const a=new Float32Array(g.a.length),b=new Float32Array(g.b.length),valid=g.currentValid.slice(),current=new Uint8Array(g.n);for(let i=0;i<indices.length;i++){const j=indices[i];if(valid[j]!==w.valid[i])throw Error('runtime preview occupancy mismatch');a.set(w.a.subarray(g.w*i,g.w*(i+1)),g.w*j);b.set(w.b.subarray(g.w*i,g.w*(i+1)),g.w*j);current[j]=1;}
  const r=await request(reconstructionRequest(kind,rev,a,b,valid,current,targets));if(r.type!=='reconstruct'||r.revision!==rev||r.missing)throw Error('runtime incoherent preview cohort');
  const lagMs=now()-stamp;if(!moving||lagMs>250||closed){stats.previewDiscarded++;return;}
  // Exact snapshot at a real previous geometry revision, NOT certified
  // current. Consumer must keep dirty status and expire or supersede it.
  stats.preview+=r.outputs.length;onPreview({kind,revision:rev,sceneSeq:seq,stale:true,lagMs,expiresAt:stamp+250,outputs:r.outputs.map(v=>convert(kind,v))});
 }
 async function work(){if(busy||closed||hidden())return;busy=true;try{await sync();await preview();await sync();await trace();await reconstruct('day');await reconstruct('art');}catch(e){fail(e);}finally{busy=false;notify();}}
 function tick(snapshot,view,isMoving=false){if(closed)return;if(!view?.every(Number.isFinite)||view.length!==3){fail('invalid camera');return;}camera=view.slice();moving=!!isMoving;try{if(snapshot!==lastInputSnapshot){const candidate=copySnapshot(snapshot),delta=indexedMatrixDelta93(latest.records,candidate.records);if(!delta)throw Error('runtime geometry topology changed');if(delta.length||candidate.opticsKey!==latest.opticsKey)latest=candidate;else sceneSeq--;lastInputSnapshot=snapshot;}if(latest.seq!==applied.seq||queue.grid('day').dirtyCount||queue.grid('art').dirtyCount||output.day.dirtyCount||output.art.dirtyCount)void work();}catch(e){fail(e);}}
 function dispose(){if(closed)return;closed=true;if(activeRequest){activeRequest.reject(Error('runtime disposed'));activeRequest=null;}worker?.terminate();notify();}
 try{latest=applied=copySnapshot(initialSnapshot);lastInputSnapshot=initialSnapshot;snapshotTime=applied.time;const source=persistentWorkerSource93v3(daySource,artSource);if(workerFactory)worker=workerFactory(source);else{const url=URL.createObjectURL(new Blob([source],{type:'text/javascript'}));worker=new Worker(url);URL.revokeObjectURL(url);}
  worker.addEventListener('message',e=>{const p=activeRequest;if(!p||e.data.id!==p.id)return;if(e.data.type==='error')p.reject(Error(e.data.error));else p.resolve(e.data);});worker.addEventListener('error',e=>fail(e.message));
  const ready=await request({type:'init',input,day,art,blockers,expected,withOccupancy:true,limits,halfDecode:Float32Array.from({length:65536},(_,i)=>half.fromHalf(i))});if(ready.type!=='ready'||ready.revision!==0)throw Error('runtime worker failed init');
  queue=liveProbeQueue93v3({day:spec('day',ready.valid.day),art:spec('art',ready.valid.art)},{words:dep.words,budgets,clock:now});notify();
 }catch(e){fail(e);throw e;}
 function rawSnapshot(kind=null){const kinds=kind?[kind]:['day','art'];if(closed||!queue||latest.seq!==applied.seq||kinds.some(k=>!queue.grid(k)||queue.grid(k).dirtyCount))return null;const fields={};for(const k of kinds){const g=queue.grid(k);fields[k]={a:g.a.slice(),b:g.b.slice(),valid:g.valid.slice()};}return {identity,revision,sceneSeq:applied.seq,opticsKey:applied.opticsKey,fields};}
 return {tick,status,rawSnapshot,dispose};
}
