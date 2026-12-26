"""Preserve physically valid old contact probes outside moved geometry; refresh local contact before costly GI. Correct CPU data-texture albedo."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='e79525c8e861b6146b8b3c388e05260e92e2fd837688fccf487c6c49811c46d0'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:36','version:"9.1-dev",stage:37')
rep('grouped-geometry91-stage36-reference-responsive-gi|','grouped-geometry91-stage37-local-contact-albedo|')
a=s.index('const contactStrength108={value:0}');b=s.index('const atlas313=',a)
s=s[:a]+'''const contactStrength108={value:0},shelterReady111={value:0},contactDirtyActive114={value:0},contactDirtyMin114={value:new T.Vector3()},contactDirtyMax114={value:new T.Vector3()};let contactKey108=null,contactBounds114=null,contactDirtyKey114=null,contactRegion114=null;
function contactState108(geometry=state348()){return geometry+'|'+(gfx610.horizonSteps===3?3:2);}
function contactObjects114(){return [door,sash342,cloth,...furniture34.map(f=>f.g),...movable259.map(m=>m.g),...rackWings299.map(a=>a.wing)];}
function contactBox114(o){o.updateWorldMatrix(true,true);const b=new T.Box3().setFromObject(o);return b.isEmpty()?null:b;}
function contactMotionRegion114(geometry=state348()){
 if(!contactKey108||!contactBounds114)return null;
 if(geometry===contactDirtyKey114)return contactRegion114;
 const prior=contactKey108.split('|')[0].split(';'),now=geometry.split(';'),objs=contactObjects114(),bounds=new T.Box3();
 if(prior.length!==now.length||objs.length!==now.length||contactBounds114.length!==objs.length){contactRegion114=null;contactDirtyKey114=geometry;return null;}
 let changed=0;
 for(let i=0;i<objs.length;i++)if(prior[i]!==now[i]){changed++;const a=contactBounds114[i],b=contactBox114(objs[i]);if(a)bounds.union(a);if(b)bounds.union(b);}
 contactDirtyKey114=geometry;
 if(!changed||bounds.isEmpty()){contactRegion114=null;return null;}
 // Contact rays have finite reach, so only probes within reach of either old or
 // new geometry can change. One extra voxel is reserved for interpolation.
 bounds.expandByScalar(contactSpec108.reach+.11);
 contactRegion114={lo:bounds.min.toArray(),hi:bounds.max.toArray(),changed};
 return contactRegion114;
}
function applyContact108(next,key){
 if(!(next instanceof Uint8Array)||next.length!==contactData108.length)throw Error('World contact atlas size');
 contactData108.set(next);contactTex108.needsUpdate=true;contactKey108=key;contactBounds114=contactObjects114().map(contactBox114);contactDirtyKey114=null;contactRegion114=null;contactDirtyActive114.value=0;shelterReady111.value=1;
}
function updateContact108(geometry=state348()){
 const available=!!contactKey108,valid=contactKey108===contactState108(geometry),region=valid?null:contactMotionRegion114(geometry);
 // The only stale values are near changed geometry. Keep the rest of the
 // previous field instead of disabling AO/escape for the entire room.
 contactStrength108.value=gfx610.horizonAO&&available?.68:0;shelterReady111.value=available?1:0;
 contactDirtyActive114.value=region?1:0;
 if(region){contactDirtyMin114.value.fromArray(region.lo);contactDirtyMax114.value.fromArray(region.hi);}
}
window.roomContact108=()=>({key:contactKey108,valid:contactKey108===contactState108(),strength:contactStrength108.value,shelterReady:shelterReady111.value,dirtyRegion:contactRegion114,retained:!!contactKey108,bytes:contactData108.byteLength,grid:[contactSpec108.nx,contactSpec108.ny,contactSpec108.nz],stats:window.roomContactStats108??null});
''' +s[b:]
# Sample the procedural RGBA maps as real albedo, not unsupported canvas drawImage.
rep("function texture345(t){if(tex345.has(t))return tex345.get(t);let data=null;try{const c=document.createElement('canvas');c.width=c.height=giTexSize611;const ctx=c.getContext('2d',{willReadFrequently:true});ctx.drawImage(t.image,0,0,giTexSize611,giTexSize611);data=ctx.getImageData(0,0,giTexSize611,giTexSize611).data;}catch(e){}tex345.set(t,data);return data;}","function texture345(t){if(tex345.has(t))return tex345.get(t);let data=null;try{data=readGiPixels114(t,giTexSize611);}catch(e){}tex345.set(t,data);return data;}")
rep("function sampleAlbedo294(m,out){\n const img=m.map?.image;if(!img)return;","""function readGiPixels114(t,size){
 const img=t?.image;if(!img)return null;
 if(img.data&&img.width>0&&img.height>0){
  const n=img.width*img.height,channels=img.data.length/n;
  if((channels!==4&&channels!==3)||!(img.data instanceof Uint8Array||img.data instanceof Uint8ClampedArray))return null;
  const out=new Uint8ClampedArray(size*size*4);
  for(let y=0;y<size;y++)for(let x=0;x<size;x++){
   const j=channels*(Math.min(img.width-1,Math.floor((x+.5)*img.width/size))+img.width*Math.min(img.height-1,Math.floor((y+.5)*img.height/size))),i=4*(x+y*size);
   out[i]=img.data[j];out[i+1]=img.data[j+1];out[i+2]=img.data[j+2];out[i+3]=channels===4?img.data[j+3]:255;
  }return out;
 }
 const c=document.createElement('canvas');c.width=c.height=size;const ctx=c.getContext('2d',{willReadFrequently:true});ctx.drawImage(img,0,0,size,size);return ctx.getImageData(0,0,size,size).data;
}
function sampleAlbedo294(m,out){
 const img=m.map?.image;if(!img)return;""")
rep("try{const c=document.createElement('canvas');c.width=c.height=32;const ctx=c.getContext('2d',{willReadFrequently:true});ctx.drawImage(img,0,0,32,32);const a=ctx.getImageData(0,0,32,32).data;let r=0,g=0,b=0,n=0;","try{const a=readGiPixels114(m.map,32);if(!a)return;let r=0,g=0,b=0,n=0;")
# A partial contact solve keeps exact data at probes whose ray segments cannot
# intersect any moved geometry, and recomputes all candidates inside dirty AABB.
rep("const result=new Uint8Array(N*16);result.fill(255);\n let count=0,rays=0,blocked=0,done=0;","const result=spec.prior?new Uint8Array(spec.prior):new Uint8Array(N*16);if(!spec.prior)result.fill(255);\n const region=spec.region||null;let count=0,rays=0,blocked=0,done=0,updated=0;")
rep("done++;if(D[addr(x,y,z)]<=0){if((done&511)===0)progress(done);continue;}\n    p[0]=lo[0]+(hi[0]-lo[0])*x/(nx-1);count++;sums.fill(0);wideSums111.fill(0);","""done++;p[0]=lo[0]+(hi[0]-lo[0])*x/(nx-1);
    if(region&&p.some((v,k)=>v<region.lo[k]||v>region.hi[k])){if((done&511)===0)progress(done);continue;}
    updated++;
    if(D[addr(x,y,z)]<=0){if(region){const i=4*(x+nx*4*(y+ny*z));for(let a=0;a<4;a++)result.fill(255,i+a*nx*4,i+a*nx*4+4);}if((done&511)===0)progress(done);continue;}
    count++;sums.fill(0);wideSums111.fill(0);""")
rep("return {result,probes:N,candidates:count,rays,blocked,directions:dirs.length};","return {result,probes:N,candidates:count,rays,blocked,directions:dirs.length,updated,partial:!!region};")
# refresh after scene BVH is available, before tracing indirect light. No
# stale-geometry result committed if snapshot changed during computation.
rep("if(!dynamicOnly348){\n// 8.5 batch 2: persistent daylight atlas","""const region114=contactMotionRegion114(state348()),contactKey114=contactState108();
if(region114&&contactKey108&&contactKey108.split('|').at(-1)===contactKey114.split('|').at(-1)&&contactKey108!==contactKey114){
 const started114=performance.now(),packet114=await getTransportPacket91(),ray114=makePackedRay91(packet114,null);
 const next114=await computeContact108(packet114,{...contactSpec108,quality:gfx610.horizonSteps===3?3:2,region:region114,prior:contactData108},ray114,()=>{},()=>yield323());
 checkStale113(true);if(contactState108()===contactKey114){applyContact108(next114.result,contactKey114);window.roomContactStats108={...next114,result:undefined,worker:false,elapsedMs:Math.round(performance.now()-started114),local:true};window.roomContactLocal114={updated:next114.updated,total:next114.probes,elapsedMs:Math.round(performance.now()-started114),changed:region114.changed};}
}
if(!dynamicOnly348){
// 8.5 batch 2: persistent daylight atlas""")
# Shader confidence degrades *only* nearby stale field, preserving the rest.
rep("shader.uniforms.shelterReady111=shelterReady111;","shader.uniforms.shelterReady111=shelterReady111;shader.uniforms.contactDirtyActive114=contactDirtyActive114;shader.uniforms.contactDirtyMin114=contactDirtyMin114;shader.uniforms.contactDirtyMax114=contactDirtyMax114;")
rep("uniform float shelterReady111;\n// Geometry-based","""uniform float shelterReady111;
uniform float contactDirtyActive114;
uniform vec3 contactDirtyMin114;
uniform vec3 contactDirtyMax114;
float contactConfidence114(vec3 p){
 if(contactDirtyActive114<0.5)return 1.0;
 vec3 d=max(max(contactDirtyMin114-p,p-contactDirtyMax114),vec3(0.0));
 return mix(0.75,1.0,smoothstep(0.0,0.22,length(d)));
}
// Geometry-based""")
rep("return clamp(vis,0.0,1.0);\n}\nfloat worldContact108","return mix(1.0,clamp(vis,0.0,1.0),contactConfidence114(p));\n}\nfloat worldContact108")
rep("return mix(1.0,clamp(vis,0.0,1.0),contactStrength108);","return mix(1.0,clamp(vis,0.0,1.0),contactStrength108*contactConfidence114(p));")
rep("priorKey+'|room91-aperture-support-stable-worldcontact108-shelter111'","priorKey+'|room91-aperture-support-stable-worldcontact108-shelter111-dynamic114'")
# Don't repeat local contact calculation as full contact in the later visibility worker.
rep("contactParams108={...contactSpec108,quality:gfx610.horizonSteps===3?3:2};let contactNext108=null;","contactParams108={...contactSpec108,quality:gfx610.horizonSteps===3?3:2},needContact114=contactKey108!==contactSnapshot108;let contactNext108=null;")
rep("cloth,curtain,contactParams108}=e.data;","cloth,curtain,contactParams108,needContact114}=e.data;")
rep("const started108=performance.now(),contact108=await computeContact108(packet,contactParams108,ray320,n=>self.postMessage({done:day349.length+n}));contact108.elapsedMs=Math.round(performance.now()-started108);self.postMessage({next348,day349,open349,contact108},[next348.buffer,day349.buffer,open349.buffer,contact108.result.buffer]);","const started108=performance.now(),contact108=needContact114?await computeContact108(packet,contactParams108,ray320,n=>self.postMessage({done:day349.length+n})):null;if(contact108)contact108.elapsedMs=Math.round(performance.now()-started108);const transfers=[next348.buffer,day349.buffer,open349.buffer];if(contact108)transfers.push(contact108.result.buffer);self.postMessage({next348,day349,open349,contact108},transfers);")
rep("day349.length+contactSpec108.nx*contactSpec108.ny*contactSpec108.nz;worker.postMessage({packet,nx313,ny313,nz313,patches334,contactParams108,","day349.length+(needContact114?contactSpec108.nx*contactSpec108.ny*contactSpec108.nz:0);worker.postMessage({packet,nx313,ny313,nz313,patches334,contactParams108,needContact114,")
rep('if(result.contact108?.result?.length!==contactData108.length)throw Error("World contact worker size");contactNext108=result.contact108.result;window.roomContactStats108={...result.contact108,result:undefined,worker:true};','if(needContact114){if(result.contact108?.result?.length!==contactData108.length)throw Error("World contact worker size");contactNext108=result.contact108.result;window.roomContactStats108={...result.contact108,result:undefined,worker:true};}')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
