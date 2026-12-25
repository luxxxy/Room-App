"""Room 9.1 stage 01: exact source-based GI geometry and visibility patch.
Input is the 9.0 APK asset. Does not publish or build APK.
"""
from pathlib import Path
import hashlib, sys

BASE_SHA = '61e29892a9eee728e0450bfcd3c89964caf34b85073c887188a436838c8c5256'
src=Path(sys.argv[1]); out=Path(sys.argv[2])
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()==BASE_SHA, 'unexpected baseline'
s=raw.decode('utf-8')
def replace_once(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b,1)
start='scene.traverse(o=>{if(!o.isMesh||!o.visible||!o.geometry?.attributes.position)return;for(let a=o;a;a=a.parent)if(a===yard269||!a.visible)return;const m=o.material;if(Array.isArray(m)||'
line=next(l for l in s.splitlines() if l.startswith(start))
collector=r'''// 9.1 stage 01: honor Three.js draw groups and drawRange, including instancing.
function collectGI91(root){
 const audit={meshes:0,groupedMeshes:0,skippedMaterials:0,instances:0,triangles:0,invalidTransforms:0};
 const info=new Map();
 function materialInfo91(m,g){
  if(!m?.isMeshStandardMaterial||m.visible===false||m.transparent||m===windowPane265||(m.userData.displayCrystal&&m.transmission>0)){audit.skippedMaterials++;return null;}
  if(info.has(m)&&(!m.map||g.attributes.uv))return info.get(m);
  const mat=material344(m),tex=m.map,data=tex&&g.attributes.uv?texture345(tex):null,base=[m.color.r,m.color.g,m.color.b].map(v=>v*(1-T.MathUtils.clamp(m.metalness||0,0,1)));
  if(data&&tex.matrixAutoUpdate)tex.updateMatrix();
  const result={mat,tex:data?tex:null,data,base};
  if(!m.map||g.attributes.uv)info.set(m,result);
  return result;
 }
 const v=new T.Vector3(),instanceMatrix=new T.Matrix4(),worldMatrix=new T.Matrix4();
 root.traverse(o=>{
  if(!o.isMesh||!o.visible||!o.geometry?.attributes.position)return;
  for(let parent=o;parent;parent=parent.parent)if(parent===yard269||!parent.visible)return;
  const g=o.geometry,a=g.attributes.position,idx=g.index,n=idx?idx.count:a.count;
  const start=Math.max(0,Math.min(n,Math.floor(g.drawRange.start||0))),end=Math.min(n,start+Math.max(0,g.drawRange.count));
  if(end-start<3)return;
  const groupList=Array.isArray(o.material)?g.groups:[{start:0,count:n,materialIndex:0}];
  const spans=[];
  for(const group of groupList){
   const lo=Math.max(start,group.start),hi=Math.min(end,group.start+group.count);
   if(hi-lo<3)continue;
   const m=Array.isArray(o.material)?o.material[group.materialIndex]:o.material;
   const mi=materialInfo91(m,g);if(mi)spans.push({lo,hi,...mi});
  }
  if(!spans.length)return;
  audit.meshes++;if(Array.isArray(o.material))audit.groupedMeshes++;
  for(let instance=0;instance<(o.isInstancedMesh?o.count:1);instance++){
   if(o.isInstancedMesh){o.getMatrixAt(instance,instanceMatrix);worldMatrix.multiplyMatrices(o.matrixWorld,instanceMatrix);}else worldMatrix.copy(o.matrixWorld);
   if(!worldMatrix.elements.every(Number.isFinite)||Math.abs(worldMatrix.determinant())<1e-15){audit.invalidTransforms++;continue;}
   audit.instances++;
   const pts=[];
   for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i).applyMatrix4(worldMatrix);pts.push([v.x,v.y,v.z]);}
   for(const span of spans)for(let i=span.lo;i+2<span.hi;i+=3){
    const p=pts[idx?idx.getX(i):i],q=pts[idx?idx.getX(i+1):i+1],r=pts[idx?idx.getX(i+2):i+2];
    if(!p||!q||!r)continue;
    const mn=p.map((v,k)=>Math.min(v,q[k],r[k])),mx=p.map((v,k)=>Math.max(v,q[k],r[k]));
    if(mn[0]<-2.7||mx[0]>2.7||mn[1]<-.1||mx[1]>2.8||mn[2]<-3.2||mx[2]>3.1)continue;
    const e=q.map((v,k)=>v-p[k]),f=r.map((v,k)=>v-p[k]),nn=[e[1]*f[2]-e[2]*f[1],e[2]*f[0]-e[0]*f[2],e[0]*f[1]-e[1]*f[0]],l=Math.hypot(...nn);
    if(!Number.isFinite(l)||l<1e-8)continue;
    const uv=span.data&&g.attributes.uv?[0,1,2].flatMap(j=>{const k=idx?idx.getX(i+j):i+j;return [g.attributes.uv.getX(k),g.attributes.uv.getY(k)];}):null;
    tris320.push({p,e,f,n:nn.map(v=>v/l),mn,mx,mat:span.mat,uv,tex:span.tex,data:span.data,base:span.base});audit.triangles++;
   }
  }
 });
 return audit;
}
window.roomGIGeometry91=collectGI91(scene);'''
replace_once(line,collector)
# A two-sided boolean ray's original forward/backward tests cover overlapping
# intervals once length is greater than 2*margin; the union is (EPS,L-EPS).
# Keep original short-segment path and precision guard for near threshold.
anchor='function visible321(o,w){'
assert anchor in s
helper=r''' // 9.1 stage 01: one two-sided segment test instead of redundant opposing BVH walks.
 function blockedSegment91(a,b,d,len,margin){
  const eps=.003;
  if(len>2*margin+1e-5)return !!ray320(a,d,len-eps);
  return !!(ray320(a,d,len-margin)||ray320(b,d.map(v=>-v),len-margin));
 }
'''
replace_once(anchor,helper+anchor)
replace_once('if(ray320(source,direction,dist-.012)||ray320(target,direction.map(v=>-v),dist-.012))continue;', 'if(blockedSegment91(source,target,direction,dist,.012))continue;')
replace_once('(ray320(p,d,step360[k]-.008)||ray320(p.map((v,a)=>v+d[a]*step360[k]),d.map(v=>-v),step360[k]-.008))?2:1', '(blockedSegment91(p,p.map((v,a)=>v+d[a]*step360[k]),d,step360[k],.008))?2:1')
# New geometry/visibility invalidates pre-9.1 baked data and slice checkpoints.
replace_once('instance-geometry90p4|','grouped-geometry91-stage01|')
replace_once('<title>Room Engine 9.0</title>','<title>Room Engine 9.1-dev</title>')
replace_once('name="room-engine-version" content="9.0"','name="room-engine-version" content="9.1-dev"')
replace_once('window.roomEngineBuild=Object.freeze({version:"8.8",package:67});','window.roomEngineBuild=Object.freeze({version:"9.1-dev",stage:1});')
out.write_text(s,encoding='utf-8')
print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
