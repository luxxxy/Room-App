from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import hashlib,json,time,base64,traceback,os
root=Path('.room91qa');candidate=root/'optics-v3';out=root/'visuals-isolation';out.mkdir(parents=True,exist_ok=True)
raw=(candidate/'room.html').read_bytes();base=(root/'candidate/room.html').read_bytes()
assert hashlib.sha256(base).hexdigest()=='66e1a4dfd93e1a8c844e21084df781a4dd85e8c9f69a0c8c679fb63b84b79958'
sha=hashlib.sha256(raw).hexdigest();assert sha=='c216a2594fc50e71cd193480b92ce7751136eb78bdcedfaf1a01d5371612a196'
assets={str(p.relative_to(root/'candidate')):p.read_bytes() for p in (root/'candidate/three').rglob('*.js')}
apk=Path(os.environ['QA_APK']);assert hashlib.sha256(apk.read_bytes()).hexdigest()=='0324ae1489e4fe5e53a991fe470cee2404be35fdec8ecffa48ac77078f27b9f4'
with ZipFile(apk) as z:
 assert z.read('assets/room.html')==base
 seed_bytes=z.read('assets/gi-seed91.json');assert hashlib.sha256(seed_bytes).hexdigest()=='2d6024c061621d40e3a3d154351612802d7db4101d0a3302e9209f6bbbe5baf7'
 seed=json.loads(seed_bytes)
source=raw.decode()
def replace(a,b):
 global source
 assert source.count(a)==1,a
 source=source.replace(a,b)
before=r'''
window.qaFixedWeather129=true;
const qaSaved132=new Map();
const qaFields132=['roughness','metalness','envMapIntensity','depthWrite','transparent','opacity','transmission','ior','specularIntensity','clearcoat'];
function qaSnapshot132(m){return {fields:Object.fromEntries(qaFields132.filter(k=>k in m).map(k=>[k,m[k]])),color:m.color.clone(),hook:m.onBeforeCompile,key:m.customProgramCacheKey,env:roomMaterials278.get(m)};}
scene.traverse(o=>{if(o.isMesh)for(const m of Array.isArray(o.material)?o.material:[o.material])if(m?.isMeshStandardMaterial&&!qaSaved132.has(m))qaSaved132.set(m,qaSnapshot132(m));});
const qaTvBefore132=tvReflect292.material.fragmentShader;
'''
replace('const roomOptics132=(()=>{',before+'\nconst roomOptics132=(()=>{')
hook=r'''
window.qaOptics132=(()=>{
 const changed=[],tvAfter=tvReflect292.material.fragmentShader;
 for(const [m,b] of qaSaved132){const a=qaSnapshot132(m);if(JSON.stringify(a.fields)!==JSON.stringify(b.fields)||!a.color.equals(b.color)||a.hook!==b.hook)changed.push([m,b,a]);}
 const clock=dresser.getObjectByName('Clock thin reflective display cover');
 function apply(which){
  for(const [m,b,a] of changed){const v=which==='before'?b:a;Object.assign(m,v.fields);m.color.copy(v.color);m.onBeforeCompile=v.hook;m.customProgramCacheKey=v.key;if(v.env===undefined)roomMaterials278.delete(m);else roomMaterials278.set(m,v.env);m.needsUpdate=true;}
  tvReflect292.material.fragmentShader=which==='before'?qaTvBefore132:tvAfter;tvReflect292.material.needsUpdate=true;
  if(clock)clock.visible=which!=='before';envLevel278=-1;lighting278(0,true);
  // Refresh actual shadow maps/reflection targets on next render. Source
  // controllers, camera, environment texture and GI atlas stay identical.
  r.shadowMap.needsUpdate=true;
 }
 function state(){return {hour:hour361,season:season362,sky:skyPower,sun:day.intensity,lamp:light.intensity,probe:probeActive355.value,blend:probeBlend356.value,localProbe:lighting278.localProbe354,dayReady:daylightReady832.value,lampReady:lampReady374.value,gi:window.roomGICacheAudit64(),seed:window.roomGISeed104,exposure:r.toneMappingExposure,gpu:window.roomGPUHealth42()};}
 function setMode(mode){const e=document.getElementById('hour361');auto361=false;e.value=mode==='day'?'720':'0';e.dispatchEvent(new Event('input',{bubbles:true}));if(on!==(mode==='lamp'))document.querySelector('#light').click();if(tvOn292)document.querySelector('#tv').click();for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}scene.updateMatrixWorld(true);}
 const views={
  room:[[0,1.42,1.65],[-.1,1.42,-2.25]],
  cabinet:[[.42,1.42,-1.00],[2.08,1.45,-1.82]],
  window:[[.38,1.30,-2.14],[.56,1.03,-2.806]],
  door:[[-1.2,1.45,1.68],[-2.50,1.15,2.64]],
  dresser:[[.24,1.28,1.92],[.23,1.03,2.53]],
  ceiling:[[-.72,1.35,.9],[0,2.48,0]],
  tv:[[.2,1.43,.68],[2.44,1.78,.02]]
 };
 function samplers(){
  const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);
  return (r.info.programs||[]).map(p=>{const pr=p.program,n=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let i=0;i<n;i++){const u=gl.getActiveUniform(pr,i);if(u&&types.has(u.type))count+=u.size;}return {count,linked:gl.getProgramParameter(pr,gl.LINK_STATUS)};});
 }
 function pair(name){
  const [p,t]=views[name],old={p:camera.position.clone(),q:camera.quaternion.clone(),fov:camera.fov,exp:r.toneMappingExposure};
  camera.position.set(...p);camera.lookAt(new T.Vector3(...t));camera.fov=name==='room'?62:52;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);
  const exp=r.toneMappingExposure;
  const capture=which=>{apply(which);r.toneMappingExposure=exp;render368();return {png:r.domElement.toDataURL('image/png').split(',')[1],state:state(),programs:samplers()};};
  try{return {before:capture('before'),after:capture('after')};}
  finally{apply('after');camera.position.copy(old.p);camera.quaternion.copy(old.q);camera.fov=old.fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.toneMappingExposure=old.exp;}
 }
 function current(name){
  const [p,t]=views[name],old={p:camera.position.clone(),q:camera.quaternion.clone(),fov:camera.fov,exp:r.toneMappingExposure};
  camera.position.set(...p);camera.lookAt(new T.Vector3(...t));camera.fov=52;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);
  try{render368();return {png:r.domElement.toDataURL('image/png').split(',')[1],state:state(),programs:samplers(),crystals:window.roomOptics132().materials.filter(m=>m.kind==='cutCrystal')};}
  finally{camera.position.copy(old.p);camera.quaternion.copy(old.q);camera.fov=old.fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.toneMappingExposure=old.exp;}
 }
 function vaseAudit(){return windowVases123.map(o=>{const b=new T.Box3().setFromObject(o);return {name:o.name,visible:o.visible,ancestors:(()=>{const v=[];for(let p=o;p;p=p.parent)v.push(p.visible);return v;})(),bounds:[b.min.toArray(),b.max.toArray()],vertices:o.geometry.attributes.position.count,material:{transparent:o.material.transparent,opacity:o.material.opacity,transmission:o.material.transmission}};});}
 function isolate(which){
  const paneMeshes=[];scene.traverse(o=>{if(o.isMesh&&o.name==='Display door glass')paneMeshes.push(o);});
  const mats=[...new Set(paneMeshes.map(o=>o.material))],old=mats.map(m=>({m,hook:m.onBeforeCompile,key:m.customProgramCacheKey}));
  const hidden=which==='hideRear'?displayMirrors516:which==='hidePane'?paneMeshes:[],visibility=hidden.map(o=>o.visible);
  const marker='reflectedLight.directSpecular+reflectedLight.indirectSpecular+internalScatter132';
  const expr={noDirect:'reflectedLight.indirectSpecular+internalScatter132',noIndirect:'reflectedLight.directSpecular+internalScatter132',noSpec:'internalScatter132'}[which];
  try{
   if(expr)for(const {m,hook,key} of old){m.onBeforeCompile=function(shader,renderer){hook.call(this,shader,renderer);if(!shader.fragmentShader.includes(marker))throw Error('missing QA specular marker');shader.fragmentShader=shader.fragmentShader.replace(marker,expr);};m.customProgramCacheKey=()=>key.call(m)+'|qa-isolate-'+which;m.needsUpdate=true;}
   hidden.forEach(o=>o.visible=false);return current('cabinet');
  }finally{for(const {m,hook,key} of old){m.onBeforeCompile=hook;m.customProgramCacheKey=key;m.needsUpdate=true;}hidden.forEach((o,i)=>o.visible=visibility[i]);}
 }
 return {state,setMode,pair,current,vaseAudit,isolate,changed:changed.length,profile:window.roomOptics132};
})();
'''
replace('start277().catch(e=>',hook+'\nstart277().catch(e=>')
replace('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;')
replace('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA: actual first draws link used programs, skip unrelated whole-scene warmup */')
replace('reflections350(t);render368();','reflections350(t);if(!window.qaFixedWeather129)render368();')
report={'sha':sha,'errors':[],'pairs':{},'scope':'Actual same scene, candidate startup; exact materials restored for before-only capture; matched dynamic source, probe and transport, locked exposure per pair. Software renderer not phone FPS.'}
def write():(root/'optics-isolation-report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 p=b.new_page(viewport={'width':720,'height':405},device_scale_factor=1)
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
 def wait(mode):
  for i in range(160):
   s=p.evaluate('()=>qaOptics132.state()')
   print('WAIT',mode,i,json.dumps({k:s[k] for k in ('hour','sky','sun','lamp','dayReady','lampReady','probe','blend','gi')}),flush=True)
   if s['gi']['dayValid'] and s['gi']['artificialValid'] and not s['gi']['busy'] and s['dayReady']>.98 and s['probe']==1 and s['blend']>.99 and ((mode=='day' and s['sun']>.01) or (mode=='lamp' and s['lamp']>1 and s['sun']<.01)):return
   p.wait_for_timeout(5000)
  raise RuntimeError('source state readiness timeout '+mode)
 try:
  p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=180000)
  p.wait_for_function('window.qaOptics132',timeout=180000)
  report['profile']=p.evaluate('()=>qaOptics132.profile()')
  report['changed']=p.evaluate('()=>qaOptics132.changed')
  report['vases']=p.evaluate('()=>qaOptics132.vaseAudit()')
  print('PROFILE',json.dumps({'count':len(report['profile']['materials']),'changed':report['changed'],'cabinetPanes':report['profile']['cabinetPanes'],'shelves':report['profile']['shelves'],'clockCover':report['profile']['clockCover']}),flush=True)
  p.evaluate("()=>qaOptics132.setMode('day')");wait('day')
  for mode in ('actual','noDirect','noIndirect','noSpec','hideRear','hidePane'):
   q=p.evaluate('(n)=>qaOptics132.isolate(n)',mode)
   (out/f'{mode}-cabinet.png').write_bytes(base64.b64decode(q.pop('png')))
   report['pairs'][mode]=q;write();print('PAIR',mode,'max linked samplers',max(x['count'] for x in q['programs']),flush=True)
  allp=[x for q in report['pairs'].values() for x in q['programs']]
  report['maxSamplers']=max(x['count'] for x in allp)
  report['ok']=not report['errors'] and len(report['pairs'])==6 and report['maxSamplers']<=16 and all(x['linked'] for x in allp)
  print('FINAL',json.dumps({'ok':report['ok'],'maxSamplers':report['maxSamplers'],'pairs':len(report['pairs']),'errors':report['errors']}),flush=True)
 except Exception as e:
  report['failure']=str(e);traceback.print_exc()
 finally:write();b.close()
if not report.get('ok'):raise SystemExit(1)
