import fs from 'node:fs/promises';import path from 'node:path';import http from 'node:http';import {createRequire} from 'node:module';import crypto from 'node:crypto';import {performance} from 'node:perf_hooks';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json')),{chromium}=require('playwright');
const sha='d72d46f596e98f43987d6b093250f3e44ff34a8b42311fea1f2d957b54f246ee',dir='candidate';
const src=await fs.readFile(path.join(root,dir,'local155.html'),'utf8');if(crypto.createHash('sha256').update(src).digest('hex')!==sha)throw Error('wrong exact local candidate');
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
const edgeHook=`
window.qaLocalEdges155=async function(points){
 const packet=await getTransportPacket91(),ray=makePackedRay91(packet,null),by=new Map(points.map(p=>[p.id,p]));
 const dims=[[51,61],[28,61],[28,61],[51,28],[51,28],[51,61],[51,61]],base=[0,61,122,183,211,239,300],anchors=n=>Array.from({length:Math.ceil((n-1)/2)+1},(_,i)=>Math.min(n-1,i*2));
 let connected=0,blocked=0,missing=0,bad=0;
 for(const p of points){const [w,h]=dims[p.face],ii=anchors(w),jj=anchors(h),u=ii.indexOf(p.i),v=jj.indexOf(p.j);for(const [x,y,bit,op] of [[ii[u+1],p.j,2,1],[p.i,jj[v+1],8,4]]){
  if(x===undefined||y===undefined)continue;const q=by.get(x+51*(base[p.face]+y));if(!q){missing++;if(p.links155&bit)bad++;continue;}const d=q.p.map((a,k)=>a-p.p[k]),len=Math.hypot(...d),ok=!ray(p.p,d.map(v=>v/len),len-.0005,false,.0002);if(ok)connected++;else blocked++;if(Boolean(p.links155&bit)!==ok||Boolean(q.links155&op)!==ok)bad++;
 }}return {connected,blocked,missing,bad,ok:bad===0};
};
`;
let test=src;const entry='start277().catch(e=>',edgeAnchor='async function bakeLocal154(){';if(test.split(edgeAnchor).length!==2)throw Error('edge QA anchor');test=test.replace(edgeAnchor,edgeHook+edgeAnchor);
for(const [a,b] of [[entry,hook+entry],['if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* actual first draws link used programs */'],['weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'],['reflections350(t);render368();','if(!window.qaManualRender137){reflections350(t);render368();}']]){if(test.split(a).length!==2)throw Error('QA anchor '+a);test=test.replace(a,b);}
await fs.writeFile(path.join(root,dir,'local154-qa.html'),test);
const server=http.createServer(async(req,res)=>{try{const file=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));if(!file.startsWith(root+path.sep))throw Error('outside QA root');const ext=path.extname(file);if(!['.html','.js','.json'].includes(ext))throw Error('unsupported path');res.writeHead(200,{'Content-Type':ext==='.html'?'text/html; charset=utf-8':ext==='.json'?'application/json':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(await fs.readFile(file));}catch{res.writeHead(404);res.end('not found');}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port,browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
const page=await browser.newPage({viewport:{width:480,height:270},deviceScaleFactor:1,isMobile:true,hasTouch:true}),report={sha,scope:'Exact actual local bounded receiver prototype; local disabled/enabled same source/geometry/exposure HDR and dynamic invalidation. Numeric only.',errors:[],modes:{}};
page.on('pageerror',e=>report.errors.push(String(e.message).replace(/data:[^\s]+/g,'[omitted]').slice(0,500)));
page.on('console',m=>{if(m.type()==='error'&&!m.text().includes('404'))report.errors.push(m.text().replace(/data:[^\s]+/g,'[omitted]').slice(0,500));});
await page.addInitScript(s=>{localStorage.setItem('room.graphics610',JSON.stringify(s));window.roomOccupancyAudit151=true;},settings);
await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
const write=()=>fs.writeFile(path.join(root,'local155-report.json'),JSON.stringify(report,null,2));
try{
 const started=performance.now();await page.goto(base+'/'+dir+'/local154-qa.html',{waitUntil:'domcontentloaded',timeout:180000});
 await page.waitForFunction(()=>window.qaLocal154&&window.roomHardMaterials129?.().applied&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:210000});
 report.startupMs=Math.round(performance.now()-started);report.start=await page.evaluate(()=>window.qaLocal154.settle(12,true,true));await write();
 await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid&&window.roomLocalIrradiance154?.().valid&&window.roomLocalIrradiance154?.().ready>.99,null,{timeout:420000});
 report.initial=await page.evaluate(()=>window.qaLocal154.status());report.blend=await page.evaluate(()=>window.qaLocal154.blend());report.fields=await page.evaluate(()=>window.qaLocal154.fieldRows());report.receivers=await page.evaluate(()=>window.qaLocal154.receivers());report.edges=await page.evaluate(p=>window.qaLocalEdges155(p),report.fields);await write();
 for(const [name,args] of [['day',[12,false,false,0]],['lamp',[0,true,false,0]],['tv',[0,false,true,0]],['clock',[0,false,false,100]],['off',[0,false,false,0]]]){
  const mode=await page.evaluate(a=>window.qaLocal154.settle(...a),args);await page.waitForTimeout(300);
  const hdr=await page.evaluate(a=>window.qaLocal154.hdr(a),report.receivers.filter((v,i)=>v.kind.startsWith('open')||i%2===0));report.modes[name]={mode,hdr};await write();
 }
 report.frames=await page.evaluate(()=>{window.qaLocal154.settle(12,true,true);return window.qaLocal154.frame();});report.solarChanged=await page.evaluate(()=>window.qaLocal154.settle(13,true,true));report.solarRestored=await page.evaluate(()=>window.qaLocal154.settle(12,true,true));await write();
 report.motion=await page.evaluate(()=>window.qaLocal154.motion(true));await write();
 // New real geometry must publish freshly sampled data, not stale local.
 await page.waitForFunction(old=>{const v=window.roomLocalIrradiance154();return v.valid&&v.geometry!==old&&v.ready>.99;},report.initial.geometry,{timeout:420000});
 report.motionSettled=await page.evaluate(()=>window.qaLocal154.status());report.motionEdges=await page.evaluate(()=>window.qaLocalEdges155(window.qaLocal154.fieldRows()));report.close=await page.evaluate(()=>window.qaLocal154.motion(false));await write();
 await page.waitForFunction(old=>{const v=window.roomLocalIrradiance154();return v.valid&&v.geometry===old&&v.ready>.99;},report.initial.geometry,{timeout:420000});
 report.closeSettled=await page.evaluate(()=>window.qaLocal154.status());report.gpu=await page.evaluate(()=>window.qaLocal154.samplers());
 const all=Object.values(report.modes).flatMap(v=>v.hdr),opened=report.motion.target===1&&Math.abs(report.motion.angle-report.motion.wanted)<.01,closed=report.close.target===0&&Math.abs(report.close.angle)<.01;
 report.numeric={maxDirectDelta:Math.max(...all.map(v=>Math.abs(v.before.direct-v.after.direct))),maxOpenIndirectDelta:Math.max(...all.filter(v=>v.kind.startsWith('open')).map(v=>Math.abs(v.before.indirect-v.after.indirect))),changedLocal:all.filter(v=>v.kind==='local'&&Math.abs(v.before.indirect-v.after.indirect)>1e-5).length,finite:all.every(v=>v.before.directFinite===36&&v.after.directFinite===36&&v.before.indirectFinite===36&&v.after.indirectFinite===36&&v.before.directAlpha>.9&&v.after.directAlpha>.9&&v.before.indirectAlpha>.9&&v.after.indirectAlpha>.9)};
 report.ok=!report.errors.length&&report.fields.length>0&&report.fields.length<=192&&report.initial.valid&&report.edges?.ok&&report.blend.join(',')==='0,0.5,1'&&opened&&closed&&!report.motion.after.valid&&report.motion.after.ready===0&&!report.close.after.valid&&report.close.after.ready===0&&report.motionSettled.valid&&report.motionEdges?.ok&&report.closeSettled.valid&&report.solarChanged.solarReady===0&&report.solarRestored.solarReady>.9&&Object.values(report.modes).every(v=>v.mode.valid&&v.mode.geometry===report.initial.geometry&&v.mode.day===report.initial.day&&v.mode.art===report.initial.art)&&report.numeric.finite&&report.numeric.maxDirectDelta<.0002&&report.numeric.maxOpenIndirectDelta<.0002&&report.numeric.changedLocal>0&&report.gpu.maxSamplers<=16&&!report.gpu.failed&&!report.gpu.gpu.shaderErrors&&!report.gpu.gpu.contextLost;
}catch(e){report.ok=false;report.failure=String(e.message).slice(0,1000);}
await browser.close();await new Promise(r=>server.close(r));await write();console.log(JSON.stringify({ok:report.ok,failure:report.failure,errors:report.errors,numeric:report.numeric,fields:report.fields?.length}));if(!report.ok)process.exitCode=1;
