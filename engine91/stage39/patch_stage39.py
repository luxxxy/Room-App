"""Incremental dynamic irradiance publication: current-geometry ray results are progressively published from completed worker slices, then converged by exact bilateral reconstruction."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='96c6034ceee7ded98e2fc5952bc56f0da9b016a4b5b53a0a15d6b5ff869cecd6'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:38','version:"9.1-dev",stage:39')
rep('grouped-geometry91-stage38-diffuse-return|','grouped-geometry91-stage39-progressive-irradiance|')
# Start a single per-update telemetry record; direct shadow maps remain separate.
rep('let last=performance.now(),lastStale113=-Infinity;','''let last=performance.now(),lastStale113=-Infinity;
 const ddgi115={sequence:(window.roomDDGI115?.sequence||0)+1,started:performance.now(),dayBatches:0,dayCells:0,artificialBatches:0,artificialCells:0,firstMs:null,firstSource:null,lastMs:null};window.roomDDGI115=ddgi115;
 const ddgiValid115=()=>!document.hidden&&(!daySnapshot870||daylightState832()===daySnapshot870)&&(!artificialSnapshot870||giState611()===artificialSnapshot870);
 const ddgiMark115=(source,cells)=>{if(!cells)return;const now=performance.now();if(ddgi115.firstMs===null){ddgi115.firstMs=Math.round(now-ddgi115.started);ddgi115.firstSource=source;}ddgi115.lastMs=Math.round(now-ddgi115.started);if(source==='daylight'){ddgi115.dayBatches++;ddgi115.dayCells+=cells;}else{ddgi115.artificialBatches++;ddgi115.artificialCells+=cells;}};
''')
rep('const probes317=local358?cache358.rgb.slice():new Float32Array(gx317*gy317*gz317*3), moments346=local358?cache358.mom.slice():new Float32Array(probes317.length);','''const probes317=local358?cache358.rgb.slice():new Float32Array(gx317*gy317*gz317*3), moments346=local358?cache358.mom.slice():new Float32Array(probes317.length);
const liveKnown115=new Uint8Array(gx317*gy317*gz317),liveWritten115=new Uint8Array(nx313*ny313*nz313);
const livePos115=(x,y,z)=>[-2.5+5*(x+.5)/gx317,2.65*(y+.5)/gy317,-3.04+5.9*(z+.5)/gz317];
const liveValid115=new Uint8Array(liveKnown115.length);for(let z=0;z<gz317;z++)for(let y=0;y<gy317;y++)for(let x=0;x<gx317;x++){const p=livePos115(x,y,z);liveValid115[x+gx317*(y+gy317*z)]=Number(!blockers313.some(b=>p.every((v,k)=>Math.abs(v-b[k])<b[k+3]/2)));}
const focus115=region114?region114.lo.map((v,k)=>(v+region114.hi[k])*.5):camera.position.toArray();
function publishLiveDay115(part){
 // Scene revision is checked before modifying any texture. A completed
 // slice carries traced radiance, not a screen-space or baked-colour mask.
 if(!ddgiValid115())return;
 const stride=gx317*gy317*3,lo=part.zStart*stride,hi=part.zEnd*stride;
 if(!local358){probes317.set(part.rgb,lo);moments346.set(part.mom,lo);liveKnown115.fill(1,lo/3,hi/3);}else{
  for(let z=part.zStart;z<part.zEnd;z++)for(let y=0;y<gy317;y++)for(let x=0;x<gx317;x++){if(!near358(livePos115(x,y,z)))continue;const j=x+gx317*(y+gy317*z);probes317.set(part.rgb.subarray(j*3-lo,j*3-lo+3),j*3);moments346.set(part.mom.subarray(j*3-lo,j*3-lo+3),j*3);liveKnown115[j]=1;}
 }
 // Select a contiguous, camera/motion-priority atlas patch across the newly
 // available slices. Bound render-thread reconstruction per worker message.
 const at=[nx313,ny313,nz313],g=[gx317,gy317,gz317],origin=[-2.5,0,-3.04],span=[5,2.65,5.9],cells=[];
 const axis=(q,k)=>Math.max(0,Math.min(g[k]-1,q/(at[k]-1)*g[k]-.5));
 const zmin=Math.max(0,Math.floor((part.zStart-.5)/gz317*(nz313-1))),zmax=Math.min(nz313-1,Math.ceil((part.zEnd+.5)/gz317*(nz313-1)));
 for(let z=zmin;z<=zmax;z++)for(let y=0;y<ny313;y++)for(let x=0;x<nx313;x++){const j=x+nx313*(y+ny313*z);if(liveWritten115[j])continue;const p=[origin[0]+span[0]*x/(nx313-1),origin[1]+span[1]*y/(ny313-1),origin[2]+span[2]*z/(nz313-1)];cells.push({j,x,y,z,p,rank:p.reduce((a,v,k)=>a+(v-focus115[k])**2,0)});}
 cells.sort((a,b)=>a.rank-b.rank);
 const begin=performance.now();let applied=0,attempt=0;
 for(const cell of cells){if(++attempt>512||applied>=160||performance.now()-begin>6)break;
  const {j,p}=cell,q=[axis(cell.x,0),axis(cell.y,1),axis(cell.z,2)],base=q.map(Math.floor),f=q.map((v,k)=>v-base[k]);let weight=0,rgb=[0,0,0],mom=[0,0,0],unknown=false;
  for(let dz=0;dz<2;dz++)for(let dy=0;dy<2;dy++)for(let dx=0;dx<2;dx++){const x=Math.min(gx317-1,base[0]+dx),y=Math.min(gy317-1,base[1]+dy),z=Math.min(gz317-1,base[2]+dz),k=x+gx317*(y+gy317*z),w=(dx?f[0]:1-f[0])*(dy?f[1]:1-f[1])*(dz?f[2]:1-f[2]);if(w<1e-8||!liveValid115[k])continue;if(!liveKnown115[k]){unknown=true;continue;}const src=livePos115(x,y,z),delta=p.map((v,a)=>v-src[a]),dist=Math.hypot(...delta);if(dist>.025&&blockedSegment91(src,p,delta.map(v=>v/dist),dist,.012))continue;weight+=w;for(let a=0;a<3;a++){rgb[a]+=w*probes317[k*3+a];mom[a]+=w*moments346[k*3+a];}}
  // Don't interpolate from untraced probes. The previous converged field
  // remains visible until every contributing neighbor is available.
  if(unknown||weight<.025)continue;
  const fade=T.MathUtils.smoothstep(weight,.002,.08),factor=fade/weight,energy=rgb[0]*.2126+rgb[1]*.7152+rgb[2]*.0722,ml=Math.hypot(...mom);if(ml>energy&&ml>1e-8)mom=mom.map(v=>v*energy/ml);
  const a=j*4,t=daylightReady832.value>.4?.42:.65;
  if(![...rgb,...mom,fade].every(Number.isFinite))continue;
  for(let k=0;k<3;k++){
   atlas313[a+1+k]=T.DataUtils.toHalfFloat(T.MathUtils.lerp(T.DataUtils.fromHalfFloat(atlas313[a+1+k]),Math.min(16,Math.max(0,rgb[k]*factor)),t));
   dirData346[a+k]=T.DataUtils.toHalfFloat(T.MathUtils.lerp(T.DataUtils.fromHalfFloat(dirData346[a+k]),T.MathUtils.clamp(mom[k]*factor,-16,16),t));
  }
  dirData346[a+3]=T.DataUtils.toHalfFloat(T.MathUtils.lerp(T.DataUtils.fromHalfFloat(dirData346[a+3]),fade,t));liveWritten115[j]=1;applied++;
 }
 if(applied){blendTarget360=null;visibility313.needsUpdate=dirTex346.needsUpdate=true;ddgiMark115('daylight',applied);}
}
''')
rep('for(let z=0;z<gz317;z+=step)jobs.push({zStart:z,zEnd:Math.min(gz317,z+step)});','''for(let z=0;z<gz317;z+=step)jobs.push({zStart:z,zEnd:Math.min(gz317,z+step)});
 jobs.sort((a,b)=>Math.abs(-3.04+5.9*(a.zStart+a.zEnd)/(2*gz317)-focus115[2])-Math.abs(-3.04+5.9*(b.zStart+b.zEnd)/(2*gz317)-focus115[2]));''')
rep('results.push(part886);if(checkpoint886){','results.push(part886);publishLiveDay115(part886);if(checkpoint886){')
# Publish artificial/Tv field slice as each traced slice arrives, not only
# when the entire artificial atlas is complete. Keep cold fallback until
# it obtains the exact full atlas; warm dynamic changes are immediately visible.
rep('const {bvh320,gfx610,surfaces317,blockers313,lx611,ly611,lz611,lampSamples611,giTexSize611}=e.data;','const {bvh320,gfx610,surfaces317,blockers313,lx611,ly611,lz611,lampSamples611,giTexSize611,focus115}=e.data;')
a=s.index('async function artificialWorker851()');b=s.index('if(!(await artificialWorker851()))',a);chunk=s[a:b]
old='for(let z=0;z<lz611;z++)for(let y=0;y<ly611;y++)for(let x=0;x<lx611;x++){'
assert chunk.count(old)==1
chunk=chunk.replace(old,"const order115=Array.from({length:lz611},(_,z)=>z).sort((a,b)=>Math.abs(-3.04+5.9*a/(lz611-1)-focus115)-Math.abs(-3.04+5.9*b/(lz611-1)-focus115));for(const z of order115){for(let y=0;y<ly611;y++)for(let x=0;x<lx611;x++){")
old='}\n self.postMessage({lampNext374,tvNext376,lampValid375},[lampNext374.buffer,tvNext376.buffer,lampValid375.buffer]);'
assert chunk.count(old)==1
chunk=chunk.replace(old,'''}
 const from=z*lx611*ly611*4,to=from+lx611*ly611*4,lp=lampNext374.slice(from,to),tp=tvNext376.slice(from,to);self.postMessage({zPreview115:z,lp,tp},[lp.buffer,tp.buffer]);
}
 self.postMessage({lampNext374,tvNext376,lampValid375},[lampNext374.buffer,tvNext376.buffer,lampValid375.buffer]);''')
old='worker.onmessage=e=>{if(e.data.done!==undefined)'
assert chunk.count(old)==1
chunk=chunk.replace(old,'''worker.onmessage=e=>{if(e.data.zPreview115!==undefined){heartbeat();const z=e.data.zPreview115,from=z*lx611*ly611*4,lp=e.data.lp,tp=e.data.tp;if(ddgiValid115()&&(lampReady374.value>.4||tvReady840.value>.4)&&lp?.length===lx611*ly611*4&&tp?.length===lp.length){let changed=0;for(let i=0;i<lp.length;i+=4){if(lp[i+3]<.5&&tp[i+3]<.5)continue;for(let k=0;k<4;k++){const a=from+i+k;if(Number.isFinite(lp[i+k]))lampData374[a]=T.DataUtils.toHalfFloat(T.MathUtils.lerp(T.DataUtils.fromHalfFloat(lampData374[a]),lp[i+k],.42));if(Number.isFinite(tp[i+k]))tvData376[a]=T.DataUtils.toHalfFloat(T.MathUtils.lerp(T.DataUtils.fromHalfFloat(tvData376[a]),tp[i+k],.42));}changed++;}if(changed){lampBlend375=tvBlend813=null;lampTex374.needsUpdate=tvTex376.needsUpdate=true;ddgiMark115('artificial',changed);}}return;}if(e.data.done!==undefined)''')
old='blockers313,lx611,ly611,lz611,lampSamples611,giTexSize611});'
assert chunk.count(old)==1
chunk=chunk.replace(old,'blockers313,lx611,ly611,lz611,lampSamples611,giTexSize611,focus115:region114?(region114.lo[2]+region114.hi[2])*.5:camera.position.z});')
s=s[:a]+chunk+s[b:]
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
