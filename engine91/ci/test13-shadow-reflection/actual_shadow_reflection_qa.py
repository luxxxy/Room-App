"""Actual room renderer stage77/78 QA, exact stage74 compatible seed.
Separate fixed-pose shadow and real reflection-controller checks. Numeric
reports and private encrypted frames; software timings not phone FPS.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageStat
import hashlib,json,base64,traceback,os
root=Path('.room91qa');base=(root/'candidate/room.html').read_bytes();mode=os.environ['QA_MODE'];assert mode in ('shadow','reflection')
candidate=(root/'codex-candidates/stage77/room.html' if mode=='shadow' else root/'codex-candidates/stage78-ceiling-guard.html').read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(base)=='3088ea3a5024995482a443291a63a9bfc11d703f47833a684f316bc8453d2e1a'
assert sha(candidate)==('ab23ac47d155faaaf7d9800513c158473c30501a6d3a1987fe14290f8b9f6f1a' if mode=='shadow' else '4dea0c2190131501c01c0c591911a8af41dde3054c7481943a81d0013e1a8f6c')
seed_bytes=(root/'exact-seed/gi-seed91.json').read_bytes();assert sha(seed_bytes)=='c09a48e50a50a003ff3c42cb1d1e21920c1f091e314eda1dc26c3d9fddb5990c';seed=json.loads(seed_bytes)
assets={str(p.relative_to(root/'candidate')):p.read_bytes() for p in (root/'candidate/three').rglob('*.js')}
out=root/f'codex-{mode}-visuals';out.mkdir(parents=True,exist_ok=True)
settings={"scale":50,"sun":512,"lamp":256,"tvShadow":256,"moonShadowSize":256,"mirrorSize":0 if mode=='shadow' else 256,"mirrorMSAA":0,"volume":0,"wet":0,"probe":0 if mode=='shadow' else 1,"probeSize":32,"probeRefresh":1,"probePairDelay":0,"diagnostics":True,"fpsLimit":30,"adaptive":False}
hook=r"""
window.qaManualRender137=true;window.qaFixedWeather129=true;
window.qaCodex137=(()=>{
 const haveFan=typeof fanShadow77==='function',haveReflection=typeof probeGeometry78==='function';
 let cubeCalls=0,pmremCalls=0,probeTickTime=performance.now();
 const cu=T.CubeCamera.prototype.update,pm=T.PMREMGenerator.prototype.fromCubemap;
 T.CubeCamera.prototype.update=function(...args){cubeCalls++;return cu.apply(this,args);};
 T.PMREMGenerator.prototype.fromCubemap=function(...args){pmremCalls++;return pm.apply(this,args);};
 function setMode(mode){const e=document.getElementById('hour361');auto361=false;e.value=mode==='shadow'?'0':'720';e.dispatchEvent(new Event('input',{bubbles:true}));const wantLamp=mode==='shadow',wantTV=mode==='shadow';if(on!==wantLamp)document.querySelector('#light').click();if(tvOn292!==wantTV)document.querySelector('#tv').click();r.shadowMap.needsUpdate=true;}
 function stableSource(){const ct=(.004+.28*T.MathUtils.clamp(loop.clockEnergy324??0,0,1))*clockLevel342*T.MathUtils.clamp(gfx610.clockEnergy/100,0,3);return {lamp:lampLevel278===(on?1:0),tv:spatial281.tv.value===(tvOn292?tvLevel712:0),clock:Math.abs(clockLight324.intensity-ct)<.00001};}
 function status(){return {build:window.roomEngineBuild,seed:window.roomGISeed104,gi:window.roomGI870,cache:window.roomGICacheAudit64(),ready:daylightReady832.value,lampReady:lampReady374.value,source:{hour:hour361,day:day.intensity,lamp:light.intensity,tv:tvOn292,stable:stableSource()},gpu:window.roomGPUHealth42(),profile:window.roomGraphicsAudit124(),probe:{active:probeActive355.value,blend:probeBlend356.value,key:!!key350,pending:!!pending356,cubeCalls,pmremCalls,revision:reflectionRevision91,fov:camera.fov,ceilingEnv:ceiling.material.envMapIntensity}};}
 function setView(kind){if(kind==='shadow'){camera.position.set(.9,1.43,.2);camera.lookAt(new T.Vector3(1.84,1.24,-.74));camera.fov=55;}else{camera.position.set(.25,1.48,1.15);camera.lookAt(new T.Vector3(2.05,1.44,-1.7));camera.fov=gfx610.fov;}camera.updateProjectionMatrix();camera.updateMatrixWorld(true);}
 function lights(){if(!loop.shadowCache812){loop.shadowCache812=[];scene.traverse(o=>{if(o.isLight&&o.shadow){o.shadow.autoUpdate=false;loop.shadowCache812.push(o);}});}return loop.shadowCache812.filter(l=>l.castShadow);}
 function label(l){return l===day?'sun':l===moonLight371?'moon':l===light?'lamp':tvLights292.includes(l)?'tv-'+(tvLights292.indexOf(l)+1):windowDiffuse309.includes(l)?'window-'+(windowDiffuse309.indexOf(l)+1):l.name||l.type;}
 function digest(l){const m=l.shadow.map;if(!m)return null;const p=new Uint8Array(m.width*m.height*4);r.readRenderTargetPixels(m,0,0,m.width,m.height,p);let h=2166136261;for(let i=0;i<p.length;i++)h=Math.imul(h^p[i],16777619)>>>0;return {hash:h,width:m.width,height:m.height};}
 function fullRequest(){r.shadowMap.needsUpdate=true;}
 function dispatch(){
  // Exact production dispatch snippet inserted by Python from source;
  // no unrelated transform/light changes are made during this fixed-pose test.
  const changed62=0;
  __DISPATCH__
 }
 function fanFrame(request,angle){
  rotor.rotation.z=angle;rotor.updateWorldMatrix(true,true);
  const a=lights(),counts=a.map(()=>0),saved=a.map(l=>l.shadow.updateMatrices);
  for(let i=0;i<a.length;i++){a[i].shadow.needsUpdate=false;a[i].shadow.updateMatrices=function(...args){counts[i]++;return saved[i].apply(this,args);};}
  r.shadowMap.needsUpdate=false;r.shadowMap.autoUpdate=false;
  try{
   if(request==='full')fullRequest();else if(haveFan)fanShadow77();else fullRequest();
   dispatch();const requested=window.roomShadowDispatch91;
   render368();const png=r.domElement.toDataURL('image/png').split(',')[1],maps=a.map((l,i)=>({name:label(l),type:l.type,faces:counts[i],map:digest(l)}));
   return {request,angle,requested,maps,draws:window.roomRenderPasses894?.passes.shadows?.calls||0,total:window.roomRenderPasses894?.totalCalls,png};
  }finally{for(let i=0;i<a.length;i++)a[i].shadow.updateMatrices=saved[i];}
 }
 function fanTest(){
  setView('shadow');const before=fanFrame('full',.10);
  // First request conservatively establishes the parent/shape signature.
  const init=fanFrame('fan',.10),selected=fanFrame('fan',.91),reference=fanFrame('full',.91);
  // Actual geometry support change must trigger full invalidation, not cull.
  const orig=fg.position.x;fg.position.x+=.035;fg.updateWorldMatrix(true,true);
  const moved=fanFrame('fan',.91);fg.position.x=orig;fg.updateWorldMatrix(true,true);
  return {before,init,selected,reference,moved,fan:{children:rotor.children.length,casters:rotor.children.filter(x=>x.castShadow).length},state:status()};
 }
 function gui(name,value){const e=gfxInputs610[name];if(!e)throw Error('Missing actual setting '+name);if(e.type==='checkbox')e.checked=!!value;else e.value=String(value);e.dispatchEvent(new Event('change',{bubbles:true}));}
 function tick(){probeTickTime+=Math.max(2500,gfx610.probeRefresh*1000+100,gfx610.probePairDelay+100);reflections350(probeTickTime);}
 function clearProbe(){key350='';pending356=null;last350=-Infinity;reflections350.deferSince89=probeTickTime-3000;}
 function probeCount(){return {cubeCalls,pmremCalls,active:probeActive355.value,blend:probeBlend356.value,pending:!!pending356,key:!!key350,revision:reflectionRevision91,texture:scene.environment?.uuid||null,fov:camera.fov,ceilingEnv:ceiling.material.envMapIntensity};}
 function recapture(){clearProbe();tick();tick();return probeCount();}
 function reflectFrame(){render368();return {png:r.domElement.toDataURL('image/png').split(',')[1],planarCalls:window.roomRenderPasses894?.passes.planarReflection?.calls||0,total:window.roomRenderPasses894?.totalCalls,projection:camera.projectionMatrix.elements.slice(),schedule:window.roomReflectionSchedule93||null};}
 function controlsTest(){
  setView('reflection');r.shadowMap.needsUpdate=true;render368();
  // Keep the real source controller at its converged values for matched
  // synchronous captures. Actual light/clock state was verified on entry.
  signature348=giState611(state348());
  const initial=recapture();ceiling284();const beforeFrame=reflectFrame();
  const oldFov=gfx610.fov;gui('fov',oldFov===70?75:70);const fovInvalidated=probeCount();tick();tick();const afterFov=probeCount(),reuse=reflectFrame();
  const forced=recapture(),fresh=reflectFrame();
  const beforeRate=probeCount();gui('mirrorRate',gfx610.mirrorRate===10?20:10);gui('probeRefresh',gfx610.probeRefresh===1?2:1);tick();tick();const afterRate=probeCount();
  // Change actual ceiling material signal; a conservative recapture must
  // remain possible when local ceiling radiance changes.
  const beforeCeiling=probeCount();gui('ceilingMirror',!gfx610.ceilingMirror);ceiling284();const ceilingInvalidated=probeCount();tick();tick();const afterCeiling=probeCount();
  // Geometry changes in the interval between first and second cube.
  // Leave the polled signature untouched intentionally, as in the race.
  clearProbe();tick();const geoFirst=probeCount();
  const oldDoor=door.rotation.y;door.rotation.y=oldDoor+.17;door.updateWorldMatrix(true,true);
  const actualChanged=giState611(state348())!==signature348;tick();const geoAfter=probeCount();
  door.rotation.y=oldDoor;door.updateWorldMatrix(true,true);
  return {initial,beforeFrame,fovInvalidated,afterFov,reuse,forced,fresh,beforeRate,afterRate,beforeCeiling,ceilingInvalidated,afterCeiling,geoFirst,geoAfter,actualChanged,state:status()};
 }
 function lampChange(){const before=probeCount();document.querySelector('#light').click();return before;}
 function lampAfter(){tick();tick();return {after:probeCount(),state:status()};}
 return {setMode,status,fanTest,controlsTest,lampChange,lampAfter};
})();
"""
def instrument(raw):
 s=raw.decode()
 a=s.index('const fullShadow91=!!r.shadowMap.needsUpdate;')
 end='window.roomShadowDispatch91={active:activeShadow91,dirty:dirtyShadow91,full:fullShadow91};'
 b=s.index(end,a)+len(end);dispatch=s[a:b]
 h=hook.replace('__DISPATCH__',dispatch)
 for a,b in [('start277().catch(e=>{console.error(e);',h+'\nstart277().catch(e=>{window.qaStartupError137=String(e.stack||e);console.error(e);'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA actual first draws link used programs. */'),('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('reflections350(t);render368();','if(!window.qaManualRender137){reflections350(t);render368();}')]:
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
 return s
report={'mode':mode,'baselineSHA':sha(base),'candidateSHA':sha(candidate),'seedSHA':sha(seed_bytes),'settings':settings,'errors':[],'warnings':[],'variants':{},'scope':'Actual room renderer, exact compatible old stage74 shipped seed, matching reduced render settings; real fixed-pose shadow maps and real CubeCamera/PMREM, no phone FPS.'}
def write():(root/f'codex-{mode}-report.json').write_text(json.dumps(report,indent=2))
def pixelMetrics(a,b):
 x=Image.open(a).convert('RGB');y=Image.open(b).convert('RGB');assert x.size==y.size
 d=ImageChops.difference(x,y);q=ImageStat.Stat(d);pixels=list(d.getdata())
 return {'size':x.size,'meanAbsRGB':q.mean,'maxRGB':[v[1] for v in q.extrema],'pixelsOver2':sum(max(v)>2 for v in pixels),'pixelsOver8':sum(max(v)>8 for v in pixels),'pixels':len(pixels)}
def saveImages(q,variant):
 for k,v in q.items():
  if isinstance(v,dict) and 'png' in v:(out/f'{variant}-{k}.png').write_bytes(base64.b64decode(v.pop('png')))
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 try:
  for variant,raw in [('baseline',base),('candidate',candidate)]:
   source=instrument(raw);p=b.new_page(viewport={'width':480,'height':270},device_scale_factor=1)
   p.add_init_script('localStorage.setItem("room.graphics610",'+json.dumps(json.dumps(settings))+');window.roomGITestSeed104='+json.dumps(seed,separators=(',',':'))+';')
   p.on('pageerror',lambda e:report['errors'].append(str(e)[:1000]))
   p.on('console',lambda m:report['errors'].append(m.text[:1000]) if m.type=='error' else report['warnings'].append(m.text[:500]) if m.type=='warning' else None)
   def serve(route):
    u=route.request.url.split('room.qa/')[-1].split('?')[0]
    if u=='room.html':route.fulfill(body=source,content_type='text/html')
    elif u=='gi-seed91.json':route.fulfill(body=seed_bytes,content_type='application/json')
    elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
    else:route.fulfill(status=404)
   p.route('http://room.qa/**',serve)
   p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=240000)
   p.wait_for_function('window.qaCodex137||window.qaStartupError137',timeout=240000)
   p.evaluate('(m)=>qaCodex137.setMode(m)',mode)
   def wait(requireSeed=True):
    for i in range(120):
     err=p.evaluate('()=>window.qaStartupError137||null')
     if err:raise RuntimeError('Actual startup: '+err)
     s=p.evaluate('()=>qaCodex137.status()');g=s['cache'];st=s['source']['stable']
     if all(st.values()) and ((not requireSeed) or (s.get('seed') and s['seed']['hit'] and g['dayValid'] and g['artificialValid'] and not g['busy'] and s['ready']>.98 and s['lampReady']>.98)):return s
     if i%10==0:print('WAIT',variant,i,json.dumps({k:s[k] for k in ['seed','cache','source','ready','lampReady']}),flush=True)
     p.wait_for_timeout(5000)
    raise RuntimeError('actual source/seed readiness timeout '+variant)
   q=report['variants'][variant]={'settled':wait()};write()
   if mode=='shadow':
    r=p.evaluate('()=>qaCodex137.fanTest()');saveImages(r,variant);q['shadow']=r;write()
    print('SHADOW',variant,json.dumps({k:{'maps':v['maps'],'requested':v['requested'],'draws':v['draws']} for k,v in r.items() if isinstance(v,dict) and 'maps' in v}),flush=True)
   else:
    r=p.evaluate('()=>qaCodex137.controlsTest()');saveImages(r,variant);q['reflection']=r;write()
    print('PROBE',variant,json.dumps({k:r[k] for k in ['initial','fovInvalidated','afterFov','beforeRate','afterRate','beforeCeiling','ceilingInvalidated','afterCeiling','geoFirst','geoAfter','actualChanged']}),flush=True)
    q['lampBefore']=p.evaluate('()=>qaCodex137.lampChange()');wait(False);q['lampAfter']=p.evaluate('()=>qaCodex137.lampAfter()');write()
   p.close()
  report['seedPass']=all(q['settled']['seed']['hit'] and q['settled']['seed']['fingerprint']==760970553 for q in report['variants'].values())
  if mode=='shadow':
   a=report['variants']['candidate']['shadow'];b=report['variants']['baseline']['shadow']
   def hashes(fr):return {x['name']:x['map']['hash'] for x in fr['maps'] if x['map']}
   report['mapEquality']=hashes(a['selected'])==hashes(a['reference']) and hashes(b['selected'])==hashes(b['reference'])
   report['rotorPositive']=hashes(a['before'])!=hashes(a['reference'])
   report['fallbackPass']=a['moved']['requested']['full'] and a['moved']['requested']['dirty']==a['moved']['requested']['active']
   report['pixelComparison']={v:pixelMetrics(out/f'{v}-selected.png',out/f'{v}-reference.png') for v in ['baseline','candidate']}
   report['actualSavings']={'baselineMaps':sum(x['faces']>0 for x in b['selected']['maps']),'candidateMaps':sum(x['faces']>0 for x in a['selected']['maps']),'baselineShadowDraws':b['selected']['draws'],'candidateShadowDraws':a['selected']['draws']}
   report['ok']=report['seedPass'] and report['mapEquality'] and report['rotorPositive'] and report['fallbackPass'] and not report['errors'] and a['fan']['casters']>0
  else:
   a=report['variants']['candidate']['reflection'];b=report['variants']['baseline']['reflection']
   report['fovPass']=a['afterFov']['cubeCalls']==a['initial']['cubeCalls'] and b['afterFov']['cubeCalls']>b['initial']['cubeCalls'] and a['afterFov']['fov']!=a['initial']['fov'] and a['reuse']['projection']!=a['beforeFrame']['projection']
   report['pixelComparison']={v:pixelMetrics(out/f'{v}-reuse.png',out/f'{v}-fresh.png') for v in ['baseline','candidate']}
   report['planarEvidence']={v:{'before':q['reflection']['beforeFrame']['planarCalls'],'afterFov':q['reflection']['reuse']['planarCalls']} for v,q in report['variants'].items()}
   report['ratePass']=a['afterRate']['cubeCalls']==a['beforeRate']['cubeCalls'] and b['afterRate']['cubeCalls']>b['beforeRate']['cubeCalls']
   report['ceilingPass']=not a['ceilingInvalidated']['key'] and a['afterCeiling']['cubeCalls']>a['beforeCeiling']['cubeCalls'] and a['beforeCeiling']['ceilingEnv']!=a['ceilingInvalidated']['ceilingEnv']
   report['geometryPass']=a['actualChanged'] and a['geoAfter']['pending'] and a['geoAfter']['blend']==0 and a['geoAfter']['cubeCalls']>a['geoFirst']['cubeCalls']
   report['lampPass']=all(q['lampAfter']['after']['cubeCalls']>q['lampBefore']['cubeCalls'] for q in report['variants'].values())
   report['ok']=report['seedPass'] and all(report[k] for k in ['fovPass','ratePass','ceilingPass','geometryPass','lampPass']) and not report['errors']
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();b.close()
print('FINAL',json.dumps({k:v for k,v in report.items() if isinstance(v,(bool,str)) or k in ['actualSavings','errors']}),flush=True)
if not report.get('ok'):raise SystemExit(1)
