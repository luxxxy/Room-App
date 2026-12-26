import fs from 'node:fs/promises';
import path from 'node:path';
import http from 'node:http';
import {createRequire} from 'node:module';
import {performance} from 'node:perf_hooks';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json'));
const {chromium}=require('playwright');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:.25,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const hook=`
window.roomContactMotionCI108=()=>{
 const before=window.roomContact108(),cameraSave=camera.position.clone(),oldYaw=yaw,oldPitch=pitch,scale=cloth.scale.clone(),pos=cloth.position.clone(),oldOpen=tulleOpen342;
 const device=devices342.find(d=>d.roots.includes(cloth));
 try{
  camera.position.x+=.12;yaw+=.30;orient();updateContact108();
  const pan=window.roomContact108();
  device.get().run();animate342(.20);updateContact108();
  const moved=window.roomContact108();
  return {beforeValid:before.valid,beforeStrength:before.strength,beforeShelterReady:before.shelterReady,panValid:pan.valid,panStrength:pan.strength,panShelterReady:pan.shelterReady,panSameKey:pan.key===before.key,movedValid:moved.valid,movedStrength:moved.strength,movedShelterReady:moved.shelterReady,movedRegion:moved.dirtyRegion,ok:before.valid&&before.strength>0&&pan.valid&&pan.key===before.key&&pan.strength===before.strength&&!moved.valid&&moved.strength===before.strength&&moved.dirtyRegion?.changed>0&&before.shelterReady===1&&pan.shelterReady===1&&moved.shelterReady===1};
 }finally{camera.position.copy(cameraSave);yaw=oldYaw;pitch=oldPitch;orient();cloth.scale.copy(scale);cloth.position.copy(pos);tulleOpen342=oldOpen;updateContact108();}
};
window.roomCancelCI113=async()=>{
 if(!window.roomGI870?.daylightValid)throw Error('GI not ready for cancellation test');
 const before=window.roomGICancel113?.count||0,old=tulleOpen342,dev=devices342.find(d=>d.roots.includes(cloth));
 dev.get().run();for(let i=0;i<32;i++)animate342(.25);const changed=state348();
 const task=run348(true),started=performance.now();
 const elapsed=()=>performance.now()-started;while(busy348&&window.roomLightingProgress800?.stage!=='daylight'&&elapsed()<35000)await new Promise(r=>setTimeout(r,150));
 const observed=window.roomLightingProgress800?.stage||'unknown',wasBusy=busy348;
 if(tulleOpen342!==old)dev.get().run();for(let i=0;i<32;i++)animate342(.25);
 await task;const canceled=window.roomGICancel113;return {observed,wasBusy,changed,restored:state348()!==changed,canceled:!!canceled&&canceled.count>before,stage:canceled?.stage,elapsedMs:canceled?.elapsedMs,ok:wasBusy&&!!canceled&&canceled.count>before&&!busy348};
};
window.roomInteractionCI91=()=>{
 const result={},aim=(p,t)=>{camera.position.fromArray(p);camera.lookAt(new T.Vector3(...t));yaw=camera.rotation.y;pitch=camera.rotation.x;camera.updateMatrixWorld(true);elapsed341=1;updateAction341(0);};
 const savedCam=camera.position.clone(),savedYaw=yaw,savedPitch=pitch,savedMenu=menu335.hidden;
 const device=root=>devices342.find(d=>d.roots.includes(root));
 const check=(name,before,after,extra={})=>{result[name]={changed:before!==after,...extra};};
 try{
  menu335.hidden=true;
  const sw=switch341.getWorldPosition(new T.Vector3());aim([sw.x+.85,sw.y,sw.z],sw.toArray());const before=on,label=prompt341.textContent,enabled=!action341.disabled;
  action341.click();check('switchAction',before,on,{label,enabled});if(before!==on)action341.click();
  const tulleBefore=tulleOpen342,cs=cloth.scale.x;device(cloth).get().run();animate342(.20);check('curtain',tulleBefore,tulleOpen342,{geometryMoved:Math.abs(cloth.scale.x-cs)>.01});
  device(cloth).get().run();
  const winBefore=sashMode342,wy=sash342.rotation.y;device(sash342).get().run();animate342(.20);check('window',winBefore,sashMode342,{geometryMoved:Math.abs(sash342.rotation.y-wy)>.01||Math.abs(sash342.rotation.x)>.01});
  const wing=rackWings299[0],wingBefore=wing.open,wr=wing.wing.rotation.x;device(wing.wing).get().run();animateRack299(.2);check('rack',wingBefore,wing.open,{geometryMoved:Math.abs(wing.wing.rotation.x-wr)>.01});
  device(wing.wing).get().run();
  const tvBefore=tvOn292;device(tv).get().run();check('tv',tvBefore,tvOn292);device(tv).get().run();
  const fanBefore=running,fanLevelBefore=fanLevel342;device(fg).get().run();check('fan',fanBefore,running,{speedChanged:fanLevelBefore!==fanLevel342});
  const doorBefore=doorOpen;toggleDoor();check('door',doorBefore,doorOpen);
  const oldGfx=gfx610.scale;result.graphics={menuExists:!!graphics610,hasSettings:graphics610.querySelectorAll('select,input').length>10,scale:oldGfx};
  return result;
 }finally{camera.position.copy(savedCam);yaw=savedYaw;pitch=savedPitch;orient();menu335.hidden=savedMenu;}
};
`;
const src=await fs.readFile(path.join(root,'candidate','room.html'),'utf8'),anchor='start277().catch(e=>';
if(src.split(anchor).length!==2)throw Error('Missing startup anchor');
await fs.writeFile(path.join(root,'candidate','interaction.html'),src.replace(anchor,hook+'\n'+anchor));
const server=http.createServer(async(req,res)=>{try{
 const file=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));
 if(!file.startsWith(root+path.sep))throw Error('outside QA root');
 const ext=path.extname(file);if(!['.html','.js'].includes(ext))throw Error('unsupported path');
 res.writeHead(200,{'Content-Type':ext==='.html'?'text/html; charset=utf-8':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(await fs.readFile(file));
 }catch{res.writeHead(404);res.end('not found');}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
const page=await browser.newPage({viewport:{width:720,height:480},deviceScaleFactor:1});
const report={scope:'actual browser candidate interaction handlers and contextual switch UI; no screenshots or scene data exported',errors:[]};
const clean=s=>String(s).replace(/data:[^\s]+/g,'[data omitted]').slice(0,500);
page.on('pageerror',e=>report.errors.push(clean(e.message)));
await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);
await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
try{
 const started=performance.now();await page.goto(base+'/candidate/interaction.html',{waitUntil:'domcontentloaded',timeout:60000});
 await page.waitForFunction(()=>window.roomInteractionCI91&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:180000});
 report.startupMs=Math.round(performance.now()-started);
 await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomContact108?.().valid&&window.roomContact108?.().strength>0,null,{timeout:240000});
 report.contactMotion=await page.evaluate(()=>window.roomContactMotionCI108());
 report.cancel=await page.evaluate(()=>window.roomCancelCI113());
 report.results=await page.evaluate(()=>window.roomInteractionCI91());report.gpu=await page.evaluate(()=>window.roomGPUHealth42?.());
 const r=report.results;
 report.ok=!report.errors.length&&!report.gpu?.contextLost&&!report.gpu?.shaderErrors&&['switchAction','curtain','window','rack','tv','fan','door'].every(k=>r[k]?.changed)&&['curtain','window','rack'].every(k=>r[k]?.geometryMoved)&&r.switchAction.enabled&&r.graphics.hasSettings&&report.contactMotion?.ok&&report.cancel?.ok;
}catch(e){report.ok=false;report.failure=clean(e.message);}
await browser.close();await new Promise(r=>server.close(r));
await fs.writeFile(path.join(root,'interaction-report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));if(!report.ok)process.exitCode=1;
