/** Authored stage78 day filter + atlas reconstruction for bounded exact jobs.
 * Output is in linear Float64 until the existing Three half conversion; no
 * replacement of contact alpha or injected source channels. An output is
 * absent when any *visible* required raw probe is dirty. Record actual
 * geometry visibility segments in a separate dependency set; a changed ray
 * segment can invalidate reconstruction even if all raw probe paths are clean.
 */
export function liveDayReconstruct93({dims,atlasDims,a,b,valid,current,indices,ray,dep,revision}){
 const [gx,gy,gz]=dims,[nx,ny,nz]=atlasDims,n=gx*gy*gz,total=nx*ny*nz;
 if(![...dims,...atlasDims].every(x=>Number.isInteger(x)&&x>=2)||!(a instanceof Float32Array)||!(b instanceof Float32Array)||a.length!==3*n||b.length!==3*n||valid.length!==n||current.length!==n||!indices.every(j=>Number.isInteger(j)&&j>=0&&j<total)||indices.length>256)throw Error('reconstruct input');
 const span=[5,2.65,5.9],origin=[-2.5,0,-3.04],stride=[1,gx,gx*gy],step=span.map((v,k)=>v/dims[k]);
 const pos=j=>[-2.5+5*(j%gx+.5)/gx,2.65*(Math.floor(j/gx)%gy+.5)/gy,-3.04+5.9*(Math.floor(j/(gx*gy))+.5)/gz];
 const coords=j=>[j%gx,Math.floor(j/gx)%gy,Math.floor(j/(gx*gy))];
 const dayIndex=(x,y,z)=>x+gx*(y+gy*z),clamp=(v,l,h)=>Math.max(l,Math.min(h,v)),luma=(r,g,b)=>r*.2126+g*.7152+b*.0722;
 const chroma=(r,g,b,x,y,z)=>{const a=r+g+b,c=x+y+z;if(a<1e-5||c<1e-5)return 1;const dr=r/a-x/c,dg=g/a-y/c,db=b/a-z/c;const confidence=Math.min(a,c)/(Math.min(a,c)+.025);return Math.exp(-5*confidence*(dr*dr+dg*dg+db*db));};
 const smooth=(x,min,max)=>{if(x<=min)return 0;if(x>=max)return 1;x=(x-min)/(max-min);return x*x*(3-2*x);};
 const edgeCache=new Map(),filtered=new Map();
 function blocked(p,q,d,len,margin,mask){
  dep.segment(mask,0,p,d,len);
  const eps=.003;
  if(len>2*margin+1e-5)return !!ray(p,d,len-eps,false,.003,revision);
  return !!(ray(p,d,len-margin,false,.003,revision)||ray(q,d.map(v=>-v),len-margin,false,.003,revision));
 }
 function combine(mask,other){for(let k=0;k<dep.words;k++)mask[k]|=other[k];}
 function filter(j){
  if(filtered.has(j))return filtered.get(j);
  const depMask=new Uint32Array(dep.words),rawSet=new Set([j]),i=j*3,rgb=a.slice(i,i+3),mom=b.slice(i,i+3);
  if(!current[j])return null;if(!valid[j]){const v={rgb,mom,depMask,rawSet};filtered.set(j,v);return v;}
  const p=pos(j),c=coords(j),l=luma(a[i],a[i+1],a[i+2]);let sum=2;
  for(let k=0;k<3;k++)for(const sign of [-1,1]){
   const cc=c[k]+sign;if(cc<0||cc>=dims[k])continue;const q=j+sign*stride[k],qi=q*3;rawSet.add(q);if(!valid[q])continue;
   const key=(sign>0?j:q)*3+k;let edge=edgeCache.get(key);
   if(!edge){const d=[0,0,0];d[k]=1;const mask=new Uint32Array(dep.words),lower=pos(sign>0?j:q);edge={blocked:blocked(lower,lower.map((v,a)=>v+d[a]*step[k]),d,step[k],.008,mask),mask};edgeCache.set(key,edge);}
   combine(depMask,edge.mask);if(edge.blocked)continue;
   rawSet.add(q);if(!current[q])return null;const ll=luma(a[qi],a[qi+1],a[qi+2]),w=Math.exp(-Math.abs(l-ll)/(.008+.30*Math.max(l,ll)))*chroma(a[i],a[i+1],a[i+2],a[qi],a[qi+1],a[qi+2]);sum+=w;
   for(let u=0;u<3;u++){rgb[u]+=w*a[qi+u];mom[u]+=w*b[qi+u];}
  }
  for(let u=0;u<3;u++){rgb[u]=(rgb[u]+a[i+u])/sum;mom[u]=(mom[u]+b[i+u])/sum;}
  const v={rgb,mom,depMask,rawSet};filtered.set(j,v);return v;
 }
 const outputs=[];
 for(const index of indices){
  const c=[index%nx,Math.floor(index/nx)%ny,Math.floor(index/(nx*ny))],A=c.map((i,k)=>{const n=atlasDims[k],g=dims[k],q=Math.max(0,Math.min(g-1,i/(n-1)*g-.5)),lo=Math.floor(q);return [lo,q-lo,origin[k]+span[k]*i/(n-1)];});
  const lo=A.map(q=>q[0]),f=A.map(q=>q[1]),target=A.map(q=>q[2]),rgb=[0,0,0],mom=[0,0,0],depMask=new Uint32Array(dep.words),rawSet=new Set();let sum=0,ready=true;
  for(let dz=0;dz<2;dz++)for(let dy=0;dy<2;dy++)for(let dx=0;dx<2;dx++){
   const j=dayIndex(Math.min(gx-1,lo[0]+dx),Math.min(gy-1,lo[1]+dy),Math.min(gz-1,lo[2]+dz));if((dx&&f[0]===0)||(dy&&f[1]===0)||(dz&&f[2]===0))continue;
   const w=(dx?f[0]:1-f[0])*(dy?f[1]:1-f[1])*(dz?f[2]:1-f[2]);if(w<=1e-8)continue;
   // Actual current occupancy can invalidate a previously blocked/solid
   // corner even if no transport ray used it; keep that corner in rawSet.
   rawSet.add(j);if(!valid[j])continue;
   const source=pos(j),delta=target.map((v,k)=>v-source[k]),dist=Math.hypot(...delta);
   if(dist>.025&&blocked(source,target,delta.map(v=>v/dist),dist,.012,depMask))continue;
   const q=filter(j);if(!q){ready=false;continue;}
   combine(depMask,q.depMask);for(const r of q.rawSet)rawSet.add(r);sum+=w;for(let u=0;u<3;u++){rgb[u]+=w*q.rgb[u];mom[u]+=w*q.mom[u];}
  }
  if(!ready)continue;
  const energy=luma(...rgb),m=Math.hypot(...mom);if(m>energy&&m>1e-8)for(let k=0;k<3;k++)mom[k]*=energy/m;
  const fade=sum>1e-6?smooth(sum,.002,.08):0,support=sum>1e-6?fade/sum:0;
  outputs.push({index,rgb:rgb.map(v=>Math.min(16,Math.max(0,sum>1e-6?v/sum*fade:0))),direction:[...mom.map(v=>clamp(v*support,-16,16)),clamp(fade,0,1)],deps:depMask,rawIndices:[...rawSet]});
 }
 return {revision,outputs,missing:indices.length-outputs.length};
}
