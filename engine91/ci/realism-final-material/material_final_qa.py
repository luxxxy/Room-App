"""Exact final stage70 full actual rendering/material QA, old seed rejection, no private frame bytes logged."""
from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import hashlib,json,time,traceback,os,collections
root=Path('.room91qa');candidate=root/'candidate';out=root/'visuals'
variant='exact-final-stage76'
raw=(candidate/'room.html').read_bytes()
sha=hashlib.sha256(raw).hexdigest()
assert sha=='23fceeb11db6fab7c4ffe793130f4921cd15e5b23f4ed824edc62319f2cfdc52'
assets={str(p.relative_to(candidate)):p.read_bytes() for p in (candidate/'three').rglob('*.js')}
seed={}
hook=r'''window.qaFixedWeather129=true;
window.qaHard129=(()=>{
 const views={deskFan:[[.90,1.35,-1.05],[1.84,.85,-.74],57],rack:[[.02,1.50,2.15],[.65,.67,1.05],60],art:[[.15,1.58,1.48],[.23,1.86,2.78],59],wide:[[-.74,1.53,1.2],[.2,1.0,-1.7],78],entry:[[.05,1.42,.97],[-2.2,1.17,1.20],73]};
 function setMode(mode){const e=document.getElementById('hour361');auto361=false;e.value=mode==='day'||mode==='mixed'?'720':'0';e.dispatchEvent(new Event('input',{bubbles:true}));const wantLamp=mode==='lamp'||mode==='mixed',wantTV=mode==='tv'||mode==='mixed';if(on!==wantLamp)document.querySelector('#light').click();if(tvOn292!==wantTV)document.querySelector('#tv').click();for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}scene.updateMatrixWorld(true);}
 function state(){return {hour:hour361,season:season362,sky:skyPower,sun:day.intensity,lamp:light.intensity,tv:tvOn292,probe:probeActive355.value,blend:probeBlend356.value,localProbe:lighting278.localProbe354,dayReady:daylightReady832.value,lampReady:lampReady374.value,gi:window.roomGICacheAudit64(),seed:window.roomGISeed104,exposure:r.toneMappingExposure,gpu:window.roomGPUHealth42(),profile:window.roomGraphicsAudit124?.().activeStartup};}
 function capture(name,exposure=null){const [p,t,fov]=views[name],old={p:camera.position.clone(),q:camera.quaternion.clone(),fov:camera.fov,exp:r.toneMappingExposure};try{camera.position.set(...p);camera.lookAt(new T.Vector3(...t));camera.fov=fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);if(exposure!==null)r.toneMappingExposure=exposure;r.shadowMap.needsUpdate=true;render368();return {state:state(),render:{...r.info.render},hdr:window.roomHDR840?.()};}finally{camera.position.copy(old.p);camera.quaternion.copy(old.q);camera.fov=old.fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.toneMappingExposure=old.exp;}}
 const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);
 function decl(s){return new Set([...s.replace(/\/\*[\s\S]*?\*\//g,'').replace(/\/\/[^\n]*/g,'').matchAll(/\buniform\s+(?:(?:lowp|mediump|highp)\s+)?(?:[iu]?sampler\w+)\s+([^;]+);/g)].flatMap(m=>m[1].split(',').map(a=>a.trim().match(/^[A-Za-z_]\w*/)?.[0]).filter(Boolean)));}
 function refractionEnabled(want){const e=[...graphics610.querySelectorAll('label')].find(x=>x.textContent.includes('Преломление хрусталя в витрине и на окне'))?.querySelector('input[type=checkbox]');if(!e)throw Error('Missing actual crystal control');if(e.checked!==want){e.checked=want;e.dispatchEvent(new Event('change',{bubbles:true}));}const actual=window.roomOptics132().materials.filter(m=>m.kind==='cutCrystal').map(m=>m.transmission);return {checked:e.checked,actual};}

 function sampler(){return (r.info.programs||[]).map(p=>{const pr=p.program,n=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let i=0;i<n;i++){const u=gl.getActiveUniform(pr,i);if(u&&types.has(u.type))count+=u.size;}return {count,linked:gl.getProgramParameter(pr,gl.LINK_STATUS)};});}
 function inventory(){
 const prev=new Set([...(window.roomHardMaterials129?.().materials||[]),...(window.roomTextileAudit132?.()||[]),...(window.roomOptics132?.().materials||[]),...(window.roomRemainingTextiles133?.().materials||[]),...(interiorAudit133.rows||[]).filter(x=>!window.roomRealism138?.().rows.some(n=>n.id===x.id)),...(window.roomOpticalSmall134?.().materials||[])].map(m=>m.id));
 let records=new Map(),meshes=0,vertices=0,indices=0,textureSources=new Set();scene.traverse(o=>{if(!o.isMesh)return;meshes++;vertices+=o.geometry?.attributes.position?.count||0;indices+=o.geometry?.index?.count||0;let p=o,visible=true,path=[];while(p&&p!==scene){if(!p.visible)visible=false;path.push(p.name||p.type);p=p.parent;}for(const m of Array.isArray(o.material)?o.material:[o.material]){if(!m)continue;for(const k of ['map','alphaMap','normalMap','bumpMap','roughnessMap','metalnessMap','aoMap','emissiveMap'])if(m[k]?.source)textureSources.add(m[k].source.uuid);let a=records.get(m.id);if(!a){a={id:m.id,name:m.name,color:m.color?.getHexString(),type:m.type,r:m.roughness,metal:m.metalness,env:roomMaterials278.get(m)??m.envMapIntensity,opacity:m.opacity,trans:m.transparent,em:m.emissive?.getHexString(),slots:['map','alphaMap','normalMap','bumpMap','roughnessMap','metalnessMap','aoMap','emissiveMap'].filter(k=>!!m[k]),data:Object.keys(m.userData),textureKey:m.userData.roomTextureKey||null,refined:prev.has(m.id),table:!!m.userData.roomTableProp136,examples:[],vertices:0,meshes:0,visible:0};records.set(m.id,a);}a.meshes++;if(visible){a.visible++;a.vertices+=o.geometry?.attributes.position?.count||0;if(a.examples.length<6)a.examples.push({path:path.join('/'),xyz:o.position.toArray(),geometry:o.geometry?.type});}}});return {previous:prev.size,materials:[...records.values()],geometry:{meshes,vertices,indices,textureSources:textureSources.size},new:window.roomRealism138?.()||null,oldInteriorCount:interiorAudit133.rows.filter(x=>!window.roomRealism138?.().rows.some(n=>n.id===x.id)).length};}
 return {state,setMode,capture,sampler,inventory,preview:()=>{lightView840.value=5;}};})();'''
def instrument(src):
 s=src.decode();a='start277().catch(e=>';assert s.count(a)==1;s=s.replace(a,hook+'\n'+a)
 replacements=[('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA first real draws; all actual shaders linked in full audit below. */'),('reflections350(t);render368();','reflections350(t);if(!window.qaFixedWeather129)render368();')]
 for a,b in replacements:assert s.count(a)==1,a;s=s.replace(a,b)
 return s

expected=json.loads(Path(__file__).with_name('expected.json').read_text())
report={'sha':sha,'variant':variant,'frames':{},'errors':[],'noImages':True}
def write():
 safe=json.loads(json.dumps(report))
 if 'inventory' in safe:
  for m in safe['inventory']['materials']:m.pop('examples',None)
 (root/'reference-report.json').write_text(json.dumps(safe,indent=2))
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 page=b.new_page(viewport={'width':720,'height':405},device_scale_factor=1)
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
  # First actual render links materials; GI readiness and source modes are
  # explicitly verified, not replaced with fixtures or pre-baked images.
  for mode in ('day','lamp','mixed'):
   page.evaluate('(m)=>qaHard129.setMode(m)',mode)
   for i in range(300):
    st=page.evaluate('()=>qaHard129.state()');gi=st['gi']
    if i%10==0:print('WAIT',mode,i,json.dumps({k:st[k] for k in ('hour','dayReady','lampReady','probe','blend','gi')}),flush=True)
    source=(st['sun']>.01 and st['lamp']<.01 and not st['tv']) if mode=='day' else (st['lamp']>1 and st['sun']<.01 and not st['tv']) if mode=='lamp' else (st['sun']>.01 and st['lamp']>1 and st['tv'])
    if gi['dayValid'] and gi['artificialValid'] and not gi['busy'] and st['dayReady']>.98 and st['lampReady']>.98 and source and (mode=='mixed' or st['probe']==1 and st['blend']>.99):break
    page.wait_for_timeout(5000)
   else:raise RuntimeError('GI/source readiness timeout '+mode)
   if mode=='day':report['inventory']=page.evaluate('()=>qaHard129.inventory()');write()
   for n in ('deskFan','rack','art','wide','entry'):
    q=page.evaluate('([n,e])=>qaHard129.capture(n,e)',[n,1.0317451478808701]);q['sampler']=page.evaluate('()=>qaHard129.sampler()');report['frames'][mode+'-'+n]=q;write()
    print('FRAME',mode,n,'samplers',max(x['count'] for x in q['sampler']),flush=True)
  inv=report['inventory'];report['finalMaterialCount']=page.evaluate('()=>qaHard129.inventory().materials.length');write()
  def normalize(o):
   if isinstance(o,float):return round(o,8)
   if isinstance(o,list):return [normalize(v) for v in o]
   if isinstance(o,dict):return {k:normalize(v) for k,v in o.items()}
   return o
  def canon(o):return json.dumps(normalize(o),sort_keys=True,separators=(',',':'))
  def compare(expected_rows,actual_rows,fields):
   a=collections.Counter(canon({k:m[k] for k in fields}) for m in expected_rows);b=collections.Counter(canon({k:m[k] for k in fields}) for m in actual_rows);return {'same':a==b,'expected':sum(a.values()),'actual':sum(b.values()),'missing':list((a-b).elements()),'extra':list((b-a).elements())}
  fields=['type','color','r','metal','env','opacity','trans','em','slots','textureKey','vertices','visible','meshes']
  rr=['kind','meshes','visible','mapless','old','now','slots','discardedLegacy138','sameSlots','invariant']
  report['prior']=compare(expected['previous'],[m for m in inv['materials'] if m['refined']],fields)
  report['table']=compare(expected['table'],[m for m in inv['materials'] if m['table']],fields)
  report['new']=compare(expected['new'],inv['new']['rows'],rr)
  programs=[x for f in report['frames'].values() for x in f['sampler']];report['maxSamplers']=max(x['count'] for x in programs);report['linkedPrograms']=max(len(f['sampler']) for f in report['frames'].values())
  report['textureSourcesUnchanged']=inv['geometry']['textureSources']==expected['textures'];report['oldInteriorUnchanged']=inv['oldInteriorCount']==expected['oldInteriorCount'];report['newSamplerZero']=inv['new']['samplersAdded']==0 and inv['new']['texturesAdded']==0
  report['giPass']=all(f['state']['gi']['dayValid'] and f['state']['gi']['artificialValid'] and not f['state']['gi']['busy'] and f['state']['dayReady']>.98 and f['state']['lampReady']>.98 for f in report['frames'].values())
  report['gpuPass']=all(f['state']['gpu']['shaderErrors']==0 and not f['state']['gpu']['contextLost'] for f in report['frames'].values()) and not report['errors']
  report['ok']=len(report['frames'])==15 and report['prior']['same'] and report['table']['same'] and report['new']['same'] and report['textureSourcesUnchanged'] and report['oldInteriorUnchanged'] and report['newSamplerZero'] and report['giPass'] and report['gpuPass'] and report['maxSamplers']<=16 and all(x['linked'] for x in programs)
  print('FINAL',json.dumps({k:v for k,v in report.items() if isinstance(v,(bool,str,int)) or k in ('prior','table','new','errors')}),flush=True)
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();b.close()
if not report.get('ok'):raise SystemExit(1)
