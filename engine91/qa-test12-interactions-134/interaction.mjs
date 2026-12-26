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
 const result={props:[],fronts:[],actualTargeting:[],occlusion:false,staleTap:false,prop:null,door:null},saved={cam:camera.position.clone(),yaw,pitch,menu:menu335.hidden,doorOpen,doorY:door.rotation.y};
 const savedFronts=furniture34.map(f=>({f,z:f.g.position.z,y:f.g.rotation.y,target:f.target})),homes=interaction134.props.map(p=>({p,parent:p.g.parent,pos:p.g.position.clone(),q:p.g.quaternion.clone(),scale:p.g.scale.clone(),placed:p.placedKey}));
 const saveStorage=localStorage.getItem(propSaveKey134);window.roomInteractionFrames134={};window.roomInteractionPartial134=result;
 function capture(name){try{r.shadowMap.needsUpdate=true;render368();window.roomInteractionFrames134[name]=r.domElement.toDataURL('image/png').split(',')[1];}catch(e){result.captureError=String(e);}}
 function aim(p,t,ui=true){camera.position.copy(p);camera.lookAt(t);yaw=camera.rotation.y;pitch=camera.rotation.x;camera.updateMatrixWorld(true);if(ui){elapsed341=1;updateAction341(0);}}
 function valid(p){return free(p.x,p.z)&&movingFree247(p.x,p.z);}
 function tryAim(target,key,preferred=null){
  const starts=[];if(preferred)starts.push(preferred);
  for(const y of [1.55,1.25,1.05])for(const d of [.65,.95,1.25,1.55])for(let i=0;i<12;i++){
   const a=i*Math.PI/6;starts.push(new T.Vector3(target.x+Math.cos(a)*d,y,target.z+Math.sin(a)*d));
  }
  for(const p of starts){if(!valid(p)||p.distanceTo(target)>2.2)continue;aim(p,target,false);if(select341()?.key===key){aim(p,target);return p.clone();}}
  return null;
 }
 function findProp(p){
  const pts=[];p.g.traverse(o=>{if(o.isMesh){const b=new T.Box3().setFromObject(o);if(!b.isEmpty()){pts.push(b.getCenter(new T.Vector3()));const a=o.geometry?.attributes.position;if(a)for(let i=0;i<10;i++){const j=Math.min(a.count-1,Math.floor((i+.35)*a.count/10));pts.push(o.localToWorld(new T.Vector3().fromBufferAttribute(a,j)));}}}});
  for(const target of pts){const from=tryAim(target,'prop-'+p.key);if(from)return {from,target};}
  return null;
 }
 
 function walkClear(a,b){const n=Math.max(1,Math.ceil(a.distanceTo(b)/.035));for(let i=1;i<=n;i++){const p=a.clone().lerp(b,i/n);if(!valid(p))return false;}return true;}
 function walkPath(a,b){
  const aa=a.clone().setY(1.55),bb=b.clone().setY(1.55);if(walkClear(aa,bb))return[bb];
  const nx=31,nz=35,step=.15,originX=-2.25,originZ=-2.60,points=[],ok=new Uint8Array(nx*nz);
  for(let z=0;z<nz;z++)for(let x=0;x<nx;x++){const i=z*nx+x,p=new T.Vector3(originX+x*step,1.55,originZ+z*step);points[i]=p;ok[i]=valid(p)?1:0;}
  function snap(p){let best=-1,d=.45;for(let i=0;i<points.length;i++){if(!ok[i])continue;const q=points[i],v=p.distanceTo(q);if(v<d&&walkClear(p,q)){d=v;best=i;}}return best;}
  const start=snap(aa),end=snap(bb);if(start<0||end<0)return null;
  const prev=new Int32Array(points.length);prev.fill(-2);prev[start]=-1;const queue=[start];
  for(let qi=0;qi<queue.length;qi++){const i=queue[qi];if(i===end)break;const x=i%nx,z=Math.floor(i/nx);for(const [dx,dz] of [[1,0],[-1,0],[0,1],[0,-1]]){const xx=x+dx,zz=z+dz,j=zz*nx+xx;if(xx<0||xx>=nx||zz<0||zz>=nz||!ok[j]||prev[j]!==-2||!walkClear(points[i],points[j]))continue;prev[j]=i;queue.push(j);}}
  if(prev[end]===-2)return null;const out=[bb];for(let i=end;i>=0;i=prev[i])out.push(points[i]);return out.reverse();
 }
 function walkTo(to){
  const path=walkPath(camera.position,to);if(!path)return false;
  let frames=0,distance=0;
  for(const w of path){const from=camera.position.clone().setY(1.55),d=from.distanceTo(w);if(d<.003)continue;const dir=w.clone().sub(from).normalize(),n=Math.ceil(d/.035);distance+=d;
   for(let i=1;i<=n;i++){const p=from.clone().lerp(w,i/n);if(!valid(p))return false;aim(p,p.clone().add(dir).add(new T.Vector3(0,-.08,0)),false);animateProps134(1/30);frames++;}
  }
  result.walks??=[];result.walks.push({frames,distance,heldDistance:interaction134.held?.g.position.distanceTo(camera.position)});return true;
 }
 function explainPlacement(p){
  const q={};if(p.g.position.distanceTo(camera.position)>2.2)return 'held-reach';
  ray341.setFromCamera(center341,camera);ray341.near=.025;ray341.far=2.2;const h=nearestPhysical134(ray341,p.g),s=h&&surfaceAncestor134(h.object);
  if(!h)return 'ray-empty';if(!s)return 'not-support:'+(h.object.name||h.object.geometry.type);if(!h.face)return 'no-face';
  if(Math.abs(h.point.y-s.y)>.025)return 'wrong-height:'+s.key+':'+Math.round(h.point.y*1000);
  const n=h.face.normal.clone().applyNormalMatrix(propNormal134.getNormalMatrix(h.object.matrixWorld));if(n.y<.72)return 'not-horizontal';
  const pos=new T.Vector3(h.point.x,0,h.point.z),b0=propBox134(p,pos);pos.y=h.point.y-b0.min.y+.003;const b=propBox134(p,pos);
  if(!propClear134(p,b)){const coll=interaction134.records.find(a=>!belongs134(a.o,p.g)&&visible134(a.o)&&boxDepth134(b,a.box)>.002);return 'occupied:'+(coll?.o.name||coll?.o.geometry.type||'bounds');}
  if(!surfaceSupport134(p,b,s,h.point.y))return 'support-corners:'+s.key;
  if(!routeProp134(p,pos))return 'blocked-route:'+s.key;return 'valid';
 }

 try{
  menu335.hidden=true;
  const before=state348();result.registered=interaction134.props.length;result.hinges={axes:interaction134.stats.hingeAxes,closedMatrixError:interaction134.stats.closedMatrixError};result.physical=interaction134.records.length;result.dynamicRoots=contactObjects114().length;result.propRoots=propRoots134().length;
  result.giShape=state348().split(';').length===contactObjects114().length&&positions358().length===contactObjects114().length;
  for(const p of interaction134.props){const v=findProp(p);result.props.push({key:p.key,parts:p.parts,reachable:!!v});}
  result.cameraOnlyStable=state348()===before;
  // Actual mesh occlusion and stale touch target: place one temporary physical
  // pane in the real sightline; it is test-only and removed immediately.
  const preferred=interaction134.props.find(p=>p.key==='remote')||interaction134.props[0];
  const target=findProp(preferred)||interaction134.props.map(findProp).find(Boolean);
  if(!target)throw Error('No reachable actual prop');
  aim(target.from,target.target);
  const old=select341(),oldKey=old?.key;if(!oldKey?.startsWith('prop-'))throw Error('Aim did not select actual prop');
  action341.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,pointerType:'touch'}));
  const mid=target.from.clone().lerp(target.target,.45),pane=new T.Mesh(new T.BoxGeometry(.4,.4,.018),new T.MeshStandardMaterial({transparent:true,opacity:.08}));
  pane.position.copy(mid);pane.quaternion.copy(camera.quaternion);scene.add(pane);pane.updateWorldMatrix(true,false);
  const record=worldRecord134({o:pane,geo:null,gv:-1,iv:-1,local:new T.Box3(),box:new T.Box3(),world:new T.Matrix4(),dirty:true});
  interaction134.records.push(record);
  try{result.occlusion=select341()===null;action341.dispatchEvent(new MouseEvent('click',{bubbles:true,detail:1}));result.staleTap=!interaction134.held;}
  finally{interaction134.records.pop();pane.removeFromParent();pane.geometry.dispose();pane.material.dispose();}
  // Real contextual interaction entry point (same Action button used on mobile).
  aim(target.from,target.target);const p=interaction134.props.find(v=>'prop-'+v.key===select341()?.key),homePos=p.g.getWorldPosition(new T.Vector3());
  const c0=window.roomContact108();capture('01-before-pick');action341.click();
  if(interaction134.held!==p)throw Error('Actual prop pickup failed: '+p.key);
  for(let i=0;i<60;i++)animateProps134(1/60);
  const carried=p.g.getWorldPosition(new T.Vector3()),changed=state348()!==before;
  updateContact108();const c1=window.roomContact108();
  result.prop={key:p.key,carried:carried.distanceTo(homePos),giChanged:changed,contactRetained:c1.strength===c0.strength&&c1.shelterReady===c0.shelterReady,dirty:!!c1.dirtyRegion};capture('02-carried');
  // Locate a genuine free top surface reachable from this carrying pose.
  let found=null;result.placeReasons={};
  // Walk the actual collision-valid room path while the held scene mesh follows.
  // Search tabletop and desktop surfaces with real rays rather than teleporting
  // a held prop across the room or targeting only one crowded preset point.
  for(const s of Object.values(surfaces134).sort((a,b)=>a.g.position.distanceTo(camera.position)-b.g.position.distanceTo(camera.position))){
   if(found)break;s.g.updateWorldMatrix(true,false);
   const approaches=[];for(let i=0;i<12;i++){const a=i*Math.PI/6,from=s.g.getWorldPosition(new T.Vector3()).add(new T.Vector3(.82*Math.cos(a),1.55,.82*Math.sin(a)));if(valid(from))approaches.push(from);}
   approaches.sort((a,b)=>a.distanceTo(camera.position)-b.distanceTo(camera.position));
   for(const from of approaches.slice(0,5)){
    if(!walkTo(from)){result.placeReasons['walk-blocked']=(result.placeReasons['walk-blocked']||0)+1;continue;}
    for(let k=0;k<30;k++)animateProps134(1/30);
    for(const z of [-.20,-.13,-.065,0,.065,.13,.20])for(const x of [-.36,-.24,-.12,0,.12,.24,.36]){
     if(found)break;const t=s.g.localToWorld(new T.Vector3(x,s.y,z));aim(from,t,false);
     const dst=placementCandidate134(p);
     if(!dst||!routeProp134(p,dst.pos)){const reason=explainPlacement(p);result.placeReasons[reason]=(result.placeReasons[reason]||0)+1;continue;}
     found={from:from.clone(),t,dst};
    }
    if(found)break;
   }
  }
  if(!found)throw Error('No collision-free actual support surface found for '+p.key);
  aim(found.from,found.t);const label=select341()?.label;action341.click();
  if(!interaction134.placement)throw Error('Actual place Action did not initiate');
  for(let i=0;i<160&&interaction134.held;i++)animateProps134(1/60);
  result.prop.placed=!interaction134.held&&p.g.parent===found.dst.s.g;result.prop.placeLabel=label;result.prop.saved=!!JSON.parse(localStorage.getItem(propSaveKey134)||'{}')[p.key];capture('03-placed');
  if(result.prop.placed){const v=findProp(p);result.prop.pickAgain=!!v;if(v){aim(v.from,v.target);action341.click();for(let i=0;i<60;i++)animateProps134(1/60);result.prop.walkBack=walkTo(target.from);aim(target.from,target.target);for(let i=0;i<80;i++)animateProps134(1/60);interaction134.propUI.querySelectorAll('button')[1].click();for(let i=0;i<160&&interaction134.held;i++)animateProps134(1/60);result.prop.returned=!interaction134.held&&p.g.parent===p.home.parent&&p.g.getWorldPosition(new T.Vector3()).distanceTo(homePos)<.0001;result.prop.clearedSave=!JSON.parse(localStorage.getItem(propSaveKey134)||'{}')[p.key];result.prop.returnFeedback=interaction134.feedback??null;result.prop.returnPosition=p.g.getWorldPosition(new T.Vector3()).toArray();result.prop.homePosition=homePos.toArray();result.prop.homeContacts=p.homeContacts?.size??0;}}
  if(result.prop.returned)capture('04-returned');
  // Room door and all articulated fronts: drive actual animation while no
  // hidden giant collision proxy can bypass the real player and other fronts.
  camera.position.copy(saved.cam);camera.updateMatrixWorld(true);
  for(const [i,c] of moving247.entries()){
   const f=c.f,o=f.g,old=f.slide?o.position.z:o.rotation.y;f.target=1;
   for(let j=0;j<90;j++)animateFurniture34(1/60);
   const v=f.slide?o.position.z:o.rotation.y;const ratio=Math.abs(v/(f.slide||f.angle));let blockDetail=null;if(ratio<.95){const base=motionTests134(c),goal=f.slide||f.angle,d=Math.sign(goal-v)*Math.min(Math.abs(goal-v),f.slide?.018:.025);if(f.slide)o.position.z=v+d;else o.rotation.y=v+d;const next=oriented134(c);blockDetail={player:playerDepth134(next),pairs:[],statics:[]};for(let j=0;j<base.rects.length;j++){const broad=depth134(next,base.rects[j]);if(broad<=.001)continue;if(j>=base.others.length){if(broad>Math.max(.003,base.depths[j]+.0001))blockDetail.statics.push({j,broad,old:base.depths[j]});}else{const other=partPolys134(base.others[j]),prior=pairDepths134(base.parts,other),after=pairDepths134(partPolys134(c),other);for(const [id,d] of after)if(d>Math.max(.0025,(prior.get(id)||0)+.0001)){const names=id.split('|').map(k=>{const mesh=scene.getObjectById(Number(k.split(':')[0]));return mesh?.name||mesh?.geometry?.type||'?';});blockDetail.pairs.push({names,d,old:prior.get(id)||0});}}}if(f.slide)o.position.z=v;else o.rotation.y=v;o.updateWorldMatrix(true,true);}
   result.fronts.push({index:i,label:f.label,moved:Math.abs(v-old)>.005,ratio,blockDetail});if(i===2||i===10){aim(saved.cam,new T.Box3().setFromObject(o).getCenter(new T.Vector3()),false);capture(i===2?'05-display-center-open':'06-wardrobe-center-open');}
   const closedKey=state348(),c0=window.roomContact108();f.target=0;for(let j=0;j<90;j++)animateFurniture34(1/60);updateContact108();const c1=window.roomContact108(),closedValue=f.slide?o.position.z:o.rotation.y;result.fronts[result.fronts.length-1].closed=Math.abs(closedValue)<.005;result.fronts[result.fronts.length-1].closeValue=closedValue;result.fronts[result.fronts.length-1].giChanged=state348()!==closedKey;result.fronts[result.fronts.length-1].localContactRetained=c1.strength===c0.strength&&c1.shelterReady===c0.shelterReady;
   if(i===10||i===11){aim(saved.cam,new T.Box3().setFromObject(o).getCenter(new T.Vector3()),false);capture(i===10?'07-wardrobe-center-closed':'08-wardrobe-side-closed');}
   const savedF=savedFronts[i];o.position.z=savedF.z;o.rotation.y=savedF.y;f.target=savedF.target;o.updateWorldMatrix(true,true);
  }
  doorOpen=true;for(let i=0;i<90;i++)animateFurniture34(1/60);
  result.door={moved:Math.abs(door.rotation.y-saved.doorY)>.05,angle:door.rotation.y,opens:door.rotation.y<.15};
  result.ok=result.registered===9&&result.propRoots===9&&result.props.every(p=>p.reachable)&&result.giShape&&result.cameraOnlyStable&&result.occlusion&&result.staleTap&&result.prop.carried>.03&&result.prop.giChanged&&result.prop.contactRetained&&result.prop.dirty&&result.prop.placed&&result.prop.saved&&result.prop.pickAgain&&result.prop.walkBack&&result.prop.returned&&result.prop.clearedSave&&result.door.moved&&result.door.opens&&result.hinges.axes===6&&result.hinges.closedMatrixError<1e-7&&result.fronts.every(f=>f.moved&&f.ratio>.90&&f.closed&&f.giChanged&&f.localContactRetained);
  return result;
 }finally{
  interaction134.held=null;interaction134.placement=null;interaction134.lift=null;interaction134.propUI.hidden=true;interaction134.remoteUI.hidden=true;
  for(const h of homes){h.parent.add(h.p.g);h.p.g.position.copy(h.pos);h.p.g.quaternion.copy(h.q);h.p.g.scale.copy(h.scale);h.p.g.updateWorldMatrix(true,true);h.p.placedKey=h.placed;}
  for(const h of savedFronts){h.f.g.position.z=h.z;h.f.g.rotation.y=h.y;h.f.target=h.target;}
  if(saveStorage===null)localStorage.removeItem(propSaveKey134);else localStorage.setItem(propSaveKey134,saveStorage);
  doorOpen=saved.doorOpen;door.rotation.y=saved.doorY;camera.position.copy(saved.cam);yaw=saved.yaw;pitch=saved.pitch;orient();menu335.hidden=saved.menu;updateContact108();
 }
};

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
 await Promise.race([page.waitForFunction(()=>window.roomInteractionCI91&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:180000}),startupFailure]);startupWaiting=false;
 report.startupMs=Math.round(performance.now()-started);
 await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomContact108?.().valid&&window.roomContact108?.().strength>0,null,{timeout:240000});
 report.seed=await page.evaluate(()=>window.roomGISeed104??null);
 report.contactMotion=await page.evaluate(()=>window.roomContactMotionCI108());
 report.interaction134=await page.evaluate(()=>window.roomInteractionCI134());
 report.cancel=await page.evaluate(()=>window.roomCancelCI113());
 report.results=await page.evaluate(()=>window.roomInteractionCI91());report.gpu=await page.evaluate(()=>window.roomGPUHealth42?.());
 const r=report.results;
 report.ok=report.seed?.hit===false&&!report.errors.length&&!report.gpu?.contextLost&&!report.gpu?.shaderErrors&&['switchAction','curtain','window','rack','tv','fan','door'].every(k=>r[k]?.changed)&&['curtain','window','rack'].every(k=>r[k]?.geometryMoved)&&r.switchAction.enabled&&r.graphics.hasSettings&&report.contactMotion?.ok&&report.interaction134?.ok&&report.cancel?.ok;
}catch(e){report.ok=false;report.failure=clean(e.message);}
try{const images=await page.evaluate(()=>window.roomInteractionFrames134||{});const out=path.join(root,'interaction-visuals');await fs.mkdir(out,{recursive:true});for(const [name,b64] of Object.entries(images)){if(!/^[a-z0-9-]+$/.test(name)||typeof b64!=='string')continue;await fs.writeFile(path.join(out,name+'.png'),Buffer.from(b64,'base64'));}report.frames=Object.keys(images);report.partial=await page.evaluate(()=>window.roomInteractionPartial134??null);}catch(e){report.captureFailure=clean(e.message);}
 await browser.close();await new Promise(r=>server.close(r));
await fs.writeFile(path.join(root,'interaction-report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));if(!report.ok)process.exitCode=1;
