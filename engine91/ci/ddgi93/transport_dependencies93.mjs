/** Conservative spatial dependency encoding for exact transport.
 * The cells encode actual queried ray segments, not geometric distance from
 * the receiver. A geometry edit outside the tracked domain, material/UV change,
 * BVH layout mismatch, or unknown packet forces all probes dirty.
 */
export function makeDependency93(spec={lo:[-3.7,-.3,-3.6],hi:[3.7,3.0,3.9],shape:[12,6,12]},eps=.004){
 const {lo,hi,shape}=spec,n=shape[0]*shape[1]*shape[2],words=Math.ceil(n/32),pitch=shape.map((q,k)=>(hi[k]-lo[k])/q);
 if(!Number.isFinite(eps)||eps<0||!pitch.every(v=>Number.isFinite(v)&&v>0)||!shape.every(v=>Number.isInteger(v)&&v>0))throw Error('dependency grid');
 const cell=(x,y,z)=>x+shape[0]*(y+shape[1]*z),clamp=(v,k)=>Math.max(0,Math.min(shape[k]-1,Math.floor((v-lo[k])/pitch[k])));
 function add(mask,offset,index){mask[offset+(index>>>5)]|=1<<(index&31);}
 function fill(mask,offset=0){mask.fill(0xffffffff,offset,offset+words);}
 function box(mask,offset,a,b){
  if(!a.every((v,k)=>Number.isFinite(v)&&v<=b[k]&&v>=lo[k]+eps&&b[k]<=hi[k]-eps)){fill(mask,offset);return false;}
  const mn=a.map((v,k)=>clamp(v-eps,k)),mx=b.map((v,k)=>clamp(v+eps,k));
  for(let z=mn[2];z<=mx[2];z++)for(let y=mn[1];y<=mx[1];y++)for(let x=mn[0];x<=mx[0];x++)add(mask,offset,cell(x,y,z));return true;
 }
 /** Mark every cell whose padded box intersects the segment. Iterate y/z slabs,
  * reduce to the corresponding interval of x cells; no per-ray allocations. */
 function segment(mask,offset,p,d,max){
  if(!p.every(Number.isFinite)||!d.every(Number.isFinite)||!Number.isFinite(max)||max<0){fill(mask,offset);return;}
  let t0=0,t1=max;
  for(let k=0;k<3;k++){
   if(Math.abs(d[k])<1e-14){if(p[k]<lo[k]-eps||p[k]>hi[k]+eps)return;}
   else{const a=(lo[k]-eps-p[k])/d[k],b=(hi[k]+eps-p[k])/d[k];t0=Math.max(t0,Math.min(a,b));t1=Math.min(t1,Math.max(a,b));if(t0>t1)return;}
  }
  const z0=clamp(Math.min(p[2]+d[2]*t0,p[2]+d[2]*t1)-eps,2),z1=clamp(Math.max(p[2]+d[2]*t0,p[2]+d[2]*t1)+eps,2);
  for(let z=z0;z<=z1;z++){
   let za=t0,zb=t1;const lz=lo[2]+z*pitch[2]-eps,hz=lz+pitch[2]+2*eps;
   if(Math.abs(d[2])<1e-14){if(p[2]<lz||p[2]>hz)continue;}else{const a=(lz-p[2])/d[2],b=(hz-p[2])/d[2];za=Math.max(za,Math.min(a,b));zb=Math.min(zb,Math.max(a,b));if(za>zb)continue;}
   const y0=clamp(Math.min(p[1]+d[1]*za,p[1]+d[1]*zb)-eps,1),y1=clamp(Math.max(p[1]+d[1]*za,p[1]+d[1]*zb)+eps,1);
   for(let y=y0;y<=y1;y++){
    let ya=za,yb=zb;const ly=lo[1]+y*pitch[1]-eps,hy=ly+pitch[1]+2*eps;
    if(Math.abs(d[1])<1e-14){if(p[1]<ly||p[1]>hy)continue;}else{const a=(ly-p[1])/d[1],b=(hy-p[1])/d[1];ya=Math.max(ya,Math.min(a,b));yb=Math.min(yb,Math.max(a,b));if(ya>yb)continue;}
    const x0=clamp(Math.min(p[0]+d[0]*ya,p[0]+d[0]*yb)-eps,0),x1=clamp(Math.max(p[0]+d[0]*ya,p[0]+d[0]*yb)+eps,0);
    for(let x=x0;x<=x1;x++)add(mask,offset,cell(x,y,z));
   }
  }
 }
 function intersects(a,offset,b){for(let i=0;i<words;i++)if((a[offset+i]&b[i])!==0)return true;return false;}
 const equal=(a,b)=>a===b||!!(a&&b&&a.length===b.length&&a.every((v,i)=>Object.is(v,b[i])));
 function equalMaterials(a,b){return a.length===b.length&&a.every((m,i)=>{const q=b[i];return equal(m.mat,q.mat)&&equal(m.base,q.base)&&equal(m.data,q.data)&&JSON.stringify(m.tex)===JSON.stringify(q.tex);});}
 /** Store exact prior packed geometry/material input, bounded memory. Cache
  * absence is a full recompute, not a guessed clean result. */
 function snapshot(packet,cap=12*1024*1024){
  let bytes=0;const shared=new Map(),copy=a=>{if(!a)return null;if(shared.has(a))return shared.get(a);const q=a.slice();bytes+=q.byteLength??q.length*8;shared.set(a,q);return q;};
  const materials=[];const estimated=packet.geom.byteLength+packet.uvs.byteLength+packet.refs.byteLength+packet.links.byteLength;let estimate=estimated;const counted=new Set();for(const m of packet.materials)for(const a of [m.mat,m.base,m.data])if(a&&!counted.has(a)){counted.add(a);estimate+=a.byteLength??a.length*8;}
  if(estimate>cap)return null;
  for(const m of packet.materials)materials.push({mat:copy(m.mat),base:copy(m.base),data:copy(m.data),tex:m.tex?JSON.parse(JSON.stringify(m.tex)):null});
  const result={geom:copy(packet.geom),uvs:copy(packet.uvs),refs:copy(packet.refs),links:copy(packet.links),materials,bytes};return result.bytes<=cap?result:null;
 }
 function delta(old,packet){
  const mask=new Uint32Array(words);const full=reason=>{fill(mask);return {mask,full:true,reason,triangles:-1};};
  if(!old||old.geom.length!==packet.geom.length||!equal(old.links,packet.links))return full('layout');
  if(!equal(old.refs,packet.refs)||!equal(old.uvs,packet.uvs)||!equalMaterials(old.materials,packet.materials))return full('materials/UV');
  let triangles=0;
  function triBox(a,i){const p=[a[i],a[i+1],a[i+2]],q=p.map((v,k)=>v+a[i+3+k]),r=p.map((v,k)=>v+a[i+6+k]);return [p.map((v,k)=>Math.min(v,q[k],r[k])),p.map((v,k)=>Math.max(v,q[k],r[k]))];}
  for(let i=0;i<packet.geom.length;i+=12){let changed=false;for(let j=0;j<12;j++)if(!Object.is(old.geom[i+j],packet.geom[i+j])){changed=true;break;}if(!changed)continue;triangles++;
   if(!box(mask,0,...triBox(old.geom,i))||!box(mask,0,...triBox(packet.geom,i)))return full('outside grid');
  }
  return {mask,full:false,triangles,reason:null};
 }
 return {words,shape,lo,hi,segment,box,intersects,fill,snapshot,delta};
}
