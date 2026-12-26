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
 function explainDrop(p){
  const pos=p.g.position,box=propBox134(p),e=.003,c=box.getCenter(new T.Vector3()),pts=[[c.x,c.z],[Math.min(box.max.x,box.min.x+e),Math.min(box.max.z,box.min.z+e)],[Math.max(box.min.x,box.max.x-e),Math.min(box.max.z,box.min.z+e)],[Math.min(box.max.x,box.min.x+e),Math.max(box.min.z,box.max.z-e)],[Math.max(box.min.x,box.max.x-e),Math.max(box.min.z,box.max.z-e)]];let s=null,lo=Infinity,hi=-Infinity;const hits=[];
  for(const[x,z]of pts){propRay134.set(new T.Vector3(x,box.min.y+.007,z),new T.Vector3(0,-1,0));propRay134.near=.001;propRay134.far=2.75;const h=nearestPhysical134(propRay134,p.g,false),surface=h&&surfaceAncestor134(h.object);hits.push({name:h?.object.name||h?.object.geometry?.type,y:h?.point.y,key:surface?.key,position:h?.point.toArray()});if(!surface||!h.face)return{why:'unrecognized-support',hits};const n=h.face.normal.clone().applyNormalMatrix(propNormal134.getNormalMatrix(h.object.matrixWorld));if(n.y<.72)return{why:'normal',normal:n.toArray(),hits};const expected=surface.key==='floor'?floorHeight145(h):surface.y;if(Math.abs(h.point.y-expected)>.025)return{why:'height',expected,hits};if(s&&s.key!==surface.key)return{why:'mixed-support',hits};s=surface;lo=Math.min(lo,h.point.y);hi=Math.max(hi,h.point.y);}
  if(!s||hi-lo>.012)return{why:'uneven',hi,lo,hits};const to=pos.clone();to.y+=hi-box.min.y+.003;if(to.y>pos.y+.002)return{why:'upwards',to:to.toArray(),hits};const target=propBox134(p,to);
  if(!propClear134(p,target)){const blockers=interaction134.records.filter(a=>visible134(a.o)&&!belongs134(a.o,p.g)&&boxDepth134(target,a.box)>.002).map(a=>({name:a.o.name||a.o.geometry?.type,depth:boxDepth134(target,a.box),bounds:[a.box.min.toArray(),a.box.max.toArray()]}));return{why:'target-blocked',blockers:blockers.slice(0,6),to:to.toArray(),hits};}
  if(!surfaceSupport134(p,target,s,hi))return{why:'corner-support',hits};if(!propPlayerClear145(target))return{why:'player',hits};
  if(!segmentProp134(p,pos,to,p.g.quaternion,p.g.scale)){let old=box;const n=Math.max(1,Math.ceil(pos.distanceTo(to)/.025));for(let i=1;i<=n;i++){const next=propBox134(p,pos.clone().lerp(to,i/n));if(!propClear134(p,next,old)){const blockers=interaction134.records.filter(a=>visible134(a.o)&&!belongs134(a.o,p.g)&&boxDepth134(next,a.box)>Math.max(.002,boxDepth134(old,a.box)+.0001)).map(a=>({name:a.o.name||a.o.geometry?.type,depth:boxDepth134(next,a.box),old:boxDepth134(old,a.box)}));return{why:'sweep',step:i,n,blockers:blockers.slice(0,6),hits};}old=next;}return{why:'sweep-unknown',hits};}
  return{why:'ok',key:s.key,to:to.toArray(),hits};
 }
 function planFloor(){refreshPlayerCollision132();const p=interaction134.held;if(!p)return null;result.dropDiag=[];
  const starts=[camera.position.clone(),new T.Vector3(-.2,1.55,.2),new T.Vector3(.05,1.55,-.25),new T.Vector3(-.45,1.55,1.35),new T.Vector3(.25,1.55,-.65)];
  for(const from of starts){if(!valid(from)||camera.position.distanceTo(from)>.02&&!walkTo(from)){result.dropDiag.push({start:from.toArray(),why:'walk-invalid'});continue;}
    for(let i=0;i<12;i++){const a=i*Math.PI/6,t=from.clone().add(new T.Vector3(Math.cos(a),-.2,Math.sin(a)));aim(from,t,false);for(let j=0;j<50;j++)animateProps134(1/60);refreshPhysical134();const plan=dropPlan145(p);if(!plan||plan.s.key!=='floor'){const why=explainDrop(p);result.dropDiag.push({from:from.toArray(),angle:i,held:p.g.position.toArray(),desiredDistance:p.g.position.distanceTo(camera.position),...why});}if(plan?.s.key==='floor'&&p.g.position.y-plan.pos.y>.10){aim(from,t);capture('01-authored-packet-held');return {key:p.key,from:p.g.position.toArray(),to:plan.pos.toArray(),support:plan.s.key,state:state348(),contact:window.roomContact108()};}}
  }return null;}
 function completeDrop(planned){const p=prop(planned.key),samples=[];for(let i=0;i<300&&drop145.body;i++){animateDrop145(1/120);if(i%8===0)samples.push({y:p.g.position.y,v:drop145.body?.v??null});if(i===18&&drop145.body)capture('01b-packet-falling');}updateContact108();const c=window.roomContact108(),last=drop145.last;const save=JSON.parse(localStorage.getItem(propSaveKey134)||'{}')[p.key];const world=p.g.getWorldPosition(new T.Vector3());aim(camera.position.clone(),world);capture('02-packet-on-floor');return {last,samples,position:world.toArray(),placed:p.placedKey,saved:save?.parent==='floor',support:surfaceSupport134(p,propBox134(p,world,p.g.getWorldQuaternion(new T.Quaternion()),p.g.getWorldScale(new T.Vector3())),{key:'floor',...surfaces134.floor},world.y+p.b.min.y-.003),gi:state348()!==planned.state,retained:c.strength===planned.contact.strength&&c.shelterReady===planned.contact.shelterReady,dirty:!!c.dirtyRegion};}
 function inspect(key){const p=prop(key);return {key,placed:p?.placedKey,position:p?.g.getWorldPosition(new T.Vector3()).toArray(),saved:JSON.parse(localStorage.getItem(propSaveKey134)||'{}')[key]?.parent};}
 return {prepare,front,openFront,audit,carried,returnHome,planFloor,completeDrop,inspect,capture,diagnostics:()=>result.dropDiag};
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
const report={scope:'Actual candidate mobile gravity release and persistent floor props; independent wardrobe return gate excluded',errors:[]};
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

 report.packetPose=await page.evaluate(()=>{const v=window.roomPhysicsQA145.prepare('packet-1');if(v)window.roomPhysicsQA145.capture('00c-dresser-packet-before-pick');return v;});if(!report.packetPose)throw Error('Actual packet target unavailable');
 await tapReal('#action341');report.packet=await page.evaluate(()=>{const v=window.roomPhysicsQA145.carried('packet-1');if(v.held)window.roomPhysicsQA145.capture('00-packet-held');return v;});if(!report.packet.held)throw Error('Actual touch packet pickup failed');
 report.plan=await page.evaluate(()=>window.roomPhysicsQA145.planFloor());if(!report.plan){report.diagnostics=await page.evaluate(()=>window.roomPhysicsQA145.diagnostics());throw Error('No actual collision-valid floor release pose');}
 await tapReal('#propControls134 button','Отпустить');report.drop=await page.evaluate(planned=>window.roomPhysicsQA145.completeDrop(planned),report.plan);
 if(!report.drop.last?.settled||report.drop.placed!=='floor'||!report.drop.saved)throw Error('Actual gravity floor release failed');
 const images0=await page.evaluate(()=>window.roomInteractionFrames134||{});await page.reload({waitUntil:'domcontentloaded',timeout:60000});
 await page.waitForFunction(()=>window.roomPhysicsQA145&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:180000});
 await page.evaluate(images=>Object.assign(window.roomInteractionFrames134,images),images0);
 report.reload=await page.evaluate(()=>window.roomPhysicsQA145.inspect('packet-1'));const dist=Math.hypot(...report.reload.position.map((x,i)=>x-report.drop.position[i]));
 report.reload.error=dist;report.reloadPose=await page.evaluate(()=>window.roomPhysicsQA145.prepare('packet-1'));if(!report.reloadPose)throw Error('Actual dropped floor prop not reachable after reload');await tapReal('#action341');report.reloadPickup=await page.evaluate(()=>window.roomPhysicsQA145.carried('packet-1'));await page.evaluate(()=>window.roomPhysicsQA145.capture('03-floor-repicked-after-reload'));
 report.gpu=await page.evaluate(()=>window.roomGPUHealth42?.());
 report.ok=!report.errors.length&&!report.gpu?.contextLost&&!report.gpu?.shaderErrors&&report.drop.last.settled&&report.drop.last.distance>.10&&report.drop.last.maxSpeed>.5&&report.drop.last.steps>5&&report.drop.saved&&report.drop.gi&&report.drop.retained&&report.drop.dirty&&report.reload.placed==='floor'&&report.reload.error<.001&&report.reloadPickup.held;

}catch(e){report.ok=false;report.failure=clean(e.message);}report.tapProof=tapProof;
try{const images=await page.evaluate(()=>window.roomInteractionFrames134||{});const out=path.join(root,'interaction-visuals');await fs.mkdir(out,{recursive:true});for(const [name,b64] of Object.entries(images)){if(!/^[a-z0-9-]+$/.test(name)||typeof b64!=='string')continue;await fs.writeFile(path.join(out,name+'.png'),Buffer.from(b64,'base64'));}report.frames=Object.keys(images);report.partial=await page.evaluate(()=>window.roomInteractionPartial134??null);}catch(e){report.captureFailure=clean(e.message);}
 await browser.close();await new Promise(r=>server.close(r));
await fs.writeFile(path.join(root,'interaction-report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));if(!report.ok)process.exitCode=1;
