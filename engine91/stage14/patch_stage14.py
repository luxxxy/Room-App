"""Stage14: restore plausible dark upholstery reflectance without fake emission."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='ce74e7960f90e4914918120ccaa41447e92e0d61b3c50fa8b88e73454cf49207'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:13','version:"9.1-dev",stage:14')
rep('const base418=mat(0x282320,.87), feet418=mat(0x242321,.72);','''const base418=mat(0x282320,.87), feet418=mat(0x242321,.72);
// Identify actual bed side and base explicitly, not all dark furniture.
leather.userData.roomPlainUpholstery=true;leather.userData.roomPlainReflectance94=.050;
base418.userData.roomPlainUpholstery=true;base418.userData.roomPlainReflectance94=.038;''')
rep('rounded(-1.93,.27,.28,.83,.5,2.44,dark,scene,.045);','''dark.userData.roomPlainUpholstery=true;dark.userData.roomPlainReflectance94=.038;
rounded(-1.93,.27,.28,.83,.5,2.44,dark,scene,.045);''')
rep("'grouped-geometry91-stage11-rest-veil|'","'grouped-geometry91-stage14-plain-reflectance|'")
rep('window.roomSpatialCoverage91=collectSpatial91(scene,yard269);','''// The preceding renderer audit isolated the untextured bed/sofa materials:
// mean linear albedo ~.020, nearly black screen output despite valid GI.
// Lift only their low diffuse reflectance to plausible dark-brown upholstery,
// preserving chromaticity and all photo textures. No emissive or ambient hack.
function plainUpholstery94(root){const seen=new Set(),out=[];
 root.traverse(o=>{if(!o.isMesh)return;for(const m of Array.isArray(o.material)?o.material:[o.material]){
  if(!m?.isMeshStandardMaterial||m.map||!m.userData.roomPlainUpholstery||seen.has(m))continue;seen.add(m);
  const y=.2126*m.color.r+.7152*m.color.g+.0722*m.color.b,goal=m.userData.roomPlainReflectance94;
  if(!Number.isFinite(y)||y<1e-5||!Number.isFinite(goal))continue;
  const gain=T.MathUtils.clamp(goal/y,1,3.8);m.color.multiplyScalar(gain);
  m.roughness=Math.max(m.roughness,.60);m.metalness=0;m.emissive.setRGB(0,0,0);m.emissiveIntensity=0;m.needsUpdate=true;
  out.push({original:y,corrected:.2126*m.color.r+.7152*m.color.g+.0722*m.color.b,gain});
 }});return out;}
window.roomPlainUpholstery94=plainUpholstery94(scene);
window.roomSpatialCoverage91=collectSpatial91(scene,yard269);''')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
