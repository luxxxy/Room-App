"""Room 9.1 stage 07: packed transport BVH for worker ray traversal.
Keep double-precision geometry, exact UVs and existing material sampling.
Only daylight/artificial worker payloads change; CPU fallback unchanged.
"""
from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='52ed90ea446e45bb5a252a4900b93a09b0a3bc0930f4321ca07d8944836cad81'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
anchor='function trace317(p,d){'
assert s.count(anchor)==1
helpers=r'''
// 9.1: compact immutable transport representation. No object per triangle
// is cloned into each worker; only a shaded hit materializes a small record.
async function packTransport91(root,pause=()=>null){
 const queue=root?[root]:[];
 let triCount=0,textured=0;
 for(let i=0;i<queue.length;i++){
  const q=queue[i];if(q.a){triCount+=q.a.length;for(const t of q.a)if(t.uv&&t.tex&&t.data)textured++;}
  else{if(q.left)queue.push(q.left);if(q.right)queue.push(q.right);}
  if((i&4095)===0){const wait=pause();if(wait)await wait;}
 }
 const bounds=new Float64Array(queue.length*6),links=new Int32Array(queue.length*4);
 const geom=new Float64Array(triCount*12),uvs=new Float64Array(textured*6),refs=new Int32Array(triCount*2);
 const mByReflectance=new Map(),textures=new Map(),materials=[];
 function materialIndex(t){
  let byTexture=mByReflectance.get(t.mat);if(!byTexture){byTexture=new Map();mByReflectance.set(t.mat,byTexture);}
  const key=t.uv&&t.tex&&t.data?t.tex:null;
  if(byTexture.has(key))return byTexture.get(key);
  let tex=null;if(key){
   if(!textures.has(key))textures.set(key,{matrix:Array.from(key.matrix.elements),wrapS:key.wrapS,wrapT:key.wrapT,flipY:key.flipY,colorSpace:key.colorSpace});
   tex=textures.get(key);
  }
  const i=materials.length;materials.push({mat:t.mat,base:t.base,data:key?t.data:null,tex});byTexture.set(key,i);return i;
 }
 let child=1,tri=0,uv=0;
 for(let i=0;i<queue.length;i++){
  const q=queue[i],bi=i*6,li=i*4;
  bounds.set(q.mn,bi);bounds.set(q.mx,bi+3);
  if(q.a){
   links[li]=-1;links[li+1]=-1;links[li+2]=tri;links[li+3]=q.a.length;
   for(const t of q.a){
    const j=tri*12;geom.set(t.p,j);geom.set(t.e,j+3);geom.set(t.f,j+6);geom.set(t.n,j+9);
    refs[tri*2]=materialIndex(t);
    if(t.uv&&t.tex&&t.data){refs[tri*2+1]=uv;uvs.set(t.uv,uv*6);uv++;}else refs[tri*2+1]=-1;
    tri++;
    if((tri&8191)===0){const wait=pause();if(wait)await wait;}
   }
  }else{
   links[li]=q.left?child++:-1;links[li+1]=q.right?child++:-1;links[li+2]=-1;links[li+3]=0;
  }
  if((i&4095)===0){const wait=pause();if(wait)await wait;}
 }
 if(tri!==triCount||uv!==textured||child!==Math.max(1,queue.length))throw Error('Packed GI counts');
 return {bounds,links,geom,uvs,refs,materials,triangles:triCount};
}
function makePackedRay91(packet,reflect){
 const {bounds,links,geom,uvs,refs,materials}=packet,root=bounds.length?0:-1;
 return function ray320(p,d,max=1e9,shade=false){
  if(!Number.isFinite(p[0])||!Number.isFinite(p[1])||!Number.isFinite(p[2])||!Number.isFinite(d[0])||!Number.isFinite(d[1])||!Number.isFinite(d[2])||!(max>0)||d[0]*d[0]+d[1]*d[1]+d[2]*d[2]<1e-18)return null;
  let best=-1,bu=0,bv=0;const dx=d[0],dy=d[1],dz=d[2],px=p[0],py=p[1],pz=p[2],ix=1/dx,iy=1/dy,iz=1/dz;const zx=Math.abs(dx)<1e-9,zy=Math.abs(dy)<1e-9,zz=Math.abs(dz)<1e-9;
  function entry(node){
   if(node<0)return Infinity;const b=node*6;let lo=0,hi=max,a,c;
   if(zx){if(px<bounds[b]||px>bounds[b+3])return Infinity;}else{a=(bounds[b]-px)*ix;c=(bounds[b+3]-px)*ix;lo=Math.max(lo,Math.min(a,c));hi=Math.min(hi,Math.max(a,c));if(lo>hi)return Infinity;}
   if(zy){if(py<bounds[b+1]||py>bounds[b+4])return Infinity;}else{a=(bounds[b+1]-py)*iy;c=(bounds[b+4]-py)*iy;lo=Math.max(lo,Math.min(a,c));hi=Math.min(hi,Math.max(a,c));if(lo>hi)return Infinity;}
   if(zz){if(pz<bounds[b+2]||pz>bounds[b+5])return Infinity;}else{a=(bounds[b+2]-pz)*iz;c=(bounds[b+5]-pz)*iz;lo=Math.max(lo,Math.min(a,c));hi=Math.min(hi,Math.max(a,c));if(lo>hi)return Infinity;}
   return lo;
  }
  function visit(node,near){
   if(node<0||near===Infinity||near>max||(!shade&&best>=0))return;
   const li=node*4,start=links[li+2];
   if(start<0){
    const left=links[li],right=links[li+1];
    if(!shade){const l=entry(left);if(l!==Infinity&&l<=max)visit(left,l);if(best>=0)return;const r=entry(right);if(r!==Infinity&&r<=max)visit(right,r);return;}
    const l=entry(left),r=entry(right);if(l<=r){if(l!==Infinity&&l<=max)visit(left,l);if(r!==Infinity&&r<=max)visit(right,r);}else{if(r!==Infinity&&r<=max)visit(right,r);if(l!==Infinity&&l<=max)visit(left,l);}return;
   }
   for(let ti=start,end=start+links[li+3];ti<end;ti++){
    const j=ti*12,ex=geom[j+3],ey=geom[j+4],ez=geom[j+5],fx=geom[j+6],fy=geom[j+7],fz=geom[j+8];
    const hx=dy*fz-dz*fy,hy=dz*fx-dx*fz,hz=dx*fy-dy*fx,det=ex*hx+ey*hy+ez*hz;if(Math.abs(det)<1e-9)continue;
    const invDet=1/det,sx=px-geom[j],sy=py-geom[j+1],sz=pz-geom[j+2],u=(sx*hx+sy*hy+sz*hz)*invDet;if(u<0||u>1)continue;
    const qx=sy*ez-sz*ey,qy=sz*ex-sx*ez,qz=sx*ey-sy*ex,v=(dx*qx+dy*qy+dz*qz)*invDet;if(v<0||u+v>1)continue;
    const z=(fx*qx+fy*qy+fz*qz)*invDet;
    if(z>.003&&z<max){max=z;best=ti;bu=u;bv=v;if(!shade)return;}
   }
  }
  visit(root,entry(root));
  if(best<0)return null;if(!shade)return true;
  const j=best*12,m=materials[refs[best*2]],uvOffset=refs[best*2+1],n=[geom[j+9],geom[j+10],geom[j+11]];
  const tri={p:geom.subarray(j,j+3),e:geom.subarray(j+3,j+6),f:geom.subarray(j+6,j+9),n,mat:m.mat,base:m.base,tex:m.tex,data:m.data,uv:uvOffset<0?null:uvs.subarray(uvOffset*6,uvOffset*6+6)};
  return {t:max,tri,u:bu,v:bv,n:n[0]*dx+n[1]*dy+n[2]*dz>0?n.map(v=>-v):n,mat:reflect(tri,bu,bv)};
 };
}
let transportPacket91=null;
async function getTransportPacket91(){
 if(!transportPacket91){
  const started=performance.now(),p=await packTransport91(bvh320,yield323);transportPacket91=p;
  window.roomGIPacket91={triangles:p.triangles,nodes:p.bounds.length/6,materials:p.materials.length,bytes:p.bounds.byteLength+p.links.byteLength+p.geom.byteLength+p.uvs.byteLength+p.refs.byteLength,packingMs:Math.round(performance.now()-started)};
 }
 return transportPacket91;
}
'''
s=s.replace(anchor,helpers+anchor,1)
# Remove identical nested object pack in both transport worker routines.
pack='function pack(node){if(!node)return null;return node.a?{mn:node.mn,mx:node.mx,a:node.a.map(t=>{let tex=null;if(t.tex){if(!textures.has(t.tex)){const q=t.tex;textures.set(q,{matrix:Array.from(q.matrix.elements),wrapS:q.wrapS,wrapT:q.wrapT,flipY:q.flipY,colorSpace:q.colorSpace});}tex=textures.get(t.tex);}return {p:t.p,e:t.e,f:t.f,n:t.n,mat:t.mat,uv:t.uv,base:t.base,data:t.data,tex};})}:{mn:node.mn,mx:node.mx,left:pack(node.left),right:pack(node.right)};}'
rep('const textures=new Map();\n '+pack,'const packed91=await getTransportPacket91();',2)
# Both worker function strings receive the same packed data and keep existing
# material sampling and path tracing. Visibility worker continues using its
# own geometry-only implementation, not this transport packet.
rep('${rand317.toString()} ${boundReflectance831.toString()} ${cross320.toString()} ${dot320.toString()} ${ray320.toString()} ${trace317.toString()}',
    '${rand317.toString()} ${boundReflectance831.toString()} ${cross320.toString()} ${dot320.toString()} ${makePackedRay91.toString()} const ray320=makePackedRay91(bvh320,reflect345); ${trace317.toString()}',2)
rep('bvh320:pack(bvh320),gfx610:', 'bvh320:packed91,gfx610:',2)
# Workers have returned; release the large transport packet before building
# the independent visibility-worker representation.
rep('window.roomLightingProgress800.stage="visibility";window.roomLightingProgress800.done=0;',
    'transportPacket91=null;window.roomLightingProgress800.stage="visibility";window.roomLightingProgress800.done=0;')
rep('version:"9.1-dev",stage:6','version:"9.1-dev",stage:7')
out.write_text(s)
print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
