#!/usr/bin/env python3
"""Exact intermediate combined QA only, all trei guarded patches and fresh semantic GI stamp."""
from pathlib import Path
import argparse,hashlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('output');p.add_argument('--occupancy',required=True);p.add_argument('--energy',required=True);p.add_argument('--emitter',required=True);a=p.parse_args()
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(a.source)=='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220'
assert sha(a.occupancy)=='87cb3d3231a78ee86ef183158502bec3b8691614ae0e963787b91bc2861c47b2'
assert sha(a.energy)=='a87808712362300fef370759f43a49429b270ce8b944eeb7b6c342ee8ccac878'
assert sha(a.emitter)=='350cb60c025f159668d59fe621c0387577279163aa0fa9b4f566541a53e8cdb1'
with tempfile.TemporaryDirectory() as d:
 d=Path(d);o=d/'occupancy.html';v1=d/'energy.html';v2=d/'emitter.html'
 subprocess.run(['python',a.occupancy,a.source,str(o)],check=True)
 assert sha(o)=='0bba1901927b99dbc3420b1d756748170d70537aa22d7e2643ead677c90c091c'
 subprocess.run(['python',a.energy,'--rebase',str(o),str(v1)],check=True)
 assert sha(v1)=='46bc94ee4b9f525f37aaf90eb0b4681c166fc5b4ae5639d92c65ec095f9f2bf6'
 subprocess.run(['python',a.emitter,'--rebase',str(v1),str(v2)],check=True)
 assert sha(v2)=='64f3cb62890e6d02a20dd2047807544623e0b385a3950c46354bfedad8f1f409'
 s=v2.read_text();old='grouped-geometry93-stage78-solid151-experiment';new='grouped-geometry93-post78-solid151-energy140-emitter141'
 assert s.count(old)==1;s=s.replace(old,new)
 Path(a.output).write_text(s)
 print('Combined QA semantic transport fingerprint source SHA',sha(a.output))
