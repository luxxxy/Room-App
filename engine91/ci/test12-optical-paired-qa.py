"""Actual paired optical material comparison; separate exact baseline and candidate contexts."""
from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import hashlib,json,base64,traceback,os
root=Path('.room91qa');base=(root/'candidate/room.html').read_bytes();candidate=(root/'test12-optical/room.html').read_bytes();out=root/'test12-optical-visuals';out.mkdir(parents=True,exist_ok=True)
assert hashlib.sha256(base).hexdigest()=='f1243f5a4049ff1d887763c21cdfbdae00bec9a29e094279677c978bc79113ec'
assert hashlib.sha256(candidate).hexdigest()=='b25f4f909f781f4ee02eb90c8022857bd6da56043144220391eee1c42281ce6a'
# QA-only identity token, independent from root's final combined stage stamp.
# Changes the existing transport key, not renderer equations or material code.
original_candidate_sha=hashlib.sha256(candidate).hexdigest()
old=b'grouped-geometry91-stage65-crystal-classification|'
new=b'grouped-geometry91-stage65-crystal-classification-test12-optics134-qa|'
assert candidate.count(old)==1
candidate=candidate.replace(old,new)

apk=Path(os.environ['QA_APK']);apksha=hashlib.sha256(apk.read_bytes()).hexdigest();assert apksha=='1e58f62c36ff1b0900af04aa9a695ed22cc7404d5aa0e242be9d4dd886f231ef'
with ZipFile(apk) as z:
 assert z.read('assets/room.html')==base
 seed_bytes=z.read('assets/gi-seed91.json');seedsha=hashlib.sha256(seed_bytes).hexdigest()
 assert seedsha=='b57c508bf77ace12e8197f5f7742afee9aad5031bf91daf8e46111d3192f9c1d'
 seed=json.loads(seed_bytes)
assets={str(p.relative_to(root/'candidate')):p.read_bytes() for p in (root/'candidate/three').rglob('*.js')}
hook=r"""
window.qaFixedWeather129=true;
window.qaSmall134=(()=>{
 const views={
  window:[[-.70,1.34,-2.06],[-.70,1.18,-2.94],62],
  dresser:[[.24,1.28,1.92],[.23,1.03,2.53],58],
  door:[[-1.78,1.22,2.18],[-2.50,1.06,2.13],58],
  room:[[0,1.42,1.65],[-.10,1.42,-2.25],65]
 };
 function state(){return {hour:hour361,season:season362,sky:skyPower,sun:day.intensity,lamp:light.intensity,probe:probeActive355.value,blend:probeBlend356.value,dayReady:daylightReady832.value,lampReady:lampReady374.value,gi:window.roomGICacheAudit64(),seed:window.roomGISeed104,exposure:r.toneMappingExposure,gpu:window.roomGPUHealth42()};}
 function setMode(mode){const e=document.getElementById('hour361');auto361=false;e.value=mode==='day'?'720':'0';e.dispatchEvent(new Event('input',{bubbles:true}));if(on!==(mode==='lamp'))document.querySelector('#light').click();if(tvOn292)document.querySelector('#tv').click();r.shadowMap.needsUpdate=true;}
 function capture(name,exposure=null){const [p,t,fov]=views[name],old={p:camera.position.clone(),q:camera.quaternion.clone(),fov:camera.fov,exp:r.toneMappingExposure};try{camera.position.set(...p);camera.lookAt(new T.Vector3(...t));camera.fov=fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);if(exposure!==null)r.toneMappingExposure=exposure;r.shadowMap.needsUpdate=true;render368();return {png:r.domElement.toDataURL('image/png').split(',')[1],state:state(),render:{...r.info.render},hdr:window.roomHDR840?.()};}finally{camera.position.copy(old.p);camera.quaternion.copy(old.q);camera.fov=old.fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.toneMappingExposure=old.exp;}}
 const gl=r.getContext();
 const types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);
 function inventory(){
  const mats=new Map(),rows=new Map();let meshes=0,vertices=0,triangles=0;
  scene.traverse(o=>{if(!o.isMesh||!o.geometry?.attributes.position)return;meshes++;vertices+=o.geometry.attributes.position.count;triangles+=(o.geometry.index?.count||o.geometry.attributes.position.count)/3;for(const m of Array.isArray(o.material)?o.material:[o.material]){if(!m)continue;mats.set(m.id,m);if(m.userData.opticalSmall134){if(!rows.has(m.id))rows.set(m.id,{id:m.id,kind:m.userData.opticalSmall134,meshes:0,visible:0,names:[]});const q=rows.get(m.id);q.meshes++;let v=true;for(let p=o;p;p=p.parent)v=v&&p.visible;if(v)q.visible++;if(q.names.length<5)q.names.push(o.name||o.parent?.name||'(unnamed)');}}});
  return {meshes,vertices,triangles,materials:mats.size,profile:window.roomOpticalSmall134?.(),linkedProfiles:[...rows.values()]};
 }
 function samplers(){
  const programs=new Map(),sceneMaterials=new Map(),rows=[];
  scene.traverse(o=>{if(o.isMesh)for(const m of Array.isArray(o.material)?o.material:[o.material])if(m)sceneMaterials.set(m.id,m);});
  function collect(label){for(const p of r.info.programs||[]){const pr=p.program;if(programs.has(p.id))continue;const linked=!!gl.getProgramParameter(pr,gl.LINK_STATUS),n=linked?gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS):0;let count=0;for(let i=0;i<n;i++){const u=gl.getActiveUniform(pr,i);if(u&&types.has(u.type))count+=u.size;}programs.set(p.id,{count,linked,label});}
  for(const [id,m] of sceneMaterials){if(!m.userData.opticalSmall134)continue;const ps=r.properties.get(m)?.programs;if(!ps?.size)continue;for(const p of ps.values())if(programs.get(p.id)?.linked&&!rows.includes(id))rows.push(id);}}
  const saved=r.getRenderTarget();try{r.setRenderTarget(null);r.compile(scene,camera);collect('screen');if(hdrTarget840){r.setRenderTarget(hdrTarget840);r.compile(scene,camera);collect('HDR');}r.setRenderTarget(null);render368();collect('actual');}finally{r.setRenderTarget(saved);}
  let wanted=[...sceneMaterials.values()].filter(m=>m.userData.opticalSmall134).map(m=>m.id);return {count:programs.size,max:Math.max(0,...[...programs.values()].map(q=>q.count)),failed:[...programs.values()].filter(q=>!q.linked).length,missing:wanted.filter(id=>!rows.includes(id)),linkedIDs:rows};
 }
 return {state,setMode,capture,inventory,samplers};
})();
"""
def instrument(raw):
 s=raw.decode()
 for a,b in [('start277().catch(e=>',hook+'\nstart277().catch(e=>'),('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA first real draws; explicit full scene compile follows */'),('reflections350(t);render368();','reflections350(t);if(!window.qaFixedWeather129)render368();')]:
  assert s.count(a)==1,a;s=s.replace(a,b)
 return s
report={'originalCandidateSHA':original_candidate_sha,'candidateQAStamp':'test12-optics134-qa','candidateSHA':hashlib.sha256(candidate).hexdigest(),'baselineSHA':hashlib.sha256(base).hexdigest(),'apkSHA':apksha,'seedSHA':seedsha,'errors':[],'captures':{},'sources':{},'scope':'Actual independent source contexts, same cameras and matched per-view exposure; exact stage65 baseline APK seed, candidate challenged with previous seed; no mock rendering.'}
def write():(root/'test12-optical-report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 try:
  for variant,raw in [('before',base),('after',candidate)]:
   p=b.new_page(viewport={'width':720,'height':405},device_scale_factor=1);source=instrument(raw)
   p.on('pageerror',lambda e:(report['errors'].append(str(e)[:500]),print('PAGEERROR',str(e)[:500],flush=True)))
   p.on('console',lambda m:(report['errors'].append(m.text[:500]),print('ERROR',m.text[:500],flush=True)) if m.type=='error' else None)
   p.add_init_script('window.roomGITestSeed104='+json.dumps(seed,separators=(',',':'))+';')
   def serve(route):
    u=route.request.url.split('room.qa/')[-1].split('?')[0]
    if u=='room.html':route.fulfill(body=source,content_type='text/html')
    elif u=='gi-seed91.json':route.fulfill(body=seed_bytes,content_type='application/json')
    elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
    else:route.fulfill(status=404)
   p.route('http://room.qa/**',serve)
   def wait(mode):
    for i in range(160):
     s=p.evaluate('()=>qaSmall134.state()');g=s['gi'];good=g['dayValid'] and g['artificialValid'] and not g['busy'] and s['dayReady']>.98 and s['probe']==1 and s['blend']>.99 and ((mode=='day' and s['sun']>.01) or (mode=='lamp' and s['lamp']>1 and s['sun']<.01))
     if good:return s
     if i%10==0:print('WAIT',variant,mode,i,json.dumps({k:s[k] for k in ('hour','dayReady','lampReady','probe','blend','gi','seed')}),flush=True)
     p.wait_for_timeout(5000)
    raise RuntimeError('source state readiness timeout '+variant+' '+mode)
   p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=180000)
   p.wait_for_function('window.qaSmall134&&document.querySelector("canvas")',timeout=180000)
   report['sources'][variant]={'inventory':p.evaluate('()=>qaSmall134.inventory()'),'states':{},'samplers':{}}
   write()
   for mode,names in [('day',['window','dresser']),('lamp',['door','dresser'])]:
    p.evaluate('(m)=>qaSmall134.setMode(m)',mode);settled=wait(mode);report['sources'][variant]['states'][mode]=settled;write()
    for name in names:
     key=mode+'-'+name
     exposure=report['captures'].get(key,{}).get('before',{}).get('state',{}).get('exposure') if variant=='after' else None
     q=p.evaluate('([n,e])=>qaSmall134.capture(n,e)',[name,exposure]);(out/f'{key}-{variant}.png').write_bytes(base64.b64decode(q.pop('png')));report['captures'].setdefault(key,{})[variant]=q;write();print('FRAME',key,variant,'seed',q['state']['seed'],flush=True)
    stats=p.evaluate('()=>qaSmall134.samplers()');report['sources'][variant]['samplers'][mode]=stats;write();print('SHADERS',variant,mode,stats,flush=True)
   p.close()
  before=report['sources']['before'];after=report['sources']['after'];i=after['inventory']
  report['geometryPass']=all(before['inventory'][k]==i[k] for k in ['meshes','vertices','triangles'])
  report['profilePass']=bool(i['profile']) and len(i['profile']['materials'])==len(i['linkedProfiles']) and all(q['visible']>0 for q in i['linkedProfiles'])
  report['seedPass']=all(s['seed']['hit'] for s in before['states'].values()) and all(not s['seed']['hit'] for s in after['states'].values())
  report['samplerPass']=all(v['max']<=16 and not v['failed'] and not v['missing'] and v['count']>0 for s in report['sources'].values() for v in s['samplers'].values())
  report['matched']=all(abs(q['before']['state']['exposure']-q['after']['state']['exposure'])<1e-6 and q['before']['state']['hour']==q['after']['state']['hour'] and abs(q['before']['state']['lamp']-q['after']['state']['lamp'])<1e-6 for q in report['captures'].values())
  report['ok']=not report['errors'] and len(report['captures'])==4 and all(len(q)==2 for q in report['captures'].values()) and report['geometryPass'] and report['profilePass'] and report['seedPass'] and report['samplerPass'] and report['matched']
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();b.close()
print('FINAL',json.dumps({k:report.get(k) for k in ['ok','geometryPass','profilePass','seedPass','samplerPass','matched','errors','failure']}),flush=True)
if not report.get('ok'):raise SystemExit(1)
