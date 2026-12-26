#!/usr/bin/env python3
"""Replace only legacy wardrobe AABB probe exclusions with oriented actual-geometry winding validity.
All other furniture blockers, source rays, sampler budget and shaders unchanged.
Usage: ... INPUT OUTPUT [--rebase EXPECTED_SHA256]
"""
from pathlib import Path
import argparse,hashlib
a=argparse.ArgumentParser();a.add_argument('input',type=Path);a.add_argument('output',type=Path);a.add_argument('--rebase');o=a.parse_args();s=o.input.read_text();h=hashlib.sha256(s.encode()).hexdigest();assert h=='3d7123615f4acfa6fe94d1e151c54e328f52ef2ce72ba64434e0d3a03a1bcbd4',h
def rep(x,y,n=1):
 global s
 assert s.count(x)==n,(x[:120],s.count(x),n);s=s.replace(x,y)
# Tag only actual wardrobe triangles during existing transport collection;
# no additional packet bytes, no shader sampler, no source ray changes.
rep('function collectGI91(root){','''const wardrobeBounds129={lo:[Infinity,Infinity,Infinity],hi:[-Infinity,-Infinity,-Infinity],triangles:0};
function collectGI91(root){''')
rep('for(let parent=o;parent;parent=parent.parent)if(parent===yard269||!parent.visible)return;','''let ward129=false;for(let parent=o;parent;parent=parent.parent){if(parent===yard269||!parent.visible)return;if(parent.userData.referenceFurniture105==='wardrobe')ward129=true;}''')
rep('base:span.base});audit.triangles++;','''base:span.base});audit.triangles++;
    if(ward129){tris320[tris320.length-1].ward129=o.id;wardrobeBounds129.triangles++;const mn=[xmin,ymin,zmin],mx=[xmax,ymax,zmax];for(let k=0;k<3;k++){wardrobeBounds129.lo[k]=Math.min(wardrobeBounds129.lo[k],mn[k]);wardrobeBounds129.hi[k]=Math.max(wardrobeBounds129.hi[k],mx[k]);}}''')
# Actual opaque wardrobe winding, not hard occupancy AABB. Nearest exit
# normal alone fails overlapping panel joins. Count oriented crossings in
# opposite directions, merge exact co-planar triangle-edge duplicates.
anchor='const bvh320=await workerBVH850(validTris850);'
rep(anchor,anchor+'''
function wardrobeWinding129(p,d,max=6){
 const dx=d[0],dy=d[1],dz=d[2],px=p[0],py=p[1],pz=p[2],iv=d.map(v=>1/v),hits=new Map();
 function visit(node){if(!node)return;let lo=0,hi=max;for(let k=0;k<3;k++){if(Math.abs(d[k])<1e-9){if(p[k]<node.mn[k]||p[k]>node.mx[k])return;continue;}const a=(node.mn[k]-p[k])*iv[k],b=(node.mx[k]-p[k])*iv[k];lo=Math.max(lo,Math.min(a,b));hi=Math.min(hi,Math.max(a,b));if(lo>hi)return;}
  if(!node.a){visit(node.left);visit(node.right);return;}
  for(const t of node.a){if(!t.ward129)continue;const ex=t.e[0],ey=t.e[1],ez=t.e[2],fx=t.f[0],fy=t.f[1],fz=t.f[2],hx=dy*fz-dz*fy,hy=dz*fx-dx*fz,hz=dx*fy-dy*fx,det=ex*hx+ey*hy+ez*hz;if(Math.abs(det)<1e-9)continue;
   const inv=1/det,sx=px-t.p[0],sy=py-t.p[1],sz=pz-t.p[2],u=(sx*hx+sy*hy+sz*hz)*inv;if(u<0||u>1)continue;
   const qx=sy*ez-sz*ey,qy=sz*ex-sx*ez,qz=sx*ey-sy*ex,v=(dx*qx+dy*qy+dz*qz)*inv;if(v<0||u+v>1)continue;
   const z=(fx*qx+fy*qy+fz*qz)*inv;if(z>.0002&&z<max){let a=hits.get(t.ward129);if(!a){a=[];hits.set(t.ward129,a);}a.push([z,det<0?1:-1]);}
  }
 }
 visit(bvh320);const result=new Map();for(const [id,a] of hits){a.sort((x,y)=>x[0]-y[0]);let w=0;for(let i=0;i<a.length;){const t=a[i][0];let pos=false,neg=false,j=i;while(j<a.length&&Math.abs(a[j][0]-t)<1e-7){if(a[j][1]>0)pos=true;else neg=true;j++;}w+=Number(pos)-Number(neg);i=j;}if(w>0)result.set(id,w);}return result;
}
const wardrobeDirs129=[[1,.173,.319],[.231,1,.147],[.137,.287,1]].map(d=>{const l=Math.hypot(...d),p=d.map(x=>x/l);return [p,p.map(x=>-x)];});
function wardrobeSolid129(p){const pairs=new Map();for(const [a,b] of wardrobeDirs129){const A=wardrobeWinding129(p,a),B=wardrobeWinding129(p,b);for(const id of A.keys())if(B.has(id)){const n=(pairs.get(id)||0)+1;if(n>=2)return true;pairs.set(id,n);}}return false;}
const legacyWardrobe129=b=>b[0]===2.08&&b[2]===1.87||b[0]===1.28&&b[2]===2.49;
async function probeValidity129(dims,position,kind){
 const [nx,ny,nz]=dims,result=new Uint8Array(nx*ny*nz),started=performance.now();let candidates=0,solid=0,reopened=0,newSolid=0;
 const inside=(p,b)=>p.every((v,k)=>Math.abs(v-b[k])<b[k+3]/2);
 const other=blockers313.filter(b=>!legacyWardrobe129(b)),legacy=blockers313.filter(legacyWardrobe129);
 const present=wardrobeBounds129.triangles>0;
 for(let z=0;z<nz;z++)for(let y=0;y<ny;y++)for(let x=0;x<nx;x++){
  const p=position(x,y,z),j=x+nx*(y+ny*z);if(other.some(b=>inside(p,b)))continue;
  const old=legacy.some(b=>inside(p,b));if(!present){result[j]=Number(!old);continue;}
  const candidate=p.every((v,k)=>v>=wardrobeBounds129.lo[k]-.001&&v<=wardrobeBounds129.hi[k]+.001);let blocked=false;
  if(candidate){candidates++;blocked=wardrobeSolid129(p);if(blocked){solid++;if(!old)newSolid++;}}
  if(old&&!blocked)reopened++;result[j]=Number(!blocked);if((j&31)===0){const pause=yield323();if(pause)await pause;}
 }
 window.roomProbeOccupancy129=window.roomProbeOccupancy129||{};window.roomProbeOccupancy129[kind]={geometry:state348(),dims,tagged:wardrobeBounds129.triangles,candidates,solid,reopened,newSolid,elapsedMs:Math.round(performance.now()-started)};
 return result;
}
''')
# All six AABB probe validity consumers replaced with the exact same CPU
# geometry mask; worker/main and progressive/final share identical bytes.
old='const liveValid115=new Uint8Array(liveKnown115.length);for(let z=0;z<gz317;z++)for(let y=0;y<gy317;y++)for(let x=0;x<gx317;x++){const p=livePos115(x,y,z);liveValid115[x+gx317*(y+gy317*z)]=Number(!blockers313.some(b=>p.every((v,k)=>Math.abs(v-b[k])<b[k+3]/2)));}'
rep(old,'const liveValid115=await probeValidity129([gx317,gy317,gz317],livePos115,\'day\');')
rep('surfaces317,blockers313,gx317,gy317,gz317,giTexSize611,zStart,zEnd,regions','surfaces317,probeMask129,gx317,gy317,gz317,giTexSize611,zStart,zEnd,regions')
rep('surfaces317,blockers313,gx317,gy317,gz317,giTexSize611,regions:local358?regions358:null','surfaces317,probeMask129:liveValid115,gx317,gy317,gz317,giTexSize611,regions:local358?regions358:null')
common='if(blockers313.some(b=>p.every((v,k)=>Math.abs(v-b[k])<b[k+3]/2)))continue;'
rep('sphere318.phaseY=rand317();'+common,'sphere318.phaseY=rand317();if(!probeMask129[globalIndex/3])continue;',1) if False else None
# Worker/main anchors share prefix; use unique random-seed form.
rep('seed317=(317+Math.imul(globalIndex+1,2654435761))>>>0;sphere318.phase=rand317();sphere318.phaseY=rand317();'+common,'seed317=(317+Math.imul(globalIndex+1,2654435761))>>>0;sphere318.phase=rand317();sphere318.phaseY=rand317();if(!probeMask129[globalIndex/3])continue;')
rep('seed317=(317+Math.imul(i+1,2654435761))>>>0;sphere318.phase=rand317();sphere318.phaseY=rand317();'+common,'seed317=(317+Math.imul(i+1,2654435761))>>>0;sphere318.phase=rand317();sphere318.phaseY=rand317();if(!liveValid115[i/3])continue;')
rep('const valid318=new Uint8Array(gx317*gy317*gz317);\nfor(let z=0;z<gz317;z++)for(let y=0;y<gy317;y++)for(let x=0;x<gx317;x++){const p=[-2.5+5*(x+.5)/gx317,2.65*(y+.5)/gy317,-3.04+5.9*(z+.5)/gz317];valid318[x+gx317*(y+gy317*z)]=!blockers313.some(b=>p.every((v,k)=>Math.abs(v-b[k])<b[k+3]/2));}','const valid318=liveValid115.slice();')
rep('const lampNext374=new Uint16Array(lampData374.length), lampValid375=new Uint8Array(lx611*ly611*lz611);','const lampNext374=new Uint16Array(lampData374.length), lampValid375=new Uint8Array(lx611*ly611*lz611);\nconst lampMask129=await probeValidity129([lx611,ly611,lz611],(x,y,z)=>[-2.5+5*x/(lx611-1),2.65*y/(ly611-1),-3.04+5.9*z/(lz611-1)],\'artificial\');')
rep('surfaces317,blockers313,lx611,ly611,lz611,lampSamples611,giTexSize611,focus115}=e.data','surfaces317,probeMask129,lx611,ly611,lz611,lampSamples611,giTexSize611,focus115}=e.data')
rep('surfaces317,blockers313,lx611,ly611,lz611,lampSamples611,giTexSize611,focus115:','surfaces317,probeMask129:lampMask129,lx611,ly611,lz611,lampSamples611,giTexSize611,focus115:')
rep('if(++done%16===0)self.postMessage({done});'+common,'if(++done%16===0)self.postMessage({done});if(!probeMask129[i/4])continue;')
rep('window.roomLightingProgress800.done++;'+common,'window.roomLightingProgress800.done++;if(!lampMask129[i/4])continue;')
assert 'blockers313.some' not in s
rep('version:"9.1-dev",stage:57','version:"9.1-dev",stage:58')
rep('grouped-geometry91-stage57-floor126-wardrobe125-window128|','grouped-geometry91-stage58-occupancy129|')
o.output.write_text(s);print('Input',h,'output',hashlib.sha256(s.encode()).hexdigest())
