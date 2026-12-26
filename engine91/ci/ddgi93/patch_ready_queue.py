import sys,hashlib,pathlib
p=pathlib.Path(sys.argv[1]);s=p.read_text();assert hashlib.sha256(p.read_bytes()).hexdigest()=='3d01cb980128df4e6f6cff0e43bb7e7cb890ef5f1ab63ba19193cdfab5f7ffcf'
start=s.index('function publishLiveDay115(part){');end=s.index('// 8.5: daylight path tracing',start);body=s[start:end]
a=body.index('  const {j,p}=cell,');b=body.index('\n }\n if(applied)');inner=body[a:b]
# In a queued cell all z planes needed by filter are known. Any missing support
# remains old radiance until full reconstruction, never a zero placeholder.
new='''const liveZ93=new Uint8Array(gz317),liveQueuedZ93=new Uint8Array(nz313),liveQueue93=[];
const liveOwner93=tx92;let liveCursor93=0,liveFrame93=0,liveClosed93=false;
const at=[nx313,ny313,nz313],g=[gx317,gy317,gz317],origin=[-2.5,0,-3.04],span=[5,2.65,5.9];
const axis=(q,k)=>Math.max(0,Math.min(g[k]-1,q/(at[k]-1)*g[k]-.5));
function scheduleLive93(){if(!liveFrame93&&!liveClosed93&&liveCursor93<liveQueue93.length)liveFrame93=requestAnimationFrame(drainLive93);}
function drainLive93(){
 liveFrame93=0;if(liveClosed93||liveOwner93!==tx92||!ddgiValid115())return;
 const begin=performance.now();let applied=0,attempt=0;
 const limit=frameAvg840>45?2:4;
 for(;liveCursor93<liveQueue93.length&&attempt<160&&performance.now()-begin<limit;){
  const cell=liveQueue93[liveCursor93++];attempt++;
'''+inner+'''
 }
 const cpu=performance.now()-begin,q=window.roomDDGIQueue93;
 if(q){q.previewFrames=(q.previewFrames||0)+1;q.previewAttempted=(q.previewAttempted||0)+attempt;q.previewCpuWorst=Math.max(q.previewCpuWorst||0,cpu);q.previewPending=liveQueue93.length-liveCursor93;}
 if(applied){blendTarget360=null;visibility313.needsUpdate=dirUpload346.needsUpdate=true;ddgiMark115('daylight',applied);}
 scheduleLive93();
}
function publishLiveDay115(part){
 if(!ddgiValid115()||local358||liveClosed93||liveOwner93!==tx92)return;
 const stride=gx317*gy317*3,lo=part.zStart*stride,hi=part.zEnd*stride;
 probes317.set(part.rgb,lo);moments346.set(part.mom,lo);liveKnown115.fill(1,lo/3,hi/3);liveZ93.fill(1,part.zStart,part.zEnd);
 const eye=camera.position.toArray(),cells=[];
 for(let z=0;z<nz313;z++){
  if(liveQueuedZ93[z])continue;
  const q=axis(z,2),lo=Math.floor(q),hi=Math.min(gz317-1,lo+Number(q-lo>1e-8));
  let ready=true;for(let k=Math.max(0,lo-1);k<=Math.min(gz317-1,hi+1);k++)if(!liveZ93[k]){ready=false;break;}if(!ready)continue;
  liveQueuedZ93[z]=1;
  for(let y=0;y<ny313;y++)for(let x=0;x<nx313;x++){const j=x+nx313*(y+ny313*z),p=[origin[0]+span[0]*x/(nx313-1),origin[1]+span[1]*y/(ny313-1),origin[2]+span[2]*z/(nz313-1)];cells.push({j,x,y,z,p,rank:p.reduce((a,v,k)=>a+(v-eye[k])**2,0)});}
 }
 cells.sort((a,b)=>a.rank-b.rank);liveQueue93.push(...cells);const q=window.roomDDGIQueue93;if(q)q.previewPendingMax=Math.max(q.previewPendingMax||0,liveQueue93.length-liveCursor93);
 scheduleLive93();
}
function stopLive93(){liveClosed93=true;if(liveFrame93)cancelAnimationFrame(liveFrame93);liveFrame93=0;liveQueue93.length=0;}

'''
s=s[:start]+new+s[end:]
a='window.roomLightingProgress800.stage="filtering";window.roomLightingProgress800.done=0;window.roomLightingProgress800.total=gx317*gy317*gz317;\n// Trilinear reconstruction';b='stopLive93();'+a;assert s.count(a)==1;s=s.replace(a,b)
# Worker rejects / stale leaves function, requestAnimationFrame closure checks owner;
# one scheduled callback terminates without mutating field if owner changed.
pathlib.Path(sys.argv[2]).write_text(s)
