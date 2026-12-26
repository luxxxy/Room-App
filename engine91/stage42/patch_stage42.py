"""Install direction-dependent source GI while keeping the main exact cached field and tracking the supplementary worker separately."""
import hashlib,sys,tempfile,subprocess
from pathlib import Path
src=Path(sys.argv[1]);out=Path(sys.argv[2]);root=Path(__file__).resolve().parent
assert hashlib.sha256(src.read_bytes()).hexdigest()=='e40ccfe899145b2dcfc712f2cb6a8ef6ccdfcfe2653881881bbb456072338dfd'
with tempfile.TemporaryDirectory() as d:
 a=Path(d)/'solar.html'
 subprocess.run([sys.executable,str(root/'solar_patch.py'),str(src),str(a)],check=True)
 s=a.read_text()
 def rep(a,b,n=1):
  global s
  assert s.count(a)==n,(a[:120],s.count(a),n)
  s=s.replace(a,b,n)
 rep('version:"9.1-dev",stage:41','version:"9.1-dev",stage:42')
 rep('grouped-geometry91-stage41-clock-return|','grouped-geometry91-stage42-dynamic-solar|')
 # Exact seeded GI still loads without its own ray calculation. A separate
 # solar geometry setup is tracked distinctly, rather than misrepresenting
 # it as a cold full GI bake. On small memory devices omit this extra worker.
 rep("if(typeof Worker==='undefined'||(solar118.worker&&solar118.key===solarKey118))return;\n  window.roomGIFast91.geometrySkipped=false;","if(typeof Worker==='undefined'||(navigator.deviceMemory||4)<=2||(solar118.worker&&solar118.key===solarKey118))return;\n  window.roomGIFast91.solarGeometrySetup=true;")
 rep("if(typeof Worker!=='undefined'&&(!solar118.worker||solar118.key!==solarKey118)){","if(typeof Worker!=='undefined'&&(navigator.deviceMemory||4)>2&&(!solar118.worker||solar118.key!==solarKey118)){")
 out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
