"""Guarded TEST11 hard materials. Uses approved base maps and procedural texture-only code."""
from pathlib import Path
import hashlib,sys,re
src,dst=map(Path,sys.argv[1:3]);raw=src.read_bytes();s=raw.decode();original=s
expected='f7a32b89d6a56e9be665d6daa70fa958d6a040067eb845430aeb7b363aed2560'
assert hashlib.sha256(raw).hexdigest()==expected
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b)
# Give the physical floor its own PBR material before existing GI registration.
rep("box(0,-.06,0,5.0,.12,5.7,wood);box(0,.006,0,4.65,.025,5.2,mat(0xffffff,.95,0,'rug2',3,3));", "const floorMat129=wood.clone();floorMat129.map=wood.map.clone();const floor129=box(0,-.06,0,5.0,.12,5.7,floorMat129);floor129.name='Room hard laminate floor';box(0,.006,0,4.65,.025,5.2,mat(0xffffff,.95,0,'rug2',3,3));")
# Dedicated physical material identities before original GI registration;
# only radiator/sill material bindings change, not positions, geometry or flags.
a='// 3.77: radiator with individual pressed sections and collector pipes.'
b='let curtain=new T.MeshStandardMaterial({color:0xfff7eb,transparent:true,opacity:.48,side:T.DoubleSide,depthWrite:false});'
assert s.count(a)==s.count(b)==1
lo=s.index(a);hi=s.index(b,lo);block=s[lo:hi]
assert block.count('white')==6,block.count('white')
block=re.sub(r'\bwhite\b','radEnamel129',block)
block=block.replace('const radiator377=group(0,0,-2.67);','const radEnamel129=white.clone();radEnamel129.userData.roomHardKind129="radiatorEnamel";const radiator377=group(0,0,-2.67);')
s=s[:lo]+block+s[hi:]
rep('const sill123=rounded(0,.84,-2.67,2.8,.08,.57,pvc261,scene,.012);','const sillMat129=pvc261.clone();sillMat129.userData.roomHardKind129="sill";const sill123=rounded(0,.84,-2.67,2.8,.08,.57,sillMat129,scene,.012);')
rep('rounded(0,.825,-2.389,2.80,.046,.026,pvc261,scene,.009)','rounded(0,.825,-2.389,2.80,.046,.026,sillMat129,scene,.009)')
rep('rounded(0,.791,-2.43,2.70,.022,.07,pvc261,scene,.004)','rounded(0,.791,-2.43,2.70,.022,.07,sillMat129,scene,.004)')
rep('const trim380=mat(0x795b43,.77), seam380=mat(0x514638,.85);','const trim380=mat(0x795b43,.77), seam380=mat(0x514638,.85);trim380.userData.roomHardKind129="skirting";seam380.userData.roomHardKind129="skirtingEdge";')
# Preserve the actual dark edge strip on the existing round tabletop. Three
# CylinderGeometry groups: 0 lateral band, 1/2 caps; no geometry changed.
rep("const paleOak=mat(0xe4d5be,.78,0,'lightwood');\nfor(const o of table.children){if(o.geometry?.type==='CylinderGeometry'&&o.geometry.parameters.radiusTop>.1 || o.geometry.type==='TorusGeometry')o.material=paleOak;}\nmesh(new T.CylinderGeometry(.225,.225,.025,72),paleOak,0,.045,0,table);", "const paleOak=mat(0xe4d5be,.78,0,'lightwood');const tableEdge129=mat(0x39291e,.52);tableEdge129.userData.roomHardKind129='tableEdge';\nfor(const o of table.children){if(o.geometry?.type==='CylinderGeometry'&&o.geometry.parameters.radiusTop>.1)o.material=[tableEdge129,paleOak,paleOak];else if(o.geometry.type==='TorusGeometry')o.material=tableEdge129;}\nmesh(new T.CylinderGeometry(.225,.225,.025,72),[tableEdge129,paleOak,paleOak],0,.045,0,table);")
# Apply only after original texture promise is satisfied and before GI albedo bake/upload.
rep('async function start277(){await Promise.race([textureReady277,new Promise(resolve=>setTimeout(resolve,12000))]);prepareBounce294();','async function start277(){await Promise.race([textureReady277,new Promise(resolve=>setTimeout(resolve,12000))]);applyHardMaterials129();prepareBounce294();')
anchor='start277().catch(e=>';assert s.count(anchor)==1;s=s.replace(anchor,Path(__file__).with_name('hard129.js').read_text()+'\n'+anchor)
assert re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',s)==re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',original)
assert re.findall(r'version:"9\.1-dev",stage:\d+',s)==re.findall(r'version:"9\.1-dev",stage:\d+',original)
rep('version:"9.1-dev",stage:61','version:"9.1-dev",stage:62')
rep('grouped-geometry91-stage61-textiles132|','grouped-geometry91-stage62-hard129|')
dst.write_text(s);print(dst,hashlib.sha256(dst.read_bytes()).hexdigest())
