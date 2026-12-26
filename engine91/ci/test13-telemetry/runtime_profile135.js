// TEST13 runtime profiling: exclusive draw accounting across r.info.reset(),
// bounded typed-array timing rings and optional nonblocking GPU queries.
// This is observation only: the existing scheduler, graphics, GI and draw
// order are not changed. CPU durations are JS/driver submission wall time.
const runtimeProfile135=(()=>{
 const labels=['other','scene','shadows','depth','wetReflection','planarReflection','toneMapping','ao','probeCapture','pmrem'];
 const index={sceneIncludingShadowsAndReflections:1,scene:1,shadows:2,depth:3,wetReflection:4,planarReflection:5,toneMapping:6,ao:7,probeCapture:8,pmrem:9};
 const N=labels.length,cap=120;
 const calls=new Float64Array(N),triangles=new Float64Array(N),lines=new Float64Array(N),points=new Float64Array(N),cpu=new Float64Array(N),invocations=new Uint32Array(N);
 const lastCalls=new Float64Array(N),lastTriangles=new Float64Array(N),lastLines=new Float64Array(N),lastPoints=new Float64Array(N),lastCPU=new Float64Array(N),lastInvocations=new Uint32Array(N);
 const scratch=new Float64Array(cap);
 function ring(){return {values:new Float64Array(cap),next:0,count:0};}
 const interval=ring(),submit=ring(),gpuTimes=ring();
 function push(q,v){if(!Number.isFinite(v)||v<0)return;q.values[q.next]=v;q.next=(q.next+1)%cap;q.count=Math.min(cap,q.count+1);}
 function clear(q){q.next=q.count=0;}
 function stats(q){
  if(!q.count)return {samples:0,mean:null,p50:null,p95:null,p99:null};
  let sum=0;for(let i=0;i<q.count;i++){const x=q.values[i];scratch[i]=x;sum+=x;}
  const a=scratch.subarray(0,q.count);a.sort();
  const pick=p=>a[Math.max(0,Math.ceil(q.count*p)-1)];
  return {samples:q.count,mean:sum/q.count,p50:pick(.5),p95:pick(.95),p99:pick(.99)};
 }
 let active=false,paused=false,category=0,start=0,lastTime=0,rc=0,rt=0,rl=0,rp=0,frameId=0,resetCount=0,anomalies=0,preCalls=0,preTriangles=0,legacyCalls=0,legacyTriangles=0,renderCalls=0,renderTriangles=0,preMarked=false,legacyMarked=false;
 let lastFrame={frames:0,totalCalls:0,totalTriangles:0,totalLines:0,totalPoints:0,preRenderCalls:0,preRenderTriangles:0,render368Calls:0,render368Triangles:0,legacyRender368Calls:0,legacyRender368Triangles:0,postRenderCalls:0,postRenderTriangles:0,resetCount:0,counterAnomalies:0,shadowDispatches:0,cpuSubmitMs:null,frameIntervalMs:null};
 let shadowDispatches=0,lastPublish=0,cachedTiming={interval:stats(interval),cpuSubmit:stats(submit),gpuElapsed:stats(gpuTimes)};
 let gl=null,ext=null,initialized=false,gpuStatus='not initialized',querySlots=[],queryPending=[],queryActive=-1,nextQueryAt=0,gpuDropped=0,gpuDisjoint=0,gpuCompleted=0;
 const poolSize=4;
 const sum=a=>{let n=0;for(let i=0;i<a.length;i++)n+=a[i];return n;};
 function rebase(){const z=r.info.render;rc=z.calls;rt=z.triangles;rl=z.lines;rp=z.points;lastTime=performance.now();}
 function checkpoint(){
  if(!active)return;
  const z=r.info.render,n=performance.now(),dc=z.calls-rc,dt=z.triangles-rt,dl=z.lines-rl,dp=z.points-rp;
  if(dc<0||dt<0||dl<0||dp<0)anomalies++;
  calls[category]+=Math.max(0,dc);triangles[category]+=Math.max(0,dt);lines[category]+=Math.max(0,dl);points[category]+=Math.max(0,dp);
  cpu[category]+=Math.max(0,n-lastTime);rc=z.calls;rt=z.triangles;rl=z.lines;rp=z.points;lastTime=n;
 }
 function enter(name){if(!active)return -1;checkpoint();const old=category;category=typeof name==='number'?name:(index[name]??0);return old;}
 function leave(old){if(old<0||!active)return;checkpoint();category=old;}
 function scope(name,fn){const old=enter(name);try{return fn();}finally{leave(old);}}
 const originalReset=r.info.reset;
 r.info.reset=function(...args){
  if(!active)return originalReset.apply(this,args);
  checkpoint();resetCount++;
  try{return originalReset.apply(this,args);}finally{rebase();}
 };
 // Count nested render entry points as well as exclusive draw deltas. Shadows
 // execute inside WebGLRenderer.render, not via a second public render.
 const originalRender=r.render;
 r.render=function(sc,cam,...args){
  if(!active)return originalRender.call(this,sc,cam,...args);
  let k=category;if(k===0&&sc===scene&&cam===camera)k=index.scene;
  const old=enter(k);invocations[k]++;
  try{return originalRender.call(this,sc,cam,...args);}finally{leave(old);}
 };
 const originalShadow=r.shadowMap.render;
 if(typeof originalShadow==='function')r.shadowMap.render=function(...args){
  if(!active)return originalShadow.apply(this,args);
  const old=enter(index.shadows);shadowDispatches++;
  try{return originalShadow.apply(this,args);}finally{leave(old);}
 };
 function disposeQueries(){
  if(gl&&!gl.isContextLost()){
   if(queryActive>=0&&ext)try{gl.endQuery(ext.TIME_ELAPSED_EXT);}catch{}
   for(const q of querySlots)if(q)try{gl.deleteQuery(q);}catch{}
  }
  querySlots=[];queryPending=[];queryActive=-1;
 }
 function initGPU(){
  if(initialized)return;
  initialized=true;gl=r.getContext();
  if(!r.capabilities.isWebGL2||!gl||gl.isContextLost()){gpuStatus='unsupported';return;}
  try{
   ext=gl.getExtension('EXT_disjoint_timer_query_webgl2');
   if(!ext){gpuStatus='unsupported';return;}
   for(let i=0;i<poolSize;i++){const q=gl.createQuery();if(!q)throw Error('query allocation');querySlots.push(q);queryPending.push(false);}
   gpuStatus='available';
  }catch{disposeQueries();ext=null;gpuStatus='unavailable';}
 }
 function loseGPU(reason){
  disposeQueries();clear(gpuTimes);ext=null;gpuStatus=reason;
 }
 function pollGPU(){
  if(!ext||!gl||gl.isContextLost())return;
  try{
   if(queryPending.some(Boolean)&&gl.getParameter(ext.GPU_DISJOINT_EXT)){
    gpuDisjoint++;clear(gpuTimes);
    // Discard all unsound timings. Recreate bounded resources once, only
    // after the driver has returned to a valid timing state.
    disposeQueries();initialized=false;ext=null;gpuStatus='disjoint';return;
   }
   for(let i=0;i<querySlots.length;i++)if(queryPending[i]&&gl.getQueryParameter(querySlots[i],gl.QUERY_RESULT_AVAILABLE)){
    const ns=gl.getQueryParameter(querySlots[i],gl.QUERY_RESULT);queryPending[i]=false;
    if(Number.isFinite(ns)&&ns>=0){push(gpuTimes,ns/1e6);gpuCompleted++;}
   }
  }catch{loseGPU('unavailable');}
 }
 function beginGPU(now){
  initGPU();pollGPU();
  if(!ext||!gl||gl.isContextLost()||now<nextQueryAt)return;
  nextQueryAt=now+120;
  try{
   // Avoid nesting or interfering with another elapsed timer consumer.
   if(gl.getQuery(ext.TIME_ELAPSED_EXT,gl.CURRENT_QUERY)){gpuDropped++;return;}
   const i=queryPending.indexOf(false);if(i<0){gpuDropped++;return;}
   gl.beginQuery(ext.TIME_ELAPSED_EXT,querySlots[i]);queryActive=i;
  }catch{loseGPU('unavailable');}
 }
 function endGPU(){
  if(queryActive<0||!ext)return;
  const i=queryActive;queryActive=-1;
  try{if(!gl.isContextLost()){gl.endQuery(ext.TIME_ELAPSED_EXT);queryPending[i]=true;}}
  catch{loseGPU('unavailable');}
 }
 function begin(now,delta){
  if(active)end();
  if(paused){paused=false;nextQueryAt=0;}
  calls.fill(0);triangles.fill(0);lines.fill(0);points.fill(0);cpu.fill(0);invocations.fill(0);
  resetCount=anomalies=preCalls=preTriangles=legacyCalls=legacyTriangles=renderCalls=renderTriangles=shadowDispatches=0;preMarked=legacyMarked=false;
  category=0;active=true;start=performance.now();rebase();
  if(Number.isFinite(delta)&&delta>0)push(interval,delta);
  lastFrame.frameIntervalMs=Number.isFinite(delta)&&delta>0?delta:null;
  beginGPU(now);
 }
 function beforeRender368(){if(!active||preMarked)return;checkpoint();preCalls=sum(calls);preTriangles=sum(triangles);preMarked=true;}
 function afterRender368(){if(!active)return;checkpoint();renderCalls=sum(calls)-preCalls;renderTriangles=sum(triangles)-preTriangles;legacyCalls=r.info.render.calls;legacyTriangles=r.info.render.triangles;legacyMarked=true;}
 function publish(now){if(now-lastPublish<1000&&lastPublish)return;lastPublish=now;cachedTiming={interval:stats(interval),cpuSubmit:stats(submit),gpuElapsed:stats(gpuTimes)};}
 function end(){
  if(!active)return;
  // Do not wait on GPU, only delimit the asynchronous query.
  endGPU();checkpoint();const now=performance.now(),elapsed=Math.max(0,now-start);
  push(submit,elapsed);active=false;frameId++;
  lastCalls.set(calls);lastTriangles.set(triangles);lastLines.set(lines);lastPoints.set(points);lastCPU.set(cpu);lastInvocations.set(invocations);
  lastFrame.frames=frameId;lastFrame.totalCalls=sum(calls);lastFrame.totalTriangles=sum(triangles);lastFrame.totalLines=sum(lines);lastFrame.totalPoints=sum(points);
  lastFrame.preRenderCalls=preCalls;lastFrame.preRenderTriangles=preTriangles;
  lastFrame.render368Calls=legacyMarked?renderCalls:0;lastFrame.render368Triangles=legacyMarked?renderTriangles:0;lastFrame.legacyRender368Calls=legacyMarked?legacyCalls:0;lastFrame.legacyRender368Triangles=legacyMarked?legacyTriangles:0;
  lastFrame.postRenderCalls=legacyMarked?lastFrame.totalCalls-preCalls-renderCalls:0;lastFrame.postRenderTriangles=legacyMarked?lastFrame.totalTriangles-preTriangles-renderTriangles:0;
  lastFrame.resetCount=resetCount;lastFrame.counterAnomalies=anomalies;lastFrame.shadowDispatches=shadowDispatches;lastFrame.cpuSubmitMs=elapsed;
  publish(now);
 }
 function suspend(){
  if(paused)return;
  if(active)end();paused=true;disposeQueries();initialized=false;ext=null;gpuStatus='paused';clear(interval);clear(submit);clear(gpuTimes);lastPublish=0;
  cachedTiming={interval:stats(interval),cpuSubmit:stats(submit),gpuElapsed:stats(gpuTimes)};
 }
 function snapshot(){
  const passes={};for(let i=0;i<N;i++)passes[labels[i]]={calls:lastCalls[i],triangles:lastTriangles[i],lines:lastLines[i],points:lastPoints[i],cpuSubmitMs:lastCPU[i],renderInvocations:lastInvocations[i]};
  return {version:135,frame:{...lastFrame},passes,timing:cachedTiming,gpu:{status:gpuStatus,available:!!ext,pending:queryPending.filter(Boolean).length,completed:gpuCompleted,dropped:gpuDropped,disjoint:gpuDisjoint,sampleIntervalMs:120,poolSize},scope:'Accepted frames; CPU submission wall time (includes driver work), GPU async elapsed query only when supported; no physical FPS estimate; internal transmission is within scene; startup outside accepted loop excluded.'};
 }
 r.domElement.addEventListener('webglcontextlost',suspend);
 document.addEventListener('visibilitychange',()=>{if(document.hidden)suspend();});
 return {begin,end,beforeRender368,afterRender368,enter,leave,scope,suspend,snapshot,frame:()=>lastFrame};
})();
window.roomRuntimeProfile135=runtimeProfile135.snapshot;
