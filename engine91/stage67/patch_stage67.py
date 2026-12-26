#!/usr/bin/env python3
"""Actual validated remaining textiles, leather and tulle over player stage."""
import hashlib,sys,subprocess,tempfile
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='b563940dfbf57545b3bad653bbf236b71d26bb7ef81073237544226649be3fbd'
helper=Path(__file__).with_name('patch_remaining_textiles_v2.py')
assert hashlib.sha256(helper.read_bytes()).hexdigest()=='82a9e669b3420e57fdaf2a43695d92a9a9b03aad4d4e8730e2e86532a7e7616e'
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/'textile.html'
 subprocess.run([sys.executable,str(helper),str(src),str(p),'--rebase'],check=True)
 s=p.read_text()
for old,new in [('stage:66','stage:67'),('grouped-geometry91-stage66-player-controls|','grouped-geometry91-stage67-remaining-textiles|')]:
 assert s.count(old)==1,(old,s.count(old))
 s=s.replace(old,new)
dst.write_bytes(s.encode())
print('stage67 output',hashlib.sha256(s.encode()).hexdigest())
