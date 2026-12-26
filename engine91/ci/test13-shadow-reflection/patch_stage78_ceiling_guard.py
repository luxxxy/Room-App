#!/usr/bin/env python3
"""Narrow conservative PMREM radiance invalidation on exact Codex stage78."""
import pathlib,hashlib,sys
src,dst=map(pathlib.Path,sys.argv[1:]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='b8c1bf243e7853a115716291936fdf665e80d585d5e23833400066c385308f26'
s=raw.decode()
a="const radiance=changed('probe','probeSize','limitMaterialEnv'"
b="const radiance=changed('probe','probeSize','ceilingMirror','limitMaterialEnv'"
assert s.count(a)==1
s=s.replace(a,b)
dst.write_text(s);print(hashlib.sha256(s.encode()).hexdigest())
