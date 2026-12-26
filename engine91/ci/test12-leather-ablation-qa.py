"""Actual screenshot-source V3 leather diagnosis. One scene, one camera,
locked actual GI/reflection probe/light/exposure; only specified material
channels are disabled for diagnosis. No scene image output to public artifacts
except authenticated encrypted archive handled by workflow.
"""
from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import hashlib,json,base64,traceback,os
root=Path('.room91qa');base=root/'candidate';candidate=root/'remaining'
out=root/'visuals'/'leather-ablation';out.mkdir(parents=True,exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
raw=(candidate/'room.html').read_bytes();assert sha(raw)=='24903565c4a3cc9f5113943b0f7f554d7dd8aeaac72faea070e0aad85fb59187'
apk=Path(os.environ['QA_APK']);assert sha(apk.read_bytes())=='1e58f62c36ff1b0900af04aa9a695ed22cc7404d5aa0e242be9d4dd886f231ef'
with ZipFile(apk) as z:
 assert z.read('assets/room.html')==(base/'room.html').read_bytes()
 seed_bytes=z.read('assets/gi-seed91.json');assert sha(seed_bytes)=='b57c508bf77ace12e8197f5f7742afee9aad5031bf91daf8e46111d3192f9c1d';seed=json.loads(seed_bytes)
assets={str(p.relative_to(base)):p.read_bytes() for p in (base/'three').rglob('*.js')}
hook=r'''
window.qaFixedWeather129=true;
window.qaLeatherAblation135=(()=>{
 const o=scene.getObjectByName('Bed sculpted leather arm'),m=o.material;
 let saved=null,flat=null,micro={value:1};
 function setMode(){
  const e=document.getElementById('hour361');auto361=false;e.value='0';e.dispatchEvent(new Event('input',{bubbles:true}));if(!on)document.querySelector('#light').click();if(tvOn292)document.querySelector('#tv').click();for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}
  camera.position.set(-.45,.88,-.86);camera.lookAt(new T.Vector3(-.64,.60,-1.14));camera.fov=46;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);scene.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;
 }
 function state(){return {hour:hour361,sky:skyPower,sun:day.intensity,lamp:light.intensity,probe:probeActive355.value,blend:probeBlend356.value,dayReady:daylightReady832.value,lampReady:lampReady374.value,gi:window.roomGICacheAudit64(),seed:window.roomGISeed104,exposure:r.toneMappingExposure,gpu:window.roomGPUHealth42(),camera:camera.position.toArray(),quaternion:camera.quaternion.toArray(),fov:camera.fov,normal:m.normalScale.toArray(),roughness:m.roughness,roughMap:m.roughnessMap?.uuid||null,roughMapIsFlat:m.roughnessMap===flat,grain:micro.value,mode:lightView840.value};}
 function install(){
  if(!m.userData.roomRemainingApplied133)throw Error('wrong material, candidate not applied');
  if(saved)return;
  saved={normal:m.normalScale.clone(),roughMap:m.roughnessMap,roughness:m.roughness,hook:m.onBeforeCompile,key:m.customProgramCacheKey(),materialId:m.id};
  if(!m.normalMap||!saved.roughMap)throw Error('legacy detail maps missing');
  const src=saved.roughMap.image;let sum=0,count=0;
  if(src.data){for(let i=1;i<src.data.length;i+=4){sum+=src.data[i];count++;}}else if(src.width){let c=document.createElement('canvas');c.width=src.width;c.height=src.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(src,0,0);const a=x.getImageData(0,0,c.width,c.height).data;for(let i=1;i<a.length;i+=4){sum+=a[i];count++;}}
  if(!count)throw Error('could not compute measured roughness map mean');
  const avg=Math.round(sum/count);flat=new T.DataTexture(new Uint8Array([avg,avg,avg,255]),1,1);flat.colorSpace=T.NoColorSpace;flat.needsUpdate=true;flat.name='QA roughness mean only';
  saved.avg=avg/255;
  m.onBeforeCompile=function(sh,renderer){
   saved.hook.call(this,sh,renderer);
   if(!sh.uniforms.remainderQuality133)throw Error('missing candidate grain uniform');
   sh.uniforms.remainderQuality133=micro;
   // The app already supports diagnostic diffuse/GI/specular modes.
   // Split actual direct and indirect reflectedSpecular on this one material.
   const a='else if(lightView840==5) outgoingLight=diffuseColor.rgb;';
   if(!sh.fragmentShader.includes(a))throw Error('missing actual light component hook');
   sh.fragmentShader=sh.fragmentShader.replace(a,a+'\nelse if(lightView840==6) outgoingLight=reflectedLight.directSpecular;\nelse if(lightView840==7) outgoingLight=reflectedLight.indirectSpecular;');
  };
  m.customProgramCacheKey=()=>saved.key+'|qaLeatherAblation135';m.needsUpdate=true;
  window.qaFreezeLeatherProbe=true;
 }
 function choose(q){
  install();micro.value=q.grain?1:0;m.normalScale.copy(saved.normal).multiplyScalar(q.normal?1:0);
  const target=q.rough?saved.roughMap:flat;if(m.roughnessMap!==target){m.roughnessMap=target;m.needsUpdate=true;}
  m.roughness=saved.roughness;lightView840.value=q.mode||0;
 }
 function samplerMax(){const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);return (r.info.programs||[]).map(p=>{const pr=p.program,n=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let i=0;i<n;i++){const u=gl.getActiveUniform(pr,i);if(u&&types.has(u.type))count+=u.size;}return {count,linked:gl.getProgramParameter(pr,gl.LINK_STATUS)};});}
 function frame(q,exp){choose(q);r.toneMappingExposure=exp;r.shadowMap.needsUpdate=true;render368();return {png:r.domElement.toDataURL('image/png').split(',')[1],state:state(),programs:samplerMax(),mapMean:saved.avg};}
 return {state,setMode,frame,install};
})();'''
s=raw.decode()
for a,b in [
 ('start277().catch(e=>',hook+'\nstart277().catch(e=>'),
 ('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),
 ('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA actual first draws link used programs */'),
 ('reflections350(t);render368();','if(!window.qaFreezeLeatherProbe)reflections350(t);if(!window.qaFixedWeather129)render368();')]:
 assert s.count(a)==1,a;s=s.replace(a,b)
cases={
 'full':(1,1,1,0),'no-grain':(0,1,1,0),'no-normal':(1,0,1,0),'flat-roughness':(1,1,0,0),'all-flat':(0,0,0,0),
 'direct-specular':(1,1,1,6),'indirect-specular':(1,1,1,7),'indirect-diffuse-GI':(1,1,1,2),
 'direct-no-grain':(0,1,1,6),'direct-no-normal':(1,0,1,6),'direct-flat-roughness':(1,1,0,6),'direct-all-flat':(0,0,0,6),
 'indirect-no-grain':(0,1,1,7),'indirect-all-flat':(0,0,0,7),
}
report={'sha':sha(raw),'errors':[],'frames':{},'scope':'Actual single-page renderer, measured inherited roughness mean, existing lamp/transport/probe frozen after readiness. Diagnostic light components only, no image post-processing.'}
def write():(root/'leather-ablation-report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 browser=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 p=browser.new_page(viewport={'width':960,'height':540},device_scale_factor=1)
 p.on('pageerror',lambda e:report['errors'].append(str(e)[:800]))
 p.on('console',lambda m:report['errors'].append(m.text[:800]) if m.type=='error' else None)
 p.add_init_script('window.roomGITestSeed104='+json.dumps(seed,separators=(',',':'))+';')
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=s,content_type='text/html')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 p.route('http://room.qa/**',serve)
 try:
  p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=180000)
  p.wait_for_function('window.qaLeatherAblation135&&window.roomHardMaterials129?.().applied',timeout=180000)
  p.evaluate('()=>qaLeatherAblation135.setMode()')
  for i in range(160):
   st=p.evaluate('()=>qaLeatherAblation135.state()')
   if i%4==0:print('WAIT',i,json.dumps({k:st[k] for k in ('hour','sun','lamp','dayReady','probe','blend','gi')}),flush=True)
   if st['gi']['dayValid'] and st['gi']['artificialValid'] and not st['gi']['busy'] and st['probe']==1 and st['blend']>.99 and st['lamp']>1 and st['sun']<.01:break
   p.wait_for_timeout(5000)
  else:raise RuntimeError('lamp readiness timeout')
  p.evaluate('()=>qaLeatherAblation135.install()')
  exposure=1.0317451478808701
  for n,(g,normal,rough,mode) in cases.items():
   q=p.evaluate('([a,e])=>qaLeatherAblation135.frame(a,e)',[dict(grain=bool(g),normal=bool(normal),rough=bool(rough),mode=mode),exposure])
   (out/f'{n}.png').write_bytes(base64.b64decode(q.pop('png')));report['frames'][n]=q;write()
   print('FRAME',n,'probe',q['state']['probe'],'blend',q['state']['blend'],'max samplers',max(x['count'] for x in q['programs']),flush=True)
  full=report['frames']['full']['state'];allprog=[a for f in report['frames'].values() for a in f['programs']]
  report['maxActiveSamplers']=max(x['count'] for x in allprog)
  for n,f in report['frames'].items():
   x=f['state'];assert x['probe']==full['probe']==1 and abs(x['blend']-full['blend'])<.01 and abs(x['lamp']-full['lamp'])<.001 and abs(x['exposure']-full['exposure'])<.001 and x['camera']==full['camera'] and x['quaternion']==full['quaternion'],n
  report['ok']=len(report['frames'])==len(cases) and not report['errors'] and report['maxActiveSamplers']<=16 and all(x['linked'] for x in allprog) and all(f['state']['gpu']['shaderErrors']==0 for f in report['frames'].values())
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();browser.close()
print('FINAL',json.dumps({'ok':report.get('ok',False),'errors':report['errors'],'failure':report.get('failure'),'maxActiveSamplers':report.get('maxActiveSamplers')}),flush=True)
if not report.get('ok'):raise SystemExit(1)
