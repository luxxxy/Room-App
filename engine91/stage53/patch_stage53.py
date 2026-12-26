#!/usr/bin/env python3
"""Stage47/TEST9 geometry-aware boundary receiver contact/shelter patch.
No new textures or shader samplers; spare alpha panels in existing atlas.
Apply after geometry/window edits; unique anchors guard all rewrites.
Usage: patch_surface_contact124.py INPUT OUTPUT [EXPECTED_SHA256]
"""
from pathlib import Path
import sys, hashlib
if len(sys.argv) not in (3,4): raise SystemExit(__doc__)
src,out=map(Path,sys.argv[1:3])
s=src.read_text()
sha=hashlib.sha256(s.encode()).hexdigest()
# Refuse unreviewed inputs without an explicitly pinned expected hash.
known={"c9957f9867c3f44fc1e8a2cca41ccad994753896067e365033ba9688ec45875e"}
assert sha==(sys.argv[3] if len(sys.argv)==4 else sha) and (len(sys.argv)==4 or sha in known),"Unexpected source SHA; supply reviewed exact SHA for rebasing"
assert 'window.roomEngineBuild=Object.freeze({version:"9.1-dev",stage:' in s, "Requires reviewed Room Engine 9.1 candidate"
def rep(old,new):
 global s
 assert s.count(old)==1, f"Expected unique anchor {old[:100]!r}: {s.count(old)}"
 s=s.replace(old,new)
rep("function contactState108(geometry=state348()){return geometry+'|'+(gfx610.horizonSteps===3?3:2);}", "function contactState108(geometry=state348()){return geometry+'|surface124|'+(gfx610.horizonSteps===3?3:2);}")
rep("if(!(next instanceof Uint8Array)||next.length!==contactData108.length)throw Error('World contact atlas size');","if(!(next instanceof Uint8Array)||next.length!==contactData108.length||next[next.length-1]!==124)throw Error('World contact atlas size/receiver schema');")
# preserve packed boundary alpha data during local volume refresh
rep("result.fill(255,i+a*nx*4,i+a*nx*4+4)","result.fill(255,i+a*nx*4,i+a*nx*4+3)")
# extend worker progress accounting without changing its 3D volume total or
# motion locality semantics; callbacks still heartbeat while receiver strip runs.
rep(" progress(N);\n return {result,probes:N,candidates:count,rays,blocked,directions:dirs.length,updated,partial:!!region};",r""" // Boundary receivers use exact origin on the receiving side. Unlike a
 // volume lookup 5–9 cm into the hemisphere, these probes cannot interpolate
 // from the far side of the opposing cabinet through a narrow gap.
 // Spare atlas alpha channels are disjoint from the original RGB volume:
 // panel0 short contact, panel1 wide returned escape, panel2 normal clearance, panel3 first-collision room return.
 // Rows store ceiling, east, west, south and north receiver planes.
 const faces123=[
  {row:0,w:51,h:61,n:[0,-1,0],point:(u,v)=>[-2.44+4.88*u,2.642,-2.79+5.58*v]},
  {row:61,w:28,h:61,n:[-1,0,0],point:(u,v)=>[2.442,.008+2.634*u,-2.79+5.58*v]},
  {row:122,w:28,h:61,n:[1,0,0],point:(u,v)=>[-2.442,.008+2.634*u,-2.79+5.58*v]},
  {row:183,w:51,h:28,n:[0,0,-1],point:(u,v)=>[-2.44+4.88*u,.008+2.634*v,2.792]},
  {row:211,w:51,h:28,n:[0,0,1],point:(u,v)=>[-2.44+4.88*u,.008+2.634*v,-2.792]}
 ];
 const num123=quality>=3?40:24;let boundaryRays123=0,boundaryUpdated123=0,boundaryTotal123=0;
 for(const face of faces123){
  const n=face.n;
  const tangent=n[0]!==0?[0,1,0]:[1,0,0],bitangent=[n[1]*tangent[2]-n[2]*tangent[1],n[2]*tangent[0]-n[0]*tangent[2],n[0]*tangent[1]-n[1]*tangent[0]];
  // Cosine-distributed, equal-weight stratified disk samples. Unlike the
  // 14-direction world field (only five nonzero cosine weights on an axis),
  // 24/40 hemisphere directions resolve the solid angle of nearby shelves
  // without discrete large lobes from single diagonal rays.
  const hemisphere=Array.from({length:num123},(_,j)=>{
   const a=j*2.399963229728653+.38196601125,R=Math.sqrt((j+.5)/num123),Y=Math.sqrt(1-R*R),X=R*Math.cos(a),Z=R*Math.sin(a);
   return n.map((q,k)=>q*Y+tangent[k]*X+bitangent[k]*Z);
  });
  for(let j=0;j<face.h;j++){
   for(let i=0;i<face.w;i++){
    boundaryTotal123++;
    const p=face.point(i/(face.w-1),j/(face.h-1));
    if(region&&p.some((v,k)=>v<region.lo[k]||v>region.hi[k]))continue;
    boundaryUpdated123++;let shortLoss=0,wideLoss=0,cavityReturn124=0;
    for(const dir of hemisphere){
     const sample=ray(p,dir,reach,3);boundaryRays123++;
     const hit=sample?.t;if(!Number.isFinite(hit)||!(hit>0&&hit<reach)){cavityReturn124+=1;continue;}
     const w=Math.max(0,Math.min(1,hit/reach)),returned=Math.max(0,Math.min(.75,.80*sample.albedo));
     wideLoss+=(1-w)*(1-w)*(1-returned);
     // A ray escaping the local cavity can receive room radiance; one hitting
     // opaque material receives a bounded first-reflection fraction. Applied
     // only when normal-clearance proves a narrow receiver cavity.
     cavityReturn124+=returned;
     if(hit<radius){const u=Math.max(0,Math.min(1,(hit-.012)/(radius-.012)));shortLoss+=1-u*u*(3-2*u);}
    }
    const hit=ray(p,n,reach,2);boundaryRays123++;
    const clearance=Number.isFinite(hit)?Math.max(0,Math.min(1,(hit+.008)/reach)):1;
    const k=4*(i+nx*4*(face.row+j))+3;
    result[k]=Math.round(255*Math.max(0,1-shortLoss/num123));
    result[k+nx*4]=Math.round(255*Math.max(0,1-wideLoss/num123));
    result[k+nx*8]=Math.round(255*clearance);
    result[k+nx*12]=Math.round(255*Math.max(0,Math.min(1,cavityReturn124/num123)));
   }
   if((j&3)===0){progress(N+boundaryTotal123);if(pause)await pause();}
  }
 }
 result[result.length-1]=124; // reject old complete-state contact buffers
 progress(N+boundaryTotal123);
 return {result,probes:N,candidates:count,rays,blocked,directions:dirs.length,updated,partial:!!region,boundaryRays123,boundaryUpdated123,boundaryTotal123,boundaryDirections123:num123};""")
# Progress counts all exact boundary probes, not a misleading 100% pause.
rep("day349.length+(needContact114?contactSpec108.nx*contactSpec108.ny*contactSpec108.nz:0)","day349.length+(needContact114?contactSpec108.nx*contactSpec108.ny*contactSpec108.nz+9383:0)")
rep("window.roomLightingProgress800.total=day349.length+contactSpec108.nx*contactSpec108.ny*contactSpec108.nz;","window.roomLightingProgress800.total=day349.length+contactSpec108.nx*contactSpec108.ny*contactSpec108.nz+9383;")
# Exact schema marker rejects obsolete packaged/cache fields; parent also
# changes source identity for new geometry and updates generated seed.
rep("float worldEscape111(vec3 p,vec3 n){\n if(shelterReady111<0.5)return 1.0;","""// The exact flat boundary atlas is packed into alpha, so no additional
// samplers or fragment texture units are required.
vec2 boundaryReceiver123(vec3 p,vec3 n){
 float x=clamp((p.x+2.44)/4.88,0.0,1.0)*50.0;
 float y=clamp((p.y-.008)/2.634,0.0,1.0)*27.0;
 float z=clamp((p.z+2.79)/5.58,0.0,1.0)*60.0;
 vec2 v=vec2(-1.0);
 if(n.y<-.999&&abs(p.y-2.65)<.0025)v=vec2(x,z);
 else if(n.x<-.999&&abs(p.x-2.45)<.0025)v=vec2(y,61.0+z);
 else if(n.x>.999&&abs(p.x+2.45)<.0025)v=vec2(y,122.0+z);
 else if(n.z<-.999&&abs(p.z-2.80)<.0025)v=vec2(x,183.0+y);
 else if(n.z>.999&&abs(p.z+2.80)<.0025)v=vec2(x,211.0+y);
 return v.x<0.0?v:(v+vec2(.5))/vec2(204.0,1708.0);
}
float boundaryClearance123(vec2 uv,vec3 p){
 if(uv.x<0.0||shelterReady111<0.5)return .65;
 float d=.65*texture2D(contactTex108,uv+vec2(.5,0.0)).a;
 return mix(.65,d,contactConfidence114(p));
}
float boundaryRoomReturn124(vec2 uv,vec3 p){
 if(uv.x<0.0||shelterReady111<0.5)return 1.0;
 return mix(1.0,texture2D(contactTex108,uv+vec2(.75,0.0)).a,contactConfidence114(p));
}
float worldEscape111(vec3 p,vec3 n,vec2 boundary){
 if(shelterReady111<0.5)return 1.0;
 if(boundary.x>=0.0)return mix(1.0,texture2D(contactTex108,boundary+vec2(.25,0.0)).a,contactConfidence114(p));""")
rep("float worldContact108(vec3 p,vec3 n){\n if(contactStrength108<=0.0)return 1.0;","""float worldContact108(vec3 p,vec3 n,vec2 boundary){
 if(contactStrength108<=0.0)return 1.0;
 if(boundary.x>=0.0)return mix(1.0,texture2D(contactTex108,boundary).a,contactStrength108*contactConfidence114(p));""")
rep("float escape111=worldEscape111(roomPos281,wn312);", """vec2 receiver123=boundaryReceiver123(roomPos281,wn312);
float clear123=boundaryClearance123(receiver123,roomPos281);
float escape111=worldEscape111(roomPos281,wn312,receiver123);
// When an opaque triangle lies within the coarse probe interpolation
// distance, only the true receiving cavity's open solid angle and material
// return can support diffuse incoming light. Do not apply on open surfaces,
// or to the direct shadowed light terms.
// The narrow side-wall cavity can be smaller than one actual probe
// lattice cell even when it is wider than a fixed hand-tuned threshold.
// Restrict this leakage correction to the vertical room receiver planes;
// ceiling contact remains the exact hemisphere field above.
vec3 dayCell124=vec3(5.0,2.65,5.9)/vec3(${(nx313-1).toFixed(1)},${(ny313-1).toFixed(1)},${(nz313-1).toFixed(1)});
vec3 lampCell124=vec3(5.0,2.65,5.9)/vec3(${(lx611-1).toFixed(1)},${(ly611-1).toFixed(1)},${(lz611-1).toFixed(1)});
float probeCell124=dot(abs(wn312),max(dayCell124,lampCell124));
float cavityRisk124=receiver123.x>=0.0&&abs(wn312.y)<.01?1.0-smoothstep(probeCell124*.25,probeCell124,clear123):0.0;
float cavityReturn124=cavityRisk124>0.0?boundaryRoomReturn124(receiver123,roomPos281):1.0;
// A mostly open hemisphere is not a cavity, even if a single normal
// ray strikes a thin object; use measured angular escape/return as well.
cavityRisk124*=1.0-smoothstep(.45,.75,cavityReturn124);
float cavitySupport124=mix(1.0,cavityReturn124,cavityRisk124);
escape111=mix(escape111,min(escape111,cavityReturn124),cavityRisk124);""")
assert s.count("worldContact108(roomPos281,wn312)")==2; s=s.replace("worldContact108(roomPos281,wn312)","worldContact108(roomPos281,wn312,receiver123)")
# Clamp receiver probe offsets only if verified actual triangle lies closer
# than originally requested offset. Keep offsets identical in open space.
rep("vec3 probe313=roomPos281+wn312*clamp(dot(abs(wn312),cell831)*0.85,0.045,0.16);","""float nominal123=clamp(dot(abs(wn312),cell831)*0.85,0.045,0.16);
float probeOffset123=min(nominal123,max(.008,clear123*.45));
vec3 probe313=roomPos281+wn312*probeOffset123;""")
rep("roomPos281+wn312*0.38-vec3","roomPos281+wn312*min(0.38,max(.012,clear123*.75))-vec3")
# Coarse grid trilinear support can still blend beyond a close opposing
# surface; attenuate only the affected boundary leakage, not genuinely open
# surfaces or direct shadows. Applied to aperture estimate and traced terms
# in proportion to failure of nominal probe spacing relative to clearance.
rep("float irradiance312=8.0*aperture91*vis313;","""float probeRisk123=1.0-smoothstep(nominal123*.50,nominal123*1.50,clear123);
float receiverSupport123=mix(1.0,escape111,probeRisk123);
float irradiance312=8.0*aperture91*vis313*receiverSupport123;
directional316*=receiverSupport123;""")
# A coarse lamp/TV sample offset must likewise stay on receiver side.
rep("roomPos281+wn312*0.075-vec3(-2.5,0.0,-3.04))/vec3(5.0,2.65,5.9),0.0,1.0)*vec3(${(nx313-1).toFixed(1)}","roomPos281+wn312*min(.075,max(.008,clear123*.45))-vec3(-2.5,0.0,-3.04))/vec3(5.0,2.65,5.9),0.0,1.0)*vec3(${(nx313-1).toFixed(1)}")
rep("roomPos281+wn312*0.075-vec3(-2.5,0.0,-3.04))/vec3(5.0,2.65,5.9),0.0,1.0)*vec3(${(lx611-1).toFixed(1)}","roomPos281+wn312*min(.075,max(.008,clear123*.45))-vec3(-2.5,0.0,-3.04))/vec3(5.0,2.65,5.9),0.0,1.0)*vec3(${(lx611-1).toFixed(1)}")
rep("lb374=max(lb374Sample6.rgb,vec3(0.0))/max(lb374Sample6.a,0.25);","lb374=max(lb374Sample6.rgb,vec3(0.0))/max(lb374Sample6.a,0.25)*cavitySupport124;")
rep("tvGI376=max(tvGI376Sample6.rgb,vec3(0.0))/max(tvGI376Sample6.a,0.25);","tvGI376=max(tvGI376Sample6.rgb,vec3(0.0))/max(tvGI376Sample6.a,0.25)*cavitySupport124;")
rep("packedSources121';m.needsUpdate=true;return true;}","packedSources121-boundaryReceiver124';m.needsUpdate=true;return true;}")
rep('version:"9.1-dev",stage:52','version:"9.1-dev",stage:53')
rep('grouped-geometry91-stage52-reflection-reuse|','grouped-geometry91-stage53-boundary-light124|')
out.write_text(s)
print('Input',sha,'output',hashlib.sha256(s.encode()).hexdigest())
