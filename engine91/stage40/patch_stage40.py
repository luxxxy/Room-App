"""Combine independently checked furniture and BVH refit modules with stage39 dynamic irradiance."""
import hashlib,sys,tempfile,subprocess
from pathlib import Path
src=Path(sys.argv[1]);out=Path(sys.argv[2]);root=Path(__file__).resolve().parent
assert hashlib.sha256(src.read_bytes()).hexdigest()=='b8f968c8c3f6a1c78240af82257ef4b6b4ca73fb950fb848a06c835fda29e7c9'
with tempfile.TemporaryDirectory() as d:
 a=Path(d)/'furniture.html';b=Path(d)/'accel.html'
 subprocess.run([sys.executable,str(root/'furniture.py'),str(src),str(a)],check=True)
 subprocess.run([sys.executable,str(root/'accel.py'),str(a),str(b)],check=True)
 s=b.read_text()
 for old,new in [('version:"9.1-dev",stage:39','version:"9.1-dev",stage:40'),('grouped-geometry91-stage39-progressive-irradiance|','grouped-geometry91-stage40-furniture-bvh-progressive|')]:
  assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
 out.write_text(s)
 print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
