"""Actual TEST11 / isolated TEST12 matched material renderer comparison.
Run only after TEST11 delivery. Inputs: QA_ROOT/candidate exact stage65 room,
QA_ROOT/remaining/room.html exact isolated candidate, shipped QA_APK. Render
evidence remains local/private; workflow must encrypt before artifact upload.
"""
from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import hashlib,json,time,base64,traceback,os
root=Path(os.environ.get('QA_ROOT','.room91qa'));base=root/'candidate';candidate=root/'remaining'
out=root/'visuals'/'leather-v3';out.mkdir(parents=True,exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
raws={'before':(root/'remaining-v2'/'room.html').read_bytes(),'after':(candidate/'room.html').read_bytes()}
assert sha(raws['before'])=='dcffe39132bbb5f17fe5cc969b0ad25fde5d842290dd509551dd3b9193089dd8'
assert sha(raws['after'])=='24903565c4a3cc9f5113943b0f7f554d7dd8aeaac72faea070e0aad85fb59187'
assets={str(p.relative_to(base)):p.read_bytes() for p in (base/'three').rglob('*.js')}
fast=True
apk=Path(os.environ['QA_APK']);assert sha(apk.read_bytes())=='1e58f62c36ff1b0900af04aa9a695ed22cc7404d5aa0e242be9d4dd886f231ef'
with ZipFile(apk) as z:
 assert z.read('assets/room.html')==(base/'room.html').read_bytes()
 seed_bytes=z.read('assets/gi-seed91.json');assert sha(seed_bytes)=='b57c508bf77ace12e8197f5f7742afee9aad5031bf91daf8e46111d3192f9c1d';seed=json.loads(seed_bytes)
 assert 'stage65-crystal-classification' in json.dumps(seed['signature'])
hook=r'''
window.qaFixedWeather129=true;
window.qaRemaining133=(()=>{
 const views={
  room:[[0,1.42,1.65],[-.1,1.42,-2.25],62],
  'bed-side':[[-.35,1.14,-.50],[-.62,.49,-1.62],58],
  'bed-leather-macro':[[-.45,.88,-.86],[-.64,.60,-1.14],46],
  'bed-headboard':[[-.32,1.29,-1.07],[-1.10,.66,-1.57],56],
  tulle:[[.45,1.44,-1.43],[-.1,1.42,-2.65],62],
  'tulle-near':[[.24,1.45,-1.84],[-.10,1.44,-2.32],48],
  rack:[[.02,1.32,1.61],[.85,.70,1.2],58],
  garment:[[-.38,1.36,1.74],[-1.10,1.40,2.65],52],
  chair:[[.24,1.31,.65],[1.48,.61,.03],54],
  'red-fold':[[-1.18,.92,-1.30],[-1.86,.28,-2.05],56]
 };
 function state(){return {hour:hour361,sky:skyPower,sun:day.intensity,lamp:light.intensity,probe:probeActive355.value,blend:probeBlend356.value,dayReady:daylightReady832.value,lampReady:lampReady374.value,gi:window.roomGICacheAudit64(),seed:window.roomGISeed104,exposure:r.toneMappingExposure,gpu:window.roomGPUHealth42(),tulle:{opacity:curtain.opacity,alphaMap:!!curtain.alphaMap,map:!!curtain.map,depthWrite:curtain.depthWrite,alphaTest:curtain.alphaTest,emission:curtain.emissiveIntensity,roughness:curtain.roughness,bump:!!curtain.bumpMap,bumpScale:curtain.bumpScale,fast:gfx610.fastTransparency,relief:gfx610.relief,scale:cloth.scale.x,offset:cloth.position.x,open:tulleOpen342,transmission:[directVeil98.opacity.value,directVeil98.gather.value,...directVeil98.rect.value.toArray(),directVeil98.z.value,window.roomTulleTexture123.meanAlpha]}};}
 function setMode(mode){const e=document.getElementById('hour361');auto361=false;e.value=mode==='lamp'?'0':'720';e.dispatchEvent(new Event('input',{bubbles:true}));if(on!==(mode==='lamp'))document.querySelector('#light').click();if(tvOn292)document.querySelector('#tv').click();for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}scene.updateMatrixWorld(true);}
 function setTulle(open,fast,relief=100){
  if(tulleOpen342!==open)devices342[0].get().run();
  for(let i=0;i<70;i++)animate342(.10);
  gfx610.fastTransparency=fast;gfx610.relief=relief;gfxApply610();scene.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;
 }
 function samplers(){
  const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);
  return (r.info.programs||[]).map(p=>{const pr=p.program,n=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let i=0;i<n;i++){const u=gl.getActiveUniform(pr,i);if(u&&types.has(u.type))count+=u.size;}return {count,linked:gl.getProgramParameter(pr,gl.LINK_STATUS)};});
 }
 function coverage(){
  const hard=new Set((window.roomHardMaterials129?.().materials||[]).map(m=>m.id)),textile=new Set((window.roomTextileAudit132?.()||[]).map(m=>m.id)),optic=new Set((window.roomOptics132().materials||[]).map(m=>m.id));
  const old=new Set([...hard,...textile,...optic]),next=window.roomRemainingTextiles133?.()||{applied:false,materials:[],warnings:[]},ids=new Set(next.materials.map(m=>m.id)),all=new Set(),meshes=new Set();
  scene.traverse(o=>{if(o.isMesh){meshes.add(o.id);for(const m of Array.isArray(o.material)?o.material:[o.material])all.add(m.id);}});
  return {hard:hard.size,textile:textile.size,optics:optic.size,oldUnion:old.size,unchangedOldIds:[...old].sort((a,b)=>a-b),overlap:[...ids].filter(i=>old.has(i)),newMaterials:ids.size,allMaterials:all.size,allMeshes:meshes.size,materials:next.materials,warnings:next.warnings};
 }
 function setView(name){const [p,t,f]=views[name];camera.position.set(...p);camera.lookAt(new T.Vector3(...t));camera.fov=f;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;}
 function frame(name,exp){
  const [p,t,f]=views[name],old={p:camera.position.clone(),q:camera.quaternion.clone(),fov:camera.fov,exp:r.toneMappingExposure};
  camera.position.set(...p);camera.lookAt(new T.Vector3(...t));camera.fov=f;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);
  try{r.toneMappingExposure=exp;r.shadowMap.needsUpdate=true;render368();return {png:r.domElement.toDataURL('image/png').split(',')[1],state:state(),programs:samplers()};}
  finally{camera.position.copy(old.p);camera.quaternion.copy(old.q);camera.fov=old.fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.toneMappingExposure=old.exp;}
 }
 return {state,setMode,setTulle,setView,frame,coverage};
})();'''
def instrument(raw):
 s=raw.decode()
 for a,b in [
  ('({kind,roughness:m.roughness','({id:m.id,kind,roughness:m.roughness'),
  ('start277().catch(e=>',hook+'\nstart277().catch(e=>'),
  ('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),
  ('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA: actual first draws link used programs, skip unrelated warmup */'),
  ('reflections350(t);render368();','reflections350(t);if(!window.qaFixedWeather129)render368();')]:
  assert s.count(a)==1,a;s=s.replace(a,b)
 return s
sources={k:instrument(v) for k,v in raws.items()}
report={'sha':{k:sha(v) for k,v in raws.items()},'seedSHA':sha(seed_bytes),'errors':[],'runs':{},'fastPreview':fast,'scope':'Actual source A/B with matched optics/light and validated cache; software renderer, not phone FPS. No raw image content in JSON.'}
def write():(root/'leather-v3-report.json').write_text(json.dumps(report,indent=2))
def capture(p,k,mode,names,exp):
 for n in names:
  p.evaluate('(n)=>qaRemaining133.setView(n)',n);ready(p,mode)
  q=p.evaluate('([n,e])=>qaRemaining133.frame(n,e)',[n,exp]);(out/f'{k}-{mode}-{n}.png').write_bytes(base64.b64decode(q.pop('png')))
  report['runs'][k]['views'][mode+'-'+n]=q;write()
  print('FRAME',k,mode,n,'max active',max(x['count'] for x in q['programs']),flush=True)
def ready(p,mode):
 for i in range(160):
  s=p.evaluate('()=>qaRemaining133.state()')
  if i%4==0:print('WAIT',mode,i,json.dumps({k:s[k] for k in ('hour','sun','lamp','dayReady','probe','blend','gi')}),flush=True)
  if s['gi']['dayValid'] and s['gi']['artificialValid'] and not s['gi']['busy'] and s['dayReady']>.98 and s['probe']==1 and s['blend']>.99 and ((mode=='day' and s['sun']>.01) or (mode=='lamp' and s['lamp']>1 and s['sun']<.01)):return s
  p.wait_for_timeout(5000)
 raise RuntimeError('source state readiness timeout '+mode)
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 exposure={}
 try:
  for k in ('before','after'):
   p=b.new_page(viewport={'width':960,'height':540},device_scale_factor=1)
   p.on('pageerror',lambda e:report['errors'].append(str(e)[:800]))
   p.on('console',lambda m:report['errors'].append(m.text[:800]) if m.type=='error' else None)
   p.add_init_script('window.roomGITestSeed104='+json.dumps(seed,separators=(',',':'))+';')
   def serve(route):
    u=route.request.url.split('room.qa/')[-1].split('?')[0]
    if u=='room.html':route.fulfill(body=sources[k],content_type='text/html')
    elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
    else:route.fulfill(status=404)
   p.route('http://room.qa/**',serve)
   p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=180000)
   p.wait_for_function('window.qaRemaining133&&window.roomHardMaterials129?.().applied',timeout=180000)
   report['runs'][k]={'coverage':p.evaluate('()=>qaRemaining133.coverage()'),'views':{},'states':{}}
   cases=[('lamp',['bed-leather-macro','bed-side'])]
   for mode,names in cases:
    p.evaluate('(m)=>qaRemaining133.setMode(m)',mode);state=ready(p,mode);report['runs'][k]['states'][mode]=state
    if k=='before':exposure[mode]=state['exposure']
    capture(p,k,mode,names,exposure[mode])
   if not fast:
    p.evaluate('()=>qaRemaining133.setMode("day")');ready(p,'day')
    p.evaluate('()=>qaRemaining133.setTulle(false,true,100)');capture(p,k,'fast-tulle',['tulle','tulle-near'],exposure['day'])
    p.evaluate('()=>qaRemaining133.setTulle(false,false,0)');capture(p,k,'no-relief',['tulle-near','bed-leather-macro'],exposure['day'])
    p.evaluate('()=>qaRemaining133.setTulle(false,false,100)');report['runs'][k]['states']['restored']=p.evaluate('()=>qaRemaining133.state()')
    p.evaluate('()=>qaRemaining133.setTulle(true,false,100)');ready(p,'day');capture(p,k,'open-tulle',['tulle'],exposure['day'])
   report['runs'][k]['coverage']=p.evaluate('()=>qaRemaining133.coverage()');write();p.close()
  before=report['runs']['before'];after=report['runs']['after'];c=after['coverage'];b0=before['coverage']
  all_prog=[x for r in report['runs'].values() for q in r['views'].values() for x in q['programs']]
  report['maxActiveSamplers']=max(x['count'] for x in all_prog)
  # Exact TEST11 union and mesh/material count stay invariant. New ids cannot
  # overlap; validated material-only slot/color invariants recorded at apply.
  assert c['oldUnion']==b0['oldUnion']==138 and c['unchangedOldIds']==b0['unchangedOldIds']
  assert (c['hard'],c['textile'],c['optics'])==(43,40,55) and not c['overlap']
  assert c['allMaterials']==b0['allMaterials']==419 and c['allMeshes']==b0['allMeshes']
  assert c['newMaterials']==b0['newMaterials']==18 and {m['id'] for m in c['materials']}=={m['id'] for m in b0['materials']} and all(m['colorUnchanged'] and m['slotsUnchanged'] for m in c['materials'])
  applied={m['key'] for m in c['materials']};assert {'bedLeather','tulle','rackCotton','rackWoven','rackJersey'}.issubset(applied)
  assert not [w for w in c['warnings'] if w['reason']=='missing world coordinate']
  assert report['maxActiveSamplers']<=16 and all(x['linked'] for x in all_prog)
  for mode in ('lamp',):
   a=after['states'][mode]['tulle'];v=before['states'][mode]['tulle']
   for key in ('opacity','alphaMap','map','depthWrite','alphaTest','emission','scale','offset','transmission'):assert a[key]==v[key],(mode,key,a[key],v[key])
  if not fast:
   assert not after['views']['fast-tulle-tulle']['state']['tulle']['bump']
   assert after['views']['no-relief-tulle-near']['state']['tulle']['bumpScale']==0
   assert abs(after['states']['restored']['tulle']['bumpScale']-.00012)<.000001
  for n,a in before['views'].items():
   paired=after['views'][n];x,y=a['state'],paired['state'];assert x['probe']==y['probe']==1 and x['blend']>.99 and y['blend']>.99 and abs(x['exposure']-y['exposure'])<.001 and abs(x['lamp']-y['lamp'])<.001,(n,x,y)
  report['ok']=not report['errors'] and all(q['state']['gpu']['shaderErrors']==0 for r in report['runs'].values() for q in r['views'].values())
 except Exception as e:
  report['failure']=str(e);traceback.print_exc()
 finally:write();b.close()
print('FINAL',json.dumps({'ok':report.get('ok',False),'errors':report['errors'],'maxActiveSamplers':report.get('maxActiveSamplers'),'failure':report.get('failure')}),flush=True)
if not report.get('ok'):raise SystemExit(1)
