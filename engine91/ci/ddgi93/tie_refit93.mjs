/** Keep exact original packed BVH tie-order bounds across supported rigid
 * matrix revisions, without refitting every static triangle or copying geom.
 * Original topology rebuild threshold is preserved (conservative margin).
 */
export function makeTieRefitter93(meta,objects,limits={}){
 const n=meta.parent.length,cap=limits.tieCapBytes??8*1024*1024,tempCap=limits.tieTempBytes??8*1024*1024;
 if(meta.bounds.length!==n*6||meta.side.length!==n||n<1)throw Error('tie refit metadata');
 const child=new Int32Array(n*2).fill(-1),count=new Uint8Array(n),slot=new Int32Array(n).fill(-1),movableLeaves=new Set();
 for(let i=1;i<n;i++){const p=meta.parent[i],side=meta.side[i];if(p<0||p>=i||side>1||child[p*2+side]!==-1)throw Error('tie refit parent topology');child[p*2+side]=i;}
 for(const o of objects)for(let t=0;t<o.active.length;t++)if(o.active[t]>=0){const code=o.tieCode?.[t]??-1;if(code<0)throw Error('tie refit missing code');const leaf=code>>>4,ordinal=code&15;if(leaf>=n||ordinal>=8||child[leaf*2]!==-1||child[leaf*2+1]!==-1)throw Error('tie refit leaf');count[leaf]++;if(count[leaf]>8)throw Error('tie refit duplicate leaf');if(o.movable)movableLeaves.add(leaf);}
 let slots=0;for(const leaf of movableLeaves)slot[leaf]=slots++;
 const extra=child.byteLength+count.byteLength+slot.byteLength+slots*8*8;if(extra>cap)throw Error('tie refit memory cap');
 const owners=new Int32Array(slots*8).fill(-1),triangles=new Int32Array(slots*8).fill(-1),objectIndex=new Map(objects.map((o,i)=>[o.id,i]));
 for(let i=0;i<objects.length;i++){const o=objects[i];for(let t=0;t<o.active.length;t++)if(o.active[t]>=0){const code=o.tieCode[t],leaf=code>>>4;if(slot[leaf]<0)continue;const at=slot[leaf]*8+(code&15);if(owners[at]!==-1)throw Error('tie refit duplicate ordinal');owners[at]=i;triangles[at]=t;}}
 for(let i=0;i<n;i++)if(slot[i]>=0){let a=0;for(let j=0;j<8;j++)if(owners[slot[i]*8+j]>=0)a++;if(a!==count[i])throw Error('tie refit incomplete leaf membership');}
 function surface(i){const j=i*6,b=meta.bounds,x=b[j+3]-b[j],y=b[j+4]-b[j+1],z=b[j+5]-b[j+2];return Math.max(0,x*y+x*z+y*z)*(count[i]||1);}
 function cost(){let c=0;for(let i=0;i<n;i++)c+=surface(i);return c;}
 let currentCost=cost(),base=Number.isFinite(meta.baselineCost)&&meta.baselineCost>0?meta.baselineCost:currentCost;
 if(!(base>0))throw Error('tie refit baseline cost');
 const stats={extraBytes:extra,dynamicLeaves:slots,ratio:currentCost/base,changedLeaves:0,changedNodes:0,ms:0};
 function refit(staged){const start=performance.now(),override=new Map(),dirty=new Set();
  for(const [o,a] of staged){if(!o.movable||!objectIndex.has(o.id))return false;override.set(o.id,a.matrix);for(let t=0;t<o.active.length;t++)if(o.active[t]>=0){const leaf=o.tieCode[t]>>>4;if(slot[leaf]<0)return false;dirty.add(leaf);}}
  const all=new Set(dirty);for(const leaf of dirty)for(let p=meta.parent[leaf];p>=0;p=meta.parent[p])all.add(p);
  const order=Array.from(all).sort((a,b)=>b-a);if(order.length*6*8>tempCap)return false;
  const backup=new Float64Array(order.length*6);for(let i=0;i<order.length;i++)backup.set(meta.bounds.subarray(order[i]*6,order[i]*6+6),i*6);
  function restore(){for(let i=0;i<order.length;i++)meta.bounds.set(backup.subarray(i*6,i*6+6),order[i]*6);return false;}
  for(const node of order){const at=node*6;if(count[node]){const lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity],baseAt=slot[node]*8;
    for(let j=0;j<8;j++){const oi=owners[baseAt+j];if(oi<0)continue;const o=objects[oi],g=o.g,m=override.get(o.id)??o.matrix,t=triangles[baseAt+j];for(let r=0;r<3;r++){const index=t*3+r,v=3*(g.index?g.index[index]:index),x=g.p[v],y=g.p[v+1],z=g.p[v+2];for(let k=0;k<3;k++){const w=m[k]*x+m[k+4]*y+m[k+8]*z+m[k+12];lo[k]=Math.min(lo[k],w);hi[k]=Math.max(hi[k],w);}}}
    if(!lo.every(Number.isFinite)||!hi.every(Number.isFinite))return restore();meta.bounds.set(lo,at);meta.bounds.set(hi,at+3);
   }else{const l=child[node*2]*6,r=child[node*2+1]*6;if(l<0||r<0)return restore();for(let k=0;k<3;k++){meta.bounds[at+k]=Math.min(meta.bounds[l+k],meta.bounds[r+k]);meta.bounds[at+k+3]=Math.max(meta.bounds[l+k+3],meta.bounds[r+k+3]);}}
  }
  // Recompute total exactly rather than accumulating roundoff in the long-lived
  // worker. The original source uses preorder, so leave a tiny conservative
  // margin for summation order; never falsely retain poor topology.
  const next=cost(),ratio=next/base;if(!Number.isFinite(ratio)||ratio>1.22-1e-8){stats.rejectedRatio=ratio;return restore();}
  currentCost=next;Object.assign(stats,{ratio,changedLeaves:dirty.size,changedNodes:all.size,ms:performance.now()-start});return true;
 }
 return {refit,stats};
}
