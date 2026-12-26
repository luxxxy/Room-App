import fs from 'node:fs/promises';
import path from 'node:path';
import http from 'node:http';
import {createHash} from 'node:crypto';
import {createRequire} from 'node:module';
import {performance} from 'node:perf_hooks';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json'));
const {chromium}=require('playwright');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:1,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:false,volumeDepth:false,giIdle:false};
const hook=`
window.roomCI91={
 frame(){return mirrorFrame534;},
 worldContactAudit(){
  if(typeof contactData108==='undefined')return {skip:true};
  const spec=contactSpec108,tiles=contactData108.length/(spec.nx*spec.ny*spec.nz*4);
  function sample(p,n){
   const q=p.map((v,k)=>(v+n[k]*.086-spec.lo[k])/(spec.hi[k]-spec.lo[k]));
   const g=q.map((v,k)=>Math.max(0,Math.min(1,v))*([spec.nx,spec.ny,spec.nz][k]-1));
   const a=g.map(Math.floor),f=g.map((v,k)=>v-a[k]),dim=[spec.nx,spec.ny,spec.nz];
   let val=0,den=0;
   for(let k=0;k<3;k++){
    let t=0;for(let dz=0;dz<2;dz++)for(let dy=0;dy<2;dy++)for(let dx=0;dx<2;dx++){
     const x=Math.min(dim[0]-1,a[0]+dx),y=Math.min(dim[1]-1,a[1]+dy),z=Math.min(dim[2]-1,a[2]+dz);
     const idx=4*(x+spec.nx*tiles*(y+spec.ny*z)+(n[k]<0?spec.nx:0))+k;
     t+=contactData108[idx]/255*(dx?f[0]:1-f[0])*(dy?f[1]:1-f[1])*(dz?f[2]:1-f[2]);
    }
    val+=t*Math.abs(n[k]);den+=Math.abs(n[k]);
   }
   return val/Math.max(.00001,den);
  }
  const metrics={flat:sample([2.449,2.25,0],[-1,0,0]),floorContact:sample([2.40,.01,-.65],[0,1,0]),state:window.roomContact108(),min:255,max:0,occluded:0};
  for(let i=0;i<contactData108.length;i+=4)for(let k=0;k<3;k++){const a=contactData108[i+k];metrics.min=Math.min(metrics.min,a);metrics.max=Math.max(metrics.max,a);metrics.occluded+=Number(a<250);}
  const width=320,height=200,cam=camera.clone();cam.aspect=width/height;cam.updateProjectionMatrix();cam.position.set(0,1.43,2.0);cam.lookAt(new T.Vector3(-.25,.8,-1.7));cam.updateMatrixWorld(true);
  const target=new T.WebGLRenderTarget(width,height,{minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:true});target.texture.colorSpace=T.LinearSRGBColorSpace;
  const old={target:r.getRenderTarget(),auto:r.shadowMap.autoUpdate,needs:r.shadowMap.needsUpdate,strength:contactStrength108.value,mode:lightView840.value};const hidden=[mirror284,tvReflect292,...displayMirrors516,volume365,dust365],vis=hidden.map(o=>o.visible);
  const capture=(mode,strength)=>{lightView840.value=mode;contactStrength108.value=strength;r.setRenderTarget(target);r.clear();r.render(scene,cam);const p=new Uint8Array(width*height*4);r.readRenderTargetPixels(target,0,0,width,height,p);return p;};
  const compare=(a,b)=>{let diff=0,peak=0,dark=0,bright=0;for(let i=0;i<a.length;i+=4){const d=(.2126*(a[i]-b[i])+.7152*(a[i+1]-b[i+1])+.0722*(a[i+2]-b[i+2]))/255;diff+=Math.abs(d);peak=Math.max(peak,Math.abs(d));dark+=Number(d>.003);bright+=Number(d<-.003);}return {mean:diff/(width*height),peak,dark,bright};};
  try{
   hidden.forEach(o=>o.visible=false);r.shadowMap.autoUpdate=false;r.shadowMap.needsUpdate=false;
   const direct=compare(capture(1,0),capture(1,.68)),indirect=compare(capture(2,0),capture(2,.68));
   return {...metrics,direct,indirect,ok:metrics.state.valid&&metrics.state.stats?.rays>1000&&metrics.flat>.94&&metrics.occluded>1000&&direct.peak<.004&&indirect.dark>10&&indirect.bright<20};
  }finally{hidden.forEach((o,i)=>o.visible=vis[i]);r.setRenderTarget(old.target);r.shadowMap.autoUpdate=old.auto;r.shadowMap.needsUpdate=old.needs;contactStrength108.value=old.strength;lightView840.value=old.mode;target.dispose();}
 },
 continuousProfile(enable){
  if(enable){this.shadowSaved={continuous:gfx610.continuousShadows,auto:auto361};gfx610.continuousShadows=true;auto361=false;r.shadowMap.needsUpdate=true;}
  else if(this.shadowSaved){gfx610.continuousShadows=this.shadowSaved.continuous;auto361=this.shadowSaved.auto;this.shadowSaved=null;r.shadowMap.needsUpdate=true;}
 },
 shadowCoverage(){
  const corners=[],p=new T.Vector3();
  if(day.castShadow&&day.shadow.map)for(let i=0;i<8;i++){
   p.set(i&1?shadowBounds91.max.x:shadowBounds91.min.x,i&2?shadowBounds91.max.y:shadowBounds91.min.y,i&4?shadowBounds91.max.z:shadowBounds91.min.z).applyMatrix4(day.shadow.matrix);
   corners.push(p.toArray());
  }
  return {dayActive:day.castShadow,corners,inside:corners.every(v=>v.every(n=>n>=0&&n<=1)),dispatch:window.roomShadowDispatch91,passes:window.roomRenderPasses894,frame:mirrorFrame534};
 },
 batchAudit(){
  if(typeof batchesEnabled103==='undefined')return {skip:true};
  const width=320,height=200,cam=camera.clone();cam.aspect=width/height;cam.updateProjectionMatrix();cam.position.set(0,1.43,2.1);cam.lookAt(new T.Vector3(0,1.0,-2.0));cam.updateMatrixWorld(true);
  const target=new T.WebGLRenderTarget(width,height,{minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:true});
  target.texture.colorSpace=T.LinearSRGBColorSpace;
  const old={target:r.getRenderTarget(),auto:r.shadowMap.autoUpdate,needs:r.shadowMap.needsUpdate,enabled:batchesEnabled103,reset:r.info.autoReset};
  const refs=[mirror284,tvReflect292,...displayMirrors516,volume365,dust365],vis=refs.map(o=>o.visible);
  const lights=[];scene.traverse(o=>{if(o.isLight&&o.shadow)lights.push([o,o.shadow.autoUpdate,o.shadow.needsUpdate]);});
  function capture(enabled){
   batchesEnabled103=enabled;r.info.autoReset=false;r.info.reset();r.shadowMap.autoUpdate=true;r.shadowMap.needsUpdate=true;
   for(const [l] of lights){l.shadow.autoUpdate=true;l.shadow.needsUpdate=true;}
   r.setRenderTarget(target);r.clear();r.render(scene,cam);
   const p=new Uint8Array(width*height*4);r.readRenderTargetPixels(target,0,0,width,height,p);
   return {p,calls:r.info.render.calls,tris:r.info.render.triangles};
  }
  try{
   refs.forEach(o=>o.visible=false);
   const a=capture(false),b=capture(true);let diff=0,large=0,peak=0;
   for(let i=0;i<a.p.length;i+=4){let d=Math.max(Math.abs(a.p[i]-b.p[i]),Math.abs(a.p[i+1]-b.p[i+1]),Math.abs(a.p[i+2]-b.p[i+2]));diff+=d;peak=Math.max(peak,d);large+=Number(d>6);}
   const info=window.roomRigidBatches103();
   return {info,oldCalls:a.calls,newCalls:b.calls,oldTris:a.tris,newTris:b.tris,meanDiff:diff/(width*height),peak,largeFraction:large/(width*height),ok:b.calls<a.calls&&info.lastSaved>0&&diff/(width*height)<1.5&&large/(width*height)<.03};
  }finally{refs.forEach((o,i)=>o.visible=vis[i]);batchesEnabled103=old.enabled;r.info.autoReset=old.reset;r.shadowMap.autoUpdate=old.auto;r.shadowMap.needsUpdate=true;for(const [l,a,p] of lights){l.shadow.autoUpdate=a;l.shadow.needsUpdate=l.castShadow||p;}r.setRenderTarget(old.target);target.dispose();}
 },
 reflectionEdgeAudit(){
  if(typeof reflectionValidity103==='undefined')return {skip:true};
  const texture=new T.DataTexture(new Uint8Array([0,0,0,255,255,255,255,255,0,0,0,255,255,255,255,255]),2,2);
  texture.needsUpdate=true;
  const material=tvReflect292.material.clone();material.uniforms.tDiffuse.value=texture;
  material.uniforms.textureMatrix.value.set(.8,0,0,.5,0,.5,0,.5,0,0,0,0,0,0,0,1);
  // A fixed projector sees the center but not either edge of a visible plane.
  const sc=new T.Scene(),cam=new T.OrthographicCamera(-1,1,1,-1,.1,10);
  cam.position.z=2;cam.lookAt(0,0,0);
  const mesh=new T.Mesh(new T.PlaneGeometry(2,2),material);sc.add(mesh);
  const tgt=new T.WebGLRenderTarget(64,32),old=r.getRenderTarget(),clear=r.getClearColor(new T.Color()),alpha=r.getClearAlpha(),oldAuto=r.shadowMap.autoUpdate,oldNeeds=r.shadowMap.needsUpdate;
  try{r.shadowMap.autoUpdate=false;r.shadowMap.needsUpdate=false;r.setClearColor(0,0);r.setRenderTarget(tgt);r.clear();r.render(sc,cam);
   const p=new Uint8Array(64*32*4);r.readRenderTargetPixels(tgt,0,0,64,32,p);const sample=x=>p[(16*64+x)*4+3];
   const edge=[sample(0),sample(63)],center=sample(32);
   return {edge,center,ok:edge.every(v=>v===0)&&center>10};
  }finally{r.setRenderTarget(old);r.setClearColor(clear,alpha);r.shadowMap.autoUpdate=oldAuto;r.shadowMap.needsUpdate=oldNeeds;material.dispose();texture.dispose();tgt.dispose();mesh.geometry.dispose();}
 },
 depthProfile(enable){if(enable){this.depthSaved={volume:gfx610.volume,volumeDepth:gfx610.volumeDepth,horizonAO:gfx610.horizonAO};Object.assign(gfx610,{volume:12,volumeDepth:true,horizonAO:false});}else if(this.depthSaved){Object.assign(gfx610,this.depthSaved);this.depthSaved=null;}gfxApply610();},
 depthStatus(){return {frame:mirrorFrame534,depth:{...window.roomDepthPass89},cache:window.roomDepthCache99?.(),volumeVisible:volume365.visible,passes:window.roomRenderPasses894};},
 view(pos,target){camera.position.fromArray(pos);camera.lookAt(new T.Vector3(...target));yaw=camera.rotation.y;pitch=camera.rotation.x;},
 materialAudit(kind="floral"){
  // Actual scene/Three renderer, linear diagnostic target, no image export.
  // Mask upholstery by mesh material while respecting opaque occluders.
  const width=320,height=200,cam=camera.clone();
  if(kind==="plain"){cam.position.set(0,1.40,.75);cam.lookAt(new T.Vector3(-.25,.40,-1.7));}else{cam.position.set(.1,1.35,.8);cam.lookAt(new T.Vector3(-2.05,.78,.28));}
  cam.aspect=width/height;cam.updateProjectionMatrix();cam.updateMatrixWorld(true);
  const target=new T.WebGLRenderTarget(width,height,{minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:true});
  target.texture.colorSpace=T.LinearSRGBColorSpace;
  const oldTarget=r.getRenderTarget(),oldBackground=scene.background,oldMode=lightView840.value,oldAuto=r.shadowMap.autoUpdate,oldPending=r.shadowMap.needsUpdate;
  const reflectors=[],changed=[],maskMats=new Map(),profile=(m)=>kind==='plain'?!!m?.isMeshStandardMaterial&&(m.userData.roomPlainUpholstery===true||(!m.map&&(m===dark||[0x302725,0x282320].includes(m.color.getHex())))):m?.userData.roomMaterialProfile==='upholstery'||m?.userData.roomFloralUpholstery===true;
  let upholsteryMeshes=0,covered=0,profileCount=0;const actual=new Set();
  const white=m=>profile(m);
  const maskMat=m=>{
   const w=white(m),key=(w?'white':'black')+'|'+m.side+'|'+Number(m.transparent||m.visible===false);
   if(!maskMats.has(key))maskMats.set(key,new T.MeshBasicMaterial({color:w?0xffffff:0,side:m.side,toneMapped:false,visible:!m.transparent&&m.visible!==false}));
   return maskMats.get(key);
  };
  const capture=()=>{r.setRenderTarget(target);r.clear();r.render(scene,cam);const pixels=new Uint8Array(width*height*4);r.readRenderTargetPixels(target,0,0,width,height,pixels);return pixels;};
  const restore=()=>{for(const [o,m] of changed)o.material=m;changed.length=0;};
  try{
   r.shadowMap.autoUpdate=false;r.shadowMap.needsUpdate=false;
   scene.traverse(o=>{if(o.isReflector){reflectors.push([o,o.visible]);o.visible=false;}});
   scene.traverse(o=>{
    if(!o.isMesh||o.isReflector||!o.material)return;
    const mats=Array.isArray(o.material)?o.material:[o.material];
    if(mats.some(profile)){upholsteryMeshes++;for(const m of mats.filter(profile))if(!actual.has(m)){actual.add(m);profileCount++;if(String(m.customProgramCacheKey()).includes('room91-aperture-support')||interior281.has(m))covered++;}}
    changed.push([o,o.material]);o.material=Array.isArray(o.material)?mats.map(maskMat):maskMat(o.material);
   });
   scene.background=new T.Color(0);
   const mask=capture();restore();scene.background=oldBackground;
   const frames={};
   for(const [name,mode] of [['lit',0],['indirect',2],['albedo',5]]){lightView840.value=mode;frames[name]=capture();}
   const pixels=[];for(let i=0;i<mask.length;i+=4)if(mask[i]>250&&mask[i+1]>250&&mask[i+2]>250)pixels.push(i);
   const stats=p=>{const values=pixels.map(i=>(.2126*p[i]+.7152*p[i+1]+.0722*p[i+2])/255).sort((a,b)=>a-b);
    const q=v=>values[Math.min(values.length-1,Math.floor(values.length*v))]??null;
    return {median:q(.5),p10:q(.1),p90:q(.9),mean:values.length?values.reduce((a,b)=>a+b,0)/values.length:null,nearBlack:values.length?values.filter(v=>v<.008).length/values.length:null};
   };
   return {scope:kind+' upholstery; linear render target; no image retained',pixels:pixels.length,upholsteryMeshes,profileCount,covered,lit:stats(frames.lit),indirect:stats(frames.indirect),albedo:stats(frames.albedo)};
  }finally{restore();scene.background=oldBackground;lightView840.value=oldMode;r.shadowMap.autoUpdate=oldAuto;r.shadowMap.needsUpdate=oldPending;r.setRenderTarget(oldTarget);for(const [o,v] of reflectors)o.visible=v;for(const m of maskMats.values())m.dispose();target.dispose();}
 },
 sourceAudit(){
  // Render the actual source controller in four isolated states. This is a
  // test-only harness: scene assets and runtime settings are restored.
  const width=320,height=200,cam=camera.clone();
  cam.position.set(-.25,1.43,2.18);cam.lookAt(new T.Vector3(-.25,.80,-1.7));
  cam.aspect=width/height;cam.updateProjectionMatrix();cam.updateMatrixWorld(true);
  const target=new T.WebGLRenderTarget(width,height,{minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:true});target.texture.colorSpace=T.LinearSRGBColorSpace;
  const saved={hour:hour361,season:season362,on,tv:tvOn292,moon:moon362,auto:auto361,clock:gfx610.clockEnergy,clockIntensity:clockLight324.intensity,mode:lightView840.value,target:r.getRenderTarget(),background:scene.background,shadow:r.shadowMap.autoUpdate,needs:r.shadowMap.needsUpdate};
  const lights=[],hidden=[],materials=[],maskMat=new Map();
  const setUI=(id,val)=>{const e=document.getElementById(id);e.value=String(val);e.dispatchEvent(new Event('input',{bubbles:true}));};
  const setMode=(hour,lamp,moon=0)=>{auto361=false;setUI('hour361',Math.round(hour*60));setUI('moon362',moon);if(on!==lamp)document.querySelector('#light').click();if(tvOn292)document.querySelector('#tv').click();gfx610.clockEnergy=0;clockLight324.intensity=0;
   // Settle exactly the same solar and final lighting functions, without
   // moving the cloth between matched render comparisons.
   for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}
   scene.updateMatrixWorld(true);
  };
  const capture=(mode,shadows=true)=>{lightView840.value=mode;r.setRenderTarget(target);r.shadowMap.autoUpdate=shadows;r.shadowMap.needsUpdate=shadows;for(const [l] of lights){l.shadow.autoUpdate=shadows;if(l.castShadow)l.shadow.needsUpdate=shadows;}r.clear();r.render(scene,cam);const p=new Uint8Array(width*height*4);r.readRenderTargetPixels(target,0,0,width,height,p);return p;};
  const restoreMaterials=()=>{for(const [o,m] of materials)o.material=m;materials.length=0;};
  const lum=(p,i)=>(.2126*p[i]+.7152*p[i+1]+.0722*p[i+2])/255;
  let pixels=[];
  const stats=p=>{let sum=0,peak=0;for(const i of pixels){const y=lum(p,i);sum+=y;peak=Math.max(peak,y);}return {mean:sum/Math.max(1,pixels.length),peak};};
  const difference=(a,b)=>{let sum=0,peak=0,changed=0,positive=0,sx=0,sy=0,w=0;for(const i of pixels){const d=lum(a,i)-lum(b,i);sum+=Math.abs(d);peak=Math.max(peak,Math.abs(d));if(Math.abs(d)>.008)changed++;if(d>.008){positive++;sx+=(i/4%width)*d;sy+=Math.floor(i/4/width)*d;w+=d;}}return {meanAbs:sum/Math.max(1,pixels.length),peak,changed,positive,centroid:w?[sx/w,sy/w]:null};};
  try{
   scene.traverse(o=>{if(o.isLight&&o.shadow)lights.push([o,o.shadow.autoUpdate,o.shadow.needsUpdate]);if(o.isReflector||o===yard269||o===skyDome820){hidden.push([o,o.visible]);o.visible=false;}});
   scene.background=new T.Color(0);
   // White mask only for actual opaque GI materials, excluding outdoor sky,
   // transparent objects, contact decals and display screens.
   scene.traverse(o=>{if(!o.isMesh||o.isReflector||!o.material)return;
    function getMask(m){const eligible=!!m?.isMeshStandardMaterial&&(interior281.has(m)||spatialInstalled91.has(m))&&!m.transparent&&m.visible!==false;const key=[eligible,m.side,m.transparent,m.visible].join('|');if(!maskMat.has(key))maskMat.set(key,new T.MeshBasicMaterial({color:eligible?0xffffff:0,side:m.side,toneMapped:false,visible:!m.transparent&&m.visible!==false}));return maskMat.get(key);}
    materials.push([o,o.material]);o.material=Array.isArray(o.material)?o.material.map(getMask):getMask(o.material);
   });const mask=capture(0,false);restoreMaterials();for(let i=0;i<mask.length;i+=4)if(mask[i]>250&&mask[i+1]>250&&mask[i+2]>250)pixels.push(i);
   const modes={},raw={};
   const modeList=[['off',0,false],['lamp',0,true],['noon',12,false],['morning',10,false]];
   if(typeof qaWindowAperture128!=='undefined')modeList.push(['winter',12,false]);
   for(const [name,h,l] of modeList){
    if(name==='winter')setUI('season362',355);else setUI('season362',saved.season);
    setMode(h,l);const direct=capture(1),indirect=capture(2);raw[name]=direct;
    const result={direct:stats(direct),indirect:stats(indirect),sun:day.intensity,window:windowDiffuse309.reduce((sum,w)=>sum+w.intensity,0),lamp:light.intensity,moon:moonLight371.intensity,sunPosition:day.position.toArray(),sunShadow:day.castShadow,lampShadow:light.castShadow,windowShadows:windowDiffuse309.filter(w=>w.visible&&w.castShadow).length,analyticWindowReady:window.roomDayShadow89?.analyticWindowReady,windowProxyFade:window.roomDayShadow89?.windowProxyFade,weights:{day:spatial281.day.value,lamp:spatial281.lampGI.value},ready:[daylightReady832.value,lampReady374.value]};
    if(name==='noon'&&typeof qaWindowAperture128!=='undefined'){
     // Negative control changes only the analytical aperture irradiance term.
     // True sun/lamp, bounced GI, normals, geometry and textures remain fixed.
     const captureAperture=()=>{qaWindowAperture128.value=1;const a=capture(2,false);qaWindowAperture128.value=0;try{return {a,b:capture(2,false)};}finally{qaWindowAperture128.value=1;}};
     const actual=captureAperture();result.apertureContribution=difference(actual.a,actual.b);
     const oldTulle=tulleOpen342,oldSashMode=sashMode342,oldScale=cloth.scale.clone(),oldPos=cloth.position.clone(),oldSash=sash342.rotation.clone();
     try{
      sashMode342=0;tulleOpen342=false;for(let i=0;i<36;i++)animate342(.25);scene.updateMatrixWorld(true);
      const first=captureAperture(),before=atlas313.slice();
      // Actual curtain action animates real mesh and updates the existing
      // closed/open visibility field immediately via updateCurtain551.
      tulleOpen342=true;for(let i=0;i<36;i++)animate342(.25);scene.updateMatrixWorld(true);
      let changed=0,delta=0;for(let i=0;i<atlas313.length;i+=4){if(atlas313[i]!==before[i])changed++;delta+=Math.abs(T.DataUtils.fromHalfFloat(atlas313[i])-T.DataUtils.fromHalfFloat(before[i]));}
      const second=captureAperture();let changedPixels=0,positive=0;
      for(const i of pixels){const d=(lum(second.a,i)-lum(second.b,i))-(lum(first.a,i)-lum(first.b,i));if(Math.abs(d)>.004)changedPixels++;if(d>.004)positive++;}
      result.apertureMotion={changedVisibilityNodes:changed,visibilityDelta:delta,changedPixels,positive,secondContribution:difference(second.a,second.b)};
     }finally{tulleOpen342=oldTulle;sashMode342=oldSashMode;cloth.scale.copy(oldScale);cloth.position.copy(oldPos);sash342.rotation.copy(oldSash);updateCurtain551();qaWindowAperture128.value=1;scene.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;}
    }
    // Isolate actual direct sun or lamp contribution by toggling just this
    // source's energy temporarily. Shadow-map source flags remain unchanged.
    const source=l?light:(name==='off'?null:day);
    if(source){const energy=source.intensity;source.intensity=0;try{const without=capture(1);result.sourceContribution=difference(direct,without);}finally{source.intensity=energy;}}
    // The rack-specific audit toggles only caster flags with the actual
    // independent source mode and fixed rack-camera position.
    if(name==='lamp'||name==='noon'||name==='winter')result.rack=window.roomCI91.rackShadowAudit();
    if(name==='noon'||name==='winter'){
     const bounds=new T.Box3().setFromObject(rack),dir=day.getWorldPosition(new T.Vector3()).sub(day.target.getWorldPosition(new T.Vector3())).normalize(),values=[];
     if(dir.z<-.001)for(const y of [bounds.min.y,bounds.max.y])for(const z of [bounds.min.z,bounds.max.z]){const t=(-3.04-z)/dir.z;if(t>0)values.push(y+t*dir.y);}
     result.rackSolarPath={minY:values.length?Math.min(...values):null,maxY:values.length?Math.max(...values):null,direction:dir.toArray()};
    }
    // Only the actual thin drying wires, not the broad clothes or frames.
    if(name==='lamp'||name==='noon'||name==='winter')result.rackBars=window.roomCI91.rackShadowAudit('rackBars');
    // The daylight source is low in the window relative to this rack. Its
    // thin top wires project obliquely to the rear receivers, not vertically
    // onto the floor underneath. Test the actual receiver-facing viewpoints.
    if(name==='noon'||name==='winter'){result.rackBarsRear=window.roomCI91.rackShadowAudit('rackBarsRear');result.rackBarsWall=window.roomCI91.rackShadowAudit('rackBarsWall');}\n    if(name==='winter')result.receiverSolarContribution=window.roomCI91.rackShadowAudit('rackBarsWall',true);
    if(name==='lamp')result.furniture=Object.fromEntries(['table','desk','chair','fan','cabinet'].map(k=>[k,window.roomCI91.rackShadowAudit(k)]));
    if(name==='noon'||name==='winter')result.windowFixtures=Object.fromEntries(['grille','radiator'].map(k=>[k,window.roomCI91.rackShadowAudit(k)]));
    modes[name]=result;
   }
   return {scope:'actual engine source controls and masked linear renders; no images retained',pixels:pixels.length,modes,angleDifference:difference(raw.noon,raw.morning)};
  }finally{
   restoreMaterials();for(const [o,v] of hidden)o.visible=v;scene.background=saved.background;
   setUI('season362',saved.season);setMode(saved.hour,saved.on,saved.moon);auto361=saved.auto;gfx610.clockEnergy=saved.clock;clockLight324.intensity=saved.clockIntensity;if(tvOn292!==saved.tv)document.querySelector('#tv').click();
   lightView840.value=saved.mode;r.shadowMap.autoUpdate=saved.shadow;r.shadowMap.needsUpdate=true;r.setRenderTarget(saved.target);for(const [l,a,p] of lights){l.shadow.autoUpdate=a;l.shadow.needsUpdate=l.castShadow||p;}for(const m of maskMat.values())m.dispose();target.dispose();
  }
 },
 rackShadowAudit(subject="rack",sourceControl=false){
  // Same actual mesh geometry and camera, toggle only the rack's castShadow
  // flags for the second linear direct-light render. Numeric readback only.
  const width=subject.startsWith('rackBars')||subject==='grille'?480:320,height=subject.startsWith('rackBars')||subject==='grille'?300:200,cam=camera.clone();
  const roots={rack,rackBars:rack,rackBarsRear:rack,rackBarsWall:rack,table,desk,chair,fan:fg,cabinet:displayCab,radiator:radiator377,grille:scene};
  const root=roots[subject];if(!root)throw Error('Unknown shadow subject '+subject);
  const center=root.getWorldPosition(new T.Vector3());
  if(subject==='rackBarsRear'||subject==='rackBarsWall'){
   cam.position.set(center.x-(subject==='rackBarsRear'?1.5:.65),subject==='rackBarsRear'?1.44:1.10,center.z-(subject==='rackBarsRear'?1.1:.25));
   if(window.roomDayShadow89?.analyticWindowReady!==undefined){
    const aim=center.clone();aim.y=.925;const ray=day.target.getWorldPosition(new T.Vector3()).sub(day.getWorldPosition(new T.Vector3())).normalize(),dist=[];
    for(const [k,lo,hi] of [['x',-2.42,2.42],['y',.02,2.62],['z',-2.78,2.78]]){if(Math.abs(ray[k])>.0001){const t=((ray[k]>0?hi:lo)-aim[k])/ray[k];if(t>0)dist.push(t);}}
    cam.lookAt(aim.addScaledVector(ray,dist.length?Math.min(...dist):1));
   }else{
    const src=windowDiffuse309.find(w=>Math.abs(w.position.x)<.001)||windowDiffuse309[0];const from=src.position;
    const receiverZ=2.62,t=(receiverZ-from.z)/Math.max(.05,center.z-from.z);const x=T.MathUtils.clamp(from.x+(center.x-from.x)*t,-2.2,2.2),y=T.MathUtils.clamp(from.y+(.925-from.y)*t,.12,2.35);
    cam.lookAt(new T.Vector3(x,y,receiverZ));
   }
  }else if(subject==='grille'||subject==='radiator'){cam.position.set(-.35,1.48,.65);cam.lookAt(new T.Vector3(-.25,.78,-2.36));}
  else if(['desk','fan','cabinet'].includes(subject)){cam.position.set(center.x-1.6,1.45,center.z+.5);cam.lookAt(new T.Vector3(center.x,subject==='cabinet'?1.0:.5,center.z));}
  else if(subject==='table'){cam.position.set(center.x+1.4,1.4,center.z+.4);cam.lookAt(new T.Vector3(center.x,.45,center.z));}
  else{cam.position.set(center.x-1.6,1.35,center.z+.6);cam.lookAt(new T.Vector3(center.x,.42,center.z));}
  cam.aspect=width/height;cam.updateProjectionMatrix();cam.updateMatrixWorld(true);
  const target=new T.WebGLRenderTarget(width,height,{minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:true});
  target.texture.colorSpace=T.LinearSRGBColorSpace;
  const oldTarget=r.getRenderTarget(),oldMode=lightView840.value,oldAuto=r.shadowMap.autoUpdate,oldPending=r.shadowMap.needsUpdate;
  const meshes=[],lights=[],reflectors=[],res=[],oldSunEnergy=day.intensity;
  root.traverse(o=>{if(!o.isMesh)return;
   if(subject.startsWith('rackBars')){const p=o.geometry?.parameters;if(o.geometry?.type!=='CylinderGeometry'||p.radiusTop>.004||p.radiusBottom>.004||p.height<.2)return;}
   if(subject==='grille'&&o.material!==grille261&&o.material!==grilleJoint815)return;
   meshes.push([o,o.castShadow]);});
  scene.traverse(o=>{if(o.isLight&&o.shadow)lights.push([o,o.shadow.autoUpdate,o.shadow.needsUpdate]);if(o.isReflector)reflectors.push([o,o.visible]);});
  const capture=()=>{r.setRenderTarget(target);r.shadowMap.needsUpdate=true;for(const [l] of lights)if(l.castShadow)l.shadow.needsUpdate=true;r.clear();r.render(scene,cam);const pixels=new Uint8Array(width*height*4);r.readRenderTargetPixels(target,0,0,width,height,pixels);return pixels;};
  const restore=()=>{for(const [o,v] of meshes)o.castShadow=v;if(sourceControl)day.intensity=oldSunEnergy;};
  try{
   for(const [o] of reflectors)o.visible=false;
   // Measure the fine objects at the app's normal default shadow-map sizes,
   // without silently upgrading the reduced comparison/performance profile.
   if(subject.startsWith('rackBars')||subject==='grille')for(const [l] of lights){if(!l.castShadow)continue;const n=l===light?512:l===day?1536:windowDiffuse309.includes(l)?1024:l.shadow.mapSize.x;if(n!==l.shadow.mapSize.x){res.push([l,l.shadow.mapSize.x]);gfxShadow610(l,n);}}
   for(const [l] of lights)l.shadow.autoUpdate=true;
   r.shadowMap.autoUpdate=true;lightView840.value=1;
   const withRack=capture();
   if(sourceControl)day.intensity=0;else for(const [o] of meshes)o.castShadow=false;
   const withoutRack=capture();restore();
   let darker=0,brighter=0,mean=0,peak=0;const signed=[];
   for(let i=0;i<withRack.length;i+=4){const d=(sourceControl?-1:1)*(.2126*(withoutRack[i]-withRack[i])+.7152*(withoutRack[i+1]-withRack[i+1])+.0722*(withoutRack[i+2]-withRack[i+2]))/255;mean+=Math.abs(d);peak=Math.max(peak,d);if(d>.008)darker++;if(d<-.008)brighter++;}
   return {scope:sourceControl?'actual direct solar source energy toggle; real receiver-facing camera and caster flags unchanged':'actual direct illumination; only selected shadow caster flags changed',subject,positive:sourceControl?darker:undefined,meshes:meshes.length,casters:meshes.filter(x=>x[1]).length,activeLights:lights.filter(x=>x[0].castShadow&&x[0].intensity>0).map(x=>({type:x[0].type,intensity:x[0].intensity})),darkerPixels:darker,brighterPixels:brighter,meanAbs:mean/(width*height),peakShadow:peak};
  }finally{restore();lightView840.value=oldMode;r.setRenderTarget(oldTarget);
   // Last render had rack shadow casting disabled. Force fresh real maps on
   // next actual animation frame rather than restoring a stale shadow image.
   r.shadowMap.autoUpdate=oldAuto;r.shadowMap.needsUpdate=true;
   for(const [l,n] of res)gfxShadow610(l,n);
   for(const [l,a,p] of lights){l.shadow.autoUpdate=a;l.shadow.needsUpdate=l.castShadow||p;}
   for(const [o,v] of reflectors)o.visible=v;target.dispose();}
 },
 status(){
  let mesh=0,casters=0,receivers=0,instances=0;
  const gl=r.getContext(),debugGL=gl.getExtension("WEBGL_debug_renderer_info");const renderer=debugGL?gl.getParameter(debugGL.UNMASKED_RENDERER_WEBGL):gl.getParameter(gl.RENDERER);
  scene.traverse(o=>{if(o.isMesh){mesh++;casters+=Number(o.castShadow);receivers+=Number(o.receiveShadow);if(o.isInstancedMesh)instances+=o.count;}});
  let rackMeshes=0,rackCasters=0,rackReceivers=0;
  rack.traverse(o=>{if(o.isMesh){rackMeshes++;rackCasters+=Number(o.castShadow);rackReceivers+=Number(o.receiveShadow);}});
  return {renderer,frame:mirrorFrame534,mesh,casters,receivers,instances,rackMeshes,rackCasters,rackReceivers,kernel:window.roomShadowKernel91??false,pointKernel:window.roomPointShadowKernel96??false,shadowDispatch:window.roomShadowDispatch91??null,perf:window.roomPerformance31??null,passes:window.roomRenderPasses894??null,gi:window.roomLightingProgress800??null,giValid:window.roomGI870??null,gpu:window.roomGPUHealth42?.()??null,geometryGI:window.roomGIGeometry91??null,fastCache:window.roomGIFast91??null,persist:window.roomGICompletePersist91??null,packet:window.roomGIPacket91??null,visibilityTransfer:window.roomVisibilityTransfer100??null,spatialCoverage:window.roomSpatialCoverage91??null,reflection:window.roomReflectionLOD91??null,build:window.roomEngineBuild??null};
 }
};
`;
const candidateStage=(await fs.readFile(path.join(root,"candidate-stage.txt"),"utf8")).trim();
// Compare follow-up work against the exact delivered TEST stage rather than 9.0.
if(Number(candidateStage.replace("stage",""))>=13)await fs.copyFile(path.join(root,Number(candidateStage.replace("stage",""))>=23?"stage22":"stage12","room.html"),path.join(root,"baseline","room.html"));
for(const version of ['baseline','candidate']){
 const p=path.join(root,version,'room.html'),s=await fs.readFile(p,'utf8');
 const anchor='start277().catch(e=>';
 if(s.split(anchor).length!==2)throw Error('Missing unique startup anchor: '+version);
 let qa=s.replace(anchor,hook+'\n'+anchor);
 if(s.includes('analyticWindowReady:daylightReady832.value')){
  const insert=(x,y)=>{if(qa.split(x).length!==2)throw Error('Missing unique aperture QA anchor '+x);qa=qa.replace(x,y);};
  insert('const daylightReady832={value:0};','const daylightReady832={value:0};const qaWindowAperture128={value:1};');
  insert('shader.uniforms.daylightReady832=daylightReady832;','shader.uniforms.daylightReady832=daylightReady832;shader.uniforms.qaWindowAperture128=qaWindowAperture128;');
  insert('uniform float daylightReady832;\\n','uniform float daylightReady832;\\nuniform float qaWindowAperture128;\\n');
  insert('float irradiance312=8.0*aperture91*vis313*receiverSupport123;','float irradiance312=qaWindowAperture128*8.0*aperture91*vis313*receiverSupport123;');
 }
 await fs.writeFile(path.join(root,version,'qa.html'),qa);
}
const server=http.createServer(async(req,res)=>{
 try{
  let file=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));
  if(!file.startsWith(root+path.sep))throw Error('outside QA root');
  const ext=path.extname(file);if(!['.html','.js'].includes(ext))throw Error('unsupported path');
  const body=await fs.readFile(file);res.writeHead(200,{'Content-Type':ext==='.html'?'text/html; charset=utf-8':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(body);
 }catch(e){res.writeHead(404);res.end('not found');}
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
function clean(s){return String(s).replace(/data:[^\s]+/g,'[data omitted]').slice(0,700);}
const results=[];
const versions=process.env.ROOM91_QA_CANDIDATE_ONLY==='1'?['candidate']:['baseline','candidate'];
for(const version of versions){
 const context=await browser.newContext({viewport:{width:720,height:480},deviceScaleFactor:1});
 const page=await context.newPage();const errors=[],warnings=[],pageErrors=[];
 page.on('pageerror',e=>{pageErrors.push(clean(e.message));errors.push(clean(e.message));});
 page.on('console',m=>{if(m.type()==='error')errors.push(clean(m.text()));if(m.type()==='warning')warnings.push(clean(m.text()));});
 await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);
 await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
 const report={version,settings,errors,warnings,pageErrors,views:[]};
 const started=performance.now();
 try{
  await page.goto(base+'/'+version+'/qa.html',{waitUntil:'domcontentloaded',timeout:60000});
  await page.waitForFunction(()=>window.roomCI91&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:180000});
  report.firstPaintMs=Math.round(performance.now()-started);report.initial=await page.evaluate(()=>window.roomCI91.status());
  for(const [name,pos,target] of [['dryer',[-.7,1.35,1.9],[.85,.9,1.2]],['cabinet',[-.25,1.5,-1.0],[2.08,1.3,-1.75]]]){
   await page.evaluate(([p,t])=>window.roomCI91.view(p,t),[pos,target]);
   await page.waitForTimeout(6000);
   const screenshot=await page.screenshot({timeout:120000});
   report.views.push({name,sha256:createHash('sha256').update(screenshot).digest('hex'),status:await page.evaluate(()=>window.roomCI91.status())});
  }
  try{
   await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid,null,{timeout:180000});
   report.bakeCompleted=true;
  }catch{report.bakeCompleted=false;}
  // Lighting contribution metrics from the same material/geometry and camera.
  // This executes in the live Chromium renderer, not from reference photos.
  if(report.bakeCompleted){
   try{report.materialAudit=await page.evaluate(()=>window.roomCI91.materialAudit());}
   catch(e){report.materialAudit={failure:clean(e.message)};}
   try{report.plainUpholsteryAudit=await page.evaluate(()=>window.roomCI91.materialAudit("plain"));}catch(e){report.plainUpholsteryAudit={failure:clean(e.message)};}
   try{report.rackShadowAudit=await page.evaluate(()=>window.roomCI91.rackShadowAudit());}
   catch(e){report.rackShadowAudit={failure:clean(e.message)};}
  }
  // Sample unique completed animation frames with stationary camera after GI.
  // Use total calls and per-pass counts rather than misleading CPU submit time.
  if(report.bakeCompleted){
   try{await page.evaluate(()=>window.roomCI91.view([-.25,1.5,-1.0],[2.08,1.3,-1.75]));
    report.steady=[];let last=await page.evaluate(()=>window.roomCI91.frame());
    for(let i=0;i<8;i++){await page.waitForFunction(f=>window.roomCI91.frame()>f,last,{timeout:60000});const st=await page.evaluate(()=>window.roomCI91.status());last=st.frame;report.steady.push({frame:st.frame,passes:st.passes,perf:st.perf});}
   }catch(e){report.steadyFailure=clean(e.message);}
  }
  if(report.bakeCompleted){try{report.sourceAudit=await page.evaluate(()=>window.roomCI91.sourceAudit());}catch(e){report.sourceAudit={failure:clean(e.message)};}}
  if(report.bakeCompleted&&version==='candidate'&&Number(candidateStage.replace('stage',''))>=19){
   try{await page.evaluate(()=>{window.roomCI91.depthProfile(true);window.roomCI91.view([-.25,1.5,-1.0],[2.08,1.3,-1.75]);});
    await page.waitForFunction(()=>window.roomCI91.depthStatus().depth.cached===true,null,{timeout:90000});const stationary=await page.evaluate(()=>window.roomCI91.depthStatus());
    await page.evaluate(()=>window.roomCI91.view([-.35,1.5,-.88],[2.08,1.3,-1.75]));
    await page.waitForFunction(prior=>{const s=window.roomCI91.depthStatus();return s.frame>prior.frame&&s.cache?.misses>prior.cache.misses&&s.cache?.lastMissCalls>0;},stationary,{timeout:90000});const moved=await page.evaluate(()=>window.roomCI91.depthStatus());
    await page.waitForFunction(f=>{const s=window.roomCI91.depthStatus();return s.frame>f&&s.depth.cached===true;},moved.frame,{timeout:90000});const settled=await page.evaluate(()=>window.roomCI91.depthStatus());
    report.depthCacheAudit={stationary,moved,settled,ok:stationary.volumeVisible&&stationary.depth.cached&&stationary.depth.calls===0&&moved.cache.misses>stationary.cache.misses&&moved.cache.lastMissCalls>0&&moved.cache.lastMissFrame>=stationary.frame&&settled.depth.cached&&settled.depth.calls===0&&settled.cache.hits>stationary.cache.hits};
   }catch(e){report.depthCacheAudit={ok:false,failure:clean(e.message)};}finally{await page.evaluate(()=>window.roomCI91.depthProfile(false));}
  }
  if(report.bakeCompleted&&version==='candidate'&&Number(candidateStage.replace('stage',''))>=23){
   try{report.batchAudit=await page.evaluate(()=>window.roomCI91.batchAudit());}catch(e){report.batchAudit={ok:false,failure:clean(e.message)};}
   try{report.reflectionEdgeAudit=await page.evaluate(()=>window.roomCI91.reflectionEdgeAudit());}catch(e){report.reflectionEdgeAudit={ok:false,failure:clean(e.message)};}
  }
  if(report.bakeCompleted&&version==='candidate'&&Number(candidateStage.replace('stage',''))>=24){
   try{
    await page.evaluate(()=>{window.roomCI91.continuousProfile(true);window.roomCI91.view([0,1.5,1.85],[0,2.4,-1]);});
    await page.waitForFunction(()=>{const q=window.roomCI91.shadowCoverage();return q.dispatch?.active>0&&q.dispatch?.dirty===0&&q.passes?.passes?.shadows?.calls===0;},null,{timeout:90000});
    const still=await page.evaluate(()=>window.roomCI91.shadowCoverage()),pans=[];
    for(const target of [[-1.6,2.45,-1],[1.6,2.45,-1],[0,2.45,-1]]){
     const frame=await page.evaluate(t=>{const f=window.roomCI91.frame();window.roomCI91.view([0,1.5,1.85],t);return f;},target);
     await page.waitForFunction(f=>window.roomCI91.frame()>f,frame,{timeout:90000});
     pans.push(await page.evaluate(()=>window.roomCI91.shadowCoverage()));
    }
    report.continuousAudit={still,pans,ok:still.inside&&still.dayActive&&still.corners.length===8&&pans.every(q=>q.dispatch?.dirty===0&&q.passes?.passes?.shadows?.calls===0&&q.inside&&JSON.stringify(q.corners)===JSON.stringify(still.corners))};
   }catch(e){report.continuousAudit={ok:false,failure:clean(e.message)};}finally{await page.evaluate(()=>window.roomCI91.continuousProfile(false));}
  }
  if(report.bakeCompleted&&version==='candidate'&&Number(candidateStage.replace('stage',''))>=28){
   try{report.worldContactAudit=await page.evaluate(()=>window.roomCI91.worldContactAudit());}catch(e){report.worldContactAudit={ok:false,failure:clean(e.message)};}
  }
  report.final=await page.evaluate(()=>window.roomCI91.status());
  if(version==='candidate'&&Number(candidateStage.replace('stage',''))>=5&&report.bakeCompleted){
   try{
    if(Number(candidateStage.replace('stage',''))>=8){
     if(!report.final.persist?.ok)throw Error('Complete cache persistence not confirmed: '+JSON.stringify(report.final.persist));
    }else{
     await page.waitForFunction(()=>{try{if(localStorage.getItem('room.completeGI91.v1'))return true;}catch{}return new Promise(resolve=>{const r=indexedDB.open('room-gi-88',1);r.onerror=()=>resolve(false);r.onsuccess=()=>{try{const db=r.result,tx=db.transaction('entries'),q=tx.objectStore('entries').getAllKeys();q.onerror=()=>{db.close();resolve(false);};q.onsuccess=()=>{const found=q.result.some(k=>String(k).startsWith('room.completeGI91.v1|'));db.close();resolve(found);};}catch{r.result.close();resolve(false);}};});},null,{timeout:30000});
    }
    const warm=performance.now();await page.reload({waitUntil:'domcontentloaded',timeout:60000});
    await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid,null,{timeout:180000});
    report.warm={elapsedIncludingLaunchMs:Math.round(performance.now()-warm),status:await page.evaluate(()=>window.roomCI91.status())};
   }catch(e){report.warm={failure:clean(e.message)};}
  }

  report.errText=clean(await page.locator('#err').textContent());
  report.materialAuditPass=report.bakeCompleted&&report.materialAudit?.pixels>100&&report.materialAudit?.profileCount>0&&report.materialAudit?.albedo?.mean>.05&&report.materialAudit?.lit?.mean>.02&&report.materialAudit?.lit?.nearBlack<.05&&Number.isFinite(report.materialAudit?.indirect?.mean);
  const lighting=report.sourceAudit?.modes;
  report.sourceAuditPass=!!(report.sourceAudit?.pixels>1000&&lighting&&lighting.off.lamp<.001&&lighting.off.sun<.001&&lighting.lamp.lamp>1&&lighting.lamp.sun<.001&&lighting.lamp.lampShadow&&lighting.noon.sun>.01&&lighting.noon.lamp<.001&&lighting.noon.sunShadow&&(lighting.noon.analyticWindowReady===undefined?lighting.noon.windowShadows>0:(lighting.noon.analyticWindowReady>.98&&lighting.noon.windowProxyFade<.001&&lighting.noon.window<.001&&lighting.noon.windowShadows===0&&lighting.noon.apertureContribution?.positive>50&&lighting.noon.apertureMotion?.changedVisibilityNodes>0&&lighting.noon.apertureMotion?.changedPixels>20&&lighting.noon.apertureMotion?.positive>10))&&lighting.lamp.sourceContribution?.positive>50&&lighting.noon.sourceContribution?.positive>50&&lighting.lamp.rack?.darkerPixels>20&&(lighting.noon.analyticWindowReady===undefined?lighting.noon.rack?.darkerPixels>20:((lighting.noon.rack?.darkerPixels>20||(lighting.noon.rackSolarPath?.minY>2.65&&lighting.noon.rack?.darkerPixels===0))&&lighting.winter?.sunShadow&&lighting.winter?.receiverSolarContribution?.positive>50&&lighting.winter?.rack?.darkerPixels>20))&&lighting.lamp.indirect.mean>lighting.off.indirect.mean+.001&&lighting.noon.indirect.mean>lighting.off.indirect.mean+.001&&report.sourceAudit.angleDifference?.changed>50);
  report.wholeSceneShadowEvidence=lighting?{rackLamp:lighting.lamp.rackBars, rackDay:lighting.noon.rackBars,rackDayRear:lighting.noon.rackBarsRear,rackDayWall:lighting.noon.rackBarsWall,rackWinter:lighting.winter?.rackBars,rackWinterRear:lighting.winter?.rackBarsRear,rackWinterWall:lighting.winter?.rackBarsWall, furniture:lighting.lamp.furniture,windowFixtures:(lighting.winter?.windowFixtures&&Object.values(lighting.winter.windowFixtures).some(v=>v.darkerPixels>20))?lighting.winter.windowFixtures:lighting.noon.windowFixtures}:null;
  const shadow=report.wholeSceneShadowEvidence;
  report.wholeSceneShadowPass=!!(shadow&&shadow.rackLamp?.casters>0&&shadow.rackDay?.casters>0&&Math.max(shadow.rackLamp.darkerPixels||0,shadow.rackDay.darkerPixels||0)>10&&Object.keys(shadow.furniture||{}).length===5&&Object.values(shadow.furniture).filter(v=>v.darkerPixels>20).length>=4&&Object.keys(shadow.windowFixtures||{}).length===2&&Object.values(shadow.windowFixtures).some(v=>v.darkerPixels>20));
  report.dayThinPass=!!([shadow?.rackDay,shadow?.rackDayRear,shadow?.rackDayWall,shadow?.rackWinter,shadow?.rackWinterRear,shadow?.rackWinterWall].some(v=>v?.casters===28&&v.darkerPixels>10&&v.peakShadow>.008));
  report.plainAuditPass=report.plainUpholsteryAudit?.pixels>100&&report.plainUpholsteryAudit?.albedo?.mean>.030&&report.plainUpholsteryAudit?.lit?.nearBlack<.13;
  report.rackShadowEvidence=report.rackShadowAudit?.darkerPixels>0&&report.rackShadowAudit?.peakShadow>0.008;
  report.ok=report.materialAuditPass&&report.rackShadowEvidence&&report.views.length===2&&!report.errText&&!pageErrors.length&&!(report.final.gpu?.shaderErrors>0)&&!report.final.gpu?.contextLost;
  if(version==='candidate'&&Number(candidateStage.replace('stage',''))>=5&&report.bakeCompleted)report.warmCachePass=!!report.warm?.status?.fastCache?.hit&&!report.warm?.status?.gpu?.contextLost&&report.warm?.status?.gpu?.shaderErrors===0;
 }catch(e){report.ok=false;report.failure=clean(e.message);try{report.errText=clean(await page.locator('#err').textContent({timeout:2000}));}catch{}}
 // Keep only non-sensitive diagnostics. Never upload screenshots or full scene.
 console.log(JSON.stringify({version,ok:report.ok,sourceAuditPass:report.sourceAuditPass,plainAuditPass:report.plainAuditPass,wholeSceneShadowPass:report.wholeSceneShadowPass,depthCachePass:report.depthCacheAudit?.ok,dayThinPass:report.dayThinPass,sourceFailure:report.sourceAudit?.failure,firstPaintMs:report.firstPaintMs,bakeCompleted:report.bakeCompleted,errors:errors.slice(0,12),shaderErrors:report.final?.gpu?.shaderErrors,roomMeshes:report.initial?.mesh,rackCasters:report.initial?.rackCasters,viewPerf:report.views.map(v=>[v.name,v.status.perf?.fps])}));
 results.push(report);await context.close();
}
let mobilePost=null;
if(Number(candidateStage.replace('stage',''))>=17){
 const c=await browser.newContext({viewport:{width:720,height:480},deviceScaleFactor:2,isMobile:true,hasTouch:true});const page=await c.newPage(),errors=[];page.on('pageerror',e=>errors.push(clean(e.message)));page.on('console',m=>{if(m.type()==='error')errors.push(clean(m.text()));});
 try{await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());await page.goto(base+'/candidate/qa.html',{waitUntil:'domcontentloaded',timeout:60000});
  await page.waitForFunction(()=>window.roomRenderPasses894?.hdr&&window.roomRenderPasses894.outputRatio>window.roomRenderPasses894.ratio,null,{timeout:150000});
  const st=await page.evaluate(()=>window.roomCI91.status());mobilePost={sceneRatio:st.passes?.ratio,outputRatio:st.passes?.outputRatio,hdr:st.passes?.hdr,gpu:st.gpu,errors,ok:st.passes?.hdr===true&&Math.abs(st.passes.ratio-.5)<.001&&Math.abs(st.passes.outputRatio-.75)<.001&&st.gpu?.shaderErrors===0&&!st.gpu?.contextLost&&!errors.length};
 }catch(e){mobilePost={ok:false,failure:clean(e.message),errors};}finally{await c.close();}
 console.log(JSON.stringify({mobilePost}));
}
await browser.close();await new Promise(r=>server.close(r));
await fs.writeFile(path.join(root,'report.json'),JSON.stringify({candidateStage,baselineStage:Number(candidateStage.replace('stage',''))>=23?'stage22':Number(candidateStage.replace('stage',''))>=13?'stage12':'9.0',versions,mobilePost,scope:'Desktop Chromium software Vulkan/SwiftShader; reduced fixed QA settings, not physical Android FPS',results},null,2));
if((Number(candidateStage.replace("stage",""))>=17&&mobilePost?.ok!==true)||results.some(r=>!r.ok||!r.bakeCompleted||(r.version==="candidate"&&Number(candidateStage.replace("stage",""))>=14&&(!r.sourceAuditPass||!r.plainAuditPass||(Number(candidateStage.replace("stage",""))>=16&&(!r.wholeSceneShadowPass||r.final?.pointKernel!==true))||(Number(candidateStage.replace("stage",""))>=19&&r.depthCacheAudit?.ok!==true)||(Number(candidateStage.replace("stage",""))>=20&&r.final?.visibilityTransfer?.transferred!==true)||(Number(candidateStage.replace("stage",""))>=21&&!r.dayThinPass))))||(Number(candidateStage.replace("stage",""))>=5&&results.find(r=>r.version==="candidate")?.warmCachePass!==true))process.exitCode=1;

if(Number(candidateStage.replace('stage',''))>=23&&results.some(x=>x.version==='candidate'&&(!x.batchAudit?.ok||!x.reflectionEdgeAudit?.ok)))process.exitCode=1;

if(Number(candidateStage.replace('stage',''))>=24&&results.some(x=>x.version==='candidate'&&!x.continuousAudit?.ok))process.exitCode=1;

if(Number(candidateStage.replace('stage',''))>=28&&results.some(x=>x.version==='candidate'&&!x.worldContactAudit?.ok))process.exitCode=1;
