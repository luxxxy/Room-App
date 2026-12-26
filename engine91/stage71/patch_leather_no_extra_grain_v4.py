"""Disable only the proven artificial leather micrograin on ID98 material.
Same physical roughness/env, original normal and roughness maps, seams,
geometry, transport and all other textile materials preserved. Actual
same-scene QA ablation 51991875749 shows grain-off result, all other
components locked. No released stage input edited in place.
"""
from pathlib import Path
import sys,hashlib
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes();s=raw.decode()
allowed={'a00570409f1f243f864434a61e4127346cc48ab9f4cc057a96ef6fd951361b73','24903565c4a3cc9f5113943b0f7f554d7dd8aeaac72faea070e0aad85fb59187'}
if '--rebase' not in sys.argv[3:]: assert hashlib.sha256(raw).hexdigest() in allowed
a='bedLeather:{r:.53,env:.31,amp:.13,rou:.052,alb:.028,style:1,u:690,v:690},'
b='bedLeather:{r:.53,env:.31,amp:0,rou:0,alb:0,style:1,u:690,v:690},'
assert s.count(a)==1,s.count(a)
s=s.replace(a,b)
dst.write_text(s)
print('grain-off candidate',hashlib.sha256(dst.read_bytes()).hexdigest())
