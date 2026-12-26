#!/usr/bin/env python3
"""Hide only old floor decals when geometric contact field is present.
The actual irradiance, shadows, geometry contact and cache are unchanged.
Startup fallback remains while the initial contact field is unavailable."""
from pathlib import Path
import hashlib,sys
source,target=map(Path,sys.argv[1:3])
raw=source.read_bytes()
expected='a7a4882354711ac02c6c8ba0e6778241eb13fdf8342bcafe5eaee3ed83ca9dba'
if len(sys.argv)>3:
    assert len(sys.argv)==5 and sys.argv[3]=='--rebase' and len(sys.argv[4])==64
    expected=sys.argv[4]
assert hashlib.sha256(raw).hexdigest()==expected
s=raw.decode()
old='// P83: apply final contact opacity once, after day/night blending.\n for(const {o} of movingContacts278)o.material.opacity=aoMat.opacity;'
new='''// Legacy floor decals are only a startup fallback. The retained physical
 // world/contact field owns actual geometric occlusion once available,
 // including during local refresh. Never stack a source-dependent Basic
 // overlay over the already shadowed/PBR floor or carry it into direct light.
 const fallbackFloorContact138=gfx610.horizonAO&&!(contactKey108&&shelterReady111.value>=.5);
 aoMat.visible=fallbackFloorContact138;
 for(const {o} of movingContacts278){o.material.visible=fallbackFloorContact138;o.material.opacity=aoMat.opacity;}'''
assert s.count(old)==1
target.write_text(s.replace(old,new))
