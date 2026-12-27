import {indexedTransportPersistent93} from './indexed_transport_persistent93.mjs';
import {makeTieRefitter93} from './tie_refit93.mjs';
import {makeDependency93} from './transport_dependencies93.mjs';
import {liveDayReconstruct93} from './live_reconstruct93.mjs';
import {liveArtReconstruct93v3} from './live_art_reconstruct93_v3.mjs';
/** Build a persistent worker from the ACTUAL original trace-worker source
 * strings. Only the ray backend and sparse job index selection are replaced;
 * full deterministic samples, bounces, texture reflectance, MIS, emitters and
 * analytic optics remain the authored implementation. No reduced-ray preview.
 */
export function persistentWorkerSource93v3(daySource,artSource){
 function replace(s,a,b){if(s.split(a).length!==2)throw Error('persistent tracer anchor '+a);return s.replace(a,b);}
 const ray='const ray320=makePackedRay91(bvh320,reflect345);';
 let day=replace(daySource,ray,'const ray320=rayInjected93;');
 let art=replace(artSource,ray,'const ray320=rayInjected93;');
 day=replace(day,'i=globalIndex-zStart*gx317*gy317*3;if(++done%16','i=globalIndex-zStart*gx317*gy317*3;if(!activeJob93.slots.has(globalIndex/3))continue;activeProbe93=globalIndex/3;if(++done%16');
 art=replace(art,'i=4*(x+lx611*(y+ly611*z));\n if(++done%16','i=4*(x+lx611*(y+ly611*z));if(!activeJob93.slots.has(i/4))continue;activeProbe93=i/4;\n if(++done%16');
 const r0=daySource.indexOf(' function wrap(v,mode){'),r1=daySource.indexOf(' for(let z=zStart;z<zEnd;z++)',r0);if(r0<0||r1<0)throw Error('persistent exact reflect source');const b0=daySource.indexOf('function boundReflectance831('),b1=daySource.indexOf('function cross320(',b0);if(b0<0||b1<0)throw Error('persistent exact reflect bound source');const reflectCode=daySource.slice(b0,b1)+daySource.slice(r0,r1);
 return `
 const realSelf93=self;
 ${makeTieRefitter93.toString()}
 ${makeDependency93.toString()}
 ${liveDayReconstruct93.toString()}
 ${liveArtReconstruct93v3.toString()}
 ${indexedTransportPersistent93.toString()}
 let service93=null,dayCtx93=null,artCtx93=null,blockers93=null,expected93=null,giTexSize611=0,activeJob93=null,activeProbe93=-1,result93=null,halfDecode93=null,lastOccupancy93=null;
 const dep93=makeDependency93(),geometryBounds93=new Map(),objectMatrices93=new Map();
 function initBounds93(input){for(const g of input.geometries){const lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];for(let i=0;i<g.p.length;i++) {const k=i%3,v=g.p[i];lo[k]=Math.min(lo[k],v);hi[k]=Math.max(hi[k],v);}geometryBounds93.set(g.id,{lo,hi});}for(const o of input.objects)objectMatrices93.set(o.id,{gid:o.gid,matrix:o.matrix.slice(),solidId:o.solidId});}
 function worldBounds93(g,m){const lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];for(let z=0;z<2;z++)for(let y=0;y<2;y++)for(let x=0;x<2;x++){const a=x?g.hi[0]:g.lo[0],b=y?g.hi[1]:g.lo[1],c=z?g.hi[2]:g.lo[2];for(let k=0;k<3;k++){const v=m[k]*a+m[k+4]*b+m[k+8]*c+m[k+12];lo[k]=Math.min(lo[k],v);hi[k]=Math.max(hi[k],v);}}return {lo,hi};}
 function swept93(entries,force){const mask=new Uint32Array(dep93.words),boxes=[];if(force){dep93.fill(mask);return {mask,force:true,boxes};}for(const e of entries){const o=objectMatrices93.get(e.id),g=geometryBounds93.get(o?.gid);if(!o||!g){dep93.fill(mask);return {mask,force:true,boxes};}const a=worldBounds93(g,o.matrix),b=worldBounds93(g,e.matrix),lo=a.lo.map((v,k)=>Math.min(v,b.lo[k])),hi=a.hi.map((v,k)=>Math.max(v,b.hi[k]));if(o.solidId!==null&&o.solidId!==undefined)boxes.push({lo:lo.map(v=>v-.001),hi:hi.map(v=>v+.001)});if(!dep93.box(mask,0,lo,hi))return {mask,force:true,boxes};}return {mask,force:false,boxes};}
 function occupancy93(dirty=null){const out={},changed={day:0,art:0};for(const kind of ['day','art']){const c=kind==='day'?dayCtx93:artCtx93,total=kind==='day'?c.gx317*c.gy317*c.gz317:c.lx611*c.ly611*c.lz611,prior=lastOccupancy93?.[kind],local=!!dirty&&!dirty.force&&prior?.length===total,mask=local?prior.slice():new Uint8Array(total);for(let j=0;j<total;j++){const p=pos93(kind,c,j);if(local&&!dirty.boxes.some(b=>p.every((v,k)=>v>=b.lo[k]&&v<=b.hi[k])))continue;mask[j]=service93.validAt(p,blockers93,expected93,service93.revision);changed[kind]++;}out[kind]=mask;}return {out,changed};}

 ${reflectCode}
 function rayInjected93(p,d,max=1e9,shade=false,minHit=.003){
  if(!activeJob93)throw Error('persistent ray without job');const h=service93.ray(p,d,max,shade,minHit,activeJob93.revision),slot=activeJob93.slots.get(activeProbe93);if(slot===undefined)throw Error('persistent ray outside requested probe');
  const end=h&&typeof h==='object'&&Number.isFinite(h.t)?h.t:shade===2&&Number.isFinite(h)?h:max;
  dep93.segment(activeJob93.deps,slot*dep93.words,p,d,end);return h;
 }
 function relay93(q){if(q?.error)throw Error(q.error);if(q?.rgb||q?.lampNext374)result93=q;}
 const dayRun93=(()=>{let self={postMessage:relay93,onmessage:null};${day}\nreturn self.onmessage;})();
 const artRun93=(()=>{let self={postMessage:relay93,onmessage:null};${art}\nreturn self.onmessage;})();
 function pos93(kind,ctx,j){if(kind==='day'){const {gx317:x,gy317:y,gz317:z}=ctx;return [-2.5+5*(j%x+.5)/x,2.65*(Math.floor(j/x)%y+.5)/y,-3.04+5.9*(Math.floor(j/(x*y))+.5)/z];}const {lx611:x,ly611:y,lz611:z}=ctx;return [-2.5+5*(j%x)/(x-1),2.65*(Math.floor(j/x)%y)/(y-1),-3.04+5.9*Math.floor(j/(x*y))/(z-1)];}
 function traceJob93(q){
  if(!service93||q.revision!==service93.revision)throw Error('persistent job revision stale');
  const kind=q.kind,ctx=kind==='day'?dayCtx93:kind==='art'?artCtx93:null;if(!ctx)throw Error('persistent source kind');
  const total=kind==='day'?ctx.gx317*ctx.gy317*ctx.gz317:ctx.lx611*ctx.ly611*ctx.lz611,indices=Array.from(q.indices??[]),slots=new Map(indices.map((v,i)=>[v,i]));
  if(!indices.length||indices.length>(kind==='day'?128:64)||slots.size!==indices.length||indices.some(v=>!Number.isInteger(v)||v<0||v>=total))throw Error('persistent job bounds');
  const started=performance.now(),mask=new Uint8Array(total),valid=new Uint8Array(indices.length),deps=new Uint32Array(indices.length*dep93.words);
  for(let i=0;i<indices.length;i++)mask[indices[i]]=valid[i]=service93.validAt(pos93(kind,ctx,indices[i]),blockers93,expected93,q.revision);
  activeJob93={revision:q.revision,slots,deps};result93=null;activeProbe93=-1;
  let outA,outB;
  try{
   if(kind==='day'){
    const plane=ctx.gx317*ctx.gy317,zStart=Math.floor(Math.min(...indices)/plane),zEnd=Math.floor(Math.max(...indices)/plane)+1;
    dayRun93({data:{init:{...ctx,probeMask129:mask,regions:null,bvh320:null}}});dayRun93({data:{zStart,zEnd}});
    if(!(result93?.rgb instanceof Float32Array)||!(result93?.mom instanceof Float32Array))throw Error('persistent day result');
    outA=new Float32Array(indices.length*3);outB=new Float32Array(indices.length*3);for(let i=0;i<indices.length;i++){const j=(indices[i]-zStart*plane)*3;outA.set(result93.rgb.subarray(j,j+3),i*3);outB.set(result93.mom.subarray(j,j+3),i*3);}
   }else{
    artRun93({data:{...ctx,probeMask129:mask,bvh320:null,focus115:q.focusZ??ctx.focus115}});
    if(!(result93?.lampNext374 instanceof Float32Array)||!(result93?.tvNext376 instanceof Float32Array)||!(result93?.lampValid375 instanceof Uint8Array))throw Error('persistent artificial result');
    outA=new Float32Array(indices.length*4);outB=new Float32Array(indices.length*4);for(let i=0;i<indices.length;i++){const j=indices[i]*4;if(result93.lampValid375[indices[i]]!==valid[i])throw Error('persistent artificial occupancy mismatch');outA.set(result93.lampNext374.subarray(j,j+4),i*4);outB.set(result93.tvNext376.subarray(j,j+4),i*4);}
   }
  }finally{activeJob93=null;activeProbe93=-1;result93=null;}
  if(!outA.every(Number.isFinite)||!outB.every(Number.isFinite))throw Error('persistent nonfinite output');
  realSelf93.postMessage({type:'result',id:q.id,kind,revision:q.revision,indices,valid,deps,words:dep93.words,a:outA,b:outB,workerMs:performance.now()-started},[valid.buffer,deps.buffer,outA.buffer,outB.buffer]);
 }
 realSelf93.onmessage=e=>{const q=e.data;try{
  if(q.type==='init'){
   if(service93)throw Error('persistent duplicate init');dayCtx93=q.day;artCtx93=q.art;blockers93=q.blockers;expected93=q.expected;giTexSize611=dayCtx93.giTexSize611;if(giTexSize611!==artCtx93.giTexSize611)throw Error('persistent texture schema mismatch');
   if(q.halfDecode){if(!(q.halfDecode instanceof Float32Array)||q.halfDecode.length!==65536||q.halfDecode[0]!==0||q.halfDecode[15360]!==1||q.halfDecode[31743]!==65504)throw Error("actual half decode schema");halfDecode93=q.halfDecode;}service93=indexedTransportPersistent93(q.input,reflect345,undefined,q.limits);initBounds93(q.input);const started=performance.now(),occ=q.withOccupancy?occupancy93():null;lastOccupancy93=occ?.out??null;realSelf93.postMessage({type:'ready',id:q.id,revision:service93.revision,metrics:service93.metrics,tie:service93.tieRefitStats,valid:lastOccupancy93,occupancyChanged:occ?.changed,occupancyMs:performance.now()-started});return;
  }
  if(!service93)throw Error('persistent not initialized');
  if(q.type==='update'){
   const dirty=swept93(q.entries,!!q.dayOptics||!!q.artOptics);if(!service93.update(q.revision,q.entries)){realSelf93.postMessage({type:'rebuild',id:q.id,revision:service93.revision,tie:service93.tieRefitStats});return;}
   for(const e of q.entries)objectMatrices93.get(e.id).matrix=e.matrix.slice();if(q.dayOptics)Object.assign(dayCtx93,q.dayOptics);if(q.artOptics)Object.assign(artCtx93,q.artOptics);
   const started=performance.now(),occ=q.withOccupancy?occupancy93(dirty):null,occupancyMs=performance.now()-started;lastOccupancy93=occ?.out??null;let audit=null;if(q.qaFullOccupancy&&lastOccupancy93){const now=performance.now(),reference=occupancy93();audit={ms:performance.now()-now,mismatch:Object.keys(reference.out).reduce((n,k)=>n+reference.out[k].reduce((a,v,j)=>a+Number(v!==lastOccupancy93[k][j]),0),0)};if(audit.mismatch)throw Error('selective occupancy mismatch');}realSelf93.postMessage({type:'updated',id:q.id,revision:service93.revision,tie:service93.tieRefitStats,mask:dirty.mask,force:dirty.force,valid:lastOccupancy93,occupancyChanged:occ?.changed,occupancyMs,audit});return;
  }
  if(q.type==='trace'){traceJob93(q);return;}if(q.type==='reconstructDay'){if(q.revision!==service93.revision)throw Error('stale reconstruct');const started=performance.now(),result=liveDayReconstruct93({...q,ray:service93.ray,dep:dep93});realSelf93.postMessage({type:'reconstruct',id:q.id,revision:service93.revision,...result,workerMs:performance.now()-started});return;}if(q.type==='reconstructArt'){if(q.revision!==service93.revision||!halfDecode93)throw Error('stale or absent art reconstruction context');const started=performance.now(),result=liveArtReconstruct93v3({...q,ray:service93.ray,dep:dep93,rawHalf:true,linearOutput:true,fromHalf:v=>halfDecode93[v]});realSelf93.postMessage({type:'reconstruct',id:q.id,revision:service93.revision,...result,workerMs:performance.now()-started});return;}throw Error('persistent unknown command');
 }catch(err){realSelf93.postMessage({type:'error',id:q.id,revision:service93?.revision??null,error:String(err.stack||err)});}};
 `;
}
