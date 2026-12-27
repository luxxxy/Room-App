import fs from 'node:fs/promises';import path from 'node:path';import http from 'node:http';import {createRequire} from 'node:module';import crypto from 'node:crypto';import {performance} from 'node:perf_hooks';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json')),{chromium}=require('playwright');
const sha='9a154ea214af0e934e99ac8130248b85f4c52d0d912ac5984c45e80ccde1fb57',dir='candidate';
const src=await fs.readFile(path.join(root,dir,'local154.html'),'utf8');if(crypto.createHash('sha256').update(src).digest('hex')!==sha)throw Error('wrong exact local candidate');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const hook=`
window.qaManualRender137=true;window.qaFixedWeather129=true;
window.qaLocal154=(()=>{
 function samplers(){const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);let maxSamplers=0,failed=0;for(const p of r.info.programs||[]){const pr=p.program,k=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let j=0;j<k;j++){const u=gl.getActiveUniform(pr,j);if(u&&types.has(u.type))count+=u.size;}maxSamplers=Math.max(maxSamplers,count);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))failed++;}return {maxSamplers,failed,gpu:window.roomGPUHealth42(),draws:r.info.render.calls};}
 function status(){const v=window.roomLocalIrradiance154();return {...v,points:v.points.length,source:window.roomDynamicSources44(),gi:window.roomGICacheAudit64(),contact:window.roomContact108().valid,packed:window.roomPackedSources121(),gpu:window.roomGPUHealth42()};}
 function settle(hour,lamp,tv,clock=100){const el=document.querySelector('#hour361');auto361=false;el.value=String(hour*60);el.dispatchEvent(new Event('input',{bubbles:true}));if(on!==lamp)document.querySelector('#light').click();if(tvOn292!==tv)document.querySelector('#tv').click();gfx610.clockEnergy=clock;for(let i=0;i<60;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}scene.updateMatrixWorld(true);syncLocal154(performance.now()+1000);r.shadowMap.needsUpdate=true;render368();return status();}
 function fieldRows(){if(!localState154)return [];return localState154.points.map(p=>{const values=Array.from({length:5},(_,k)=>Array.from(localData154.subarray(4*(p.id+k*localCount154),4*(p.id+k*localCount154)+4),v=>T.DataUtils.fromHalfFloat(v)));return {...p,values};});}
 function receivers(){const rows=fieldRows(),selected=[];for(let face=0;face<7;face++){const q=rows.filter(v=>v.face===face);if(!q.length)continue;q.sort((a,b)=>a.clear-b.clear);selected.push({...q[Math.floor(q.length*.5)],kind:'local'});if(q.length>12)selected.push({...q[Math.floor(q.length*.20)],kind:'local'});}
  selected.push({p:[2.4495,1.404,.564],n:[-1,0,0],clear:.65,kind:'open-east'},{p:[-2.4495,.534,-1.128],n:[1,0,0],clear:.65,kind:'open-west'},{p:[-1.018,2.6495,.141],n:[0,-1,0],clear:.65,kind:'open-ceiling'},{p:[1.255,.019,.392],n:[0,1,0],clear:.65,kind:'open-rug'});return selected;}
 function maskReady(v){localReady154.value=v[0];localSolarReady154.value=v[1];localClockReady154.value=v[2];}
 function hdr(list){
  const target=new T.WebGLRenderTarget(6,6,{type:T.FloatType,depthBuffer:true,stencilBuffer:false}),cam=new T.OrthographicCamera(-.005,.005,.005,-.005,.0002,.028),px=new Float32Array(6*6*4);
  const old={target:r.getRenderTarget(),tone:r.toneMapping,e:r.toneMappingExposure,bg:scene.background,view:lightView840.value,shadow:r.shadowMap.autoUpdate,clear:r.getClearColor(new T.Color()),alpha:r.getClearAlpha(),output:r.outputColorSpace,ready:[localReady154.value,localSolarReady154.value,localClockReady154.value]};
  let out=[];try{
   r.setRenderTarget(target);r.toneMapping=T.NoToneMapping;r.outputColorSpace=T.LinearSRGBColorSpace;r.toneMappingExposure=1;scene.background=null;r.setClearColor(0,0);r.shadowMap.autoUpdate=false;
   for(const item of list){const p=new T.Vector3(...item.p),n=new T.Vector3(...item.n),d=Math.min(.012,item.clear*.3);cam.position.copy(p).addScaledVector(n,d);cam.up.copy(Math.abs(n.y)>.9?new T.Vector3(0,0,-1):new T.Vector3(0,1,0));cam.lookAt(p.clone().addScaledVector(n,-.002));cam.updateMatrixWorld(true);
    const result={...item};for(const [state,ready] of [['before',[0,0,0]],['after',old.ready]]){maskReady(ready);let row={};for(const [key,mode] of [['direct',1],['indirect',2]]){lightView840.value=mode;r.render(scene,cam);r.readRenderTargetPixels(target,0,0,6,6,px);let sum=0,n=0,alpha=0;for(let i=0;i<px.length;i+=4){const v=.2126*px[i]+.7152*px[i+1]+.0722*px[i+2];if(Number.isFinite(v)){sum+=v;n++;alpha+=px[i+3];}}row[key]=sum/Math.max(1,n);row[key+'Finite']=n;row[key+'Alpha']=alpha/Math.max(1,n);}result[state]=row;}out.push(result);}
  }finally{maskReady(old.ready);r.setRenderTarget(old.target);r.toneMapping=old.tone;r.toneMappingExposure=old.e;r.outputColorSpace=old.output;scene.background=old.bg;lightView840.value=old.view;r.shadowMap.autoUpdate=old.shadow;r.setClearColor(old.clear,old.alpha);target.dispose();}
  return out;
 }
 function frame(){
  const old={p:camera.position.clone(),q:camera.quaternion.clone(),f:camera.fov,e:r.toneMappingExposure,ready:[localReady154.value,localSolarReady154.value,localClockReady154.value]},out=[];
  for(const [name,p,t] of [['wide',[-.7,1.52,1.05],[.18,1.25,-2.28]],['gap',[1.38,1.36,-1.62],[2.40,1.40,-1.79]]]){
   camera.position.set(...p);camera.lookAt(...t);camera.fov=name==='gap'?52:72;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.toneMappingExposure=1.03;
   const pair={name};for(const [state,ready] of [['before',[0,0,0]],['after',old.ready]]){maskReady(ready);r.shadowMap.needsUpdate=true;render368();const c=document.createElement('canvas');c.width=128;c.height=76;const ctx=c.getContext('2d',{willReadFrequently:true});ctx.drawImage(r.domElement,0,0,c.width,c.height);const data=ctx.getImageData(0,0,c.width,c.height).data;let mean=0,sq=0,n=0;for(let y=8;y<68;y++)for(let x=28;x<100;x++){const i=4*(x+y*c.width),v=(.2126*data[i]+.7152*data[i+1]+.0722*data[i+2])/255;mean+=v;sq+=v*v;n++;}pair[state]={mean:mean/n,variance:sq/n-(mean/n)**2};}out.push(pair);}
  camera.position.copy(old.p);camera.quaternion.copy(old.q);camera.fov=old.f;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.toneMappingExposure=old.e;maskReady(old.ready);return out;
 }
 function motion(open){const f=furniture34.find(f=>f.g.userData.wardrobeWidth105);if(!f)throw Error('Actual wardrobe front missing');const before=status();f.target=open?1:0;for(let i=0;i<140;i++)animateFurniture34(1/60);syncLocal154();return {before,after:status(),target:f.target,angle:f.g.rotation.y,wanted:f.target*f.angle,currentGeometry:state348()};}
 function blend(){if(!localState154)return null;const t=localState154.start;syncLocal154(t);const a=localReady154.value;syncLocal154(t+325);const b=localReady154.value;syncLocal154(t+650);const c=localReady154.value;return [a,b,c];}
 return {status,settle,receivers,hdr,frame,motion,blend,samplers,fieldRows};
})();
`;
const referenceHook=`
window.qaLocalReference154=async function(points){
 const packet=await getTransportPacket91(),sun=new T.Vector3().subVectors(day.position,day.target.position).normalize().toArray(),clockP=clockLight324.getWorldPosition(new T.Vector3()).toArray();
 const result=computeLocalTransport154(points,packet,{giTexSize611,bounces:Math.max(1,Math.min(5,gfx610.giBounces)),paths:768,sun,clockP,clockRange:clockLight324.distance||4,sourceEmitters141},()=>{});
 return {out:Array.from(result.out),stats:result.stats};
};
`;
let test=src;const entry='start277().catch(e=>',kernelAnchor='async function bakeLocal154(){';if(test.split(kernelAnchor).length!==2)throw Error('reference QA anchor');test=test.replace(kernelAnchor,referenceHook+kernelAnchor);
for(const [a,b] of [[entry,hook+entry],['if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* actual first draws link used programs */'],['weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'],['reflections350(t);render368();','if(!window.qaManualRender137){reflections350(t);render368();}']]){if(test.split(a).length!==2)throw Error('QA anchor '+a);test=test.replace(a,b);}
await fs.writeFile(path.join(root,dir,'local154-qa.html'),test);
const server=http.createServer(async(req,res)=>{try{const file=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));if(!file.startsWith(root+path.sep))throw Error('outside QA root');const ext=path.extname(file);if(!['.html','.js','.json'].includes(ext))throw Error('unsupported path');res.writeHead(200,{'Content-Type':ext==='.html'?'text/html; charset=utf-8':ext==='.json'?'application/json':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(await fs.readFile(file));}catch{res.writeHead(404);res.end('not found');}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port,browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
const page=await browser.newPage({viewport:{width:480,height:270},deviceScaleFactor:1,isMobile:true,hasTouch:true}),report={sha,scope:'Exact actual local bounded receiver prototype; local disabled/enabled same source/geometry/exposure HDR and dynamic invalidation. Numeric only.',errors:[],modes:{}};
page.on('pageerror',e=>report.errors.push(String(e.message).replace(/data:[^\s]+/g,'[omitted]').slice(0,500)));
page.on('console',m=>{if(m.type()==='error'&&!m.text().includes('404'))report.errors.push(m.text().replace(/data:[^\s]+/g,'[omitted]').slice(0,500));});
await page.addInitScript(s=>{localStorage.setItem('room.graphics610',JSON.stringify(s));window.roomOccupancyAudit151=true;},settings);
await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
const write=()=>fs.writeFile(path.join(root,'local154-reference-report.json'),JSON.stringify(report,null,2));
try{
 const started=performance.now();await page.goto(base+'/'+dir+'/local154-qa.html',{waitUntil:'domcontentloaded',timeout:180000});
 await page.waitForFunction(()=>window.qaLocal154&&window.roomHardMaterials129?.().applied&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:210000});
 report.startupMs=Math.round(performance.now()-started);report.start=await page.evaluate(()=>window.qaLocal154.settle(12,true,true));await write();
 await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid&&window.roomLocalIrradiance154?.().valid&&window.roomLocalIrradiance154?.().ready>.99,null,{timeout:420000});
 report.initial=await page.evaluate(()=>window.qaLocal154.status());report.blend=await page.evaluate(()=>window.qaLocal154.blend());report.fields=await page.evaluate(()=>window.qaLocal154.fieldRows());report.receivers=await page.evaluate(()=>window.qaLocal154.receivers());await write();
 const selection=[];for(let face=0;face<7;face++){const q=report.fields.filter(v=>v.face===face);if(q.length){q.sort((a,b)=>a.clear-b.clear);selection.push(q[Math.floor(q.length*.25)]);if(q.length>15)selection.push(q[Math.floor(q.length*.75)]);}}
 const high=await page.evaluate(points=>window.qaLocalReference154(points),selection);report.reference={points:selection,stats:high.stats,rows:[]};let maxFinite=0,large=0,highConf=0,meanRel=0;
 const sourceNames=['sky','lamp','tv','solarUnit','clockUnit'];for(let i=0;i<selection.length;i++)for(let k=0;k<5;k++){const a=selection[i].values[k],b=high.out.slice(4*(i*5+k),4*(i*5+k)+4),lum=v=>.2126*v[0]+.7152*v[1]+.0722*v[2],lo=lum(a),hi=lum(b),abs=Math.abs(lo-hi),rel=abs/Math.max(.0005,hi);maxFinite=Math.max(maxFinite,abs);if(a[3]>=.7){highConf++;meanRel+=rel;if(hi>.001&&rel>.35)large++;}report.reference.rows.push({id:selection[i].id,face:selection[i].face,clear:selection[i].clear,source:sourceNames[k],low:lo,ref:hi,confidence:a[3],referenceConfidence:b[3],abs,rel});}
 report.reference.metrics={maxAbs:maxFinite,highConf,largeHighConfidenceErrors:large,meanHighConfidenceRelative:meanRel/Math.max(1,highConf)};
 report.gpu=await page.evaluate(()=>window.qaLocal154.samplers());report.ok=!report.errors.length&&selection.length>=4&&report.reference.rows.every(q=>Number.isFinite(q.low)&&Number.isFinite(q.ref)&&q.low>=0&&q.ref>=0)&&report.gpu.maxSamplers<=16&&!report.gpu.failed&&!report.gpu.gpu.shaderErrors&&!report.gpu.gpu.contextLost;
}catch(e){report.ok=false;report.failure=String(e.message).slice(0,1000);}
await browser.close();await new Promise(r=>server.close(r));await write();console.log(JSON.stringify({ok:report.ok,failure:report.failure,errors:report.errors,numeric:report.numeric,fields:report.fields?.length}));if(!report.ok)process.exitCode=1;
