"""Actual paired legacy vs late batches within exact combined fresh room.
No private image outputs. Same actual renderer, geometry, material, settings,
camera, source and shadow state; test-only switch keeps retired legacy batch
objects for comparison. No phone FPS claim.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageStat
from io import BytesIO
import hashlib,json,base64,traceback
root=Path('.room91qa')
raw=(root/'candidate/room.html').read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(raw)=='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220'
seed_bytes=b'{}';seed={}
assets={str(p.relative_to(root/'candidate')):p.read_bytes() for p in (root/'candidate/three').rglob('*.js')}
settings={"scale":50,"sun":256,"lamp":256,"tvShadow":256,"moonShadowSize":256,"mirrorSize":256,"mirrorMSAA":0,"volume":0,"wet":0,"probe":0,"probeSize":32,"probeRefresh":1,"probePairDelay":0,"diagnostics":True,"fpsLimit":30,"adaptive":False}
hook=r"""
window.qaManualRender137=true;window.qaFixedWeather129=true;
const qaLegacyEntries137=rigidBatches103.slice();let qaNewEntries137=null,qaOldProbe137=false;
const qaOriginalLate137=prepareLateRigidBatches137;
prepareLateRigidBatches137=function(){
 // The product always disposes retired instance buffers. Only this diagnostic
 // retains never-rendered original batch objects, to replay the prior mode.
 const old=qaLegacyEntries137.map(e=>[e.batch,e.batch.dispose]);
 for(const [b] of old)b.dispose=()=>{};
 try{qaOriginalLate137();qaNewEntries137=rigidBatches103.slice();}
 finally{for(const [b,d] of old)b.dispose=d;}
};
window.qaBatches137=(()=>{
 function setRegistry(which){if(!qaNewEntries137)throw Error('Late registry unavailable');const a=which==='old'?qaLegacyEntries137:qaNewEntries137;qaOldProbe137=which==='old';rigidBatches103.splice(0,rigidBatches103.length,...a);batchAudit103.groups=a.length;batchAudit103.meshes=a.reduce((n,e)=>n+e.list.length,0);batchAudit103.nominalSaved=a.reduce((n,e)=>n+e.list.length-1,0);}
 function mode(m){const e=document.getElementById('hour361');auto361=false;e.value='720';e.dispatchEvent(new Event('input',{bubbles:true}));const l=m==='mixed',tv=m==='mixed';if(on!==l)document.querySelector('#light').click();if(tvOn292!==tv)document.querySelector('#tv').click();r.shadowMap.needsUpdate=true;}
 function stableSource(){const ct=(.004+.28*T.MathUtils.clamp(loop.clockEnergy324??0,0,1))*clockLevel342*T.MathUtils.clamp(gfx610.clockEnergy/100,0,3);return {lamp:lampLevel278===(on?1:0),tv:spatial281.tv.value===(tvOn292?tvLevel712:0),clock:Math.abs(clockLight324.intensity-ct)<.00001};}
 function status(){return {build:window.roomEngineBuild,seed:window.roomGISeed104,gi:window.roomGI870,cache:window.roomGICacheAudit64(),ready:daylightReady832.value,lampReady:lampReady374.value,source:{hour:hour361,day:day.intensity,lamp:light.intensity,tv:tvOn292,stable:stableSource()},gpu:window.roomGPUHealth42(),profile:window.roomGraphicsAudit124(),batch:window.roomRigidBatches103(),late:window.roomLateBatch137(),registry:{old:qaLegacyEntries137.length,new:qaNewEntries137?.length}};}
 const views={room:[[0,1.42,1.65],[-.10,1.42,-2.25]],cabinet:[[.42,1.42,-1.00],[2.08,1.45,-1.82]],dresser:[[.24,1.28,1.92],[.23,1.03,2.53]]};
 function view(name){const [p,t]=views[name];camera.position.set(...p);camera.lookAt(new T.Vector3(...t));camera.fov=gfx610.fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);}
 function shadows(){r.shadowMap.needsUpdate=true;scene.traverse(o=>{if(o.isLight&&o.shadow&&o.castShadow)o.shadow.needsUpdate=true;});}
 function frame(which,name,full){
  setRegistry(which);view(name);
  if(full){shadows();reflectionRevision91++;}else{r.shadowMap.needsUpdate=false;for(const l of loop.shadowCache812||[])if(l.shadow)l.shadow.needsUpdate=false;}
  mirrorFrame534++;
  const t=performance.now(),v=lateBatch137.validationPasses;runtimeProfile135.begin(t,0);
  try{render368();}finally{runtimeProfile135.end();}
  return {png:r.domElement.toDataURL('image/png').split(',')[1],counts:window.roomRuntimeProfile135(),legacy:window.roomRenderPasses894,validation:lateBatch137.validationPasses-v,cpuWallMs:performance.now()-t,batch:window.roomRigidBatches103()};
 }
 function paired(name){
  const old=frame('old',name,true),oldSteady=frame('old',name,false),fresh=frame('new',name,true),freshSteady=frame('new',name,false);
  return {old,oldSteady,fresh,freshSteady};
 }
 function gui(name,value){const e=gfxInputs610[name];if(!e)throw Error('Missing setting '+name);if(e.type==='checkbox')e.checked=!!value;else e.value=String(value);e.dispatchEvent(new Event('change',{bubbles:true}));}
 function enableProbe(){gui('probe',1);gui('probeSize',32);}
 function probe(which){
  setRegistry(which);view('cabinet');shadows();mirrorFrame534++;
  // Initialize the actual shadow maps once before both matching captures.
  render368();const t=performance.now();
  // Same real fallback state and source controller for each first/second cube.
  scene.environment=fallback350;lighting278.localProbe354=false;probeActive355.value=0;probeBlend356.value=0;probeSecond356.value=fallback350;ceiling284();
  key350='';pending356=null;last350=-Infinity;reflections350.deferSince89=t-3000;signature348=giState611(state348());
  const v=lateBatch137.validationPasses,elapsed=performance.now();
  runtimeProfile135.begin(t,0);
  try{reflections350(t);reflections350(t+Math.max(2500,gfx610.probePairDelay+100,gfx610.probeRefresh*1000+100));}finally{runtimeProfile135.end();}
  const total=window.roomRuntimeProfile135(),validation=lateBatch137.validationPasses-v,cpuWallMs=performance.now()-elapsed,active=probeActive355.value,blend=probeBlend356.value;
  ceiling284();const display=frame(which,'cabinet',true);
  return {total,validation,cpuWallMs,active,blend,display};
 }
 function probePair(){return {old:probe('old'),fresh:probe('new')};}
 function mutation(){
  const e=qaNewEntries137.find(e=>e.shapes137&&entryStill137(e));
  if(!e)return {available:false};
  const o=e.list[0],x=o.position.x;const start=entryStill137(e);o.position.x+=.027;o.updateMatrix();scene.updateMatrixWorld(true);
  try{
   const validMoved=entryStill137(e),old=frame('old','room',true),fresh=frame('new','room',true);
   o.position.x=x;o.updateMatrix();scene.updateMatrixWorld(true);
   const validRestored=entryStill137(e);
   // No buffer values are changed: a genuine version increment must cause
   // conservative fallback if canonicalized geometry no longer proven exact.
   o.geometry.attributes.position.needsUpdate=true;
   const validVersionChanged=entryStill137(e);
   return {available:true,name:o.name||o.geometry.type,group:e.list.length,start,validMoved,validRestored,validVersionChanged,old,fresh};
  }finally{o.position.x=x;o.updateMatrix();scene.updateMatrixWorld(true);}
 }
 function inventory(){return {oldGroups:qaLegacyEntries137.length,oldValid:qaLegacyEntries137.filter(entryStill137).length,newGroups:qaNewEntries137?.length,newValid:qaNewEntries137?.filter(entryStill137).length,late:window.roomLateBatch137(),oldNominal:qaLegacyEntries137.filter(entryStill137).reduce((n,e)=>n+e.list.length-1,0),newNominal:qaNewEntries137?.filter(entryStill137).reduce((n,e)=>n+e.list.length-1,0)};}
 function sampler(){
  const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);let max=0,unlinked=0;const programs=r.info.programs||[];
  for(const p of programs){const pr=p.program,n=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;if(!gl.getProgramParameter(pr,gl.LINK_STATUS))unlinked++;for(let i=0;i<n;i++){const u=gl.getActiveUniform(pr,i);if(u&&types.has(u.type))count+=u.size;}max=Math.max(max,count);}return {programs:programs.length,max,unlinked,hardwareMax:gl.getParameter(gl.MAX_TEXTURE_IMAGE_UNITS)};
 }
 function interaction(){
  const before={door:door.rotation.y,tulle:cloth.scale.x,transport:window.roomCurtainTransport136(),valid:qaNewEntries137.filter(entryStill137).length};
  const initialDoor=doorOpen,initialTulle=tulleOpen342;const initialDrapes=devices135.drapes.slice();
  toggleDoor();devices342[0].get().run();for(let i=0;i<2;i++)if(!devices135.drapes[i])drapeAction135(i).run();
  for(let j=0;j<90;j++){animate342(.15);animateDevices135(.15);animateFurniture34(.15);lighting278(.15,true);}
  scene.updateMatrixWorld(true);
  const moved={door:door.rotation.y,tulle:cloth.scale.x,transport:window.roomCurtainTransport136(),valid:qaNewEntries137.filter(entryStill137).length,cache:window.roomGICacheAudit64()},pair=paired('room');
  if(doorOpen!==initialDoor)toggleDoor();if(tulleOpen342!==initialTulle)devices342[0].get().run();for(let i=0;i<2;i++)if(devices135.drapes[i]!==initialDrapes[i])drapeAction135(i).run();
  for(let j=0;j<90;j++){animate342(.15);animateDevices135(.15);animateFurniture34(.15);lighting278(.15,true);}
  scene.updateMatrixWorld(true);const restored={door:door.rotation.y,tulle:cloth.scale.x,transport:window.roomCurtainTransport136(),valid:qaNewEntries137.filter(entryStill137).length};
  return {before,moved,restored,pair};
 }
 return {mode,status,paired,enableProbe,probePair,mutation,inventory,sampler,interaction};
})();
"""
def instrument(raw):
 s=raw.decode()
 for a,b in [('start277().catch(e=>{console.error(e);',hook+'\nstart277().catch(e=>{window.qaStartupError137=String(e.stack||e);console.error(e);'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA actual first draws link used programs. */'),('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('reflections350(t);render368();','if(!window.qaManualRender137){reflections350(t);render368();}'),('runtimeProfile135.scope("probeCapture",()=>{lateBatch137.probeScopes++;return withRigidBatches103(()=>camera350.update(r,scene));});','runtimeProfile135.scope("probeCapture",()=>{lateBatch137.probeScopes++;return qaOldProbe137?camera350.update(r,scene):withRigidBatches103(()=>camera350.update(r,scene));});')]:
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
 return s
def pixels(a,b):
 x=Image.open(BytesIO(base64.b64decode(a))).convert('RGB');y=Image.open(BytesIO(base64.b64decode(b))).convert('RGB');assert x.size==y.size
 d=ImageChops.difference(x,y);q=ImageStat.Stat(d);v=list(d.getdata())
 return {'size':x.size,'meanAbsRGB':q.mean,'maxRGB':[r[1] for r in q.extrema],'pixelsOver2':sum(max(r)>2 for r in v),'pixelsOver8':sum(max(r)>8 for r in v),'pixels':len(v)}
def strip_pair(a,b):
 d=pixels(a.pop('png'),b.pop('png'));return d
report={'candidateSHA':sha(raw),'settings':settings,'errors':[],'warnings':[],'pairs':{},'scope':'Actual fresh combined stage78 room, same actual source/camera/materials in runtime switch between original pre-start registry and late exact registry. Same-pixel numeric comparisons, no screenshots retained; software CPU wall times not phone FPS.'}
def write():(root/'main-batching-report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 browser=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 try:
  source=instrument(raw);p=browser.new_page(viewport={'width':480,'height':270},device_scale_factor=1)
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
  p.wait_for_function('window.qaBatches137||window.qaStartupError137',timeout=240000)
  def wait():
   for i in range(340):
    err=p.evaluate('()=>window.qaStartupError137||null')
    if err:raise RuntimeError('Actual startup: '+err)
    s=p.evaluate('()=>qaBatches137.status()');g=s['cache'];st=s['source']['stable']
    if all(st.values()) and s.get('seed') and not s['seed']['hit'] and g['runs']>0 and g['dayValid'] and g['artificialValid'] and not g['busy'] and s['ready']>.98 and s['lampReady']>.98:return s
    if i%10==0:print('WAIT',i,json.dumps({k:s[k] for k in ['seed','cache','source','ready','lampReady','late']}),flush=True)
    p.wait_for_timeout(5000)
   raise RuntimeError('fresh combined GI/state readiness timeout')
  p.evaluate("()=>qaBatches137.mode('day')");report['dayState']=wait();report['inventory']=p.evaluate('()=>qaBatches137.inventory()');write();print('INVENTORY',report['inventory'],flush=True)
  for mode,views in [('day',['room']),('mixed',['cabinet','dresser'])]:
   if mode=='mixed':p.evaluate("()=>qaBatches137.mode('mixed')");report['mixedState']=wait();write()
   for name in views:
    q=p.evaluate('(n)=>qaBatches137.paired(n)',name);q['pixelFull']=strip_pair(q['old'],q['fresh']);q['pixelSteady']=strip_pair(q['oldSteady'],q['freshSteady']);report['pairs'][mode+'-'+name]=q;write()
    print('PAIR',mode,name,{k:q[k]['counts']['frame'] for k in ['old','fresh','oldSteady','freshSteady']},q['pixelFull'],q['pixelSteady'],flush=True)
  p.evaluate('()=>qaBatches137.enableProbe()');wait()
  q=p.evaluate('()=>qaBatches137.probePair()');q['pixelDisplay']=strip_pair(q['old']['display'],q['fresh']['display']);report['probe']=q;write()
  print('PROBE',q['old']['validation'],q['fresh']['validation'],q['old']['total']['passes']['probeCapture'],q['fresh']['total']['passes']['probeCapture'],q['pixelDisplay'],flush=True)
  q=p.evaluate('()=>qaBatches137.interaction()');v=q['pair'];v['pixelFull']=strip_pair(v['old'],v['fresh']);v['pixelSteady']=strip_pair(v['oldSteady'],v['freshSteady']);report['interaction']=q;write()
  report['sampler']=p.evaluate('()=>qaBatches137.sampler()')
  q=p.evaluate('()=>qaBatches137.mutation()')
  if q['available']:q['pixelMoved']=strip_pair(q['old'],q['fresh'])
  report['mutation']=q;report['finalState']=p.evaluate('()=>qaBatches137.status()');write()
  # Pixel tolerance tightly bounds rasterization rounding; inspect actual
  # comparison rather than trusting nominal instancing counts.
  good=lambda v:max(v['meanAbsRGB'])<=.10 and v['pixelsOver8']/v['pixels']<=.001
  report['pixelPass']=all(good(q[k]) for q in report['pairs'].values() for k in ['pixelFull','pixelSteady']) and good(report['probe']['pixelDisplay']) and (not report['mutation']['available'] or good(report['mutation']['pixelMoved']))
  report['drawSavings']={k:{'oldFull':v['old']['counts']['frame']['totalCalls'],'newFull':v['fresh']['counts']['frame']['totalCalls'],'oldSteady':v['oldSteady']['counts']['frame']['totalCalls'],'newSteady':v['freshSteady']['counts']['frame']['totalCalls'],'oldTris':v['old']['counts']['frame']['totalTriangles'],'newTris':v['fresh']['counts']['frame']['totalTriangles']} for k,v in report['pairs'].items()}
  report['drawPass']=report['inventory']['late']['applied'] and report['inventory']['late']['added']>0 and any(v['newFull']<v['oldFull'] for v in report['drawSavings'].values())
  m=report['mutation'];report['fallbackPass']=m['available'] and m['start'] and not m['validMoved'] and m['validRestored'] and not m['validVersionChanged']
  g=report['probe'];report['probePass']=g['old']['active']==g['fresh']['active']==1 and g['old']['blend']==g['fresh']['blend']==1 and g['fresh']['validation']<g['old']['validation'] and g['old']['total']['passes']['probeCapture']['renderInvocations']==g['fresh']['total']['passes']['probeCapture']['renderInvocations']==12
  report['gpuPass']=not report['errors'] and all(not x['gpu']['contextLost'] and x['gpu']['shaderErrors']==0 for x in [report['dayState'],report['mixedState'],report['finalState']])
  q=report['interaction'];b,m,z=q['before'],q['moved'],q['restored']
  report['interactionPass']=abs(m['door']-b['door'])>.1 and abs(m['tulle']-b['tulle'])>.10 and m['transport']['ratio']<b['transport']['ratio'] and abs(z['door']-b['door'])<.02 and abs(z['tulle']-b['tulle'])<.02 and abs(z['transport']['ratio']-b['transport']['ratio'])<.05 and good(q['pair']['pixelFull']) and good(q['pair']['pixelSteady'])
  a=report['sampler'];report['samplerPass']=a['programs']>0 and a['max']<=16 and not a['unlinked']
  report['ok']=all(report[k] for k in ['pixelPass','drawPass','fallbackPass','probePass','gpuPass','interactionPass','samplerPass'])
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();browser.close()
print('FINAL',json.dumps({k:report.get(k) for k in ['ok','pixelPass','drawPass','fallbackPass','probePass','gpuPass','interactionPass','samplerPass','drawSavings','errors','failure']}),flush=True)
if not report.get('ok'):raise SystemExit(1)
