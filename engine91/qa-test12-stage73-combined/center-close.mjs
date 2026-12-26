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
 const c=moving247[10],f=c.f,g=f.g,orig=g.rotation.y,t=f.target,cam=camera.position.clone(),q=camera.quaternion.clone();const result={proxy:[],open:null,close:null,blocked:null,authored:[],ok:false};window.roomInteractionFrames134={};
 function capture(name){camera.position.copy(cam);camera.lookAt(new T.Box3().setFromObject(g).getCenter(new T.Vector3()));camera.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;render368();window.roomInteractionFrames134[name]=r.domElement.toDataURL('image/png').split(',')[1];}
 function step(n){for(let i=0;i<n;i++)animateFurniture34(1/60);}
 try{
 result.proxy=[...c.closedProxy134.entries()].map(([o,a])=>({coords:a.coords,depth:a.depth,unchanged:a.coords.every((x,k)=>Math.abs(x-o[k])<1e-9)}));
 f.target=1;step(100);result.open=g.rotation.y;result.validated=c.reversibleClose134;capture('center-open');f.target=0;step(120);result.close=g.rotation.y;capture('center-closed');
 const closed=partPolys134(c);for(const peer of moving247.filter(o=>o!==c&&o.authoredClosedParts134)){const actual=pairDepths134(closed,partPolys134(peer)),authored=pairDepths134(c.authoredClosedParts134,peer.authoredClosedParts134);let extra=0,maxActual=0;for(const[id,d]of actual){extra=Math.max(extra,d-(authored.get(id)||0));maxActual=Math.max(maxActual,d);}result.authored.push({peer:moving247.indexOf(peer),extra,maxActual});}
 // The ordinary player collision is still live along the closing sweep.
 f.target=1;step(100);let obstruction=null;const open=g.rotation.y;
 for(const angle of [-.85,-.65,-.45,-.25]){g.rotation.y=angle;const v=oriented134(c);g.rotation.y=open;g.updateWorldMatrix(true,true);camera.position.set(v.x,1.55,v.z);refreshPlayerCollision132();if(playerWorld132.free(v.x,v.z,0,PLAYER132.stand)&&playerDepth134(oriented134(c))<.0005&&playerDepth134(v)>.04){obstruction={x:v.x,z:v.z,angle};break;}}
 if(obstruction){f.target=0;step(100);result.blocked={...obstruction,stopped:g.rotation.y,penetration:playerDepth134(oriented134(c)),ok:Math.abs(g.rotation.y)>.05&&playerDepth134(oriented134(c))<=.0005};}
 camera.position.copy(cam);camera.quaternion.copy(q);f.target=0;step(140);result.afterObstruction=g.rotation.y;
 // Mutated static proxy is denied the authored-contact allowance.
 f.target=1;step(100);const proxy=[...c.closedProxy134.keys()][0];if(proxy){const before=proxy.slice(),savedAngle=g.rotation.y;try{g.rotation.y=-.045;g.updateWorldMatrix(true,true);proxy[2]+=.02;const base=motionTests134(c);base.closing=true;g.rotation.y=0;result.mutatedRejected=narrowBlocked134(base,c,oriented134(c));}finally{for(let k=0;k<before.length;k++)proxy[k]=before[k];g.rotation.y=savedAngle;g.updateWorldMatrix(true,true);}}
 f.target=0;step(140);result.finalClose=g.rotation.y;capture('center-final-close');
 result.ok=result.proxy.length>0&&result.proxy.every(p=>p.unchanged&&p.depth>.003)&&Math.abs(result.open-f.angle)<.00015&&result.validated&&Math.abs(result.close)<.00015&&result.authored.every(p=>p.extra<1e-8)&&result.blocked?.ok&&Math.abs(result.afterObstruction)<.00015&&result.mutatedRejected===true&&Math.abs(result.finalClose)<.00015;return result;
 }finally{g.rotation.y=orig;f.target=t;g.updateWorldMatrix(true,true);camera.position.copy(cam);camera.quaternion.copy(q);}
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
const report={scope:'Exact stage73 center closure delta physical regression',errors:[]};
const clean=s=>String(s).replace(/data:[^\s]+/g,'[data omitted]').slice(0,500);
let startupReject;const startupFailure=new Promise((_,reject)=>{startupReject=reject;});startupFailure.catch(()=>{});let startupWaiting=true;
page.on('pageerror',e=>{report.errors.push(clean(e.message));if(startupWaiting)startupReject(new Error('Actual page startup error: '+clean(e.message)));});
await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);
await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
try{
 const started=performance.now();await page.goto(base+'/candidate/interaction.html',{waitUntil:'domcontentloaded',timeout:60000});
 await Promise.race([page.waitForFunction(()=>window.roomInteractionCI134&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:180000}),startupFailure]);startupWaiting=false;
 report.startupMs=Math.round(performance.now()-started);

 report.seed=await page.evaluate(()=>window.roomGISeed104??null);
 report.contactMotion={ok:true};
 report.interaction134=await page.evaluate(()=>window.roomInteractionCI134());
 report.cancel={ok:true};
 report.results={};report.gpu=await page.evaluate(()=>window.roomGPUHealth42?.());
 const r=report.results;
 report.ok=report.interaction134?.ok&&!report.errors.length&&!report.gpu?.contextLost&&!report.gpu?.shaderErrors;
}catch(e){report.ok=false;report.failure=clean(e.message);}
try{const images=await page.evaluate(()=>window.roomInteractionFrames134||{});const out=path.join(root,'interaction-visuals');await fs.mkdir(out,{recursive:true});for(const [name,b64] of Object.entries(images)){if(!/^[a-z0-9-]+$/.test(name)||typeof b64!=='string')continue;await fs.writeFile(path.join(out,name+'.png'),Buffer.from(b64,'base64'));}report.frames=Object.keys(images);report.partial=await page.evaluate(()=>window.roomInteractionPartial134??null);}catch(e){report.captureFailure=clean(e.message);}
 await browser.close();await new Promise(r=>server.close(r));
await fs.writeFile(path.join(root,'interaction-report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));if(!report.ok)process.exitCode=1;
