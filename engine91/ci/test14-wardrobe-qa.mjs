import fs from 'node:fs/promises';
import path from 'node:path';
import http from 'node:http';
import {createRequire} from 'node:module';
import {performance} from 'node:perf_hooks';
import crypto from 'node:crypto';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json'));
const {chromium}=require('playwright');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:1,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const hook=`


window.roomPhysicsQA145=(()=>{
 const result={audit:[],walks:[],touch:[],drop:null,reload:null};window.roomInteractionFrames134={};menu335.hidden=true;
 function capture(name){r.shadowMap.needsUpdate=true;render368();window.roomInteractionFrames134[name]=true;}
  function aim(p,t,ui=true){camera.position.copy(p);player132.x=p.x;player132.z=p.z;player132.feetY=0;player132.height=p.y>1.3?PLAYER132.stand:PLAYER132.crouch;player132.stance=p.y>1.3?'stand':'crouch';player132.grounded=true;camera.lookAt(t);yaw=camera.rotation.y;pitch=camera.rotation.x;camera.updateMatrixWorld(true);if(ui){elapsed341=1;updateAction341(0);}}
 function valid(p){return playerWorld132.free(p.x,p.z,0,p.y>1.3?PLAYER132.stand:PLAYER132.crouch);}
 function tryAim(target,key,preferred=null){
  const starts=[];if(preferred)starts.push(preferred);
  for(const y of [1.55,.93])for(const d of [.65,.95,1.25,1.55])for(let i=0;i<12;i++){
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

 function prop(key){return interaction134.props.find(p=>p.key===key);}
 function prepare(key){refreshPlayerCollision132();let p=prop(key);const hit=p&&findProp(p);return hit?{key,selected:select341()?.key,from:hit.from.toArray(),target:hit.target.toArray()}:null;}
 function front(){refreshPlayerCollision132();const f=furniture34[10],pts=[];f.g.traverse(o=>{if(o.isMesh){const b=new T.Box3().setFromObject(o);if(!b.isEmpty())pts.push(b.getCenter(new T.Vector3()));}});for(const t of pts){const from=tryAim(t,'front-10');if(from)return {selected:select341()?.key,from:from.toArray(),target:t.toArray()};}return null;}
 function openFront(){for(let i=0;i<100;i++)animateFurniture34(1/60);return moving247[10].f.g.rotation.y;}
 function audit(){const keys=['packet-0','packet-1','packet-2','ward-amber','ward-green','ward-roll'];result.audit=keys.map(key=>{const p=prop(key),hit=prepare(key);return {key,parts:p?.parts,reachable:!!hit,home:p?.home.parent?.name};});return {count:interaction134.props.length,roots:propRoots134().length,audit:result.audit};}
 function carried(key){for(let i=0;i<70;i++)animateProps134(1/60);const p=interaction134.held;return {key:p?.key,requested:key,held:!!p&&p.key===key,lift:!!interaction134.lift,position:p?.g.getWorldPosition(new T.Vector3()).toArray(),camera:p?camera.position.toArray():null};}
 function returnHome(){for(let i=0;i<180&&interaction134.held;i++)animateProps134(1/60);return !interaction134.held;}
 function planFloor(){refreshPlayerCollision132();const p=interaction134.held;if(!p)return null;
  const starts=[camera.position.clone(),new T.Vector3(-.2,1.55,.2),new T.Vector3(.05,1.55,-.25),new T.Vector3(-.45,1.55,1.35),new T.Vector3(.25,1.55,-.65)];
  for(const from of starts){if(!valid(from)||camera.position.distanceTo(from)>.02&&!walkTo(from))continue;
    for(let i=0;i<12;i++){const a=i*Math.PI/6,t=from.clone().add(new T.Vector3(Math.cos(a),-.2,Math.sin(a)));aim(from,t,false);for(let j=0;j<50;j++)animateProps134(1/60);refreshPhysical134();const plan=dropPlan145(p);if(plan?.s.key==='floor'&&p.g.position.y-plan.pos.y>.10){aim(from,t);capture('01-'+p.key+'-held');return {key:p.key,from:p.g.position.toArray(),to:plan.pos.toArray(),support:plan.s.key,state:state348(),contact:window.roomContact108()};}}
  }return null;}
 function completeDrop(planned){const p=prop(planned.key),samples=[];for(let i=0;i<300&&drop145.body;i++){animateDrop145(1/120);if(i%8===0)samples.push({y:p.g.position.y,v:drop145.body?.v??null});if(i===18&&drop145.body){aim(camera.position.clone(),p.g.position.clone(),false);capture('01b-'+p.key+'-falling');};}updateContact108();const c=window.roomContact108(),last=drop145.last;const save=JSON.parse(localStorage.getItem(propSaveKey134)||'{}')[p.key];const world=p.g.getWorldPosition(new T.Vector3());aim(camera.position.clone(),world);capture('02-'+p.key+'-on-floor');return {last,samples,position:world.toArray(),placed:p.placedKey,saved:save?.parent==='floor',support:surfaceSupport134(p,propBox134(p,world,p.g.getWorldQuaternion(new T.Quaternion()),p.g.getWorldScale(new T.Vector3())),{key:'floor',...surfaces134.floor},world.y+p.b.min.y-.003),gi:state348()!==planned.state,retained:c.strength===planned.contact.strength&&c.shelterReady===planned.contact.shelterReady,dirty:!!c.dirtyRegion};}
 function inspect(key){const p=prop(key);return {key,placed:p?.placedKey,position:p?.g.getWorldPosition(new T.Vector3()).toArray(),saved:JSON.parse(localStorage.getItem(propSaveKey134)||'{}')[key]?.parent};}
 function manualPlace(){const p=interaction134.held;if(!p)return null;const floor=planFloor();if(floor){const pos=new T.Vector3(floor.to[0],.0185,floor.to[2]);aim(camera.position.clone(),pos);const a=select341(),dst=placementCandidate134(p);if(a?.key==='prop-place-'+p.key&&dst)return{key:a.key,support:dst.s.key,pos:dst.pos.toArray()};}
 for(const s of Object.values(surfaces134).filter(s=>s.g!==scene)){const root=s.g;root.updateWorldMatrix(true,false);const center=root.getWorldPosition(new T.Vector3()),approaches=[];for(let i=0;i<12;i++){const a=i*Math.PI/6,from=center.clone().add(new T.Vector3(.82*Math.cos(a),1.55,.82*Math.sin(a)));if(valid(from))approaches.push(from);}approaches.sort((a,b)=>a.distanceTo(camera.position)-b.distanceTo(camera.position));for(const from of approaches.slice(0,4)){if(!walkTo(from))continue;for(let j=0;j<30;j++)animateProps134(1/30);for(const z of [-.20,-.13,-.065,0,.065,.13,.20])for(const x of [-.36,-.24,-.12,0,.12,.24,.36]){const t=root.localToWorld(new T.Vector3(x,s.y,z));aim(from,t,false);const dst=placementCandidate134(p);if(dst&&routeProp134(p,dst.pos)){aim(from,t);return{key:select341()?.key,support:dst.s.key,pos:dst.pos.toArray()};}}}}return null;
 }
 function manualFinish(key){const p=prop(key);for(let i=0;i<220&&interaction134.held;i++)animateProps134(1/60);const v={placed:!interaction134.held&&!!p.placedKey,key:p.placedKey,saved:JSON.parse(localStorage.getItem(propSaveKey134)||'{}')[key]?.parent,position:p.g.getWorldPosition(new T.Vector3()).toArray()};if(v.placed){aim(camera.position.clone(),p.g.getWorldPosition(new T.Vector3()));capture('actual-'+key+'-placed');}return v;}
 
 function homeCheck(key){const p=prop(key);return {parent:p.g.parent===p.home.parent,positionError:p.g.position.distanceTo(p.home.position),qError:p.g.quaternion.angleTo(p.home.quaternion),held:interaction134.held?.key??null,feedback:interaction134.feedback};}
 function homeWorld(key){const p=prop(key);p.home.parent.updateWorldMatrix(true,false);return p.home.position.clone().applyMatrix4(p.home.parent.matrixWorld).toArray();}
 function tablePlace(){const p=interaction134.held,s=surfaces134.table;if(!p)return null;const root=s.g;root.updateWorldMatrix(true,false);const center=root.getWorldPosition(new T.Vector3()),approaches=[];for(let i=0;i<12;i++){const a=i*Math.PI/6,from=center.clone().add(new T.Vector3(.82*Math.cos(a),1.55,.82*Math.sin(a)));if(valid(from))approaches.push(from);}approaches.sort((a,b)=>a.distanceTo(camera.position)-b.distanceTo(camera.position));for(const from of approaches.slice(0,5)){if(!walkTo(from))continue;for(let j=0;j<40;j++)animateProps134(1/60);for(const z of [-.20,-.13,-.065,0,.065,.13,.20])for(const x of [-.36,-.24,-.12,0,.12,.24,.36]){const t=root.localToWorld(new T.Vector3(x,s.y,z));aim(from,t,false);const dst=placementCandidate134(p);if(dst?.s.key==='table'&&routeProp134(p,dst.pos)){const home=homeWorld(p.key);if(Math.hypot(dst.pos.x-home[0],dst.pos.z-home[2])<.025)continue;aim(from,t);return{key:select341()?.key,support:dst.s.key,pos:dst.pos.toArray()};}}}return null;}
 function proxies(){return interaction134.records.filter(a=>a.parts145).map(a=>({name:a.o.name,parts:a.parts145.length,rendered:a.o.isMesh,merged:a.o.userData.wardMerged125}));}
 function action(){const a=select341();return{key:a?.key,label:a?.label,alt:a?.alt?{key:a.alt.key,label:a.alt.label}:null,held:interaction134.held?.key,placing:!!interaction134.placement,ux:window.roomPropUX146()};}
 function status(key){const p=prop(key),h=homeCheck(key),world=p?.g.getWorldPosition(new T.Vector3()).toArray();return{...h,world,saved:JSON.parse(localStorage.getItem(propSaveKey134)||'{}')[key]??null,ux:window.roomPropUX146(),placement:interaction134.placement?{home:interaction134.placement.home,auto:interaction134.placement.auto146,pathLength:interaction134.placement.pathLength146,remaining:interaction134.placement.route.length}:null,action:action()};}
 function faceReturn(){const from=camera.position.clone();for(let i=0;i<8;i++){const a=i*Math.PI/4,t=from.clone().add(new T.Vector3(Math.cos(a),.25,Math.sin(a)));aim(from,t);const v=action();if(v.key?.startsWith('prop-return-')||v.alt?.key?.startsWith('prop-return-'))return v;}return action();}
 function walkAway(key,minimum=2.3){const home=new T.Vector3().fromArray(homeWorld(key)),starts=[new T.Vector3(-.25,1.55,1.87),new T.Vector3(.05,1.55,1.72),new T.Vector3(-.8,1.55,-1.9),new T.Vector3(.2,1.55,-1.8),new T.Vector3(1.2,1.55,-.6),new T.Vector3(-1.35,1.55,.18),new T.Vector3(.7,1.55,.3)];refreshPlayerCollision132();const validStarts=starts.filter(v=>v.distanceTo(home)>minimum&&valid(v)).sort((a,b)=>a.distanceTo(camera.position)-b.distanceTo(camera.position));for(const to of validStarts){if(!walkTo(to))continue;for(let i=0;i<90;i++)animateProps134(1/60);return {homeDistance:camera.position.distanceTo(home),handDistance:interaction134.held?.g.position.distanceTo(camera.position),propHomeDistance:interaction134.held?.g.position.distanceTo(home),position:camera.position.toArray(),action:faceReturn()};}return null;}
 function finishHome(key){for(let i=0;i<700&&interaction134.placement;i++){animateProps134(1/60);if(i===30&&interaction134.placement){const p=interaction134.held;aim(camera.position.clone(),p.g.getWorldPosition(new T.Vector3()));capture('04-'+key+'-physical-return-in-transit');}}updateContact108();return status(key);}
 let temporary=null;
 function occupyHome(key){const p=prop(key),h=homePose146(p),size=h.allow.box.getSize(new T.Vector3()).multiplyScalar(.8),c=h.allow.box.getCenter(new T.Vector3());size.x=Math.max(.02,size.x);size.y=Math.max(.02,size.y);size.z=Math.max(.02,size.z);const o=new T.Mesh(new T.BoxGeometry(size.x,size.y,size.z),new T.MeshStandardMaterial({color:0x6a2222}));o.name='QA temporary occupied home';o.position.copy(c);scene.add(o);o.updateWorldMatrix(true,false);const rec=worldRecord134({o,geo:null,gv:-1,iv:-1,local:new T.Box3(),box:new T.Box3(),world:new T.Matrix4(),dirty:true});interaction134.records.push(rec);temporary={o,rec};refreshPhysical134();return{targetClear:homeClear146(p,homePose146(p))};}
 function removeOccupant(){if(!temporary)return;const {o,rec}=temporary,i=interaction134.records.indexOf(rec);if(i>=0)interaction134.records.splice(i,1);o.removeFromParent();o.geometry.dispose();o.material.dispose();temporary=null;refreshPhysical134();}
 function closeWardrobe(){furniture34[10].target=0;for(let i=0;i<120;i++)animateFurniture34(1/60);return furniture34[10].g.rotation.y;}
 function wardFront(idx){const [x,z]=[[1.76,1.535],[1.605,2.025],[1.215,2.20]][idx];const i=furniture34.findIndex(f=>f.g.userData.wardrobeWidth105&&Math.abs(f.g.parent.position.x-x)<.0001&&Math.abs(f.g.parent.position.z-z)<.0001);if(i<0)throw Error('Missing actual wardrobe front '+idx);const f=furniture34[i];return {a:{body:f.g.parent},i,f};}
 function findWardFront(idx){refreshPlayerCollision132();const {a,i,f}=wardFront(idx),pts=[];f.g.traverse(o=>{if(o.isMesh){const b=new T.Box3().setFromObject(o);if(!b.isEmpty())pts.push(b.getCenter(new T.Vector3()));}});for(const t of pts){const from=tryAim(t,'front-'+i);if(from)return {idx,index:i,selected:select341()?.key,from:from.toArray(),target:t.toArray(),angle:f.g.rotation.y,want:f.target*f.angle,label:select341()?.label};}return null;}
 function settleWardFront(idx){const {i,f}=wardFront(idx);for(let j=0;j<140;j++)animateFurniture34(1/60);let error=Math.abs(f.g.rotation.y-f.target*f.angle);if(error>.006){for(const v of [[-.25,1.55,1.87],[.05,1.55,1.72],[.25,1.55,-.65],[-.8,1.55,-1.9]]){const p=new T.Vector3(...v);if(!valid(p)||!walkTo(p))continue;for(let j=0;j<140;j++)animateFurniture34(1/60);error=Math.abs(f.g.rotation.y-f.target*f.angle);if(error<.006)break;}}return {idx,index:i,angle:f.g.rotation.y,target:f.target,want:f.target*f.angle,error};}
 function wardrobeStats(){const a=window.roomWardrobeInterior125(),d=window.roomWardrobeDetail140(),pickups=['ward-amber','ward-green','ward-roll'].map(k=>{const p=prop(k);return {key:k,home:p.home.position.toArray(),q:p.home.quaternion.toArray(),lo:p.b.min.toArray(),hi:p.b.max.toArray(),parts:p.parts};});return {build:window.roomEngineBuild,propCount:interaction134.props.length,rootCount:propRoots134().length,audit:a,detail:d,hanging:window.roomWardrobeHanging140(),pickups};}
 function wardView(idx){
  const {a}=wardFront(idx),target=a.body.localToWorld(new T.Vector3(0,1.24,-.19)),start=a.body.localToWorld(new T.Vector3(0,1.30,1.18));const choices=[start];for(let j=0;j<12;j++){const v=j*Math.PI/6;choices.push(new T.Vector3(target.x+Math.cos(v)*1.12,1.55,target.z+Math.sin(v)*1.12));}
  const from=choices.find(v=>valid(v))||camera.position.clone();aim(from,target,false);camera.fov=52;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;render368();
  const c=document.createElement('canvas');c.width=180;c.height=108;const ctx=c.getContext('2d',{willReadFrequently:true});ctx.drawImage(r.domElement,0,0,c.width,c.height);const d=ctx.getImageData(0,0,c.width,c.height).data;let sum=0,sq=0,n=0,nonzero=0;for(let y=8;y<100;y++)for(let x=45;x<135;x++){const i=4*(x+y*c.width),v=(.2126*d[i]+.7152*d[i+1]+.0722*d[i+2])/255;sum+=v;sq+=v*v;n++;if(v>.025)nonzero++;}
  const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);let maxSamplers=0,failed=0;for(const p of r.info.programs||[]){const pr=p.program,k=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let i=0;i<k;i++){let u=gl.getActiveUniform(pr,i);if(u&&types.has(u.type))count+=u.size;}maxSamplers=Math.max(maxSamplers,count);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))failed++;}
  return {idx,mean:sum/n,variance:sq/n-(sum/n)**2,nonzero:nonzero/n,from:from.toArray(),target:target.toArray(),draws:r.info.render.calls,triangles:r.info.render.triangles,maxSamplers,failed,gpu:window.roomGPUHealth42(),gi:window.roomGICacheAudit64()};
 }

 return {prepare,front,openFront,audit,carried,returnHome,planFloor,completeDrop,inspect,capture,homeCheck,homeWorld,manualPlace,manualFinish,tablePlace,proxies,action,status,faceReturn,walkAway,finishHome,occupyHome,removeOccupant,closeWardrobe,findWardFront,settleWardFront,wardrobeStats,wardView};
})();

`;
const src=await fs.readFile(path.join(root,'wardrobe-candidate','room.html'),'utf8'),anchor='start277().catch(e=>';
if(crypto.createHash('sha256').update(src).digest('hex')!=='da27a383d402045cc9db515a14dcc15e5de5ddacea2062b3d162af6b901080fd')throw Error('wrong exact wardrobe candidate');
if(src.split(anchor).length!==2)throw Error('Missing startup anchor');
await fs.writeFile(path.join(root,'wardrobe-candidate','interaction.html'),src.replace(anchor,hook+'\n'+anchor));
const server=http.createServer(async(req,res)=>{try{
 const file=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));
 if(!file.startsWith(root+path.sep))throw Error('outside QA root');
 const ext=path.extname(file);if(!['.html','.js','.json'].includes(ext))throw Error('unsupported path');
 res.writeHead(200,{'Content-Type':ext==='.html'?'text/html; charset=utf-8':ext==='.json'?'application/json':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(await fs.readFile(file));
 }catch{res.writeHead(404);res.end('not found');}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
const page=await browser.newPage({viewport:{width:840,height:500},deviceScaleFactor:1,isMobile:true,hasTouch:true});
const report={scope:'Actual exact wardrobe refinement candidate. Three physical doors, actual touch, pickup/home and numeric-only real renderer. No image bytes saved or uploaded.',errors:[]};
const clean=s=>String(s).replace(/data:[^\s]+/g,'[data omitted]').slice(0,500);
const tapProof=[];
async function tapReal(selector,label=null){const dom=await page.evaluate(({selector,label})=>{const el=[...document.querySelectorAll(selector)].find(e=>!label||e.textContent.includes(label));if(!el)return {found:false};const b=el.getBoundingClientRect(),x=b.left+b.width/2,y=b.top+b.height/2,at=document.elementFromPoint(x,y),style=getComputedStyle(el);return{found:true,x,y,width:b.width,height:b.height,disabled:!!el.disabled,display:style.display,visibility:style.visibility,hit:at===el||el.contains(at),label:el.textContent,viewport:[innerWidth,innerHeight],selected:window.roomInteraction134?.().selected};},{selector,label});tapProof.push({selector,label,...dom});if(!dom.found||dom.disabled||!dom.width||!dom.height||!dom.hit)throw Error('Actual touch control not available: '+JSON.stringify(dom));await page.touchscreen.tap(dom.x,dom.y);}
let startupReject;const startupFailure=new Promise((_,reject)=>{startupReject=reject;});startupFailure.catch(()=>{});let startupWaiting=true;
page.on('pageerror',e=>{report.errors.push(clean(e.message));if(startupWaiting)startupReject(new Error('Actual page startup error: '+clean(e.message)));});
await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);
await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
try{
 const started=performance.now();await page.goto(base+'/wardrobe-candidate/interaction.html',{waitUntil:'domcontentloaded',timeout:60000});
 await Promise.race([page.waitForFunction(()=>window.roomPhysicsQA145&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:180000}),startupFailure]);startupWaiting=false;
 report.startupMs=Math.round(performance.now()-started);
 await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomContact108?.().valid&&window.roomContact108?.().strength>0,null,{timeout:240000});
 report.seed=await page.evaluate(()=>window.roomGISeed104??null);




 report.geometry=await page.evaluate(()=>window.roomPhysicsQA145.wardrobeStats());
 report.geometryPass=report.geometry.propCount===15&&report.geometry.rootCount===15&&report.geometry.audit.length===3&&report.geometry.detail.length===15&&report.geometry.hanging.items.length===14&&!report.geometry.hanging.overlap.length&&report.geometry.hanging.items.every(i=>i.lo[0]>=-report.geometry.hanging.w/2+.0195&&i.hi[0]<=report.geometry.hanging.w/2-.0195&&i.lo[2]>=-report.geometry.hanging.dep+.009&&i.hi[2]<=.001)&&report.geometry.detail.every(r=>!r.overlap.length&&r.items.every(i=>i.lo[0]>=-r.w/2+.0195&&i.hi[0]<=r.w/2-.0195&&i.lo[1]>=r.shelf[0]-.003&&i.hi[1]<=r.shelf[1]+.003&&i.lo[2]>=-r.dep+.009&&i.hi[2]<=.001));
 report.doors=[];report.views=[];report.pickups=[];
 const write=()=>fs.writeFile(path.join(root,'wardrobe-report.json'),JSON.stringify(report,null,2));
 async function door(idx,want){const aim=await page.evaluate(idx=>window.roomPhysicsQA145.findWardFront(idx),idx);if(!aim)throw Error('Actual door unreachable '+idx);await tapReal('#action341');const q=await page.evaluate(idx=>window.roomPhysicsQA145.settleWardFront(idx),idx);report.doors.push({aim,...q});await write();if(q.target!==want||q.error>.006)throw Error('Door did not attain physical target '+JSON.stringify(q));return q;}
 async function tapReturn(){const a=await page.evaluate(()=>window.roomPhysicsQA145.faceReturn());if(a.key?.startsWith('prop-return-'))await tapReal('#action341');else if(a.alt?.key?.startsWith('prop-return-'))await tapReal('#deviceAlt135');else throw Error('Contextual return unavailable '+JSON.stringify(a));return a;}
 async function resetTap(){const a=await page.evaluate(()=>window.roomPhysicsQA145.action());if(!a.alt?.key?.startsWith('prop-reset-'))throw Error('Explicit reset not offered '+JSON.stringify(a));await tapReal('#deviceAlt135');return a;}
 for(const idx of [0,2,1]){await door(idx,1);report.views.push(await page.evaluate(idx=>window.roomPhysicsQA145.wardView(idx),idx));await write();if(idx!==1)await door(idx,0);}
 report.reachable=await page.evaluate(()=>window.roomPhysicsQA145.audit());await write();
 for(const key of ['ward-amber','ward-green','ward-roll']){
  const pose=await page.evaluate(key=>window.roomPhysicsQA145.prepare(key),key);if(!pose)throw Error('Actual prop unreachable '+key);await tapReal('#action341');
  const carry=await page.evaluate(key=>window.roomPhysicsQA145.carried(key),key);if(!carry.held)throw Error('Actual pickup failed '+key);
  const away=await page.evaluate(key=>window.roomPhysicsQA145.walkAway(key,1.20),key);if(!away)throw Error('No safe carry pose '+key);
  const row={key,pose,carry,away};report.pickups.push(row);await write();
  if(key==='ward-amber'){
   row.occupied=await page.evaluate(key=>window.roomPhysicsQA145.occupyHome(key),key);row.occupiedAction=await tapReturn();row.occupiedResult=await page.evaluate(key=>window.roomPhysicsQA145.status(key),key);
   if(row.occupied.targetClear||row.occupiedResult.held!==key||row.occupiedResult.ux.resetOffered)throw Error('Occupied home guard failed');
   await page.evaluate(()=>window.roomPhysicsQA145.removeOccupant());
  }
  row.returnAction=await tapReturn();row.returnStart=await page.evaluate(key=>window.roomPhysicsQA145.status(key),key);
  row.returned=await page.evaluate(key=>window.roomPhysicsQA145.finishHome(key),key);
  if(!row.returned.parent){row.resetOffer=await resetTap();row.resetArmed=await page.evaluate(key=>window.roomPhysicsQA145.status(key),key);if(!row.resetArmed.ux.resetArmed||row.resetArmed.parent)throw Error('reset not confirmed');await resetTap();row.returned=await page.evaluate(key=>window.roomPhysicsQA145.status(key),key);}
  if(!row.returned.parent||row.returned.positionError>1e-6||row.returned.qError>1e-6||row.returned.saved)throw Error('Exact home failed '+key+' '+JSON.stringify(row.returned));
  await write();
 }
 await door(1,0);report.finalGeometry=await page.evaluate(()=>window.roomPhysicsQA145.wardrobeStats());
 report.gpu=await page.evaluate(()=>window.roomGPUHealth42?.());
 report.ok=report.geometryPass&&report.doors.length===6&&report.pickups.length===3&&report.views.length===3&&report.views.every(x=>x.nonzero>.1&&x.maxSamplers<=16&&!x.failed&&!x.gpu.shaderErrors&&!x.gpu.contextLost)&&!report.errors.length&&!report.gpu?.contextLost&&!report.gpu?.shaderErrors;
}catch(e){report.ok=false;report.failure=clean(e.message);}report.tapProof=tapProof;
try{report.milestones=await page.evaluate(()=>Object.keys(window.roomInteractionFrames134||{}));report.partial=await page.evaluate(()=>window.roomInteractionPartial134??null);}catch(e){report.captureFailure=clean(e.message);}
 await browser.close();await new Promise(r=>server.close(r));
await fs.writeFile(path.join(root,'wardrobe-report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify({ok:report.ok,failure:report.failure,doors:report.doors?.length,views:report.views?.length,pickups:report.pickups?.length,errors:report.errors}));if(!report.ok)process.exitCode=1;
