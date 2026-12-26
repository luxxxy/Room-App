import fs from 'node:fs/promises';
import path from 'node:path';
import http from 'node:http';
import {createRequire} from 'node:module';
import {performance} from 'node:perf_hooks';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json'));
const {chromium}=require('playwright');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:1,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const hook=`


window.roomPhysicsQA145=(()=>{
 const result={audit:[],walks:[],touch:[],drop:null,reload:null};window.roomInteractionFrames134={};menu335.hidden=true;
 function capture(name){r.shadowMap.needsUpdate=true;render368();window.roomInteractionFrames134[name]=r.domElement.toDataURL('image/png').split(',')[1];}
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
    for(let i=0;i<12;i++){const a=i*Math.PI/6,t=from.clone().add(new T.Vector3(Math.cos(a),-.2,Math.sin(a)));aim(from,t,false);for(let j=0;j<50;j++)animateProps134(1/60);refreshPhysical134();const plan=dropPlan145(p);if(plan?.s.key==='floor'&&p.g.position.y-plan.pos.y>.10){aim(from,t);capture('01-authored-packet-held');return {key:p.key,from:p.g.position.toArray(),to:plan.pos.toArray(),support:plan.s.key,state:state348(),contact:window.roomContact108()};}}
  }return null;}
 function completeDrop(planned){const p=prop(planned.key),samples=[];for(let i=0;i<300&&drop145.body;i++){animateDrop145(1/120);if(i%8===0)samples.push({y:p.g.position.y,v:drop145.body?.v??null});if(i===18&&drop145.body)capture('01b-packet-falling');}updateContact108();const c=window.roomContact108(),last=drop145.last;const save=JSON.parse(localStorage.getItem(propSaveKey134)||'{}')[p.key];const world=p.g.getWorldPosition(new T.Vector3());aim(camera.position.clone(),world);capture('02-packet-on-floor');return {last,samples,position:world.toArray(),placed:p.placedKey,saved:save?.parent==='floor',support:surfaceSupport134(p,propBox134(p,world,p.g.getWorldQuaternion(new T.Quaternion()),p.g.getWorldScale(new T.Vector3())),{key:'floor',...surfaces134.floor},world.y+p.b.min.y-.003),gi:state348()!==planned.state,retained:c.strength===planned.contact.strength&&c.shelterReady===planned.contact.shelterReady,dirty:!!c.dirtyRegion};}
 function inspect(key){const p=prop(key);return {key,placed:p?.placedKey,position:p?.g.getWorldPosition(new T.Vector3()).toArray(),saved:JSON.parse(localStorage.getItem(propSaveKey134)||'{}')[key]?.parent};}
 function manualPlace(){const p=interaction134.held;if(!p)return null;const floor=planFloor();if(floor){const pos=new T.Vector3(floor.to[0],.0185,floor.to[2]);aim(camera.position.clone(),pos);const a=select341(),dst=placementCandidate134(p);if(a?.key==='prop-place-'+p.key&&dst)return{key:a.key,support:dst.s.key,pos:dst.pos.toArray()};}
 for(const s of Object.values(surfaces134).filter(s=>s.g!==scene)){const root=s.g;root.updateWorldMatrix(true,false);const center=root.getWorldPosition(new T.Vector3()),approaches=[];for(let i=0;i<12;i++){const a=i*Math.PI/6,from=center.clone().add(new T.Vector3(.82*Math.cos(a),1.55,.82*Math.sin(a)));if(valid(from))approaches.push(from);}approaches.sort((a,b)=>a.distanceTo(camera.position)-b.distanceTo(camera.position));for(const from of approaches.slice(0,4)){if(!walkTo(from))continue;for(let j=0;j<30;j++)animateProps134(1/30);for(const z of [-.20,-.13,-.065,0,.065,.13,.20])for(const x of [-.36,-.24,-.12,0,.12,.24,.36]){const t=root.localToWorld(new T.Vector3(x,s.y,z));aim(from,t,false);const dst=placementCandidate134(p);if(dst&&routeProp134(p,dst.pos)){aim(from,t);return{key:select341()?.key,support:dst.s.key,pos:dst.pos.toArray()};}}}}return null;
 }
 function manualFinish(key){const p=prop(key);for(let i=0;i<220&&interaction134.held;i++)animateProps134(1/60);const v={placed:!interaction134.held&&!!p.placedKey,key:p.placedKey,saved:JSON.parse(localStorage.getItem(propSaveKey134)||'{}')[key]?.parent,position:p.g.getWorldPosition(new T.Vector3()).toArray()};if(v.placed){aim(camera.position.clone(),p.g.getWorldPosition(new T.Vector3()));capture('actual-bottle-manually-placed');}return v;}
 return {prepare,front,openFront,audit,carried,returnHome,planFloor,completeDrop,inspect,capture,manualPlace,manualFinish,homeCheck:key=>{const p=prop(key),a=p.extraction145,h=p.home,m=new T.Matrix4().multiplyMatrices(h.parent.matrixWorld,new T.Matrix4().compose(h.position,h.quaternion,h.scale)),pos=new T.Vector3(),q=new T.Quaternion(),sc=new T.Vector3();m.decompose(pos,q,sc);const target=propBox134(p,pos,q,sc),allow={box:target,center:target.getCenter(new T.Vector3())};refreshPhysical134();const result={parent:p.g.parent===p.home.parent,positionError:p.g.position.distanceTo(p.home.position),qError:p.g.quaternion.angleTo(p.home.quaternion),trail:a?.points.length||0,feedback:interaction134.feedback,held:interaction134.held?.key??null,worldHome:pos.toArray(),current:p.g.position.toArray(),qWorldError:p.g.quaternion.angleTo(q),qTrailError:a?p.g.quaternion.angleTo(a.q):null,trailHomeError:a?a.points[0].distanceTo(pos):null,trailEndError:a?a.points[a.points.length-1].distanceTo(p.g.position):null,homeMatrixError:a?Math.max(...a.homeMatrix.elements.map((v,i)=>Math.abs(v-h.parent.matrixWorld.elements[i]))):null,targetClear:propClear134(p,target,null,null,allow),blockers:[]};
 if(a){let from=p.g.position.clone();for(let j=a.points.length-1;j>=0;j--){const to=a.points[j],n=Math.max(1,Math.ceil(from.distanceTo(to)/.025));let old=propBox134(p,from,q,sc);let blocked=false;for(let i=1;i<=n;i++){const next=propBox134(p,from.clone().lerp(to,i/n),q,sc);if(!propClear134(p,next,old,null,allow)){const pairs=[];for(const b of interaction134.records){if(!visible134(b.o)||belongs134(b.o,p.g))continue;const parts=b.parts145||[{name:b.o.name||b.o.geometry?.type,box:b.box}];for(let k=0;k<parts.length;k++){const part=parts[k],idx=b.parts145?k:-1,d=boxDepth134(next,part.box),prior=boxDepth134(old,part.box),allowed=homeAllowance134(p,next,b,allow,idx);if(d>Math.max(.002,prior+.0001,allowed))pairs.push({name:part.name,parent:b.o.name||b.o.parent?.name,depth:d,prior,homeAllowance:allowed,bounds:[part.box.min.toArray(),part.box.max.toArray()]});}}result.blockers.push({j,i,n,from:from.toArray(),to:to.toArray(),pairs:pairs.slice(0,8)});blocked=true;break;}old=next;}if(blocked)break;from=to;}
 }return result;}};
})();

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
const page=await browser.newPage({viewport:{width:840,height:500},deviceScaleFactor:1,isMobile:true,hasTouch:true});
const report={scope:'Actual candidate shelf extraction and safe reverse return; real mobile touch',errors:[]};
const clean=s=>String(s).replace(/data:[^\s]+/g,'[data omitted]').slice(0,500);
const tapProof=[];
async function tapReal(selector,label=null){const dom=await page.evaluate(({selector,label})=>{const el=[...document.querySelectorAll(selector)].find(e=>!label||e.textContent.includes(label));if(!el)return {found:false};const b=el.getBoundingClientRect(),x=b.left+b.width/2,y=b.top+b.height/2,at=document.elementFromPoint(x,y),style=getComputedStyle(el);return{found:true,x,y,width:b.width,height:b.height,disabled:!!el.disabled,display:style.display,visibility:style.visibility,hit:at===el||el.contains(at),label:el.textContent,viewport:[innerWidth,innerHeight],selected:window.roomInteraction134?.().selected};},{selector,label});tapProof.push({selector,label,...dom});if(!dom.found||dom.disabled||!dom.width||!dom.height||!dom.hit)throw Error('Actual touch control not available: '+JSON.stringify(dom));await page.touchscreen.tap(dom.x,dom.y);}
let startupReject;const startupFailure=new Promise((_,reject)=>{startupReject=reject;});startupFailure.catch(()=>{});let startupWaiting=true;
page.on('pageerror',e=>{report.errors.push(clean(e.message));if(startupWaiting)startupReject(new Error('Actual page startup error: '+clean(e.message)));});
await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);
await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
try{
 const started=performance.now();await page.goto(base+'/candidate/interaction.html',{waitUntil:'domcontentloaded',timeout:60000});
 await Promise.race([page.waitForFunction(()=>window.roomPhysicsQA145&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:180000}),startupFailure]);startupWaiting=false;
 report.startupMs=Math.round(performance.now()-started);
 
 report.seed=await page.evaluate(()=>window.roomGISeed104??null);

 report.wardrobe=await page.evaluate(()=>{const v=window.roomPhysicsQA145.front();if(v)window.roomPhysicsQA145.capture('00-actual-wardrobe-target');return v;});if(!report.wardrobe)throw Error('Actual center wardrobe action unavailable');await tapReal('#action341');
 report.wardrobe.open=await page.evaluate(()=>window.roomPhysicsQA145.openFront());if(Math.abs(report.wardrobe.open)<.9)throw Error('Actual touch wardrobe failed');
 report.audit=await page.evaluate(()=>window.roomPhysicsQA145.audit());if(report.audit.count!==15||report.audit.roots!==15)throw Error('Actual prop count mismatch');
 // Real touch pickup and home return for the wardrobe bottle, preserving all authored meshes.
 report.bottlePose=await page.evaluate(()=>{const v=window.roomPhysicsQA145.prepare('ward-amber');if(v)window.roomPhysicsQA145.capture('00-wardrobe-bottle-before-pick');return v;});if(!report.bottlePose)throw Error('Actual amber bottle target unavailable');
 await tapReal('#action341');report.bottle=await page.evaluate(()=>{const v=window.roomPhysicsQA145.carried('ward-amber');if(v.held)window.roomPhysicsQA145.capture('00b-wardrobe-bottle-held');return v;});
 if(!report.bottle.held)throw Error('Actual touch bottle pickup failed');await tapReal('#propControls134 button','Вернуть');report.bottle.returned=await page.evaluate(()=>window.roomPhysicsQA145.returnHome());
 if(!report.bottle.returned){report.homeCheck=await page.evaluate(()=>window.roomPhysicsQA145.homeCheck('ward-amber'));report.manualPose=await page.evaluate(()=>window.roomPhysicsQA145.manualPlace());if(report.manualPose){await tapReal('#action341');report.manual=await page.evaluate(()=>window.roomPhysicsQA145.manualFinish('ward-amber'));}else throw Error('No safe actual manual placement found');}
 if(report.bottle.returned)report.homeCheck=await page.evaluate(()=>{const api=window.roomPhysicsQA145,v=api.homeCheck('ward-amber');if(v.parent){api.prepare('ward-amber');api.capture('00d-wardrobe-bottle-returned');}return v;});
 report.gpu=await page.evaluate(()=>window.roomGPUHealth42?.());report.ok=!report.errors.length&&!report.gpu?.contextLost&&!report.gpu?.shaderErrors&&report.audit.audit.every(p=>p.reachable)&&report.bottle.held&&(report.bottle.returned&&report.homeCheck.parent&&report.homeCheck.positionError<1e-6&&report.homeCheck.qError<1e-6||report.manual?.placed&&report.manual.saved===report.manual.key);

}catch(e){report.ok=false;report.failure=clean(e.message);}report.tapProof=tapProof;
try{const images=await page.evaluate(()=>window.roomInteractionFrames134||{});const out=path.join(root,'interaction-visuals');await fs.mkdir(out,{recursive:true});for(const [name,b64] of Object.entries(images)){if(!/^[a-z0-9-]+$/.test(name)||typeof b64!=='string')continue;await fs.writeFile(path.join(out,name+'.png'),Buffer.from(b64,'base64'));}report.frames=Object.keys(images);report.partial=await page.evaluate(()=>window.roomInteractionPartial134??null);}catch(e){report.captureFailure=clean(e.message);}
 await browser.close();await new Promise(r=>server.close(r));
await fs.writeFile(path.join(root,'interaction-report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));if(!report.ok)process.exitCode=1;
