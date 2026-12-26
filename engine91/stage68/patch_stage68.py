#!/usr/bin/env python3
"""Actual validated additional interior materials over player + textiles."""
import hashlib,sys,subprocess,tempfile
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='3bccb526d8c135f9a7bc0935b705f02e2cea8c08d74c133604678adf142fb9e3'
helper=Path(__file__).with_name('patch_interior133.py')
assert hashlib.sha256(helper.read_bytes()).hexdigest()=='1e218204faab3201c0a52905f0379a0cd5557247aac717d1c24301223fca77b1'
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/'interior.html'
 subprocess.run([sys.executable,str(helper),str(src),str(p),'--rebase'],check=True)
 s=p.read_text()
for old,new in [('stage:67','stage:68'),('grouped-geometry91-stage67-remaining-textiles|','grouped-geometry91-stage68-interior-materials|')]:
 assert s.count(old)==1,(old,s.count(old))
 s=s.replace(old,new)
dst.write_bytes(s.encode())
print('stage68 output',hashlib.sha256(s.encode()).hexdigest())
