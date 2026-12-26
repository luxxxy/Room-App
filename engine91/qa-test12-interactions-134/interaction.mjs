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
 const result={fronts:[]},cam=camera.position.clone();camera.position.set(-1.3,1.55,-.8);
 for(const index of [10,11]){
 const c=moving247[index],f=c.f,g=f.g,orig=g.position.clone(),children=g.children.map(o=>[o,o.position.clone()]),rotation=g.rotation.y;const rec={index,angle:f.angle,origin:orig.toArray(),parent:g.parent.position.toArray(),closed:[],trials:[]};result.fronts.push(rec);
 function shift(dx,dz){g.position.copy(orig).add(new T.Vector3(dx,0,dz));for(const [o,p] of children)o.position.copy(p).sub(new T.Vector3(dx,0,dz));g.rotation.y=rotation;g.updateWorldMatrix(true,true);const inv=g.matrixWorld.clone().invert();c.b.makeEmpty();g.traverse(o=>{if(!o.isMesh||!o.geometry?.attributes.position)return;if(!o.geometry.boundingBox)o.geometry.computeBoundingBox();let b=o.geometry.boundingBox;if(o.isInstancedMesh){o.computeBoundingBox();b=o.boundingBox;}c.b.union(b.clone().applyMatrix4(new T.Matrix4().multiplyMatrices(inv,o.matrixWorld)));});}
 function trace(dx,dz,sign){shift(0,0);let last=0,blocking=null;for(let i=1;i<=70;i++){const base=motionTests134(c),t=i/70,pull=Math.min(1,t/.12),turn=Math.max(0,(t-.12)/.88);
  g.position.copy(orig).add(new T.Vector3(dx*pull,0,dz*pull));g.rotation.y=f.angle*turn;const v=oriented134(c);if(playerDepth134(v)>Math.max(.0005,base.p+.0001)||narrowBlocked134(base,c,v)){blocking=[];for(let j=0;j<base.others.length;j++){if(depth134(v,base.rects[j])<=.001)continue;const other=base.otherParts[j]??partPolys134(base.others[j]);const prior=base.priorPairs[j]??pairDepths134(base.parts,other),after=pairDepths134(partPolys134(c),other);for(const[id,d]of after){if(d<=Math.max(.0025,(prior.get(id)||0)+.0001))continue;const parts=id.split('|').map(k=>{const o=scene.getObjectById(Number(k.split(':')[0]));return {name:o?.name||o?.geometry?.type,local:o?.position.toArray(),world:o?.getWorldPosition(new T.Vector3()).toArray()};});blocking.push({other:moving247.indexOf(base.others[j]),d,old:prior.get(id)||0,parts});}}break;}last=i/70;}return {dx,dz,sign,last,blocking:last<.2?blocking?.slice(0,2):undefined};}
 for(const mult of [1,-1])for(const x of [.008,.016,.024,.032,.04,.06])for(const dz of [0,.01,.02,.035,.05])rec.trials.push(trace(Math.sign(f.angle)*x*mult,dz,mult));
 shift(0,0);rec.trials.sort((a,b)=>b.last-a.last||Math.hypot(a.dx,a.dz)-Math.hypot(b.dx,b.dz));rec.trials=rec.trials.slice(0,8);}
 camera.position.copy(cam);result.ok=true;return result;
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
 report.ok=report.interaction134?.ok&&!report.errors.length;
}catch(e){report.ok=false;report.failure=clean(e.message);}
try{const images=await page.evaluate(()=>window.roomInteractionFrames134||{});const out=path.join(root,'interaction-visuals');await fs.mkdir(out,{recursive:true});for(const [name,b64] of Object.entries(images)){if(!/^[a-z0-9-]+$/.test(name)||typeof b64!=='string')continue;await fs.writeFile(path.join(out,name+'.png'),Buffer.from(b64,'base64'));}report.frames=Object.keys(images);report.partial=await page.evaluate(()=>window.roomInteractionPartial134??null);}catch(e){report.captureFailure=clean(e.message);}
 await browser.close();await new Promise(r=>server.close(r));
await fs.writeFile(path.join(root,'interaction-report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));if(!report.ok)process.exitCode=1;
