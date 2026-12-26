"""Actual WebGL room + controlled physical occluder, numeric-only. No screenshot uploads."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,os,traceback
root=Path('.room91qa')
paths={'v2':root/'shadow-opt/room.html','v1':root/'shadow-candidate/room.html'}
expected={'v1':'5dd523f69f065aa0954ff319316d59432aedaf285624e1af2eb8f81b4bc6d915','v2':'62212b0df5b75c6e876e96703d9d5d409da5a6f07642e4df8485aad94c5a5187'}
raws={k:p.read_bytes() for k,p in paths.items()}
assert all(hashlib.sha256(v).hexdigest()==expected[k] for k,v in raws.items())
assets={str(x.relative_to(root/'candidate')):x.read_bytes() for x in (root/'candidate/three').rglob('*.js')}
seedpath=root/'stage78-seed/gi-seed91.json';seed=seedpath.read_bytes();assert hashlib.sha256(seed).hexdigest()=='889f40e47f40b760c193527ef142144c0471cd7f22b3dc43c1fd40a77b8b2d5e'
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
  r.toneMappingExposure=1.0317451478808701;let previous=r.shadowMap.enabled;r.shadowMap.enabled=shadow;mirrorFrame534++;const start=performance.now();runtimeProfile135.begin(start,0);try{render368();}finally{runtimeProfile135.end();}
  const c=document.createElement('canvas');c.width=240;c.height=135;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(r.domElement,0,0,c.width,c.height);const data=x.getImageData(0,0,c.width,c.height).data;
  const result={data:Array.from(data),profile:window.roomRuntimeProfile135(),wallMs:performance.now()-start,status:status(),samplers:samplers()};r.shadowMap.enabled=previous;return result;
 }
 async function warm(name,count){
  window.qaFreezeLoop138=true;const first=frame(name,true),gl=r.getContext(),ext=gl.getExtension('EXT_disjoint_timer_query_webgl2');
  const measures=[];
  // Render an unmeasured steady frame once to amortize initial planar/depth state.
  r.shadowMap.needsUpdate=false;for(const l of loop.shadowCache812||[])if(l.shadow)l.shadow.needsUpdate=false;mirrorFrame534++;render368();
  for(let i=0;i<count;i++){
   r.shadowMap.needsUpdate=false;for(const l of loop.shadowCache812||[])if(l.shadow)l.shadow.needsUpdate=false;
   r.toneMappingExposure=1.0317451478808701;
   let q=null,started=false;
   if(ext&&!gl.getParameter(ext.GPU_DISJOINT_EXT)&&!gl.getQuery(ext.TIME_ELAPSED_EXT,gl.CURRENT_QUERY)){q=gl.createQuery();gl.beginQuery(ext.TIME_ELAPSED_EXT,q);started=true;}
   const t=performance.now();mirrorFrame534++;render368();const cpu=performance.now()-t,draws=r.info.render.calls,tris=r.info.render.triangles;
   if(started)gl.endQuery(ext.TIME_ELAPSED_EXT);
   const fence=gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE,0);gl.flush();
   let done=false;
   for(let j=0;j<600;j++){const v=gl.clientWaitSync(fence,0,0);if(v===gl.ALREADY_SIGNALED||v===gl.CONDITION_SATISFIED){done=true;break;}await new Promise(r=>setTimeout(r,10));}
   gl.deleteSync(fence);
   let gpu=null;if(q){for(let j=0;j<100;j++){if(gl.getQueryParameter(q,gl.QUERY_RESULT_AVAILABLE)){if(!gl.getParameter(ext.GPU_DISJOINT_EXT))gpu=gl.getQueryParameter(q,gl.QUERY_RESULT)/1e6;break;}await new Promise(r=>setTimeout(r,10));}gl.deleteQuery(q);}
   measures.push({cpuSubmitMs:cpu,completionMs:performance.now()-t,gpuMs:gpu,fenceDone:done,draws,tris});
  }
  window.qaFreezeLoop138=false;return {first,measures,extension:!!ext};
 }
 return {status,mode,testScene,frame,warm};
})();
"""
def instrument(raw):
 s=raw.decode()
 for a,b in [('start277().catch(e=>{console.error(e);',hook+'\nstart277().catch(e=>{window.qaStartupError138=String(e.stack||e);console.error(e);'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* actual QA renderer links used programs */'),('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('reflections350(t);render368();','if(!window.qaManualRender138){reflections350(t);render368();}'),('function loop(t){','function loop(t){if(window.qaFreezeLoop138){requestAnimationFrame(loop);return;}')]:
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
 return s
report={'hashes':expected,'seedSHA':hashlib.sha256(seed).hexdigest(),'errors':[],'warnings':[],'variants':{},'comparisons':{}}
def write():(root/'shadow140-report.json').write_text(json.dumps(report,indent=2))
from statistics import median
frames={}
with sync_playwright() as pw:
 br=None
 try:
  for variant,raw in raws.items():
   br=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']);source=instrument(raw);page=br.new_page(viewport={'width':480,'height':270},device_scale_factor=1)
   page.add_init_script('let qaRand138=123456789;Math.random=()=>{qaRand138=(Math.imul(1664525,qaRand138)+1013904223)>>>0;return qaRand138/4294967296;};Date.prototype.toLocaleTimeString=function(){return "12:34";};localStorage.setItem("room.graphics610",'+json.dumps(json.dumps(settings))+');window.roomGITestSeed104='+seed.decode()+';')
   page.on('pageerror',lambda e:report['errors'].append(str(e)[:1000]))
   page.on('console',lambda m:report['errors'].append(m.text[:1000]) if m.type=='error' else report['warnings'].append(m.text[:500]) if m.type=='warning' else None)
   def serve(route):
    u=route.request.url.split('room.qa/')[-1].split('?')[0]
    if u=='room.html':route.fulfill(body=source,content_type='text/html')
    elif u=='gi-seed91.json':route.fulfill(body=seed,content_type='application/json')
    elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
    else:route.fulfill(status=404)
   page.route('http://room.qa/**',serve)
   q=report['variants'][variant]={'controlled':[],'room':{},'startup':[]};write()
   page.on('requestfailed',lambda req:q['startup'].append({'path':req.url.split('room.qa/')[-1].split('?')[0],'failure':req.failure}))
   print('START',variant,hashlib.sha256(raw).hexdigest(),flush=True)
   page.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=600000)
   for attempt in range(120):
    st=page.evaluate('()=>({ready:document.readyState,hook:!!window.qaShadow138,startError:window.qaStartupError138||null,build:window.roomEngineBuild||null,errorText:(document.querySelector("#err")?.textContent||"").slice(0,200)})')
    if st['hook'] or st['startError']:break
    if attempt%10==0:q['startup'].append(st);write();print('START_WAIT',variant,attempt,st,flush=True)
    page.wait_for_timeout(5000)
   else:raise RuntimeError('Actual startup timeout '+variant)
   q['startup'].append(st);write()
   # Same actual shader, same geometry and physical source radius; compare
   # controlled profiles directly, not just threshold widths.
   for typ,gap,radius in [('directional',.06,.00465),('directional',.75,.00465),('directional',.75,.035),('directional',.75,.10),('point',.06,.24),('point',.30,.12),('point',.75,.02),('point',.75,.12),('point',.75,.24)]:
    z=page.evaluate('([a,b,c])=>qaShadow138.testScene(a,b,c,256)',[typ,gap,radius]);q['controlled'].append(z);write();print('CONTROLLED',variant,typ,gap,radius,z['width'],z['maxStep'],flush=True)
   def wait():
    for i in range(120):
     err=page.evaluate('()=>window.qaStartupError138||null')
     if err:raise RuntimeError('Actual startup: '+err)
     st=page.evaluate('()=>qaShadow138.status()');g=st['gi']
     if st.get('seed') and st['seed']['hit'] and st['seed']['fingerprint']==1740253309 and g['dayValid'] and g['artificialValid'] and not g['busy'] and st['ready']>.98 and st['lampReady']>.98:return st
     if i%10==0:print('WAIT',variant,i,json.dumps(st),flush=True)
     page.wait_for_timeout(5000)
    raise RuntimeError('exact shipped stage78 seed readiness timeout')
   for mode in ['day','mixed']:
    page.evaluate('(m)=>qaShadow138.mode(m)',mode);state=wait();q['room'][mode]={'state':state};write()
    z=page.evaluate('()=>qaShadow138.warm("room",4)');frames[(variant,mode)]=z['first'].pop('data');q['room'][mode]['frame']=z;write()
    print('ROOM',variant,mode,z['measures'],flush=True)
   page.close();br.close();br=None
  a,b=report['variants']['v1'],report['variants']['v2']
  for x,y in zip(a['controlled'],b['controlled']):
   d=[abs(i-j) for i,j in zip(x['profile'],y['profile'])];k=f"{x['type']}-{x['gap']}-{x['radius']}"
   report['comparisons'][k]={'profileMean':sum(d)/len(d),'profileMax':max(d),'widthV1':x['width'],'widthV2':y['width'],'stepV1':x['maxStep'],'stepV2':y['maxStep']}
  for mode in ['day','mixed']:
   x,y=frames[('v1',mode)],frames[('v2',mode)];d=[abs(i-j) for k,(i,j) in enumerate(zip(x,y)) if k%4!=3];q=report['comparisons'][mode]={'meanPixel':sum(d)/len(d),'maxPixel':max(d),'over2':sum(z>2 for z in d),'over8':sum(z>8 for z in d),'channels':len(d)}
   workloads={v:{(r['draws'],r['tris']) for r in report['variants'][v]['room'][mode]['frame']['measures']} for v in ['v1','v2']}
   common=workloads['v1']&workloads['v2'];q['matchedWorkloads']=[list(z) for z in common]
   for v in ['v1','v2']:
    rows=[r for r in report['variants'][v]['room'][mode]['frame']['measures'] if (r['draws'],r['tris']) in common];q[v]={'sampleCount':len(rows),**{k:median([r[k] for r in rows if r[k] is not None]) if any(r[k] is not None for r in rows) else None for k in ['cpuSubmitMs','completionMs','gpuMs','draws','tris']}}
  control=[v for k,v in report['comparisons'].items() if k not in ('day','mixed')]
  report['physicalPass']=all(v['widthV1']==v['widthV2'] and abs(v['stepV1']-v['stepV2'])<.01 and v['profileMax']<.02 for v in control)
  report['pixelPass']=all(report['comparisons'][m]['meanPixel']<=.10 and report['comparisons'][m]['over8']/report['comparisons'][m]['channels']<=.001 for m in ['day','mixed'])
  report['gpuPass']=all(not q['room'][m]['frame']['first']['samplers']['unlinked'] and q['room'][m]['frame']['first']['samplers']['max']<=16 and not q['room'][m]['frame']['first']['status']['gpu']['shaderErrors'] and all(z['fenceDone'] for z in q['room'][m]['frame']['measures']) for q in report['variants'].values() for m in ['day','mixed'])
  report['matchedCostPass']=all(report['comparisons'][m]['v1']['sampleCount']>=2 and report['comparisons'][m]['v2']['sampleCount']>=2 for m in ['day','mixed'])
  report['ok']=report['physicalPass'] and report['pixelPass'] and report['gpuPass'] and report['matchedCostPass'] and not report['errors']
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:
  write()
  if br:br.close()
print('FINAL',json.dumps({k:report.get(k) for k in ['ok','physicalPass','pixelPass','gpuPass','matchedCostPass','comparisons','errors','failure']}),flush=True)
if not report.get('ok'):raise SystemExit(1)
