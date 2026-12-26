"""QA-only injection into exact candidate; never ship this diagnostic.
Run on actual scene during the first closed and first changed-wardrobe bake.
Compare BVH direct and nearest-hit rays with an independent brute-force pass.
"""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
a="const bvh320=await workerBVH850(validTris850);"
assert s.count(a)==1
s=s.replace(a,a+'''
// QA-only: actual current triangle geometry against independent direct rays.
if((window.roomBVHSceneAudit117?.length||0)<2){
 const f=furniture34.find(f=>f.label==='Шкаф'&&!f.slide),parent=f?.g.parent;
 if(!parent)throw Error('Wardrobe fixture missing');
 parent.updateWorldMatrix(true,true);
 const width=f.g.userData.wardrobeWidth105||.6;
 const pos=(x,y,z)=>parent.localToWorld(new T.Vector3(x,y,z)).toArray();
 const lamp=light.position.toArray(),windowSource=[0,1.55,-3.035],rays=[];
 for(const y of [.66,1.15,1.62]){const q=pos(width*.12,y,-.15);
  rays.push({name:'front'+y,p:pos(width*.12,y,.36),q},{name:'lamp'+y,p:lamp,q},{name:'window'+y,p:windowSource,q});}
 function brute117(p,d,max){
  const [dx,dy,dz]=d,[px,py,pz]=p;let best=null;
  for(const t of validTris850){
   const ex=t.e[0],ey=t.e[1],ez=t.e[2],fx=t.f[0],fy=t.f[1],fz=t.f[2],hx=dy*fz-dz*fy,hy=dz*fx-dx*fz,hz=dx*fy-dy*fx,det=ex*hx+ey*hy+ez*hz;if(Math.abs(det)<1e-9)continue;
   const inv=1/det,sx=px-t.p[0],sy=py-t.p[1],sz=pz-t.p[2],u=(sx*hx+sy*hy+sz*hz)*inv;if(u<0||u>1)continue;
   const qx=sy*ez-sz*ey,qy=sz*ex-sx*ez,qz=sx*ey-sy*ex,v=(dx*qx+dy*qy+dz*qz)*inv;if(v<0||u+v>1)continue;
   const tHit=(fx*qx+fy*qy+fz*qz)*inv;if(tHit>.003&&tHit<max){max=tHit;best=tHit;}
  }return best;
 }
 const result=[];
 for(const v of rays){
  const delta=v.q.map((x,k)=>x-v.p[k]),len=Math.hypot(...delta),d=delta.map(x=>x/len),m=len-.008,b=brute117(v.p,d,m),direct=!!ray320(v.p,d,m),hit=ray320(v.p,d,m,true)?.t??null;
  result.push({name:v.name,direct,hit,brute:b,ok:direct===(b!==null)&&(hit===b||(hit!==null&&b!==null&&Math.abs(hit-b)<1e-9))});const pause=yield323();if(pause)await pause;
 }
 (window.roomBVHSceneAudit117??=[]).push({angle:f.g.rotation.y,triangles:validTris850.length,bvh:window.roomBVH850,results:result,ok:result.every(x=>x.ok)});
}
''')
Path(sys.argv[2]).write_text(s)
