#!/usr/bin/env python3
"""Actual paired lamp macro validated irregular leather micrograin."""
import hashlib,sys,subprocess,tempfile
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='67f1a22d3e280207dcaeeb8b18699c306486ec6cea86c26538b11635e15bad84'
helper=Path(__file__).with_name('patch_leather_irregular_v3.py')
assert hashlib.sha256(helper.read_bytes()).hexdigest()=='dc8c52b36a093c1861c81e3659d152e69a9e01871bdd043118221db3a008d852'
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/'leather.html'
 subprocess.run([sys.executable,str(helper),str(src),str(p)],check=True)
 raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='6bb3180be8f446561b3590a7888c508131dd4f6114b6a887abcfc837d5e92f72'
s=raw.decode()
for old,new in [('stage:68','stage:69'),('grouped-geometry91-stage68-interior-materials|','grouped-geometry91-stage69-leather-grain|')]:
 assert s.count(old)==1,(old,s.count(old))
 s=s.replace(old,new)
dst.write_bytes(s.encode())
print('stage69 output',hashlib.sha256(s.encode()).hexdigest())
