"""Actual paired stale-radiance detection in one exact fresh room, no image artifacts."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,traceback
root=Path('.room91qa')
base=(root/'candidate/room.html').read_bytes();raw=(root/'reflect-candidate/room.html').read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(base)=='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220'
assert sha(raw)=='d1b2ef55a8a4632ad66f666131c6fc79b51636781dcbd3844e8e1c7bffb199b1'
assets={str(x.relative_to(root/'candidate')):x.read_bytes() for x in (root/'candidate/three').rglob('*.js')}
seedpath=root/'stage78-seed/gi-seed91.json';seed=seedpath.read_bytes() if seedpath.exists() else b'{}'
settings={"scale":50,"sun":256,"lamp":256,"tvShadow":256,"moonShadowSize":256,"mirrorSize":256,"mirrorMSAA":0,"volume":0,"wet":0,"probe":0,"probeSize":32,"probeRefresh":15,"probePairDelay":0,"diagnostics":True,"fpsLimit":30,"adaptive":False}
source=base.decode();i=source.index('function reflections350(t){');j=source.index('function giState611(',i)
legacy=source[i:j].replace('function reflections350(t){','function qaOldReflection139(t){',1)
hook=r"""
window.qaManualRender139=true;window.qaFixedWeather129=true;
const qaNewReflection139=reflections350;
__LEGACY__
window.qaReflection139=(()=>{
 let cube=0,pmrem=0,t=performance.now();
 const cu=T.CubeCamera.prototype.update,pm=T.PMREMGenerator.prototype.fromCubemap;
 T.CubeCamera.prototype.update=function(...args){cube++;return cu.apply(this,args);};
 T.PMREMGenerator.prototype.fromCubemap=function(...args){pmrem++;return pm.apply(this,args);};
 function gui(name,value){const e=gfxInputs610[name];if(e.type==='checkbox')e.checked=!!value;else e.value=String(value);e.dispatchEvent(new Event('change',{bubbles:true}));}
 function hour(h){auto361=false;const e=document.getElementById('hour361');e.value=String(h*60);e.dispatchEvent(new Event('input',{bubbles:true}));}
 function settle(){for(let i=0;i<45;i++){animateRoom(.25);lighting278(.25,true);
  // Advance exactly the actual loop's clock source convergence in this
  // synchronous diagnostic (the normal requestAnimationFrame cannot run).
  const clockTarget60=(.004+.28*T.MathUtils.clamp(loop.clockEnergy324??0,0,1))*clockLevel342*T.MathUtils.clamp(gfx610.clockEnergy/100,0,3);
  clockLight324.intensity+=(clockTarget60-clockLight324.intensity)*(1-Math.exp(-.25*12));
  if(Math.abs(clockTarget60-clockLight324.intensity)<.00001)clockLight324.intensity=clockTarget60;updateClockReturn91();
  }scene.updateMatrixWorld(true);}
 function state(){const fallback=environmentFallback89(),error=[...roomMaterials278].reduce((n,[m,b])=>Math.max(n,Math.abs(m.envMapIntensity-materialEnv611(m,b)*fallback)),0);
  const ct=(.004+.28*T.MathUtils.clamp(loop.clockEnergy324??0,0,1))*clockLevel342*T.MathUtils.clamp(gfx610.clockEnergy/100,0,3);
  const gates={hidden:document.hidden,probe:gfx610.probe,clockDelta:Math.abs(clockLight324.intensity-ct),lampDelta:Math.abs(lampLevel278-(on?1:0)),tvDelta:Math.abs(spatial281.tv.value-(tvOn292?tvLevel712:0)),lastAge:t-last350,shadow:r.shadowMap.needsUpdate,busy:busy348,frameAvg:frameAvg840,probeIdle:gfx610.probeIdle,skyIndex,skyAge:t-(reflections350.skyChanged139??-Infinity),geometryPolled:!!tick348.geometry,geometryAge:t-(tick348.geometryChanged||0)};
  return {gates,cube,pmrem,active:probeActive355.value,blend:probeBlend356.value,key:!!key350,pending:!!pending356,environment:scene.environment?.uuid||null,fallback:scene.environment===fallback350,fallbackError:error,ceilingEnv:ceiling.material.envMapIntensity,hour:hour361,moon:moon362,skyPower,skyTarget:animateRoom.skyTarget139,day:day.intensity,lamp:light.intensity,tv:tvOn292,gi:window.roomGICacheAudit64(),seed:window.roomGISeed104,gpu:window.roomGPUHealth42(),fresh:window.roomReflectionFreshness139(),ready:daylightReady832.value,lampReady:lampReady374.value};}
 function tick(dt){t+=dt;reflections350(t);return state();}
 function view(){camera.position.set(.25,1.48,1.15);camera.lookAt(new T.Vector3(2.05,1.44,-1.7));camera.updateMatrixWorld(true);}
 function actualFrame(){view();r.shadowMap.needsUpdate=true;scene.traverse(o=>{if(o.isLight&&o.shadow&&o.castShadow)o.shadow.needsUpdate=true;});mirrorFrame534++;render368();const c=document.createElement('canvas');c.width=240;c.height=135;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(r.domElement,0,0,240,135);const d=x.getImageData(0,0,240,135).data;let h=2166136261,mean=0;for(let i=0;i<d.length;i+=4){h=Math.imul(h^d[i],16777619)>>>0;h=Math.imul(h^d[i+1],16777619)>>>0;h=Math.imul(h^d[i+2],16777619)>>>0;mean+=.2126*d[i]+.7152*d[i+1]+.0722*d[i+2];}return {hash:h,mean:mean/(240*135),state:state()};}
 function capture(){actualFrame();reflections350.deferSince89=t-3000;r.shadowMap.needsUpdate=false;tick(16000);tick(600);tick(600);return state();}
 function variant(which){reflections350=which==='old'?qaOldReflection139:qaNewReflection139;gui('probe',1);hour(12);if(!on)document.querySelector('#light').click();if(tvOn292)document.querySelector('#tv').click();settle();t=Math.max(t,performance.now());key350='';pending356=null;last350=-Infinity;probeActive355.value=0;probeBlend356.value=0;probeSecond356.value=fallback350;scene.environment=fallback350;lighting278.localProbe354=false;reflections350.lightKey89=undefined;reflections350.geometry139=null;
  const initial=capture(),dayFrame=actualFrame();
  // Real user time control changes while the probe refresh deadline is far
  // away. Old local probe must not remain active through the changed source.
  hour(10);animateRoom(.05);lighting278(.05,false);const timeImmediate=tick(100);
  settle();const settled=capture(),morningFrame=actualFrame();
  hour(0);settle();capture();const nightFrame=actualFrame();const beforeMoon=state();
  // Moon phase is an actual astronomical source control, omitted from the old key.
  const prevMoon=moon362,moonInput=document.querySelector('#moon362');
  moonInput.value=String(prevMoon===1?.2:1);moonInput.dispatchEvent(new Event('input',{bubbles:true}));animateRoom(.05);lighting278(.05,false);
  const moonImmediate=tick(100);settle();const moonSettled=capture();moonInput.value=String(prevMoon);moonInput.dispatchEvent(new Event('input',{bubbles:true}));settle();capture();
  const preFov=state(),fov=gfx610.fov;gui('fov',fov===70?75:70);tick(16000);const postFov=state();gui('fov',fov);const preRate=state();gui('mirrorRate',gfx610.mirrorRate===20?30:20);gui('probeRefresh',10);tick(16000);const postRate=state();gui('probeRefresh',15);
  // Real curtain toggle and actual animated state. Poll exact geometry once;
  // after its stable debounce, a current controller must drop the stale cube.
  last350=t; // diagnostic: same probe is still inside its real refresh interval
  const preGeometry=state(),initialTulle=tulleOpen342;devices342[0].get().run();for(let i=0;i<90;i++)animate342(.15);scene.updateMatrixWorld(true);
  t+=400;tick348(t);const geometryImmediate=tick(600);
  if(tulleOpen342!==initialTulle)devices342[0].get().run();for(let i=0;i<90;i++)animate342(.15);scene.updateMatrixWorld(true);t+=400;tick348(t);
  gui('probe',0);return {initial,dayFrame,timeImmediate,settled,morningFrame,nightFrame,beforeMoon,moonImmediate,moonSettled,preFov,postFov,preRate,postRate,preGeometry,geometryImmediate};
 }
 function prepare(){hour(12);if(!on)document.querySelector('#light').click();if(tvOn292)document.querySelector('#tv').click();settle();}
 return {state,prepare,variant};
})();
""".replace('__LEGACY__',legacy)
s=raw.decode()
for a,b in [('start277().catch(e=>{console.error(e);',hook+'\nstart277().catch(e=>{window.qaStartupError139=String(e.stack||e);console.error(e);'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* actual QA renderer links used programs */'),('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('reflections350(t);render368();','if(!window.qaManualRender139){reflections350(t);render368();}')]:
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
report={'baseSHA':sha(base),'candidateSHA':sha(raw),'errors':[],'warnings':[],'variants':{}}
def write():(root/'reflection139-report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 br=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 page=br.new_page(viewport={'width':480,'height':270},device_scale_factor=1)
 page.add_init_script('localStorage.setItem("room.graphics610",'+json.dumps(json.dumps(settings))+');window.roomGITestSeed104='+seed.decode()+';')
 page.on('pageerror',lambda e:report['errors'].append(str(e)[:1000]))
 page.on('console',lambda m:report['errors'].append(m.text[:1000]) if m.type=='error' else report['warnings'].append(m.text[:500]) if m.type=='warning' else None)
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=s,content_type='text/html')
  elif u=='gi-seed91.json':route.fulfill(body=seed,content_type='application/json')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 page.route('http://room.qa/**',serve)
 try:
  page.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=240000)
  page.wait_for_function('window.qaReflection139||window.qaStartupError139',timeout=240000)
  page.evaluate('()=>qaReflection139.prepare()')
  for i in range(340):
   err=page.evaluate('()=>window.qaStartupError139||null')
   if err:raise RuntimeError('Actual startup: '+err)
   st=page.evaluate('()=>qaReflection139.state()');g=st['gi']
   if g['dayValid'] and g['artificialValid'] and not g['busy'] and st['ready']>.98 and st['lampReady']>.98:break
   if i%10==0:print('WAIT',i,json.dumps(st),flush=True)
   page.wait_for_timeout(5000)
  else:raise RuntimeError('fresh GI readiness timeout')
  report['initial']=st;write()
  for v in ['old','new']:
   q=page.evaluate('(v)=>qaReflection139.variant(v)',v);report['variants'][v]=q;write()
   print('VARIANT',v,{k:{z:q[k][z] for z in ['cube','pmrem','active','blend','hour','moon','fallback','fallbackError','gates']} for k in ['initial','timeImmediate','settled','moonImmediate','moonSettled','postFov','postRate','geometryImmediate']},flush=True)
  a=report['variants']['new'];b=report['variants']['old']
  report['negativeControl']=b['initial']['active']==b['initial']['blend']==1 and b['timeImmediate']['active']==1 and b['timeImmediate']['gates']['skyIndex']==b['initial']['gates']['skyIndex'] and b['moonImmediate']['active']==1 and b['geometryImmediate']['active']==1
  report['timePass']=a['initial']['active']==a['initial']['blend']==1 and a['timeImmediate']['active']==0 and a['timeImmediate']['fallback'] and a['timeImmediate']['fallbackError']<1e-6 and a['settled']['active']==a['settled']['blend']==1 and a['settled']['cube']>=a['initial']['cube']+2 and a['dayFrame']['hash']!=a['morningFrame']['hash']
  report['moonPass']=a['moonImmediate']['active']==0 and a['moonImmediate']['fallback'] and a['moonSettled']['active']==a['moonSettled']['blend']==1 and a['moonSettled']['cube']>=a['beforeMoon']['cube']+2
  report['geometryPass']=a['preGeometry']['active']==1 and a['geometryImmediate']['fresh']['geometryInvalidations']>a['preGeometry']['fresh']['geometryInvalidations'] and (a['geometryImmediate']['fallback'] or (a['geometryImmediate']['environment']!=a['preGeometry']['environment'] and a['geometryImmediate']['blend']==0))
  report['reusePass']=a['postFov']['cube']==a['preFov']['cube'] and a['postRate']['cube']==a['preRate']['cube']
  report['gpuPass']=all(not q[k]['gpu']['shaderErrors'] and not q[k]['gpu']['contextLost'] for q in report['variants'].values() for k in ['initial','timeImmediate','settled','moonImmediate','moonSettled','geometryImmediate'])
  report['ok']=all(report[k] for k in ['negativeControl','timePass','moonPass','geometryPass','reusePass','gpuPass']) and not report['errors']
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();br.close()
print('FINAL',json.dumps({k:report.get(k) for k in ['ok','negativeControl','timePass','moonPass','geometryPass','reusePass','gpuPass','failure','errors']}),flush=True)
if not report.get('ok'):raise SystemExit(1)
