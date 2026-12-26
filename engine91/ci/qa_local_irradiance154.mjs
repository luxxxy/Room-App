import fs from 'node:fs/promises';import path from 'node:path';import http from 'node:http';import {createRequire} from 'node:module';import crypto from 'node:crypto';import {performance} from 'node:perf_hooks';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json')),{chromium}=require('playwright');
const sha='aee2cce2b08fd927b98bb5c9aafee2867e10349fb67e75d601021699201598c8',dir='candidate';
const src=await fs.readFile(path.join(root,dir,'combined-qa.html'),'utf8'),survey=await fs.readFile('engine91/ci/local_irradiance154_hook.js','utf8');
if(crypto.createHash('sha256').update(src).digest('hex')!==sha)throw Error('wrong exact combined source');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const hook=`
window.qaManualRender137=true;window.qaFixedWeather129=true;
window.qaLocalMode154=()=>{
 const el=document.querySelector('#hour361');auto361=false;if(el){el.value='720';el.dispatchEvent(new Event('input',{bubbles:true}));}
 for(let i=0;i<60;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}
 scene.updateMatrixWorld(true);
 return {hour:hour361,sourceEnergy:window.roomSourceEnergy140?.(),source:window.roomDynamicSources44?.()};
};
window.qaLocalRender154=()=>{
 r.shadowMap.needsUpdate=true;render368();
 const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);let maxSamplers=0,failed=0;for(const p of r.info.programs||[]){const pr=p.program,k=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let j=0;j<k;j++){const u=gl.getActiveUniform(pr,j);if(u&&types.has(u.type))count+=u.size;}maxSamplers=Math.max(maxSamplers,count);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))failed++;}
 return {maxSamplers,failed,gpu:window.roomGPUHealth42(),draws:r.info.render.calls,render:r.info.render.triangles};
};`;
let test=src;const marker='return transportPacket91;\n}\n',entry='start277().catch(e=>';
for(const [a,b] of [[marker,marker+survey+'\n'],[entry,hook+entry],['if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* actual first draws link used programs */'],['weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'],['reflections350(t);render368();','if(!window.qaManualRender137){reflections350(t);render368();}']]){if(test.split(a).length!==2)throw Error('QA anchor '+a);test=test.replace(a,b);}
await fs.writeFile(path.join(root,dir,'local-irradiance-qa.html'),test);
const server=http.createServer(async(req,res)=>{try{const file=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));if(!file.startsWith(root+path.sep))throw Error('outside QA root');const ext=path.extname(file);if(!['.html','.js','.json'].includes(ext))throw Error('unsupported path');res.writeHead(200,{'Content-Type':ext==='.html'?'text/html; charset=utf-8':ext==='.json'?'application/json':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(await fs.readFile(file));}catch{res.writeHead(404);res.end('not found');}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port,browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
const page=await browser.newPage({viewport:{width:480,height:270},deviceScaleFactor:1,isMobile:true,hasTouch:true}),report={sha,scope:'Exact actual combined occupancy/source energy stage78; physical local cosine receiver irradiance diagnostic only. Numeric no images.',errors:[]};
page.on('pageerror',e=>report.errors.push(String(e.message).replace(/data:[^\s]+/g,'[omitted]').slice(0,500)));
await page.addInitScript(s=>{localStorage.setItem('room.graphics610',JSON.stringify(s));window.roomOccupancyAudit151=true;},settings);
await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
try{
 const started=performance.now();await page.goto(base+'/'+dir+'/local-irradiance-qa.html',{waitUntil:'domcontentloaded',timeout:180000});
 await page.waitForFunction(()=>window.qaLocalMode154&&window.roomHardMaterials129?.().applied&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:210000});
 report.startupMs=Math.round(performance.now()-started);report.mode=await page.evaluate(()=>window.qaLocalMode154());report.frame=await page.evaluate(()=>window.qaLocalRender154());
 await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid&&window.roomContact108?.().valid&&window.roomLocalIrradiance154,null,{timeout:420000});
 report.valid=await page.evaluate(()=>({status:window.roomGI870,contact:window.roomContact108(),gpu:window.roomGPUHealth42()}));report.local=await page.evaluate(()=>window.roomLocalIrradiance154());report.finalFrame=await page.evaluate(()=>window.qaLocalRender154());
 report.ok=!report.errors.length&&report.local.receivers.length>=6&&report.local.receivers.some(v=>v.kind==='narrow')&&report.local.receivers.some(v=>v.kind==='open')&&report.local.receivers.every(v=>Object.values(v.local).every(q=>q.rgb.every(x=>Number.isFinite(x)&&x>=0)&&Number.isFinite(q.stderr)))&&report.finalFrame.maxSamplers<=16&&!report.finalFrame.failed&&!report.finalFrame.gpu.shaderErrors&&!report.finalFrame.gpu.contextLost;
}catch(e){report.ok=false;report.failure=String(e.message).slice(0,500);}
await browser.close();await new Promise(r=>server.close(r));await fs.writeFile(path.join(root,'local-irradiance154-report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify({ok:report.ok,failure:report.failure,errors:report.errors,receivers:report.local?.receivers?.length}));if(!report.ok)process.exitCode=1;
