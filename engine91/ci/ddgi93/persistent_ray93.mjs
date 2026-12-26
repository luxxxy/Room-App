/** Rigid dynamic group adapter for the existing exact packed ray function.
 * Static geometry and local dynamic packets are immutable. Update only matrices
 * atomically. Non-rigid or out-of-collector bounds is UNSUPPORTED, forcing real
 * world geometry rebuild; never silently approximates missing triangles.
 */
export function makePersistentRay93(staticRay,dynamicPackets,makePackedRay,reflect,clip={lo:[-2.7,-.1,-3.28],hi:[2.7,2.8,3.1]}){
 const records=dynamicPackets.map((packet,i)=>({i,packet,ray:makePackedRay(packet,reflect),matrix:null,inv:null,box:null}));let revision=-1;
 function matrixOK(m){return !!(m?.length===16&&Array.from(m).every(Number.isFinite)&&Math.abs(m[3])+Math.abs(m[7])+Math.abs(m[11])+Math.abs(m[15]-1)<1e-9);}
 function rigid(m){if(!matrixOK(m))return false;for(let i=0;i<3;i++)for(let j=0;j<3;j++){let v=0;for(let k=0;k<3;k++)v+=m[i*4+k]*m[j*4+k];if(Math.abs(v-Number(i===j))>1e-8)return false;}return true;}
 function pairOK(m,inv){if(!rigid(m)||!rigid(inv))return false;for(let i=0;i<4;i++)for(let j=0;j<4;j++){let v=0;for(let k=0;k<4;k++)v+=m[k*4+i]*inv[j*4+k];if(Math.abs(v-Number(i===j))>1e-8)return false;}return true;}
 function bounds(local,m){const a=[],b=[];for(let k=0;k<3;k++){let lo=m[k+12],hi=lo;for(let j=0;j<3;j++){const v=m[j*4+k]*local[j],w=m[j*4+k]*local[j+3];lo+=Math.min(v,w);hi+=Math.max(v,w);}a[k]=lo;b[k]=hi;}return {lo:a,hi:b};}
 function update(next,transforms){if(!Number.isInteger(next)||next<=revision||!Array.isArray(transforms)||transforms.length!==records.length)return false;const staged=[];for(let i=0;i<records.length;i++){const {matrix,inv}=transforms[i]||{},r=records[i];if(!pairOK(matrix,inv)||r.packet.bounds.length<6)return false;const box=bounds(r.packet.bounds.subarray(0,6),matrix);if(!box.lo.every((v,k)=>v>=clip.lo[k]&&box.hi[k]<=clip.hi[k]))return false;staged.push({matrix:Array.from(matrix),inv:Array.from(inv),box});}for(let i=0;i<records.length;i++)Object.assign(records[i],staged[i]);revision=next;return true;}
 function hitBox(b,p,d,max){let lo=0,hi=max;for(let k=0;k<3;k++){if(Math.abs(d[k])<1e-12){if(p[k]<b.lo[k]-1e-8||p[k]>b.hi[k]+1e-8)return false;}else{const u=(b.lo[k]-1e-8-p[k])/d[k],v=(b.hi[k]+1e-8-p[k])/d[k];lo=Math.max(lo,Math.min(u,v));hi=Math.min(hi,Math.max(u,v));if(lo>hi)return false;}}return true;}
 function transform(m,p,w){return [0,1,2].map(k=>m[k]*p[0]+m[k+4]*p[1]+m[k+8]*p[2]+m[k+12]*w);}
 function ray(P,D,max=1e9,shade=false,minHit=.003,expectedRevision=revision){
  if(expectedRevision!==revision||revision<0)throw Error('persistent geometry revision unavailable');
  let nearest=staticRay(P,D,max,shade,minHit);if(!shade&&nearest)return true;
  if(shade&&nearest!==null)max=shade===2?nearest:nearest.t;
  for(const r of records){if(!hitBox(r.box,P,D,max))continue;const p=transform(r.inv,P,1),d=transform(r.inv,D,0),h=r.ray(p,d,max,shade,minHit);if(h===null||h===false)continue;if(!shade)return true;max=shade===2?h:h.t;nearest=h;
   if(shade===true){const n=h.n,m=r.inv,v=[0,4,8].map(k=>n[0]*m[k]+n[1]*m[k+1]+n[2]*m[k+2]),l=Math.hypot(...v);if(!Number.isFinite(l)||l<1e-12)throw Error('persistent normal');h.n=v.map(a=>a/l);}
  }
  return shade?nearest:!!nearest;
 }
 return {update,ray,get revision(){return revision;}};
}
