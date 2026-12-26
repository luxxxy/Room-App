/** Actual textured candidate closeup views, not synthetic neutral geometry.
 * All assets are the existing approved renderer assets or procedural code.
 * No raw owner reference photo is copied or uploaded. */
import {execFileSync} from 'node:child_process';import fs from 'node:fs/promises';import path from 'node:path';import http from 'node:http';import {createRequire} from 'node:module';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json')),{chromium}=require('playwright');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:1,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const hook=`window.roomVisualQA112=()=>{
 const W=480,H=384,target=new T.WebGLRenderTarget(W,H,{minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:true});target.texture.colorSpace=T.SRGBColorSpace;
 const saved={hour:hour361,on,tv:tvOn292,moon:moon362,auto:auto361,clock:gfx610.clockEnergy,target:r.getRenderTarget(),background:scene.background,shadow:r.shadowMap.autoUpdate,needs:r.shadowMap.needsUpdate,mode:lightView840.value,tone:r.toneMapping,exp:r.toneMappingExposure};
 const hidden=[],lights=[];scene.traverse(o=>{if(o.isLight&&o.shadow)lights.push([o,o.shadow.autoUpdate,o.shadow.needsUpdate]);if(o.isReflector||o===volume365||o===dust365){hidden.push([o,o.visible]);o.visible=false;}});
 function setUI(id,v){const e=document.getElementById(id);e.value=String(v);e.dispatchEvent(new Event('input',{bubbles:true}));}
 function mode(hour,lamp){auto361=false;setUI('hour361',Math.round(hour*60));setUI('moon362',0);if(on!==lamp)document.querySelector('#light').click();if(tvOn292)document.querySelector('#tv').click();for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}scene.updateMatrixWorld(true);}
 const all=[];scene.traverseVisible(o=>{if(o.isMesh&&o.name)all.push(o);});const find=name=>all.find(o=>o.name===name),describe=name=>{const o=find(name);return o?{name,geometry:o.geometry.type,vertices:o.geometry.attributes.position.count,material:Array.isArray(o.material)?o.material.map(m=>({color:m.color?.getHex(),map:!!m.map,key:m.userData.roomTextureKey,knit:m.userData.roomKnit112})):({color:o.material.color?.getHex(),map:!!o.material.map,key:o.material.userData.roomTextureKey,knit:o.material.userData.roomKnit112})}:null;};
 const views=[
 {name:'dresser-day',p:[.23,1.52,1.65],q:[.23,1.26,2.50],fov:51},
 {name:'speaker-hat-detail',p:[.18,1.30,1.95],q:[.36,1.20,2.49],fov:48},
 {name:'bed-day',p:[.93,1.56,-.88],q:[-.56,.61,-1.67],fov:66},
 {name:'bed-pillow-detail',p:[-.40,1.34,-1.03],q:[-1.10,.70,-1.67],fov:58},
 {name:'sofa-day',p:[-.48,1.42,.84],q:[-1.99,.80,.25],fov:72},
 {name:'sofa-front',p:[-.38,1.21,.27],q:[-1.99,.72,.28],fov:76}
 ];
 function capture(v,shadow,m=0){const cam=new T.PerspectiveCamera(v.fov,W/H,.035,30);cam.position.fromArray(v.p);cam.lookAt(new T.Vector3(...v.q));cam.updateMatrixWorld(true);lightView840.value=m;r.setRenderTarget(target);r.shadowMap.autoUpdate=shadow;r.shadowMap.needsUpdate=shadow;for(const [l] of lights){l.shadow.autoUpdate=shadow;if(l.castShadow)l.shadow.needsUpdate=shadow;}r.clear();r.render(scene,cam);const a=new Uint8Array(W*H*4);r.readRenderTargetPixels(target,0,0,W,H,a);const canvas=document.createElement('canvas');canvas.width=W;canvas.height=H;const ctx=canvas.getContext('2d'),im=ctx.createImageData(W,H);let mean=0,bright=0,low=0;for(let i=0;i<a.length;i+=4){const l=.2126*a[i]+.7152*a[i+1]+.0722*a[i+2];mean+=l;bright+=Number(l>247);low+=Number(l<8);}for(let j=0;j<H;j++)im.data.set(a.subarray((H-1-j)*W*4,(H-j)*W*4),j*W*4);ctx.putImageData(im,0,0);return {png:canvas.toDataURL('image/png').split(',')[1],mean:mean/(W*H*255),bright:bright/(W*H),low:low/(W*H)};}
 try{mode(12,false);r.toneMapping=T.NoToneMapping;const result={views:{},contact:window.roomContact108()};
 const ceiling={name:'ceiling',p:[.15,1.58,.15],q:[1.65,2.52,2.35],fov:66};
 const gap={name:'gap',p:[2.38,1.50,1.58],q:[2.43,2.55,2.61],fov:67};
 for(const [name,v] of [['ceiling',ceiling],['gap',gap]]){result.views[name+'-normal']=capture(v,true);result.views[name+'-direct']=capture(v,false,1);result.views[name+'-indirect']=capture(v,false,2);const st=contactStrength108.value,sr=shelterReady111.value;contactStrength108.value=0;result.views[name+'-no-contact']=capture(v,false,2);shelterReady111.value=0;result.views[name+'-no-shelter']=capture(v,false,2);contactStrength108.value=st;shelterReady111.value=sr;}
 const f=furniture34.find(f=>f.label==='Шкаф'&&!f.slide);result.before=window.roomContact108();f.target=1;f.g.rotation.y=f.angle;scene.updateMatrixWorld(true);updateContact108();result.after=window.roomContact108();result.views['ceiling-after-door']=capture(ceiling,true);f.target=0;f.g.rotation.y=0;scene.updateMatrixWorld(true);updateContact108();result.ok=true;return result;}

 finally{for(const [o,v] of hidden)o.visible=v;mode(saved.hour,saved.on);setUI('moon362',saved.moon);auto361=saved.auto;gfx610.clockEnergy=saved.clock;if(tvOn292!==saved.tv)document.querySelector('#tv').click();scene.background=saved.background;lightView840.value=saved.mode;r.toneMapping=saved.tone;r.toneMappingExposure=saved.exp;r.shadowMap.autoUpdate=saved.shadow;r.shadowMap.needsUpdate=true;r.setRenderTarget(saved.target);for(const [l,a,p] of lights){l.shadow.autoUpdate=a;l.shadow.needsUpdate=l.castShadow||p;}target.dispose();}
};
window.roomLocalDoor114=(()=>{
 let prior=null,region=null,start=0,priorDay=null,priorLamp=null,priorTV=null;const state=()=>window.roomContact108();
 function open(){const f=furniture34.find(f=>f.label==='Шкаф'&&!f.slide);prior=contactData108.slice();priorDay=atlas313.slice();priorLamp=lampData374.slice();priorTV=tvData376.slice();start=performance.now();f.target=1;f.g.rotation.y=f.angle;scene.updateMatrixWorld(true);updateContact108();region=state().dirtyRegion;return {state:state(),region,angle:f.g.rotation.y};}
 function settled(){
  const sp=contactSpec108,n=sp.nx*sp.ny*sp.nz,st=state(),surface=st.key?.includes('|surface126|');
  const insideRegion=q=>q.every((v,k)=>v>=region.lo[k]&&v<=region.hi[k]);
  let changedOutsideRGB=0,changedInsideRGB=0,inside=0,legacyOutside=0,legacyInside=0,legacyOutsideAlpha=0;
  let boundaryTotal=0,boundaryInside=0,boundaryChangedInside=0,boundaryChangedOutside=0,unusedAlphaChanged=0;
  // Alpha bytes are storage-addressed by receiver plane, NOT the RGB volume
  // world coordinate. Class independently using the exact producer layout.
  const alphaClass=surface?new Uint8Array(contactData108.length/4):null;
  if(surface){
   if(sp.nx!==51||sp.ny!==28||sp.nz!==61)throw Error('Unexpected surface126 contact atlas dimensions');
   const faces=[
    {row:0,w:51,h:61,point:(u,v)=>[-2.44+4.88*u,2.642,-2.79+5.58*v]},
    {row:61,w:28,h:61,point:(u,v)=>[2.442,.008+2.634*u,-2.79+5.58*v]},
    {row:122,w:28,h:61,point:(u,v)=>[-2.442,.008+2.634*u,-2.79+5.58*v]},
    {row:183,w:51,h:28,point:(u,v)=>[-2.44+4.88*u,.008+2.634*v,2.792]},
    {row:211,w:51,h:28,point:(u,v)=>[-2.44+4.88*u,.008+2.634*v,-2.792]},
    {row:239,w:51,h:61,point:(u,v)=>[-2.44+4.88*u,.0005,-2.79+5.58*v]},
    {row:300,w:51,h:61,point:(u,v)=>[-2.325+4.65*u,.0190,-2.60+5.20*v]}
   ];
   for(const f of faces)for(let y=0;y<f.h;y++)for(let x=0;x<f.w;x++){
    const physical=f.point(x/(f.w-1),y/(f.h-1)),allowed=insideRegion(physical);
    boundaryTotal++;if(allowed)boundaryInside++;
    for(let panel=0;panel<4;panel++){
     const pixel=x+panel*sp.nx+sp.nx*4*(f.row+y);
     if(alphaClass[pixel])throw Error('Overlapping receiver alpha address');
     alphaClass[pixel]=allowed?2:1;
    }
   }
  }
  for(let z=0;z<sp.nz;z++)for(let y=0;y<sp.ny;y++)for(let x=0;x<sp.nx;x++){
   const q=[sp.lo[0]+(sp.hi[0]-sp.lo[0])*x/(sp.nx-1),sp.lo[1]+(sp.hi[1]-sp.lo[1])*y/(sp.ny-1),sp.lo[2]+(sp.hi[2]-sp.lo[2])*z/(sp.nz-1)],inRegion=insideRegion(q);
   if(inRegion)inside++;const i=4*(x+sp.nx*4*(y+sp.ny*z));
   for(let a=0;a<4;a++)for(let k=0;k<4;k++){
    const j=i+a*sp.nx*4+k;if(prior[j]===contactData108[j])continue;
    if(inRegion)legacyInside++;else legacyOutside++;
    if(k<3||!surface){if(inRegion)changedInsideRGB++;else changedOutsideRGB++;continue;}
    if(!inRegion)legacyOutsideAlpha++;
    const cls=alphaClass[j>>2];if(cls===2)boundaryChangedInside++;else if(cls===1)boundaryChangedOutside++;else unusedAlphaChanged++;
   }
  }
  const changedOutside=changedOutsideRGB+boundaryChangedOutside+unusedAlphaChanged,
   changedInside=changedInsideRGB+boundaryChangedInside,stats=st.stats,local=window.roomContactLocal114,
   volumeCountsOK=local?.updated===inside&&stats?.updated===inside&&stats?.partial===true,
   boundaryCountsOK=!surface||(boundaryTotal===15605&&boundaryInside<boundaryTotal&&stats?.boundaryTotal123===boundaryTotal&&stats?.boundaryUpdated123===boundaryInside&&stats?.boundaryRays123===boundaryInside*(stats?.boundaryDirections123+1)),
   schemaOK=!surface||(prior[prior.length-1]===126&&contactData108[contactData108.length-1]===126),
   ok=changedOutside===0&&changedInsideRGB>0&&(!surface||boundaryChangedInside>0)&&inside<n&&st.valid&&volumeCountsOK&&boundaryCountsOK&&schemaOK;
  return {changedOutside,changedInside,changedOutsideRGB,changedInsideRGB,boundaryChangedInside,boundaryChangedOutside,unusedAlphaChanged,boundaryInside,boundaryTotal,inside,n,legacyOutside,legacyInside,legacyOutsideAlpha,legacyOutsideRGB:changedOutsideRGB,volumeCountsOK,boundaryCountsOK,schemaOK,local,stage:window.roomLightingProgress800?.stage,timeFromOpen:performance.now()-start,state:st,ok};
 }
 function lightProgress(){let day=0,lamp=0,tv=0;for(let i=0;i<atlas313.length;i++)if(i%4&&atlas313[i]!==priorDay[i])day++;for(let i=0;i<lampData374.length;i++){if(lampData374[i]!==priorLamp[i])lamp++;if(tvData376[i]!==priorTV[i])tv++;}return {changed:{day,lamp,tv},record:window.roomDDGI115,stage:window.roomLightingProgress800?.stage,busy:busy348,ready:[daylightReady832.value,lampReady374.value,tvReady840.value]};}return {open,settled,lightProgress};
})();`;
const original=path.join(root,'candidate','room.html'),file=path.join(root,'candidate','bvh-qa.html');execFileSync('python',['engine91/ci/bvh_scene_audit.py',original,file]);const s=await fs.readFile(file,'utf8'),anchor='start277().catch(e=>';if(s.split(anchor).length!==2)throw Error('Missing unique hook');await fs.writeFile(path.join(root,'candidate','visual-qa.html'),s.replace(anchor,hook+'\n'+anchor));
const server=http.createServer(async(req,res)=>{try{const p=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));if(!p.startsWith(root+path.sep)||!['.html','.js','.json'].includes(path.extname(p)))throw Error('invalid path');res.writeHead(200,{'Content-Type':p.endsWith('.html')?'text/html; charset=utf-8':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(await fs.readFile(p));}catch{res.writeHead(404);res.end('not found');}});await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});let result={ok:false};const errors=[],dest=path.join(root,'visual-evidence');await fs.mkdir(dest,{recursive:true});
try{const context=await browser.newContext({viewport:{width:720,height:480},deviceScaleFactor:1}),page=await context.newPage();page.on('pageerror',e=>errors.push(String(e.message).slice(0,500)));page.on('console',m=>{if(m.type()==='error')errors.push(m.text().replace(/data:[^\s]+/g,'[data omitted]').slice(0,500));});await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());await page.goto(base+'/candidate/visual-qa.html',{waitUntil:'domcontentloaded',timeout:60000});await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid&&window.roomContact108?.().valid&&window.roomVisualQA112,null,{timeout:300000});result=await page.evaluate(()=>window.roomVisualQA112());for(const [name,v] of Object.entries(result.views)){await fs.writeFile(path.join(dest,name+'.png'),Buffer.from(v.png,'base64'));delete v.png;}result.build=await page.evaluate(()=>window.roomEngineBuild);
 if(result.build.stage>=37){result.doorOpen=await page.evaluate(()=>window.roomLocalDoor114.open());await page.waitForFunction(()=>window.roomContactLocal114?.updated>0&&window.roomContact108?.().valid,null,{timeout:240000});result.doorLocal=await page.evaluate(()=>window.roomLocalDoor114.settled());result.ok=result.ok&&result.doorOpen.state.strength>.6&&result.doorOpen.state.shelterReady===1&&result.doorLocal.ok;
 if(result.build.stage>=39){await page.waitForFunction(()=>window.roomDDGI115?.dayCells>0,null,{timeout:240000});result.liveDay=await page.evaluate(()=>window.roomLocalDoor114.lightProgress());await page.waitForFunction(()=>window.roomDDGI115?.artificialCells>0,null,{timeout:240000});result.liveArtificial=await page.evaluate(()=>window.roomLocalDoor114.lightProgress());result.bvhAudit=await page.evaluate(()=>window.roomBVHSceneAudit117);if(result.build.stage>=40){const [a,b]=result.bvhAudit||[];result.ok=result.ok&&a?.ok===true&&b?.ok===true&&a.angle!==b.angle&&a.results.some((v,i)=>v.name.startsWith('front')&&v.direct!==b.results[i].direct);}result.ok=result.ok&&result.liveDay.changed.day>0&&result.liveDay.record.dayBatches>0&&result.liveArtificial.changed.lamp>0&&result.liveArtificial.changed.tv>0&&result.liveArtificial.record.artificialBatches>0;}}
result.gpu=await page.evaluate(()=>window.roomGPUHealth42?.());result.errors=errors;result.ok=result.ok&&!errors.length&&result.gpu?.shaderErrors===0;console.log(JSON.stringify({ok:result.ok,build:result.build,before:result.before,after:result.after,doorLocal:result.doorLocal,doorOpen:result.doorOpen,liveDay:result.liveDay,liveArtificial:result.liveArtificial,bvhAudit:result.bvhAudit,views:result.views,errors}));if(!result.ok)process.exitCode=1;await context.close();}catch(e){result.failure=String(e);result.errors=errors;console.error(String(e));process.exitCode=1;}finally{await fs.writeFile(path.join(dest,'report.json'),JSON.stringify(result,null,2));await browser.close();await new Promise(r=>server.close(r));}

