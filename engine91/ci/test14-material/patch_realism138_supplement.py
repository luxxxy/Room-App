#!/usr/bin/env python3
"""Final exposed material audit supplement, exact V2 baseline only.
Leave hidden structural ceiling, already adequate hinges/cloth hem and
non-reference hallway backing alone. No new materials, textures or samplers.
"""
from pathlib import Path
import hashlib,sys,re
argv=[x for x in sys.argv[1:] if x!='--rebase'];assert len(argv)==2
src,dst=map(Path,argv);raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='5e12383d6a9050d7d8b9ccf785c93e9965584db70a027cd44d0edff680404af9' or '--rebase' in sys.argv
s=original=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
# Existing cabinet drawers: four distinct material instances, five structural
# panels each. Actual runtime had generic roughness=1 and untuned grain.
rep('const m=mat(0x705441,.9);box(xx,yy-bh/2+.025, .025,a-.045,.016,d-.04,m,drawer);',"const m=realismMark138(mat(0x705441,.9),'rawJoinery');box(xx,yy-bh/2+.025, .025,a-.045,.016,d-.04,m,drawer);")
# Exterior window grille attachment is painted metal; radiator unions/brackets
# share the same enamel response as the visible radiator. No geometry change.
rep('grilleJoint815=mat(0xb9b8ae,.79,.12);',"grilleJoint815=realismMark138(mat(0xb9b8ae,.79,.12),'coatedSteel138');")
rep('const enamel429=white.clone();enamel429.roughness=.46;',"const enamel429=realismMark138(white.clone(),'rackEnamel138');enamel429.roughness=.46;")
# Fan isolation already clones its local opaque dielectric materials. Mark
# these two exact authored identities only when cloning the fan (not switch).
rep('const n=m.clone();\n   n.onBeforeCompile=m.onBeforeCompile;n.customProgramCacheKey=m.customProgramCacheKey;',"const n=m.clone();\n   if(root===fg&&m===white)realismMark138(n,'electricalABS138');\n   if(root===fg&&m===rubber)realismMark138(n,'rubberFoot138');\n   n.onBeforeCompile=m.onBeforeCompile;n.customProgramCacheKey=m.customProgramCacheKey;")
# Existing dark rubber source is shared by the authored fan power lead and
# little shoe soles. Its material identity is preserved, including fan clone.
rep('cord=mat(0x171719,.85);redCloth.userData',"cord=realismMark138(mat(0x171719,.85),'rubberSeal138');redCloth.userData")
# White painted pipe/tote trim share this existing source. Tag at final apply,
# after unrelated original white clones already received their own profiles.
# TV rear shell shares black source; actual screen is a separate clone and
# retains optical controls. No inherited tag on old clones.
rep('function applyInteriorMaterials133(){\n if(interiorAudit133.applied)return;interiorAudit133.applied=true;',"function applyInteriorMaterials133(){\n if(interiorAudit133.applied)return;interiorAudit133.applied=true;\n realismMark138(white,'coatedIvory138');realismMark138(black,'absHousing138');")
rep(' const', ' const') if False else None
rep(' rubberFoot138:{'," coatedIvory138:{r:.56,m:0,env:.22,f:[150,185,170],mode:0,rough:.029,albedo:.004,height:.000012},\n rubberFoot138:{")
assert re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',s)==re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',original)
for v in ['bedLeather','roomLeather','roomTableProp136']:assert [l for l in original.splitlines() if v in l]==[l for l in s.splitlines() if v in l]
dst.write_text(s);print(hashlib.sha256(dst.read_bytes()).hexdigest())
