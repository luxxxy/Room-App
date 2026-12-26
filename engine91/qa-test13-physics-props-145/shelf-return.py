#!/usr/bin/env python3
"""Independent shelf extraction/return path replay; no geometry changes."""
import hashlib,sys,re,subprocess
from pathlib import Path
BASE='5a491e2a7c627518c6daa7095f5924061b2783bbfc77c95a39b151382355ef54'
def once(s,old,new):
    if s.count(old)!=1: raise RuntimeError(f"anchor count {s.count(old)}: {old[:120]}")
    return s.replace(old,new,1)
FRAGMENT=r"""
// A shelf may require the reverse of the real extraction, not diagonal
// motion through the lip. Record only actual accepted positions from the
// authored home. Replay only when home/world orientation is unchanged and
// every segment still passes current physical collision checks.
function rememberExtraction145(p,wp,wq){
 if(!p.key.startsWith('ward-')||p.g.parent!==p.home.parent||p.g.position.distanceTo(p.home.position)>.001)return;
 p.home.parent.updateWorldMatrix(true,false);p.extraction145={points:[wp.clone()],q:wq.clone(),homeMatrix:p.home.parent.matrixWorld.clone(),recording:true};
}
function recordExtraction145(p){
 const a=p.extraction145;if(!a?.recording||interaction134.held!==p||interaction134.placement)return;
 if(a.q.angleTo(p.g.quaternion)>.015){a.recording=false;return;}
 const last=a.points[a.points.length-1];if(last.distanceTo(p.g.position)>.012)a.points.push(p.g.position.clone());
 if(a.points.length>=140)a.recording=false;
}
function reverseWardRoute145(p,pos,q,allow){
 const a=p.extraction145;if(!a||a.points.length<2||p.g.quaternion.angleTo(a.q)>.015||q.angleTo(a.q)>.015||a.points[0].distanceTo(pos)>.003)return null;
 p.home.parent.updateWorldMatrix(true,false);if(p.home.parent.matrixWorld.elements.some((v,i)=>Math.abs(v-a.homeMatrix.elements[i])>1e-6))return null;
 const n=a.points.length,indices=[];for(let i=n-1;i>=0;i-=6)indices.push(i);if(indices[indices.length-1]!==0)indices.push(0);
 for(const i of indices){
  const first=a.points[i],connector=p.g.position.distanceTo(first)<.004?[]:routeProp134(p,first,q,allow);if(!connector)continue;
  const path=connector.map(v=>v.clone());let from=first,clear=true;
  for(let j=i-1;j>=0;j--){const to=a.points[j];if(!segmentProp134(p,from,to,q,p.g.scale,allow)){clear=false;break;}path.push(to.clone());from=to;}
  if(clear&&segmentProp134(p,from,pos,q,p.g.scale,allow)){if(!path.length||path[path.length-1].distanceTo(pos)>.0001)path.push(pos.clone());return path;}
 }return null;
}
"""
def patch(s):
    s=once(s," scene.attach(p.g);interaction134.held=p;"," rememberExtraction145(p,wp,wq);scene.attach(p.g);interaction134.held=p;")
    s=once(s,"p.g.position.copy(to);p.g.quaternion.copy(q);p.g.updateWorldMatrix(true,true);return true;","p.g.position.copy(to);p.g.quaternion.copy(q);p.g.updateWorldMatrix(true,true);recordExtraction145(p);return true;")
    s=once(s,"const route=routeProp134(p,pos,q,allow);if(!route){propFeedback134('Исходное место закрыто или занято');return;}","let route=routeProp134(p,pos,q,allow);if(!route)route=reverseWardRoute145(p,pos,q,allow);if(!route){propFeedback134('Исходное место закрыто или занято');return;}")
    s=once(s,"else if(interaction134.lift)interaction134.lift=null;","else if(interaction134.lift)interaction134.lift=null;else if(p.extraction145)p.extraction145.recording=false;")
    s=once(s,"function propFeedback134(s){",FRAGMENT+"\nfunction propFeedback134(s){")
    return s
if __name__=="__main__":
    src=Path(sys.argv[1]).read_bytes()
    if hashlib.sha256(src).hexdigest()!=BASE and "--rebase" not in sys.argv[3:]:raise RuntimeError("unexpected source hash")
    result=patch(src.decode('utf-8')).encode('utf-8')
    js=re.search(br'<script type="module">(.*?)</script>',result,re.S).group(1)
    subprocess.run(['node','--input-type=module','--check'],input=js,check=True)
    print("SOURCE_SHA",hashlib.sha256(result).hexdigest(),"SIZE",len(result))
    if len(sys.argv)>2 and sys.argv[2]!="--check-only":Path(sys.argv[2]).write_bytes(result)
