"""Load lace texture only after its existing embedded image is declared,
keep both top pillows leaning on the wall as well as supported by sofa."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='0ee29e0cdf5f1d0c9dfe23925b8d375aa9e51aeccd7a10c2069d2707606e03cf'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:35','version:"9.1-dev",stage:36')
rep('grouped-geometry91-stage35-visual-responsive-gi|','grouped-geometry91-stage36-reference-responsive-gi|')
# Actual stage34 runtime returned one 404 for newlace referenced before its
# late image declaration. Initialize with original lace, then install the
# exact newlace image once declared (already an approved embedded asset).
rep("const lace112=mat(0xece7da,.91,0,'newlace');","const lace112=mat(0xece7da,.91,0,'lace');")
rep("// Preserve reference-positioned folded cloth behind the figurine.","""const runner113=dresser.children.find(o=>o.name==='Dresser scalloped lace runner');if(runner113){const m=mat(0xece7da,.91,0,'newlace');m.map.wrapS=m.map.wrapT=T.ClampToEdgeWrapping;m.side=T.DoubleSide;runner113.material=m;}
// Preserve reference-positioned folded cloth behind the figurine.""")
# Real pillows touch the wall behind sofa, not only top of the backrest.
rep('sewnPillow520(-2.24,0,z,.16,.40,.45,m)','sewnPillow520(-2.295,0,z,.16,.40,.45,m)')
# Accurate canceled timer value; a stale scene job is not a longer result.
rep("window.roomLightingProgress800.stage='stale';window.roomLightingProgress800.stale=true;retryAfter860=0;","window.roomLightingProgress800.stage='stale';window.roomLightingProgress800.stale=true;window.roomLightingProgress800.elapsedMs=Math.round(performance.now()-started809);window.roomLightingProgress800.hiddenMs=Math.round(window.roomGIElapsed113().hiddenMs);retryAfter860=0;")
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
