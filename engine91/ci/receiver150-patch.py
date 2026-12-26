#!/usr/bin/env python3
"""Stage78 receiver clearance experiment. Exact source, separate output, no new sampler."""
import argparse,hashlib,pathlib,re,subprocess
P=argparse.ArgumentParser();P.add_argument('source');P.add_argument('output');a=P.parse_args()
src=pathlib.Path(a.source);out=pathlib.Path(a.output);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220'
assert not out.exists() and out!=src
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a,s.count(a),n)
 s=s.replace(a,b)
rep('contactSpec108.nx*contactSpec108.ny*contactSpec108.nz*16','contactSpec108.nx*contactSpec108.ny*contactSpec108.nz*24')
rep('contactSpec108.nx*4,contactSpec108.ny*contactSpec108.nz','contactSpec108.nx*6,contactSpec108.ny*contactSpec108.nz')
rep('|surface126|','|surface150|');rep('next[next.length-1]!==126','next[next.length-1]!==150')
rep('new Uint8Array(N*16)','new Uint8Array(N*24)')
rep('nx*4*(y+ny*z)','nx*6*(y+ny*z)',2);rep('nx*4*(face.row+j)','nx*6*(face.row+j)')
rep(' result[result.length-1]=126; // reject old complete-state contact buffers',r''' // Two packed RGB panels store measured *receiver* normal clearance,
 // not an ambient multiplier. Signed dominant normal classes share the
 // same contact sampler; the existing room boundary atlas is untouched.
 const spacing=[(hi[0]-lo[0])/(nx-1),(hi[1]-lo[1])/(ny-1),(hi[2]-lo[2])/(nz-1)],dims=[nx,ny,nz];
 const validNode=(x,y,z)=>!region||[x,y,z].every((v,k)=>lo[k]+v*spacing[k]>=region.lo[k]&&lo[k]+v*spacing[k]<=region.hi[k]);
 const at=(x,y,z,k)=>4*(x+nx*6*(y+ny*z)+(k<3?4:5)*nx)+(k%3);
 if(region)for(let z=0;z<nz;z++)for(let y=0;y<ny;y++)for(let x=0;x<nx;x++)if(validNode(x,y,z))for(let k=0;k<6;k++)result[at(x,y,z,k)]=255;
 // Deduplicate only within a half-cell microbin and normal class.
 // Dense tessellation does not consume disproportionately many BVH rays.
 const seen=new Uint8Array(N*8*6),survey={samples:0,rays:0,near:0,updated:0};
 function roomBoundary(p,n){return n[1]<-.999&&Math.abs(p[1]-2.65)<.0025||n[0]<-.999&&Math.abs(p[0]-2.45)<.0025||n[0]>.999&&Math.abs(p[0]+2.45)<.0025||n[2]<-.999&&Math.abs(p[2]-2.80)<.0025||n[2]>.999&&Math.abs(p[2]+2.80)<.0025||n[1]>.999&&(Math.abs(p[1])<.0008||Math.abs(p[1]-.0185)<.0008);}
 function surface(p,n){
  if(roomBoundary(p,n)||p.some((v,k)=>v<lo[k]||v>hi[k]))return;
  if(region&&p.some((v,k)=>v<region.lo[k]-spacing[k]||v>region.hi[k]+spacing[k]))return;
  const g=p.map((v,k)=>(v-lo[k])/spacing[k]),bb=g.map((v,k)=>Math.min(dims[k]-1,Math.floor(v))),hh=bb.map((v,k)=>Math.min(dims[k]-1,v+1));
  const ax=Math.abs(n[0]),ay=Math.abs(n[1]),az=Math.abs(n[2]),m=Math.max(ax,ay,az),k0=ax>=ay&&ax>=az?0:ay>=az?1:2,dir=k0+(n[k0]<0?3:0);
  const oct=(g[0]-bb[0]>=.5?1:0)+(g[1]-bb[1]>=.5?2:0)+(g[2]-bb[2]>=.5?4:0),key=6*(8*(bb[0]+nx*(bb[1]+ny*bb[2]))+oct)+dir;
  survey.samples++;if(seen[key])return;seen[key]=1;
  const o=p.map((v,k)=>v+n[k]*.0005),hit=ray(o,n,reach,2,.0002);survey.rays++;
  if(!Number.isFinite(hit)||hit>=reach)return;
  // Floor at byte precision; all eight interpolation endpoints must
  // be on the measured side of the obstruction. Small margin offsets
  // representative-point uncertainty; never increase measured distance.
  const v=Math.floor(255*Math.max(0,Math.min(1,(hit+.0005)/reach)));if(v<75)survey.near++;
  for(let dz=0;dz<2;dz++)for(let dy=0;dy<2;dy++)for(let dx=0;dx<2;dx++){
   const x=dx?hh[0]:bb[0],y=dy?hh[1]:bb[1],z=dz?hh[2]:bb[2];if(!validNode(x,y,z))continue;
   for(let k=0;k<3;k++)if(Math.abs(n[k])>=m*.75){const i=at(x,y,z,k+(n[k]<0?3:0));if(v<result[i]){result[i]=v;survey.updated++;}}
  }
 }
 for(let j=0;j<geom.length;j+=12){
  const n=[geom[j+9],geom[j+10],geom[j+11]],nl=Math.hypot(...n);if(nl<.8||!Number.isFinite(nl))continue;for(let k=0;k<3;k++)n[k]/=nl;
  const p=[geom[j],geom[j+1],geom[j+2]],e=[geom[j+3],geom[j+4],geom[j+5]],f=[geom[j+6],geom[j+7],geom[j+8]];
  const steps=Math.max(1,Math.ceil(Math.max(Math.hypot(...e),Math.hypot(...f),Math.hypot(...e.map((v,k)=>v-f[k])))/.075));
  // Uniform triangular subdivisions; no artificial wall proxy.
  if(steps>1){for(let u=0;u<steps;u++)for(let v=0;v<steps-u;v++){
   surface(p.map((q,k)=>q+e[k]*(u+1/3)/steps+f[k]*(v+1/3)/steps),n);
   if(u+v<steps-1)surface(p.map((q,k)=>q+e[k]*(u+2/3)/steps+f[k]*(v+2/3)/steps),n);
  }}else surface(p.map((q,k)=>q+(e[k]+f[k])/3),n);
  if((j%24576)===0){progress(N+boundaryTotal123);if(pause)await pause();}
 }
 result[result.length-1]=150; // reject old receiver schema''')
rep('boundaryDirections123:num123};','boundaryDirections123:num123,receiverClearance150:survey};')
# keep original alpha addressing and four original RGB panels in the widened atlas.
rep('vec2(204.0,1708.0)','vec2(306.0,1708.0)')
rep('uv+vec2(.5,0.0)).a','uv+vec2(2.0/6.0,0.0)).a')
rep('uv+vec2(.75,0.0)).a','uv+vec2(3.0/6.0,0.0)).a')
rep('boundary+vec2(.25,0.0)).a','boundary+vec2(1.0/6.0,0.0)).a')
rep('(g.x+.5)/204.0+.5','(g.x+.5)/306.0+2.0/6.0')
rep('(g.x+.5)/204.0,','(g.x+.5)/306.0,')
rep('signAxis<0.0?.25:0.0','signAxis<0.0?1.0/6.0:0.0')
rep('a+vec2(.25,0.0)','a+vec2(1.0/6.0,0.0)',2)
rep('b+vec2(.25,0.0)','b+vec2(1.0/6.0,0.0)',2)
rep('negative119>positive119?.25:0.0','negative119>positive119?1.0/6.0:0.0')
rep('float boundaryRoomReturn124(vec2 uv,vec3 p){',r'''float receiverClearance150(vec3 p,vec3 n,vec2 boundary){
 if(boundary.x>=0.0)return boundaryClearance123(boundary,p);
 if(shelterReady111<0.5)return .65;
 vec3 q=(p-vec3(-2.5,0.0,-3.04))/vec3(5.0,2.65,5.9);
 if(any(lessThan(q,vec3(0.0)))||any(greaterThan(q,vec3(1.0))))return .65;
 vec3 g=clamp(q,0.0,1.0)*vec3(50.0,27.0,60.0);float z=floor(g.z),zz=min(60.0,z+1.0),f=fract(g.z);
 vec2 a=vec2((g.x+.5)/306.0+4.0/6.0,(g.y+.5+z*28.0)/1708.0),b=vec2(a.x,(g.y+.5+zz*28.0)/1708.0);
 vec3 na=abs(n);float mx=max(na.x,max(na.y,na.z));
 // Select the measured signed normal class; do not average the opposite
 // face of an opaque panel with this receiver's available space.
 float signAxis=na.x>=na.y&&na.x>=na.z?n.x:na.y>=na.z?n.y:n.z;
 vec2 off=vec2(signAxis<0.0?1.0/6.0:0.0,0.0);
 vec3 v=mix(texture2D(contactTex108,a+off).rgb,texture2D(contactTex108,b+off).rgb,f);
 float d=na.x>=na.y&&na.x>=na.z?v.x:na.y>=na.z?v.y:v.z;
 return .65*d;
}
float boundaryRoomReturn124(vec2 uv,vec3 p){''')
# clearance only, no extra darkening term for non-boundary receivers: existing
# support risk applies to all receivers but now measures true directional escape.
rep('float clear123=boundaryClearance123(receiver123,roomPos281);','float clear123=receiverClearance150(roomPos281,wn312,receiver123);')
# keep the clamp genuinely within millimeter scale measured gaps, not fixed 8mm floor.
rep('float minOffset126=floorReceiver126?.0003:.008;\nfloat backMin126=floorReceiver126?.0003:.012;','float minOffset126=floorReceiver126?.0003:(receiver123.x<0.0?.0003:.008);\nfloat backMin126=floorReceiver126?.0003:(receiver123.x<0.0?.0003:.012);')
rep('float worldEscape111(vec3 p,vec3 n,vec2 boundary){','float worldEscape111(vec3 p,vec3 n,vec2 boundary,float receiverClear){')
rep('vec3 q=p+n*.050;','vec3 q=p+n*min(.050,max(.0003,receiverClear*.45));')
rep('float worldContact108(vec3 p,vec3 n,vec2 boundary){','float worldContact108(vec3 p,vec3 n,vec2 boundary,float receiverClear){')
rep('vec3 q=p+n*.086;','vec3 q=p+n*min(.086,max(.0003,receiverClear*.45));')
rep('proxyEscape128=worldEscape111(roomPos281,proxyNormal128,proxyReceiver128);','proxyEscape128=worldEscape111(roomPos281,proxyNormal128,proxyReceiver128,receiverClearance150(roomPos281,proxyNormal128,proxyReceiver128));')
rep('float escape111=worldEscape111(roomPos281,wn312,receiver123);','float escape111=worldEscape111(roomPos281,wn312,receiver123,clear123);')
rep('worldContact108(roomPos281,wn312,receiver123)','worldContact108(roomPos281,wn312,receiver123,clear123)',2)
# Existing cavity energy support is retained only for original exact plane receivers.
# Arbitrary furniture gets geometric offsets, not a second AO multiplier.
rep('float probeRisk123=1.0-smoothstep(nominal123*.50,nominal123*1.50,clear123);','float probeRisk123=receiver123.x>=0.0?1.0-smoothstep(nominal123*.50,nominal123*1.50,clear123):0.0;')
rep('grouped-geometry93-stage78-radiance-window-wardrobe','grouped-geometry93-stage78-receiver150-experiment')
rep('packedSources121-boundaryReceiver124-retained125-floor126','packedSources121-boundaryReceiver124-retained125-floor126-receiver150')
out.write_text(s)
m=re.search(r'<script type="module">(.*?)</script>',s,re.S);assert m
print(hashlib.sha256(out.read_bytes()).hexdigest())
