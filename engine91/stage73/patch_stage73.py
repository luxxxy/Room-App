#!/usr/bin/env python3
"""Integrated contextual interactions with physical object movement on stage72."""
import hashlib,sys,subprocess,tempfile
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='42a47a61d43715da1d26dc0adb92869f91056740c4c8ae701dcd75597a0f1410'
files=[
 ('foundation-v9.py','e03bb5c3836ec22765ebe661f51b6285a675b22192c81bba62c25e44dbbff786','94674b15f80c7fb427c25d41b207dde38ec8c8547e4ae46526a46b57139feb86'),
 ('props-v9.py','e1474dfd2352fa519a9ee0548111ed380f4ff5771f8ed4478444505d44fed155','2e5d9cc10d2576933a790e0206ecdafee23f142a9d5514881e28b42e2844bce4'),
 ('devices-seats-v9.py','e8b3f8f207bc9bab663b2476e5fc28e58b3a522c780ae3368f224dbddb36779d','762f0b2c17961cd6482ceba8e89bbf84ac6cbfc4cca28cdb0caa83374f8ebb97'),
]
with tempfile.TemporaryDirectory() as t:
 prev=src
 for i,(name,sha,outsha) in enumerate(files):
  helper=Path(__file__).with_name(name);assert hashlib.sha256(helper.read_bytes()).hexdigest()==sha
  p=Path(t)/f'{i}.html'
  subprocess.run([sys.executable,str(helper),str(prev),str(p),'--rebase'],check=True)
  assert hashlib.sha256(p.read_bytes()).hexdigest()==outsha
  prev=p
 s=prev.read_text()
for old,new in [('stage:72','stage:73'),('grouped-geometry91-stage72-restore-leather|','grouped-geometry91-stage73-contextual-interactions|')]:
 assert s.count(old)==1,(old,s.count(old))
 s=s.replace(old,new)
dst.write_bytes(s.encode())
print('stage73 output',hashlib.sha256(s.encode()).hexdigest())
