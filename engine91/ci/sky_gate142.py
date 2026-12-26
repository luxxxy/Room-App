"""Actual paired stage78 source controls, GLSL vs CPU pane optics, candidate cold GI.
Numeric only; no private screenshots or raw frames exported.
"""
import pathlib,hashlib,json,traceback,base64,os
from playwright.sync_api import sync_playwright
from PIL import Image,ImageStat
from io import BytesIO
ROOT=pathlib.Path('.room91qa')
BASE='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220'
CAND='5973399830601d5cb16f3b21824d6311f49253b8c146d5c48cc90220c5360c8b'
files={'after':ROOT/'candidate/sky142.html'}
assets={str(p.relative_to(ROOT/'candidate')):p.read_bytes() for p in (ROOT/'candidate/three').rglob('*.js')}
hook=r"""
window.qaManualRender137=true;window.qaFixedWeather129=true;
window.qaEnergy140=(()=>{
 const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);
 function samplers(){return (r.info.programs||[]).map(p=>{const pr=p.program,n=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let i=0;i<n;i++){const u=gl.getActiveUniform(pr,i);if(u&&types.has(u.type))count+=u.size;}return {count,linked:gl.getProgramParameter(pr,gl.LINK_STATUS)};});}
 function state(){
  const l=light.intensity,t=tvLights292[0].intensity,lw=spatial281.lampGI.value,tw=spatial281.tvGI.value,cl=clockLight324;
  return {lamp:{power:l,weight:lw,ratio:lw>0?l/(10*lw):null,color:light.color.toArray(),glow:glow.emissiveIntensity,glowTint:glow.emissive.toArray()},tv:{power:t,weight:tw,ratio:tw>0?t/(.65*tw):null,color:tvLights292[0].color.toArray(),screen:screenMat.emissiveIntensity,screenTint:screenMat.emissive.toArray()},clock:{power:cl.intensity,color:cl.color.toArray(),returned:clockFlux91.value.toArray()},sun:{power:day.intensity,color:day.color.toArray(),returned:solarFlux118.value.toArray()},sky:{power:spatial281.day.value,color:skyColor.toArray(),actual:window.roomSourceEnergy140?.().sky},transport:window.roomCurtainTransport136(),window:window.roomDevices135().window,glass:window.roomSourceEnergy140?.().glass??null,ready:[daylightReady832.value,lampReady374.value,tvReady840.value],gi:window.roomGICacheAudit64(),dynamic:window.roomDynamicSources44(),gpu:window.roomGPUHealth42()};
 }
 function settle(){for(let i=0;i<60;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}scene.updateMatrixWorld(true);}
 function setMode(hour,lamp,tv,pct=100){const e=document.getElementById('hour361');auto361=false;e.value=String(hour*60);e.dispatchEvent(new Event('input',{bubbles:true}));if(on!==lamp)document.querySelector('#light').click();if(tvOn292!==tv)document.querySelector('#tv').click();gfx610.lampEnergy=pct;gfx610.tvEnergy=pct;settle();return state();}
 function opticGPU(){
  if(typeof glassSegment140!=='function')return null;
  const start=roomWindowGLSL91.indexOf('uniform vec4 glassCenters140[6];'),end=roomWindowGLSL91.indexOf('float roomDrapeRay136',start);
  const sceneT=new T.Scene(),cameraT=new T.Camera(),p={value:new T.Vector3()},d={value:new T.Vector3()};
  const m=new T.ShaderMaterial({uniforms:{glassCenters140,glassRight140,glassUp140,p,d},vertexShader:'void main(){gl_Position=vec4(position.xy,0.0,1.0);}',fragmentShader:roomWindowGLSL91.slice(start,end)+'\nuniform vec3 p,d;void main(){gl_FragColor=vec4(glassRay140(p,d),0.0,0.0,1.0);}',depthTest:false,depthWrite:false,toneMapped:false});
  const quad=new T.Mesh(new T.PlaneGeometry(2,2),m);sceneT.add(quad);const rt=new T.WebGLRenderTarget(1,1,{depthBuffer:false,stencilBuffer:false});const px=new Uint8Array(4),old=r.getRenderTarget(),out=[];
  try{for(const x of [-.88,0,.88])for(const ang of [0,.25,.5]){const a=[x+ang*.88,1.65,-2.16],q=[x-ang*.185,1.65,-3.225];p.value.set(...a);d.value.set(...q).sub(p.value).normalize();const cpu=glassSegment140(a,q,glassPlanes140);r.setRenderTarget(rt);r.render(sceneT,cameraT);r.readRenderTargetPixels(rt,0,0,1,1,px);out.push({x,ang,cpu,gpu:px[0]/255,error:Math.abs(cpu-px[0]/255)});}}finally{r.setRenderTarget(old);rt.dispose();quad.geometry.dispose();m.dispose();}
  return out;
 }
 function operation(){devices342.find(d=>d.roots.includes(sash342)).get().run();for(let i=0;i<100;i++)animate342(.10);settle();return {state:state(),optics:opticGPU()};}
 function optics(){return {state:state(),optics:opticGPU()};}
 function frame(kind){const old={p:camera.position.clone(),q:camera.quaternion.clone(),f:camera.fov,e:r.toneMappingExposure};try{
  if(kind==='gap'){camera.position.set(1.38,1.36,-1.62);camera.lookAt(new T.Vector3(2.40,1.40,-1.79));camera.fov=52;}else{camera.position.set(-.70,1.52,1.05);camera.lookAt(new T.Vector3(.18,1.25,-2.28));camera.fov=72;}
  camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.toneMappingExposure=1.03;r.shadowMap.needsUpdate=true;render368();return {state:state(),samplers:samplers(),png:r.domElement.toDataURL('image/png').split(',')[1]};
 }finally{camera.position.copy(old.p);camera.quaternion.copy(old.q);camera.fov=old.f;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.toneMappingExposure=old.e;}}
 function floorReceivers(){
  scene.updateMatrixWorld(true);const objects=[],ray=new T.Raycaster(),start=new T.Vector3(),dir=new T.Vector3(),box=new T.Box3(),point=new T.Vector3();
  scene.traverse(o=>{if(!o.isMesh||o===carpet145||o===floor129||!o.visible||o.material?.transparent||o.material?.isMeshBasicMaterial)return;for(let a=o;a;a=a.parent)if(!a.visible)return;const b=new T.Box3().setFromObject(o);if(!b.isEmpty()&&b.max.y>.023&&b.min.y<2.8)objects.push({o,b});});
  function first(p,d,far){start.set(...p);dir.set(...d);ray.set(start,dir);ray.near=.001;ray.far=far;const hits=[];for(const {o,b} of objects){if(!b.containsPoint(start)&&(!ray.ray.intersectBox(b,point)||point.distanceTo(start)>far))continue;o.raycast(ray,hits);}hits.sort((a,b)=>a.distance-b.distance);return hits[0]??null;}
  const lampP=light.getWorldPosition(new T.Vector3()),out={open:[],sheltered:[]};
  // Actual authored carpet point grid. Each accepted receiver has free camera
  // clearance; exact geometry ray classifies whether lamp is occluded.
  for(let z=-2.3;z<=2.3;z+=.25)for(let x=-2.15;x<=2.15;x+=.25){
   if(out.open.length>=6&&out.sheltered.length>=6)break;const p=[x,.023,z],up=first(p,[0,1,0],2.65);
   if(up&&up.distance<.030)continue;
   const d=lampP.clone().sub(new T.Vector3(...p)),dist=d.length();d.normalize();
   const block=first(p,d.toArray(),dist-.012),over=up?.distance??2.65;
   if(!block&&over>1.8&&out.open.length<6)out.open.push({p,over,occluder:null});
   if(block&&over>.04&&over<.45&&out.sheltered.length<6)out.sheltered.push({p,over,occluder:block.object.name||block.object.type});
  }
  return out;
 }
 function linearReceivers(groups){
  // Physical receiver diagnostics: tiny matched orthographic views just above
  // actual carpet, never hide geometry, no exposure or output transfer.
  const target=new T.WebGLRenderTarget(8,8,{type:T.FloatType,depthBuffer:true,stencilBuffer:false}),cam=new T.OrthographicCamera(-.012,.012,.012,-.012,.001,.08),px=new Float32Array(8*8*4);
  const old={target:r.getRenderTarget(),tone:r.toneMapping,e:r.toneMappingExposure,bg:scene.background,view:lightView840.value,shadow:r.shadowMap.autoUpdate,clear:r.getClearColor(new T.Color()),alpha:r.getClearAlpha(),output:r.outputColorSpace};
  let out={};try{
   r.setRenderTarget(target);r.toneMapping=T.NoToneMapping;r.outputColorSpace=T.LinearSRGBColorSpace;r.toneMappingExposure=1;scene.background=null;r.setClearColor(0,1);r.shadowMap.autoUpdate=false;
   for(const [kind,list] of Object.entries(groups)){out[kind]=[];for(const item of list){const [x,y,z]=item.p;cam.position.set(x,y+.02,z);cam.up.set(0,0,-1);cam.lookAt(x,y-.025,z);cam.updateMatrixWorld(true);
    const result={...item};for(const [key,mode] of [['direct',1],['indirect',2]]){lightView840.value=mode;r.render(scene,cam);r.readRenderTargetPixels(target,0,0,8,8,px);let sum=0,n=0;for(let i=0;i<px.length;i+=4){const v=.2126*px[i]+.7152*px[i+1]+.0722*px[i+2];if(Number.isFinite(v)){sum+=v;n++;}}result[key]=sum/Math.max(1,n);result[key+'Finite']=n;}
    out[kind].push(result);
   }}
  }finally{r.setRenderTarget(old.target);r.toneMapping=old.tone;r.toneMappingExposure=old.e;r.outputColorSpace=old.output;scene.background=old.bg;lightView840.value=old.view;r.shadowMap.autoUpdate=old.shadow;r.setClearColor(old.clear,old.alpha);target.dispose();}
  return out;
 }
 function fieldEnergy(){
  const stats=a=>{let min=Infinity,max=0,sum=0,n=0,nonfinite=0;for(let i=0;i<a.length;i+=4){const x=[0,1,2].map(k=>T.DataUtils.fromHalfFloat(a[i+k]));for(const q of x){if(!Number.isFinite(q)){nonfinite++;continue;}min=Math.min(min,q);max=Math.max(max,q);sum+=q;n++;}}return {min,max,mean:sum/Math.max(1,n),nonfinite,n};};
  return {lamp:stats(lampData374),tv:stats(tvData376),law:typeof sourceReturn141==='function'?window.roomEmitterReturn141([0,.04,0],[0,1,0]):null};
 }
 function setIndirect142(value){gfx610.indirectEnergy=value;settle();return state();}
 return {state,setMode,optics,operation,frame,floorReceivers,linearReceivers,fieldEnergy,setIndirect142};
})();
"""
def instrument(raw):
 s=raw.decode()
 for a,b in [('start277().catch(e=>{console.error(e);',hook+'\nstart277().catch(e=>{window.qaStartupError140=String(e.stack||e);console.error(e);'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* actual first draws link used programs */'),('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('reflections350(t);render368();','if(!window.qaManualRender137){reflections350(t);render368();}')]:
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
 return s
report={'scope':'Actual source controller, shader/CPU optical match, source-isolated fixed-pose captures. Candidate fresh GI validity required. Numeric only.', 'variants':{}}
def write():(ROOT/'energy140-report.json').write_text(json.dumps(report,indent=2))
def capture(page,kind):
 f=page.evaluate('(k)=>qaEnergy140.frame(k)',kind);png=base64.b64decode(f.pop('png'));im=Image.open(BytesIO(png)).convert('RGB');f['meanRGB']=ImageStat.Stat(im).mean;f['size']=im.size;return f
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
   page.wait_for_function('window.qaEnergy140&&window.roomHardMaterials129?.().applied',timeout=180000)
   v['control']={}
   for label,params in [('day',[12,True,True,100]),('night',[0,True,True,100]),('dim',[0,True,True,50]),('off',[0,False,False,100]),('sky',[12,False,False,100])]:
    v['control'][label]=page.evaluate('(x)=>qaEnergy140.setMode(...x)',params);write()
   if key=='after':
    # Render one mixed mode before cold GI; compile actual full material paths.
    page.evaluate('()=>qaEnergy140.setMode(12,true,true,100)')
    v['startupMixed']=capture(page,'wide');write()
    for i in range(240):
     st=page.evaluate('()=>qaEnergy140.state()');gi=st['gi']
     if i%10==0:print('GI WAIT',i,st['ready'],gi,flush=True)
     if gi['dayValid'] and gi['artificialValid'] and not gi['busy'] and min(st['ready'])>.98:break
     page.wait_for_timeout(5000)
    else:raise RuntimeError('fresh candidate GI readiness timeout')
    v['giReady']=st;v['fieldEnergy']=page.evaluate('()=>qaEnergy140.fieldEnergy()');v['receiverGroups']=page.evaluate('()=>qaEnergy140.floorReceivers()');write()
   for label,params in [('day',[12,False,False,100]),('lamp',[0,True,False,100]),('tv',[0,False,True,100]),('mixed',[12,True,True,100]),('off',[0,False,False,100])]:
    page.evaluate('(x)=>qaEnergy140.setMode(...x)',params);v[label]=capture(page,'gap' if label=='off' else 'wide');
    if key=='after' and label in ('lamp','tv','day','mixed'):v[label]['receivers']=page.evaluate('(g)=>qaEnergy140.linearReceivers(g)',v['receiverGroups']);
    write();print('FRAME',key,label,max(x['count'] for x in v[label]['samplers']),flush=True)
   if key=='after':
    page.evaluate('()=>qaEnergy140.setMode(12,false,false,100)')
    v['gi100Control']=page.evaluate('()=>qaEnergy140.setIndirect142(100)');v['gi100']=page.evaluate('(g)=>qaEnergy140.linearReceivers(g)',v['receiverGroups'])
    v['gi0Control']=page.evaluate('()=>qaEnergy140.setIndirect142(0)');v['gi0']=page.evaluate('(g)=>qaEnergy140.linearReceivers(g)',v['receiverGroups'])
    page.evaluate('()=>qaEnergy140.setIndirect142(100)')
    v['opticsClosed']=page.evaluate('()=>qaEnergy140.optics()');write()
    for mode in ('Swing','Tilt','Restored'):
     v['optics'+mode]=page.evaluate('()=>qaEnergy140.operation()');write()
    v['opticalPass']=all(q['error']<=1/255+.0002 and 0<=q['cpu']<=1 for mode in ('Closed','Swing','Tilt','Restored') for q in v['optics'+mode]['optics'])
    v['movementPass']=abs(v['opticsSwing']['state']['window']['y'])>.2 and abs(v['opticsTilt']['state']['window']['x'])>.08 and abs(v['opticsRestored']['state']['window']['y'])<.04 and abs(v['opticsRestored']['state']['window']['x'])<.04
    v['panePass']=v['opticsClosed']['state']['glass']['count']==6 and abs(v['opticsClosed']['state']['glass']['normal']-.8283761187)<1e-6 and any(q['cpu']>.9999 for q in v['opticsSwing']['optics'] if q['x']==0)
    v['powerPass']=all(abs(v['control'][m][n]['ratio']-1)<1e-6 for m in ['day','night','dim'] for n in ['lamp','tv'])
    v['offPass']=v['control']['off']['lamp']['power']==v['control']['off']['tv']['power']==v['control']['off']['lamp']['weight']==v['control']['off']['tv']['weight']==0
    v['receiverMean']={}
    for mode in ('lamp','tv','day','mixed'):
     v['receiverMean'][mode]={k:{q:sum(x[q] for x in rows)/max(1,len(rows)) for q in ('direct','indirect')} for k,rows in v[mode]['receivers'].items()}
    v['receiverPass']=all(len(v['receiverGroups'][k])>=2 for k in ('open','sheltered')) and all(x['directFinite']==64 and x['indirectFinite']==64 for mode in ('lamp','tv','day','mixed') for rows in v[mode]['receivers'].values() for x in rows)
    # Physically occluded receiver group must be darker under lamp in the exact
    # actual scene. Do not waive regression by tuning exposure or adding a fake AO.
    v['shelterPass']=v['receiverMean']['lamp']['sheltered']['indirect'] < v['receiverMean']['lamp']['open']['indirect'] and v['receiverMean']['lamp']['sheltered']['direct'] < v['receiverMean']['lamp']['open']['direct']
    v['skyFallback']=v['day']['state']['sky']['actual']
    z=v['skyFallback'];v['skyRadiancePass']=z['radiance']==2.4 and max([z['diffuseFallback'],z['windowFallback'],*z['hemisphere'],*z['spotFallback']])<1e-5
    def avg(rows,q):return sum(x[q] for x in rows)/max(1,len(rows))
    v['giControlMean']={mode:{k:{q:avg(rows,q) for q in ('direct','indirect')} for k,rows in v[mode].items()} for mode in ('gi100','gi0')}
    a=v['giControlMean']['gi100']['open'];b=v['giControlMean']['gi0']['open']
    v['skySeparationPass']=a['direct']>.0001 and abs(a['direct']-b['direct'])<max(.00005,a['direct']*.02) and a['indirect']>.0001 and b['indirect']<a['indirect']*.15
    a=v['receiverMean']['day']['open'];b=v['receiverMean']['day']['sheltered']
    v['skyShelterPass']=a['direct']+a['indirect']>0 and b['direct']+b['indirect']<a['direct']+a['indirect']
    v['fieldPass']=not v['fieldEnergy']['lamp']['nonfinite'] and not v['fieldEnergy']['tv']['nonfinite'] and v['fieldEnergy']['lamp']['mean']>0 and v['fieldEnergy']['tv']['mean']>0
    v['clockPass']=all(max(abs(a-b*c['power']) for a,b in zip(c['returned'],c['color']))<1e-8 for c in (v['control'][m]['clock'] for m in v['control']))
   v['gpuPass']=not v['errors'] and all(not v[m]['state']['gpu']['contextLost'] and v[m]['state']['gpu']['shaderErrors']==0 and all(x['linked'] and x['count']<=16 for x in v[m]['samplers']) for m in ('day','lamp','tv','mixed','off'))
  except Exception as e:v['failure']=str(e);traceback.print_exc()
  finally:write();page.close()
 b.close()
a=report['variants']['after'];report['ok']=all(a.get(k) for k in ('giReady','opticalPass','movementPass','panePass','powerPass','offPass','clockPass','gpuPass','receiverPass','shelterPass','fieldPass','skyRadiancePass','skySeparationPass','skyShelterPass'))
write();print('FINAL',report['ok'],{k:v for k,v in a.items() if isinstance(v,bool)},flush=True)
if not report['ok']:raise SystemExit(1)
