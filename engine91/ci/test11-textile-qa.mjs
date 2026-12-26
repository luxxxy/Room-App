/** Real engine material A/B: same stage59 layout and fixed QA lighting.
 * Screenshots must be encrypted immediately by the workflow; only JSON metrics
 * and authenticated encrypted archive may leave the runner. No image bytes logged. */
import fs from 'node:fs/promises';import path from 'node:path';import http from 'node:http';import crypto from 'node:crypto';import {createRequire} from 'node:module';
const qa=path.resolve('.room91qa'),require=createRequire(path.join(qa,'package.json')),{chromium}=require('playwright');
const beforeFile=path.join(qa,'textile-before.html'),afterFile=path.join(qa,'textile-after.html');
const originals={before:await fs.readFile(beforeFile,'utf8'),after:await fs.readFile(afterFile,'utf8')},digest=s=>crypto.createHash('sha256').update(s).digest('hex');
if(digest(originals.before)!=='66e1a4dfd93e1a8c844e21084df781a4dd85e8c9f69a0c8c679fb63b84b79958')throw Error('Incorrect baseline hash');
if(digest(originals.after)!=='f3f8e586ac8fd55309c9276fa26c2873941063b8fb0e6b5c3305d5f51fac8257')throw Error('Incorrect optimized textile candidate hash');
const seedBytes=await fs.readFile(path.join(qa,'textile-seed.json'));if(crypto.createHash('sha256').update(seedBytes).digest('hex')!=='2d6024c061621d40e3a3d154351612802d7db4101d0a3302e9209f6bbbe5baf7')throw Error('wrong baseline cache');const seed=JSON.parse(seedBytes);
const actualSettings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:1,probeSize:64,geometryDetail:1,textureDetail:1,relief:100,aniso:4,textureFilter:2,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const hook=`
window.qaFixedWeather129=true;
window.qaTextile132=(()=>{
 const W=800,H=544;
 function status(){return {hour:hour361,season:season362,auto:auto361,on,tv:tvOn292,day:day.intensity,lamp:light.intensity,sky:skyPower,exposure:r.toneMappingExposure,gi:window.roomGICacheAudit64(),contact:window.roomContact108()?.valid,probe:probeActive355.value,seed:window.roomGISeed104,detail:gfx610.relief,stage:window.roomEngineBuild?.stage};}
 function setUI(id,v){const el=document.getElementById(id);if(!el)throw Error('missing UI '+id);el.value=String(v);el.dispatchEvent(new Event('input',{bubbles:true}));}
 function mode(hour,lamp,tv=false){
  auto361=false;setUI('hour361',hour*60);setUI('moon362',0);
  if(on!==lamp)document.querySelector('#light').click();if(tvOn292!==tv)document.querySelector('#tv').click();gfx610.volume=0;
  for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power361Value(power)-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}
  scene.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;return status();
 }
 function power361Value(power){return power;}
 function frame(v){
  const target=new T.WebGLRenderTarget(W,H,{minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:true});target.texture.colorSpace=T.SRGBColorSpace;
  const saved={mode:lightView840.value,target:r.getRenderTarget(),tone:r.toneMapping,exp:r.toneMappingExposure,shadow:r.shadowMap.autoUpdate,needs:r.shadowMap.needsUpdate};
  const hidden=[],lights=[];scene.traverse(o=>{if(o.isLight&&o.shadow)lights.push([o,o.shadow.autoUpdate,o.shadow.needsUpdate]);if(o.isReflector||o===volume365||o===dust365){hidden.push([o,o.visible]);o.visible=false;}});
  const cam=new T.PerspectiveCamera(v.fov,W/H,.035,30);cam.position.fromArray(v.p);cam.lookAt(new T.Vector3(...v.q));cam.updateMatrixWorld(true);
  try{
   lightView840.value=0;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=v.exposure;
   r.setRenderTarget(target);r.shadowMap.autoUpdate=v.shadow;r.shadowMap.needsUpdate=v.shadow;
   for(const [l] of lights){l.shadow.autoUpdate=v.shadow;if(l.castShadow)l.shadow.needsUpdate=v.shadow;}
   r.clear();r.render(scene,cam);
   const a=new Uint8Array(W*H*4);r.readRenderTargetPixels(target,0,0,W,H,a);const canvas=document.createElement('canvas');canvas.width=W;canvas.height=H;
   const ctx=canvas.getContext('2d'),im=ctx.createImageData(W,H);let mean=0,bright=0,low=0;
   for(let i=0;i<a.length;i+=4){const l=.2126*a[i]+.7152*a[i+1]+.0722*a[i+2];mean+=l;bright+=Number(l>247);low+=Number(l<8);}
   for(let j=0;j<H;j++)im.data.set(a.subarray((H-1-j)*W*4,(H-j)*W*4),j*W*4);ctx.putImageData(im,0,0);
   return {png:canvas.toDataURL('image/png').split(',')[1],mean:mean/(W*H*255),bright:bright/(W*H),low:low/(W*H)};
  }finally{for(const [o,v] of hidden)o.visible=v;lightView840.value=saved.mode;r.toneMapping=saved.tone;r.toneMappingExposure=saved.exp;r.shadowMap.autoUpdate=saved.shadow;r.shadowMap.needsUpdate=true;r.setRenderTarget(saved.target);for(const [l,a,p] of lights){l.shadow.autoUpdate=a;l.shadow.needsUpdate=l.castShadow||p;}target.dispose();}
 }
 function compile(){return {programs:r.info.programs?.length||0,health:window.roomGPUHealth42?.()};}
 return {status,mode,frame,compile,inspect:()=>({materials:window.roomTextileAudit132?.()||[],gpu:window.roomGPUHealth42?.(),renderer:window.roomGPUReport549?.()})};
})();`;
const views={
 room:{p:[.70,1.55,2.01],q:[-.5,1.15,-1.5],fov:76},
 sofa:{p:[-.48,1.42,.84],q:[-1.99,.80,.25],fov:72},
 'sofa-close':{p:[-1.0,1.06,1.72],q:[-1.83,.70,1.08],fov:58},
 'sofa-macro':{p:[-1.22,.91,1.23],q:[-1.56,.63,1.20],fov:48},
 bed:{p:[.93,1.56,-.88],q:[-.56,.61,-1.67],fov:66},
 'bed-close':{p:[-.40,1.34,-1.03],q:[-1.10,.70,-1.67],fov:58},
 'window-textile':{p:[.83,1.58,-.92],q:[0,1.58,-2.98],fov:67},
 'dresser-textile':{p:[.23,1.52,1.65],q:[.23,1.26,2.50],fov:51}
};
// Early actual room and sofa/bed images, then the remaining close-ups.
let selected='before';const sources=Object.fromEntries(Object.entries(originals).map(([k,s])=>{if(s.split('start277().catch(e=>').length!==2)throw Error('bad hook');return [k,s.replace('start277().catch(e=>',hook+'\nstart277().catch(e=>').replace('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;').replace('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA: actual first draws link used programs, skip unrelated warmup */').replace('reflections350(t);render368();','reflections350(t);if(!window.qaFixedWeather129)render368();')];}));
const server=http.createServer(async(req,res)=>{try{
 const u=new URL(req.url,'http://127.0.0.1').pathname;if(u==='/room.html'){res.writeHead(200,{'Content-Type':'text/html;charset=utf-8','Cache-Control':'no-store'});res.end(sources[selected]);return;}
 if(!u.startsWith('/three/')||u.includes('..'))throw Error('not found');const f=path.join(qa,'candidate',u.slice(1));res.writeHead(200,{'Content-Type':'text/javascript','Cache-Control':'no-store'});res.end(await fs.readFile(f));
 }catch(e){res.writeHead(404);res.end('not found');}});await new Promise(r=>server.listen(0,'127.0.0.1',r));const url='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
const context=await browser.newContext({viewport:{width:720,height:480},deviceScaleFactor:1});
const page=await context.newPage();const report={scope:'Actual stage59 engine rendered at identical fixed QA settings. Software GPU, not phone FPS. No raw image data in report.',beforeSHA256:digest(originals.before),afterSHA256:digest(originals.after),settings:actualSettings,runs:{},errors:[]};
const out=path.join(qa,'visuals','textiles');await fs.mkdir(out,{recursive:true});
await page.addInitScript(({settings,seed})=>{
 window.roomGITestSeed104=seed;localStorage.setItem('room.graphics610',JSON.stringify(settings));
 // Actual linked-program sampler count, conservative upper bound = all active
 // sampler uniforms (fragment and vertex total). Ignore no programs.
 const proto=WebGL2RenderingContext.prototype,old=proto.linkProgram;
 const rows=[],samplers=new Set();
 const names=['SAMPLER_2D','SAMPLER_3D','SAMPLER_CUBE','SAMPLER_2D_SHADOW','SAMPLER_2D_ARRAY','SAMPLER_2D_ARRAY_SHADOW','SAMPLER_CUBE_SHADOW','INT_SAMPLER_2D','INT_SAMPLER_3D','INT_SAMPLER_CUBE','INT_SAMPLER_2D_ARRAY','UNSIGNED_INT_SAMPLER_2D','UNSIGNED_INT_SAMPLER_3D','UNSIGNED_INT_SAMPLER_CUBE','UNSIGNED_INT_SAMPLER_2D_ARRAY'];
 proto.linkProgram=function(pr){
  old.call(this,pr);
  const ok=this.getProgramParameter(pr,this.LINK_STATUS);let count=0,active=0;
  for(const n of names)if(this[n]!==undefined)samplers.add(this[n]);
  if(ok){active=this.getProgramParameter(pr,this.ACTIVE_UNIFORMS);for(let i=0;i<active;i++){const v=this.getActiveUniform(pr,i);if(v&&samplers.has(v.type))count+=v.size;}}
  rows.push({ok:!!ok,count,active});
 };
 window.actualSamplerQA132=()=>({programs:rows.length,failed:rows.filter(x=>!x.ok).length,maxActive:Math.max(0,...rows.map(x=>x.count)),over16:rows.filter(x=>x.count>16).length,counts:rows.reduce((a,x)=>(a[x.count]=(a[x.count]||0)+1,a),{})});
},{settings:actualSettings,seed});
const sanitize=s=>String(s).replace(/data:[^\s]+/g,'[data omitted]').slice(0,600);
page.on('pageerror',e=>report.errors.push({run:selected,error:sanitize(e.message)}));page.on('console',m=>{if(m.type()==='error')report.errors.push({run:selected,error:sanitize(m.text())});});
await page.route('**/*',r=>r.request().url().startsWith(url)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
let exposure=1;
try{
 for(const run of ['before','after']){
  selected=run;const start=performance.now();await page.goto(url+'/room.html',{waitUntil:'domcontentloaded',timeout:60000});
  await page.waitForFunction(()=>window.qaTextile132&&window.roomGICacheAudit64?.().dayValid&&window.roomGICacheAudit64?.().artificialValid&&!window.roomGICacheAudit64?.().busy&&window.roomContact108?.().valid,null,{timeout:420000,polling:1000});
  const data={elapsedMs:Math.round(performance.now()-start),initial:await page.evaluate(()=>window.qaTextile132.status()),views:{},modes:[]};report.runs[run]=data;
  for(const [mode,hour,lamp,names] of [['day',12,false,['room','sofa','bed','sofa-close','bed-close','window-textile','dresser-textile','sofa-macro']],['lamp',0,true,['room','sofa','bed-close']],['mixed',12,true,['room']]]){
   const state=await page.evaluate(([h,l,t])=>window.qaTextile132.mode(h,l,t),[hour,lamp,mode==='mixed']);data.modes.push({mode,state}); console.log('MODE',run,mode,JSON.stringify({seed:state.seed,day:state.day,lamp:state.lamp}));
   if(run==='before'&&mode==='day')exposure=state.exposure;
   for(let i=0;i<names.length;i++){
    const name=names[i],frame=await page.evaluate(v=>window.qaTextile132.frame(v),{...views[name],shadow:i===0,exposure});
    await fs.writeFile(path.join(out,run+'-'+mode+'-'+name+'.png'),Buffer.from(frame.png,'base64'));delete frame.png;data.views[mode+'-'+name]=frame; console.log('FRAME',run,mode,name,frame.mean);
   }
   data.modes.at(-1).compiled=await page.evaluate(()=>window.qaTextile132.compile());
  }
  data.inspect=await page.evaluate(()=>window.qaTextile132.inspect());data.samplers=await page.evaluate(()=>window.actualSamplerQA132());
  console.log(run, 'cacheMs', data.elapsedMs,'views',Object.keys(data.views).length,'materials',data.inspect.materials.length,'max active samplers',data.samplers.maxActive,'fail',data.samplers.failed);
  await fs.writeFile(path.join(qa,'test11-textile-report.json'),JSON.stringify(report,null,2));
 }
 const m=report.runs.after.inspect.materials,groups=new Set(m.map(x=>x.kind));
 report.ok=report.errors.length===0&&[report.runs.before,report.runs.after].every(x=>x.samplers.programs>0&&!x.samplers.failed&&!x.samplers.over16&&x.samplers.maxActive<=16&&x.inspect.gpu?.shaderErrors===0&&Object.values(x.views).every(v=>v.mean>.015&&v.mean<.95&&v.bright<.6))&&groups.size>=6&&m.every(x=>x.metalness===0&&x.currentSlots.length===x.textureSlots.length&&x.currentSlots.every(k=>x.textureSlots.includes(k)));
 console.log('textile QA',report.ok,'material groups',groups.size,'errors',report.errors.length);
}catch(e){report.ok=false;report.failure=sanitize(e.message);console.error(report.failure);}
finally{await fs.writeFile(path.join(qa,'test11-textile-report.json'),JSON.stringify(report,null,2));await browser.close();await new Promise(r=>server.close(r));}
if(!report.ok)process.exitCode=1;
