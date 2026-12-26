#!/usr/bin/env python3
"""Remove only the extra leather grain identified by actual light/material ablation."""
import hashlib,sys,subprocess,tempfile
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='a00570409f1f243f864434a61e4127346cc48ab9f4cc057a96ef6fd951361b73'
helper=Path(__file__).with_name('patch_leather_no_extra_grain_v4.py')
assert hashlib.sha256(helper.read_bytes()).hexdigest()=='202bc7ae9eab6bd9f60fb7f3a3cfdae0d6bb37b75e566a010c2ebfe1f7bcd8fc'
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/'leather.html'
 subprocess.run([sys.executable,str(helper),str(src),str(p)],check=True)
 raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='b85a3e4ecf3c78274ece0809521b6024d89826ead9629081acd5c8e9443cc9ed'
s=raw.decode()
for old,new in [('stage:70','stage:71'),('grouped-geometry91-stage70-optical-materials|','grouped-geometry91-stage71-leather-correction|')]:
 assert s.count(old)==1,(old,s.count(old))
 s=s.replace(old,new)
dst.write_bytes(s.encode())
print('stage71 output',hashlib.sha256(s.encode()).hexdigest())
