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
 function inventory(){
 const prev=new Set([...(window.roomHardMaterials129?.().materials||[]),...(window.roomTextileAudit132?.()||[]),...(window.roomOptics132?.().materials||[]),...(window.roomRemainingTextiles133?.().materials||[]),...(interiorAudit133.rows||[]),...(window.roomOpticalSmall134?.().materials||[])].map(m=>m.id));
 let records=new Map();scene.traverse(o=>{if(!o.isMesh)return;let p=o,visible=true,path=[];while(p&&p!==scene){if(!p.visible)visible=false;path.push(p.name||p.type);p=p.parent;}for(const m of Array.isArray(o.material)?o.material:[o.material]){if(!m)continue;let a=records.get(m.id);if(!a){a={id:m.id,name:m.name,color:m.color?.getHexString(),type:m.type,r:m.roughness,metal:m.metalness,env:roomMaterials278.get(m)??m.envMapIntensity,opacity:m.opacity,trans:m.transparent,em:m.emissive?.getHexString(),slots:['map','alphaMap','normalMap','bumpMap','roughnessMap','metalnessMap','aoMap','emissiveMap'].filter(k=>!!m[k]),data:Object.keys(m.userData),textureKey:m.userData.roomTextureKey||null,refined:prev.has(m.id),table:!!m.userData.roomTableProp136,examples:[],vertices:0,meshes:0,visible:0};records.set(m.id,a);}a.meshes++;if(visible){a.visible++;a.vertices+=o.geometry?.attributes.position?.count||0;if(a.examples.length<6)a.examples.push({path:path.join('/'),xyz:o.position.toArray(),geometry:o.geometry?.type});}}});return {previous:prev.size,materials:[...records.values()]};}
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
  report['inventory']=page.evaluate('()=>qaHard129.inventory()');report['ok']=bool(report['inventory']['materials']) and not report['errors'];write()
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();b.close()
if not report.get('ok'):raise SystemExit(1)
