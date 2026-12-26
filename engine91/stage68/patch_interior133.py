#!/usr/bin/env python3
"""Guarded independent remaining interior-material candidate. Base stage65;
no stage/cache identity change here (integration owner does so before fresh GI).
Use only source-authored material identities, preserve every embedded image.
"""
from pathlib import Path
import hashlib,re,sys
argv=[x for x in sys.argv[1:] if x!='--rebase'];assert len(argv)==2
src,dst=map(Path,argv);raw=src.read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha=='f1243f5a4049ff1d887763c21cdfbdae00bec9a29e094279677c978bc79113ec' or '--rebase' in sys.argv
s=raw.decode();original=s

def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n);s=s.replace(a,b)
# Mark only actual authored unfinished joinery; source-only metal419 unused.
rep("const panel419=mat(0x9b795b,.82), groove419=mat(0x47372b,.92), metal419=mat(0x8c8275,.45,.65);","const panel419=interiorMark133(mat(0x9b795b,.82),'rawJoinery'), groove419=interiorMark133(mat(0x47372b,.92),'rawGroove'), metal419=mat(0x8c8275,.45,.65);")
# Legacy display/dresser bags, rolls, bottles, translucent plastic bins. Legacy
# M() is shared by color/roughness; exact callsite scopes avoid unknown B boxes.
rep('M(c,.29),x,y+h/2,z,g);o.scale.set(w/2,h/2,d/2);let knot=mesh(new T.SphereGeometry(.018,10,8),M(c,.29),','interiorMark133(M(c,.29),\'opaquePE\'),x,y+h/2,z,g);o.scale.set(w/2,h/2,d/2);let knot=mesh(new T.SphereGeometry(.018,10,8),interiorMark133(M(c,.29),\'opaquePE\'),')
rep('M(0xe9e5d9),x,y,z,g);\nconst stack=',"interiorMark133(M(0xe9e5d9),'paper'),x,y,z,g);\nconst stack=")
rep('plasticBins.set(c,m);}',"interiorMark133(m,'frostedPP');plasticBins.set(c,m);}")
rep(')),32),M(c,.48),x,y,z,g);const profile=',")),32),interiorMark133(M(c,.48),'bottleHDPE'),x,y,z,g);const profile=")
rep('mesh(capGeo,M(0x43744a,.72),x,y+.18,z,g);','mesh(capGeo,interiorMark133(M(0x43744a,.72),\'bottleCap\'),x,y+.18,z,g);')
rep('const labelMat=new T.MeshStandardMaterial({map:labelTex,roughness:.65});',"const labelMat=interiorMark133(new T.MeshStandardMaterial({map:labelTex,roughness:.65}),'label');")
# TEST10 wardrobe shared profiles, excluding cloth (TEXT12 textiles), all
# known colors, alpha, labels, geometry preserved. card/darkCard unused.
# Exact stage65 actual audit confirms amber/clear/smoke/smokeDark/film/print
# already belong to optical material IDs 296-300/302; do not re-tag.
rep('function wardBox125(parent,name,x,y,z,w,h,d,m,r=.006){',"const wardInteriorKinds133={paper:'paper',plastic:'moldedPP',darkBag:'opaquePE',magenta:'softVinyl',greenZip:'zipper',blackMetal:'paintedRail',wire:'hangerWire',ivory:'hangerPlastic',badge:'label'};for(const [k,v] of Object.entries(wardInteriorKinds133))interiorMark133(W125[k],v);\nfunction wardBox125(parent,name,x,y,z,w,h,d,m,r=.006){")
rep('const a=wardObject125(parent,name,x,y,z),mm=mat(c,.87);',"const a=wardObject125(parent,name,x,y,z),mm=interiorMark133(mat(c,.87),'carton');")
rep('m=amber?W125.amber:mat(color,.56);',"m=amber?W125.amber:interiorMark133(mat(color,.56),'bottleHDPE');")
rep('mat(cap,.65),0,h*.951,0,a)',"interiorMark133(mat(cap,.65),'bottleCap'),0,h*.951,0,a)")
rep('mat(jug?0x6a4d8c:0xe9e5d7,.76),.008)',"interiorMark133(mat(jug?0x6a4d8c:0xe9e5d7,.76),'label'),.008)")
# Only known legacy display/red cleaning-product lids and timber-like handles.
rep('C(g,xx,.68,-.12,.033,.03,0xc52c31);',"interiorMark133(C(g,xx,.68,-.12,.033,.03,0xc52c31).material,'bottleCap');")
rep('let o=C(p,x,y+.035,.10,.032,.32,0xb87943);o.rotation.z=',"let o=C(p,x,y+.035,.10,.032,.32,0xb87943);interiorMark133(o.material,'toolWood');o.rotation.z=")
rep('const nickel97=mat(0x9c9b91,.35,.72), paper97=mat(0xe4ded0,.85), core97=mat(0xa58c65,.9), timber97=mat(0xc38b51,.65);',"const nickel97=interiorMark133(mat(0x9c9b91,.35,.72),'nickelHardware'), paper97=interiorMark133(mat(0xe4ded0,.85),'paper'), core97=interiorMark133(mat(0xa58c65,.9),'paperCore'), timber97=interiorMark133(mat(0xc38b51,.65),'toolWood');")
# Existing optics audit did not expose material IDs; add the same diagnostic
# field used by the prior exact stage65 coverage QA. This does not touch any
# previous material, shader or render path, but makes exclusion complete.
auditOld='({kind,roughness:m.roughness';auditNew='({id:m.id,kind,roughness:m.roughness'
if s.count(auditOld)==1:rep(auditOld,auditNew)
else:assert '--rebase' in sys.argv and s.count(auditNew)==1
# After existing hard profiles, before GI material reflectance capture. No
# change to optics/textile callbacks or their material IDs.
startupOld='applyHardMaterials129();prepareBounce294();'
startupTextile='applyHardMaterials129();applyRemainingTextiles133();prepareBounce294();'
if s.count(startupOld)==1:rep(startupOld,'applyHardMaterials129();applyInteriorMaterials133();prepareBounce294();')
else:
 assert '--rebase' in sys.argv and s.count(startupTextile)==1
 rep(startupTextile,'applyHardMaterials129();applyRemainingTextiles133();applyInteriorMaterials133();prepareBounce294();')
rep('start277().catch(e=>',Path(__file__).with_name('interior133.js').read_text()+'\nstart277().catch(e=>')
# Guard original embedded private assets and release identity.
assert re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',s)==re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',original)
assert re.findall(r'version:"9\.1-dev",stage:\d+',s)==re.findall(r'version:"9\.1-dev",stage:\d+',original)
dst.write_text(s);print(dst,hashlib.sha256(dst.read_bytes()).hexdigest())
