"""Current-transform, bounded motion GI preview; stable prior field and exact settled refinement remain authoritative."""
from pathlib import Path
import sys,hashlib
src,dst=map(Path,sys.argv[1:]);s=src.read_text()
assert hashlib.sha256(src.read_bytes()).hexdigest()=='aac10bda1b75610e25d7c77faf043a247066eb41070d29140e59c83705d715b0'
def unique(a):
 assert s.count(a)==1,(a,s.count(a))
 return s.index(a)
def extract(a,b):
 return s[unique(a):unique(b)]
helpers=extract('function fabricTransmission831(', 'const tris320=[],geometryLayout117=')+extract('function trace317(', 'function direction317(')+extract('function windowSample95(', "if(typeof Worker!=='undefined'&&(navigator.deviceMemory||4)>2&&(!solar118.worker||solar118.key!==solarKey118)){")
motion=Path(__file__).with_name('motion.js').read_text().replace('/*HELPERS*/',helpers)
for a,b in [('const backup36=snapshotGI36(full);','clearMotion118();const backup36=snapshotGI36(full);'),('tick348(t);tickSolar118(t);blendGI360(t);','tick348(t);tickSolar118(t);blendGI360(t);motion118(t);'),('function tick348(t){',motion+'\nfunction tick348(t){'),('version:"9.1-dev",stage:42','version:"9.1-dev",stage:43'),('grouped-geometry91-stage42-dynamic-solar|','grouped-geometry91-stage43-motion-irradiance|')]:
 unique(a);s=s.replace(a,b)
dst.write_text(s);print('candidate',dst,len(dst.read_bytes()),hashlib.sha256(dst.read_bytes()).hexdigest())
