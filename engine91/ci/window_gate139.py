"""Actual same-camera WebGL regression. Numeric only: no private frame artifact."""
import pathlib,hashlib,json,traceback
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path('.room91qa')
BASE='a7a4882354711ac02c6c8ba0e6778241eb13fdf8342bcafe5eaee3ed83ca9dba'
CAND='078e32b8173476ed9a90db8d1686a49e92353dcfe79141a5c3f51c60779cfbc2'
files={'before':ROOT/'candidate/room.html','after':ROOT/'candidate/window139.html'}
assets={str(p.relative_to(ROOT/'candidate')):p.read_bytes() for p in (ROOT/'candidate/three').rglob('*.js')}
hook=r"""
window.qaManualRender137=true;window.qaFixedWeather129=true;
window.qaWindow139=(()=>{
 const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);
 function sampler(){return (r.info.programs||[]).map(p=>{const pr=p.program,n=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let i=0;i<n;i++){const u=gl.getActiveUniform(pr,i);if(u&&types.has(u.type))count+=u.size;}return {count,linked:gl.getProgramParameter(pr,gl.LINK_STATUS)};});}
 function advance(n=100){for(let i=0;i<n;i++)animate342(.10);scene.updateMatrixWorld(true);}
 function setMode(mode){const e=document.getElementById('hour361');auto361=false;e.value=mode==='lamp'?'0':'720';e.dispatchEvent(new Event('input',{bubbles:true}));const wantLamp=mode!=='day',wantTV=mode==='mixed';if(on!==wantLamp)document.querySelector('#light').click();if(tvOn292!==wantTV)document.querySelector('#tv').click();for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}scene.updateMatrixWorld(true);}
 function state(){return {window:window.roomWindowReference123(),transport:window.roomCurtainTransport136(),gi:window.roomGICacheAudit64(),gpu:window.roomGPUHealth42(),sun:day.intensity,lamp:light.intensity,tv:tvOn292,profile:window.roomGraphicsAudit124?.().activeStartup};}
 function interact(){const a=devices342.find(d=>d.roots.includes(sash342)).get(),c=devices342.find(d=>d.roots.includes(cloth)).get();const before=state();c.run();advance();const tulle=state();a.run();advance();const swing=state();devices342.find(d=>d.roots.includes(sash342)).get().run();advance();const tilt=state();devices342.find(d=>d.roots.includes(sash342)).get().run();advance();const closed=state();return {before,tulle,swing,tilt,closed};}
 function frame(mode){const old={p:camera.position.clone(),q:camera.quaternion.clone(),f:camera.fov};
 try{setMode(mode);camera.position.set(-.98,1.28,-1.80);camera.lookAt(new T.Vector3(-.25,1.25,-2.83));camera.fov=75;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;render368();return {state:state(),render:{...r.info.render},samplers:sampler(),png:r.domElement.toDataURL('image/png').split(',')[1]};}
 finally{camera.position.copy(old.p);camera.quaternion.copy(old.q);camera.fov=old.f;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);}}
 return {state,interact,frame};
})();
"""
def instrument(raw):
 s=raw.decode()
 for a,b in [('start277().catch(e=>{console.error(e);',hook+'\nstart277().catch(e=>{window.qaStartupError139=String(e.stack||e);console.error(e);'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* actual first draws link used programs */'),('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('reflections350(t);render368();','if(!window.qaManualRender137){reflections350(t);render368();}')]:
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
 return s
report={'scope':'Actual same-pose startup/direct WebGL renders and interactions, GI state recorded but no cold full-GI assertion. No image bytes uploaded.', 'variants':{}}
def write():(ROOT/'window139-report.json').write_text(json.dumps(report,indent=2))
from PIL import Image,ImageChops,ImageStat
from io import BytesIO
import base64
pictures={}
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 for key,p in files.items():
  v=report['variants'][key]={'sha':hashlib.sha256(p.read_bytes()).hexdigest(),'errors':[]}
  assert v['sha']==(BASE if key=='before' else CAND),v
  src=instrument(p.read_bytes());page=b.new_page(viewport={'width':480,'height':270},device_scale_factor=1)
  page.add_init_script('localStorage.removeItem("room.graphics610");')
  page.on('pageerror',lambda e:v['errors'].append(str(e)[:800]))
  page.on('console',lambda m:v['errors'].append(m.text[:800]) if m.type=='error' and '404' not in m.text else None)
  def serve(route):
   u=route.request.url.split('room.qa/')[-1].split('?')[0]
   if u=='room.html':route.fulfill(body=src,content_type='text/html')
   elif u=='gi-seed91.json':route.fulfill(body='{}',content_type='application/json')
   elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
   else:route.fulfill(status=404)
  page.route('http://room.qa/**',serve)
  try:
   page.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=180000)
   page.wait_for_function('window.qaWindow139&&window.roomHardMaterials129?.().applied&&window.roomWindowReference123()',timeout=180000)
   # Actual moving state transitions via existing device action callbacks.
   v['interactions']=page.evaluate('()=>qaWindow139.interact()');write()
   for mode in ('day','lamp','mixed'):
    fr=page.evaluate('(m)=>qaWindow139.frame(m)',mode);png=base64.b64decode(fr.pop('png'));pictures[key,mode]=Image.open(BytesIO(png)).convert('RGB');v[mode]=fr
    write();print('FRAME',key,mode,max(x['count'] for x in fr['samplers']),fr['state']['gpu'],flush=True)
   q=v['interactions'];win=lambda s:q[s]['window']
   v['interactionPass']=win('tulle')['clothScale']<.30 and abs(win('swing')['swing'])>.2 and abs(win('tilt')['tilt'])>.08 and abs(win('closed')['swing'])<.04 and abs(win('closed')['tilt'])<.04
   v['gpuPass']=not v['errors'] and all(not v[m]['state']['gpu']['contextLost'] and v[m]['state']['gpu']['shaderErrors']==0 and all(x['linked'] and x['count']<=16 for x in v[m]['samplers']) for m in ('day','lamp','mixed'))
  except Exception as e:v['failure']=str(e);traceback.print_exc()
  finally:write();page.close()
 b.close()
report['pairedDiff']={}
for m in ('day','lamp','mixed'):
 if ('before',m) in pictures and ('after',m) in pictures:
  a,b=pictures['before',m],pictures['after',m];d=ImageChops.difference(a,b);report['pairedDiff'][m]={'size':a.size,'meanAbsRGB':ImageStat.Stat(d).mean,'changed':sum(max(x)>3 for x in d.getdata())}
a=report['variants']['before']['interactions']['before']['window'];b=report['variants']['after']['interactions']['before']['window']
report['invariants']={k:a[k]==b[k] for k in ('rings','handles','panes','shadeRows','shadeCols')}
report['ok']=all(report['invariants'].values()) and len(report['pairedDiff'])==3 and all(v.get('gpuPass') and v.get('interactionPass') for v in report['variants'].values())
write();print('FINAL',report['ok'],report['invariants'],report['pairedDiff'],flush=True)
if not report['ok']:raise SystemExit(1)
