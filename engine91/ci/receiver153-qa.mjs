import fs from 'node:fs/promises';import path from 'node:path';import http from 'node:http';import {createRequire} from 'node:module';import crypto from 'node:crypto';import {performance} from 'node:perf_hooks';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json')),{chromium}=require('playwright');
const mode='narrow',dir='receiver-narrow',sha='fca9b5bd41d287a2ad0f7fe40259abd04b167bbdf23338434743006fcbc8a81a';
import {receiverParityHook} from './gpu_hash_parity153.mjs';
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:1,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const survey=`
window.roomReceiverSurvey150=async function(){
 const started=performance.now(),packet=await getTransportPacket91(),ray=makePackedRay91(packet,null),geom=packet.geom,{nx,ny,nz,lo,hi,reach}=contactSpec108;
 const widths=contactTex108.image.width,panels=widths/nx,steps=[(hi[0]-lo[0])/(nx-1),(hi[1]-lo[1])/(ny-1),(hi[2]-lo[2])/(nz-1)],dims=[nx,ny,nz];
 function roomBoundary(p,n){return n[1]<-.999&&Math.abs(p[1]-2.65)<.0025||n[0]<-.999&&Math.abs(p[0]-2.45)<.0025||n[0]>.999&&Math.abs(p[0]+2.45)<.0025||n[2]<-.999&&Math.abs(p[2]-2.80)<.0025||n[2]>.999&&Math.abs(p[2]+2.80)<.0025||n[1]>.999&&(Math.abs(p[1])<.0008||Math.abs(p[1]-.0185)<.0008);}
 let matched=false;
 function read(p,n){
  matched=false;const g=p.map((v,k)=>(v-lo[k])/steps[k]*2),b=g.map(Math.floor),a=n.map(Math.abs),axis=a[0]>=a[1]&&a[0]>=a[2]?0:a[1]>=a[2]?1:2,key=(b[0]+102*(b[1]+56*b[2]))*24+(axis+(n[axis]<0?3:0))*4+Math.min(3,Math.floor((g[axis]-b[axis])*4))+1,h=(key%1024*503+Math.floor(key/1024)*251)%524288;
  for(let j=0;j<8;j++){const slot=(h+j)%524288,i=4*(204+slot%307+widths*Math.floor(slot/307)),k=contactData108[i]+256*contactData108[i+1]+65536*contactData108[i+2];if(k===key){matched=true;return .65*contactData108[i+3]/255;}if(!k)break;}return .65;
 }
 const keys=['day','secondary','artificial','contact','escape'],classes=['gap0to30mm','gap30to75mm','gap75to160mm','gap160to380mm','open'],results={},unique=new Set(),examples=[],closeParity=[],openParity=[];
 for(const k of classes)results[k]={count:0,base:[0,0,0,0,0],actual:[0,0,0,0,0],meanClear:0,meanEstimate:0,openReduced:0,binHit:0,cornerSamples:0,baseBlockedMass:0,actualBlockedMass:0};
 function blockedMass(p,n,offset){
  const grid=[nx313,ny313,nz313],g=p.map((v,k)=>Math.max(0,Math.min(grid[k]-1,(v+n[k]*offset-lo[k])/(hi[k]-lo[k])*(grid[k]-1)))),b=g.map(Math.floor),f=g.map((v,k)=>v-b[k]),o=p.map((v,k)=>v+n[k]*.0005);let mass=0;
  for(let m=0;m<8;m++){const q=b.map((v,k)=>lo[k]+Math.min(grid[k]-1,v+((m>>k)&1))*(hi[k]-lo[k])/(grid[k]-1)),w=f.reduce((a,v,k)=>a*(((m>>k)&1)?v:1-v),1);if(w<1e-6)continue;const d=q.map((v,k)=>v-o[k]),len=Math.hypot(...d);if(len>.002&&ray(o,d.map(v=>v/len),len-.001,false,.0002))mass+=w;}
  return mass;
 }
 let checked=0;const stride=Math.max(1,Math.floor(packet.triangles/32000));
 // Held-out barycentric samples deliberately differ from production centroid lattice.
 for(let ti=0;ti<packet.triangles;ti+=stride){
  const j=ti*12,n=[geom[j+9],geom[j+10],geom[j+11]],nl=Math.hypot(...n);if(nl<.8||!Number.isFinite(nl))continue;for(let k=0;k<3;k++)n[k]/=nl;
  const u=.213+(ti%5)*.041,v=.351+(ti%3)*.035,p=[0,1,2].map(k=>geom[j+k]+geom[j+3+k]*u+geom[j+6+k]*v);
  if(roomBoundary(p,n)||p.some((v,k)=>v<lo[k]||v>hi[k]))continue;
  // De-bias highly tessellated objects and multiple coplanar triangles.
  const key=p.map(v=>Math.round(v/.025)).join(',')+':'+n.map(v=>Math.round(v*3)).join(',');if(unique.has(key))continue;unique.add(key);
  const o=p.map((v,k)=>v+n[k]*.0005),h=ray(o,n,.65,2,.0002),clear=Number.isFinite(h)?h+.0005:.65,estimate=read(p,n);
  const c=clear<.03?0:clear<.075?1:clear<.16?2:clear<.38?3:4,R=results[classes[c]];R.count++;R.binHit+=Number(matched);const parity={p,n,estimate};if(estimate<.08&&closeParity.length<48)closeParity.push(parity);if(estimate>.60&&openParity.length<48)openParity.push(parity);R.meanClear+=clear;R.meanEstimate+=estimate;
  const nominal=Math.min(.16,Math.max(.045,.85*(Math.abs(n[0])*5/(nx313-1)+Math.abs(n[1])*2.65/(ny313-1)+Math.abs(n[2])*5.9/(nz313-1))));
  const base=[nominal,.38,.075,.086,.05],actual=panels===4?base:[Math.min(nominal,Math.max(.0003,estimate*.45)),Math.min(.38,Math.max(.0003,estimate*.75)),Math.min(.075,Math.max(.0003,estimate*.45)),Math.min(.086,Math.max(.0003,estimate*.45)),Math.min(.05,Math.max(.0003,estimate*.45))];
  for(let k=0;k<5;k++){R.base[k]+=Number(base[k]>clear+.0005);R.actual[k]+=Number(actual[k]>clear+.0005);}
  if(c===4&&actual[0]<base[0]*.85)R.openReduced++;
  if(checked%12===0){R.cornerSamples++;R.baseBlockedMass+=blockedMass(p,n,base[0]);R.actualBlockedMass+=blockedMass(p,n,actual[0]);}
  if(c<3&&base[0]>clear&&examples.length<18)examples.push({p,n,clear,estimate,base,actual});
  if(++checked%1000===0)await new Promise(r=>setTimeout(r,0));
 }
 for(const v of Object.values(results)){v.meanClear/=Math.max(1,v.count);v.meanEstimate/=Math.max(1,v.count);v.baseBlockedMass/=Math.max(1,v.cornerSamples);v.actualBlockedMass/=Math.max(1,v.cornerSamples);}
 return {checked,triangles:packet.triangles,atlasWidth:widths,panels,bytes:contactData108.byteLength,keys,results,examples,paritySamples:[...closeParity,...openParity],elapsedMs:Math.round(performance.now()-started)};
};
`;
const hook=`
window.roomReceiverView150=function(){
 const old=camera.position.clone(),q=camera.quaternion.clone(),out=[];
 for(const [name,p,t] of [['wardrobe',[.2,1.55,1.55],[1.8,1.18,2.1]],['bed',[-.7,1.55,-.7],[.1,.5,-1.7]],['open-room',[.3,1.55,1.2],[-.2,1.25,-2.6]]]){
  camera.position.set(...p);camera.lookAt(...t);camera.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;render368();
  const c=document.createElement('canvas');c.width=128;c.height=76;const ctx=c.getContext('2d',{willReadFrequently:true});ctx.drawImage(r.domElement,0,0,c.width,c.height);const data=ctx.getImageData(0,0,c.width,c.height).data;
  let mean=0,sq=0,n=0;for(let y=8;y<68;y++)for(let x=28;x<100;x++){const i=4*(x+y*c.width),v=(.2126*data[i]+.7152*data[i+1]+.0722*data[i+2])/255;mean+=v;sq+=v*v;n++;}
  const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);let maxSamplers=0,failed=0;for(const p of r.info.programs||[]){const pr=p.program,k=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let j=0;j<k;j++){const u=gl.getActiveUniform(pr,j);if(u&&types.has(u.type))count+=u.size;}maxSamplers=Math.max(maxSamplers,count);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))failed++;}
  out.push({name,mean:mean/n,variance:sq/n-(mean/n)**2,maxSamplers,failed,gpu:window.roomGPUHealth42(),draws:r.info.render.calls});
 }
 camera.position.copy(old);camera.quaternion.copy(q);camera.updateMatrixWorld(true);return out;
};
`;
const src=await fs.readFile(path.join(root,dir,'room.html'),'utf8');
if(crypto.createHash('sha256').update(src).digest('hex')!==sha)throw Error('wrong exact source');
const marker='return transportPacket91;\n}\n',entry='start277().catch(e=>';if(src.split(marker).length!==2||src.split(entry).length!==2)throw Error('QA anchors');let test=src.replace(marker,marker+survey).replace(entry,hook+receiverParityHook(src)+entry);
await fs.writeFile(path.join(root,dir,'receiver-qa.html'),test);
const server=http.createServer(async(req,res)=>{try{const file=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));if(!file.startsWith(root+path.sep))throw Error('outside QA root');const ext=path.extname(file);if(!['.html','.js','.json'].includes(ext))throw Error('unsupported path');res.writeHead(200,{'Content-Type':ext==='.html'?'text/html; charset=utf-8':ext==='.json'?'application/json':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(await fs.readFile(file));}catch{res.writeHead(404);res.end('not found');}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
const page=await browser.newPage({viewport:{width:840,height:500},deviceScaleFactor:1,isMobile:true,hasTouch:true}),report={mode,sha,errors:[]};
page.on('pageerror',e=>report.errors.push(String(e.message).replace(/data:[^\s]+/g,'[omitted]').slice(0,500)));
await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);
await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
try{
 const started=performance.now();await page.goto(base+'/'+dir+'/receiver-qa.html',{waitUntil:'domcontentloaded',timeout:60000});
 await page.waitForFunction(()=>window.roomReceiverView150&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:210000});
 report.startupMs=Math.round(performance.now()-started);
 await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid&&window.roomContact108?.().valid&&window.roomContact108?.().strength>0,null,{timeout:420000});
 report.valid=await page.evaluate(()=>({status:window.roomGI870,contact:window.roomContact108(),gpu:window.roomGPUHealth42()}));report.survey=await page.evaluate(()=>window.roomReceiverSurvey150());report.views=await page.evaluate(()=>window.roomReceiverView150());report.parity=await page.evaluate(s=>window.roomReceiverGPUParity152(s),report.survey.paritySamples);
 report.ok=!report.errors.length&&report.survey.checked>1000&&report.parity?.ok&&report.views.every(x=>x.maxSamplers<=16&&!x.failed&&!x.gpu.shaderErrors&&!x.gpu.contextLost);
}catch(e){report.ok=false;report.failure=String(e.message).slice(0,500);}
await browser.close();await new Promise(r=>server.close(r));await fs.writeFile(path.join(root,'receiver-report-'+mode+'.json'),JSON.stringify(report,null,2));console.log(JSON.stringify({ok:report.ok,failure:report.failure,mode,errors:report.errors,checked:report.survey?.checked}));if(!report.ok)process.exitCode=1;
