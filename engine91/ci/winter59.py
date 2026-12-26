from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import hashlib,json,time,base64,traceback,os
out=Path('.room91qa/winter-report')
out.mkdir(parents=True,exist_ok=True)
candidate=Path('.room91qa/candidate')
raw=(candidate/'room.html').read_bytes()
assets={str(p.relative_to(candidate)):p.read_bytes() for p in (candidate/'three').rglob('*.js')}
seed=None
apk_path=os.environ.get('QA_APK')
if apk_path:
 apk=Path(apk_path)
 assert hashlib.sha256(apk.read_bytes()).hexdigest()=='0324ae1489e4fe5e53a991fe470cee2404be35fdec8ecffa48ac77078f27b9f4','invalid exact APK'
 with ZipFile(apk) as z:
  assert z.read('assets/room.html')==raw,'reconstructed source differs from exact APK'
  seed_bytes=z.read('assets/gi-seed91.json')
  assert hashlib.sha256(seed_bytes).hexdigest()=='2d6024c061621d40e3a3d154351612802d7db4101d0a3302e9209f6bbbe5baf7','invalid exact seed'
  seed=json.loads(seed_bytes)
sha=hashlib.sha256(raw).hexdigest();assert sha=='66e1a4dfd93e1a8c844e21084df781a4dd85e8c9f69a0c8c679fb63b84b79958'
source=raw.decode()
hook=r'''
window.qaFixedWeather129=true;
window.qaWinter129={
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
 ready(){return daylightReady832.value>.98&&window.roomGICacheAudit64().dayValid;},
 audit(){
  const setUI=(id,val)=>{const e=document.getElementById(id);e.value=String(val);e.dispatchEvent(new Event('input',{bubbles:true}));};
  auto361=false;setUI('season362',355);setUI('hour361',720);setUI('moon362',0);if(on)document.querySelector('#light').click();if(tvOn292)document.querySelector('#tv').click();gfx610.clockEnergy=0;clockLight324.intensity=0;
  for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}
  scene.updateMatrixWorld(true);
  const old=day.intensity,hidden=[[yard269,yard269.visible],[skyDome820,skyDome820.visible]],bg=scene.background;let source,restored,casters;
  try{for(const [o] of hidden)o.visible=false;scene.background=new T.Color(0);
   source=window.qaWinter129.rackShadowAudit('rackBarsWall',true);restored=day.intensity;casters=window.qaWinter129.rackShadowAudit('rackBarsWall',false);
  }finally{for(const [o,v] of hidden)o.visible=v;scene.background=bg;}
  return {season:season362,hour:hour361,oldSun:old,restored,castShadow:day.castShadow,window:window.roomDayShadow89,source,casters,gpu:window.roomGPUHealth42(),seed:window.roomGISeed104};
 }
};
'''
def replace(a,b):
 global source
 assert source.count(a)==1,a
 source=source.replace(a,b)
replace('start277().catch(e=>',hook+'\nstart277().catch(e=>')
replace('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;')
replace('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA: actual first draws link used programs, skip unrelated whole-scene warmup */')
replace('reflections350(t);render368();','reflections350(t);if(!window.qaFixedWeather129)render368();')
report={'sha':sha,'errors':[],'diagnostic':'exact stage59 reconstructed source and optional verified APK seed, default graphics, QA-only fixed weather clock, physical winter source and caster isolation on same actual ray-projected receiver; idle redraw suppressed'}
print('sha',sha,flush=True)
def write(): (out/'report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 p=b.new_page(viewport={'width':640,'height':360},device_scale_factor=1)
 p.on('pageerror',lambda e:(report['errors'].append(str(e)),print('PAGEERROR',e,flush=True)))
 p.on('console',lambda m:(report['errors'].append(m.text[:500]),print('ERROR',m.text[:500],flush=True)) if m.type=='error' else None)
 if seed is not None:p.add_init_script('window.roomGITestSeed104='+json.dumps(seed,separators=(',',':'))+';')
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=source,content_type='text/html')
  elif u=='gi-seed91.json' and seed is not None:route.fulfill(body=json.dumps(seed,separators=(',',':')),content_type='application/json')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 p.route('http://room.qa/**',serve)
 try:
  p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=180000);print('DOM',flush=True)
  p.wait_for_function('window.qaWinter129',timeout=180000)
  for j in range(120):
   q=p.evaluate('()=>({ready:qaWinter129.ready(),seed:window.roomGISeed104,progress:window.roomLightingProgress800})'); print('ready',json.dumps(q),flush=True)
   if q['ready']:report['initialSeed']=q.get('seed');break
   p.wait_for_timeout(5000)
  else:raise RuntimeError('timed out seed/daylight')
  report['result']=p.evaluate('()=>qaWinter129.audit()')
  a=report['result'];report['ok']=not report['errors'] and report['initialSeed']['hit'] and report['initialSeed']['fingerprint']==3831647173 and a['season']==355 and a['hour']==12 and a['oldSun']>.01 and a['oldSun']==a['restored'] and a['castShadow'] and a['source']['positive']>50 and a['casters']['casters']==28 and a['casters']['darkerPixels']>10 and not a['gpu']['shaderErrors']
  print('FINAL',json.dumps(report),flush=True)
 except Exception as e:
  report['failure']=str(e);traceback.print_exc()
 finally:
  write();b.close()
if not report.get('ok'):raise SystemExit(1)
