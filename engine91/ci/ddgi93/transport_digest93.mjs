/** Compact SHA-256 packet identity + conservative spatial bounds, instead of
 * retaining a second enormous packed triangle buffer. Unknown/missing crypto,
 * layout/material/UV mismatch, oversized cache or out-of-domain change is full dirty.
 * Cryptographic hash identity is a cache proof, not a heuristic distance metric.
 */
export async function snapshotDigests93(packet,cap=2*1024*1024,chunkTriangles=128,pause=()=>null){
 if(!globalThis.crypto?.subtle||!Number.isInteger(chunkTriangles)||chunkTriangles<1)return null;
 const n=packet.geom.length/12,count=Math.ceil(n/chunkTriangles),bytes=count*(32+6*8)+4*32;
 if(!Number.isInteger(n)||bytes>cap)return null;
 const digest=async a=>new Uint8Array(await crypto.subtle.digest('SHA-256',a));
 const hashes=new Uint8Array(count*32),bounds=new Float64Array(count*6),global=new Uint8Array(4*32),memo=new Map();
 global.set(await digest(packet.links),0);global.set(await digest(packet.refs),32);global.set(await digest(packet.uvs),64);
 const hex=a=>Array.from(a,x=>x.toString(16).padStart(2,'0')).join('');
 const materials=[];
 for(const m of packet.materials){let h=null;if(m.data){if(!memo.has(m.data))memo.set(m.data,hex(await digest(m.data)));h=memo.get(m.data);}materials.push([m.mat,m.base,m.tex,h]);}
 global.set(await digest(new TextEncoder().encode(JSON.stringify(materials))),96);
 for(let c0=0;c0<count;c0+=64){const pending=[];
  for(let c=c0;c<Math.min(count,c0+64);c++){
   const start=c*chunkTriangles*12,end=Math.min(packet.geom.length,start+chunkTriangles*12),a=packet.geom.subarray(start,end),lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];
   for(let i=0;i<a.length;i+=12)for(let k=0;k<3;k++){const p=a[i+k],q=p+a[i+3+k],r=p+a[i+6+k];lo[k]=Math.min(lo[k],p,q,r);hi[k]=Math.max(hi[k],p,q,r);}
   if(!lo.every(Number.isFinite)||!hi.every(Number.isFinite))return null;
   bounds.set(lo,c*6);bounds.set(hi,c*6+3);pending.push(digest(a).then(h=>hashes.set(h,c*32)));
  }
  await Promise.all(pending);const wait=pause();if(wait)await wait;
 }
 return {hashes,bounds,global,count,bytes,chunkTriangles,triangles:n,sourceBytes:packet.geom.byteLength+packet.uvs.byteLength+packet.refs.byteLength+packet.links.byteLength};
}
export function deltaDigests93(dep,old,next){
 const mask=new Uint32Array(dep.words),full=reason=>{dep.fill(mask);return {mask,full:true,reason,chunks:-1,triangles:-1};};
 if(!old||!next||old.count!==next.count||old.triangles!==next.triangles||old.chunkTriangles!==next.chunkTriangles)return full('layout/absent');
 for(let i=0;i<old.global.length;i++)if(old.global[i]!==next.global[i])return full(['layout','refs','UV','materials'][Math.floor(i/32)]);
 let chunks=0,triangles=0;
 for(let c=0;c<old.count;c++){
  let changed=false;for(let i=0;i<32;i++)if(old.hashes[c*32+i]!==next.hashes[c*32+i]){changed=true;break;}if(!changed)continue;
  chunks++;triangles+=Math.min(old.chunkTriangles,old.triangles-c*old.chunkTriangles);
  const i=c*6;if(!dep.box(mask,0,Array.from(old.bounds.subarray(i,i+3)),Array.from(old.bounds.subarray(i+3,i+6)))||!dep.box(mask,0,Array.from(next.bounds.subarray(i,i+3)),Array.from(next.bounds.subarray(i+3,i+6))))return full('changed region outside grid');
 }
 return {mask,full:false,reason:null,chunks,triangles};
}
