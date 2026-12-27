// Sparse physically sampled diffuse receiver irradiance. Worker-safe.
// Source responses are independent unit fields; no direct receiver term.
function computeLocalTransport154(points,packet,options,report){
 const {giTexSize611,bounces,paths,sun,clockP,clockRange,sourceEmitters141}=options;
 const srgb69=Float64Array.from({length:256},(_,i)=>{const v=i/255;return v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4);}),linear71=Float64Array.from({length:256},(_,i)=>i/255);
 const wrap154=(v,mode)=>{if(v>=0&&v<=1)return v;if(mode===1000)return v-Math.floor(v);if(mode===1002)return Math.abs(Math.floor(v)%2)===1?Math.ceil(v)-v:v-Math.floor(v);return Math.max(0,Math.min(1,v));};
 const index154=(i,n,wrap)=>wrap===1000?((i%n)+n)%n:Math.max(0,Math.min(n-1,i));
 function reflect154(t,u,v){if(!t.uv||!t.tex||!t.data)return t.mat;const a=1-u-v,x=a*t.uv[0]+u*t.uv[2]+v*t.uv[4],y=a*t.uv[1]+u*t.uv[3]+v*t.uv[5],m=t.tex.matrix;let U=wrap154(m[0]*x+m[3]*y+m[6],t.tex.wrapS),V=wrap154(m[1]*x+m[4]*y+m[7],t.tex.wrapT);if(t.tex.flipY)V=1-V;if(!Number.isFinite(U)||!Number.isFinite(V))return t.mat;const n=giTexSize611,px=U*n-.5,py=V*n-.5,ix=Math.floor(px),iy=Math.floor(py),fx=px-ix,fy=py-iy,x0=index154(ix,n,t.tex.wrapS),x1=index154(ix+1,n,t.tex.wrapS),y0=n*index154(iy,n,t.tex.wrapT),y1=n*index154(iy+1,n,t.tex.wrapT);let r=0,g=0,b=0,w=0;const linear=t.tex.colorSpace==='srgb'?srgb69:linear71;for(let dy=0;dy<2;dy++)for(let dx=0;dx<2;dx++){const i=4*((dx?x1:x0)+(dy?y1:y0));if(t.data[i+3]<128)continue;const q=(dx?fx:1-fx)*(dy?fy:1-fy);r+=q*linear[t.data[i]];g+=q*linear[t.data[i+1]];b+=q*linear[t.data[i+2]];w+=q;}return w>1e-8?boundReflectance831([t.base[0]*r/w,t.base[1]*g/w,t.base[2]*b/w]):t.mat;}
 const ray=makePackedRay91(packet,reflect154);
 const dot=(a,b)=>a.reduce((s,v,k)=>s+v*b[k],0),lum=a=>a[0]*.2126+a[1]*.7152+a[2]*.0722,add=(a,w,g)=>{for(let k=0;k<3;k++)a[k]+=w[k]*g;},cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],unit=a=>{const l=Math.hypot(...a);return a.map(v=>v/Math.max(1e-12,l));};
 const visible=(o,w)=>{const d=w.map((v,k)=>v-o[k]),len=Math.hypot(...d);return len<.001||!ray(o,d.map(v=>v/len),len-.0005,false,.0002);};
 const throughWindow=(o,w)=>{const dz=o[2]-w[2];if(dz<=.015)return visible(o,w);const q=w.map((v,k)=>v+(v-o[k])*(.19/dz));return visible(o,q);};
 function sampleDirection(n,u,v){const t=unit(cross(Math.abs(n[1])<.9?[0,1,0]:[1,0,0],n)),b=cross(n,t),rr=Math.sqrt(u),phi=2*Math.PI*v;return n.map((q,k)=>q*Math.sqrt(1-u)+rr*(Math.cos(phi)*t[k]+Math.sin(phi)*b[k]));}
 function exitWindow(o,d){if(d[2]>=-1e-8)return null;const t=(-3.04-o[2])/d[2];if(t<=0)return null;const h=o.map((v,k)=>v+d[k]*t);return windowContains95(h)&&throughWindow(o,h)?h:null;}
 const out=new Float32Array(points.length*5*4),stats={paths:0,escapes:0,windowExits:0,validHits:0,maxRelativeError:0};
 for(let ir=0;ir<points.length;ir++){
  const row=points[ir],sums=Array.from({length:5},()=>[0,0,0]),ssq=Array(5).fill(0),tot=Array(5).fill(0);
  let seed=(0x9e3779b9^(row.id*0x1234567))>>>0;function rand(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296;}
  for(let j=0;j<paths;j++){
   const vals=Array.from({length:5},()=>[0,0,0]),w=[1,1,1];let o=row.p.slice(),d=sampleDirection(row.n,((j+.5)*.7548776662466927)%1,((j+.5)*.618033988749895)%1),prev=null;stats.paths++;
   for(let b=0;b<bounces;b++){
    const hit=ray(o,d,12,true,.0002);
    if(!hit){
     const h=exitWindow(o,d);if(h){stats.windowExits++;if(b>0&&prev){const delta=h.map((v,k)=>v-prev.h[k]),r2=dot(delta,delta),pdfSky=r2/(2.6733*Math.max(.00001,Math.abs(delta[2])/Math.sqrt(Math.max(1e-8,r2)))),pdfBounce=prev.survival*Math.max(0,dot(prev.n,d))/Math.PI,g=Math.max(0,Math.min(1,transmission350(prev.o,h)||0))*pdfBounce/Math.max(1e-12,pdfBounce+pdfSky);add(vals[0],w,g);}}else stats.escapes++;
     break;
    }
    const h=o.map((v,k)=>v+d[k]*hit.t),n=hit.n;if(!h.every(Number.isFinite)||!n.every(Number.isFinite))break;stats.validHits++;
    for(let k=0;k<3;k++)w[k]*=Number.isFinite(hit.mat[k])?Math.max(0,Math.min(.95,hit.mat[k])):0;
    if(Math.max(...w)<1e-5)break;
    o=h.map((v,k)=>v+n[k]*.0005);
    const survival=b>=2&&b+1<bounces?Math.min(.95,Math.max(.05,Math.max(...w))):1;
    const ww=windowSample95(rand(),rand()),v=ww.map((q,k)=>q-h[k]),r2=dot(v,v),cos=Math.max(0,dot(n,v))/Math.sqrt(Math.max(r2,1e-8)),gain=r2>1e-6?2.6733*cos*Math.max(0,-v[2])/(Math.PI*r2**1.5):0;
    if(gain>0&&throughWindow(o,ww)){const pdfSky=r2/(2.6733*Math.max(.00001,-v[2]/Math.sqrt(r2))),pdfBounce=survival*cos/Math.PI,mix=b===bounces-1?1:pdfSky/Math.max(1e-12,pdfSky+pdfBounce);add(vals[0],w,gain*Math.max(0,Math.min(1,transmission350(o,ww)||0))*mix);}
    const [lamp,tv]=sourceReturn141(h,n,o,visible,sourceEmitters141);add(vals[1],w,lamp);add(vals[2],w,tv);
    if(sun[1]>0&&sun[2]<-.001){const t=(-3.04-h[2])/sun[2],inc=Math.max(0,dot(n,sun));if(t>0&&inc>0){const win=h.map((q,k)=>q+t*sun[k]);if(windowContains95(win)&&throughWindow(o,win))add(vals[3],w,inc/Math.PI*Math.max(0,Math.min(1,transmission350(o,win)||0)));}}
    const dv=clockP.map((v,k)=>v-h[k]),dl=Math.hypot(...dv),cc=Math.max(0,dot(n,dv)/Math.max(dl,.0001));if(dl<clockRange&&cc>0&&visible(o,clockP)){const c=Math.max(0,1-(dl/clockRange)**4);add(vals[4],w,cc*c*c/(Math.PI*Math.max(.01,dl*dl)));}
    if(survival<1){if(rand()>survival)break;for(let k=0;k<3;k++)w[k]/=survival;}
    prev={h,o,n,survival};d=sampleDirection(n,rand(),rand());
   }
   for(let k=0;k<5;k++){const l=lum(vals[k]);for(let a=0;a<3;a++)sums[k][a]+=vals[k][a];ssq[k]+=l*l;tot[k]+=l;}
  }
  for(let k=0;k<5;k++){const a=4*(ir*5+k),avg=tot[k]/paths,se=Math.sqrt(Math.max(0,(ssq[k]-tot[k]*tot[k]/paths)/Math.max(1,paths-1)/paths));for(let c=0;c<3;c++)out[a+c]=Math.min(65504,Math.max(0,sums[k][c]/paths));
   // Statistical confidence changes replacement weight, not irradiance.
   // Dark cells use a small absolute noise threshold instead of dividing
   // by near-zero energy. A valid zero is distinct from a missing probe.
   out[a+3]=Math.min(1,Math.max(0,1-1.96*se/Math.max(avg,.0005)));stats.maxRelativeError=Math.max(stats.maxRelativeError,se/Math.max(avg,.0005));}
  if((ir&7)===7)report(ir+1);
 }
 report(points.length);return {out,stats};
}
