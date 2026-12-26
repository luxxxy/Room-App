#!/usr/bin/env python3
"""Actual desktop/mobile validated player controller. Isolated TEST12 stage."""
import hashlib,sys,subprocess,tempfile
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='f1243f5a4049ff1d887763c21cdfbdae00bec9a29e094279677c978bc79113ec'
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/'player.html'
 subprocess.run([sys.executable,str(Path(__file__).with_name('patch_player132.py')),str(src),str(p)],check=True)
 raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='2702a181c185d8a56131a6ec6439dd8e30ed6657cf187c1b1f999f338846a113'
s=raw.decode()
for old,new in [('stage:65','stage:66'),('grouped-geometry91-stage65-crystal-classification|','grouped-geometry91-stage66-player-controls|')]:
 assert s.count(old)==1,(old,s.count(old))
 s=s.replace(old,new)
dst.write_bytes(s.encode())
print('stage66 output',hashlib.sha256(s.encode()).hexdigest())
