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
# Version/cache identity is source-specific. Default optical classification
# does not change, but never silently load a previous build's persisted GI.
for old,new in [('stage:64','stage:65'),('grouped-geometry91-stage64-desk-material|','grouped-geometry91-stage65-crystal-classification|')]:
 assert s.count(old)==1,(old,s.count(old))
 s=s.replace(old,new)
Path(a.output).write_bytes(s.encode())
print('input',sha,'output',hashlib.sha256(s.encode()).hexdigest())
