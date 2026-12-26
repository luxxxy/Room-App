"""Stage23: valid reflection projection and reversible exact render-only instancing."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='e7e76f224cdb13aba9d7bedd5d470a569e08649fbbf228eb002aa13925bf59f9'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:22','version:"9.1-dev",stage:23')
# Cached planar projection is valid only on its captured frustum. Sampling
# clamped texture borders projects dark bands across the white ceiling during
# camera pans. The original lit material is present beneath both overlays.
rep('function ceiling284(){', '''
// Reject invalid/camera-behind projected reflection coordinates; ease only
// the optional reflection overlay into the actual lit surface at its border.
function reflectionValidity103(material){
 const old=material.fragmentShader;
 const sample='vec4 base = texture2DProj( tDiffuse, vUv );';
 if(!old.includes(sample))throw new Error('Reflector shader changed');
 material.fragmentShader=old.replace(sample,`float w103=vUv.w;
 vec2 p103=vUv.xy/max(w103,0.00001);
 float margin103=min(min(p103.x,p103.y),min(1.0-p103.x,1.0-p103.y));
 float valid103=step(0.00001,w103)*smoothstep(0.0,0.025,margin103);
 vec4 base=texture2D(tDiffuse,clamp(p103,vec2(0.001),vec2(0.999)));`)
 .replace('#include <tonemapping_fragment>','gl_FragColor.a *= valid103;\\n#include <tonemapping_fragment>');
 material.needsUpdate=true;
}
reflectionValidity103(mirror284.material);
function ceiling284(){''')
rep('tvReflect292.renderOrder=2;scene.add(tvReflect292);','reflectionValidity103(tvReflect292.material);tvReflect292.renderOrder=2;scene.add(tvReflect292);')
# Enlarge the cached reflection field of view of only low-opacity overlays.
# Render into the same target; do not modify the main camera or lighting.
rep('render701.apply(this,args);lastFrame45=mirrorFrame534;', '''if(!primary&&rateGuard103(ref,cam)){
   const wide103=ref.userData.overlayCamera103??=(new T.PerspectiveCamera());
   wide103.copy(cam,false);wide103.matrixWorld.copy(cam.matrixWorld);wide103.matrixWorldInverse.copy(cam.matrixWorldInverse);
   wide103.projectionMatrix.copy(cam.projectionMatrix);
   wide103.projectionMatrix.elements[0]*=.82;wide103.projectionMatrix.elements[5]*=.82;
   wide103.projectionMatrixInverse.copy(wide103.projectionMatrix).invert();
   render701.call(this,renderer,sc,wide103,...args.slice(3));
  }else render701.apply(this,args);
  lastFrame45=mirrorFrame534;''')
rep('function auxiliaryReflectionDue91(kind,rate,now,state,cameraMatrix,projectionMatrix,sceneKey,revision){','function rateGuard103(ref,cam){return (ref===mirror284||ref===tvReflect292)&&cam.isPerspectiveCamera&&!cam.view?.enabled;}\nfunction auxiliaryReflectionDue91(kind,rate,now,state,cameraMatrix,projectionMatrix,sceneKey,revision){')
# Fixed-price equivalent batches of identical existing geometry. The original
# nodes stay present and are used for GI, collision, picking and material edits.
# No batch stays visible outside the synchronous renderer call.
rep('gfxApply610();\nstart277().catch', '''
const rigidBatches103=[],batchAudit103={groups:0,meshes:0,nominalSaved:0,lastGroups:0,lastSaved:0,frames:0};
function batchEligible103(o){
 const g=o.geometry,m=o.material,proto=T.Object3D.prototype;
 return o.isMesh&&!o.isInstancedMesh&&!o.isSkinnedMesh&&!o.isReflector&&o.visible&&o.parent&&o.children.length===0&&
  g?.attributes.position&&!Object.keys(g.morphAttributes).length&&Object.values(g.attributes).every(a=>a.usage===T.StaticDrawUsage&&!a.isInterleavedBufferAttribute)&&
  m?.isMeshStandardMaterial&&m.visible!==false&&!m.transparent&&m.alphaTest===0&&m.depthWrite&&!m.displacementMap&&!m.clippingPlanes&&
  !o.customDepthMaterial&&!o.customDistanceMaterial&&o.onBeforeRender===proto.onBeforeRender&&o.onAfterRender===proto.onAfterRender&&
  o.onBeforeShadow===proto.onBeforeShadow&&o.onAfterShadow===proto.onAfterShadow&&o.frustumCulled&&o.matrixAutoUpdate;
}
function prepareRigidBatches103(){
 const groups=new Map();
 scene.traverse(o=>{
  if(!batchEligible103(o))return;
  const key=[o.parent.id,o.geometry.id,o.material.id,o.layers.mask,o.renderOrder,+o.castShadow,+o.receiveShadow].join('/');
  const list=groups.get(key)||[];list.push(o);groups.set(key,list);
 });
 for(const list of groups.values()){
  if(list.length<3)continue;
  const first=list[0],parent=first.parent,g=first.geometry,m=first.material;
  const batch=new T.InstancedMesh(g,m,list.length);
  batch.name='Room render-only exact batch';batch.visible=false;batch.raycast=()=>{};
  batch.castShadow=first.castShadow;batch.receiveShadow=first.receiveShadow;batch.layers.mask=first.layers.mask;batch.renderOrder=first.renderOrder;
  const transforms=[];let valid=true;
  for(let i=0;i<list.length;i++){
   const o=list[i];o.updateMatrix();
   if(o.matrix.determinant()<=0||!o.matrix.elements.every(Number.isFinite)){valid=false;break;}
   transforms.push(o.matrix.elements.slice());batch.setMatrixAt(i,o.matrix);
  }
  if(!valid){batch.dispose();continue;}
  batch.instanceMatrix.needsUpdate=true;batch.computeBoundingSphere();batch.computeBoundingBox();
  rigidBatches103.push({list,parent,g,m,batch,transforms,cast:first.castShadow,receive:first.receiveShadow,order:first.renderOrder,layers:first.layers.mask});
  batchAudit103.groups++;batchAudit103.meshes+=list.length;batchAudit103.nominalSaved+=list.length-1;
 }
 window.roomRigidBatches103=()=>({...batchAudit103});
}
let renderNest103=0,batchesEnabled103=true;
function withRigidBatches103(draw){
 if(!batchesEnabled103)return draw();
 if(renderNest103++)try{return draw();}finally{renderNest103--;}
 const used=[];
 try{
  for(const entry of rigidBatches103){
   const {list,parent,g,m,batch,transforms,cast,receive,order,layers}=entry;
   if(!parent.visible||m.visible===false||m.transparent||m.alphaTest!==0||!m.depthWrite)continue;
   let valid=true;
   for(let i=0;i<list.length;i++){
    const o=list[i];
    if(!batchEligible103(o)||o.parent!==parent||o.geometry!==g||o.material!==m||o.castShadow!==cast||o.receiveShadow!==receive||o.layers.mask!==layers||o.renderOrder!==order){valid=false;break;}
    o.updateMatrix();if(o.matrix.elements.some((v,j)=>v!==transforms[i][j])){valid=false;break;}
   }
   if(!valid)continue;
   // Maintain the exact original object- and material-side shadow flags.
   for(const o of list)o.visible=false;
   parent.add(batch);batch.visible=true;used.push(entry);
  }
  batchAudit103.lastGroups=used.length;batchAudit103.lastSaved=used.reduce((n,e)=>n+e.list.length-1,0);batchAudit103.frames++;
  return draw();
 }finally{
  for(const {list,batch,parent} of used){batch.visible=false;parent.remove(batch);for(const o of list)o.visible=true;}
  renderNest103--;
 }
}
prepareRigidBatches103();
const renderBase103=r.render;
r.render=function(sc,cam){return sc===scene?withRigidBatches103(()=>renderBase103.call(this,sc,cam)):renderBase103.call(this,sc,cam);};
gfxApply610();
start277().catch''')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
