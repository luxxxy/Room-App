#!/usr/bin/env python3
"""Collision-safe axis progress when a carried prop's combined hand step is blocked."""
import hashlib,sys,re,subprocess
from pathlib import Path
BASE='5a491e2a7c627518c6daa7095f5924061b2783bbfc77c95a39b151382355ef54'
def patch(s):
    old="""   // While carrying, lift over small obstacles instead of tunnelling through them.
   // The lift itself is tested and bounded relative to the intended hand height.
   const up=p.g.position.clone();up.y+=Math.min(.025,dt*1.65/steps);"""
    new="""   // A diagonal hand step may hit an overhead edge although horizontal
   // travel is clear. Try safe axis progress toward the same target, bounded
   // by the original step distance; explicit placement and lift paths remain strict.
   let axisMoved=false;
   if(!interaction134.lift){const budget=Math.min(len,.025,dt*1.65/steps),axes=['x','z','y'].sort((i,j)=>Math.abs(v[j])-Math.abs(v[i]));
    for(const axis of axes){if(Math.abs(v[axis])<.001)continue;const candidate=p.g.position.clone();candidate[axis]+=Math.sign(v[axis])*Math.min(Math.abs(v[axis]),budget);if(stepProp134(p,candidate)){axisMoved=true;break;}}
   }
   if(axisMoved)continue;
   // While carrying, lift over small obstacles instead of tunnelling through them.
   // The lift itself is tested and bounded relative to the intended hand height.
   const up=p.g.position.clone();up.y+=Math.min(.025,dt*1.65/steps);"""
    if s.count(old)!=1:raise RuntimeError('carry axis anchor count')
    return s.replace(old,new,1)
if __name__=="__main__":
    src=Path(sys.argv[1]).read_bytes()
    if hashlib.sha256(src).hexdigest()!=BASE and "--rebase" not in sys.argv[3:]:raise RuntimeError("unexpected source hash")
    result=patch(src.decode('utf-8')).encode('utf-8')
    js=re.search(br'<script type="module">(.*?)</script>',result,re.S).group(1)
    subprocess.run(['node','--input-type=module','--check'],input=js,check=True)
    print("SOURCE_SHA",hashlib.sha256(result).hexdigest(),"SIZE",len(result))
    if len(sys.argv)>2 and sys.argv[2]!="--check-only":Path(sys.argv[2]).write_bytes(result)
