"""Exact final stage70 full actual rendering/material QA, old seed rejection, no private frame bytes logged."""
from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import hashlib,json,time,base64,traceback,os
root=Path('.room91qa');candidate=root/'candidate';out=root/'visuals';out.mkdir(parents=True,exist_ok=True)
variant='integrated'
raw=(candidate/'room.html').read_bytes()
sha=hashlib.sha256(raw).hexdigest()
assert sha=='259e866eccebf7bb3a13f80f77a565a3b6e97dccfc1c6e86710cb89f4c0ff5e7'
assets={str(p.relative_to(candidate)):p.read_bytes() for p in (candidate/'three').rglob('*.js')}
seed={}
hook=r'''window.qaFixedWeather129=true;
window.qaHard129=(()=>{
 const views={sofaFront:[[.10,1.30,.28],[-1.95,.57,.28],56],sofaLeft:[[-.66,1.39,1.88],[-1.88,.53,.28],62],bedPillow:[[-.12,1.30,-.91],[-.89,.74,-1.57],48],bedSheet:[[.75,1.43,-.78],[-.48,.57,-1.57],58],tableProps:[[-.45,1.25,-.25],[-1.12,.66,-.72],48],dresserProps:[[.70,1.55,1.72],[.23,1.10,2.50],55],wideRoom:[[-.74,1.53,1.2],[.2,1.0,-1.7],78]};
 function setMode(mode){const e=document.getElementById('hour361');auto361=false;e.value=mode==='day'||mode==='mixed'?'720':'0';e.dispatchEvent(new Event('input',{bubbles:true}));const wantLamp=mode==='lamp'||mode==='mixed',wantTV=mode==='tv'||mode==='mixed';if(on!==wantLamp)document.querySelector('#light').click();if(tvOn292!==wantTV)document.querySelector('#tv').click();for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}scene.updateMatrixWorld(true);}
 function state(){return {hour:hour361,season:season362,sky:skyPower,sun:day.intensity,lamp:light.intensity,tv:tvOn292,probe:probeActive355.value,blend:probeBlend356.value,localProbe:lighting278.localProbe354,dayReady:daylightReady832.value,lampReady:lampReady374.value,gi:window.roomGICacheAudit64(),seed:window.roomGISeed104,exposure:r.toneMappingExposure,gpu:window.roomGPUHealth42(),profile:window.roomGraphicsAudit124?.().activeStartup};}
 function capture(name,exposure=null){const [p,t,fov]=views[name],old={p:camera.position.clone(),q:camera.quaternion.clone(),fov:camera.fov,exp:r.toneMappingExposure};try{camera.position.set(...p);camera.lookAt(new T.Vector3(...t));camera.fov=fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);if(exposure!==null)r.toneMappingExposure=exposure;r.shadowMap.needsUpdate=true;render368();return {png:r.domElement.toDataURL('image/png').split(',')[1],state:state(),render:{...r.info.render},hdr:window.roomHDR840?.()};}finally{camera.position.copy(old.p);camera.quaternion.copy(old.q);camera.fov=old.fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.toneMappingExposure=old.exp;}}
 const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);
 function decl(s){return new Set([...s.replace(/\/\*[\s\S]*?\*\//g,'').replace(/\/\/[^\n]*/g,'').matchAll(/\buniform\s+(?:(?:lowp|mediump|highp)\s+)?(?:[iu]?sampler\w+)\s+([^;]+);/g)].flatMap(m=>m[1].split(',').map(a=>a.trim().match(/^[A-Za-z_]\w*/)?.[0]).filter(Boolean)));}
 function refractionEnabled(want){const e=[...graphics610.querySelectorAll('label')].find(x=>x.textContent.includes('Преломление хрусталя в витрине и на окне'))?.querySelector('input[type=checkbox]');if(!e)throw Error('Missing actual crystal control');if(e.checked!==want){e.checked=want;e.dispatchEvent(new Event('change',{bubbles:true}));}const actual=window.roomOptics132().materials.filter(m=>m.kind==='cutCrystal').map(m=>m.transmission);return {checked:e.checked,actual};}

 function sampler(){return (r.info.programs||[]).map(p=>{const pr=p.program,n=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let i=0;i<n;i++){const u=gl.getActiveUniform(pr,i);if(u&&types.has(u.type))count+=u.size;}return {count,linked:gl.getProgramParameter(pr,gl.LINK_STATUS)};});}
 function inventory(){let o=scene.getObjectByName('Big sofa woven upholstery base'),p=scene.getObjectByName('Bed pillow single slumped'),a=scene.getObjectByName('Bed sculpted leather arm');return {sofa:o.material.map(m=>({id:m.id,w:m.map?.image?.width,h:m.map?.image?.height,side:!!m.map?.userData.roomSofaSideLoop126,front:!!m.map?.userData.roomSofaLeftWrap126})),pillow:{id:p.material.id,repeat:p.material.map.repeat.toArray(),offset:p.material.map.offset.toArray(),w:p.material.map.image.width,h:p.material.map.image.height,vertices:p.geometry.attributes.position.count},leather:{id:a.material.id,key:a.material.customProgramCacheKey(),roughness:a.material.roughness,normal:a.material.normalScale.toArray()},textile:window.roomTextileAudit132().length,remaining:window.roomRemainingTextiles133().materials.length,hard:window.roomHardMaterials129().materials.length,optics:window.roomOpticalSmall134().materials.length};}
 return {state,setMode,capture,sampler,inventory,preview:()=>{lightView840.value=5;}};})();'''
def instrument(src):
 s=src.decode();a='start277().catch(e=>';assert s.count(a)==1;s=s.replace(a,hook+'\n'+a)
 replacements=[('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA first real draws; all actual shaders linked in full audit below. */'),('reflections350(t);render368();','reflections350(t);if(!window.qaFixedWeather129)render368();')]
 for a,b in replacements:assert s.count(a)==1,a;s=s.replace(a,b)
 return s

report={'sha':sha,'variant':variant,'frames':{},'errors':[]}
def write():(root/'reference-report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 page=b.new_page(viewport={'width':960,'height':540},device_scale_factor=1)
 source=instrument(raw)
 page.on('pageerror',lambda e:report['errors'].append(str(e)[:800]))
 page.on('console',lambda m:report['errors'].append(m.text[:800]) if m.type=='error' and '404' not in m.text else None)
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=source,content_type='text/html')
  elif u=='gi-seed91.json':route.fulfill(body='{}',content_type='application/json')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 page.route('http://room.qa/**',serve)
 try:
  page.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=180000)
  page.wait_for_function('window.qaHard129&&window.roomHardMaterials129?.().applied',timeout=180000)
  if os.environ.get('QA_PHASE')=='preview':
   page.evaluate("()=>{qaHard129.setMode('day');qaHard129.preview();}")
   for n in ('sofaFront','sofaLeft','bedPillow','tableProps','dresserProps'):
    q=page.evaluate('([n,e])=>qaHard129.capture(n,e)',[n,1.0317451478808701])
    q['sampler']=page.evaluate('()=>qaHard129.sampler()')
    (out/f'albedo-{n}.png').write_bytes(base64.b64decode(q.pop('png')));report['frames']['albedo-'+n]=q;write()
   report['inventory']=page.evaluate('()=>qaHard129.inventory()')
   report['ok']=len(report['frames'])==5 and not report['errors']
  for mode in (() if os.environ.get('QA_PHASE')=='preview' else ('day','lamp')):
   page.evaluate('(m)=>qaHard129.setMode(m)',mode)
   for i in range(300):
    st=page.evaluate('()=>qaHard129.state()');gi=st['gi']
    if i%10==0:print('WAIT',mode,i,json.dumps({k:st[k] for k in ('hour','dayReady','lampReady','probe','blend','gi')}),flush=True)
    if gi['dayValid'] and gi['artificialValid'] and not gi['busy'] and st['dayReady']>.98 and st['probe']==1 and st['blend']>.99 and ((mode=='day' and st['sun']>.01) or (mode=='lamp' and st['lamp']>1 and st['sun']<.01)):break
    page.wait_for_timeout(5000)
   else:raise RuntimeError('GI/probe readiness timeout '+mode)
   if mode=='day':report['inventory']=page.evaluate('()=>qaHard129.inventory()');write()
   for n in ('sofaFront','sofaLeft','bedPillow','bedSheet','tableProps','dresserProps','wideRoom'):
    q=page.evaluate('([n,e])=>qaHard129.capture(n,e)',[n,1.0317451478808701])
    q['sampler']=page.evaluate('()=>qaHard129.sampler()')
    (out/f'{mode}-{n}.png').write_bytes(base64.b64decode(q.pop('png')));report['frames'][mode+'-'+n]=q;write()
    print('FRAME',mode,n,'samplers',max(x['count'] for x in q['sampler']),flush=True)
  programs=[x for f in report['frames'].values() for x in f['sampler']]
  report['maxSamplers']=max(x['count'] for x in programs)
  if os.environ.get('QA_PHASE')!='preview':report['ok']=len(report['frames'])==14 and not report['errors'] and report['maxSamplers']<=16 and all(x['linked'] for x in programs) and all(f['state']['gpu']['shaderErrors']==0 for f in report['frames'].values())
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();b.close()
if not report.get('ok'):raise SystemExit(1)
