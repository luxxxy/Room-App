// Runtime-only exact batching after material/UV assignments. Original meshes
// and geometry references remain unchanged for GI, raycasts and interactions.
// Existing valid stage77 groups are retained verbatim. Additional groups are
// compact, same-parent, same-material and byte-identical static primitives;
// changed instance or buffer identity/version immediately falls back.
const lateBatch137={applied:false,oldGroups:0,retained:0,retired:0,added:0,pairGroups:0,equivalentGroups:0,extraNominalSaved:0,groupsNow:0,validationPasses:0,probeScopes:0,nestedRenderBypasses:0,failure:null};
const lateShapeKeys137=new WeakMap();
function shapeParts137(g){
 const names=Object.keys(g.attributes).sort(),parts=[];
 for(const n of names)parts.push([n,g.attributes[n]]);
 if(g.index)parts.push(['@index',g.index]);
 return parts;
}
function shapeFingerprint137(g){
 let v=lateShapeKeys137.get(g);if(v)return v;
 const parts=shapeParts137(g);
 if(parts.some(([,a])=>!a.array||a.isInterleavedBufferAttribute||a.usage!==T.StaticDrawUsage))return null;
 const meta=[g.type,g.drawRange.start,g.drawRange.count,g.groups.map(q=>[q.start,q.count,q.materialIndex]),parts.map(([n,a])=>[n,a.itemSize,a.normalized,a.gpuType??null,a.array.constructor.name,a.array.length,a.usage])];
 // Fast shortlist hash only; exact full-byte comparison follows every match.
 let h=2166136261;
 for(const [,a] of parts){
  const u=new Uint8Array(a.array.buffer,a.array.byteOffset,a.array.byteLength),n=u.length,step=Math.max(1,Math.floor(n/64));
  for(let i=0;i<n;i+=step)h=Math.imul(h^u[i],16777619)>>>0;
  if(n)h=Math.imul(h^u[n-1],16777619)>>>0;
 }
 v=JSON.stringify(meta)+'|'+h;lateShapeKeys137.set(g,v);return v;
}
function shapeEqual137(a,b){
 if(a===b)return true;
 const key=shapeFingerprint137(a);if(!key||key!==shapeFingerprint137(b))return false;
 const aa=shapeParts137(a),bb=shapeParts137(b);if(aa.length!==bb.length)return false;
 for(let i=0;i<aa.length;i++){
  const [n,x]=aa[i],[m,y]=bb[i];if(n!==m||x.array.constructor!==y.array.constructor||x.array.byteLength!==y.array.byteLength)return false;
  const u=new Uint8Array(x.array.buffer,x.array.byteOffset,x.array.byteLength),v=new Uint8Array(y.array.buffer,y.array.byteOffset,y.array.byteLength);
  for(let j=0;j<u.length;j++)if(u[j]!==v[j])return false;
 }
 return true;
}
function shapeSnapshot137(g){
 return {g,attrs:Object.entries(g.attributes).map(([n,a])=>[n,a,a.array,a.version,a.count,a.itemSize,a.normalized,a.usage,a.gpuType]),index:g.index?[g.index,g.index.array,g.index.version,g.index.count,g.index.usage]:null,groups:g.groups.map(q=>[q.start,q.count,q.materialIndex]),range:[g.drawRange.start,g.drawRange.count]};
}
function stillShape137(s){
 const g=s.g;
 if(g.drawRange.start!==s.range[0]||g.drawRange.count!==s.range[1]||g.groups.length!==s.groups.length||Object.keys(g.attributes).length!==s.attrs.length||Object.keys(g.morphAttributes).length)return false;
 for(let j=0;j<s.groups.length;j++){const q=g.groups[j],a=s.groups[j];if(q.start!==a[0]||q.count!==a[1]||q.materialIndex!==a[2])return false;}
 for(const [n,a,array,version,count,itemSize,normalized,usage,gpuType] of s.attrs)if(g.attributes[n]!==a||a.array!==array||a.version!==version||a.count!==count||a.itemSize!==itemSize||a.normalized!==normalized||a.usage!==usage||a.gpuType!==gpuType)return false;
 const i=g.index,b=s.index;
 return b?(i===b[0]&&i.array===b[1]&&i.version===b[2]&&i.count===b[3]&&i.usage===b[4]):!i;
}
function entryStill137(entry){
 const {list,parent,g,m,transforms,cast,receive,order,layers}=entry;
 if(!parent.visible||m.visible===false||m.transparent||m.alphaTest!==0||!m.depthWrite)return false;
 for(let i=0;i<list.length;i++){
  const o=list[i],shape=entry.shapes137?.[i];
  if(!batchEligible103(o)||o.parent!==parent||o.geometry!==(shape?.g||g)||o.material!==m||o.castShadow!==cast||o.receiveShadow!==receive||o.layers.mask!==layers||o.renderOrder!==order)return false;
  if(shape&&(!stillShape137(shape)||m.onBeforeRender!==T.Material.prototype.onBeforeRender))return false;
  o.updateMatrix();if(o.matrix.elements.some((v,j)=>v!==transforms[i][j]))return false;
 }
 return true;
}
function prepareLateRigidBatches137(){
 if(lateBatch137.applied)return;
 const old=rigidBatches103.slice(),keep=[],used=new Set(),pending=[],groups=new Map();
 lateBatch137.oldGroups=old.length;
 try{
  // Preserve every currently valid original group; no old rendered group is
  // repartitioned merely to increase the nominal number of saved calls.
  for(const entry of old)if(entryStill137(entry)){keep.push(entry);for(const o of entry.list)used.add(o);}
  scene.updateMatrixWorld(true);
  scene.traverse(o=>{
   if(used.has(o)||!batchEligible103(o))return;
   const g=o.geometry,m=o.material;
   // Restricted to immutable primitive geometries and default material
   // render callback; custom geometry retains its prior path.
   if(!['BoxGeometry','RoundedBoxGeometry','SphereGeometry','CylinderGeometry','ConeGeometry','TorusGeometry','RingGeometry','PlaneGeometry'].includes(g.type)||m.onBeforeRender!==T.Material.prototype.onBeforeRender)return;
   const shape=shapeFingerprint137(g);if(!shape)return;
   o.updateMatrix();if(o.matrix.determinant()<=0||!o.matrix.elements.every(Number.isFinite))return;
   if(!g.boundingSphere)g.computeBoundingSphere();const b=g.boundingSphere;if(!b||!Number.isFinite(b.radius))return;
   const center=b.center.clone().applyMatrix4(o.matrixWorld),scale=new T.Vector3().setFromMatrixScale(o.matrixWorld),radius=b.radius*Math.max(scale.x,scale.y,scale.z);
   if(!Number.isFinite(radius)||!center.toArray().every(Number.isFinite))return;
   const key=[o.parent.id,m.id,o.layers.mask,o.renderOrder,+o.castShadow,+o.receiveShadow,shape].join('/');
   const bucket=groups.get(key)||[];let c=bucket.find(q=>shapeEqual137(q.g,g)&&q.items.every(x=>x.center.distanceTo(center)<=Math.max(.18,Math.min(.85,3*(x.radius+radius)))));
   if(!c){c={g,items:[]};bucket.push(c);groups.set(key,bucket);}
   c.items.push({o,center,radius});
  });
  for(const bucket of groups.values())for(const c of bucket){
   if(c.items.length<2)continue;
   const list=c.items.map(x=>x.o),first=list[0],parent=first.parent,g=c.g,m=first.material;
   const batch=new T.InstancedMesh(g,m,list.length);
   batch.name='Room render-only exact late batch';batch.visible=false;batch.raycast=()=>{};batch.castShadow=first.castShadow;batch.receiveShadow=first.receiveShadow;batch.layers.mask=first.layers.mask;batch.renderOrder=first.renderOrder;
   const transforms=[],shapes137=[];
   for(let i=0;i<list.length;i++){const o=list[i];transforms.push(o.matrix.elements.slice());shapes137.push(shapeSnapshot137(o.geometry));batch.setMatrixAt(i,o.matrix);}
   batch.instanceMatrix.needsUpdate=true;batch.computeBoundingSphere();batch.computeBoundingBox();
   pending.push({list,parent,g,m,batch,transforms,shapes137,cast:first.castShadow,receive:first.receiveShadow,order:first.renderOrder,layers:first.layers.mask});
  }
  // Atomic registry commit. Disposing only detached render-only instance
  // objects never disposes shared scene geometry or materials.
  const retired=old.filter(e=>!keep.includes(e));
  for(const e of retired)e.batch.dispose();
  rigidBatches103.splice(0,rigidBatches103.length,...keep,...pending);
  batchAudit103.groups=rigidBatches103.length;batchAudit103.meshes=rigidBatches103.reduce((n,e)=>n+e.list.length,0);batchAudit103.nominalSaved=rigidBatches103.reduce((n,e)=>n+e.list.length-1,0);
  lateBatch137.retained=keep.length;lateBatch137.retired=retired.length;lateBatch137.added=pending.length;lateBatch137.pairGroups=pending.filter(e=>e.list.length===2).length;lateBatch137.equivalentGroups=pending.filter(e=>e.list.some(o=>o.geometry!==e.g)).length;lateBatch137.extraNominalSaved=pending.reduce((n,e)=>n+e.list.length-1,0);lateBatch137.groupsNow=rigidBatches103.length;lateBatch137.applied=true;
 }catch(e){for(const x of pending)x.batch.dispose();lateBatch137.failure=String(e);console.warn('Late exact batching fallback',e);}
}
window.roomLateBatch137=()=>({...lateBatch137});
