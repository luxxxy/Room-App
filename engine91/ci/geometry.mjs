/** Compare real authored furniture geometry against exact TEST5 parent.
 * Artifacts are isolated untextured neutral meshes, never a room photo or
 * textured scene. Actual application startup and interactive joints tested. */
import fs from 'node:fs/promises';
import path from 'node:path';
import http from 'node:http';
import {createRequire} from 'node:module';
import {performance} from 'node:perf_hooks';
const qa=path.resolve('.room91qa'),require=createRequire(path.join(qa,'package.json'));
const {chromium}=require('playwright');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:.25,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:false,volumeDepth:false,giIdle:false};
const hook=`
window.roomGeometryQA105={
 inspect(){
  scene.updateMatrixWorld(true);
  const drawer=furniture34.filter(f=>f.label==='Ящик'),ward=furniture34.filter(f=>f.label==='Шкаф');
  const box=o=>{const b=new T.Box3().setFromObject(o);return {min:b.min.toArray(),max:b.max.toArray()};};
  const bed=scene.children.filter(o=>o.userData.referenceFurniture105==='bed');
  const named=[];for(const o of bed)o.traverseVisible(q=>{if(q.isMesh&&q.name)named.push({name:q.name,bounds:box(q),receive:q.receiveShadow,cast:q.castShadow});});
  const fronts=drawer.map(f=>({name:f.g.name,handles:f.g.children.filter(o=>o.name==='Dresser curved brass handle').length,front:box(f.parts[0]),scale:f.g.scale.y})).sort((a,b)=>a.front.min[1]-b.front.min[1]);
  const gaps=fronts.slice(1).map((a,i)=>a.front.min[1]-fronts[i].front.max[1]);
  const extras=[];dresser.traverseVisible(o=>{if(o.isMesh&&o.name)extras.push(o.name);});
  const arm=named.filter(x=>x.name==='Bed sculpted leather arm'),pillow=named.filter(x=>x.name.startsWith('Bed pillow')),duvet=named.find(x=>x.name==='Bed continuous draped duvet'),mattress=named.find(x=>x.name==='Bed mattress');
  const oldCamera=camera.position.clone(),snapshot=state348(),saved=[...drawer,...ward].map(f=>[f,f.target,f.g.position.clone(),f.g.rotation.clone()]),motion=[];
  try{
   camera.position.set(-1.28,1.5,.1);
   for(const f of [...drawer,...ward]){
    f.target=1;for(let i=0;i<20;i++)animateFurniture34(.15);
    const open=f.slide?f.g.position.z:f.g.rotation.y;
    f.target=0;for(let i=0;i<20;i++)animateFurniture34(.15);
    const closed=f.slide?f.g.position.z:f.g.rotation.y;
    motion.push({label:f.label,name:f.g.name,open,closed,ok:Math.abs(open)>.20&&Math.abs(closed)<.002});
   }
  }finally{camera.position.copy(oldCamera);for(const [f,t,p,z] of saved){f.target=t;f.g.position.copy(p);f.g.rotation.copy(z);}scene.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;}
  const doorPanels=ward.map(f=>f.parts.find(o=>o.name==='Wardrobe recessed door panel'||(o.isMesh&&Math.abs(o.position.y-1.21)<.001&&o.position.z<.03)));
  const polygon=o=>{o.geometry.computeBoundingBox();const b=o.geometry.boundingBox;return [[b.min.x,b.min.z],[b.max.x,b.min.z],[b.max.x,b.max.z],[b.min.x,b.max.z]].map(([x,z])=>{const p=new T.Vector3(x,0,z).applyMatrix4(o.matrixWorld);return [p.x,p.z];});};
  function penetration(a,b){
   let result=Infinity;
   for(const p of [a,b])for(let i=0;i<4;i++){const q=p[(i+1)%4],v=[q[0]-p[i][0],q[1]-p[i][1]],n=[-v[1],v[0]],l=Math.hypot(...n);n[0]/=l;n[1]/=l;
    const a1=a.map(x=>x[0]*n[0]+x[1]*n[1]),b1=b.map(x=>x[0]*n[0]+x[1]*n[1]),d=Math.min(Math.max(...a1),Math.max(...b1))-Math.max(Math.min(...a1),Math.min(...b1));
    if(d<=0)return 0;result=Math.min(result,d);
   }return result;
  }
  const doorSweep=[];
  if(doorPanels.every(Boolean)){
   const original=ward.map(f=>f.g.rotation.y);
   try{for(let i=0;i<ward.length;i++){
    let maxPenetration=0,at=0;
    for(let n=0;n<=36;n++){
     ward[i].g.rotation.y=ward[i].angle*n/36;scene.updateMatrixWorld(true);
     const p=polygon(doorPanels[i]);
     for(let j=0;j<ward.length;j++)if(j!==i){const overlap=penetration(p,polygon(doorPanels[j]));if(overlap>maxPenetration){maxPenetration=overlap;at=n/36;}}
    }
    ward[i].g.rotation.y=original[i];scene.updateMatrixWorld(true);doorSweep.push({door:i+1,maxPenetration,at,ok:maxPenetration<=.003});
   }}finally{ward.forEach((f,i)=>f.g.rotation.y=original[i]);scene.updateMatrixWorld(true);}
  }
  const all=[];scene.traverseVisible(o=>{if(o.isMesh&&o.name)all.push(o);});
  const find=name=>all.find(o=>o.name===name),select=name=>all.filter(o=>o.name===name);
  const actualSpeaker=find('Dresser shaped speaker cabinet'),actualDriver=find('Dresser round recessed speaker driver'),actualTote=find('Dresser curved printed laundry container'),actualToteBottom=find('Dresser laundry container bottom'),wrapped=select('Dresser small black wrapped item'),actualBedSheet=find('Bed continuous beige upper sheet');
  function overlap(a,b){if(!a||!b)return null;const p=box(a),q=box(b);const span=p.min.map((x,i)=>Math.min(p.max[i],q.max[i])-Math.max(x,q.min[i]));return Math.max(0,Math.min(...span));}
  const collisionPairs=[];for(const w of wrapped)if(actualSpeaker)collisionPairs.push({a:w.name,b:actualSpeaker.name,penetration:overlap(w,actualSpeaker)});for(let i=0;i<wrapped.length;i++)for(let j=i+1;j<wrapped.length;j++)collisionPairs.push({a:wrapped[i].name,b:wrapped[j].name,penetration:overlap(wrapped[i],wrapped[j])});
  if(actualSpeaker){for(const [a,b] of [[actualSpeaker,fig],[actualTote,fig],[fig,rag],[fig,tube105],[fig,cap105],[fig,tape],[fig,charger105],[tube105,charger105],[tube105,tape],[tape,charger105]])if(a&&b)collisionPairs.push({a:a.name||'figurine/tape',b:b.name||'figurine/tape',penetration:overlap(a,b),aBounds:box(a),bBounds:box(b)});}
  const driverNormals=actualDriver?.geometry.attributes.normal;let frontFacing=0;if(driverNormals){for(let i=0;i<driverNormals.count;i++)if(driverNormals.getY(i)>.25)frontFacing++;}const frontFacingRatio=driverNormals?frontFacing/driverNormals.count:null;
  const roundBounds=actualDriver?box(actualDriver):null,roundAspect=roundBounds?(roundBounds.max[0]-roundBounds.min[0])/(roundBounds.max[1]-roundBounds.min[1]):null;
  const toteGap=actualTote&&actualSpeaker&&actualToteBottom?box(actualToteBottom).min[1]-box(actualSpeaker).max[1]:null;
  const sheetMap=actualBedSheet?.material?.map,repeat=sheetMap?.repeat?.toArray(),texelAspect=repeat?(repeat[0]/repeat[1])*(420/260)/((.69*1.35)/(.68*1.10)):null;
  const doorGlass=select('Entry door recessed frosted strip'),doorPanels109=select('Entry door horizontal wood panel'),doorKnobs=select('Entry door round chrome knob');
  // In local coordinates, check the frosted strip apertures have no full
  // thickness opaque slab behind: actual ray sees only thin glass thickness.
  const aperture=[];if(doorGlass.length===5){const ray=new T.Raycaster();for(const o of doorGlass){const y=o.position.y;const origin=new T.Vector3(.425,y,.18).applyMatrix4(door.matrixWorld);const direction=new T.Vector3(0,0,-1).transformDirection(door.matrixWorld);ray.set(origin,direction);const h=ray.intersectObjects(door.children,true);aperture.push({y,first:h[0]?.object.name,localDepth:h.length?door.worldToLocal(h[0].point.clone()).z:null,opaque:h.filter(t=>t.object.name==='Entry door horizontal wood panel'||t.object.name==='Entry door vertical stile').length});}}
  const sofaPillows=select('Big sofa upper-back decorative pillow'),sofaBack=find('Big sofa upholstered backrest'),sofaBlanket=find('Big sofa naturally folded blanket'),sofaCover=find('Big sofa continuous loose light seat cover'),sofaBackCover=find('Big sofa draped floral back cover');
  const pillowContacts=sofaBack?sofaPillows.map(p=>({p:box(p),back:box(sofaBack),bottomGap:box(p).min[1]-box(sofaBack).max[1]})):[];
  const referenceChecks={bedLinenKey:actualBedSheet?.material?.userData?.roomTextureKey,capKnit:!!find('Dresser slumped knitted cap')?.material?.map,grille:!!find('Dresser perforated circular speaker grille')?.material?.map,chevrons:select('Dresser silver speaker chevron').length,collisionPairs,roundAspect,frontFacingRatio,toteGap,texelAspect,aperture,doorPanels:doorPanels109.length,doorKnobs:doorKnobs.length,sofaPillows:sofaPillows.length,pillowContacts,sofaCover:!!sofaCover,sofaBackCover:!!sofaBackCover,sofaBlanket:!!sofaBlanket};
  const referenceOk=referenceChecks.bedLinenKey==='bedlinen'&&referenceChecks.capKnit&&referenceChecks.grille&&referenceChecks.chevrons===4&&wrapped.length===3&&roundAspect!==null&&Math.abs(roundAspect-1)<.01&&frontFacingRatio>.72&&toteGap!==null&&Math.abs(toteGap)<.006&&collisionPairs.every(p=>p.penetration<.003)&&texelAspect!==null&&Math.abs(texelAspect-1)<.02&&doorGlass.length===5&&doorPanels109.length>=8&&doorKnobs.length===2&&aperture.every(a=>a.first==='Entry door recessed frosted strip'&&Math.abs(a.localDepth)<.007&&a.opaque===0)&&sofaPillows.length===2&&pillowContacts.every(p=>p.bottomGap<.015&&p.bottomGap>-.12)&&!!sofaCover&&!!sofaBackCover&&!!sofaBlanket;
  const geometryOk=drawer.length===4&&ward.length===3&&fronts.every(f=>f.handles===2)&&gaps.every(v=>v>0.001)&&arm.length===2&&pillow.length===1&&arm.every(x=>x.receive&&x.cast)&&pillow.every(x=>x.receive&&x.cast)&&duvet?.bounds?.min[1]<.20&&mattress&&duvet.bounds.max[0]>mattress.bounds.max[0]+.03&&pillow.every(x=>x.bounds.min[1]<mattress.bounds.max[1]+.045)&&extras.includes('Dresser loose charging cable')&&extras.includes('Dresser curved printed laundry container')&&scene.children.filter(x=>x.name==='Wardrobe jointed crown').length===3&&motion.every(x=>x.ok)&&doorSweep.length===3&&doorSweep.every(x=>x.ok)&&state348()===snapshot;
  return {drawerCount:drawer.length,wardrobeDoors:ward.length,fronts,gaps,bed:named,extras,motion,doorSweep,restored:state348()===snapshot,signature:daylightState832().split('|')[0],geometryOk:!!geometryOk,referenceChecks,referenceOk};
 },
 neutralView(subject){
  const scene2=new T.Scene();scene2.background=new T.Color(.48,.48,.48);
  const mats=new Map(),copy=[];
  scene.updateMatrixWorld(true);
  const ward=furniture34.filter(f=>f.label==='Шкаф').map(f=>f.g.parent);
  const roots=subject==='bed'?scene.children.filter(o=>o.userData.referenceFurniture105==='bed'):subject==='dresser'?[dresser]:subject==='door'?[door,jamb377]:subject==='sofa'?scene.children.filter(o=>o.userData.referenceFurniture105==='sofa'):[...ward,...scene.children.filter(o=>o.name==='Wardrobe jointed crown')];
  for(const root of roots)root.traverseVisible(o=>{
   if(!o.isMesh||o.isReflector||!o.material||!o.geometry?.attributes.position)return;
   const source=Array.isArray(o.material)?o.material[0]:o.material;
   if(!source||source.visible===false)return;
   const isDark=source.color&&source.color.r+source.color.g+source.color.b<.19;
   const key=isDark?'dark':source.metalness>.35?'metal':'neutral';
   if(!mats.has(key))mats.set(key,new T.MeshStandardMaterial({color:key==='dark'?0x555555:key==='metal'?0x888888:0xc2c2c2,roughness:.72,metalness:0,side:T.DoubleSide}));
   const cloned=o.clone(false);cloned.material=mats.get(key);cloned.matrixAutoUpdate=false;cloned.matrix.copy(o.matrixWorld);cloned.onBeforeRender=T.Object3D.prototype.onBeforeRender;cloned.onAfterRender=T.Object3D.prototype.onAfterRender;cloned.castShadow=false;cloned.receiveShadow=false;scene2.add(cloned);copy.push(cloned);
  });
  const lamp=new T.DirectionalLight(0xffffff,3.0);lamp.position.set(-2,4,3);scene2.add(lamp,new T.HemisphereLight(0xffffff,0x444444,1.8));
  const box=new T.Box3();scene2.updateMatrixWorld(true);for(const o of copy)box.expandByObject(o);
  const center=box.getCenter(new T.Vector3()),size=box.getSize(new T.Vector3()),d=Math.max(size.x,size.y,size.z);
  const direction=subject==='bed'?new T.Vector3(1,.70,1):subject==='dresser'?new T.Vector3(.08,.14,-1):subject==='door'?new T.Vector3(1,.01,0):subject==='sofa'?new T.Vector3(1,.36,.25):new T.Vector3(-1,.11,-1);
  const width=512,height=512,cam=new T.PerspectiveCamera(42,1,.04,35);cam.position.copy(center).addScaledVector(direction.normalize(),d*1.95);cam.lookAt(center);cam.updateMatrixWorld(true);
  const target=new T.WebGLRenderTarget(width,height,{minFilter:T.NearestFilter,magFilter:T.NearestFilter});
  target.texture.colorSpace=T.SRGBColorSpace;
  const old=r.getRenderTarget(),sh=r.shadowMap.enabled,oldAuto=r.shadowMap.autoUpdate,oldNeeds=r.shadowMap.needsUpdate,oldExposure=r.toneMappingExposure,oldTone=r.toneMapping;
  try{
   r.shadowMap.enabled=false;r.shadowMap.autoUpdate=false;r.shadowMap.needsUpdate=false;r.toneMappingExposure=1;r.toneMapping=T.ACESFilmicToneMapping;
   r.setRenderTarget(target);r.clear();r.render(scene2,cam);
   const p=new Uint8Array(width*height*4);r.readRenderTargetPixels(target,0,0,width,height,p);
   const canvas=document.createElement('canvas');canvas.width=width;canvas.height=height;const c=canvas.getContext('2d'),im=c.createImageData(width,height);
   for(let j=0;j<height;j++)im.data.set(p.subarray((height-1-j)*width*4,(height-j)*width*4),j*width*4);
   c.putImageData(im,0,0);const background=p.slice(0,4);let coverage=0;
   for(let i=0;i<p.length;i+=4)if(Math.abs(p[i]-background[0])+Math.abs(p[i+1]-background[1])+Math.abs(p[i+2]-background[2])>14)coverage++;
   return {png:canvas.toDataURL('image/png').split(',')[1],coverage,meshes:copy.length,bounds:{min:box.min.toArray(),max:box.max.toArray()}};
  }finally{r.setRenderTarget(old);r.shadowMap.enabled=sh;r.shadowMap.autoUpdate=oldAuto;r.shadowMap.needsUpdate=oldNeeds;r.toneMappingExposure=oldExposure;r.toneMapping=oldTone;target.dispose();for(const m of mats.values())m.dispose();}
 }
};
`;
await fs.copyFile(path.join(qa,'stage28','room.html'),path.join(qa,'baseline','room.html'));
for(const version of ['baseline','candidate']){
 const p=path.join(qa,version,'room.html');let s=await fs.readFile(p,'utf8');
 const anchor='start277().catch(e=>';
 if(s.split(anchor).length!==2)throw Error('Missing unique startup hook');
 await fs.writeFile(path.join(qa,version,'geometry-qa.html'),s.replace(anchor,hook+'\n'+anchor));
}
const server=http.createServer(async(req,res)=>{try{
 const p=path.resolve(qa,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));
 if(!p.startsWith(qa+path.sep)||!['.html','.js'].includes(path.extname(p)))throw Error('invalid path');
 const body=await fs.readFile(p);res.writeHead(200,{'Content-Type':p.endsWith('.html')?'text/html; charset=utf-8':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(body);
}catch{res.writeHead(404);res.end('not found');}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
const result={scope:'actual exact candidate engine geometry isolated with synthetic neutral untextured materials; no original or new photos. Exact TEST5 parent baseline was rendered and recorded in stage31 geometry artifact 17904571867 and is unchanged.',versions:[]};
try{
 const dest=path.join(qa,'geometry-evidence');await fs.mkdir(dest,{recursive:true});
 for(const version of ['candidate']){
  const context=await browser.newContext({viewport:{width:720,height:480},deviceScaleFactor:1}),page=await context.newPage(),errors=[];
  page.on('pageerror',e=>errors.push(String(e.message).slice(0,500)));
  page.on('console',m=>{if(m.type()==='error')errors.push(m.text().replace(/data:[^\s]+/g,'[data omitted]').slice(0,500));});
  try{
   await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);
   await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
   const started=performance.now();await page.goto(base+'/'+version+'/geometry-qa.html',{waitUntil:'domcontentloaded',timeout:60000});
   await page.waitForFunction(()=>window.roomGeometryQA105&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:180000});
   const inspection=await page.evaluate(()=>window.roomGeometryQA105.inspect()),views={};
   for(const subject of (version==='baseline'?['bed','dresser','wardrobe','door']:['bed','dresser','wardrobe','door','sofa'])){
    const v=await page.evaluate(s=>window.roomGeometryQA105.neutralView(s),subject);
    await fs.writeFile(path.join(dest,version+'-'+subject+'.png'),Buffer.from(v.png,'base64'));
    delete v.png;views[subject]=v;
   }
   const gpu=await page.evaluate(()=>window.roomGPUHealth42?.());
   const row={version,elapsedMs:Math.round(performance.now()-started),inspection,views,gpu,errors,ok:!errors.length&&gpu?.shaderErrors===0&&Object.values(views).every(x=>x.coverage>1000&&x.meshes>0)&&(version==='baseline'||(inspection.geometryOk&&inspection.referenceOk))};
   result.versions.push(row);console.log(JSON.stringify({version,ok:row.ok,drawers:inspection.drawerCount,handles:inspection.fronts.map(x=>x.handles),wardrobeDoors:inspection.wardrobeDoors,gaps:inspection.gaps,geometryOk:inspection.geometryOk,referenceOk:inspection.referenceOk,referenceChecks:inspection.referenceChecks,gpu,errors}));
  }finally{await context.close();}
 }
 result.ok=result.versions.length===1&&result.versions.every(r=>r.ok);
 if(!result.ok)process.exitCode=1;
}catch(e){result.failure=String(e);result.ok=false;console.error(String(e));process.exitCode=1;}
finally{await fs.writeFile(path.join(qa,'geometry-evidence','report.json'),JSON.stringify(result,null,2));await browser.close();await new Promise(r=>server.close(r));}
