"""Remove a legacy late rag override that defeated the corrected dresser layout."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='13298f57868c12c3ba2a0b59ec040da861cc83795c605c5c5e956338f00450af'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:31','version:"9.1-dev",stage:32')
rep('grouped-geometry91-stage31-furniture-reference|','grouped-geometry91-stage32-furniture-reference|')
# Former package overwrote BOTH new placement and cloth geometry after the
# dresser construction, reintroducing a 29.95mm overlap with the figurine.
# Retain the already-shaped, physically-supported folded cloth behind it.
rep('rag.position.set(-.04,.905,.18);rag.rotation.y=.18;','// Preserve reference-positioned folded cloth behind the figurine.')
rep('{const g=new T.PlaneGeometry(.19,.16,40,36),p=g.attributes.position;for(let i=0;i<p.count;i++){let x=p.getX(i),z=p.getY(i);p.setXYZ(i,x,.007+.009*Math.sin(x*65+z*28)+.006*Math.cos(z*85-x*20),z);}g.computeVertexNormals();rag.geometry.dispose();rag.geometry=g;rag.material.side=T.DoubleSide;}','// Preserve reference-positioned soft folded cloth geometry and side material.')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
