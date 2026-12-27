/** Revision-aware, bounded transport work queue. Pure scheduling/validation:
 * no new rays, no approximate shading, no direct renderer mutation.
 * Caller must provide conservative swept geometry masks + true current
 * occupancy before any result is certified current. Unknown change => all.
 */
export function liveProbeQueue93v3(spec,{words,historyCap=64,budgets={day:24,art:12},clock=()=>performance.now()}={}){
 if(!Number.isInteger(words)||words<1||!Number.isInteger(historyCap)||historyCap<2)throw Error('queue limits');
 const grids=new Map();let revision=0,serial=0,inflight=null,history=[],flip=0;
 for(const [kind,c] of Object.entries(spec)){
  const n=c.count,w=c.stride;if(!Number.isInteger(n)||n<1||!Number.isInteger(w)||w<1||c.positions.length!==3*n)throw Error('queue grid');
  grids.set(kind,{n,w,pos:Float64Array.from(c.positions),a:Float32Array.from(c.a??new Float32Array(n*w)),b:Float32Array.from(c.b??new Float32Array(n*w)),valid:Uint8Array.from(c.valid??new Uint8Array(n)),currentValid:Uint8Array.from(c.valid??new Uint8Array(n)),known:new Uint8Array(n),dirty:new Uint8Array(n).fill(1),since:new Float64Array(n).fill(clock()),deps:new Uint32Array(n*words),sampleRevision:new Uint32Array(n),epoch:new Float64Array(n),dirtyCount:n});
 }
 const intersects=(a,off,b)=>{for(let k=0;k<words;k++)if((a[off+k]&b[k])!==0)return true;return false;};
 function mark(g,j){if(!g.dirty[j]){g.dirty[j]=1;g.dirtyCount++;g.since[j]=clock();}g.epoch[j]=revision;}
 function change(next,{mask=null,valid={},force=false}={}){
  if(!Number.isInteger(next)||next<=revision)throw Error('nonmonotonic revision');
  if(mask!==null&&(!(mask instanceof Uint32Array)||mask.length!==words))throw Error('bad swept region');
  for(const [kind,g] of grids)if(!(valid[kind] instanceof Uint8Array)||valid[kind].length!==g.n||valid[kind].some(x=>x>1))throw Error('actual occupancy required');
  revision=next;const all=force||mask===null,changed=all?null:mask.slice();history.push({revision,mask:changed});if(history.length>historyCap)history.shift();
  for(const [kind,g] of grids){const v=valid[kind];for(let j=0;j<g.n;j++){if(all||!g.known[j]||v[j]!==g.currentValid[j]||intersects(g.deps,j*words,changed))mark(g,j);else if(!g.dirty[j])g.sampleRevision[j]=revision;}g.currentValid.set(v);}
  return snapshot();
 }
 function next(camera,kind=null,preferred=[]){
  if(inflight)return null;if(!camera?.every(Number.isFinite)||camera.length!==3)throw Error('camera');
  if(kind===null){const kinds=[...grids.keys()];for(let t=0;t<kinds.length;t++){const k=kinds[(flip+t)%kinds.length];if(grids.get(k).dirtyCount){kind=k;flip=(flip+t+1)%kinds.length;break;}}}
  if(!kind)return null;const g=grids.get(kind);if(!g||!g.dirtyCount)return null;const cap=budgets[kind]??16;if(!Number.isInteger(cap)||cap<1||cap>128)throw Error('invalid budget');
  const list=[];for(let j=0;j<g.n;j++)if(g.dirty[j]){const k=j*3,d=(g.pos[k]-camera[0])**2+(g.pos[k+1]-camera[1])**2+(g.pos[k+2]-camera[2])**2;list.push({j,d,s:g.since[j]});}
  const age=list.slice().sort((a,b)=>a.s-b.s||a.j-b.j),near=list.sort((a,b)=>a.d-b.d||a.s-b.s||a.j-b.j);
  const selected=new Set(age.slice(0,Math.max(1,Math.floor(cap/4))).map(x=>x.j));for(const j of preferred){if(selected.size>=cap)break;if(Number.isInteger(j)&&j>=0&&j<g.n&&g.dirty[j])selected.add(j);}for(const q of near){if(selected.size>=cap)break;selected.add(q.j);}
  const indices=[...selected];inflight={id:++serial,kind,revision,indices,epoch:indices.map(j=>g.epoch[j])};return {...inflight,indices:indices.slice(),epoch:inflight.epoch.slice()};
 }
 function cancel(id){if(inflight?.id===id){inflight=null;return true;}return false;}
 function result(q){
  const job=inflight;if(!job||q.id!==job.id||q.kind!==job.kind||q.revision!==job.revision)return {accepted:[],rejected:[],ignored:true};
  const g=grids.get(job.kind),n=job.indices.length,ok=Array.isArray(q.indices)&&q.indices.length===n&&q.indices.every((j,k)=>j===job.indices[k])&&q.valid instanceof Uint8Array&&q.valid.length===n&&q.valid.every(v=>v<=1)&&q.deps instanceof Uint32Array&&q.deps.length===n*words&&q.a instanceof Float32Array&&q.b instanceof Float32Array&&q.a.length===n*g.w&&q.b.length===n*g.w&&q.a.every(Number.isFinite)&&q.b.every(Number.isFinite);
  inflight=null;if(!ok)return {accepted:[],rejected:job.indices.slice(),invalid:true};
  const recent=history.filter(h=>h.revision>job.revision),lost=job.revision<revision&&(recent.length===0||history.length===historyCap&&job.revision<history[0].revision);
  const accepted=[],rejected=[];
  for(let i=0;i<n;i++){
   const j=job.indices[i],off=i*words;
   // A previous-revision ray result can still be certified only if every
   // intervening swept change is known and disjoint from its NEW dependency
   // segments, and current exact occupancy agrees. Old deps were already
   // used to mark dirty; cannot trust them to certify a newly traced result.
   if(lost||q.valid[i]!==g.currentValid[j]||recent.some(h=>h.mask===null||intersects(q.deps,off,h.mask))){rejected.push(j);continue;}
   g.a.set(q.a.subarray(i*g.w,(i+1)*g.w),j*g.w);g.b.set(q.b.subarray(i*g.w,(i+1)*g.w),j*g.w);g.valid[j]=q.valid[i];g.deps.set(q.deps.subarray(off,off+words),j*words);g.known[j]=1;g.sampleRevision[j]=revision;
   if(g.dirty[j]){g.dirty[j]=0;g.dirtyCount--;}accepted.push(j);
  }
  return {accepted,rejected,revision,stale:job.revision!==revision};
 }
 function snapshot(){return {revision,inflight:inflight&&{id:inflight.id,kind:inflight.kind,revision:inflight.revision},grids:Object.fromEntries([...grids].map(([k,g])=>[k,{dirty:g.dirtyCount,total:g.n,ready:g.n-g.dirtyCount,known:g.known.reduce((a,b)=>a+b,0)}]))};}
 // Read-only by contract; renderer copies accepted neighborhoods, then uses
 // authored visibility-aware spatial filtering; never replace dirty pixels
 // with black or label retained previous values as new current values.
 return {change,next,result,cancel,snapshot,grid:kind=>grids.get(kind)};
}
