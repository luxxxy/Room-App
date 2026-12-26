from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import hashlib,json,time,base64,traceback
out=Path('.room91qa/lamp-report')
apk=Path('.room91qa/tested-apk/Room-Engine-9.1-TEST-10.apk')
with ZipFile(apk) as z:
 raw=z.read('assets/room.html')
 seed=json.loads(z.read('assets/gi-seed91.json'))
 assets={n.removeprefix('assets/'):z.read(n) for n in z.namelist() if n.startswith('assets/three/')}
sha=hashlib.sha256(raw).hexdigest();assert sha=='66e1a4dfd93e1a8c844e21084df781a4dd85e8c9f69a0c8c679fb63b84b79958'
source=raw.decode()
# QA-only exact candidate: production source remains untouched.
def repl(a,b):
 global source
 assert source.count(a)==1,a
 source=source.replace(a,b)
repl("const lightKey89=[skyIndex,on,tvOn292,gfx610.lampEnergy,gfx610.tvEnergy,gfx610.clockEnergy].join('|');", "const lightKey89=[skyIndex,on,tvOn292,tvLevel712,clockLevel342,gfx610.lampEnergy,gfx610.tvEnergy,gfx610.clockEnergy].join('|');")
repl("pending356=null;key350='';last350=-Infinity;}if((busy348&&(frameAvg840>34||t-last350<Math.max(8000,gfx610.probeRefresh*1000)))", "pending356=null;key350='';last350=-Infinity;}/* P132: never permanently cache transitional artificial source radiance. Old probe invalidated above; physically weighted fallback remains live. Solar/weather continue naturally. */const tvTarget132=tvOn292?tvLevel712:0,clockTarget132=(.004+.28*T.MathUtils.clamp(loop.clockEnergy324??0,0,1))*clockLevel342*T.MathUtils.clamp(gfx610.clockEnergy/100,0,3);if(lampLevel278!==(on?1:0)||spatial281.tv.value!==tvTarget132||Math.abs(clockTarget132-clockLight324.intensity)>.00001)return;if((busy348&&(frameAvg840>34||t-last350<Math.max(8000,gfx610.probeRefresh*1000)))")
repl("spatial281.tv.value+=((tvOn292?tvLevel712:0)-spatial281.tv.value)*(initial?1:1-Math.exp(-dt*5));", "const tvTarget132=tvOn292?tvLevel712:0;spatial281.tv.value+=(tvTarget132-spatial281.tv.value)*(initial?1:1-Math.exp(-dt*5));if(Math.abs(spatial281.tv.value-tvTarget132)<.00001)spatial281.tv.value=tvTarget132;")
candidateSha=hashlib.sha256(source.encode()).hexdigest();assert candidateSha=='3eb8df05ee69cef9c101cc530ff4889031fa801bb704d441accde5d9605ec167'
hook=r'''
window.qaFixedWeather129=true;
window.qaStability129=(()=>{
 const W=320,H=180;let prior=null,baseline=null,region=null,exposure=null;
 const cam=new T.PerspectiveCamera(60,W/H,.035,30);cam.position.set(-.25,1.50,1.15);cam.lookAt(new T.Vector3(.9,.65,.3));cam.updateMatrixWorld(true);
 const rois={bed:[8,60,60,86],window:[0,43,0,26],carpet:[0,46,120,166],wall:[253,300,0,23],cabinet:[103,133,8,36]};
 function status(){const direction=day.getWorldPosition(new T.Vector3()).sub(day.target.getWorldPosition(new T.Vector3())).normalize(),key=state348()+'|'+curtain.opacity;
 return {hour:hour361,season:season362,auto:auto361,weather:weather363,weatherClock:weatherClock363,cover:cover363,cloud:cloud362,fog:fog364,sky:skyPower,skyColor:skyColor.toArray(),skyIndex,dayWeight:spatial281.day.value,sun:day.intensity,sunDirection:direction.toArray(),sunColor:day.color.toArray(),lamp:light.intensity,on,lampLevel:lampLevel278,lampWeight:spatial281.lampGI.value,tvWeight:spatial281.tvGI.value,tvLevel:spatial281.tv.value,tvTarget:tvOn292?tvLevel712:0,clockLevel:clockLevel342,clockTarget:(.004+.28*T.MathUtils.clamp(loop.clockEnergy324??0,0,1))*clockLevel342*T.MathUtils.clamp(gfx610.clockEnergy/100,0,3),clock:clockLight324.intensity,envLevel:envLevel278,indicator:document.querySelector('#lightProgress800')?.textContent,tv:tvOn292,moon:moonLight371.intensity,window:window.roomDayShadow89,solar:{worker:!!solar118.worker,pending:!!solar118.pending,match:solar118.readyKey===key,blend:!!solar118.blend,dir:solar118.dir?.toArray(),flux:solarFlux118.value.toArray(),field:window.roomSolar118},probe:{enabled:gfx610.probe,active:probeActive355.value,blend:probeBlend356.value,pending:!!pending356,keyMatch:key350.startsWith(signature348+'|'),id:scene.environment?.uuid,secondary:probeSecond356.value?.uuid,local:lighting278.localProbe354===true},exposure:r.toneMappingExposure,meterGain:meterGain331,dayReady:daylightReady832.value,lampReady:lampReady374.value,tvReady:tvReady840.value,blendTarget:!!blendTarget360,gi:window.roomGICacheAudit64(),contact:window.roomContact108(),progress:window.roomLightingProgress800,ddgi:window.roomDDGI115};}
 function ready(){const s=status();return s.hour===12&&s.season===172&&!s.auto&&s.gi.dayValid&&s.gi.artificialValid&&!s.gi.busy&&s.contact.valid&&s.dayReady>.999&&!s.blendTarget&&s.solar.worker&&s.solar.match&&!s.solar.pending&&!s.solar.blend&&s.solar.dir&&s.solar.flux.some(x=>x>0)&&s.probe.active===1&&s.probe.blend===1&&!s.probe.pending&&s.probe.keyMatch;}
 function snapshot(){return {atlas:atlas313.slice(),dir:dirData346.slice(),contact:contactData108.slice(),status:status()};}
 function pixstats(a){const out={};const L=i=>.2126*a[i]+.7152*a[i+1]+.0722*a[i+2];for(const [name,[x0,x1,y0,y1]] of Object.entries({all:[0,W,0,H],...rois})){let n=0,sum=0,min=Infinity,max=0;for(let y=y0;y<y1;y++)for(let x=x0;x<x1;x++){const q=L(4*(x+W*(H-1-y)));sum+=q;min=Math.min(min,q);max=Math.max(max,q);n++;}out[name]={mean:sum/n,min,max,n};}return out;}
 function linear(mode=0){
 const target=new T.WebGLRenderTarget(W,H,{type:T.FloatType,minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:true});target.texture.colorSpace=T.LinearSRGBColorSpace;
 const oldMode=lightView840.value,oldTarget=r.getRenderTarget(),oldAuto=r.shadowMap.autoUpdate,oldTone=r.toneMapping,oldExp=r.toneMappingExposure,hidden=[],lights=[];
 try{scene.traverse(o=>{if(o.isReflector){hidden.push([o,o.visible]);o.visible=false;}if(o.isLight&&o.shadow){lights.push([o,o.shadow.autoUpdate,o.shadow.needsUpdate]);o.shadow.autoUpdate=true;if(o.castShadow)o.shadow.needsUpdate=true;}});
 r.shadowMap.autoUpdate=true;r.shadowMap.needsUpdate=true;lightView840.value=mode;r.toneMapping=T.NoToneMapping;r.toneMappingExposure=exposure;r.setRenderTarget(target);r.clear();r.render(scene,cam);const a=new Float32Array(W*H*4);r.readRenderTargetPixels(target,0,0,W,H,a);return {stats:pixstats(a),pixels:a};
 }finally{for(const [o,v] of hidden)o.visible=v;for(const [l,a,p] of lights){l.shadow.autoUpdate=a;l.shadow.needsUpdate=p||l.castShadow;}r.shadowMap.autoUpdate=oldAuto;r.shadowMap.needsUpdate=true;lightView840.value=oldMode;r.toneMapping=oldTone;r.toneMappingExposure=oldExp;r.setRenderTarget(oldTarget);target.dispose();}
 }
 function screen(){const old={p:camera.position.clone(),q:camera.quaternion.clone(),fov:camera.fov,exp:r.toneMappingExposure};try{camera.position.copy(cam.position);camera.quaternion.copy(cam.quaternion);camera.fov=cam.fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;r.toneMappingExposure=exposure;render368();return r.domElement.toDataURL('image/png').split(',')[1];}finally{camera.position.copy(old.p);camera.quaternion.copy(old.q);camera.fov=old.fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.toneMappingExposure=old.exp;}}
 function roiHits(){const rc=new T.Raycaster(),meshes=[];scene.traverseVisible(o=>{if(o.isMesh&&!o.isReflector&&!o.material?.transparent&&o.material?.isMeshStandardMaterial)meshes.push(o);});return Object.fromEntries(Object.entries(rois).map(([name,[x0,x1,y0,y1]])=>{const x=(x0+x1)/2,y=(y0+y1)/2;rc.setFromCamera(new T.Vector2(2*x/W-1,1-2*y/H),cam);const h=rc.intersectObjects(meshes,false)[0];return [name,{point:h?.point.toArray(),name:h?.object.name}];}));}
 function begin(){if(!ready())throw Error('Source state not settled');exposure=r.toneMappingExposure;prior=snapshot();const hits=roiHits(),data=linear(),png=screen();baseline=data.pixels;return {status:prior.status,roiHits:hits,linear:data.stats,lockedExposure:exposure,png};}
 function move(){const before=state348(),angles=rackWings299.map(a=>a.wing.rotation.x);for(const a of rackWings299)a.open=true;for(let i=0;i<36;i++)animateRack299(.2);scene.updateMatrixWorld(true);updateContact108();r.shadowMap.needsUpdate=true;region=window.roomContact108().dirtyRegion;if(!region)throw Error('Missing local dirty region');const data=linear();return {stateChanged:state348()!==before,before:angles,after:rackWings299.map(a=>a.wing.rotation.x),status:status(),linear:data.stats,lockedExposure:exposure,png:screen(),region};}
 function compare(){if(!ready())throw Error('Final source state not settled');const now=snapshot(),data=linear();const split={inside:{cells:0,visChanged:0,rgbChanged:0,beforeEnergy:0,afterEnergy:0,absEnergy:0},outside:{cells:0,visChanged:0,rgbChanged:0,beforeEnergy:0,afterEnergy:0,absEnergy:0}};const hf=T.DataUtils.fromHalfFloat;
 for(let z=0;z<nz313;z++)for(let y=0;y<ny313;y++)for(let x=0;x<nx313;x++){const p=[-2.5+5*x/(nx313-1),2.65*y/(ny313-1),-3.04+5.9*z/(nz313-1)],inside=p.every((v,k)=>v>=region.lo[k]&&v<=region.hi[k]),q=split[inside?'inside':'outside'],i=4*(x+nx313*(y+ny313*z));q.cells++;if(prior.atlas[i]!==now.atlas[i])q.visChanged++;for(let k=1;k<4;k++){const a=hf(prior.atlas[i+k]),b=hf(now.atlas[i+k]);if(prior.atlas[i+k]!==now.atlas[i+k])q.rgbChanged++;q.beforeEnergy+=a;q.afterEnergy+=b;q.absEnergy+=Math.abs(a-b);}}
 const pixels={};for(const [name,[x0,x1,y0,y1]] of Object.entries({all:[0,W,0,H],...rois})){let diff=0,n=0,a=0,b=0;for(let y=y0;y<y1;y++)for(let x=x0;x<x1;x++){const i=4*(x+W*(H-1-y)),v=.2126*baseline[i]+.7152*baseline[i+1]+.0722*baseline[i+2],w=.2126*data.pixels[i]+.7152*data.pixels[i+1]+.0722*data.pixels[i+2];a+=v;b+=w;diff+=Math.abs(v-w);n++;}pixels[name]={before:a/n,after:b/n,relative:b/Math.max(a,1e-8),absDiff:diff/n};}
 return {status:now.status,split,pixels,lockedExposure:exposure,png:screen()};}
 function aimSwitch(){const old={p:camera.position.clone(),q:camera.quaternion.clone()};try{camera.position.set(-1.65,1.20,1.73);camera.lookAt(switch341.getWorldPosition(new T.Vector3()));camera.updateMatrixWorld(true);const a=select341();if(!a||!/свет/.test(a.label))throw Error('Wall switch not selected '+a?.label);updateAction341(1);action341.click();return {label:a.label,state:on,switchEvent:window.roomSourceSwitch870};}finally{camera.position.copy(old.p);camera.quaternion.copy(old.q);camera.updateMatrixWorld(true);}};
 function capture(){exposure=1;const a=linear(0),d=linear(1),i=linear(2),sp=linear(3),weight=spatial281.lampGI.value;let isolated;try{spatial281.lampGI.value=0;isolated=linear(2);}finally{spatial281.lampGI.value=weight;}return {status:status(),normal:a.stats,direct:d.stats,indirect:i.stats,specular:sp.stats,noLampGI:isolated.stats,probeCaptures:window.qaLampCapture59?.slice(-8)};}
 function actionSource(name){const d=devices342.find(q=>name==='tv'?q.roots.includes(tv):q.roots.some(o=>clockParts342.includes(o)));const a=d.get();a.run();return {label:a.label,status:status()};}
 function setTime(hour){auto361=false;const e=document.getElementById('hour361');e.value=String(hour*60);e.dispatchEvent(new Event('input',{bubbles:true}));}
 function lampsettled(hour,onExpected){const s=status();return s.hour===hour&&s.on===onExpected&&s.lampLevel===Number(onExpected)&&s.dayReady>.999&&s.lampReady>.999&&s.gi.dayValid&&s.gi.artificialValid&&!s.gi.busy&&s.probe.active===1&&s.probe.blend===1&&!s.probe.pending&&s.probe.keyMatch&&((hour===0&&s.sky<.08)||(hour===12&&s.sky>.7));}
 return {status,ready,aimSwitch,capture,setTime,lampsettled,actionSource};})();
'''
def replace(a,b):
 global source
 assert source.count(a)==1,a
 source=source.replace(a,b)
replace('start277().catch(e=>',hook+'\nstart277().catch(e=>')
replace('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;')
replace('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA: actual first draws link used programs, skip unrelated whole-scene warmup */')

replace('reflections350(t);render368();','reflections350(t);if(r.shadowMap.needsUpdate)render368();')
replace('camera350.update(r,scene);next=env350.fromCubemap(cube350.texture);','(window.qaLampCapture59??=[]).push({hour:hour361,on,weight:spatial281.lampGI.value,level:lampLevel278,tv:spatial281.tv.value,tvTarget:tvOn292?tvLevel712:0,clock:clockLight324.intensity,clockTarget:(.004+.28*T.MathUtils.clamp(loop.clockEnergy324??0,0,1))*clockLevel342*T.MathUtils.clamp(gfx610.clockEnergy/100,0,3),time:performance.now(),second:second356});camera350.update(r,scene);next=env350.fromCubemap(cube350.texture);')
report={'sha':sha,'candidateSha':candidateSha,'errors':[],'diagnostic':'exact stage59 APK and seed, default summer noon graphics, QA-only fixed weather clock, actual GI/solar/probe, exposure locked only during measurement; idle redraw suppressed only when no pending shadow refresh; actual PMREM capture telemetry'}
print('sha',sha,flush=True)
def write(): (out/'report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 p=b.new_page(viewport={'width':640,'height':360},device_scale_factor=1)
 p.on('pageerror',lambda e:(report['errors'].append(str(e)),print('PAGEERROR',e,flush=True)))
 p.on('console',lambda m:(report['errors'].append(m.text[:500]),print('ERROR',m.text[:500],flush=True)) if m.type=='error' else None)
 p.add_init_script('window.roomGITestSeed104='+json.dumps(seed,separators=(',',':'))+';')
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=source,content_type='text/html')
  elif u=='gi-seed91.json':route.fulfill(body=json.dumps(seed,separators=(',',':')),content_type='application/json')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 p.route('http://room.qa/**',serve)
 try:
  p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=180000);print('DOM',flush=True)
  p.wait_for_function('window.qaStability129',timeout=180000)
  def wait_ready(label):
   for j in range(120):
    q=p.evaluate('()=>({ready:qaStability129.ready(),status:qaStability129.status(),seed:window.roomGISeed104})');s=q['status'];print(label,json.dumps({'ready':q['ready'],'stage':s['progress']['stage'],'dayReady':s['dayReady'],'dayValid':s['gi']['dayValid'],'busy':s['gi']['busy'],'solar':s['solar']['match'],'solarBlend':s['solar']['blend'],'probe':s['probe'],'sky':s['sky'],'seed':q.get('seed')}),flush=True)
    if q['ready']:return
    p.wait_for_timeout(5000)
   raise RuntimeError('timed out '+label)
  def save(name,method):
   q=p.evaluate('(m)=>qaStability129[m]()',method);(out/(name+'.png')).write_bytes(base64.b64decode(q.pop('png')));report[name]=q;write();print('SAVED',name,flush=True)
  wait_ready('before')
  def settled(hour,expected):
   for j in range(120):
    q=p.evaluate('([h,on])=>({ok:qaStability129.lampsettled(h,on),s:qaStability129.status()})',[hour,expected]);s=q['s'];print('SETTLE',hour,expected,q['ok'],s['lampLevel'],s['lampWeight'],s['probe'],flush=True)
    if q['ok']:return
    p.wait_for_timeout(3000)
   raise RuntimeError('timed out lamp state')
  def save(label):
   report[label]=p.evaluate('()=>qaStability129.capture()');write();print('SAVED',label,flush=True)
  for hour in [12,0]:
   p.evaluate('h=>qaStability129.setTime(h)',hour)
   current=p.evaluate('()=>qaStability129.status().on');settled(hour,current)
   save(str(hour)+'_'+str(current))
   report[str(hour)+'_click']=p.evaluate('()=>qaStability129.aimSwitch()');write();print('CLICK',report[str(hour)+'_click'],flush=True)
   for j in range(4):
    p.wait_for_timeout(200);report[str(hour)+'_transition_'+str(j)]=p.evaluate('()=>qaStability129.status()')
   settled(hour,not current);save(str(hour)+'_'+str(not current))
   report[str(hour)+'_return_click']=p.evaluate('()=>qaStability129.aimSwitch()');settled(hour,current);save(str(hour)+'_returned')
  # Independently trigger the real device action API for TV on/dim/off and clock dim.
  for name in ['tv-on','tv-dim','tv-off','clock-dim']:
   old=p.evaluate('()=>qaStability129.status()');cu=p.evaluate('n=>qaStability129.actionSource(n)',name.split('-')[0]);print('DEVICE',name,cu['label'],flush=True)
   for j in range(120):
    q=p.evaluate('()=>qaStability129.status()')
    if q['probe']['id']!=old['probe']['id'] and q['probe']['blend']==1 and q['probe']['active']==1 and not q['probe']['pending'] and abs(q['clock']-q['clockTarget'])<1e-5 and q['tvLevel']==q['tvTarget']:break
    p.wait_for_timeout(3000)
   else:raise RuntimeError('device settle timed out '+name)
   report[name]={'action':cu,'settled':q,'probeCaptures':p.evaluate('()=>window.qaLampCapture59.slice(-2)')};write()
  selected=[report[k] for k in ['12_True','12_False','12_returned','0_True','0_False','0_returned','tv-on','tv-dim','tv-off','clock-dim']]
  report['probeCaptureGuard']=all(x['level']==int(x['on']) and x['tv']==x['tvTarget'] and abs(x['clock']-x['clockTarget'])<=1e-5 for q in selected for x in q['probeCaptures'][-2:])
  report['lampZero']=all(report[str(h)+'_False']['status']['lampWeight']==0 and abs(report[str(h)+'_False']['indirect']['all']['mean']-report[str(h)+'_False']['noLampGI']['all']['mean'])<1e-7 for h in [12,0])
  report['ok']=not report['errors'] and report['probeCaptureGuard'] and report['lampZero'] and all(report[str(h)+'_click']['state']!=report[str(h)+'_return_click']['state'] for h in [12,0]);write()
  print('FINAL',report['ok'],report['probeCaptureGuard'],report['lampZero'],flush=True)
 except Exception as e:
  report['failure']=str(e);traceback.print_exc()
 finally:
  write();b.close()
if not report.get('ok'):raise SystemExit(1)
