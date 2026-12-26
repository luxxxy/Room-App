// The worker owns local-space BVHs. Mesh transforms replace only the world
// boxes and inverse matrices. No network or module loading in the WebView.
function worker119(){
 const objects=[],geos=new Map();
 const T={MathUtils:{clamp:(v,l,h)=>Math.max(l,Math.min(h,v))}};
 function build(g){
  const {p,index}=g,N=Math.floor((index?index.length:p.length/3)/3);
  const ids=g.ids=new Uint32Array(N);
  for(let i=0;i<N;i++)ids[i]=i;
  function split(lo,hi,depth){
   const b=[Infinity,Infinity,Infinity,-Infinity,-Infinity,-Infinity];
   for(let i=lo;i<hi;i++)for(let k=3*ids[i];k<3*ids[i]+3;k++){
    const j=3*(index?index[k]:k);
    for(let a=0;a<3;a++){const v=p[j+a];if(v<b[a])b[a]=v;if(v>b[a+3])b[a+3]=v;}
   }
   const node={lo,hi,b};
   if(hi-lo<=16||depth>=24)return node;
   let a=0;
   for(let k=1;k<3;k++)if(b[k+3]-b[k]>b[a+3]-b[a])a=k;
   const center=1.5*(b[a]+b[a+3]);
   let mid=lo;
   for(let i=lo;i<hi;i++){
    const j=3*ids[i];
    const c=index?p[3*index[j]+a]+p[3*index[j+1]+a]+p[3*index[j+2]+a]:p[j*3+a]+p[j*3+3+a]+p[j*3+6+a];
    if(c<center){const v=ids[mid];ids[mid++]=ids[i];ids[i]=v;}
   }
   if(mid===lo||mid===hi)mid=(lo+hi)>>1;
   node.left=split(lo,mid,depth+1);node.right=split(mid,hi,depth+1);return node;
  }
  g.root=split(0,N,0);geos.set(g.id,g);
 }
 function box(b,p,d,hi){
  let lo=.002;
  for(let k=0;k<3;k++){
   if(d[k]===0){if(p[k]<b[k]||p[k]>b[k+3])return false;continue;}
   const u=(b[k]-p[k])/d[k],v=(b[k+3]-p[k])/d[k];
   lo=Math.max(lo,Math.min(u,v));hi=Math.min(hi,Math.max(u,v));if(lo>hi)return false;
  }
  return true;
 }
 function apply(m,p,w){
  return [0,1,2].map(k=>m[k]*p[0]+m[k+4]*p[1]+m[k+8]*p[2]+m[k+12]*w);
 }
 function move(o,m,inv){
  o.inv=inv;if(!inv)return;
  const b=o.g.root.b,B=o.b=[];
  for(let k=0;k<3;k++){
   let l=m[k+12],h=l;
   for(let j=0;j<3;j++){
    const x=m[4*j+k]*b[j],y=m[4*j+k]*b[j+3];
    l+=Math.min(x,y);h+=Math.max(x,y);
   }
   B[k]=l-1e-7;B[k+3]=h+1e-7;
  }
 }
 function ray320(P,D,max,shade=false){
  let best=null;
  for(const o of objects){
   if(!o.inv||!box(o.b,P,D,max))continue;
   // Deliberately do not normalize local direction. t remains world distance.
   const m=o.inv,p=apply(m,P,1),d=apply(m,D,0),{ids,index,p:v,root}=o.g;
   const stack=[root];
   while(stack.length){
    const n=stack.pop();if(!box(n.b,p,d,max))continue;
    if(n.left){stack.push(n.left,n.right);continue;}
    for(let i=n.lo;i<n.hi;i++){
     const j=3*ids[i];
     if(j<o.lo||j+2>=o.hi)continue;
     const mat=o.groups?o.material[o.groups.find(g=>j>=g.start&&j+2<g.start+g.count)?.materialIndex]:o.material[0];
     if(!mat)continue;
     const a=3*(index?index[j]:j),b=3*(index?index[j+1]:j+1),c=3*(index?index[j+2]:j+2);
     const ex=v[b]-v[a],ey=v[b+1]-v[a+1],ez=v[b+2]-v[a+2],fx=v[c]-v[a],fy=v[c+1]-v[a+1],fz=v[c+2]-v[a+2];
     const hx=d[1]*fz-d[2]*fy,hy=d[2]*fx-d[0]*fz,hz=d[0]*fy-d[1]*fx,det=ex*hx+ey*hy+ez*hz;
     if(Math.abs(det)<1e-14||(mat.side===0&&det<=0)||(mat.side===1&&det>=0))continue;
     const x=p[0]-v[a],y=p[1]-v[a+1],z=p[2]-v[a+2],u=(x*hx+y*hy+z*hz)/det;
     if(u<0||u>1)continue;
     const qx=y*ez-z*ey,qy=z*ex-x*ez,qz=x*ey-y*ex,w=(d[0]*qx+d[1]*qy+d[2]*qz)/det;
     if(w<0||u+w>1)continue;
     const t=(fx*qx+fy*qy+fz*qz)/det;
     if(!(t>=.002&&t<max))continue;
     if(!shade)return true;
     const nx=ey*fz-ez*fy,ny=ez*fx-ex*fz,nz=ex*fy-ey*fx;
     const normal=[0,4,8].map(k=>nx*m[k]+ny*m[k+1]+nz*m[k+2]);
     const scale=Math.sign(det)/Math.hypot(...normal);
     best={t,n:normal.map(x=>x*scale),mat:mat.rgb};max=t;
    }
   }
  }
  return best;
 }
 self.onmessage=({data:q})=>{
  if(q.init){
   for(const g of q.gs)build(g);
   for(const o of q.os){o.g=geos.get(o.id);move(o,o.m,o.inv);objects.push(o);}
   postMessage({init:true});return;
  }
  const begin=performance.now(),out=[],s={samples:q.samples,lit:0,blocked:0};
  for(const [i,m,inv] of q.updates)move(objects[i],m,inv);
  const {region,cloth,curtain,veil350,veilZ350,surfaces317,lampReady374,tvReady840,day:[nx313,ny313,nz313],art:[lx611,ly611,lz611]}=q;
  /*TRANSPORT*/
  postMessage({id:q.id,out,s,workerMs:performance.now()-begin});
 };
}
