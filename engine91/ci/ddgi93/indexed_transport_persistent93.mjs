import {makeTieRefitter93} from './tie_refit93.mjs';
/** Exact indexed local geometry BLAS / world-object TLAS prototype.
 * `objects.active` comes from actual accepted world triangle collection per
 * object/instance, not a side-culling or coarse material approximation.
 * Local ray direction is NOT normalized; world t and thresholds are preserved.
 */
export function indexedTransportPersistent93(input,reflect,clip={lo:[-2.7,-.1,-3.28],hi:[2.7,2.8,3.1]},limits={}){
 const started=performance.now(),geos=new Map(),objects=[],materials=input.materials;
 const stats={worldCandidates:0,worldHits:0,ties:0,tieMaterial:0,exactTies:0,tieReplaced:0,nearBoundary:0};let geometryBytes=0,activeBytes=0,blasNodes=0,tlasNodes=0;const tie=input.tieMeta??null;if(tie&&(!(tie.bounds instanceof Float64Array)||!(tie.parent instanceof Int32Array)||!(tie.side instanceof Uint8Array)||tie.bounds.length!==tie.parent.length*6||tie.side.length!==tie.parent.length))throw Error('indexed tie metadata');const maxNodes=limits.maxNodes??Infinity,tempBytes=limits.tempBytes??Infinity;function nodeBudget(){if(blasNodes+tlasNodes>maxNodes)throw Error('indexed node cap');}
 function vertex(g,j){return 3*(g.index?g.index[j]:j);}
 function buildGeo(g){
  const N=Math.floor((g.index?.length??g.p.length/3)/3),ids=new Uint32Array(N);for(let i=0;i<N;i++)ids[i]=i;
  if(!N||g.p.length%3||g.index&&g.index.length%3)throw Error('indexed geometry shape');
  if(N*48>tempBytes)throw Error('indexed temporary geometry cap');const tri=new Float64Array(N*6);for(let i=0;i<N;i++){const a=vertex(g,i*3),b=vertex(g,i*3+1),c=vertex(g,i*3+2);for(let k=0;k<3;k++){const x=g.p[a+k],y=g.p[b+k],z=g.p[c+k];if(![x,y,z].every(Number.isFinite))throw Error('indexed invalid vertex');tri[i*6+k]=Math.min(x,y,z);tri[i*6+k+3]=Math.max(x,y,z);}}
  function split(lo,hi,depth){const b=[Infinity,Infinity,Infinity,-Infinity,-Infinity,-Infinity];for(let q=lo;q<hi;q++){const i=ids[q]*6;for(let k=0;k<3;k++){if(tri[i+k]<b[k])b[k]=tri[i+k];if(tri[i+k+3]>b[k+3])b[k+3]=tri[i+k+3];}}const n={b,lo,hi};blasNodes++;nodeBudget();if(hi-lo<=16||depth>=30)return n;let k=0;for(let j=1;j<3;j++)if(b[j+3]-b[j]>b[k+3]-b[k])k=j;const center=b[k]+b[k+3];let mid=lo;for(let q=lo;q<hi;q++){const i=ids[q]*6;if(tri[i+k]+tri[i+k+3]<center){const v=ids[mid];ids[mid++]=ids[q];ids[q]=v;}}if(mid===lo||mid===hi)mid=(lo+hi)>>1;n.left=split(lo,mid,depth+1);n.right=split(mid,hi,depth+1);return n;}
  const root=split(0,N,0);geometryBytes+=g.p.byteLength+(g.index?.byteLength||0)+(g.uv?.byteLength||0)+ids.byteLength;return {...g,N,ids,root};
 }
 for(const g of input.geometries){if(geos.has(g.id))throw Error('duplicate geometry');geos.set(g.id,buildGeo(g));}
 function matrixOK(m){return !!(m?.length===16&&Array.from(m).every(Number.isFinite)&&Math.abs(m[3])+Math.abs(m[7])+Math.abs(m[11])+Math.abs(m[15]-1)<1e-9);}
 function determinant(m){return m[0]*(m[5]*m[10]-m[9]*m[6])-m[4]*(m[1]*m[10]-m[9]*m[2])+m[8]*(m[1]*m[6]-m[5]*m[2]);}
 function pairOK(m,inv){if(!matrixOK(m)||!matrixOK(inv))return false;for(let i=0;i<4;i++)for(let j=0;j<4;j++){let v=0;for(let k=0;k<4;k++)v+=m[k*4+i]*inv[j*4+k];if(Math.abs(v-Number(i===j))>1e-8)return false;}return Math.abs(determinant(m))>1e-15;}
 function worldBox(g,m){const a=[],b=[],l=g.root.b;for(let k=0;k<3;k++){let lo=m[k+12],hi=lo;for(let j=0;j<3;j++){const v=m[j*4+k]*l[j],w=m[j*4+k]*l[j+3];lo+=Math.min(v,w);hi+=Math.max(v,w);}a[k]=lo;b[k]=hi;}return [...a,...b];}
 function inside(b){return [0,1,2].every(k=>b[k]>=clip.lo[k]&&b[k+3]<=clip.hi[k]);}
 function gram(m){return [0,1,2].flatMap(i=>[0,1,2].map(j=>m[i*4]*m[j*4]+m[i*4+1]*m[j*4+1]+m[i*4+2]*m[j*4+2]));}
 for(const raw of input.objects){const g=geos.get(raw.gid),{matrix,inv,active}=raw;if(!g||!(active instanceof Int32Array)||active.length!==g.N||!active.every(v=>Number.isInteger(v)&&v>=-1&&v<materials.length)||!pairOK(matrix,inv))throw Error('indexed object');if(!active.some(v=>v>=0))continue;if(tie&&(!(raw.tieCode instanceof Int32Array)||raw.tieCode.length!==active.length||active.some((v,i)=>v>=0&&(raw.tieCode[i]<0||(raw.tieCode[i]>>>4)>=tie.parent.length))))throw Error('indexed missing accepted tie ordinal');const b=worldBox(g,matrix);activeBytes+=active.byteLength+(raw.tieCode?.byteLength||0);objects.push({id:raw.id,g,active,tieCode:raw.tieCode??null,matrix:Array.from(matrix),inv:Array.from(inv),b,det:Math.abs(determinant(matrix)),detSign:Math.sign(determinant(matrix)),gram:gram(matrix),movable:!!raw.movable,fullyInside:inside(b),family:raw.family??null,solidId:raw.solidId??null,wardId:raw.wardId??null});}
 if(!objects.length)throw Error('empty indexed transport');
 const ids=objects.map((_,i)=>i),byId=new Map(objects.map(o=>[o.id,o]));
 function combine(a,b){return [Math.min(a[0],b[0]),Math.min(a[1],b[1]),Math.min(a[2],b[2]),Math.max(a[3],b[3]),Math.max(a[4],b[4]),Math.max(a[5],b[5])];}
 function tlas(list){tlasNodes++;nodeBudget();if(list.length===1){const o=objects[list[0]];return {o,b:o.b};}let b=objects[list[0]].b;for(let i=1;i<list.length;i++)b=combine(b,objects[list[i]].b);let k=0;for(let i=1;i<3;i++)if(b[i+3]-b[i]>b[k+3]-b[k])k=i;list.sort((i,j)=>(objects[i].b[k]+objects[i].b[k+3])-(objects[j].b[k]+objects[j].b[k+3]));const n=list.length>>1,left=tlas(list.slice(0,n)),right=tlas(list.slice(n));return {b,left,right};}
 const top=tlas(ids);let revision=0;const tieRefitter=tie?makeTieRefitter93(tie,objects,limits):null;
 function actualSolidBounds(o){const lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity],g=o.g,m=o.matrix;if(!o.solidId&&!o.wardId)return null;
  for(let i=0;i<o.active.length;i++)if(o.active[i]>=0)for(let q=0;q<3;q++){const j=vertex(g,i*3+q),p=transform(m,[g.p[j],g.p[j+1],g.p[j+2]],1);for(let k=0;k<3;k++){lo[k]=Math.min(lo[k],p[k]);hi[k]=Math.max(hi[k],p[k]);}}
  return lo.every(Number.isFinite)?{lo,hi}:null;}
 const families=new Map();let wardBounds=null;
 function aggregateSolid(){families.clear();wardBounds=null;for(const o of objects){const b=o.solidBounds;if(!b)continue;function merge(a,b){if(!a)return {lo:b.lo.slice(),hi:b.hi.slice()};for(let k=0;k<3;k++){a.lo[k]=Math.min(a.lo[k],b.lo[k]);a.hi[k]=Math.max(a.hi[k],b.hi[k]);}return a;}
 if(o.family&&o.solidId)families.set(o.family,merge(families.get(o.family),b));if(o.wardId)wardBounds=merge(wardBounds,b);}}
 for(const o of objects)o.solidBounds=actualSolidBounds(o);aggregateSolid();
 function refit(n){if(n.o)return n.b=n.o.b;return n.b=combine(refit(n.left),refit(n.right));}
 function update(next,entries){if(!Number.isInteger(next)||next<=revision||!Array.isArray(entries))return false;const staged=[],seen=new Set();for(const e of entries){const o=byId.get(e.id);if(!o||seen.has(o)||!o.movable||!o.fullyInside||!pairOK(e.matrix,e.inv))return false;seen.add(o);const now=gram(e.matrix);if(now.some((v,i)=>Math.abs(v-o.gram[i])>1e-8))return false;const b=worldBox(o.g,e.matrix);if(!inside(b))return false;staged.push([o,{matrix:Array.from(e.matrix),inv:Array.from(e.inv),b,det:Math.abs(determinant(e.matrix)),detSign:Math.sign(determinant(e.matrix))}]);}if(tieRefitter&&!tieRefitter.refit(staged))return false;for(const [o,a] of staged){Object.assign(o,a);o.solidBounds=actualSolidBounds(o);}aggregateSolid();refit(top);revision=next;return true;}
 function entry(b,p,d,max){let lo=0,hi=max;for(let k=0;k<3;k++){const mn=b[k]-1e-8,mx=b[k+3]+1e-8;if(Math.abs(d[k])<1e-14){if(p[k]<mn||p[k]>mx)return Infinity;}else{const a=(mn-p[k])/d[k],v=(mx-p[k])/d[k];lo=Math.max(lo,Math.min(a,v));hi=Math.min(hi,Math.max(a,v));if(lo>hi)return Infinity;}}return lo;}
 function transform(m,p,w){return [0,1,2].map(k=>m[k]*p[0]+m[k+4]*p[1]+m[k+8]*p[2]+m[k+12]*w);}
 function originalNear(node,p,d,max){const b=node*6;let lo=0,hi=max;for(let k=0;k<3;k++){const a=tie.bounds[b+k],c=tie.bounds[b+k+3];if(Math.abs(d[k])<1e-9){if(p[k]<a||p[k]>c)return Infinity;}else{const inv=1/d[k],u=(a-p[k])*inv,v=(c-p[k])*inv;lo=Math.max(lo,Math.min(u,v));hi=Math.min(hi,Math.max(u,v));if(lo>hi)return Infinity;}}return lo;}
 function earlier(code,bestCode,p,d,max){if(!tie||code<0||bestCode<0)return false;let a=code>>>4,b=bestCode>>>4;if(a===b)return (code&15)<(bestCode&15);const ap=[],bp=[];for(let n=a;n>=0;n=tie.parent[n])ap.push(n);for(let n=b;n>=0;n=tie.parent[n])bp.push(n);let i=ap.length-1,j=bp.length-1;while(i>=0&&j>=0&&ap[i]===bp[j]){i--;j--;}if(i<0||j<0)throw Error('indexed tie tree');a=ap[i];b=bp[j];const an=originalNear(a,p,d,max),bn=originalNear(b,p,d,max);return an<bn||an===bn&&tie.side[a]<tie.side[b];}
 function ray(P,D,max=1e9,shade=false,minHit=.003,expectedRevision=revision){
  if(expectedRevision!==revision)throw Error('indexed geometry revision stale');if(!P.every(Number.isFinite)||!D.every(Number.isFinite)||!(max>0)||D.reduce((a,v)=>a+v*v,0)<1e-18)return null;
  let best=null,any=false,bestMI=-1,bestCode=-1;const initialMax=max;
  function object(o){const p=transform(o.inv,P,1),d=transform(o.inv,D,0),g=o.g,v=g.p,dx=d[0],dy=d[1],dz=d[2];
   function local(n,near){if(near===Infinity||near>max||any&&!shade)return;if(n.left){const a=entry(n.left.b,p,d,max),b=entry(n.right.b,p,d,max);if(a<=b){local(n.left,a);local(n.right,b);}else{local(n.right,b);local(n.left,a);}return;}
    for(let i=n.lo;i<n.hi;i++){const tri=g.ids[i],mi=o.active[tri];if(mi<0)continue;const j=tri*3,ia=g.index?g.index[j]:j,ib=g.index?g.index[j+1]:j+1,ic=g.index?g.index[j+2]:j+2,a=ia*3,b=ib*3,c=ic*3;
     // Local traversal is only a conservative candidate accelerator. All
     // accepted intersections are recomputed from actual transformed world
     // vertices with the original packed Möller arithmetic (including normal,
     // barycentric texture samples and exact t). Loose local edge tolerance
     // cannot create a hit because world test below is authoritative.
     const ex=v[b]-v[a],ey=v[b+1]-v[a+1],ez=v[b+2]-v[a+2],fx=v[c]-v[a],fy=v[c+1]-v[a+1],fz=v[c+2]-v[a+2],hx=dy*fz-dz*fy,hy=dz*fx-dx*fz,hz=dx*fy-dy*fx,det=ex*hx+ey*hy+ez*hz;
     if(Math.abs(det)*o.det>1e-8){const invDet=1/det,sx=p[0]-v[a],sy=p[1]-v[a+1],sz=p[2]-v[a+2],u=(sx*hx+sy*hy+sz*hz)*invDet;if(u< -1e-7||u>1+1e-7)continue;const qx=sy*ez-sz*ey,qy=sz*ex-sx*ez,qz=sx*ey-sy*ex,w=(dx*qx+dy*qy+dz*qz)*invDet;if(w< -1e-7||u+w>1+1e-7)continue;const t=(fx*qx+fy*qy+fz*qz)*invDet;if(t<minHit-1e-7||t>max+1e-7)continue;}
     stats.worldCandidates++;
     const wp=transform(o.matrix,[v[a],v[a+1],v[a+2]],1),wq=transform(o.matrix,[v[b],v[b+1],v[b+2]],1),wr=transform(o.matrix,[v[c],v[c+1],v[c+2]],1);
     const Ex=wq[0]-wp[0],Ey=wq[1]-wp[1],Ez=wq[2]-wp[2],Fx=wr[0]-wp[0],Fy=wr[1]-wp[1],Fz=wr[2]-wp[2],Dx=D[0],Dy=D[1],Dz=D[2],Hx=Dy*Fz-Dz*Fy,Hy=Dz*Fx-Dx*Fz,Hz=Dx*Fy-Dy*Fx,Det=Ex*Hx+Ey*Hy+Ez*Hz;if(Math.abs(Det)<1e-9)continue;
     const idet=1/Det,Sx=P[0]-wp[0],Sy=P[1]-wp[1],Sz=P[2]-wp[2],U=(Sx*Hx+Sy*Hy+Sz*Hz)*idet;if(U<0||U>1)continue;
     const Qx=Sy*Ez-Sz*Ey,Qy=Sz*Ex-Sx*Ez,Qz=Sx*Ey-Sy*Ex,V=(Dx*Qx+Dy*Qy+Dz*Qz)*idet;if(V<0||U+V>1)continue;
     const t=(Fx*Qx+Fy*Qy+Fz*Qz)*idet;if(!(t>minHit))continue;
     if(any&&shade&&Math.abs(t-max)<=1e-10){stats.ties++;if(bestMI!==mi)stats.tieMaterial++;}
     const code=o.tieCode?.[tri]??-1;let replace=t<max;if(any&&shade&&t===max){stats.exactTies++;if(earlier(code,bestCode,P,D,initialMax)){replace=true;stats.tieReplaced++;}}
     if(!replace)continue;stats.worldHits++;any=true;bestMI=mi;bestCode=code;if(!shade)return;max=t;const mat=materials[mi];if(shade===2){best=t;continue;}if(shade===3){const m=mat.mat;best={t,albedo:Math.max(0,Math.min(.92,m[0]*.2126+m[1]*.7152+m[2]*.0722))};continue;}
     const nx=Ey*Fz-Ez*Fy,ny=Ez*Fx-Ex*Fz,nz=Ex*Fy-Ey*Fx,l=Math.hypot(nx,ny,nz);if(!Number.isFinite(l)||l<1e-8)continue;let n=[nx/l,ny/l,nz/l];if(n[0]*Dx+n[1]*Dy+n[2]*Dz>0)n=n.map(v=>-v);
     const uv=g.uv&&mat.data?[g.uv[ia*2],g.uv[ia*2+1],g.uv[ib*2],g.uv[ib*2+1],g.uv[ic*2],g.uv[ic*2+1]]:null,triRef={mat:mat.mat,base:mat.base,tex:mat.tex,data:mat.data,uv};best={t,n,mat:reflect(triRef,U,V)};
    }}local(g.root,entry(g.root.b,p,d,max));
  }
  function visit(n,near){if(near===Infinity||near>max||any&&!shade)return;if(n.o){object(n.o);return;}const a=entry(n.left.b,P,D,max),b=entry(n.right.b,P,D,max);if(a<=b){visit(n.left,a);visit(n.right,b);}else{visit(n.right,b);visit(n.left,a);}}
  visit(top,entry(top.b,P,D,max));return shade?best:any?true:null;
 }
 function winding(P,D,max=6,field='solid151',expectedRevision=revision){
  if(expectedRevision!==revision)throw Error('indexed winding revision stale');const hits=new Map();
  function object(o){const id=field==='ward129'?o.wardId:o.solidId;if(!id)return;const p=transform(o.inv,P,1),d=transform(o.inv,D,0),g=o.g,v=g.p,dx=d[0],dy=d[1],dz=d[2];
   function local(n){if(entry(n.b,p,d,max)===Infinity)return;if(n.left){local(n.left);local(n.right);return;}
    for(let i=n.lo;i<n.hi;i++){const tri=g.ids[i];if(o.active[tri]<0)continue;const j=tri*3,a=vertex(g,j),b=vertex(g,j+1),c=vertex(g,j+2),ex=v[b]-v[a],ey=v[b+1]-v[a+1],ez=v[b+2]-v[a+2],fx=v[c]-v[a],fy=v[c+1]-v[a+1],fz=v[c+2]-v[a+2],hx=dy*fz-dz*fy,hy=dz*fx-dx*fz,hz=dx*fy-dy*fx,det=ex*hx+ey*hy+ez*hz;if(Math.abs(det)*o.det<1e-9)continue;const inv=1/det,sx=p[0]-v[a],sy=p[1]-v[a+1],sz=p[2]-v[a+2],u=(sx*hx+sy*hy+sz*hz)*inv;if(u<0||u>1)continue;const qx=sy*ez-sz*ey,qy=sz*ex-sx*ez,qz=sx*ey-sy*ex,w=(dx*qx+dy*qy+dz*qz)*inv;if(w<0||u+w>1)continue;const t=(fx*qx+fy*qy+fz*qz)*inv;if(t>.0002&&t<max){let a=hits.get(id);if(!a){a=[];hits.set(id,a);}a.push([t,det*o.detSign<0?1:-1]);}}
   }local(g.root);}
  function visit(n){if(entry(n.b,P,D,max)===Infinity)return;if(n.o){object(n.o);return;}visit(n.left);visit(n.right);}visit(top);
  const result=new Map();for(const [id,a] of hits){a.sort((x,y)=>x[0]-y[0]);let w=0;for(let i=0;i<a.length;){const t=a[i][0];let pos=false,neg=false,j=i;while(j<a.length&&Math.abs(a[j][0]-t)<1e-7){if(a[j][1]>0)pos=true;else neg=true;j++;}w+=Number(pos)-Number(neg);i=j;}if(w>0)result.set(id,w);}return result;
 }
 const pairs93=[[1,.173,.319],[.231,1,.147],[.137,.287,1]].map(d=>{const l=Math.hypot(...d),p=d.map(x=>x/l);return [p,p.map(x=>-x)];});
 function solidAt(P,field='solid151',expectedRevision=revision){const pairs=new Map();for(const [a,b] of pairs93){const A=winding(P,a,6,field,expectedRevision),B=winding(P,b,6,field,expectedRevision);for(const id of A.keys())if(B.has(id)){const n=(pairs.get(id)||0)+1;if(n>=2)return true;pairs.set(id,n);}}return false;}
 function validAt(P,blockers,expected=['bed','sofa','displayCabinet','wardrobe','wardrobe','dresser'],expectedRevision=revision){if(expectedRevision!==revision)throw Error('indexed occupancy revision stale');const inside=(p,b)=>p.every((v,k)=>Math.abs(v-b[k])<b[k+3]/2);const fallback=blockers.some((b,i)=>!families.has(expected[i])&&inside(P,b));if(fallback)return 0;const candidate=Array.from(families.values()).some(b=>P.every((v,k)=>v>=b.lo[k]-.001&&v<=b.hi[k]+.001));return Number(!(candidate&&solidAt(P,'solid151',expectedRevision)));}
 return {ray,update,stats,winding,solidAt,validAt,get families(){return new Map(families);},get wardBounds(){return wardBounds;},get tieRefitStats(){return tieRefitter?.stats??null;},get revision(){return revision;},metrics:{geometryBytes,activeBytes,geometryCount:geos.size,objects:objects.length,blasNodes,tlasNodes,buildMs:performance.now()-started}};
}
