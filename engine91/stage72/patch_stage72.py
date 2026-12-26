#!/usr/bin/env python3
"""User asked for diagnosis only; restore the existing V3 leather finish unchanged."""
from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='e9f9c489c7d8d018af1d87e522ff7a2c61c79570596f4464a56fdf86c4a34822'
s=raw.decode()
for old,new in [
 ('bedLeather:{r:.53,env:.31,amp:0,rou:0,alb:0,style:1,u:690,v:690},','bedLeather:{r:.53,env:.31,amp:.13,rou:.052,alb:.028,style:1,u:690,v:690},'),
 ('stage:71','stage:72'),
 ('grouped-geometry91-stage71-leather-correction|','grouped-geometry91-stage72-restore-leather|')
]:
 assert s.count(old)==1,(old,s.count(old))
 s=s.replace(old,new)
dst.write_bytes(s.encode())
print('stage72 output',hashlib.sha256(s.encode()).hexdigest())
