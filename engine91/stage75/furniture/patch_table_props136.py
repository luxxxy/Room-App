#!/usr/bin/env python3
"""Guarded local TEST13 bedside hard-prop realism. No stage/cache change.
Preserve all authored table layout and pickup identities, no leather/sofa edit.
"""
from pathlib import Path
import hashlib,re,sys
argv=[x for x in sys.argv[1:] if x!='--rebase'];assert len(argv)==2
src,dst=map(Path,argv);raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='3088ea3a5024995482a443291a63a9bfc11d703f47833a684f316bc8453d2e1a' or '--rebase' in sys.argv
s=raw.decode();original=s
old="""for(const [i,[x,z,h,c]] of [[-.12,.04,.22,0x33a9cf],[-.045,.09,.19,0xe5e2d9],[.025,.12,.15,0xf5f4e9]].entries()){markProp134(rounded(x,.59+h/2,z,.046,h,.032,mat(c),table,.012),'table-'+i);markProp134(mesh(new T.CylinderGeometry(.021,.021,.027,24),mat(x<-.1?0xc94535:0xffffff),x,.602,z,table),'table-'+i);}
const padMat=mat(0xc89136,.95);rounded(.095,.604,-.07,.20,.025,.17,padMat,table,.025);markProp134(rounded(.095,.637,-.07,.14,.035,.075,black,table,.016),'controller');for(let x of [.04,.15])markProp134(ball(x,.632,-.035,.035,.023,.045,black,table),'controller');for(let x of [.065,.125])markProp134(ball(x,.661,-.075,.012,.008,.012,black,table),'controller');"""
assert s.count(old)==1;s=s.replace(old,Path(__file__).with_name('tableProps136.js').read_text())
# Existing legacy UV micro-map pass would override new ribbed caps. Exclude
# only these new explicitly-authored constant/vertex PBR materials, preserving
# all existing leather/cloth/wood/other material calibration.
legacy='if(!m?.isMeshStandardMaterial||seen.has(m)||m.transparent||m===screenMat||m===glow||m.emissive?.getHex()!==0)continue;';isolated='if(!m?.isMeshStandardMaterial||seen.has(m)||m.transparent||m===screenMat||m===glow||m.emissive?.getHex()!==0||m.userData.roomTableProp136)continue;';assert s.count(legacy)==1;s=s.replace(legacy,isolated)
assert re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',s)==re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',original)
assert re.findall(r'version:"9\.1-dev",stage:\d+',s)==re.findall(r'version:"9\.1-dev",stage:\d+',original)
dst.write_text(s);print(dst,hashlib.sha256(dst.read_bytes()).hexdigest())
