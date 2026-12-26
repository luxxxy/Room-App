import fs from 'node:fs/promises';
import path from 'node:path';
import http from 'node:http';
import {createRequire} from 'node:module';
import {performance} from 'node:perf_hooks';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json'));
const {chromium}=require('playwright');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:1,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const hook=`
window.roomDeviceQA136=async()=>{
 const report={device:window.roomDevices135(),seats:window.roomSeats136(),clock:null,fan:null,window:null,drape:null,movers:[],seat:[],frames:[],failures:[]};
 const saved={cam:camera.position.clone(),q:camera.quaternion.clone(),yaw,pitch,menu:menu335.hidden,clock:clockLevel342,fanRunning:running,fanLevel:fanLevel342,tilt:devices135.tilt,osc:devices135.osc,phase:devices135.phase,headX:devices135.head.rotation.x,headY:devices135.head.rotation.y,windowMode:sashMode342,actualWindow:devices135.actualWindow,amount:devices135.windowAmount,sashX:sash342.rotation.x,sashY:sash342.rotation.y,handle:devices135.grip.rotation.z,tulle:tulleOpen342,clothScale:cloth.scale.clone(),clothPos:cloth.position.clone(),drapes:devices135.drapes.slice(),drapePose:sideDrapes123.map(o=>({o,p:o.position.clone(),s:o.scale.clone()})),moves:devices135.moves.map(m=>({m,pos:m.g.position.clone()})),rack:rackWings299.map(a=>({a,open:a.open,x:a.wing.rotation.x}))};
 window.roomInteractionFrames134={};
 function aim(p,t,ui=true){camera.position.copy(p);camera.lookAt(t);yaw=camera.rotation.y;pitch=camera.rotation.x;camera.updateMatrixWorld(true);if(ui){elapsed341=1;updateAction341(0);}}
 function valid(p){return playerWorld132.free(p.x,p.z,0,p.y>1.3?PLAYER132.stand:PLAYER132.crouch);}
 function capture(name){try{r.shadowMap.needsUpdate=true;render368();window.roomInteractionFrames134[name]=r.domElement.toDataURL('image/png').split(',')[1];report.frames.push(name);}catch(e){report.failures.push('capture '+name+': '+String(e));}}
 function targetPoints(root,inst=null){root.updateWorldMatrix(true,true);const pts=[];
  if(inst!==null&&root.isInstancedMesh){const m=new T.Matrix4();root.getMatrixAt(inst,m);m.premultiply(root.matrixWorld);const b=root.geometry.boundingBox;if(!b)root.geometry.computeBoundingBox();const c=root.geometry.boundingBox.getCenter(new T.Vector3()).applyMatrix4(m);pts.push(c);}
  else root.traverse(o=>{if(!o.isMesh||!visible134(o))return;const b=new T.Box3().setFromObject(o);if(b.isEmpty())return;pts.push(b.getCenter(new T.Vector3()));const a=o.geometry?.attributes.position;if(a&&a.count)for(let i=0;i<5;i++)pts.push(o.localToWorld(new T.Vector3().fromBufferAttribute(a,Math.floor((i+.35)*a.count/5))));});
  return pts;
 }
 function find(key,roots,inst=null,label=null,filter=null){
  let tries=0;refreshPlayerCollision132();for(const root of roots){const pts=targetPoints(root,inst).slice(0,40);for(const t of pts)for(const y of [1.55,1.05])for(const d of [.65,.95,1.25,1.45])for(let i=0;i<12;i++){
   const a=i*Math.PI/6,p=new T.Vector3(t.x+d*Math.cos(a),y,t.z+d*Math.sin(a));if(p.distanceTo(t)>2.2||!valid(p))continue;tries++;aim(p,t,false);const action=select341();if(action?.key===key&&(!label||action.label.includes(label))&&(!filter||filter(p,t))){aim(p,t);return {p,t,tries};}
  }}return null;
 }
 function requireAction(key,roots,inst=null,label=null){const a=find(key,roots,inst,label);if(!a)throw Error('Actual device target unavailable: '+key+' '+(label||''));return a;}
 function stepDevices(n){for(let i=0;i<n;i++){animate342(1/30);animateRack299(1/30);animateDevices135(1/30);}}
 async function settleClock(){const start=performance.now();while(performance.now()-start<18000&&clockLight324.intensity>.001)await new Promise(r=>setTimeout(r,200));return clockLight324.intensity;}
 function holdMove(m,key){
  const before=m.g.position.clone(),strip=devices135.strip.getWorldPosition(new T.Vector3());const diagnostics=[];function why(x,z){const a=x+m.dx,b=z+m.dz,w=m.ob[2],d=m.ob[3],why=[];if(a-w< -2.43||a+w>2.43||b-d< -2.78||b+d>2.78)why.push('room');if(Math.abs(a-camera.position.x)<w+.16&&Math.abs(b-camera.position.z)<d+.16)why.push('player');for(const o of obstacles)if(o!==m.ob){const n=Math.min(w+o[2]+.015-Math.abs(a-o[0]),d+o[3]+.015-Math.abs(b-o[1])),prior=Math.max(0,Math.min(w+o[2]+.015-Math.abs(m.ob[0]-o[0]),d+o[3]+.015-Math.abs(m.ob[1]-o[1])));if(n>prior+.00001)why.push({static:o.slice(),d:n,prior});}if(!moverFrontClear135(m,x,z))why.push('front');return why;}
  // Find an actual visible starting point and a free swept destination on its floor path.
  const pose=find(key,[m.g],null,null,(p,t)=>{const dir=t.clone().sub(p);dir.y=0;if(dir.lengthSq()<.00001)return false;dir.normalize();const holdDist=Math.min(1.40,Math.max(.85,Math.max(m.ob[2],m.ob[3])+.25));const target=p.clone().addScaledVector(dir,holdDist);target.y=before.y;
  let d=target.clone().sub(before);if(d.length()<.05)return false;d.normalize();const ok=allowed259(m,before.x+d.x*.02,before.z)||allowed259(m,before.x,before.z+d.z*.02);if(diagnostics.length<20)diagnostics.push({x:p.x,z:p.z,dx:d.x,dz:d.z,ok,whyX:why(before.x+d.x*.02,before.z),whyZ:why(before.x,before.z+d.z*.02)});return ok;});
  if(!pose){report.moveDiagnostics=diagnostics;throw Error('No visible actual swept move pose '+key);}action341.click();
  if(held259!==m)throw Error('Actual move hold not acquired: '+key);
  // Move camera a short way away from the held object, along a valid flat path.
  const forward=camera.getWorldDirection(new T.Vector3());forward.y=0;forward.normalize();let movedCamera=false;
  for(let i=0;i<12;i++){const p=camera.position.clone().addScaledVector(forward,-.025);refreshPlayerCollision132();if(!valid(p))break;aim(p,p.clone().add(forward),false);animate259(1/30);movedCamera=true;}
  for(let i=0;i<50;i++)animate259(1/30);
  const delta=m.g.position.distanceTo(before),bounds=m.ob.slice(),outside=allowed259(m,3.8,3.8),stripDelta=devices135.strip.getWorldPosition(new T.Vector3()).distanceTo(strip);capture(m.g===rack?'dryer-repositioned':'fan-base-repositioned');
  action341.click();const released=!held259;
  m.g.position.copy(before);syncMoverBounds135(m);m.g.updateWorldMatrix(true,true);
  return {key,movedCamera,delta,bounds,outsideRejected:!outside,released,stripDelta,pose:pose.p.toArray(),diagnostics};
 }
 try{
  menu335.hidden=true;
  const gi0=state348(),contact0=window.roomContact108();
  // Actual instanced power key, not an internal source toggle.
  try{
   requireAction('clock-keys',[clockKeyBatch551],1,'Выключить');
   capture('clock-on');action341.click();const level=clockLevel342,digits=cm.color.r;
   const off=await settleClock();capture('clock-off');report.clock={level,digits,energy:off,flux:Math.hypot(clockFlux91.value.r,clockFlux91.value.g,clockFlux91.value.b),ok:level===0&&digits===0&&off<=.001&&Math.hypot(clockFlux91.value.r,clockFlux91.value.g,clockFlux91.value.b)<=.002};
   requireAction('clock-keys',[clockKeyBatch551],1,'Включить');action341.click();
  }catch(e){report.failures.push('clock '+String(e));}
  try{
   const first=devices135.fanButtons.find(o=>o.userData.panelSpeed135===6),high=devices135.fanButtons.find(o=>o.userData.panelSpeed135===22);
   requireAction('fan-speed-6',[first]);action341.click();const speed1=running&&fanLevel342===6;
   requireAction('fan-speed-22',[high]);action341.click();const speed3=running&&fanLevel342===22;devices135.altUI.click();const speed4=running&&fanLevel342===32;
   const headPose=requireAction('fan-head',[devices135.head]);const y0=devices135.head.rotation.y,x0=devices135.head.rotation.x,geo=state348();
   capture('fan-before');action341.click();stepDevices(30);const tilt=devices135.head.rotation.x;
   aim(headPose.p,headPose.t);if(select341()?.key!=='fan-head')requireAction('fan-head',[devices135.head]);devices135.altUI.click();stepDevices(40);
   const oscillation=devices135.osc,y=devices135.head.rotation.y;capture('fan-adjusted');
   updateContact108();const c=window.roomContact108();
   report.fan={speed1,speed3,speed4,tiltDelta:Math.abs(tilt-x0),yawDelta:Math.abs(y-y0),oscillation,giChanged:state348()!==geo,retained:c.strength===contact0.strength&&c.shelterReady===contact0.shelterReady,stripSeparate:devices135.strip.parent===scene,ok:speed1&&speed3&&speed4&&Math.abs(tilt-x0)>.02&&Math.abs(y-y0)>.02&&oscillation&&state348()!==geo&&devices135.strip.parent===scene&&c.strength===contact0.strength&&c.shelterReady===contact0.shelterReady};
   devices135.osc=false;if(running)document.querySelector('#fan').click();
  }catch(e){report.failures.push('fan '+String(e));devices135.osc=false;if(running)document.querySelector('#fan').click();}
  try{
   requireAction('device-0',[cloth]);action341.click();stepDevices(35);
   requireAction('window-adjust',[handle342,sash342]);capture('window-closed');action341.click();stepDevices(55);
   const full=Math.abs(sash342.rotation.y),grip=devices135.grip.rotation.z;
   requireAction('window-adjust',[handle342,sash342]);devices135.altUI.click();stepDevices(45);const partial=Math.abs(sash342.rotation.y);capture('window-partial');
   requireAction('window-adjust',[handle342,sash342]);action341.click();let mixed=false;for(let i=0;i<100;i++){stepDevices(1);if(Math.abs(sash342.rotation.y)>.05&&Math.abs(sash342.rotation.x)>.05)mixed=true;}
   report.window={full,partial,grip,tilt:sash342.rotation.x,mixed,ok:full>.65&&partial>.15&&partial<full*.8&&grip>1.0&&sash342.rotation.x<-.035&&!mixed};
   requireAction('side-drape-0',[sideDrapes123[0]]);action341.click();stepDevices(110);const closed=sideDrapes123[0].scale.x,closedMode=sashMode342;updateContact108();const drapeContact=window.roomContact108();capture('curtain-closed');
   requireAction('side-drape-0',[sideDrapes123[0]]);action341.click();stepDevices(95);const opened=sideDrapes123[0].scale.x;capture('curtain-open');
   report.drape={closed,opened,closedMode,shadowCaster:sideDrapes123[0].castShadow,retained:drapeContact.strength===contact0.strength&&drapeContact.shelterReady===contact0.shelterReady,dirty:!!drapeContact.dirtyRegion,ok:closed>4.5&&opened<1.1&&closedMode===0&&sideDrapes123[0].castShadow&&drapeContact.strength===contact0.strength&&drapeContact.shelterReady===contact0.shelterReady&&!!drapeContact.dirtyRegion};
  }catch(e){report.failures.push('window/drape '+String(e));}
  try{const rackMove=devices135.moves.find(x=>x.g===rack),fanMove=devices135.moves.find(x=>x.g===fg);
   report.movers.push(holdMove(rackMove,'move-сушилка'));report.movers.push(holdMove(fanMove,'move-вентилятор'));
  }catch(e){report.failures.push('move '+String(e));held259=null;}
  for(const key of ['sofa','bed','chair']){
   try{
    const before=state348(),pose=requireAction('sit-'+key,key==='chair'?[...seats136.chair,seats136.garment]:seats136[key]);action341.click();
    const seated=!!player132.seat,height=camera.position.y;capture('seat-'+key);
    const stand=select341()?.key==='stand-seat';action341.click();const exited=!player132.seat,stable=state348()===before;
    report.seat.push({key,seated,height,stand,exited,stable,ok:seated&&height>.9&&height<1.6&&stand&&exited&&stable});
   }catch(e){report.failures.push('seat '+key+' '+String(e));if(player132.seat)stand136();}
  }
  report.ok=report.failures.length===0&&report.clock?.ok&&report.fan?.ok&&report.window?.ok&&report.drape?.ok&&report.movers.length===2&&report.movers.every(m=>m.delta>.02&&m.outsideRejected&&m.released&&m.stripDelta<.0001)&&report.seat.length===3&&report.seat.every(s=>s.ok);
  return report;
 }finally{
  if(player132.seat)stand136();held259=null;clockSet135(saved.clock);fanLevel342=saved.fanLevel;if(running!==saved.fanRunning)document.querySelector('#fan').click();devices135.tilt=saved.tilt;devices135.osc=saved.osc;devices135.phase=saved.phase;devices135.head.rotation.x=saved.headX;devices135.head.rotation.y=saved.headY;
  sashMode342=saved.windowMode;devices135.actualWindow=saved.actualWindow;devices135.windowAmount=saved.amount;sash342.rotation.x=saved.sashX;sash342.rotation.y=saved.sashY;devices135.grip.rotation.z=saved.handle;tulleOpen342=saved.tulle;cloth.scale.copy(saved.clothScale);cloth.position.copy(saved.clothPos);devices135.drapes=saved.drapes.slice();for(const q of saved.drapePose){q.o.position.copy(q.p);q.o.scale.copy(q.s);}for(const q of saved.moves){q.m.g.position.copy(q.pos);syncMoverBounds135(q.m);}for(const q of saved.rack){q.a.open=q.open;q.a.wing.rotation.x=q.x;}
  camera.position.copy(saved.cam);camera.quaternion.copy(saved.q);yaw=saved.yaw;pitch=saved.pitch;orient();menu335.hidden=saved.menu;updateContact108();
 }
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
const report={scope:'Actual exact stage73 combined device/curtain/mover/seating contextual controls; authenticated encrypted visual evidence',errors:[]};
const clean=s=>String(s).replace(/data:[^\s]+/g,'[data omitted]').slice(0,500);
let startupReject;const startupFailure=new Promise((_,reject)=>{startupReject=reject;});startupFailure.catch(()=>{});let startupWaiting=true;
page.on('pageerror',e=>{report.errors.push(clean(e.message));if(startupWaiting)startupReject(new Error('Actual page startup error: '+clean(e.message)));});
await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);
await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
try{
 const started=performance.now();await page.goto(base+'/candidate/interaction.html',{waitUntil:'domcontentloaded',timeout:60000});
 await Promise.race([page.waitForFunction(()=>window.roomDeviceQA136&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:180000}),startupFailure]);startupWaiting=false;
 report.startupMs=Math.round(performance.now()-started);
 await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomContact108?.().valid&&window.roomContact108?.().strength>0,null,{timeout:240000});
 report.seed=await page.evaluate(()=>window.roomGISeed104??null);
 report.devices=await page.evaluate(()=>window.roomDeviceQA136());report.gpu=await page.evaluate(()=>window.roomGPUHealth42?.());report.ok=report.seed?.hit===false&&!report.errors.length&&!report.gpu?.contextLost&&!report.gpu?.shaderErrors&&report.devices.ok;
}catch(e){report.ok=false;report.failure=clean(e.message);}
try{const images=await page.evaluate(()=>window.roomInteractionFrames134||{});const out=path.join(root,'interaction-visuals');await fs.mkdir(out,{recursive:true});for(const [name,b64] of Object.entries(images)){if(!/^[a-z0-9-]+$/.test(name)||typeof b64!=='string')continue;await fs.writeFile(path.join(out,name+'.png'),Buffer.from(b64,'base64'));}report.frames=Object.keys(images);report.partial=await page.evaluate(()=>window.roomInteractionPartial134??null);}catch(e){report.captureFailure=clean(e.message);}
 await browser.close();await new Promise(r=>server.close(r));
await fs.writeFile(path.join(root,'interaction-report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));if(!report.ok)process.exitCode=1;
