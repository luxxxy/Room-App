from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import hashlib,json,time,base64,traceback,os
out=Path('.room91qa/stability-report')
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
window.qaStability129=(()=>{
 const W=480,H=270;let prior=null,baseline=null,region=null,exposure=null;
 const cam=new T.PerspectiveCamera(60,W/H,.035,30);cam.position.set(-.25,1.50,1.15);cam.lookAt(new T.Vector3(.9,.65,.3));cam.updateMatrixWorld(true);
 const rois={bed:[12,90,90,130],window:[0,65,0,40],carpet:[0,70,180,250],wall:[380,450,0,35],cabinet:[155,200,12,55]};
 function status(){const direction=day.getWorldPosition(new T.Vector3()).sub(day.target.getWorldPosition(new T.Vector3())).normalize(),key=state348()+'|'+curtain.opacity;
 return {hour:hour361,season:season362,auto:auto361,weather:weather363,weatherClock:weatherClock363,cover:cover363,cloud:cloud362,fog:fog364,sky:skyPower,skyColor:skyColor.toArray(),skyIndex,dayWeight:spatial281.day.value,sun:day.intensity,sunDirection:direction.toArray(),sunColor:day.color.toArray(),lamp:light.intensity,tv:tvOn292,moon:moonLight371.intensity,window:window.roomDayShadow89,solar:{worker:!!solar118.worker,pending:!!solar118.pending,match:solar118.readyKey===key,blend:!!solar118.blend,dir:solar118.dir?.toArray(),flux:solarFlux118.value.toArray(),field:window.roomSolar118},probe:{enabled:gfx610.probe,active:probeActive355.value,blend:probeBlend356.value,pending:!!pending356,keyMatch:key350.startsWith(signature348+'|'),id:scene.environment?.uuid,secondary:probeSecond356.value?.uuid,local:lighting278.localProbe354===true},exposure:r.toneMappingExposure,meterGain:meterGain331,dayReady:daylightReady832.value,lampReady:lampReady374.value,tvReady:tvReady840.value,blendTarget:!!blendTarget360,gi:window.roomGICacheAudit64(),contact:window.roomContact108(),progress:window.roomLightingProgress800,ddgi:window.roomDDGI115};}
 function ready(){const s=status();return s.hour===12&&s.season===172&&!s.auto&&s.gi.dayValid&&s.gi.artificialValid&&!s.gi.busy&&s.contact.valid&&s.dayReady>.999&&!s.blendTarget&&s.solar.worker&&s.solar.match&&!s.solar.pending&&!s.solar.blend&&s.solar.dir&&s.solar.flux.some(x=>x>0)&&s.probe.active===1&&s.probe.blend===1&&!s.probe.pending&&s.probe.keyMatch;}
 function snapshot(){return {atlas:atlas313.slice(),dir:dirData346.slice(),contact:contactData108.slice(),status:status()};}
 function pixstats(a){const out={};const L=i=>.2126*a[i]+.7152*a[i+1]+.0722*a[i+2];for(const [name,[x0,x1,y0,y1]] of Object.entries({all:[0,W,0,H],...rois})){let n=0,sum=0,min=Infinity,max=0;for(let y=y0;y<y1;y++)for(let x=x0;x<x1;x++){const q=L(4*(x+W*(H-1-y)));sum+=q;min=Math.min(min,q);max=Math.max(max,q);n++;}out[name]={mean:sum/n,min,max,n};}return out;}
 function linear(){
 const target=new T.WebGLRenderTarget(W,H,{type:T.FloatType,minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:true});target.texture.colorSpace=T.LinearSRGBColorSpace;
 const oldMode=lightView840.value,oldTarget=r.getRenderTarget(),oldAuto=r.shadowMap.autoUpdate,oldTone=r.toneMapping,oldExp=r.toneMappingExposure,hidden=[],lights=[];
 try{scene.traverse(o=>{if(o.isReflector){hidden.push([o,o.visible]);o.visible=false;}if(o.isLight&&o.shadow){lights.push([o,o.shadow.autoUpdate,o.shadow.needsUpdate]);o.shadow.autoUpdate=true;if(o.castShadow)o.shadow.needsUpdate=true;}});
 r.shadowMap.autoUpdate=true;r.shadowMap.needsUpdate=true;lightView840.value=0;r.toneMapping=T.NoToneMapping;r.toneMappingExposure=exposure;r.setRenderTarget(target);r.clear();r.render(scene,cam);const a=new Float32Array(W*H*4);r.readRenderTargetPixels(target,0,0,W,H,a);return {stats:pixstats(a),pixels:a};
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
 return {status,ready,begin,move,compare};})();
'''
def replace(a,b):
 global source
 assert source.count(a)==1,a
 source=source.replace(a,b)
replace('start277().catch(e=>',hook+'\nstart277().catch(e=>')
replace('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;')
replace('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA: actual first draws link used programs, skip unrelated whole-scene warmup */')
replace('reflections350(t);render368();','reflections350(t);if(!window.qaFixedWeather129)render368();')
report={'sha':sha,'errors':[],'diagnostic':'exact stage59 reconstructed source and optional verified APK seed, default summer noon graphics, QA-only fixed weather clock, actual GI/solar/probe, exposure locked only during measurement; idle redraw suppressed'}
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
  p.wait_for_function('window.qaStability129',timeout=180000)
  def wait_ready(label):
   for j in range(120):
    q=p.evaluate('()=>({ready:qaStability129.ready(),status:qaStability129.status(),seed:window.roomGISeed104})');s=q['status'];print(label,json.dumps({'ready':q['ready'],'stage':s['progress']['stage'],'dayReady':s['dayReady'],'dayValid':s['gi']['dayValid'],'busy':s['gi']['busy'],'solar':s['solar']['match'],'solarBlend':s['solar']['blend'],'probe':s['probe'],'sky':s['sky'],'seed':q.get('seed')}),flush=True)
    if q['ready']:return
    p.wait_for_timeout(5000)
   raise RuntimeError('timed out '+label)
  def save(name,method):
   q=p.evaluate('(m)=>qaStability129[m]()',method);(out/(name+'.png')).write_bytes(base64.b64decode(q.pop('png')));report[name]=q;write();print('SAVED',name,flush=True)
  wait_ready('before');save('before','begin');save('immediate','move');wait_ready('settled');save('settled','compare')
  a,before=report['before']['status'],report['before'];c,after=report['settled']['status'],report['settled'];report['sourceMatch']={'season':a['season']==c['season'],'hour':a['hour']==c['hour'],'skyRel':c['sky']/a['sky'],'sunRel':c['sun']/a['sun'],'dayWeightRel':c['dayWeight']/a['dayWeight'],'solarFluxRel':[y/max(x,1e-8) for x,y in zip(a['solar']['flux'],c['solar']['flux'])],'exposure':before['lockedExposure']==after['lockedExposure']};report['sourceStable']=all(report['sourceMatch'][k] for k in ('season','hour','exposure')) and all(.99<=report['sourceMatch'][k]<=1.01 for k in ('skyRel','sunRel','dayWeightRel')) and all(.98<=v<=1.02 for v in report['sourceMatch']['solarFluxRel'])
  reg=report['immediate']['region']
  outside_rois=[name for name,hit in before['roiHits'].items() if hit.get('point') and not all(reg['lo'][i]<=hit['point'][i]<=reg['hi'][i] for i in range(3))]
  outer=after['split']['outside']
  report['outsideEnergyRatio']=outer['afterEnergy']/max(1e-8,outer['beforeEnergy'])
  report['outsideRois']=outside_rois
  report['outsideReceiverRetained']=len(outside_rois)>=2 and all(.85<=after['pixels'][name]['relative']<=1.15 for name in outside_rois)
  report['stabilityPass']=report['sourceStable'] and .9<=report['outsideEnergyRatio']<=1.1 and report['outsideReceiverRetained']
  report['ok']=not report['errors'] and report['immediate']['stateChanged'] and c['gi']['dayValid'] and report['stabilityPass']
  print('FINAL',json.dumps({'sourceMatch':report['sourceMatch'],'split':after['split'],'pixels':after['pixels'],'errors':report['errors'],'outsideRois':outside_rois,'outsideEnergyRatio':report['outsideEnergyRatio'],'stabilityPass':report['stabilityPass']}),flush=True)
 except Exception as e:
  report['failure']=str(e);traceback.print_exc()
 finally:
  write();b.close()
if not report.get('ok'):raise SystemExit(1)
