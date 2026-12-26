"""Actual WebGL room + controlled physical occluder, numeric-only. No screenshot uploads."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,os,traceback
root=Path('.room91qa');phase=os.environ['QA_PHASE'];assert phase in ('old','new')
p=root/('candidate' if phase=='old' else 'shadow-candidate')
raw=(p/'room.html').read_bytes();sha=hashlib.sha256(raw).hexdigest()
assert sha=={'old':'388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220','new':'5dd523f69f065aa0954ff319316d59432aedaf285624e1af2eb8f81b4bc6d915'}[phase]
assets={str(x.relative_to(root/'candidate')):x.read_bytes() for x in (root/'candidate/three').rglob('*.js')}
seedpath=root/'stage78-seed/gi-seed91.json';seed=seedpath.read_bytes() if seedpath.exists() else b'{}'
settings={"scale":50,"sun":256,"lamp":256,"tvShadow":256,"moonShadowSize":256,"mirrorSize":256,"mirrorMSAA":0,"volume":0,"wet":0,"probe":0,"diagnostics":True,"fpsLimit":30,"adaptive":False}
hook=r"""
window.qaManualRender138=true;window.qaFixedWeather129=true;
window.qaShadow138=(()=>{
 const phase=window.roomContinuousShadow138?'new':'old';
 function testScene(type,gap,radius,n){
  const rr=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});rr.setSize(480,240,false);rr.setPixelRatio(1);
  rr.shadowMap.enabled=true;rr.shadowMap.type=T.PCFShadowMap;rr.toneMapping=T.NoToneMapping;rr.outputColorSpace=T.LinearSRGBColorSpace;
  const ss=new T.Scene(),cc=new T.OrthographicCamera(-1.5,1.5,.75,-.75,.01,8);
  cc.position.set(0,0,4);cc.lookAt(0,0,0);ss.background=new T.Color(0);
  const rec=new T.Mesh(new T.PlaneGeometry(3,1.5),new T.MeshLambertMaterial({color:0xffffff}));rec.receiveShadow=true;ss.add(rec);
  const block=new T.Mesh(new T.BoxGeometry(.8,.9,.03),new T.MeshBasicMaterial({colorWrite:false,depthWrite:false}));block.position.z=gap;block.castShadow=true;ss.add(block);
  const light=type==='point'?new T.PointLight(0xffffff,6,8,2):new T.DirectionalLight(0xffffff,.5);light.position.set(0,0,3);ss.add(light);
  light.castShadow=true;light.shadow.bias=-.00015;light.shadow.normalBias=.001;light.shadow.mapSize.set(n,n);
  if(type==='point'){light.shadow.camera.near=.1;light.shadow.camera.far=8;light.shadow.radius=phase==='new'?-radius:3*n/512;}
  else{Object.assign(light.shadow.camera,{left:-1.6,right:1.6,top:1.6,bottom:-1.6,near:.1,far:8});light.shadow.camera.updateProjectionMatrix();light.shadow.radius=phase==='new'?-Math.tan(radius)*7.9*n/3.2:2.8*Math.max(.5,Math.min(2,n/1536));}
  const gl=rr.getContext(),capture=()=>{rr.render(ss,cc);const a=new Uint8Array(480*240*4);gl.readPixels(0,0,480,240,gl.RGBA,gl.UNSIGNED_BYTE,a);return a;};
  block.castShadow=false;const lit=capture();block.castShadow=true;const shadow=capture();
  const values=[];for(let x=240;x<465;x++){let q=0,count=0;for(let y=108;y<132;y++){const at=4*(x+y*480);if(lit[at]>2){q+=shadow[at]/lit[at];count++;}}values.push(count?q/count:0);}
  const width=values.filter(x=>x>.1&&x<.9).length,variation=values.slice(1).reduce((a,v,i)=>a+Math.abs(v-values[i]),0),maxStep=Math.max(...values.slice(1).map((v,i)=>Math.abs(v-values[i])));
  const a=values.findIndex(v=>v>.1),b=values.findIndex(v=>v>.9);let flat=0;for(let i=Math.max(1,a);i<Math.max(a,b);i++)if(Math.abs(values[i]-values[i-1])<.001)flat++;
  const programs=rr.info.programs||[],unlinked=programs.filter(p=>!gl.getProgramParameter(p.program,gl.LINK_STATUS)).length;
  const tm=performance.now();for(let i=0;i<6;i++)rr.render(ss,cc);const wall=(performance.now()-tm)/6;
  const result={type,gap,radius,map:n,width,variation,maxStep,flat,center:values[0],outside:values.at(-1),transition:[a,b],programs:programs.length,unlinked,wallMs:wall,profile:values};
  ss.traverse(o=>{if(o.isMesh){o.geometry.dispose();o.material.dispose();}});light.shadow.map?.dispose();rr.dispose();rr.forceContextLoss();return result;
 }
 function status(){return {seed:window.roomGISeed104,gi:window.roomGICacheAudit64(),ready:daylightReady832.value,lampReady:lampReady374.value,gpu:window.roomGPUHealth42(),source:{day:day.intensity,lamp:light.intensity,tv:tvOn292},radius:{sun:day.shadow.radius,moon:moonLight371.shadow.radius,lamp:light.shadow.radius,tv:tvLights292.map(l=>l.shadow.radius)}};}
 function mode(m){const e=document.getElementById('hour361');auto361=false;e.value=m==='day'?'720':'0';e.dispatchEvent(new Event('input',{bubbles:true}));if(on!==(m==='lamp'||m==='mixed'))document.querySelector('#light').click();if(tvOn292!==(m==='tv'||m==='mixed'))document.querySelector('#tv').click();for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}scene.updateMatrixWorld(true);}
 function samplers(){
  const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);let max=0,unlinked=0;const programs=r.info.programs||[];
  for(const p of programs){const pr=p.program,n=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;if(!gl.getProgramParameter(pr,gl.LINK_STATUS))unlinked++;for(let i=0;i<n;i++){const u=gl.getActiveUniform(pr,i);if(u&&types.has(u.type))count+=u.size;}max=Math.max(max,count);}return {programs:programs.length,max,unlinked};
 }
 function frame(name,shadow=true){
  const views={room:[[0,1.42,1.65],[-.10,1.42,-2.25]],cabinet:[[.42,1.42,-1.00],[2.08,1.45,-1.82]],dresser:[[.24,1.28,1.92],[.23,1.03,2.53]]};
  const [p,t]=views[name];camera.position.set(...p);camera.lookAt(new T.Vector3(...t));camera.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;scene.traverse(o=>{if(o.isLight&&o.shadow&&o.castShadow)o.shadow.needsUpdate=true;});
  let previous=r.shadowMap.enabled;r.shadowMap.enabled=shadow;mirrorFrame534++;const start=performance.now();runtimeProfile135.begin(start,0);try{render368();}finally{runtimeProfile135.end();}
  const c=document.createElement('canvas');c.width=240;c.height=135;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(r.domElement,0,0,c.width,c.height);const data=x.getImageData(0,0,c.width,c.height).data;
  const result={data:Array.from(data),profile:window.roomRuntimeProfile135(),wallMs:performance.now()-start,status:status(),samplers:samplers()};r.shadowMap.enabled=previous;return result;
 }
 return {status,mode,testScene,frame};
})();
"""
s=raw.decode()
for a,b in [('start277().catch(e=>{console.error(e);',hook+'\nstart277().catch(e=>{window.qaStartupError138=String(e.stack||e);console.error(e);'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* actual QA renderer links used programs */'),('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('reflections350(t);render368();','if(!window.qaManualRender138){reflections350(t);render368();}')]:
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
report={'phase':phase,'sha':sha,'seedSHA':hashlib.sha256(seed).hexdigest(),'errors':[],'warnings':[],'controlled':[],'room':{}}
def write():(root/'shadow138-report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 br=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 page=br.new_page(viewport={'width':480,'height':270},device_scale_factor=1)
 page.add_init_script('localStorage.setItem("room.graphics610",'+json.dumps(json.dumps(settings))+');window.roomGITestSeed104='+seed.decode()+';')
 page.on('pageerror',lambda e:report['errors'].append(str(e)[:1000]))
 page.on('console',lambda m:report['errors'].append(m.text[:1000]) if m.type=='error' else report['warnings'].append(m.text[:500]) if m.type=='warning' else None)
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=s,content_type='text/html')
  elif u=='gi-seed91.json':route.fulfill(body=seed,content_type='application/json')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 page.route('http://room.qa/**',serve)
 try:
  page.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=240000)
  page.wait_for_function('window.qaShadow138||window.qaStartupError138',timeout=240000)
  for typ in ['directional','point']:
   for gap in [.06,.30,.75]:
    for radius in ([.00465,.035,.10] if typ=='directional' else [.02,.12,.24]):
     q=page.evaluate('([a,b,c])=>qaShadow138.testScene(a,b,c,256)',[typ,gap,radius]);report['controlled'].append(q);write()
     print('CONTROLLED',typ,gap,radius,{k:q[k] for k in ['width','maxStep','center','outside','unlinked','wallMs']},flush=True)
  def wait():
   for i in range(340):
    err=page.evaluate('()=>window.qaStartupError138||null')
    if err:raise RuntimeError('Actual startup: '+err)
    s=page.evaluate('()=>qaShadow138.status()');g=s['gi']
    if g['dayValid'] and g['artificialValid'] and not g['busy'] and s['ready']>.98 and s['lampReady']>.98:return s
    if i%10==0:print('WAIT',i,json.dumps(s),flush=True)
    page.wait_for_timeout(5000)
   raise RuntimeError('GI readiness timeout')
  for mode in ['day','lamp','tv','mixed']:
   page.evaluate('(m)=>qaShadow138.mode(m)',mode);state=wait();report['room'][mode]={'state':state,'frames':{}};write()
   # Isolate real room shadow contribution using the same actual direct source
   # and camera; no rendered scene imagery leaves this process.
   for name in ['room','dresser']:
    a=page.evaluate('(n)=>qaShadow138.frame(n,true)',name);b=page.evaluate('(n)=>qaShadow138.frame(n,false)',name)
    x=a.pop('data');y=b.pop('data');assert len(x)==len(y);v=[abs(x[i]-y[i]) for i in range(len(x)) if i%4!=3]
    report['room'][mode]['frames'][name]={'shadow':a,'unshadowed':b,'meanDiff':sum(v)/len(v),'over8':sum(z>8 for z in v),'size':len(v)}
    print('ROOM',mode,name,'mean diff',sum(v)/len(v),'sampler',a['samplers'],flush=True);write()
  report['controlledPass']=len(report['controlled'])==18 and all(not q['unlinked'] and q['center']<.10 and q['outside']>.9 for q in report['controlled'])
  if phase=='new':
   rows={(q['type'],q['gap'],q['radius']):q for q in report['controlled']}
   report['physicalPass']=all(rows[(k,.75,.24 if k=='point' else .10)]['width']>rows[(k,.06,.24 if k=='point' else .10)]['width'] and rows[(k,.75,.24 if k=='point' else .10)]['width']>rows[(k,.75,.02 if k=='point' else .00465)]['width'] for k in ['point','directional'])
  else:report['physicalPass']=True
  frames=[f for m in report['room'].values() for f in m['frames'].values()]
  report['roomPass']=len(frames)==8 and all(f['shadow']['samplers']['max']<=16 and not f['shadow']['samplers']['unlinked'] and not f['shadow']['status']['gpu']['shaderErrors'] for f in frames) and all(any(q['over8']>3 for q in m['frames'].values()) for m in report['room'].values())
  report['ok']=report['roomPass'] and report['controlledPass'] and report['physicalPass'] and not report['errors']
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();br.close()
print('FINAL',json.dumps({k:report.get(k) for k in ['ok','controlledPass','physicalPass','roomPass','errors','failure']}),flush=True)
if not report.get('ok'):raise SystemExit(1)
