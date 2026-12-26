#!/usr/bin/env python3
"""Keep exact rendered shelf batch; retain authored mesh component collision bounds."""
import hashlib,sys,re,subprocess
from pathlib import Path
BASE='4f0dbaff843df59444e6fd90b5409709ce5ebe8d3c2d20c7887e6bd9286275a2'
def once(s,old,new):
    if s.count(old)!=1: raise RuntimeError(f"anchor count {s.count(old)}: {old[:120]}")
    return s.replace(old,new,1)
def patch(s):
    s=once(s,"for(const [m,meshes] of groups){if(meshes.length<2)continue;const P=[],N=[],UV=[],C=[],I=[];let hasUV=false,hasC=false;","for(const [m,meshes] of groups){if(meshes.length<2)continue;const P=[],N=[],UV=[],C=[],I=[];let hasUV=false,hasC=false;const collisionParts145=root.name==='Wardrobe paper and bottles lower shelf'?[]:null;")
    s=once(s,"for(const o of meshes){let geo=o.geometry.clone(),tr=new T.Matrix4().multiplyMatrices(inv,o.matrixWorld);geo.applyMatrix4(tr);","for(const o of meshes){let geo=o.geometry.clone(),tr=new T.Matrix4().multiplyMatrices(inv,o.matrixWorld);if(collisionParts145){if(!o.geometry.boundingBox)o.geometry.computeBoundingBox();collisionParts145.push({name:o.name||o.geometry.type,box:o.geometry.boundingBox.clone(),local:tr.clone()});}geo.applyMatrix4(tr);")
    s=once(s,"batch.userData.wardMerged125=meshes.length;","batch.userData.wardMerged125=meshes.length;if(collisionParts145)batch.userData.collisionParts145=collisionParts145;")
    s=once(s,"if(a.dirty||!a.world.equals(o.matrixWorld)){a.world.copy(o.matrixWorld);a.box.copy(a.local).applyMatrix4(a.world);a.dirty=false;}","if(a.dirty||!a.world.equals(o.matrixWorld)){a.world.copy(o.matrixWorld);a.box.copy(a.local).applyMatrix4(a.world);const parts=o.userData.collisionParts145;if(parts)a.parts145=parts.map(p=>({name:p.name,box:p.box.clone().applyMatrix4(new T.Matrix4().multiplyMatrices(a.world,p.local))}));a.dirty=false;}")
    s=once(s,"const d=boxDepth134(b,a.box);if(d>.0001)p.homeContacts.set(a.o,{depth:d,matrix:new T.Matrix4().multiplyMatrices(inv,a.o.matrixWorld)});","const partDepths=a.parts145?.map(q=>boxDepth134(b,q.box))||null,d=partDepths?Math.max(0,...partDepths):boxDepth134(b,a.box);if(d>.0001)p.homeContacts.set(a.o,{depth:d,partDepths,matrix:new T.Matrix4().multiplyMatrices(inv,a.o.matrixWorld)});")
    s=once(s,"function homeAllowance134(p,box,a,home){","function homeAllowance134(p,box,a,home,partIndex=-1){")
    s=once(s,"return h.depth+.002;","const depth=partIndex>=0?h.partDepths?.[partIndex]||0:h.depth;return depth>0?depth+.002:0;")
    s=once(s,"const next=boxDepth134(box,a.box);\n  if(next>Math.max(.002,previous?boxDepth134(previous,a.box)+.0001:0,homeAllowance134(p,box,a,home)))return false;","""const broad=boxDepth134(box,a.box);if(broad<=.002)continue;
  if(a.parts145){for(let i=0;i<a.parts145.length;i++){const part=a.parts145[i].box,next=boxDepth134(box,part);if(next>Math.max(.002,previous?boxDepth134(previous,part)+.0001:0,homeAllowance134(p,box,a,home,i)))return false;}}
  else if(broad>Math.max(.002,previous?boxDepth134(previous,a.box)+.0001:0,homeAllowance134(p,box,a,home)))return false;""")
    return s
if __name__=="__main__":
    src=Path(sys.argv[1]).read_bytes()
    if hashlib.sha256(src).hexdigest()!=BASE and "--rebase" not in sys.argv[3:]:raise RuntimeError("unexpected source hash")
    result=patch(src.decode('utf-8')).encode('utf-8')
    js=re.search(br'<script type="module">(.*?)</script>',result,re.S).group(1)
    subprocess.run(['node','--input-type=module','--check'],input=js,check=True)
    print("SOURCE_SHA",hashlib.sha256(result).hexdigest(),"SIZE",len(result))
    if len(sys.argv)>2 and sys.argv[2]!="--check-only":Path(sys.argv[2]).write_bytes(result)
