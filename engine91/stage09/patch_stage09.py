"""Room 9.1 stage09: use geometric normals for GI lookup and close late material coverage."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='6b8692365fbb712b2fc4465f2f03652c1e251ac987224966635295f10c2daadb'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('for(const m of interior281){const prior=m.onBeforeCompile;', '''// Install the exact same GI shader for late-created or cloned room materials.
const spatialInstalled91=new WeakSet();
function installSpatial91(m){
 if(spatialInstalled91.has(m))return false;
 spatialInstalled91.add(m);
 const prior=m.onBeforeCompile;''')
rep('vec3 wn312=normalize(inverseTransformDirection(normal,viewMatrix));', '''// A bump or normal map must not move the GI sample through room geometry.
 // Use the unperturbed mesh normal for this low-frequency transport only.
 // Three's direct/specular PBR lighting retains the perturbed material normal.
vec3 wn312=normalize(inverseTransformDirection(nonPerturbedNormal,viewMatrix));''')
rep("m.customProgramCacheKey=()=>priorKey+'|room91-aperture-support';m.needsUpdate=true;}", """m.customProgramCacheKey=()=>priorKey+'|room91-aperture-support-stable';m.needsUpdate=true;return true;}
for(const m of interior281)installSpatial91(m);
// New materials made after the initial room traversal must also receive the
// spatial irradiance. Respect outdoor ancestry, emissive/transparent effects
// and the same room bounds used for the original materials.
function collectSpatial91(root,outdoor,install=installSpatial91){
 const seen=new Set(),late=new Set();
 root.updateMatrixWorld(true);
 root.traverse(o=>{
  if(!o.isMesh)return;
  for(let a=o;a;a=a.parent)if(a===outdoor)return;
  const p=o.getWorldPosition(new T.Vector3());
  if(Math.abs(p.x)>2.65||p.z< -3.2||p.z>3.0||p.y>2.8)return;
  for(const m of Array.isArray(o.material)?o.material:[o.material]){
   if(!m?.isMeshStandardMaterial||m.transparent||m.visible===false||m.emissive?.getHex()!==0||seen.has(m))continue;
   seen.add(m);if(install(m))late.add(m);
  }
 });
 return {eligible:seen.size,late:late.size};
}""")
rep('gfxApply610();\nstart277().catch(e=>', '''// All final geometry/material fixes are now present; never wrap a shader twice.
window.roomSpatialCoverage91=collectSpatial91(scene,yard269);
gfxApply610();
start277().catch(e=>''')
rep('version:"9.1-dev",stage:8','version:"9.1-dev",stage:9')
out=Path(sys.argv[2]);out.write_text(s)
print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
