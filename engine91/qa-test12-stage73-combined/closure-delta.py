#!/usr/bin/env python3
"""Exact TEST12 centerwardrobe authored static proxy closure correction. No geometry, light, control or texture change."""
import hashlib,sys,re,subprocess
from pathlib import Path
BASE='dbc932e035eb2a7e4a0186998440c3ce84590363641a94ce34fd320442056d8f'
def once(s,old,new):
    if s.count(old)!=1: raise RuntimeError(f"anchor count {s.count(old)}: {old[:100]}")
    return s.replace(old,new,1)
def patch(s):
    s=once(s," interaction134.ready=true;rememberPropHomes134();restoreProps134();",""" // Only the center diagonal front's existing static broad proxy contact may
 // be restored after a collision-checked outward movement from authored closed.
 const center=moving247.find(c=>Math.abs(c.f.g.parent?.position.x-1.605)<.0001&&Math.abs(c.f.g.parent?.position.z-2.025)<.0001&&c.f.g.userData.wardrobeWidth105);
 if(!center||Math.abs(center.f.g.rotation.y)>.0001)throw Error('Missing authored center closed pose');
 const closed=motionTests134(center);center.closedProxy134=new Map();center.reversibleClose134=false;
 for(let j=0;j<closed.staticSources.length;j++){const d=closed.depths[j+closed.others.length],o=closed.staticSources[j];if(d>.003)center.closedProxy134.set(o,{coords:o.slice(),depth:d});}
 interaction134.ready=true;rememberPropHomes134();restoreProps134();""")
    s=once(s,"if(j>=base.others.length){if(broad>Math.max(.003,base.depths[j]+.0001))return true;continue;}","""if(j>=base.others.length){
   const o=base.staticSources[j-base.others.length],authored=base.closing&&c.reversibleClose134&&Math.abs(c.f.g.rotation.y)<.10?c.closedProxy134?.get(o):null;
   const unchanged=authored&&authored.coords.length===o.length&&authored.coords.every((x,k)=>Math.abs(x-o[k])<1e-9);
   if(unchanged){if(broad>authored.depth+1e-8)return true;continue;}\n   if(broad>Math.max(.003,base.depths[j]+.0001))return true;continue;
  }""")
    s=once(s,"return {p:playerDepth134(current),rects,depths:rects.map(b=>depth134(current,b)),others,parts:partPolys134(c),otherParts:[],priorPairs:[]};","return {p:playerDepth134(current),rects,depths:rects.map(b=>depth134(current,b)),others,staticSources:stat,parts:partPolys134(c),otherParts:[],priorPairs:[]};")
    s=once(s,"  last=n;\n }\n if(Math.abs(last-goal)<.00015){if(slide)o.position.z=goal;else o.rotation.y=goal;}","""  last=n;
  if(!slide&&goal!==0&&Math.abs(old)<.00015&&c.closedProxy134)c.reversibleClose134=true;
 }
 if(Math.abs(last-goal)<.00015){if(slide)o.position.z=goal;else o.rotation.y=goal;if(!slide&&goal===0&&c.closedProxy134)c.reversibleClose134=false;}""")
    return s
if __name__=="__main__":
    src=Path(sys.argv[1]).read_bytes()
    if hashlib.sha256(src).hexdigest()!=BASE and "--rebase" not in sys.argv[3:]: raise RuntimeError("unexpected source hash")
    result=patch(src.decode('utf-8')).encode('utf-8')
    js=re.search(br'<script type="module">(.*?)</script>',result,re.S).group(1)
    subprocess.run(['node','--input-type=module','--check'],input=js,check=True)
    print("SOURCE_SHA",hashlib.sha256(result).hexdigest(),"SIZE",len(result))
    if len(sys.argv)>2 and sys.argv[2]!="--check-only": Path(sys.argv[2]).write_bytes(result)
