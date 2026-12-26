import fs from 'node:fs/promises';
import path from 'node:path';
import http from 'node:http';
import {createRequire} from 'node:module';
import {performance} from 'node:perf_hooks';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json'));
const {chromium}=require('playwright');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:1,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const hook=`
window.roomFrontQA134=()=>{
 const saved={cam:camera.position.clone(),q:camera.quaternion.clone(),yaw,pitch,doorY:door.rotation.y,doorOpen,menu:menu335.hidden},fronts=moving247.map(c=>({c,y:c.f.g.rotation.y,z:c.f.g.position.z,target:c.f.target})),report={fronts:[],selectors:[],door:{},frames:[]};
 window.roomInteractionFrames134={};
 function aim(p,t){camera.position.copy(p);camera.lookAt(t);yaw=camera.rotation.y;pitch=camera.rotation.x;camera.updateMatrixWorld(true);}
 function valid(p){return free(p.x,p.z)&&movingFree247(p.x,p.z);}
 function capture(name){r.shadowMap.needsUpdate=true;render368();window.roomInteractionFrames134[name]=r.domElement.toDataURL('image/png').split(',')[1];report.frames.push(name);}
 function find(roots,key){
  const pts=[];for(const root of roots){const b=new T.Box3().setFromObject(root);if(!b.isEmpty())pts.push(b.getCenter(new T.Vector3()));}
  for(const t of pts)for(const d of [.65,1,1.35])for(let i=0;i<12;i++){
   const a=i*Math.PI/6,p=new T.Vector3(t.x+d*Math.cos(a),1.55,t.z+d*Math.sin(a));if(p.distanceTo(t)>2.2||!valid(p))continue;aim(p,t);if(select341()?.key===key)return {p,t};
  }return null;
 }
 function blockers(c,goal){
  const f=c.f,o=f.g,old=f.slide?o.position.z:o.rotation.y,b=motionTests134(c),d=Math.sign(goal-old)*Math.min(Math.abs(goal-old),f.slide?.018:.025);
  if(f.slide)o.position.z=old+d;else o.rotation.y=old+d;const v=oriented134(c);const out={playerBefore:b.p,playerNext:playerDepth134(v),peers:[]};
  b.rects.forEach((q,i)=>{const next=depth134(v,q);if(next>Math.max(.003,b.depths[i]+.0001))out.peers.push({index:i,from:b.depths[i],to:next,x:q.x,z:q.z});});
  if(f.slide)o.position.z=old;else o.rotation.y=old;o.updateWorldMatrix(true,true);return out;
 }
 try{
  menu335.hidden=true;
  const sw=find([switch341],'switch'),tvHit=find([lcd544],'device-2'),fan=find([fg],'device-3'),doorHit=find([door],'room-door');
  report.selectors=[['switch',!!sw],['tvLCD',!!tvHit],['fan',!!fan],['door',!!doorHit]];
  for(let i=0;i<moving247.length;i++){
   const c=moving247[i],f=c.f,o=f.g,prior=fronts[i],goal=f.slide||f.angle,pose=find(f.parts,'front-'+i);
   camera.position.copy(saved.cam);camera.updateMatrixWorld(true);f.target=1;
   for(let j=0;j<90;j++)animateFurniture34(1/60);
   const v=f.slide?o.position.z:o.rotation.y,old=f.slide?prior.z:prior.y,ratio=Math.abs(v/goal);
   report.fronts.push({i,label:f.label,selected:!!pose,goal,value:v,moved:Math.abs(v-old)>.005,ratio,blockers:ratio<.95?blockers(c,goal):null});
   o.position.z=prior.z;o.rotation.y=prior.y;f.target=prior.target;o.updateWorldMatrix(true,true);
  }
  camera.position.copy(saved.cam);camera.updateMatrixWorld(true);
  if(doorHit){aim(doorHit.p,doorHit.t);capture('door-closed');}
  report.door.closedBlocks=!movingFree247(-2.53,2.40);
  doorOpen=true;for(let i=0;i<90;i++)animateFurniture34(1/60);
  report.door.openAngle=door.rotation.y;report.door.openPasses=free(-2.70,2.40)&&movingFree247(-2.70,2.40);
  if(doorHit){aim(doorHit.p,doorHit.t);capture('door-open');}
  door.rotation.y=Math.PI/2;doorOpen=true;camera.position.set(-2.53+.42*Math.cos(Math.PI/4),1.55,2.775-.42*Math.sin(Math.PI/4));camera.updateMatrixWorld(true);report.door.sweepPlayerPoseValid=valid(camera.position);
  for(let i=0;i<120;i++)animateFurniture34(1/60);report.door.stoppedAngle=door.rotation.y;report.door.sweepBlocked=door.rotation.y>.05;
  report.ok=report.selectors.every(x=>x[1])&&report.fronts.every(f=>f.moved)&&report.door.closedBlocks&&report.door.openAngle<.15&&report.door.openPasses&&report.door.sweepPlayerPoseValid&&report.door.sweepBlocked;
  return report;
 }finally{for(const p of fronts){p.c.f.g.rotation.y=p.y;p.c.f.g.position.z=p.z;p.c.f.target=p.target;}door.rotation.y=saved.doorY;doorOpen=saved.doorOpen;camera.position.copy(saved.cam);camera.quaternion.copy(saved.q);yaw=saved.yaw;pitch=saved.pitch;orient();menu335.hidden=saved.menu;}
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
const report={scope:'Actual room front/door sweeps and nearest physical selector; screenshots encrypted before export',errors:[]};
const clean=s=>String(s).replace(/data:[^\s]+/g,'[data omitted]').slice(0,500);
let startupReject;const startupFailure=new Promise((_,reject)=>{startupReject=reject;});startupFailure.catch(()=>{});let startupWaiting=true;
page.on('pageerror',e=>{report.errors.push(clean(e.message));if(startupWaiting)startupReject(new Error('Actual page startup error: '+clean(e.message)));});
await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);
await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
try{
 const started=performance.now();await page.goto(base+'/candidate/interaction.html',{waitUntil:'domcontentloaded',timeout:60000});
 await Promise.race([page.waitForFunction(()=>window.roomFrontQA134&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:180000}),startupFailure]);startupWaiting=false;
 report.startupMs=Math.round(performance.now()-started);
 report.fronts=await page.evaluate(()=>window.roomFrontQA134());report.gpu=await page.evaluate(()=>window.roomGPUHealth42?.());report.ok=!report.errors.length&&!report.gpu?.contextLost&&!report.gpu?.shaderErrors&&report.fronts.ok;
}catch(e){report.ok=false;report.failure=clean(e.message);}
try{const images=await page.evaluate(()=>window.roomInteractionFrames134||{});const out=path.join(root,'interaction-visuals');await fs.mkdir(out,{recursive:true});for(const [name,b64] of Object.entries(images)){if(!/^[a-z0-9-]+$/.test(name)||typeof b64!=='string')continue;await fs.writeFile(path.join(out,name+'.png'),Buffer.from(b64,'base64'));}report.frames=Object.keys(images);report.partial=await page.evaluate(()=>window.roomInteractionPartial134??null);}catch(e){report.captureFailure=clean(e.message);}
 await browser.close();await new Promise(r=>server.close(r));
await fs.writeFile(path.join(root,'interaction-report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));if(!report.ok)process.exitCode=1;
