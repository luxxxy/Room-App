/** World-space short-range diffuse visibility from exact triangle BVH.
 * Difference-array bounds mark conservative candidate cells (not occlusion).
 * Actual rays alone determine the directional hemispherical visibility. */
async function computeContact108(packet,spec,ray,progress=()=>{},pause=null){
 const {nx,ny,nz,lo,hi,radius,quality}=spec,N=nx*ny*nz;
 const sx=nx+1,sy=ny+1,sz=nz+1,xy=sx*sy,D=new Int32Array(sx*sy*sz);
 const coord=(v,k,n)=>Math.max(0,Math.min(n-1,(v-lo[k])*(n-1)/(hi[k]-lo[k])));
 const addr=(x,y,z)=>x+sx*(y+sy*z);
 const geom=packet.geom;
 for(let j=0;j<geom.length;j+=12){
  const px=geom[j],py=geom[j+1],pz=geom[j+2],qx=px+geom[j+3],qy=py+geom[j+4],qz=pz+geom[j+5],rx=px+geom[j+6],ry=py+geom[j+7],rz=pz+geom[j+8];
  const a=Math.floor(coord(Math.min(px,qx,rx)-radius,0,nx)),b=Math.ceil(coord(Math.max(px,qx,rx)+radius,0,nx))+1;
  const c=Math.floor(coord(Math.min(py,qy,ry)-radius,1,ny)),d=Math.ceil(coord(Math.max(py,qy,ry)+radius,1,ny))+1;
  const e=Math.floor(coord(Math.min(pz,qz,rz)-radius,2,nz)),f=Math.ceil(coord(Math.max(pz,qz,rz)+radius,2,nz))+1;
  D[addr(a,c,e)]++;D[addr(b,c,e)]--;D[addr(a,d,e)]--;D[addr(a,c,f)]--;D[addr(b,d,e)]++;D[addr(b,c,f)]++;D[addr(a,d,f)]++;D[addr(b,d,f)]--;
  if(pause&&(j%49152===0))await pause();
 }
 for(let z=0;z<sz;z++)for(let y=0;y<sy;y++)for(let x=1;x<sx;x++)D[addr(x,y,z)]+=D[addr(x-1,y,z)];
 for(let z=0;z<sz;z++)for(let y=1;y<sy;y++)for(let x=0;x<sx;x++)D[addr(x,y,z)]+=D[addr(x,y-1,z)];
 for(let z=1;z<sz;z++)for(let y=0;y<sy;y++)for(let x=0;x<sx;x++)D[addr(x,y,z)]+=D[addr(x,y,z-1)];
 // 14-point Lebedev quadrature. Each hemisphere's cosine response is
 // independently normalized. Higher setting adds intermediary directions.
 const dirs=[],weights=[];
 for(let k=0;k<3;k++)for(const sign of [-1,1]){const v=[0,0,0];v[k]=sign;dirs.push(v);weights.push(quality>=3?.04761904762:1/15);}
 const a=1/Math.sqrt(3);
 for(const x of [-a,a])for(const y of [-a,a])for(const z of [-a,a]){dirs.push([x,y,z]);weights.push(quality>=3?.03214285714:.075);}
 if(quality>=3){const v=1/Math.sqrt(2);for(let k=0;k<3;k++)for(const p of [-v,v])for(const q of [-v,v]){const d=[0,0,0];d[(k+1)%3]=p;d[(k+2)%3]=q;dirs.push(d);weights.push(.03809523810);}}
 const basis=dirs.map((d,j)=>[Math.max(0,d[0]),Math.max(0,d[1]),Math.max(0,d[2]),Math.max(0,-d[0]),Math.max(0,-d[1]),Math.max(0,-d[2])].map(v=>v*weights[j]));
 const norm=Array(6).fill(0);for(const q of basis)for(let k=0;k<6;k++)norm[k]+=q[k];
 const result=new Uint8Array(N*8);result.fill(255);
 let count=0,rays=0,blocked=0,done=0;
 const sums=new Float64Array(6),p=[0,0,0];
 for(let z=0;z<nz;z++){
  p[2]=lo[2]+(hi[2]-lo[2])*z/(nz-1);
  for(let y=0;y<ny;y++){
   p[1]=lo[1]+(hi[1]-lo[1])*y/(ny-1);
   for(let x=0;x<nx;x++){
    done++;if(D[addr(x,y,z)]<=0){if((done&511)===0)progress(done);continue;}
    p[0]=lo[0]+(hi[0]-lo[0])*x/(nx-1);count++;sums.fill(0);
    for(let j=0;j<dirs.length;j++){
     const hit=ray(p,dirs[j],radius,2);rays++;
     if(typeof hit!=='number'||!(hit>0&&hit<radius))continue;
     blocked++;
     const u=Math.max(0,Math.min(1,(hit-.012)/(radius-.012))),loss=1-u*u*(3-2*u);
     for(let k=0;k<6;k++)sums[k]+=loss*basis[j][k];
    }
    const i=4*(x+nx*2*(y+ny*z)),j=i+nx*4;
    for(let k=0;k<3;k++){result[i+k]=Math.round(255*Math.max(0,1-sums[k]/norm[k]));result[j+k]=Math.round(255*Math.max(0,1-sums[k+3]/norm[k+3]));}
    if((done&511)===0)progress(done);
   }
  }
  if(pause)await pause();
 }
 progress(N);
 return {result,probes:N,candidates:count,rays,blocked,directions:dirs.length};
}
