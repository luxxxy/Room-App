/** Exact stage78 lamp/TV final filter. The original source quantizes raw
 * radiance to half before bilateral filtering; toHalf/fromHalf must be the
 * actual renderer conversion (Three DataUtils on main, or verified same
 * worker implementation), never filter higher-precision raw silently.
 */
export function liveArtReconstruct93v3({dims,a,b,valid,current,indices,ray,dep,revision,toHalf,fromHalf,rawHalf=false,linearOutput=false}){
 const [nx,ny,nz]=dims,n=nx*ny*nz;if(!dims.every(x=>Number.isInteger(x)&&x>=2)||!(a instanceof (rawHalf?Uint16Array:Float32Array))||!(b instanceof (rawHalf?Uint16Array:Float32Array))||a.length!==4*n||b.length!==4*n||valid.length!==n||current.length!==n||indices.length>256||!indices.every(j=>Number.isInteger(j)&&j>=0&&j<n))throw Error('art reconstruct input');
 const step=[5/(nx-1),2.65/(ny-1),5.9/(nz-1)],stride=[1,nx,nx*ny],xyz=j=>[j%nx,Math.floor(j/nx)%ny,Math.floor(j/(nx*ny))],pos=j=>{const [x,y,z]=xyz(j);return [-2.5+x*step[0],y*step[1],-3.04+z*step[2]];};
 const l=a=>a[0]*.2126+a[1]*.7152+a[2]*.0722;
 const chroma=(r,g,b,x,y,z)=>{const a=r+g+b,c=x+y+z;if(a<1e-5||c<1e-5)return 1;const dr=r/a-x/c,dg=g/a-y/c,db=b/a-z/c;const confidence=Math.min(a,c)/(Math.min(a,c)+.025);return Math.exp(-5*confidence*(dr*dr+dg*dg+db*db));};
 const quant=(a,j)=>[0,1,2].map(k=>fromHalf(rawHalf?a[4*j+k]:toHalf(Math.min(65504,Math.max(0,Number.isFinite(a[4*j+k])?a[4*j+k]:0)))));
 const cache=new Map(),outputs=[];
 for(const j of indices){
  const mask=new Uint32Array(dep.words),rawIndices=new Set([j]);if(!current[j])continue;
  if(!valid[j]){outputs.push({index:j,lamp:[0,0,0,0],tv:[0,0,0,0],deps:mask,rawIndices:[j]});continue;}
  const rgb=quant(a,j),tv0=quant(b,j),sum=rgb.map(v=>v*2),ts=tv0.map(v=>v*2);let total=2,tvTotal=2,ready=true;const c=xyz(j);
  for(let k=0;k<3;k++)for(const sign of [-1,1]){
   const cc=c[k]+sign;if(cc<0||cc>=dims[k])continue;const q=j+sign*stride[k];rawIndices.add(q);if(!valid[q])continue;
   const lower=sign>0?j:q,key=3*lower+k;let edge=cache.get(key);
   if(!edge){const p=pos(lower),opposite=p.slice(),d=[0,0,0],len=step[k],m=new Uint32Array(dep.words);d[k]=1;opposite[k]+=len;dep.segment(m,0,p,d,len);const blocked=len>2*.008+1e-5?!!ray(p,d,len-.003,false,.003,revision):!!(ray(p,d,len-.008,false,.003,revision)||ray(opposite,d.map(v=>-v),len-.008,false,.003,revision));edge={blocked,m};cache.set(key,edge);}
   for(let u=0;u<dep.words;u++)mask[u]|=edge.m[u];if(edge.blocked)continue;if(!current[q]){ready=false;continue;}
   const v=quant(a,q),tv1=quant(b,q),lr=l(rgb),lv=l(v),lt0=l(tv0),lt1=l(tv1);
   const w=Math.exp(-Math.abs(lr-lv)/(.006+.30*Math.max(lr,lv)))*chroma(...rgb,...v),wt=Math.exp(-Math.abs(lt0-lt1)/(.006+.30*Math.max(lt0,lt1)))*chroma(...tv0,...tv1);
   total+=w;tvTotal+=wt;for(let u=0;u<3;u++){sum[u]+=v[u]*w;ts[u]+=tv1[u]*wt;}
  }
  if(ready)outputs.push({index:j,lamp:linearOutput?[...sum.map(v=>v/total),1]:[...sum.map(v=>toHalf(v/total)),toHalf(1)],tv:linearOutput?[...ts.map(v=>v/tvTotal),1]:[...ts.map(v=>toHalf(v/tvTotal)),toHalf(1)],deps:mask,rawIndices:[...rawIndices]});
 }
 return {revision,outputs,missing:indices.length-outputs.length};
}
