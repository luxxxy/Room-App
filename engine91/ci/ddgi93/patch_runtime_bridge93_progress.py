"""Experimental feature-flagged integration. Exact semantic source only.
Default disabled; ?ddgiRuntime93=1 activates. Keeps old tx92 and all
contact/visibility/solar passes. Never stamps release/cache metadata.
"""
import argparse,hashlib,re
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('output');p.add_argument('--expected-sha');p.add_argument('--enable-runtime',action='store_true');a=p.parse_args()
raw=Path(a.input).read_bytes();sha=hashlib.sha256(raw).hexdigest()
allowed={'aee2cce2b08fd927b98bb5c9aafee2867e10349fb67e75d601021699201598c8','64f3cb62890e6d02a20dd2047807544623e0b385a3950c46354bfedad8f1f409'}
assert sha in allowed or a.expected_sha==sha,'exact source required'
s=raw.decode();root=Path(__file__).parent
def edit(old,new,count=1):
 global s
 assert s.count(old)==count,(old[:90],s.count(old))
 s=s.replace(old,new)
modules=['transport_dependencies93.mjs','tie_refit93.mjs','indexed_transport_persistent93.mjs','indexed_identity93.mjs','live_probe_queue93_v3.mjs','live_reconstruct93.mjs','live_art_reconstruct93_v3.mjs','persistent_worker_factory93_v3.mjs','persistent_ddgi_runtime93_wait.mjs','live_atlas_bridge93.mjs']
helper='\n'.join(re.sub(r'^import .*?;\n','',(root/f).read_text(),flags=re.M).replace('export async function ','async function ').replace('export function ','function ') for f in modules)
bridge=r'''
// Experimental continuous exact DDGI, disabled by default until device QA.
const liveEnabled93=new URLSearchParams(location.search).get('ddgiRuntime93')==='1'&&typeof Worker!=='undefined'&&(navigator.deviceMemory||4)>2;
let liveCandidate93=null,liveRuntime93=null,liveBridge93=null,liveStarting93=false,liveRuntimeRecords93=null,liveRuntimeIdentity93=null,liveMaterials93=null,liveLayout93=null,liveConfig93=null,liveEpoch93=-1,liveLastState93=null,liveLastOptics93='',liveSnapshot93=null,liveLastMatrixChange93=-Infinity;
const liveStats93={enabled:liveEnabled93,dayReuse:0,artReuse:0,starts:0,fallbacks:0,error:null,uploads:0,movingUploads:0,movingPreviewUploads:0,tickMs:0,ticks:0};
function liveConfigKey93(){return JSON.stringify([gfx610.giGrid,gfx610.giSamples,gfx610.giBounces,gfx610.giAlbedoSize,atlasScale611,lampScale611,textureDetail611(),geometryDetail611(),Number(gfx610.giAdaptiveSampling),gfx610.horizonSteps,propSignature134()]);}
function liveOptics93(){updateWindowGlass140();const v=veilTransportBounds91(cloth);return {veil350:{min:{x:v.min.x,y:v.min.y,z:v.min.z},max:{x:v.max.x,y:v.max.y,z:v.max.z}},veilZ350:(v.min.z+v.max.z)*.5,glassPlanes140:glassPlanes140.map(a=>a.slice()),cloth:{scale:{x:cloth.scale.x},position:{x:cloth.position.x}},curtain:{opacity:curtain.opacity}};}
function liveAdmitted93(m){return !!(m?.isMeshStandardMaterial&&m.visible!==false&&!m.transparent&&m!==windowPane265&&!((m.userData.displayCrystal||m.userData.windowCrystal123)&&m.transmission>0));}
function liveTexMeta93(t){if(!t)return null;if(t.matrixAutoUpdate)t.updateMatrix();return [t.id,Array.from(t.matrix.elements),t.wrapS,t.wrapT,t.flipY,t.colorSpace];}
function liveMeshSchema93(o){const m=Array.isArray(o.material)?o.material:[o.material],g=o.geometry;let visible=true;for(let p=o;p;p=p.parent)if(!p.visible)visible=false;return JSON.stringify([g?.id,g?.attributes?.position?.version,g?.attributes?.uv?.version,g?.index?.version,visible,g?.drawRange?.start,g?.drawRange?.count,g?.groups?.map(x=>[x.start,x.count,x.materialIndex]),m.map(x=>liveAdmitted93(x)?[x.id,x.metalness,x.color.r,x.color.g,x.color.b,liveTexMeta93(x.map)]:null)]);}
const liveBytesEqual93=(a,b)=>a===b||!!(a&&b&&a.length===b.length&&a.every((v,i)=>v===b[i]));
function liveMaterialKey93(m,mi){return m.id+':'+(mi.data&&mi.tex?mi.tex.id:'none');}
function liveMaterialRecord93(m,mi,size){return {m,map:m.map,version:m.map?.version??null,mat:mi.mat.slice(),base:mi.base.slice(),meta:liveTexMeta93(mi.tex),data:mi.data,size};}
function liveCompareMaterial93(old,m,mi){return !!old&&old.m===m&&JSON.stringify(old.mat)===JSON.stringify(mi.mat)&&JSON.stringify(old.base)===JSON.stringify(mi.base)&&JSON.stringify(old.meta)===JSON.stringify(liveTexMeta93(mi.tex))&&liveBytesEqual93(old.data,mi.data);}
function verifyLiveMaterial93(m,mi){if(!liveRuntime93||!liveMaterials93)return;const old=liveMaterials93.get(liveMaterialKey93(m,mi));if(!liveCompareMaterial93(old,m,mi))liveFallback93('actual transport material identity changed: '+m.id);else old.version=m.map?.version??null;}
function liveCheckTextureVersions93(){if(!liveMaterials93)return;const dataCache=new Map();for(const d of liveMaterials93.values()){const m=d.m,t=m.map,base=[m.color.r,m.color.g,m.color.b].map(v=>v*(1-T.MathUtils.clamp(m.metalness||0,0,1)));if(!liveAdmitted93(m)||t!==d.map||base.some((v,k)=>!Object.is(v,d.base[k]))||d.data&&JSON.stringify(liveTexMeta93(t))!==JSON.stringify(d.meta))throw Error('Live DDGI transport material changed: '+m.id);if(!t||t.version===d.version)continue;const c=m.color.clone();sampleAlbedo294(m,c);const diffuse=1-T.MathUtils.clamp(m.metalness||0,0,1),v=[c.r,c.g,c.b].map(x=>Number.isFinite(x)?x*diffuse:.3*diffuse),peak=Math.max(0,...v),scale=peak>.92?.92/peak:1,mat=v.map(x=>Math.max(0,x)*scale);let data=null;if(d.data){if(!dataCache.has(t))dataCache.set(t,readGiPixels114(t,d.size));data=dataCache.get(t);}if(JSON.stringify(mat)!==JSON.stringify(d.mat)||d.data&&!liveBytesEqual93(d.data,data))throw Error('Live DDGI texture reflectance bytes changed: '+m.id);d.version=t.version;}}

function liveCaptureSnapshot93(force=false){if(!liveRuntimeRecords93||liveConfig93!==liveConfigKey93()||liveEpoch93!==context92)throw Error('Live DDGI config or context changed');const key=state348(),optics=liveOptics93(),opticsKey=JSON.stringify(optics);
 const checkAll=force||key!==liveLastState93||opticsKey!==liveLastOptics93;liveCheckTextureVersions93();const records=[];let changed=false;scene.updateMatrixWorld(true);
 for(const a of liveRuntimeRecords93){if(!checkAll&&!a.movable)continue;const o=a.objectRef;if(checkAll&&liveMeshSchema93(o)!==a.schema){const before=JSON.parse(a.schema),after=JSON.parse(liveMeshSchema93(o)),diff=before.map((v,k)=>JSON.stringify(v)!==JSON.stringify(after[k])?k:-1).filter(k=>k>=0);throw Error('Live DDGI transport mesh schema changed: '+o.id+' fields '+diff.join(',')+' '+o.name);}let w=o.matrixWorld;if(o.isInstancedMesh){const m=new T.Matrix4();o.getMatrixAt(a.instance,m);w=new T.Matrix4().multiplyMatrices(o.matrixWorld,m);}const matrix=w.elements.slice(),inv=w.clone().invert().elements.slice();const differs=a.matrix.some((v,i)=>!Object.is(v,matrix[i]));if(differs&&!a.movable)throw Error('Live DDGI static transform changed');changed||=differs;a.matrix=matrix;a.inv=inv;if(a.movable)records.push({id:a.id,gid:a.gid,movable:true,matrix,inv});}
 if(!changed&&!checkAll&&liveSnapshot93)return liveSnapshot93;if(changed||opticsKey!==liveLastOptics93)liveLastMatrixChange93=performance.now();liveLastState93=key;liveLastOptics93=opticsKey;
 return liveSnapshot93={identity:liveRuntimeIdentity93,opticsKey,dayOptics:optics,records};
}
function liveFallback93(reason){if(liveRuntime93){const q=liveRuntime93;liveRuntime93=null;q.dispose();}liveBridge93?.clear();liveBridge93=null;liveRuntimeRecords93=null;liveMaterials93=null;liveLayout93=null;liveSnapshot93=null;liveCandidate93=null;liveStarting93=false;liveStats93.fallbacks++;liveStats93.error=String(reason);clearMotion118();}
function stopLegacyMotion93(){clearMotion118();const m=motion118;if(m.worker){m.worker.onmessage=m.worker.onerror=null;m.worker.terminate();m.worker=null;}m.job=null;m.records=[];stats118.ready=false;}
async function liveStart93(){const c=liveCandidate93;if(liveStarting93||liveRuntime93||!c||busy348||blendTarget360||lampBlend375||tvBlend813)return;
 liveCandidate93=null;if(c.geometry!==state348()||c.config!==liveConfigKey93()||!current92())return;liveStarting93=true;stopLegacyMotion93();
 try{liveRuntimeIdentity93=c.identity;liveMaterials93=c.transportMaterials;liveLayout93=c.layout;liveConfig93=c.config;liveEpoch93=context92;liveRuntimeRecords93=c.records;liveLastState93=null;liveLastOptics93='';liveSnapshot93=null;const snapshot=liveCaptureSnapshot93(true);
 liveBridge93=liveAtlasBridge93({atlas:atlas313,dir:dirData346,lamp:lampData374,tv:tvData376,upload:({day,art})=>{if(day){visibility313.needsUpdate=true;dirUpload346.needsUpdate=true;}if(art){lampTex374.needsUpdate=true;tvTex376.needsUpdate=true;}liveStats93.uploads++;}});
 const runtime=await createPersistentDDGI93({input:c.input,identity:c.identity,daySource:c.daySource,artSource:c.artSource,day:c.day,art:c.art,atlasDims:[nx313,ny313,nz313],blockers:blockers313,expected:['bed','sofa','displayCabinet','wardrobe','wardrobe','dresser'],half:{toHalf:T.DataUtils.toHalfFloat,fromHalf:T.DataUtils.fromHalfFloat},initialSnapshot:snapshot,hidden:()=>document.hidden||context714.isContextLost(),onCurrent:e=>liveBridge93?.enqueue(e),onPreview:e=>liveBridge93?.enqueue(e),onFallback:e=>liveFallback93(e)});
 if(context92!==liveEpoch93||!liveBridge93){runtime.dispose();throw Error('Live DDGI initialization stale');}liveRuntime93=runtime;liveStats93.starts++;liveStats93.error=null;clearMotion118();
 }catch(e){liveFallback93(e);}finally{liveStarting93=false;}
}
function tickLive93(t){if(!liveEnabled93)return false;if(!liveRuntime93){if(liveCandidate93&&!busy348&&!liveStarting93)void liveStart93();return liveStarting93;}
 const start=performance.now();try{const snapshot=liveCaptureSnapshot93();const moving=performance.now()-liveLastMatrixChange93<125,prior=liveBridge93.status().flushedPreview;liveRuntime93.tick(snapshot,camera.position.toArray(),moving);const n=liveBridge93.flush(!busy348&&!blendTarget360&&!lampBlend375&&!tvBlend813);if(moving){liveStats93.movingUploads+=n;liveStats93.movingPreviewUploads+=liveBridge93.status().flushedPreview-prior;}liveStats93.tickMs+=performance.now()-start;liveStats93.ticks++;return true;}catch(e){liveFallback93(e);return false;}
}
function liveExactRaw93(kind,mask){if(!liveRuntime93)return null;try{const snapshot=liveCaptureSnapshot93();liveRuntime93.tick(snapshot,camera.position.toArray(),false);const q=liveRuntime93.rawSnapshot(kind);if(!q||q.identity!==liveRuntimeIdentity93||q.opticsKey!==snapshot.opticsKey)return null;const f=q.fields[kind];if(!f||f.valid.length!==mask.length||f.valid.some((v,i)=>v!==mask[i]))return null;liveStats93[kind==='day'?'dayReuse':'artReuse']++;return f;}catch(e){liveFallback93(e);return null;}}
async function liveExactRawWait93(kind,mask,valid,stallLimit=8000,totalLimit=120000){if(!valid())throw Object.assign(Error('stale live transport wait'),{roomGIStale113:true});let f=liveExactRaw93(kind,mask);if(f||!liveRuntime93)return f;const started=window.roomGIElapsed113().foregroundMs;let lastProgress=started,lastReady=-1,lastRevision=-1;while(liveRuntime93){const now=window.roomGIElapsed113().foregroundMs;if(now-started>=totalLimit)break;if(!valid())throw Object.assign(Error('stale live transport wait'),{roomGIStale113:true});if(!document.hidden){const status=liveRuntime93.status(),p=status.raw?.[kind];if(p){if(status.revision!==lastRevision||p.ready>lastReady){lastRevision=status.revision;lastReady=p.ready;lastProgress=now;}window.roomLightingProgress800.done=p.ready;window.roomLightingProgress800.total=p.total;}f=liveExactRaw93(kind,mask);if(f)return f;if(now-lastProgress>=stallLimit)break;}await new Promise(r=>setTimeout(r,40));}return null;}
window.roomLiveDDGI93=()=>({...liveStats93,runtime:liveRuntime93?.status()??null,bridge:liveBridge93?.status()??null,starting:liveStarting93,retained:!!liveRuntime93&&!current92()});
'''
edit('let cache358=null, localPass358=0;',helper+'\n'+bridge+'\nlet cache358=null, localPass358=0;')
collector=r'''
const idxCap93=liveEnabled93&&!liveRuntime93&&!liveStarting93?((navigator.deviceMemory||4)>=8?64:48)*1024*1024:0;
const idxInput93={enabled:idxCap93>0,bytes:0,geometry:idxCap93?state348():null,config:idxCap93?liveConfigKey93():null,geometries:new Map(),objects:[],materials:[],matMap:new Map(),dataSeen:new Set(),transportMaterials:new Map(),roots:new Set(idxCap93?contactObjects114():[])};
const liveCapture93={daySource:null,artSource:null,day:null,art:null};
function disableIndexed93(e){idxInput93.enabled=false;idxInput93.geometries.clear();idxInput93.objects.length=0;idxInput93.materials.length=0;idxInput93.matMap.clear();idxInput93.dataSeen.clear();if(idxCap93)liveStats93.error=String(e);return null;}
function addIndexedBytes93(n){idxInput93.bytes+=n;if(idxInput93.bytes>idxCap93)throw Error('live indexed input memory cap');}
function registerIndexed93(o,g,instance,worldMatrix,n,family,solidId,wardId){if(!idxInput93.enabled)return null;try{if(n%3)throw Error('indexed non-triangle index count');if(!idxInput93.geometries.has(g.id)){const a=g.attributes.position,u=g.attributes.uv,p=(!a.isInterleavedBufferAttribute&&!a.normalized&&a.itemSize===3)?a.array.slice():Float64Array.from({length:a.count*3},(_,i)=>[a.getX(Math.floor(i/3)),a.getY(Math.floor(i/3)),a.getZ(Math.floor(i/3))][i%3]),uv=u?(!u.isInterleavedBufferAttribute&&!u.normalized&&u.itemSize===2?u.array.slice():Float64Array.from({length:u.count*2},(_,i)=>i%2?u.getY(Math.floor(i/2)):u.getX(Math.floor(i/2)))):null,index=g.index?g.index.array.slice():null;addIndexedBytes93(p.byteLength+(uv?.byteLength||0)+(index?.byteLength||0));idxInput93.geometries.set(g.id,{id:g.id,p,index,uv});}
 let movable=false;for(let p=o;p;p=p.parent)if(idxInput93.roots.has(p)){movable=true;break;}addIndexedBytes93(n/3*8+256);
 const rec={id:o.id+':'+instance,gid:g.id,matrix:worldMatrix.elements.slice(),inv:worldMatrix.clone().invert().elements.slice(),active:new Int32Array(n/3).fill(-1),tieCode:new Int32Array(n/3).fill(-1),ordinal:idxInput93.objects.length,objectRef:o,instance,movable,family,solidId,wardId,schema:liveMeshSchema93(o)};
 idxInput93.objects.push(rec);return rec;}catch(e){return disableIndexed93(e);}}
function indexMaterial93(span){let by=idxInput93.matMap.get(span.mat);if(!by){by=new Map();idxInput93.matMap.set(span.mat,by);}const key=span.data&&span.tex?span.tex:null;if(by.has(key))return by.get(key);const tex=key?{matrix:Array.from(key.matrix.elements),wrapS:key.wrapS,wrapT:key.wrapT,flipY:key.flipY,colorSpace:key.colorSpace}:null;if(key&&!idxInput93.dataSeen.has(span.data)){idxInput93.dataSeen.add(span.data);addIndexedBytes93(span.data.byteLength);}const i=idxInput93.materials.length;idxInput93.materials.push({mat:span.mat,base:span.base,tex,data:key?span.data:null});by.set(key,i);return i;}
function markIndexed93(rec,i,span){if(!idxInput93.enabled||!rec)return;try{if(i%3||rec.active[i/3]!==-1)throw Error('indexed ambiguous triangle span');rec.active[i/3]=indexMaterial93(span);}catch(e){disableIndexed93(e);}}
async function stageLiveCandidate93(){if(!idxInput93.enabled||liveRuntime93||liveStarting93||!liveCapture93.daySource||!liveCapture93.artSource||idxInput93.geometry!==state348()||idxInput93.config!==liveConfigKey93())return;try{
 const queue=[bvh320],parents=[-1],sides=[0],boundArray=[];let triangles=0;
 for(let i=0;i<queue.length;i++){const node=queue[i];boundArray.push(...node.mn,...node.mx);if(node.a){if(node.a.length>8)throw Error('reference tie leaf count');for(let j=0;j<node.a.length;j++){const t=node.a[j],o=idxInput93.objects[t.idxOwner93],k=t.idxTri93;if(!o||!Number.isInteger(k)||o.active[k]<0||o.tieCode[k]!==-1)throw Error('reference accepted tie membership');o.tieCode[k]=i*16+j;triangles++;}}else{if(node.left){parents.push(i);sides.push(0);queue.push(node.left);}if(node.right){parents.push(i);sides.push(1);queue.push(node.right);}}}
 addIndexedBytes93(boundArray.length*8+parents.length*5);const ref={bounds:Float64Array.from(boundArray),parent:Int32Array.from(parents),side:Uint8Array.from(sides),baselineCost:topologyCache117?.baselineCost??null,triangles};
 const objects=idxInput93.objects.filter(o=>o.active.some(v=>v>=0)),input={geometries:Array.from(idxInput93.geometries.values()),objects:objects.map(({objectRef,instance,schema,...o})=>o),materials:idxInput93.materials,tieMeta:ref};
 const ident=await indexedIdentity93(input,{schema:'solid151-indexed-world-tie',tags:objects.map(o=>[o.id,o.family,o.solidId,o.wardId])},yield323);if(!ident||idxInput93.geometry!==state348()||idxInput93.config!==liveConfigKey93())return;
 const records=objects.map(({id,gid,matrix,inv,movable,objectRef,instance,schema})=>({id,gid,matrix,inv,movable,objectRef,instance,schema}));
 liveCandidate93={...liveCapture93,geometry:idxInput93.geometry,config:idxInput93.config,identity:ident.identity,input,records,transportMaterials:idxInput93.transportMaterials,layout:geometryLayout117.join(';')};liveStats93.inputBytes=idxInput93.bytes;
 }catch(e){disableIndexed93(e);}
}
'''
edit('const collectStart117=performance.now();window.roomGIGeometry91=collectGI91(scene);',collector+'\nconst collectStart117=performance.now();window.roomGIGeometry91=collectGI91(scene);')
edit('const result={mat,tex:data?tex:null,data,base};','const result={mat,tex:data?tex:null,data,base};if(idxInput93.enabled)idxInput93.transportMaterials.set(liveMaterialKey93(m,result),liveMaterialRecord93(m,result,giTexSize611));if(liveRuntime93)verifyLiveMaterial93(m,result);')
edit('const layoutKey117=geometryLayout117.join(";");','const layoutKey117=geometryLayout117.join(";");if(liveRuntime93&&liveLayout93!==layoutKey117)liveFallback93("actual transport layout changed");')

edit('audit.instances++;\n   const pts=[];','audit.instances++;const indexRec93=idxInput93.enabled?registerIndexed93(o,g,instance,worldMatrix,n,family151,solidID151,ward129?o.id:null):null;\n   const pts=[];')
edit('base:span.base});audit.triangles++;','base:span.base});if(idxInput93.enabled&&indexRec93){markIndexed93(indexRec93,i,span);if(idxInput93.enabled){const t=tris320[tris320.length-1];t.idxOwner93=indexRec93.ordinal;t.idxTri93=i/3;}}audit.triangles++;')
edit('async function daylightWorker850(){\n if(typeof Worker===\'undefined\')return false;',"""async function daylightWorker850(){
 if(!local358){const f=await liveExactRawWait93('day',liveValid115,()=>!daySnapshot870||daylightState832()===daySnapshot870);if(f&&f.a.length===probes317.length&&f.b.length===moments346.length){probes317.set(f.a);moments346.set(f.b);window.roomLightingProgress800.done=liveValid115.length;window.roomGIWorker850={active:true,workers:1,local:false,liveReuse93:true};return true;}}
 if(typeof Worker==='undefined')return false;""")
edit('const progress=new Array(count).fill(0), stride=gx317*gy317*3;','if(idxInput93.enabled){liveCapture93.daySource=source;liveCapture93.day={...payload,bvh320:null,regions:null};}const progress=new Array(count).fill(0), stride=gx317*gy317*3;')
edit('async function artificialWorker851(){\n if(typeof Worker===\'undefined\')return false;',"""async function artificialWorker851(){
 const f=await liveExactRawWait93('art',lampMask129,()=>!artificialSnapshot870||giState611()===artificialSnapshot870);if(f&&f.a.length===lampNext374.length&&f.b.length===tvNext376.length){for(let i=0;i<lampNext374.length;i++){lampNext374[i]=T.DataUtils.toHalfFloat(f.a[i]);tvNext376[i]=T.DataUtils.toHalfFloat(f.b[i]);}lampValid375.set(f.valid);window.roomLightingProgress800.done=lampValid375.length;return true;}
 if(typeof Worker==='undefined')return false;""")
old='worker.postMessage({bvh320:packed91,gfx610:{giBounces:gfx610.giBounces,giAdaptiveSampling:gfx610.giAdaptiveSampling},surfaces317,probeMask129:lampMask129,lx611,ly611,lz611,lampSamples611,giTexSize611,focus115:region114?(region114.lo[2]+region114.hi[2])*.5:camera.position.z});'
new='const p93={bvh320:packed91,gfx610:{giBounces:gfx610.giBounces,giAdaptiveSampling:gfx610.giAdaptiveSampling},surfaces317,probeMask129:lampMask129,lx611,ly611,lz611,lampSamples611,giTexSize611,focus115:region114?(region114.lo[2]+region114.hi[2])*.5:camera.position.z};if(idxInput93.enabled){liveCapture93.artSource=source;liveCapture93.art={...p93,bvh320:null};}worker.postMessage(p93);'
edit(old,new)
edit('lampValid375.set(result.lampValid375);window.roomLightingProgress800.done=lampValid375.length;return true;','lampValid375.set(result.lampValid375);window.roomLightingProgress800.done=lampValid375.length;await stageLiveCandidate93();return true;')
edit('blendGI360(t);motion118(t);updateLamp375(t);','blendGI360(t);if(!tickLive93(t))motion118(t);updateLamp375(t);')

edit("const valid=current92();\n if(!busy348&&valid","const valid=current92();\n if(!valid&&liveRuntime93){const q=liveRuntime93.status(),d=Object.values(q.output),total=d.reduce((a,x)=>a+x.total,0),dirty=d.reduce((a,x)=>a+x.dirty,0);return {stage:'live93',done:total-dirty,total,retained:dirty,transportCurrent:q.current,legacyStage:p.stage};}\n if(!busy348&&valid")
edit("if(status92[p.stage]){window.roomBakePercent881=","if(p.stage==='live93'){const percent=p.total?Math.min(99,Math.floor(100*p.done/p.total)):0;window.roomBakePercent881=percent;e.textContent=p.transportCurrent?'GI: DDGI актуально · обновляются контакт и видимость':'GI: DDGI в движении · актуально '+p.done+'/'+p.total+' · остальное сохранено';return;}\n if(status92[p.stage]){window.roomBakePercent881=")

# A complete warm cache already restores the final textures; collect the same
# compact geometry during the required solar setup, then build exact worker
# templates/contexts without re-running the legacy day/art transport.
def template_for(fn):
 a=s.index('async function '+fn+'(){');start=s.index('const source=',a)+len('const source=');end=s.index(';\n url=URL.createObjectURL(new Blob([source]',start);return s[start:end]
day_template=template_for('daylightWorker850');art_template=template_for('artificialWorker851')
sp0=s.index('function sphere318(sample){');sp1=s.index('\nwindow.roomLightingProgress800.total=',sp0);sphere=s[sp0:sp1]
warm_sources="""
function liveWarmSources93(){
 if(!idxInput93.enabled)return;
 updateWindowGlass140();const grid611=T.MathUtils.clamp(gfx610.giGrid/100,.5,2),gx317=Math.round(16*grid611),gy317=Math.round(10*grid611),gz317=Math.round(18*grid611),lampSamples611=Math.max(32,Math.round(24*gfx610.giSamples));
 """+sphere+"""
 liveCapture93.daySource="""+day_template+""";
 liveCapture93.artSource="""+art_template+""";
 liveCapture93.day={bvh320:null,gfx610:{giSamples:gfx610.giSamples,giBounces:gfx610.giBounces,giAdaptiveSampling:gfx610.giAdaptiveSampling},veil350:{min:{x:veil350.min.x,y:veil350.min.y,z:veil350.min.z},max:{x:veil350.max.x,y:veil350.max.y,z:veil350.max.z}},veilZ350,glassPlanes140,cloth:{scale:{x:cloth.scale.x},position:{x:cloth.position.x}},curtain:{opacity:curtain.opacity},surfaces317,probeMask129:null,gx317,gy317,gz317,giTexSize611,regions:null};
 liveCapture93.art={bvh320:null,gfx610:{giBounces:gfx610.giBounces,giAdaptiveSampling:gfx610.giAdaptiveSampling},surfaces317,probeMask129:null,lx611,ly611,lz611,lampSamples611,giTexSize611,focus115:camera.position.z};
}
"""
plain_guard="if(typeof Worker==='undefined'||(navigator.deviceMemory||4)<=2||(solar118.worker&&solar118.key===solarKey118))return;"
plain_new="if(typeof Worker==='undefined'||(navigator.deviceMemory||4)<=2||(solar118.worker&&solar118.key===solarKey118&&(!liveEnabled93||liveRuntime93||liveStarting93)))return;"
local_guard="if((localMatches154()||typeof Worker==='undefined'||(navigator.deviceMemory||4)<3)&&(typeof Worker==='undefined'||(navigator.deviceMemory||4)<=2||(solar118.worker&&solar118.key===solarKey118)))return;"
local_new="if((localMatches154()||typeof Worker==='undefined'||(navigator.deviceMemory||4)<3)&&(typeof Worker==='undefined'||(navigator.deviceMemory||4)<=2||(solar118.worker&&solar118.key===solarKey118&&(!liveEnabled93||liveRuntime93||liveStarting93))))return;"
if s.count(plain_guard)==1:
 edit(plain_guard,plain_new)
 edit('if(solarRestore118){window.roomLightingProgress800=solarRestore118;return;}',
  warm_sources+'\nif(solarRestore118){if(idxInput93.enabled){liveWarmSources93();await stageLiveCandidate93();}window.roomLightingProgress800=solarRestore118;return;}')
elif s.count(local_guard)==1:
 edit(local_guard,local_new)
 edit('if(solarRestore118){await bakeLocal154();window.roomLightingProgress800=solarRestore118;return;}',
  warm_sources+'\nif(solarRestore118){await bakeLocal154();if(idxInput93.enabled){liveWarmSources93();await stageLiveCandidate93();}window.roomLightingProgress800=solarRestore118;return;}')
else:raise AssertionError('unsupported exact warm-cache guard')
if a.enable_runtime:edit("new URLSearchParams(location.search).get('ddgiRuntime93')==='1'","new URLSearchParams(location.search).get('ddgiRuntime93')!=='0'")
Path(a.output).write_text(s);print(hashlib.sha256(Path(a.output).read_bytes()).hexdigest())
