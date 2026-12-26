#!/usr/bin/env python3
"""Preserve original four-component numeric obstacle tuples except the explicit bed tag."""
import hashlib
from pathlib import Path
import sys
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="23fceeb11db6fab7c4ffe793130f4921cd15e5b23f4ed824edc62319f2cfdc52"
s=raw.decode()
old='function block(x,z,w,d,kind){obstacles.push([x,z,w/2,d/2,kind])}'
new='function block(x,z,w,d,kind){const ob=[x,z,w/2,d/2];if(kind)ob.push(kind);obstacles.push(ob)}'
assert s.count(old)==1
s=s.replace(old,new)
dst.write_text(s)
