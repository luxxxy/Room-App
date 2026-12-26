/** Actual textured candidate closeup views, not synthetic neutral geometry.
 * All assets are the existing approved renderer assets or procedural code.
 * No raw owner reference photo is copied or uploaded. */
import fs from 'node:fs/promises';import path from 'node:path';import http from 'node:http';import {createRequire} from 'node:module';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json')),{chromium}=require('playwright');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:.25,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const hook=`window.roomVisualQA112=()=>{
 const W=800,H=544,target=new T.WebGLRenderTarget(W,H,{minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:true});target.texture.colorSpace=T.SRGBColorSpace;
 const saved={hour:hour361,on,tv:tvOn292,moon:moon362,auto:auto361,clock:gfx610.clockEnergy,target:r.getRenderTarget(),background:scene.background,shadow:r.shadowMap.autoUpdate,needs:r.shadowMap.needsUpdate,mode:lightView840.value,tone:r.toneMapping,exp:r.toneMappingExposure};
 const hidden=[],lights=[];scene.traverse(o=>{if(o.isLight&&o.shadow)lights.push([o,o.shadow.autoUpdate,o.shadow.needsUpdate]);if(o.isReflector||o===volume365||o===dust365){hidden.push([o,o.visible]);o.visible=false;}});
 function setUI(id,v){const e=document.getElementById(id);e.value=String(v);e.dispatchEvent(new Event('input',{bubbles:true}));}
 function mode(hour,lamp){auto361=false;setUI('hour361',Math.round(hour*60));setUI('moon362',0);if(on!==lamp)document.querySelector('#light').click();if(tvOn292)document.querySelector('#tv').click();for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}scene.updateMatrixWorld(true);}
const realFurniture114=()=>{
scene.updateMatrixWorld(true);
const found=[];scene.traverse(o=>{if(o.isMesh&&o.visible&&o.name)found.push(o);});
const find=n=>found.find(o=>o.name===n),select=n=>found.filter(o=>o.name===n);
const bbox=o=>new T.Box3().setFromObject(o,true),box=o=>{const b=bbox(o);return {min:b.min.toArray(),max:b.max.toArray()};};
const clearance=(a,b)=>{const u=bbox(a),v=bbox(b),gaps=[0,1,2].map(k=>Math.max(v.min.getComponent(k)-u.max.getComponent(k),u.min.getComponent(k)-v.max.getComponent(k)));return Math.max(...gaps);};
const tests={};
const clock=dresser.children.filter(o=>o.material===clockBody326||o.material===clockBezel326||o.material===clockGlass326||o.material===cm),speaker=find('Dresser shaped speaker cabinet'),tote=find('Dresser curved printed laundry container'),wrapped=select('Dresser small black wrapped item');
const tubeParts=[tube105,cap105,band105],cable=find('Dresser loose charging cable');
tests.dresserPairs=[];
function check(a,b,label){const d=clearance(a,b);tests.dresserPairs.push({label,clearance:d});}
for(const a of [...tubeParts,tape,charger105,fig])for(const b of clock)check(a,b,(a.name||'fig')+' / clock');
for(const a of tubeParts){check(a,fig,(a.name||'tube')+' / figure');check(a,charger105,(a.name||'tube')+' / power bank');check(a,tape,(a.name||'tube')+' / tape');}
check(fig,speaker,'figure / speaker');check(fig,tote,'figure / tote');check(fig,rag,'figure / folded rag');for(const a of wrapped)check(a,speaker,'wrapped / speaker');
tests.cableMinGap={};
const cp=cable.geometry.attributes.position,p=new T.Vector3(),cb=bbox(charger105);
for(const [name,obj] of [['tube',tube105],['creamCap',cap105],['creamBand',band105],['tape',tape],['figure',fig],['speaker',speaker]]){
 const bounds=bbox(obj);let min=Infinity,inside=0;
 for(let i=0;i<cp.count;i++){p.fromBufferAttribute(cp,i).applyMatrix4(cable.matrixWorld);const d=bounds.distanceToPoint(p);if(!d)inside++;min=Math.min(d,min);}
 tests.cableMinGap[name]={min,verticesInBounds:inside};
}
tests.cablePowerBank={};
let overlapVertices=0;for(let i=0;i<cp.count;i++){p.fromBufferAttribute(cp,i).applyMatrix4(cable.matrixWorld);if(cb.containsPoint(p))overlapVertices++;}
tests.cablePowerBank={verticesInBounds:overlapVertices,total:cp.count};
tests.laundry=[];
for(const o of found.filter(o=>o.name.startsWith('Dresser laundry hanging cloth'))){
 const a=o.geometry.attributes.position;let min=Infinity,inside=0,p=new T.Vector3();
 for(let i=0;i<a.count;i++){p.fromBufferAttribute(a,i);const t=(p.y-1.104)/.48;if(t<0||t>1)continue;
  const x=p.x+.325,z=p.z+.015,rx=.145+.018*t,rz=.119+.014*t;const ratio=Math.pow(Math.abs(x)/rx,2/.70)+Math.pow(Math.abs(z)/rz,2/.70);
  if(ratio<1)inside++;min=Math.min(min,ratio);
 }tests.laundry.push({name:o.name,minSuperellipseRatio:min,inside});
}
const seat=select('Big sofa seat cushion'),base=find('Big sofa woven upholstery base'),sheet=find('Big sofa continuous loose light seat cover'),throwObj=find('Big sofa naturally folded blanket'),turned=find('Big sofa turned floral blanket edge'),fold=find('Big sofa right folded floral cloth'),ray=new T.Raycaster(),d=new T.Vector3(0,-1,0),front=new T.Vector3(-1,0,0);
function sampleLayer(o,under){
 const p=o.geometry.attributes.position,start=performance.now();let min=Infinity,inside=0,n=0;const pt=new T.Vector3();
 for(let i=0;i<p.count;i+=2){pt.fromBufferAttribute(p,i).applyMatrix4(o.matrixWorld);ray.set(new T.Vector3(pt.x,1.9,pt.z),d);const h=ray.intersectObjects(under,false)[0];if(!h)continue;n++;const gap=pt.y-h.point.y;if(gap<-.004)inside++;min=Math.min(min,gap);}
 return {minClearance:min,tested:n,penetrated:inside,timeMs:performance.now()-start};
}
tests.sofa={
 cover:sampleLayer(sheet,seat),throw:sampleLayer(throwObj,[sheet]),turned:turned?sampleLayer(turned,[sheet,throwObj]):{integrated:throwObj.userData.roomIntegratedFloralEdge114,groups:throwObj.geometry.groups.length},fold:sampleLayer(fold,[sheet,throwObj]),front:null
};
// Front hanging portion: test vertices from front toward base or seat.
// Exclude horizontal top (there the downward test is the right direction).
let min=Infinity,inside=0,n=0;const sp=sheet.geometry.attributes.position;for(let i=0;i<sp.count;i+=2){p.fromBufferAttribute(sp,i).applyMatrix4(sheet.matrixWorld);if(p.x< -1.53||p.y>.61)continue;ray.set(new T.Vector3(-1.3,p.y,p.z),front);const hit=ray.intersectObjects([...seat,base],false)[0];if(!hit)continue;n++;const gap=p.x-hit.point.x;if(gap<-.003)inside++;min=Math.min(min,gap);}tests.sofa.front={minClearance:min,tested:n,penetrated:inside};
tests.bed={pillow:box(find('Bed pillow single slumped')),mattress:box(find('Bed mattress')),duvet:box(find('Bed continuous draped duvet')),headboard:box(find('Bed flat leather headboard')),arms:select('Bed sculpted leather arm').map(box)};
return tests;
};
 const all=[];scene.traverseVisible(o=>{if(o.isMesh&&o.name)all.push(o);});const find=name=>all.find(o=>o.name===name),describe=name=>{const o=find(name);return o?{name,geometry:o.geometry.type,vertices:o.geometry.attributes.position.count,material:Array.isArray(o.material)?o.material.map(m=>({color:m.color?.getHex(),map:!!m.map,key:m.userData.roomTextureKey,knit:m.userData.roomKnit112})):({color:o.material.color?.getHex(),map:!!o.material.map,key:o.material.userData.roomTextureKey,knit:o.material.userData.roomKnit112})}:null;};
 const views=[
 {name:'dresser-day',p:[.23,1.52,1.65],q:[.23,1.26,2.50],fov:51},
 {name:'speaker-hat-detail',p:[.18,1.30,1.95],q:[.36,1.20,2.49],fov:48},
 {name:'dresser-tube-cable',p:[.22,1.42,1.91],q:[-.06,.926,2.34],fov:35},
 {name:'bed-day',p:[.93,1.56,-.88],q:[-.56,.61,-1.67],fov:66},
 {name:'bed-pillow-detail',p:[-.40,1.34,-1.03],q:[-1.10,.70,-1.67],fov:58},
 {name:'bed-arm-foot',p:[1.32,1.18,-.97],q:[-.06,.44,-1.64],fov:65},
 {name:'sofa-day',p:[-.48,1.42,.84],q:[-1.99,.80,.25],fov:72},
 {name:'sofa-front',p:[-.38,1.21,.27],q:[-1.99,.72,.28],fov:76}
 ];
 let lastRead91=null;function capture(v,shadow,m=0){const cam=new T.PerspectiveCamera(v.fov,W/H,.035,30);cam.position.fromArray(v.p);cam.lookAt(new T.Vector3(...v.q));cam.updateMatrixWorld(true);lightView840.value=m;r.setRenderTarget(target);r.shadowMap.autoUpdate=shadow;r.shadowMap.needsUpdate=shadow;for(const [l] of lights){l.shadow.autoUpdate=shadow;if(l.castShadow)l.shadow.needsUpdate=shadow;}r.clear();r.render(scene,cam);const a=new Uint8Array(W*H*4);r.readRenderTargetPixels(target,0,0,W,H,a);lastRead91=a;const canvas=document.createElement('canvas');canvas.width=W;canvas.height=H;const ctx=canvas.getContext('2d'),im=ctx.createImageData(W,H);let mean=0,bright=0,low=0;for(let i=0;i<a.length;i+=4){const l=.2126*a[i]+.7152*a[i+1]+.0722*a[i+2];mean+=l;bright+=Number(l>247);low+=Number(l<8);}for(let j=0;j<H;j++)im.data.set(a.subarray((H-1-j)*W*4,(H-j)*W*4),j*W*4);ctx.putImageData(im,0,0);return {png:canvas.toDataURL('image/png').split(',')[1],mean:mean/(W*H*255),bright:bright/(W*H),low:low/(W*H)};}
 try{mode(12,false);r.toneMapping=T.ACESFilmicToneMapping;const result={views:{},furniture114:realFurniture114(),materials:[...['Bed continuous beige upper sheet','Bed pillow single slumped','Bed continuous draped duvet','Dresser slumped knitted cap','Dresser shaped speaker cabinet','Dresser perforated circular speaker grille','Dresser scalloped lace runner','Big sofa woven upholstery base','Big sofa continuous loose light seat cover','Big sofa draped floral back cover','Big sofa naturally folded blanket'].map(describe)],contact:window.roomContact108()};for(let i=0;i<views.length;i++)result.views[views[i].name]=capture(views[i],i===0);mode(12,true);result.views['dresser-mixed']=capture(views[0],true);result.views['sofa-mixed']=capture(views.find(v=>v.name==='sofa-day'),false);result.ok=result.materials.every(m=>m&&m.vertices>0)&&result.materials[0].material.key==='bedlinen'&&result.materials[3].material.map&&result.materials[3].material.knit&&result.materials[5].material.map&&Object.values(result.views).every(v=>v.mean>.03&&v.mean<.95&&v.bright<.6);
 const f=result.furniture114;result.ok=result.ok&&f.dresserPairs.every(p=>p.clearance>-.003)&&Object.values(f.cableMinGap).every(p=>p.verticesInBounds===0)&&f.laundry.every(p=>p.inside===0&&p.minSuperellipseRatio>1.02)&&Object.entries(f.sofa).filter(([k])=>k!=='turned').every(([,p])=>p.tested>0&&p.penetrated===0)&&f.sofa.turned.integrated;
 if(window.roomClockReturn91){
  mode(0,false);const ci=clockLight324.intensity,cv=clockLight324.visible,clockView={name:'clock-return',p:[.18,1.20,1.95],q:[-.06,.94,2.50],fov:48};
  clockLight324.visible=true;clockLight324.intensity=0;updateClockReturn91();const offState=window.roomClockReturn91();result.views['clock-indirect-off']=capture(clockView,true,2);const off=lastRead91.slice();
  clockLight324.intensity=.8;updateClockReturn91();const onState=window.roomClockReturn91();result.views['clock-indirect-on']=capture(clockView,false,2);const on=lastRead91;let positive=0,negative=0,peak=0;for(let i=0;i<on.length;i+=4){const d=.2126*(on[i]-off[i])+.7152*(on[i+1]-off[i+1])+.0722*(on[i+2]-off[i+2]);if(d>.5)positive++;if(d<-.5)negative++;peak=Math.max(peak,d);}result.clockAudit={offState,onState,positive,negative,peak,ok:offState.flux.every(v=>v===0)&&onState.receivers.some(v=>v.nonzero>0)&&positive>0&&peak>.5};result.ok=result.ok&&result.clockAudit.ok;
  clockLight324.intensity=ci;clockLight324.visible=cv;updateClockReturn91();
 }return result;}
 finally{for(const [o,v] of hidden)o.visible=v;mode(saved.hour,saved.on);setUI('moon362',saved.moon);auto361=saved.auto;gfx610.clockEnergy=saved.clock;if(tvOn292!==saved.tv)document.querySelector('#tv').click();scene.background=saved.background;lightView840.value=saved.mode;r.toneMapping=saved.tone;r.toneMappingExposure=saved.exp;r.shadowMap.autoUpdate=saved.shadow;r.shadowMap.needsUpdate=true;r.setRenderTarget(saved.target);for(const [l,a,p] of lights){l.shadow.autoUpdate=a;l.shadow.needsUpdate=l.castShadow||p;}target.dispose();}
};`;
const file=path.join(root,'candidate','room.html'),s=await fs.readFile(file,'utf8'),anchor='start277().catch(e=>';if(s.split(anchor).length!==2)throw Error('Missing unique hook');await fs.writeFile(path.join(root,'candidate','visual-qa.html'),s.replace(anchor,hook+'\n'+anchor));
const server=http.createServer(async(req,res)=>{try{const p=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));if(!p.startsWith(root+path.sep)||!['.html','.js'].includes(path.extname(p)))throw Error('invalid path');res.writeHead(200,{'Content-Type':p.endsWith('.html')?'text/html; charset=utf-8':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(await fs.readFile(p));}catch{res.writeHead(404);res.end('not found');}});await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});let result={ok:false};const errors=[],dest=path.join(root,'visual-evidence');await fs.mkdir(dest,{recursive:true});
try{const context=await browser.newContext({viewport:{width:720,height:480},deviceScaleFactor:1}),page=await context.newPage();page.on('pageerror',e=>errors.push(String(e.message).slice(0,500)));page.on('console',m=>{if(m.type()==='error')errors.push(m.text().replace(/data:[^\s]+/g,'[data omitted]').slice(0,500));});await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());await page.goto(base+'/candidate/visual-qa.html',{waitUntil:'domcontentloaded',timeout:60000});await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid&&window.roomContact108?.().valid&&window.roomVisualQA112,null,{timeout:240000});result=await page.evaluate(()=>window.roomVisualQA112());for(const [name,v] of Object.entries(result.views)){await fs.writeFile(path.join(dest,name+'.png'),Buffer.from(v.png,'base64'));delete v.png;}result.build=await page.evaluate(()=>window.roomEngineBuild);result.gpu=await page.evaluate(()=>window.roomGPUHealth42?.());result.errors=errors;result.ok=result.ok&&!errors.length&&result.gpu?.shaderErrors===0;console.log(JSON.stringify({ok:result.ok,build:result.build,materials:result.materials,views:result.views,clockAudit:result.clockAudit,errors}));if(!result.ok)process.exitCode=1;await context.close();}catch(e){result.failure=String(e);result.errors=errors;console.error(String(e));process.exitCode=1;}finally{await fs.writeFile(path.join(dest,'report.json'),JSON.stringify(result,null,2));await browser.close();await new Promise(r=>server.close(r));}
