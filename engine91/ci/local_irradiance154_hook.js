// QA-only true local receiver irradiance measurement. No runtime patch.
// Installed inside the completed bake closure, using the exact current BVH,
// texture reflectance, glazing, curtain and sourceReturn141 emitter model.
window.roomLocalIrradiance154=async function(){
 const started=performance.now(),packet=await getTransportPacket91();
 // Packed transport stores the texture transform as a numeric matrix,
 // not Three.Texture. Match the exact current worker's reflectance path.
 const wrap154=(v,mode)=>{if(v>=0&&v<=1)return v;if(mode===1000)return v-Math.floor(v);if(mode===1002)return Math.abs(Math.floor(v)%2)===1?Math.ceil(v)-v:v-Math.floor(v);return Math.max(0,Math.min(1,v));};
 const index154=(i,n,wrap)=>wrap===1000?((i%n)+n)%n:Math.max(0,Math.min(n-1,i));
 function reflect154(t,u,v){if(!t.uv||!t.tex||!t.data)return t.mat;const a=1-u-v,x=a*t.uv[0]+u*t.uv[2]+v*t.uv[4],y=a*t.uv[1]+u*t.uv[3]+v*t.uv[5],m=t.tex.matrix;let U=wrap154(m[0]*x+m[3]*y+m[6],t.tex.wrapS),V=wrap154(m[1]*x+m[4]*y+m[7],t.tex.wrapT);if(t.tex.flipY)V=1-V;if(!Number.isFinite(U)||!Number.isFinite(V))return t.mat;const n=giTexSize611,px=U*n-.5,py=V*n-.5,ix=Math.floor(px),iy=Math.floor(py),fx=px-ix,fy=py-iy,x0=index154(ix,n,t.tex.wrapS),x1=index154(ix+1,n,t.tex.wrapS),y0=n*index154(iy,n,t.tex.wrapT),y1=n*index154(iy+1,n,t.tex.wrapT);let r=0,g=0,b=0,w=0;const linear=t.tex.colorSpace==='srgb'?srgb69:linear71;for(let dy=0;dy<2;dy++)for(let dx=0;dx<2;dx++){const i=4*((dx?x1:x0)+(dy?y1:y0));if(t.data[i+3]<128)continue;const q=(dx?fx:1-fx)*(dy?fy:1-fy);r+=q*linear[t.data[i]];g+=q*linear[t.data[i+1]];b+=q*linear[t.data[i+2]];w+=q;}return w>1e-8?boundReflectance831([t.base[0]*r/w,t.base[1]*g/w,t.base[2]*b/w]):t.mat;}
 const ray=makePackedRay91(packet,reflect154);
 const dot=(a,b)=>a.reduce((s,v,k)=>s+v*b[k],0),lum=a=>a[0]*.2126+a[1]*.7152+a[2]*.0722,add=(a,w,g)=>{for(let k=0;k<3;k++)a[k]+=w[k]*g;},cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],unit=a=>{const l=Math.hypot(...a);return a.map(v=>v/Math.max(1e-12,l));};
 const visible=(o,w)=>{const d=w.map((v,k)=>v-o[k]),len=Math.hypot(...d);return len<.001||!ray(o,d.map(v=>v/len),len-.0005,false,.0002);};
 const throughWindow=(o,w)=>{const dz=o[2]-w[2];if(dz<=.015)return visible(o,w);const q=w.map((v,k)=>v+(v-o[k])*(.19/dz));return visible(o,q);};
 function sampleDirection(n,u,v){const t=unit(cross(Math.abs(n[1])<.9?[0,1,0]:[1,0,0],n)),b=cross(n,t),rr=Math.sqrt(u),phi=2*Math.PI*v;return n.map((q,k)=>q*Math.sqrt(1-u)+rr*(Math.cos(phi)*t[k]+Math.sin(phi)*b[k]));}
 const sun=unit(day.position.clone().sub(day.target.position).toArray());
 const clockP=clockLight324.getWorldPosition(new T.Vector3()).toArray(),clockRange=clockLight324.distance||4;
 function exitWindow(o,d){if(d[2]>=-1e-8)return null;const t=(-3.04-o[2])/d[2];if(t<=0)return null;const h=o.map((v,k)=>v+d[k]*t);return windowContains95(h)&&throughWindow(o,h)?h:null;}
 function shellPoint(face,u,v){
  if(face==='east')return {p:[2.4495,.02+2.61*u,-2.75+5.5*v],n:[-1,0,0]};
  if(face==='west')return {p:[-2.4495,.02+2.61*u,-2.75+5.5*v],n:[1,0,0]};
  if(face==='north')return {p:[-2.4+4.8*u,.02+2.61*v,2.7995],n:[0,0,-1]};
  if(face==='ceiling')return {p:[-2.4+4.8*u,2.6495,-2.75+5.5*v],n:[0,-1,0]};
  if(face==='rug-floor')return {p:[-2.30+4.60*u,.019,-2.55+5.10*v],n:[0,1,0]};
 }
 // Only actual receiver-facing opaque surfaces: reverse normal ray must hit
 // the real receiving plane. No virtual wall/window aperture sample.
 const receivers=[];
 for(const face of ['east','west','north','ceiling','rug-floor']){
  const narrow=[],open=[];
  for(let i=0;i<33;i++)for(let j=0;j<39;j++){
   const {p,n}=shellPoint(face,(i+.5)/33,(j+.5)/39),back=ray(p,n.map(v=>-v),.006,2,.0002);
   if(!Number.isFinite(back))continue;
   const near=ray(p,n,.65,2,.0002),clear=Number.isFinite(near)?near+.0005:.65;
   if(clear>.006&&clear<.12)narrow.push({face,p,n,clear,back});
   if(clear>.5)open.push({face,p,n,clear,back});
  }
  narrow.sort((a,b)=>a.clear-b.clear);open.sort((a,b)=>a.p[2]-b.p[2]||a.p[0]-b.p[0]);
  if(narrow.length)receivers.push({...narrow[Math.floor(narrow.length*.45)],kind:'narrow',population:narrow.length});
  if(open.length)receivers.push({...open[Math.floor(open.length*.5)],kind:'open',population:open.length});
 }
 function sampleGrid(data,dims,p,ch=0,nch=3,lo=[-2.5,0,-3.04],span=[5,2.65,5.9],centered=false){
  const g=p.map((v,k)=>Math.max(0,Math.min(dims[k]-1,centered?(v-lo[k])/span[k]*dims[k]-.5:(v-lo[k])/span[k]*(dims[k]-1)))),b=g.map(Math.floor),f=g.map((v,k)=>v-b[k]),o=Array(nch).fill(0);
  for(let i=0;i<8;i++){const q=b.map((v,k)=>Math.min(dims[k]-1,v+((i>>k)&1))),w=f.reduce((a,v,k)=>a*(((i>>k)&1)?v:1-v),1),a=4*(q[0]+dims[0]*(q[1]+dims[1]*q[2]));for(let k=0;k<nch;k++)o[k]+=w*T.DataUtils.fromHalfFloat(data[a+ch+k]);}return o;
 }
 function coarse(row){
  const n=row.n,p=row.p,clear=row.clear,cell=[5/(nx313-1),2.65/(ny313-1),5.9/(nz313-1)],nom=Math.min(.16,Math.max(.045,.85*dot(n.map(Math.abs),cell))),min=row.face==='rug-floor'?.0003:.008;
  const dayP=p.map((v,k)=>v+n[k]*Math.min(nom,Math.max(min,clear*.45))),artP=p.map((v,k)=>v+n[k]*Math.min(.075,Math.max(min,clear*.45)));
  const d=sampleGrid(atlas313,[nx313,ny313,nz313],dayP,1),m=sampleGrid(dirData346,[nx313,ny313,nz313],dayP,0,4),energy=Math.max(.0001,lum(d)),mom=m.slice(0,3).map(v=>v/energy),l=Math.hypot(...mom),u=mom.map(v=>v/Math.max(1,l)),coh=Math.hypot(...u),lobe=Math.min(2.5,Math.max(0,1+1.5*dot(n,u))),mean=1+Math.max(1.5*coh-1,0)**2/Math.max(6*coh,.0001),t=Math.max(0,Math.min(1,(energy-.0001)/(.003-.0001))),smooth=t*t*(3-2*t),orient=1+.8*smooth*(lobe/mean-1);
  const a=sampleGrid(lampData374,[lx611,ly611,lz611],artP,0,4),tv=sampleGrid(tvData376,[lx611,ly611,lz611],artP,0,4),solar=sampleGrid(solarTex118.image.data,[8,5,10],dayP,0,4,[-2.5,0,-3.04],[5,2.65,5.9],true);
  return {dayRaw:d,dayOriented:d.map(v=>v*orient),daySupport:m[3],lamp:a.slice(0,3).map(v=>v/Math.max(.25,a[3])),lampSupport:a[3],tv:tv.slice(0,3).map(v=>v/Math.max(.25,tv[3])),tvSupport:tv[3],solar:solar.slice(0,3),dayP,artP};
 }
 const N=768,B=Math.max(2,Math.min(8,gfx610.giBounces)),sourceNames=['sky','lamp','tv','solarUnit','clockUnit'];
 for(let ir=0;ir<receivers.length;ir++){
  const row=receivers[ir],sums=sourceNames.map(()=>[0,0,0]),ssq=sourceNames.map(()=>0),tot=sourceNames.map(()=>0);let escapes=0,windowExits=0,validHits=0;
  let seed=(0x9e3779b9^(ir*0x1234567))>>>0;function rand(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296;}
  for(let j=0;j<N;j++){
   const vals=sourceNames.map(()=>[0,0,0]),w=[1,1,1];let o=row.p.slice(),d=sampleDirection(row.n,((j+.5)*.7548776662466927)%1,((j+.5)*.618033988749895)%1),prev=null;
   for(let b=0;b<B;b++){
    const hit=ray(o,d,12,true,.0002);
    if(!hit){
     const h=exitWindow(o,d);if(h){windowExits++;if(b>0&&prev){const delta=h.map((v,k)=>v-prev.h[k]),r2=dot(delta,delta),pdfSky=r2/(2.6733*Math.max(.00001,Math.abs(delta[2])/Math.sqrt(Math.max(1e-8,r2)))),pdfBounce=prev.survival*Math.max(0,dot(prev.n,d))/Math.PI,g=Math.max(0,Math.min(1,transmission350(prev.o,h)||0))*pdfBounce/Math.max(1e-12,pdfBounce+pdfSky);add(vals[0],w,g);}}else escapes++;
     break;
    }
    const h=o.map((v,k)=>v+d[k]*hit.t),n=hit.n;if(!h.every(Number.isFinite)||!n.every(Number.isFinite))break;validHits++;
    for(let k=0;k<3;k++)w[k]*=Number.isFinite(hit.mat[k])?Math.max(0,Math.min(.95,hit.mat[k])):0;
    if(Math.max(...w)<1e-5)break;
    // Tiny measured-side bias avoids the original 8–12 mm offset crossing
    // a neighboring surface in an actual narrow cavity.
    o=h.map((v,k)=>v+n[k]*.0005);
    const survival=b>=2&&b+1<B?Math.min(.95,Math.max(.05,Math.max(...w))):1;
    const ww=windowSample95(rand(),rand()),v=ww.map((q,k)=>q-h[k]),r2=dot(v,v),cos=Math.max(0,dot(n,v))/Math.sqrt(Math.max(r2,1e-8)),gain=r2>1e-6?2.6733*cos*Math.max(0,-v[2])/(Math.PI*r2**1.5):0;
    if(gain>0&&throughWindow(o,ww)){const pdfSky=r2/(2.6733*Math.max(.00001,-v[2]/Math.sqrt(r2))),pdfBounce=survival*cos/Math.PI,mix=b===B-1?1:pdfSky/Math.max(1e-12,pdfSky+pdfBounce);add(vals[0],w,gain*Math.max(0,Math.min(1,transmission350(o,ww)||0))*mix);}
    const [lamp,tv]=sourceReturn141(h,n,o,visible,sourceEmitters141);add(vals[1],w,lamp);add(vals[2],w,tv);
    if(sun[1]>0&&sun[2]<-.001){const t=(-3.04-h[2])/sun[2],inc=Math.max(0,dot(n,sun));if(t>0&&inc>0){const win=h.map((q,k)=>q+t*sun[k]);if(windowContains95(win)&&throughWindow(o,win))add(vals[3],w,inc/Math.PI*Math.max(0,Math.min(1,transmission350(o,win)||0)));}}
    const dv=clockP.map((v,k)=>v-h[k]),dl=Math.hypot(...dv),cc=Math.max(0,dot(n,dv)/Math.max(dl,.0001));if(dl<clockRange&&cc>0&&visible(o,clockP)){const c=Math.max(0,1-(dl/clockRange)**4);add(vals[4],w,cc*c*c/(Math.PI*Math.max(.01,dl*dl)));}
    if(survival<1){if(rand()>survival)break;for(let k=0;k<3;k++)w[k]/=survival;}
    prev={h,o,n,survival};d=sampleDirection(n,rand(),rand());
   }
   for(let k=0;k<sourceNames.length;k++){const l=lum(vals[k]);for(let a=0;a<3;a++)sums[k][a]+=vals[k][a];ssq[k]+=l*l;tot[k]+=l;}
   if(j===255)row.first256=Object.fromEntries(sourceNames.map((name,k)=>[name,tot[k]/256]));
   if(j%128===0)await new Promise(r=>setTimeout(r,0));
  }
  row.local=Object.fromEntries(sourceNames.map((name,k)=>[name,{rgb:sums[k].map(v=>v/N),luminance:tot[k]/N,stderr:Math.sqrt(Math.max(0,(ssq[k]-tot[k]*tot[k]/N)/Math.max(1,N-1)/N))}]));
  row.coarse=coarse(row);row.pathStats={paths:N,maxBounces:B,escapes,windowExits,validHits};
 }
 return {method:'actual receiver cosine hemisphere, actual triangle BVH/texture albedo, exact glazing and sourceReturn141; no direct receiver contribution',sourceNames,N,B,triangles:packet.triangles,sun,clockRange,receivers,elapsedMs:Math.round(performance.now()-started)};
};
