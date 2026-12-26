"""Install local geometrically occluded single-bounce clock source and bound reflection-probe starvation during live GI."""
import hashlib,sys,tempfile,subprocess
from pathlib import Path
src=Path(sys.argv[1]);out=Path(sys.argv[2]);root=Path(__file__).resolve().parent
assert hashlib.sha256(src.read_bytes()).hexdigest()=='04eaa440830f11b45dbceff297caf867cbfcedb563b134db67c82d85ceb4210b'
with tempfile.TemporaryDirectory() as d:
 a=Path(d)/'clock.html'
 subprocess.run([sys.executable,str(root/'patch_clock.py'),str(src),str(a)],check=True)
 s=a.read_text()
 def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(a[:120],s.count(a),n)
  s=s.replace(a,b,n)
 rep('version:"9.1-dev",stage:40','version:"9.1-dev",stage:41')
 rep('grouped-geometry91-stage40-furniture-bvh-progressive|','grouped-geometry91-stage41-clock-return|')
 # Optional local environment probe shall not go stale forever while indirect
 # rays run, but only allow it on a healthy device at a bounded interval.
 rep('if(busy348||(gfx610.probeIdle&&(t-changed348<1100||Math.hypot(velX340,velZ340)>.025)))return;','if((busy348&&(frameAvg840>34||t-last350<Math.max(8000,gfx610.probeRefresh*1000)))||(gfx610.probeIdle&&(t-changed348<1100||Math.hypot(velX340,velZ340)>.025)))return;')
 rep("const lightKey89=[skyIndex,on,tvOn292,gfx610.lampEnergy,gfx610.tvEnergy].join('|');","const lightKey89=[skyIndex,on,tvOn292,gfx610.lampEnergy,gfx610.tvEnergy,gfx610.clockEnergy].join('|');")
 out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
