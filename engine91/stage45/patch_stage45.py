"""Combine current-transform worker-probe preview and measured equivalent renderer optimizations."""
from pathlib import Path
import sys,hashlib,tempfile,subprocess
src=Path(sys.argv[1]);out=Path(sys.argv[2]);root=Path(__file__).resolve().parent
assert hashlib.sha256(src.read_bytes()).hexdigest()=='5839c846d8b62caa8da850d169b77a483a1e3e55a1c3245a205900a3cd7697ce'
with tempfile.TemporaryDirectory() as d:
 a=Path(d)/'motion.html';b=Path(d)/'render.html'
 subprocess.run([sys.executable,str(root/'motion_worker.py'),str(src),str(a)],check=True)
 subprocess.run([sys.executable,str(root/'renderopt.py'),str(a),str(b)],check=True)
 s=b.read_text()
 def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(a[:120],s.count(a),n)
  s=s.replace(a,b,n)
 rep('version:"9.1-dev",stage:44','version:"9.1-dev",stage:45')
 rep('grouped-geometry91-stage44-source-health|','grouped-geometry91-stage45-motion-worker-renderopt|')
 rep('ddgi:!!window.roomDDGI115,motion:!!window.roomMotion118','ddgi:!!window.roomDDGI115,motion:!!window.roomMotion118,motionSupported:typeof Worker!==\'undefined\'&&(navigator.deviceMemory||4)>2,motionWorker:!!window.roomMotion118?.ready,motionError:window.roomMotion118?.error||\'\',motionGeometryBytes:window.roomMotion118?.geometryBytes||0')
 out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
