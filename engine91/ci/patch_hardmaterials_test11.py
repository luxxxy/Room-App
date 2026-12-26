"""Guarded TEST11 hard materials. Uses approved base maps and procedural texture-only code."""
from pathlib import Path
import hashlib,sys,re
src,dst=map(Path,sys.argv[1:3]);raw=src.read_bytes();s=raw.decode();original=s
expected='66e1a4dfd93e1a8c844e21084df781a4dd85e8c9f69a0c8c679fb63b84b79958'
assert '--rebase' in sys.argv[3:] or hashlib.sha256(raw).hexdigest()==expected
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b)
# Give the physical floor its own PBR material before existing GI registration.
rep("box(0,-.06,0,5.0,.12,5.7,wood);box(0,.006,0,4.65,.025,5.2,mat(0xffffff,.95,0,'rug2',3,3));", "const floorMat129=wood.clone();floorMat129.map=wood.map.clone();const floor129=box(0,-.06,0,5.0,.12,5.7,floorMat129);floor129.name='Room hard laminate floor';box(0,.006,0,4.65,.025,5.2,mat(0xffffff,.95,0,'rug2',3,3));")
# Apply only after original texture promise is satisfied and before GI albedo bake/upload.
rep('async function start277(){await Promise.race([textureReady277,new Promise(resolve=>setTimeout(resolve,12000))]);prepareBounce294();','async function start277(){await Promise.race([textureReady277,new Promise(resolve=>setTimeout(resolve,12000))]);applyHardMaterials129();prepareBounce294();')
anchor='start277().catch(e=>';assert s.count(anchor)==1;s=s.replace(anchor,Path(__file__).with_name('hard129.js').read_text()+'\n'+anchor)
assert re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',s)==re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',original)
assert re.findall(r'version:"9\.1-dev",stage:\d+',s)==re.findall(r'version:"9\.1-dev",stage:\d+',original)
dst.write_text(s);print(dst,hashlib.sha256(dst.read_bytes()).hexdigest())
