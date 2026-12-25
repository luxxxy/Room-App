import fs from 'node:fs/promises';
import path from 'node:path';
import http from 'node:http';
import {createHash} from 'node:crypto';
import {createRequire} from 'node:module';
import {performance} from 'node:perf_hooks';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json'));
const {chromium}=require('playwright');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:.25,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:false,volumeDepth:false,giIdle:false};
const hook=`
window.roomCI91={
 view(pos,target){camera.position.fromArray(pos);camera.lookAt(new T.Vector3(...target));yaw=camera.rotation.y;pitch=camera.rotation.x;},
 status(){
  let mesh=0,casters=0,receivers=0,instances=0;
  const gl=r.getContext(),debugGL=gl.getExtension("WEBGL_debug_renderer_info");const renderer=debugGL?gl.getParameter(debugGL.UNMASKED_RENDERER_WEBGL):gl.getParameter(gl.RENDERER);
  scene.traverse(o=>{if(o.isMesh){mesh++;casters+=Number(o.castShadow);receivers+=Number(o.receiveShadow);if(o.isInstancedMesh)instances+=o.count;}});
  let rackMeshes=0,rackCasters=0,rackReceivers=0;
  rack.traverse(o=>{if(o.isMesh){rackMeshes++;rackCasters+=Number(o.castShadow);rackReceivers+=Number(o.receiveShadow);}});
  return {renderer,mesh,casters,receivers,instances,rackMeshes,rackCasters,rackReceivers,kernel:window.roomShadowKernel91??false,shadowDispatch:window.roomShadowDispatch91??null,perf:window.roomPerformance31??null,passes:window.roomRenderPasses894??null,gi:window.roomLightingProgress800??null,giValid:window.roomGI870??null,gpu:window.roomGPUHealth42?.()??null,geometryGI:window.roomGIGeometry91??null,fastCache:window.roomGIFast91??null,persist:window.roomGICompletePersist91??null,packet:window.roomGIPacket91??null,reflection:window.roomReflectionLOD91??null,build:window.roomEngineBuild??null};
 }
};
`;
for(const version of ['baseline','candidate']){
 const p=path.join(root,version,'room.html'),s=await fs.readFile(p,'utf8');
 const anchor='start277().catch(e=>';
 if(s.split(anchor).length!==2)throw Error('Missing unique startup anchor: '+version);
 await fs.writeFile(path.join(root,version,'qa.html'),s.replace(anchor,hook+'\n'+anchor));
}
const server=http.createServer(async(req,res)=>{
 try{
  let file=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));
  if(!file.startsWith(root+path.sep))throw Error('outside QA root');
  const ext=path.extname(file);if(!['.html','.js'].includes(ext))throw Error('unsupported path');
  const body=await fs.readFile(file);res.writeHead(200,{'Content-Type':ext==='.html'?'text/html; charset=utf-8':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(body);
 }catch(e){res.writeHead(404);res.end('not found');}
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
function clean(s){return String(s).replace(/data:[^\s]+/g,'[data omitted]').slice(0,700);}
const results=[];
const candidateStage=(await fs.readFile(path.join(root,"candidate-stage.txt"),"utf8")).trim();
for(const version of ['baseline','candidate']){
 const context=await browser.newContext({viewport:{width:720,height:480},deviceScaleFactor:1});
 const page=await context.newPage();const errors=[],warnings=[],pageErrors=[];
 page.on('pageerror',e=>{pageErrors.push(clean(e.message));errors.push(clean(e.message));});
 page.on('console',m=>{if(m.type()==='error')errors.push(clean(m.text()));if(m.type()==='warning')warnings.push(clean(m.text()));});
 await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);
 await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
 const report={version,settings,errors,warnings,pageErrors,views:[]};
 const started=performance.now();
 try{
  await page.goto(base+'/'+version+'/qa.html',{waitUntil:'domcontentloaded',timeout:60000});
  await page.waitForFunction(()=>window.roomCI91&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:180000});
  report.firstPaintMs=Math.round(performance.now()-started);report.initial=await page.evaluate(()=>window.roomCI91.status());
  for(const [name,pos,target] of [['dryer',[-.7,1.35,1.9],[.85,.9,1.2]],['cabinet',[-.25,1.5,-1.0],[2.08,1.3,-1.75]]]){
   await page.evaluate(([p,t])=>window.roomCI91.view(p,t),[pos,target]);
   await page.waitForTimeout(6000);
   const screenshot=await page.screenshot({timeout:40000});
   report.views.push({name,sha256:createHash('sha256').update(screenshot).digest('hex'),status:await page.evaluate(()=>window.roomCI91.status())});
  }
  try{
   await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid,null,{timeout:180000});
   report.bakeCompleted=true;
  }catch{report.bakeCompleted=false;}
  report.final=await page.evaluate(()=>window.roomCI91.status());
  if(version==='candidate'&&Number(candidateStage.replace('stage',''))>=5&&report.bakeCompleted){
   try{
    if(Number(candidateStage.replace('stage',''))>=8){
     if(!report.final.persist?.ok)throw Error('Complete cache persistence not confirmed: '+JSON.stringify(report.final.persist));
    }else{
     await page.waitForFunction(()=>{try{if(localStorage.getItem('room.completeGI91.v1'))return true;}catch{}return new Promise(resolve=>{const r=indexedDB.open('room-gi-88',1);r.onerror=()=>resolve(false);r.onsuccess=()=>{try{const db=r.result,tx=db.transaction('entries'),q=tx.objectStore('entries').getAllKeys();q.onerror=()=>{db.close();resolve(false);};q.onsuccess=()=>{const found=q.result.some(k=>String(k).startsWith('room.completeGI91.v1|'));db.close();resolve(found);};}catch{r.result.close();resolve(false);}};});},null,{timeout:30000});
    }
    const warm=performance.now();await page.reload({waitUntil:'domcontentloaded',timeout:60000});
    await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid,null,{timeout:180000});
    report.warm={elapsedIncludingLaunchMs:Math.round(performance.now()-warm),status:await page.evaluate(()=>window.roomCI91.status())};
   }catch(e){report.warm={failure:clean(e.message)};}
  }

  report.errText=clean(await page.locator('#err').textContent());
  report.ok=report.views.length===2&&!report.errText&&!pageErrors.length&&!(report.final.gpu?.shaderErrors>0)&&!report.final.gpu?.contextLost;
  if(version==='candidate'&&Number(candidateStage.replace('stage',''))>=5&&report.bakeCompleted)report.warmCachePass=!!report.warm?.status?.fastCache?.hit;
 }catch(e){report.ok=false;report.failure=clean(e.message);try{report.errText=clean(await page.locator('#err').textContent({timeout:2000}));}catch{}}
 // Keep only non-sensitive diagnostics. Never upload screenshots or full scene.
 console.log(JSON.stringify({version,ok:report.ok,firstPaintMs:report.firstPaintMs,bakeCompleted:report.bakeCompleted,errors:errors.slice(0,12),shaderErrors:report.final?.gpu?.shaderErrors,roomMeshes:report.initial?.mesh,rackCasters:report.initial?.rackCasters,viewPerf:report.views.map(v=>[v.name,v.status.perf?.fps])}));
 results.push(report);await context.close();
}
await browser.close();await new Promise(r=>server.close(r));
await fs.writeFile(path.join(root,'report.json'),JSON.stringify({candidateStage,scope:'Desktop Chromium software Vulkan/SwiftShader; reduced fixed QA settings, not physical Android FPS',results},null,2));
if(results.some(r=>!r.ok||!r.bakeCompleted)||(Number(candidateStage.replace("stage",""))>=5&&results.find(r=>r.version==="candidate")?.warmCachePass!==true))process.exitCode=1;
