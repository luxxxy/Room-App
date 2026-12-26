"""Stage22: finish physical three-pane sky emitters; retain depth invalidation telemetry."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='875376e5ce91617324572d8f31bbd196d1eb30b2db8a94d24697622f839d09f0'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:21','version:"9.1-dev",stage:22')
# Actual window is three panes. Two samples miss the center entirely;
# give each physical pane its own shadow-aware sample. Total source energy
# remains divided among light count, with a modest calibrated daylight gain.
rep('for(const x of [-.88,.88]){const l=new T.SpotLight(0xe8efff,0,7,Math.PI*.42,.65,2);','for(const x of [-.88,0,.88]){const l=new T.SpotLight(0xe8efff,0,7,Math.PI*.42,.65,2);')
rep('(5.40/windowDiffuse309.length)*diffuseDay831','(6.20/windowDiffuse309.length)*diffuseDay831')
# Keep a durable record of actual cache-miss render calls. A poll can see
# a later cached frame before reading telemetry; never lose invalidation proof.
rep('window.roomDepthPass89.calls=r.info.render.calls-calls89;window.roomDepthPass89.excluded=hidden.length;','window.roomDepthPass89.calls=r.info.render.calls-calls89;window.roomDepthPass89.excluded=hidden.length;depthStats99.lastMissCalls=window.roomDepthPass89.calls;depthStats99.lastMissFrame=mirrorFrame534;')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
