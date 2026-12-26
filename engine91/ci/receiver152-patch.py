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
rep('const contactData108=new Uint8Array(contactSpec108.nx*contactSpec108.ny*contactSpec108.nz*16);','const contactHashCols150=307,contactHashSize150=524288;\nconst contactData108=new Uint8Array((contactSpec108.nx*4+contactHashCols150)*contactSpec108.ny*contactSpec108.nz*4);')
rep('contactSpec108.nx*4,contactSpec108.ny*contactSpec108.nz','contactSpec108.nx*4+contactHashCols150,contactSpec108.ny*contactSpec108.nz')
rep('|surface126|','|surface152|');rep('next[next.length-1]!==126','next[next.length-1]!==152')
rep('const {nx,ny,nz,lo,hi,radius,quality}=spec,N=nx*ny*nz,reach=Math.max(radius,spec.reach||.65);','const {nx,ny,nz,lo,hi,radius,quality}=spec,N=nx*ny*nz,reach=Math.max(radius,spec.reach||.65),hashCols=307,hashSize=524288,width150=nx*4+hashCols;')
rep('new Uint8Array(N*16)','new Uint8Array(width150*ny*nz*4)')
rep('nx*4*(y+ny*z)','width150*(y+ny*z)',2);rep('nx*4*(face.row+j)','width150*(face.row+j)')
rep(' result[result.length-1]=126; // reject old complete-state contact buffers',r""" // Sparse signed receiver microcells in unused/new atlas columns, avoiding
 // a coarse trilinear minimum shared by unrelated surfaces. Each key encodes
 // 5cm tangential bins plus ~12.5mm depth along its dominant signed normal.
 const spacing=[(hi[0]-lo[0])/(nx-1),(hi[1]-lo[1])/(ny-1),(hi[2]-lo[2])/(nz-1)],mx=nx*2,my=ny*2,mz=nz*2;
 const survey={samples:0,rays:0,near:0,open:0,collisions:0,retained:0,deleted:0};
 const hashIndex=slot=>4*(nx*4+slot%hashCols+width150*Math.floor(slot/hashCols));
 const getKey=i=>result[i]+256*result[i+1]+65536*result[i+2];
 const put=(i,key,v)=>{result[i]=key%256;result[i+1]=Math.floor(key/256)%256;result[i+2]=Math.floor(key/65536);result[i+3]=v;};
 const tomb=16777215;
 function hash(key){return (key%1024*503+Math.floor(key/1024)*251)%hashSize;}
 function find(key){const h=hash(key);let free=-1;for(let j=0;j<8;j++){const i=hashIndex((h+j)%hashSize),k=getKey(i);if(k===key)return [i,true];if(k===tomb&&free<0)free=i;if(k===0)return [free>=0?free:i,false];}return [free,false];}
 function regionPoint(p){return !region||p.every((v,k)=>v>=region.lo[k]-spacing[k]&&v<=region.hi[k]+spacing[k]);}
 if(!region){for(let row=0;row<ny*nz;row++)result.fill(0,4*(nx*4+width150*row),4*width150*(row+1));}
 else{
  // Preserve open-addressing probe chains on partial geometry refresh.
  // Delete only the old local bins which are recalculated below; compact
  // tombstones if the table has accumulated many partial updates.
  let tombs=0;
  for(let slot=0;slot<hashSize;slot++){const i=hashIndex(slot),key=getKey(i);if(key===tomb){tombs++;continue;}if(!key)continue;
   const cell=Math.floor((key-1)/24),x=cell%mx,y=Math.floor(cell/mx)%my,z=Math.floor(cell/(mx*my)),p=[x,y,z].map((v,k)=>lo[k]+(v+.5)*spacing[k]*.5);
   if(regionPoint(p)){put(i,tomb,0);survey.deleted++;tombs++;}else survey.retained++;
  }
  if(tombs>hashSize*.10){const live=[];for(let slot=0;slot<hashSize;slot++){const i=hashIndex(slot),k=getKey(i);if(k&&k!==tomb)live.push(k,result[i+3]);put(i,0,0);}for(let a=0;a<live.length;a+=2){const [i]=find(live[a]);if(i>=0)put(i,live[a],live[a+1]);else survey.collisions++;}}
 }
 function roomBoundary(p,n){return n[1]<-.999&&Math.abs(p[1]-2.65)<.0025||n[0]<-.999&&Math.abs(p[0]-2.45)<.0025||n[0]>.999&&Math.abs(p[0]+2.45)<.0025||n[2]<-.999&&Math.abs(p[2]-2.80)<.0025||n[2]>.999&&Math.abs(p[2]+2.80)<.0025||n[1]>.999&&(Math.abs(p[1])<.0008||Math.abs(p[1]-.0185)<.0008);}
 function surface(p,n){
  if(roomBoundary(p,n)||p.some((v,k)=>v<lo[k]||v>hi[k])||!regionPoint(p))return;
  const g=p.map((v,k)=>(v-lo[k])/spacing[k]*2),b=g.map(Math.floor),a=n.map(Math.abs),k=a[0]>=a[1]&&a[0]>=a[2]?0:a[1]>=a[2]?1:2,dir=k+(n[k]<0?3:0);
  const key=(b[0]+mx*(b[1]+my*b[2]))*24+dir*4+Math.min(3,Math.floor((g[k]-b[k])*4))+1;
  survey.samples++;const [i,found]=find(key);if(found)return;if(i<0){survey.collisions++;return;}
  const o=p.map((v,k)=>v+n[k]*.0005),hit=ray(o,n,reach,2,.0002);survey.rays++;
  const v=Number.isFinite(hit)?Math.floor(255*Math.max(0,Math.min(1,(hit+.0005)/reach))):255;put(i,key,v);
  if(v<75)survey.near++;if(v>=149)survey.open++;
 }
 for(let j=0;j<geom.length;j+=12){
  const n=[geom[j+9],geom[j+10],geom[j+11]],nl=Math.hypot(...n);if(nl<.8||!Number.isFinite(nl))continue;for(let k=0;k<3;k++)n[k]/=nl;
  const p=[geom[j],geom[j+1],geom[j+2]],e=[geom[j+3],geom[j+4],geom[j+5]],f=[geom[j+6],geom[j+7],geom[j+8]],q=p.map((v,k)=>v+e[k]),r=p.map((v,k)=>v+f[k]);
  if(roomBoundary(p,n)&&roomBoundary(q,n)&&roomBoundary(r,n))continue;
  if(region&&p.some((v,k)=>Math.max(v,q[k],r[k])<region.lo[k]-spacing[k]||Math.min(v,q[k],r[k])>region.hi[k]+spacing[k]))continue;
  const steps=Math.max(1,Math.ceil(Math.max(Math.hypot(...e),Math.hypot(...f),Math.hypot(...e.map((v,k)=>v-f[k])))/.05));
  if(steps>1){for(let u=0;u<steps;u++)for(let v=0;v<steps-u;v++){
   surface(p.map((q,k)=>q+e[k]*(u+1/3)/steps+f[k]*(v+1/3)/steps),n);
   if(u+v<steps-1)surface(p.map((q,k)=>q+e[k]*(u+2/3)/steps+f[k]*(v+2/3)/steps),n);
  }}else surface(p.map((q,k)=>q+(e[k]+f[k])/3),n);
  if((j%24576)===0){progress(N+boundaryTotal123);if(pause)await pause();}
 }
 result[result.length-1]=152; // reject old receiver schema""")
rep('boundaryDirections123:num123};','boundaryDirections123:num123,receiverClearance150:survey};')
# keep original alpha addressing and four original RGB panels in the widened atlas.
rep('vec2(204.0,1708.0)','vec2(511.0,1708.0)')
rep('uv+vec2(.5,0.0)).a','uv+vec2(102.0/511.0,0.0)).a')
rep('uv+vec2(.75,0.0)).a','uv+vec2(153.0/511.0,0.0)).a')
rep('boundary+vec2(.25,0.0)).a','boundary+vec2(51.0/511.0,0.0)).a')
rep('(g.x+.5)/204.0+.5','(g.x+.5)/511.0+102.0/511.0')
rep('(g.x+.5)/204.0,','(g.x+.5)/511.0,')
rep('signAxis<0.0?.25:0.0','signAxis<0.0?51.0/511.0:0.0')
rep('a+vec2(.25,0.0)','a+vec2(51.0/511.0,0.0)',2)
rep('b+vec2(.25,0.0)','b+vec2(51.0/511.0,0.0)',2)
rep('negative119>positive119?.25:0.0','negative119>positive119?51.0/511.0:0.0')
rep('float boundaryRoomReturn124(vec2 uv,vec3 p){',r'''float receiverClearance150(vec3 p,vec3 n,vec2 boundary){
 if(boundary.x>=0.0)return boundaryClearance123(boundary,p);
 if(shelterReady111<0.5)return .65;
 vec3 q=(p-vec3(-2.5,0.0,-3.04))/vec3(5.0,2.65,5.9);
 if(any(lessThan(q,vec3(0.0)))||any(greaterThan(q,vec3(1.0))))return .65;
 vec3 g=clamp(q,0.0,1.0)*vec3(100.0,54.0,120.0),b=floor(g),na=abs(n);
 bool x=na.x>=na.y&&na.x>=na.z,y=!x&&na.y>=na.z;
 float axis=x?0.0:y?1.0:2.0,component=x?n.x:y?n.y:n.z,fracAxis=x?g.x-b.x:y?g.y-b.y:g.z-b.z;
 float key=(b.x+102.0*(b.y+56.0*b.z))*24.0+(axis+(component<0.0?3.0:0.0))*4.0+min(3.0,floor(fracAxis*4.0))+1.0;
 float h=mod(mod(key,1024.0)*503.0+floor(key/1024.0)*251.0,524288.0);
 for(int j=0;j<8;j++){
  float slot=mod(h+float(j),524288.0);
  vec2 uv=vec2((204.0+mod(slot,307.0)+.5)/511.0,(floor(slot/307.0)+.5)/1708.0);
  vec4 v=texture2D(contactTex108,uv);vec3 bytes=floor(v.rgb*255.0+vec3(.5));float k=dot(bytes,vec3(1.0,256.0,65536.0));
  if(k==key)return .65*v.a;if(k<.5)break;
 }
 // No matching local receiver: preserve the old open-space lookup.
 return .65;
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
rep('grouped-geometry93-stage78-radiance-window-wardrobe','grouped-geometry93-stage78-receiver152-experiment')
rep('packedSources121-boundaryReceiver124-retained125-floor126','packedSources121-boundaryReceiver124-retained125-floor126-receiver152')
out.write_text(s)
m=re.search(r'<script type="module">(.*?)</script>',s,re.S);assert m
print(hashlib.sha256(out.read_bytes()).hexdigest())
