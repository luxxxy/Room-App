import sys,hashlib,pathlib
p=pathlib.Path(sys.argv[1]);s=p.read_text();assert hashlib.sha256(p.read_bytes()).hexdigest()=='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220'
root=pathlib.Path(__file__).parent
helper=(root/'indexed_transport_tie93.mjs').read_text().replace('export function ','function ')
def edit(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b)
edit('let cache358=null, localPass358=0;',helper+'\nlet cache358=null, localPass358=0;')
collector='''// Exact indexed input collected from the actual accepted world triangles.
// This extra representation is bounded; unsupported/cap cases retain packed path.
const idxCap93=(navigator.deviceMemory||4)<=2?0:(navigator.deviceMemory||4)>=8?64*1024*1024:48*1024*1024;
const idxLimits93=(navigator.deviceMemory||4)>=8?{maxNodes:300000,tempBytes:16*1024*1024}:{maxNodes:180000,tempBytes:8*1024*1024};
const idxInput93={enabled:idxCap93>0,reason:idxCap93>0?null:'low-memory',bytes:0,geometries:new Map(),objects:[],materials:[],matMap:new Map(),dataSeen:new Set(),roots:new Set(contactObjects114())};
function disableIndexed93(reason){idxInput93.enabled=false;idxInput93.reason=String(reason);idxInput93.geometries.clear();idxInput93.objects.length=0;idxInput93.materials.length=0;idxInput93.matMap.clear();idxInput93.dataSeen.clear();return null;}
function addIndexedBytes93(bytes){idxInput93.bytes+=bytes;if(idxInput93.bytes>idxCap93)throw Error('indexed memory cap');}
function registerIndexed93(o,g,instance,worldMatrix,n){
 if(!idxInput93.enabled)return null;
 try{
 if(n%3)throw Error('indexed non-triangle index count');
 if(!idxInput93.geometries.has(g.id)){
  const a=g.attributes.position,u=g.attributes.uv;
  const p=(!a.isInterleavedBufferAttribute&&!a.normalized&&a.itemSize===3)?a.array.slice():Float64Array.from({length:a.count*3},(_,i)=>[a.getX(Math.floor(i/3)),a.getY(Math.floor(i/3)),a.getZ(Math.floor(i/3))][i%3]);
  const uv=u?(!u.isInterleavedBufferAttribute&&!u.normalized&&u.itemSize===2?u.array.slice():Float64Array.from({length:u.count*2},(_,i)=>i%2?u.getY(Math.floor(i/2)):u.getX(Math.floor(i/2)))):null,index=g.index?g.index.array.slice():null;
  addIndexedBytes93(p.byteLength+(uv?.byteLength||0)+(index?.byteLength||0));idxInput93.geometries.set(g.id,{id:g.id,p,index,uv});
 }
 let movable=false;for(let p=o;p;p=p.parent)if(idxInput93.roots.has(p)){movable=true;break;}
 addIndexedBytes93(n/3*8+256);
 const rec={id:o.id+':'+instance,gid:g.id,matrix:worldMatrix.elements.slice(),inv:worldMatrix.clone().invert().elements.slice(),active:new Int32Array(n/3).fill(-1),tieCode:new Int32Array(n/3).fill(-1),ordinal:idxInput93.objects.length,movable};
 idxInput93.objects.push(rec);return rec;
 }catch(e){return disableIndexed93(e);}
}
function indexMaterial93(span){
 let by=idxInput93.matMap.get(span.mat);if(!by){by=new Map();idxInput93.matMap.set(span.mat,by);}
 const key=span.data&&span.tex?span.tex:null;if(by.has(key))return by.get(key);
 const tex=key?{matrix:Array.from(key.matrix.elements),wrapS:key.wrapS,wrapT:key.wrapT,flipY:key.flipY,colorSpace:key.colorSpace}:null;
 if(key&&!idxInput93.dataSeen.has(span.data)){idxInput93.dataSeen.add(span.data);addIndexedBytes93(span.data.byteLength);}
 const i=idxInput93.materials.length;idxInput93.materials.push({mat:span.mat,base:span.base,tex,data:key?span.data:null});by.set(key,i);return i;
}
function markIndexed93(rec,i,span){if(!idxInput93.enabled||!rec)return;try{if(i%3)throw Error('indexed triangle span offset');const m=indexMaterial93(span);if(rec.active[i/3]!==-1)throw Error('indexed duplicate triangle span');rec.active[i/3]=m;}catch(e){disableIndexed93(e);}}
'''
edit('const collectStart117=performance.now();window.roomGIGeometry91=collectGI91(scene);',collector+'''const collectStart117=performance.now();window.roomGIGeometry91=collectGI91(scene);''')
edit('audit.instances++;\n   const pts=[];','audit.instances++;const indexRec93=registerIndexed93(o,g,instance,worldMatrix,n);\n   const pts=[];')
edit('tris320.push({p,e:[ex,ey,ez],f:[fx,fy,fz],','markIndexed93(indexRec93,i,span);tris320.push({idxOwner93:indexRec93?.ordinal??-1,idxTri93:i/3,p,e:[ex,ey,ez],f:[fx,fy,fz],')
edit('const layoutKey117=geometryLayout117.join(";");','''const layoutKey117=geometryLayout117.join(";");
let indexedScene93=idxInput93.enabled?{geometries:Array.from(idxInput93.geometries.values()),objects:idxInput93.objects.filter(o=>o.active.some(v=>v>=0)),materials:idxInput93.materials}:null;
const indexedMeter93=window.roomIndexedTransport93={enabled:!!indexedScene93,inputBytes:idxInput93.bytes,capBytes:idxCap93,limits:idxLimits93,reason:idxInput93.reason,dayBuilds:[],artBuilds:[],dayRayStats:[],artRayStats:null,dayFallback:false,artFallback:false};
// Exact original packed ordering metadata for equal world-t ONLY. Geometry
// ray candidate traversal remains indexed, no world triangle payload copied.
function ensureIndexedTie93(packet){
 if(!indexedScene93)return false;if(indexedScene93.tieMeta)return true;
 try{const count=packet.bounds.length/6,extra=packet.bounds.byteLength+count*5;if(idxInput93.bytes+extra>idxCap93)throw Error('indexed tie metadata memory cap');
 const parent=new Int32Array(count).fill(-1),side=new Uint8Array(count),queue=[bvh320];let rank=0;
 for(let i=0;i<queue.length;i++){const node=queue[i],li=i*4;if(node.a){if(packet.links[li+2]!==rank||packet.links[li+3]!==node.a.length||node.a.length>16||i>=0x08000000)throw Error('indexed tie leaf order');
  for(let j=0;j<node.a.length;j++){const t=node.a[j],o=idxInput93.objects[t.idxOwner93],k=t.idxTri93;if(!o||!Number.isInteger(k)||o.active[k]<0||o.tieCode[k]!==-1)throw Error('indexed tie accepted triangle membership');o.tieCode[k]=i*16+j;rank++;}
 }else{if(node.left){const c=queue.length;if(packet.links[li]!==c)throw Error('indexed tie left order');parent[c]=i;side[c]=0;queue.push(node.left);}if(node.right){const c=queue.length;if(packet.links[li+1]!==c)throw Error('indexed tie right order');parent[c]=i;side[c]=1;queue.push(node.right);}}}
 if(queue.length!==count||rank!==packet.triangles||indexedScene93.objects.some(o=>o.active.some((v,i)=>v>=0&&o.tieCode[i]<0)))throw Error('indexed tie coverage');
 addIndexedBytes93(extra);indexedScene93.tieMeta={bounds:packet.bounds,parent,side};indexedMeter93.tieBytes=extra;indexedMeter93.inputBytes=idxInput93.bytes;return true;
 }catch(e){indexedMeter93.enabled=false;indexedMeter93.reason=String(e);indexedScene93=null;disableIndexed93(e);return false;}
}
''')
edit('''async function daylightWorker850(){
 if(typeof Worker==='undefined')return false;
 const workers=[],timers=[];let url,poolFailed888=false;
 try{
 const packed91=await getTransportPacket91();
 const source=`let scene;self.onmessage''','''async function daylightWorker850(forcePacked93=false){
 if(typeof Worker==='undefined')return false;
 const workers=[],timers=[];let url,poolFailed888=false;
 let useIndexed93=!!indexedScene93&&!forcePacked93;const started93=performance.now();
 try{
 const packed91=await getTransportPacket91();if(useIndexed93&&!ensureIndexedTie93(packed91)){useIndexed93=false;indexedMeter93.dayFallback=true;}indexedMeter93.dayMode=useIndexed93?'indexed':'packed';
 const source=`let scene,indexed93=null;self.onmessage''')
edit('giTexSize611,zStart,zEnd,regions}={...scene,...e.data};','giTexSize611,zStart,zEnd,regions,indexedInput93,indexedLimits93}={...scene,...e.data};')
edit('${makePackedRay91.toString()} const ray320=makePackedRay91(bvh320,reflect345); ${trace317.toString()} ${direction317.toString()} ${visible321.toString()} ${windowSample95.toString()}', '${makePackedRay91.toString()} ${indexedTransport93.toString()} if(indexedInput93&&!indexed93){indexed93=indexedTransport93(indexedInput93,reflect345,undefined,indexedLimits93);self.postMessage({indexed93:indexed93.metrics});}const ray320=indexed93?indexed93.ray:makePackedRay91(bvh320,reflect345); ${trace317.toString()} ${direction317.toString()} ${visible321.toString()} ${windowSample95.toString()}')
edit('const payload={bvh320:packed91,gfx610:{giSamples:', 'const payload={bvh320:useIndexed93?null:packed91,indexedInput93:useIndexed93?indexedScene93:null,indexedLimits93:idxLimits93,gfx610:{giSamples:')
edit('const checkpointKey886=JSON.stringify([signature850,gx317,gy317,gz317,step,payload.gfx610]);','const checkpointKey886=JSON.stringify([signature850,gx317,gy317,gz317,step,payload.gfx610,useIndexed93?"indexed-tie93":"packed93"]);')
edit('if(!job||!initialized92)throw Error(\'GI worker unexpected result\');if(e.data.done!==undefined)', 'if(!job||!initialized92)throw Error(\'GI worker unexpected result\');if(e.data.indexed93){indexedMeter93.dayBuilds.push(e.data.indexed93);return;}if(e.data.done!==undefined)')
edit('window.roomGIWorker850={active:true,workers:activeCount889,local:local358};return true;', 'window.roomGIWorker850={active:true,workers:activeCount889,local:local358};indexedMeter93.dayMs=performance.now()-started93;return true;')
edit('}catch(e){if(e.roomGIStale113)throw e;window.roomGIWorker850={active:false,error:String(e)};', '}catch(e){if(e.roomGIStale113)throw e;if(useIndexed93)indexedMeter93.dayError=String(e);window.roomGIWorker850={active:false,error:String(e)};')
edit('if(!(await daylightWorker850())){','let dayWorkerOK93=await daylightWorker850();if(!dayWorkerOK93&&indexedScene93){indexedMeter93.dayFallback=true;dayWorkerOK93=await daylightWorker850(true);}if(!dayWorkerOK93){')
edit('''async function artificialWorker851(){
 if(typeof Worker==='undefined')return false;
 let worker,url,timer;
 try{
 const packed91=await getTransportPacket91();''','''async function artificialWorker851(forcePacked93=false){
 if(typeof Worker==='undefined')return false;
 let worker,url,timer;let useIndexed93=!!indexedScene93&&!forcePacked93;const started93=performance.now();
 try{
 const packed91=await getTransportPacket91();if(useIndexed93&&!ensureIndexedTie93(packed91)){useIndexed93=false;indexedMeter93.artFallback=true;}indexedMeter93.artMode=useIndexed93?'indexed':'packed';''')
edit('giTexSize611,focus115}=e.data;','giTexSize611,focus115,indexedInput93,indexedLimits93}=e.data;')
edit('${makePackedRay91.toString()} const ray320=makePackedRay91(bvh320,reflect345); ${trace317.toString()} ${direction317.toString()} ${visible321.toString()} ${windowContains95.toString()}', '${makePackedRay91.toString()} ${indexedTransport93.toString()} const indexed93=indexedInput93?indexedTransport93(indexedInput93,reflect345,undefined,indexedLimits93):null;if(indexed93)self.postMessage({indexed93:indexed93.metrics});const ray320=indexed93?indexed93.ray:makePackedRay91(bvh320,reflect345); ${trace317.toString()} ${direction317.toString()} ${visible321.toString()} ${windowContains95.toString()}')
edit('if(owner92!==tx92||!worker||worker.onmessage==null)return;if(e.data.zPreview115!==undefined)', 'if(owner92!==tx92||!worker||worker.onmessage==null)return;if(e.data.indexed93){heartbeat();indexedMeter93.artBuilds.push(e.data.indexed93);return;}if(e.data.zPreview115!==undefined)')
edit('worker.postMessage({bvh320:packed91,gfx610:{giBounces:', 'worker.postMessage({bvh320:useIndexed93?null:packed91,indexedInput93:useIndexed93?indexedScene93:null,indexedLimits93:idxLimits93,gfx610:{giBounces:')
edit('lampValid375.set(result.lampValid375);window.roomLightingProgress800.done=lampValid375.length;return true;', 'lampValid375.set(result.lampValid375);window.roomLightingProgress800.done=lampValid375.length;indexedMeter93.artMs=performance.now()-started93;return true;')
edit("}catch(e){if(e.roomGIStale113)throw e;console.warn('Artificial GI worker fallback',e);", "}catch(e){if(e.roomGIStale113)throw e;if(useIndexed93)indexedMeter93.artError=String(e);console.warn('Artificial GI worker fallback',e);")
edit('if(!(await artificialWorker851())){','let artWorkerOK93=await artificialWorker851();if(!artWorkerOK93&&indexedScene93){indexedMeter93.artFallback=true;artWorkerOK93=await artificialWorker851(true);}if(!artWorkerOK93){')
# Cumulative hit diagnostics per indexed worker (no field mutation).
edit('self.postMessage({zStart,zEnd,rgb,mom},[rgb.buffer,mom.buffer]);','self.postMessage({zStart,zEnd,rgb,mom,rayStats93:indexed93?{...indexed93.stats}:null},[rgb.buffer,mom.buffer]);')
edit('const part886={zStart,zEnd,rgb:e.data.rgb,mom:e.data.mom};','const part886={zStart,zEnd,rgb:e.data.rgb,mom:e.data.mom};if(e.data.rayStats93)indexedMeter93.dayRayStats.push({zStart,zEnd,...e.data.rayStats93});')
edit('self.postMessage({lampNext374,tvNext376,lampValid375},[lampNext374.buffer,tvNext376.buffer,lampValid375.buffer]);','self.postMessage({lampNext374,tvNext376,lampValid375,rayStats93:indexed93?{...indexed93.stats}:null},[lampNext374.buffer,tvNext376.buffer,lampValid375.buffer]);')
edit('lampValid375.set(result.lampValid375);window.roomLightingProgress800.done=lampValid375.length;indexedMeter93.artMs','lampValid375.set(result.lampValid375);indexedMeter93.artRayStats=result.rayStats93??null;window.roomLightingProgress800.done=lampValid375.length;indexedMeter93.artMs')
pathlib.Path(sys.argv[2]).write_text(s)
