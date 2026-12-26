// Project equal-area pane samples along the actual directional light.
// Each lit footprint subtends dA_window * |sun.z| * cos(exit) /
// (cos(incidence) * distance²). Lambertian incidence cancels the denominator.
// Store the isotropic mean and vertical first moment, independent of sky GI.
function solarField118(s,trace,ray,pane,fabric){
 const data=new Float32Array(8*5*10*4),d=s.map(v=>-v);
 let hits=0,links=0;
 if(!(s[1]>0&&d[2]>.001))return {data,hits,links};
 const area=3*.67*1.33*d[2]/72;
 for(let i=0;i<72;i++){
  const w=pane((i%12+.5)/12,(Math.floor(i/12)+.5)/6);
  const outside=w.map((v,k)=>v+s[k]*.19/d[2]);
  if(ray(outside,d,.19/d[2]+.003))continue;
  const {h,n,axis,sign,mat}=trace(w,d);
  const normal=n||[0,1,2].map(k=>k===axis?sign:0);
  const inc=normal.reduce((v,a,k)=>v+a*s[k],0);
  if(!(inc>1e-5&&h[2]>-3.037))continue;
  const through=fabric(h,outside);
  if(!(through>0))continue;
  hits++;
  for(let j=0;j<400;j++){
   const p=[-2.5+5*(j%8+.5)/8,2.65*(Math.floor(j/8)%5+.5)/5,-3.04+5.9*(Math.floor(j/40)+.5)/10];
   const delta=p.map((v,k)=>v-h[k]),r=Math.hypot(...delta);
   if(r<.01)continue;
   const out=delta.map(v=>v/r),cos=normal.reduce((v,a,k)=>v+a*out[k],0);
   if(cos<=0||ray(h,out,r))continue;
   // Limit each finite patch to a hemisphere, then bound total radiance below.
   const f=Math.min(2*Math.PI*inc,area*cos/(r*r))*through*fabric(h,p)/(4*Math.PI*Math.PI);
   links++;
   let sum=0;
   for(let k=0;k<3;k++){
    const c=f*Math.min(.92,Math.max(0,mat[k]));
    data[j*4+k]+=c;sum+=c;
   }
   data[j*4+3]-=out[1]*sum/3;
  }
 }
 for(let a=0;a<data.length;a+=4){
  const scale=Math.max(1,Math.PI*Math.max(data[a],data[a+1],data[a+2]));
  for(let k=0;k<4;k++)data[a+k]/=scale;
 }
 return {data,hits,links};
}
const solarTex118=new T.DataTexture(new Uint16Array(1600),8,50,T.RGBAFormat,T.HalfFloatType);
solarTex118.type=T.HalfFloatType;solarTex118.format=T.RGBAFormat;
solarTex118.minFilter=solarTex118.magFilter=T.LinearFilter;
solarTex118.needsUpdate=true;
const solarFlux118={value:new T.Color(0)},solar118={last:-Infinity};
function installSolar118(key,source,scene118){
 const a=solar118;
 if(a.key===key&&a.worker)return;
 a.worker?.terminate();
 Object.assign(a,{key,worker:null,pending:false,last:-Infinity});
 const url=URL.createObjectURL(new Blob([source],{type:'text/javascript'}));
 try{
  const worker=a.worker=new Worker(url);
  worker.onerror=e=>{if(worker===a.worker){worker.terminate();a.worker=null;window.roomSolar118={error:e.message};}};
  worker.onmessage=({data:{data,dir,hits,links}})=>{
   if(worker!==a.worker)return;
   a.pending=false;
   if(!data.every(Number.isFinite))return;
   const was=a.dir;const next=Uint16Array.from(data,v=>T.DataUtils.toHalfFloat(v));
   if(was){a.blend={from:solarTex118.image.data.slice(),to:next,start:performance.now()};}else{solarTex118.image.data.set(next);solarTex118.needsUpdate=true;}
   a.dir=new T.Vector3(...dir);a.readyKey=key;
   window.roomSolar118={dir,hits,links,peak:Math.max(...data),ms:performance.now()-a.last,key,geometryCurrent:true};
  };
  // Own only the compact geometry copy. Never detach the GI packet.
  const packet=scene118.packet;
  packet.geom=new Float32Array(packet.geom);
  window.roomSolarWorker118={bytes:packet.geom.byteLength+packet.bounds.byteLength+packet.links.byteLength+packet.refs.byteLength,key};
  worker.postMessage({scene118},[packet.geom.buffer]);
 }finally{URL.revokeObjectURL(url);}
}
function tickSolar118(t){
 const a=solar118;
 solarFlux118.value.setRGB(0,0,0);
 if(a.blend){const b=a.blend,f=Math.max(0,Math.min(1,(t-b.start)/650));for(let i=0;i<b.to.length;i++)solarTex118.image.data[i]=T.DataUtils.toHalfFloat(T.MathUtils.lerp(T.DataUtils.fromHalfFloat(b.from[i]),T.DataUtils.fromHalfFloat(b.to[i]),f));solarTex118.needsUpdate=true;if(f>=1)a.blend=null;}
 if(!(day.intensity>0))return;
 const current=state348()+'|'+curtain.opacity,matching=a.key===current,ready=a.readyKey===current;
 const s=new T.Vector3().subVectors(day.position,day.target.position).normalize();
 if(s.y<=0||s.z>=0)return;
 const dot=a.dir?s.dot(a.dir):-1;
 // Reject stale jumps. Resample after ~1 degree, at most once per second.
 const similarity=T.MathUtils.smoothstep(dot,.9962,.99939);
 if(a.dir&&similarity>0)solarFlux118.value.copy(day.color).multiplyScalar(day.intensity*similarity*(ready?1:.72));
 if(window.roomSolar118&&!window.roomSolar118.error)window.roomSolar118.geometryCurrent=ready;
 if(matching&&a.worker&&(!busy348||frameAvg840<35)&&!a.pending&&(!ready||dot<.99985)&&t-a.last>=1000){
  a.last=t;a.pending=true;a.worker.postMessage({dir:s.toArray()});
 }
}
