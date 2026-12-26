#!/usr/bin/env python3
"""Independent exact solid occupancy experiment, stage78. No UI/mesh/renderer changes."""
from pathlib import Path
import argparse,hashlib
P=argparse.ArgumentParser();P.add_argument('source');P.add_argument('output');a=P.parse_args()
src=Path(a.source);out=Path(a.output);raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220';assert not out.exists();s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a,s.count(a),n)
 s=s.replace(a,b)
# Tag actual authored root, preserve geometry and existing collider.
rep('rounded(0,.035,0,w+.012,.07,d+.012,cabinetWood,g,.003);block(x,z,d,w);}', 'rounded(0,.035,0,w+.012,.07,d+.012,cabinetWood,g,.003);g.userData.referenceFurniture105="displayCabinet";block(x,z,d,w);}')
rep('const wardrobeBounds129={lo:[Infinity,Infinity,Infinity],hi:[-Infinity,-Infinity,-Infinity],triangles:0};','''const wardrobeBounds129={lo:[Infinity,Infinity,Infinity],hi:[-Infinity,-Infinity,-Infinity],triangles:0};
const solidBounds151=new Map(),solidFamilies151=new Set(['bed','sofa','wardrobe','dresser','displayCabinet']);''')
rep("let ward129=false;for(let parent=o;parent;parent=parent.parent){if(parent===yard269||!parent.visible)return;if(parent.userData.referenceFurniture105==='wardrobe')ward129=true;}","""let ward129=false,family151=null;for(let parent=o;parent;parent=parent.parent){if(parent===yard269||!parent.visible)return;const tag=parent.userData.referenceFurniture105;if(tag==='wardrobe')ward129=true;if(!family151&&solidFamilies151.has(tag))family151=tag;}""")
rep('for(let instance=0;instance<(o.isInstancedMesh?o.count:1);instance++){\n   if(o.isInstancedMesh)', 'for(let instance=0;instance<(o.isInstancedMesh?o.count:1);instance++){\n   const solidID151=family151?o.id+":"+instance:null;\n   if(o.isInstancedMesh)')
rep('if(ward129){tris320[tris320.length-1].ward129=o.id;','''if(family151){const t=tris320[tris320.length-1];t.solid151=solidID151;let b=solidBounds151.get(family151);if(!b){b={lo:[Infinity,Infinity,Infinity],hi:[-Infinity,-Infinity,-Infinity],triangles:0};solidBounds151.set(family151,b);}b.triangles++;for(let k=0;k<3;k++){b.lo[k]=Math.min(b.lo[k],t.mn[k]);b.hi[k]=Math.max(b.hi[k],t.mx[k]);}}
    if(ward129){tris320[tris320.length-1].ward129=o.id;''')
rep('function wardrobeWinding129(p,d,max=6){','function wardrobeWinding129(p,d,max=6,field="ward129"){')
rep('if(!t.ward129)continue;','if(!t[field])continue;')
rep('hits.get(t.ward129)','hits.get(t[field])');rep('hits.set(t.ward129,a)','hits.set(t[field],a)')
rep('function wardrobeSolid129(p){const pairs=new Map();for(const [a,b] of wardrobeDirs129){const A=wardrobeWinding129(p,a),B=wardrobeWinding129(p,b);','function wardrobeSolid129(p,field="ward129"){const pairs=new Map();for(const [a,b] of wardrobeDirs129){const A=wardrobeWinding129(p,a,6,field),B=wardrobeWinding129(p,b,6,field);')
a=s.index('async function probeValidity129(');b=s.index('\nwindow.roomLightingProgress800=',a)
s=s[:a]+'''async function probeValidity129(dims,position,kind){
 const [nx,ny,nz]=dims,result=new Uint8Array(nx*ny*nz),started=performance.now();let candidates=0,solid=0,reopened=0,newSolid=0,oldValid=0,actualValid=0;
 const inside=(p,b)=>p.every((v,k)=>Math.abs(v-b[k])<b[k+3]/2);
 const insideBounds=(p,b)=>p.every((v,k)=>v>=b.lo[k]-.001&&v<=b.hi[k]+.001);
 const oldOther=blockers313.filter(b=>!legacyWardrobe129(b)),legacy=blockers313.filter(legacyWardrobe129);
 const expected=['bed','sofa','displayCabinet','wardrobe','wardrobe','dresser'],fallback=blockers313.filter((b,i)=>!solidBounds151.has(expected[i]));
 const changed={};for(const k of expected)changed[k]={oldBlockedNowOpen:0,oldOpenNowBlocked:0};
 const samples=[];
 for(let z=0;z<nz;z++)for(let y=0;y<ny;y++)for(let x=0;x<nx;x++){
  const p=position(x,y,z),j=x+nx*(y+ny*z),old=oldOther.some(b=>inside(p,b)),oldWard=legacy.some(b=>inside(p,b));
  const wardCandidate=wardrobeBounds129.triangles>0&&insideBounds(p,wardrobeBounds129);
  let oldSolid=old||(window.roomOccupancyAudit151===true&&wardrobeBounds129.triangles?wardCandidate&&wardrobeSolid129(p):oldWard);
  oldValid+=Number(!oldSolid);
  const families=Array.from(solidBounds151).filter(([k,b])=>insideBounds(p,b)).map(([k])=>k);
  // Only reliable opaque closed geometry can replace an authored coarse box.
  // Three opposed oblique winding pairs reject isolated front/back sheets.
  const actualSolid=fallback.some(b=>inside(p,b))||families.length>0&&wardrobeSolid129(p,"solid151");
  if(families.length)candidates++;if(actualSolid)solid++;
  if(oldSolid&&!actualSolid){reopened++;for(let i=0;i<blockers313.length;i++)if(inside(p,blockers313[i]))changed[expected[i]].oldBlockedNowOpen++;if(samples.length<20)samples.push({p,from:"coarse solid",to:"exact free",families});}
  if(!oldSolid&&actualSolid){newSolid++;for(const k of families)changed[k].oldOpenNowBlocked++;if(samples.length<20)samples.push({p,from:"coarse free",to:"exact solid",families});}
  result[j]=Number(!actualSolid);actualValid+=result[j];
  if((j&31)===0){const pause=yield323();if(pause)await pause;}
 }
 window.roomProbeOccupancy129=window.roomProbeOccupancy129||{};window.roomProbeOccupancy129[kind]={geometry:state348(),dims,tagged:wardrobeBounds129.triangles,candidates,solid,reopened,newSolid,oldValid,actualValid,baselineExact:window.roomOccupancyAudit151===true,changed,samples,solidFamilies:Array.from(solidBounds151),fallback:expected.filter(k=>!solidBounds151.has(k)),elapsedMs:Math.round(performance.now()-started)};
 return result;
}
'''+s[b:]
rep('grouped-geometry93-stage78-radiance-window-wardrobe','grouped-geometry93-stage78-solid151-experiment')
out.write_text(s);print(hashlib.sha256(out.read_bytes()).hexdigest())
