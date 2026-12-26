#!/usr/bin/env python3
"""Center door exact authored static-proxy closure guard; true collisions preserved."""
import hashlib,sys,subprocess,tempfile
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='dbc932e035eb2a7e4a0186998440c3ce84590363641a94ce34fd320442056d8f'
helper=Path(__file__).with_name('patch_center_closure_delta_134.py')
assert hashlib.sha256(helper.read_bytes()).hexdigest()=='c6e1808a29c601f5c63d990441581d8e7ca9be8198292f91c5a07745d6b96bd8'
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/'closure.html'
 subprocess.run([sys.executable,str(helper),str(src),str(p)],check=True)
 raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='c6c40d57dcf5fafaa38cb2d5db789cee8724d83ebac099bf15b0b426d7ea0b9a'
s=raw.decode()
for old,new in [('stage:73','stage:74'),('grouped-geometry91-stage73-contextual-interactions|','grouped-geometry91-stage74-center-closure|')]:
 assert s.count(old)==1,(old,s.count(old))
 s=s.replace(old,new)
dst.write_bytes(s.encode())
print('stage74 output',hashlib.sha256(s.encode()).hexdigest())
