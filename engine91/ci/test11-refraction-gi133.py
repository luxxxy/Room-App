#!/usr/bin/env python3
"""Preserve cut-glass GI classifier when optional true transmission is on."""
import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('output');a=p.parse_args()
raw=Path(a.source).read_bytes();sha=hashlib.sha256(raw).hexdigest()
assert sha=='e8bbe01ca8c704155970317d022f34c25c513389ff352894f095ec4ab9761e66',sha
s=raw.decode()
changes=[
 ('(m.userData.displayCrystal&&m.transmission>0)','((m.userData.displayCrystal||m.userData.windowCrystal123)&&m.transmission>0)',1),
 ('!(a.userData.displayCrystal&&a.transmission>0)','!((a.userData.displayCrystal||a.userData.windowCrystal123)&&a.transmission>0)',2)
]
for old,new,n in changes:
 assert s.count(old)==n,(old,s.count(old))
 s=s.replace(old,new)
Path(a.output).write_bytes(s.encode())
print('input',sha,'output',hashlib.sha256(s.encode()).hexdigest())
