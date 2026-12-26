let epoch119=0;
function init119(){
 const m=motion118,s=stats118,started=performance.now();
 const url=URL.createObjectURL(new Blob(['('+worker119.toString()+')()'],{type:'text/javascript'}));
 try{m.worker=new Worker(url);}finally{URL.revokeObjectURL(url);}
 const worker=m.worker,known=new Set(),queue=[],records=m.records=[];s.geometryBytes=0;
 const valid=a=>a?.isMeshStandardMaterial&&a.visible&&!a.transparent&&a!==windowPane265&&!(a.userData.displayCrystal&&a.transmission>0);
 function gather(o){
  if(o===yard269)return;
  if(o.isMesh&&o.geometry?.attributes.position&&(Array.isArray(o.material)?o.material.some(valid):valid(o.material)))queue.push(o);
  for(const c of o.children)gather(c);
 }
 gather(scene);
 let next=0;
 function batch(){
  if(next===queue.length){s.ready=true;s.meshes=records.length;s.geometries=known.size;s.initMs=performance.now()-started;return;}
  const gs=[],os=[],transfer=[],start=performance.now();
  while(next<queue.length&&os.length<96&&performance.now()-start<1.2){
   const o=queue[next++],g=o.geometry,id=g.id;
   if(!known.has(id)){
    const a=g.attributes.position,index=g.index?.array.slice();
    if(a.isInterleavedBufferAttribute||a.itemSize!==3||a.normalized)throw Error('Unsupported motion position format');
    const p=a.array.slice();s.geometryBytes+=p.byteLength+(index?.byteLength||0);gs.push({p,index,id});known.add(id);
    transfer.push(p.buffer);if(index)transfer.push(index.buffer);
   }
   const multi=Array.isArray(o.material),material=(multi?o.material:[o.material]).map(a=>valid(a)?{side:a.side,rgb:a.color.toArray().map(c=>Math.min(.92,c*(1-a.metalness)))}:null);
   const {start:lo,count}=g.drawRange;
   for(let j=0;j<(o.isInstancedMesh?o.count:1);j++){
    const world=new T.Matrix4(),rec={o,j,world,visible:false};records.push(rec);
    const [matrix,inv]=matrix119(rec,true);
    os.push({id,material,groups:multi?g.groups:null,lo,hi:lo+count,m:matrix,inv});
   }
  }
  worker.postMessage({init:true,gs,os},transfer);
  s.maxBatchMs=Math.max(s.maxBatchMs||0,performance.now()-start);
 }
 function fail(e){worker.terminate();s.error=String(e.message||e);s.ready=false;clearMotion118();}
 worker.onerror=fail;
 worker.onmessage=({data:q})=>{
  try{
   if(q.init){batch();return;}
   const job=m.job;
   if(!job||q.id!==job.id)return;
   m.job=null;
   const start=performance.now();
   s.workerMs=q.workerMs;s.latency=start-job.start;
   if(job.epoch!==epoch119||document.hidden||busy348||blendTarget360||daylightReady832.value<.5||
      job.revision!==s.revision||job.key!==giState611()||q.workerMs>300||s.latency>10000||r.getContext().isContextLost()){
    s.drops++;s.consecutive=(s.consecutive||0)+1;return;
   }
   for(const {art,a,hit,gain,gainTV,g,d} of q.out){
    if(art){
     /*ART*/
     s.artificial++;
    }else{
     /*DAY*/
    }
   }
   s.consecutive=0;s.lit+=q.s.lit;s.blocked+=q.s.blocked;s.samples+=q.out.length;
   if(q.out.some(v=>!v.art))visibility313.needsUpdate=dirTex346.needsUpdate=true;
   if(q.out.some(v=>v.art))lampTex374.needsUpdate=tvTex376.needsUpdate=true;
   s.cells=preview118.size;s.artificialCells=previewArt118.size;s.passes++;s.published=job.revision;s.at=job.t;
   s.publishMs=performance.now()-start;s.lastMs=s.dispatchMs+s.publishMs;
  }catch(e){fail(e);}
 };
 s.drops=0;s.sent=0;s.maxBatchMs=0;
 batch();
}
const tmp119=new T.Matrix4();
function matrix119(rec,force=false){
 const {o,j,world}=rec;
 let visible=true;
 for(let q=o;q;q=q.parent)if(!q.visible){visible=false;break;}
 if(o.isInstancedMesh){o.getMatrixAt(j,tmp119);tmp119.premultiply(o.matrixWorld);}
 const current=o.isInstancedMesh?tmp119:o.matrixWorld;
 if(!force&&rec.visible===visible&&(!visible||world.equals(current)))return null;
 rec.visible=visible;world.copy(current);
 return [world.elements,visible&&world.determinant()!==0?world.clone().invert().elements:null];
}
function motion118(t){
 const m=motion118,s=stats118;
 if(t-(m.poll??-Infinity)<(frameAvg840>45?250:frameAvg840>33?150:90))return;
 m.poll=t;
 const start=performance.now(),geo=state348(),key=daylightState832(geo);
 if(m.geo!==geo){
  if(m.geo!==undefined){m.change=t;s.revision++;}
  m.geo=geo;
 }
 try{
  if(typeof Worker==='undefined'||(navigator.deviceMemory||4)<=2||s.error){s.workerFallback=true;motionFallback119(t);return;}
  if(!m.worker&&!busy348&&daylightReady832.value>.9&&!r.getContext().isContextLost())init119();
  if(key===fullState357){clearMotion118();return;}
  if(!s.ready||!s.revision||busy348||blendTarget360||daylightReady832.value<.5||t-m.change>2800)return;
  if(m.job){if(start-m.job.start>3000)throw Error('Motion worker timeout');return;}
  scene.updateMatrixWorld(true);
  const updates=[];
  for(let i=0;i<m.records.length;i++){
   const pair=matrix119(m.records[i]);if(pair)updates.push([i,...pair]);
  }
  const region=contactMotionRegion114(geo),veil350=veilTransportBounds91(cloth),veilZ350=(veil350.min.z+veil350.max.z)*.5;
  const id=++s.sent,count=frameAvg840>33?8:16;
  m.job={id,key:giState611(geo),epoch:epoch119,revision:s.revision,start,t};
  m.worker.postMessage({id,updates,region,veil350,veilZ350,surfaces317,cloth:{scale:{x:cloth.scale.x},position:{x:cloth.position.x}},curtain:{opacity:curtain.opacity},
   lampReady374:{value:lampReady374.value},tvReady840:{value:tvReady840.value},day:[nx313,ny313,nz313],art:[lx611,ly611,lz611],count,samples:m.cursor||0});
  m.cursor=(m.cursor||0)+count;s.updated=updates.length;s.dispatchMs=performance.now()-start;
 }catch(e){clearMotion118();s.error=String(e);m.worker?.terminate();s.ready=false;}
}
// Only after a missed publication on an already slow frame, allow one
// short task turn for a completed worker message before advancing geometry.
function nextFrame119(){
 if(motion118.job&&stats118.consecutive&&frameAvg840>45)setTimeout(()=>requestAnimationFrame(loop),4);
 else requestAnimationFrame(loop);
}
