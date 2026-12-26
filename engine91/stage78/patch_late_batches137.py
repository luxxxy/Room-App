#!/usr/bin/env python3
"""Exact delivered stage77, runtime-only late same-parent geometry batching."""
import argparse,hashlib,pathlib,re,subprocess
p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('output');p.add_argument('--expected-input-sha',default='a7a4882354711ac02c6c8ba0e6778241eb13fdf8342bcafe5eaee3ed83ca9dba');a=p.parse_args()
raw=pathlib.Path(a.source).read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha==a.expected_input_sha,sha;s=raw.decode()
def one(old,new):
 global s
 assert s.count(old)==1,(old[:90],s.count(old))
 s=s.replace(old,new)
helper=pathlib.Path(__file__).with_name('late_batches137.js').read_text()
assert 'const lateBatch137=' not in s
one('let renderNest103=0,batchesEnabled103=true;',helper+'\nlet renderNest103=0,batchesEnabled103=true;')
old="""const {list,parent,g,m,batch,transforms,cast,receive,order,layers}=entry;
   if(!parent.visible||m.visible===false||m.transparent||m.alphaTest!==0||!m.depthWrite)continue;
   let valid=true;
   for(let i=0;i<list.length;i++){
    const o=list[i];
    if(!batchEligible103(o)||o.parent!==parent||o.geometry!==g||o.material!==m||o.castShadow!==cast||o.receiveShadow!==receive||o.layers.mask!==layers||o.renderOrder!==order){valid=false;break;}
    o.updateMatrix();if(o.matrix.elements.some((v,j)=>v!==transforms[i][j])){valid=false;break;}
   }
   if(!valid)continue;"""
new="""const {list,parent,batch}=entry;
   if(!entryStill137(entry))continue;"""
one(old,new)
one('const used=[];\n try{\n  for(const entry of rigidBatches103){','const used=[];lateBatch137.validationPasses++;\n try{\n  for(const entry of rigidBatches103){')
one('if(renderNest103++)try{return draw();}finally{renderNest103--;}','if(renderNest103++)try{lateBatch137.nestedRenderBypasses++;return draw();}finally{renderNest103--;}')
one('lighting278(0,true);ceiling284();const uploaded281=new Set();','lighting278(0,true);ceiling284();prepareLateRigidBatches137();const uploaded281=new Set();')
# All six real CubeCamera faces have the same synchronous scene world state;
# reflectors hidden, shadows disabled by existing probe path. Keep exact
# batching transaction around cube update instead of validating six times.
one('runtimeProfile135.scope("probeCapture",()=>camera350.update(r,scene));','runtimeProfile135.scope("probeCapture",()=>{lateBatch137.probeScopes++;return withRigidBatches103(()=>camera350.update(r,scene));});')
assert not pathlib.Path(a.output).exists()
for m in re.findall(r'<script\b[^>]*type=["\']module["\'][^>]*>(.*?)</script>',s,re.S):subprocess.run(['node','--input-type=module','--check'],input=m.encode(),check=True)
pathlib.Path(a.output).write_text(s);print('source',sha,'output',hashlib.sha256(s.encode()).hexdigest())
