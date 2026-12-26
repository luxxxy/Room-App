import sys,hashlib,pathlib
p=pathlib.Path(sys.argv[1]);s=p.read_text();assert hashlib.sha256(p.read_bytes()).hexdigest() in {'64f3cb62890e6d02a20dd2047807544623e0b385a3950c46354bfedad8f1f409','aee2cce2b08fd927b98bb5c9aafee2867e10349fb67e75d601021699201598c8'},'post78 exact occupancy+energy v2 input required' 
root=pathlib.Path(__file__).parent
helpers=(root/'transport_dependencies93.mjs').read_text()+'\n'+(root/'transport_digest93.mjs').read_text();helpers=helpers.replace('export function ','function ').replace('export async function ','async function ')
def edit(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b)
edit('let cache358=null, localPass358=0;',helpers+'\nlet exactDayCache93=null;\nlet cache358=null, localPass358=0;')
edit('''async function daylightWorker850(){
 if(typeof Worker==='undefined')return false;
 const workers=[],timers=[];let url,poolFailed888=false;
 try{
 const packed91=await getTransportPacket91();''','''async function daylightWorker850(){
 if(typeof Worker==='undefined')return false;
 const workers=[],timers=[];let url,poolFailed888=false;
 try{
 const packed91=await getTransportPacket91();
 // Source energy remains an independent coefficient. Analytic transport and
 // quality/material/UV/layout identities must all match before reuse.
 const dep93=makeDependency93(),n93=gx317*gy317*gz317,cap93=(navigator.deviceMemory||4)<=2?0:8*1024*1024,depBytes93=n93*(dep93.words*4+25),start93=performance.now();
 // V140 optical planes pass through analytic transmission and are NOT
 // opaque BVH geometry. Snapshot them independently: changed glass pose
 // means no reuse, even if the opaque packed geometry is identical.
 const glassSnapshot93=glassPlanes140.map(g=>Array.from(g)),opticsValid93=glassSnapshot93.every(g=>g.length===11&&g.every(Number.isFinite));
 const params93=JSON.stringify([daylightState832(''),gx317,gy317,gz317,giTexSize611,cloth.scale.x,cloth.position.x,curtain.opacity,veil350.min.toArray?veil350.min.toArray():veil350.min,veil350.max.toArray?veil350.max.toArray():veil350.max,veilZ350,surfaces317,glassSnapshot93]);
 const snap93=!local358&&opticsValid93&&cap93>depBytes93?await snapshotDigests93(packed91,cap93-depBytes93,32,yield323):null;
 checkStale113(true);
 const old93=exactDayCache93,delta93=snap93&&old93?.params===params93?deltaDigests93(dep93,old93.snap,snap93):null;
 const reuse93=new Uint8Array(n93);let valid93=0,reused93=0;
 for(let i=0;i<n93;i++){if(!liveValid115[i])continue;valid93++;if(delta93&&!delta93.full&&old93.valid[i]===liveValid115[i]&&!dep93.intersects(old93.deps,i*dep93.words,delta93.mask)){reuse93[i]=1;reused93++;}}
 const allDeps93=snap93?new Uint32Array(n93*dep93.words):null;
 const meter93=window.roomExactLocal93={enabled:!!snap93,valid:valid93,reused:reused93,dirty:valid93-reused93,reason:delta93?(delta93.reason??'matched'):(old93?'signature':'cold'),chunks:delta93?.chunks??null,cacheBytes:snap93?snap93.bytes+depBytes93:0,sourceBytes:snap93?.sourceBytes??0,snapshotAndDeltaMs:performance.now()-start93,completed:false};
 const traceStart93=performance.now();''')
edit('giTexSize611,zStart,zEnd,regions}={...scene,...e.data};','giTexSize611,zStart,zEnd,regions,depEnabled93,reuseMask93,reuseRGB93,reuseMOM93,reuseDEPS93}={...scene,...e.data};')
edit('const probes317=new Float32Array(gx317*gy317*(zEnd-zStart)*3),moments346=new Float32Array(probes317.length);','const probes317=new Float32Array(gx317*gy317*(zEnd-zStart)*3),moments346=new Float32Array(probes317.length);const dep93=depEnabled93?makeDependency93():null,outDeps93=dep93?new Uint32Array(probes317.length/3*dep93.words):null;let ix93=-1;')
edit('${makePackedRay91.toString()} const ray320=makePackedRay91(bvh320,reflect345); ${trace317.toString()} ${direction317.toString()} ${visible321.toString()} ${windowSample95.toString()}', '${makeDependency93.toString()} ${makePackedRay91.toString()} const exactRay93=makePackedRay91(bvh320,reflect345);function ray320(p,d,max=1e9,shade=false,minHit=.003){const h=exactRay93(p,d,max,shade,minHit);if(dep93&&ix93>=0)dep93.segment(outDeps93,ix93*dep93.words,p,d,h&&typeof h===\'object\'&&Number.isFinite(h.t)?h.t:max);return h;} ${trace317.toString()} ${direction317.toString()} ${visible321.toString()} ${windowSample95.toString()}')
edit('''i=globalIndex-zStart*gx317*gy317*3;if(++done%16===0)self.postMessage({done});if(!near358(p))continue;probes317.fill''','''i=globalIndex-zStart*gx317*gy317*3;ix93=i/3;if(++done%16===0)self.postMessage({done});if(!near358(p))continue;
 if(dep93&&reuseMask93?.[globalIndex/3]){probes317.set(reuseRGB93.subarray(globalIndex,globalIndex+3),i);moments346.set(reuseMOM93.subarray(globalIndex,globalIndex+3),i);const o=globalIndex/3*dep93.words;outDeps93.set(reuseDEPS93.subarray(o,o+dep93.words),ix93*dep93.words);continue;}
 probes317.fill''')
edit('self.postMessage({zStart,zEnd,rgb,mom},[rgb.buffer,mom.buffer]);','self.postMessage({zStart,zEnd,rgb,mom,dep93:outDeps93},outDeps93?[rgb.buffer,mom.buffer,outDeps93.buffer]:[rgb.buffer,mom.buffer]);')
edit('regions:local358?regions358:null};','regions:local358?regions358:null,depEnabled93:!!snap93,reuseMask93:reused93?reuse93:null,reuseRGB93:reused93?old93.rgb:null,reuseMOM93:reused93?old93.mom:null,reuseDEPS93:reused93?old93.deps:null};')
edit('const part886={zStart,zEnd,rgb:e.data.rgb,mom:e.data.mom};','''if(snap93&&(!(e.data.dep93 instanceof Uint32Array)||e.data.dep93.length!==e.data.rgb.length/3*dep93.words))throw Error('GI dependency tuple');const part886={zStart,zEnd,rgb:e.data.rgb,mom:e.data.mom,dep93:e.data.dep93};''')
# Keep persisted legacy checkpoint format raw radiance only. Any resumed part
# without dependency metadata is conservatively considered dependent on all cells.
edit('''checkStale113(true);for(const r of results){const lo=r.zStart*stride,hi=r.zEnd*stride;if(!local358)''','''checkStale113(true);for(const r of results){const lo=r.zStart*stride,hi=r.zEnd*stride;if(allDeps93){const a=lo/3*dep93.words,b=hi/3*dep93.words;if(r.dep93 instanceof Uint32Array&&r.dep93.length===b-a)allDeps93.set(r.dep93,a);else allDeps93.fill(0xffffffff,a,b);}if(!local358)''')
edit('''results.length=0;window.roomLightingProgress800.done=gx317*gy317*gz317;window.roomGIWorker850={active:true,workers:activeCount889,local:local358};return true;''','''if(snap93&&allDeps93&&ddgiValid115())exactDayCache93={snap:snap93,params:params93,rgb:probes317.slice(),mom:moments346.slice(),valid:liveValid115.slice(),deps:allDeps93};
 meter93.completed=true;meter93.traceMs=performance.now()-traceStart93;
 results.length=0;window.roomLightingProgress800.done=gx317*gy317*gz317;window.roomGIWorker850={active:true,workers:activeCount889,local:local358};return true;''')
# Never persist or trust unhashed dependency metadata in old checkpoints.
edit('results.push(r);completed+=(job.zEnd-job.zStart)*gx317*gy317;','results.push({zStart:r.zStart,zEnd:r.zEnd,rgb:r.rgb,mom:r.mom});completed+=(job.zEnd-job.zStart)*gx317*gy317;')
edit('checkpoint886.parts.set(zStart,part886);checkpointSave887(checkpoint886,part886);','const cp93={zStart,zEnd,rgb:part886.rgb,mom:part886.mom};checkpoint886.parts.set(zStart,cp93);checkpointSave887(checkpoint886,cp93);')
# V140 payload must use exactly the optical snapshot included in cache identity.
edit('veilZ350,glassPlanes140,cloth:{scale:{x:cloth.scale.x},position:{x:cloth.position.x}},curtain:{opacity:curtain.opacity},surfaces317,probeMask129:liveValid115,gx317,gy317,gz317', 'veilZ350,glassPlanes140:glassSnapshot93,cloth:{scale:{x:cloth.scale.x},position:{x:cloth.position.x}},curtain:{opacity:curtain.opacity},surfaces317,probeMask129:liveValid115,gx317,gy317,gz317')
pathlib.Path(sys.argv[2]).write_text(s)
