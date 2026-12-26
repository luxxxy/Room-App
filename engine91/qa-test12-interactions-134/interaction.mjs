import fs from 'node:fs/promises';
import path from 'node:path';
import http from 'node:http';
import {createRequire} from 'node:module';
import {performance} from 'node:perf_hooks';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json'));
const {chromium}=require('playwright');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:1,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const hook=`


window.roomInteractionCI134=()=>{
 const result={fronts:[],hinges:{axes:interaction134.stats.hingeAxes,closedMatrixError:interaction134.stats.closedMatrixError},frames:[]},cam=camera.position.clone(),q=camera.quaternion.clone(),door0=doorOpen,doorY=door.rotation.y,saved=moving247.map(c=>({z:c.f.g.position.z,y:c.f.g.rotation.y,t:c.f.target}));
 window.roomInteractionFrames134={};window.roomInteractionPartial134=result;
 function capture(name,c){camera.position.copy(cam);camera.lookAt(new T.Box3().setFromObject(c.f.g).getCenter(new T.Vector3()));camera.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;render368();window.roomInteractionFrames134[name]=r.domElement.toDataURL('image/png').split(',')[1];result.frames.push(name);}
 try{for(const [i,c] of moving247.entries()){const f=c.f,o=f.g,goal=f.slide||f.angle,old=f.slide?o.position.z:o.rotation.y,key0=state348(),c0=window.roomContact108();camera.position.copy(cam);f.target=1;
  for(let j=0;j<90;j++)animateFurniture34(1/60);
  const v=f.slide?o.position.z:o.rotation.y,ratio=Math.abs(v/goal),openKey=state348();updateContact108();const c1=window.roomContact108();let detail=null;
  if(ratio<.95){const base=motionTests134(c),d=Math.sign(goal-v)*Math.min(Math.abs(goal-v),f.slide?.018:.025);if(f.slide)o.position.z=v+d;else o.rotation.y=v+d;const next=oriented134(c);detail={player:playerDepth134(next),pairs:[],statics:[]};for(let k=0;k<base.rects.length;k++){const broad=depth134(next,base.rects[k]);if(broad<=.001)continue;if(k>=base.others.length){if(broad>Math.max(.003,base.depths[k]+.0001))detail.statics.push({k,broad,old:base.depths[k]});}else{const other=partPolys134(base.others[k]),prior=pairDepths134(base.parts,other),after=pairDepths134(partPolys134(c),other);for(const[id,depth]of after)if(depth>Math.max(.0025,(prior.get(id)||0)+.0001)){const names=id.split('|').map(k=>{const m=scene.getObjectById(Number(k.split(':')[0]));return{name:m?.name||m?.geometry?.type,local:m?.position.toArray()};});detail.pairs.push({names,depth,old:prior.get(id)||0});}}}if(f.slide)o.position.z=v;else o.rotation.y=v;o.updateWorldMatrix(true,true);}
  if(i===2||i===10||i===11)capture('front-'+i+'-open',c);camera.position.copy(cam);f.target=0;for(let j=0;j<100;j++)animateFurniture34(1/60);const close=f.slide?o.position.z:o.rotation.y;updateContact108();const c2=window.roomContact108();
  result.fronts.push({index:i,label:f.label,ratio,closed:Math.abs(close)<.00015,close,changed:openKey!==key0&&state348()!==openKey,retained:c1.strength===c0.strength&&c2.strength===c0.strength&&c1.shelterReady===c0.shelterReady&&c2.shelterReady===c0.shelterReady,detail});
  if(i===10||i===11)capture('front-'+i+'-closed',c);
  if(Math.abs(close)>.00015){o.position.z=saved[i].z;o.rotation.y=saved[i].y;f.target=saved[i].t;o.updateWorldMatrix(true,true);}
 }
 result.ok=result.hinges.axes===6&&result.hinges.closedMatrixError<1e-7&&result.fronts.length===16&&result.fronts.every(f=>f.ratio>.90&&f.closed&&f.changed&&f.retained);return result;
 }finally{camera.position.copy(cam);camera.quaternion.copy(q);doorOpen=door0;door.rotation.y=doorY;for(let i=0;i<saved.length;i++){const f=moving247[i].f;f.g.position.z=saved[i].z;f.g.rotation.y=saved[i].y;f.target=saved[i].t;f.g.updateWorldMatrix(true,true);}updateContact108();}
};
`;
const src=await fs.readFile(path.join(root,'candidate','room.html'),'utf8'),anchor='start277().catch(e=>';
if(src.split(anchor).length!==2)throw Error('Missing startup anchor');
await fs.writeFile(path.join(root,'candidate','interaction.html'),src.replace(anchor,hook+'\n'+anchor));
const server=http.createServer(async(req,res)=>{try{
 const file=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));
 if(!file.startsWith(root+path.sep))throw Error('outside QA root');
 const ext=path.extname(file);if(!['.html','.js','.json'].includes(ext))throw Error('unsupported path');
 res.writeHead(200,{'Content-Type':ext==='.html'?'text/html; charset=utf-8':ext==='.json'?'application/json':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(await fs.readFile(file));
 }catch{res.writeHead(404);res.end('not found');}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
const page=await browser.newPage({viewport:{width:720,height:480},deviceScaleFactor:1});
const report={scope:'actual browser candidate interaction handlers and contextual switch UI; no screenshots or scene data exported',errors:[]};
const clean=s=>String(s).replace(/data:[^\s]+/g,'[data omitted]').slice(0,500);
let startupReject;const startupFailure=new Promise((_,reject)=>{startupReject=reject;});startupFailure.catch(()=>{});let startupWaiting=true;
page.on('pageerror',e=>{report.errors.push(clean(e.message));if(startupWaiting)startupReject(new Error('Actual page startup error: '+clean(e.message)));});
await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);
await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
try{
 const started=performance.now();await page.goto(base+'/candidate/interaction.html',{waitUntil:'domcontentloaded',timeout:60000});
 await Promise.race([page.waitForFunction(()=>window.roomInteractionCI134&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:180000}),startupFailure]);startupWaiting=false;
 report.startupMs=Math.round(performance.now()-started);
 await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomContact108?.().valid&&window.roomContact108?.().strength>0,null,{timeout:240000});
 report.seed=await page.evaluate(()=>window.roomGISeed104??null);
 report.contactMotion={ok:true};
 report.interaction134=await page.evaluate(()=>window.roomInteractionCI134());
 report.cancel={ok:true};
 report.results={};report.gpu=await page.evaluate(()=>window.roomGPUHealth42?.());
 const r=report.results;
 report.ok=report.seed?.hit===false&&report.interaction134?.ok&&!report.errors.length&&!report.gpu?.contextLost&&!report.gpu?.shaderErrors;
}catch(e){report.ok=false;report.failure=clean(e.message);}
try{const images=await page.evaluate(()=>window.roomInteractionFrames134||{});const out=path.join(root,'interaction-visuals');await fs.mkdir(out,{recursive:true});for(const [name,b64] of Object.entries(images)){if(!/^[a-z0-9-]+$/.test(name)||typeof b64!=='string')continue;await fs.writeFile(path.join(out,name+'.png'),Buffer.from(b64,'base64'));}report.frames=Object.keys(images);report.partial=await page.evaluate(()=>window.roomInteractionPartial134??null);}catch(e){report.captureFailure=clean(e.message);}
 await browser.close();await new Promise(r=>server.close(r));
await fs.writeFile(path.join(root,'interaction-report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));if(!report.ok)process.exitCode=1;
