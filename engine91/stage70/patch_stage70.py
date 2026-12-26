#!/usr/bin/env python3
"""Actual fresh-GI validated small optical materials over integrated textile/interior."""
import hashlib,sys,subprocess,tempfile
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='4dc4a2dd48be38a7579ad7777fc20d308fb050681938183c226fddc9c3111474'
helper=Path(__file__).with_name('patch_optics_test12.py')
assert hashlib.sha256(helper.read_bytes()).hexdigest()=='3a961f540bcc6d6302ad2eff8d370e947ae2f1cc5dc3b598eb967bb40cbe1376'
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/'optics.html'
 subprocess.run([sys.executable,str(helper),str(src),str(p),'--rebase'],check=True)
 s=p.read_text()
for old,new in [('stage:69','stage:70'),('grouped-geometry91-stage69-leather-grain|','grouped-geometry91-stage70-optical-materials|')]:
 assert s.count(old)==1,(old,s.count(old))
 s=s.replace(old,new)
dst.write_bytes(s.encode())
print('stage70 output',hashlib.sha256(s.encode()).hexdigest())
