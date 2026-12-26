"""Actual app renderer with numeric-only QA. No scene images saved or uploaded."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,os,traceback
root=Path('.room91qa');phase=os.environ['QA_PHASE']
assert phase in ('day','night')
p=root/'candidate';raw=(p/'room.html').read_bytes()
sha=hashlib.sha256(raw).hexdigest()
assert sha=='23fceeb11db6fab7c4ffe793130f4921cd15e5b23f4ed824edc62319f2cfdc52'
assets={str(x.relative_to(p)):x.read_bytes() for x in (p/'three').rglob('*.js')}
hook=r"""
window.qaFixedWeather129=true;
window.qaCurtain136=(()=>{
 const views={window:[[.22,1.46,1.58],[-.20,1.36,-2.36],66],interior:[[-.30,1.42,-.75],[.50,1.18,2.1],67]};
 function setLight(mode){
  lightView840.value=0;
  const e=document.getElementById('hour361');auto361=false;e.value=mode==='day'?'720':'0';e.dispatchEvent(new Event('input',{bubbles:true}));
  if(on!==(mode==='lamp'))document.querySelector('#light').click();if(tvOn292)document.querySelector('#tv').click();for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}
  scene.updateMatrixWorld(true);tickSolar118(performance.now());
 }
 function curtains(mode){
  const wantOpen=mode==='open',wantDrapes=mode==='closed';
  if(tulleOpen342!==wantOpen)devices342[0].get().run();
  for(let i=0;i<2;i++)if(devices135.drapes[i]!==wantDrapes)drapeAction135(i).run();
  for(let j=0;j<90;j++){animate342(.15);animateDevices135(.15);lighting278(.15,true);}
  scene.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;
 }
 function atlas(){
  let sumV=0,sumD=0,sumL=0,sumTV=0,n=atlas313.length/4;
  for(let a=0;a<atlas313.length;a+=4){sumV+=T.DataUtils.fromHalfFloat(atlas313[a]);sumD+=.2126*T.DataUtils.fromHalfFloat(atlas313[a+1])+.7152*T.DataUtils.fromHalfFloat(atlas313[a+2])+.0722*T.DataUtils.fromHalfFloat(atlas313[a+3]);}
  for(let a=0;a<lampData374.length;a+=4){for(let k=0;k<3;k++){sumL+=T.DataUtils.fromHalfFloat(lampData374[a+k]);sumTV+=T.DataUtils.fromHalfFloat(tvData376[a+k]);}}
  function sample(p){const t=[(p[0]+2.5)/5*(nx313-1),p[1]/2.65*(ny313-1),(p[2]+3.04)/5.9*(nz313-1)].map((x,i)=>Math.max(0,Math.min([nx313,ny313,nz313][i]-1,Math.round(x))));const a=4*(t[0]+nx313*(t[1]+ny313*t[2]));return Array.from(atlas313.subarray(a,a+4),T.DataUtils.fromHalfFloat);}
  return {visibility:sumV/n,day:sumD/n,lamp:sumL/(lampData374.length*.75),tv:sumTV/(tvData376.length*.75),samples:{bed:sample([-.1,.85,-1.55]),table:sample([-1.0,.62,-.75]),floor:sample([.1,.10,.5]),wall:sample([.2,1.45,2.3]),ceiling:sample([.1,2.49,.1])}};
 }
 function state(){return {hour:hour361,sky:skyPower,day:day.intensity,lamp:light.intensity,tv:tvOn292,dayReady:daylightReady832.value,lampReady:lampReady374.value,probe:probeActive355.value,blend:probeBlend356.value,gi:window.roomGICacheAudit64(),seed:window.roomGISeed104,gpu:window.roomGPUHealth42(),exposure:r.toneMappingExposure,atlas:atlas(),drapes:window.roomDevices135().drapes,tulle:cloth.scale.x,source:{hemis:hemis.map(x=>x.intensity),diffuse:diffuse303.intensity,window:windowFill266.intensity,solar:solarFlux118.value.toArray(),solarCurrent:!!window.roomSolar118?.geometryCurrent,solarPending:!!solar118.pending,solarBlend:!!solar118.blend,probeCurrent:key350===probeGeometry78()+'|'+Math.floor(hour361*2)+'|'+Math.round(cover363*8)+'|'+Math.round(fog364*4)+'|'+season362+'|'+latitude362+'|'+heading362+'|'+[skyIndex,on,tvOn292,tvLevel712,clockLevel342,gfx610.lampEnergy,gfx610.tvEnergy,gfx610.clockEnergy].join('|'),probePending:!!pending356},transport:window.roomCurtainTransport136?.()??null};}
 const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);
 function sampler(){return (r.info.programs||[]).map(p=>{const pr=p.program,n=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let i=0;i<n;i++){const u=gl.getActiveUniform(pr,i);if(u&&types.has(u.type))count+=u.size;}return {count,linked:gl.getProgramParameter(pr,gl.LINK_STATUS)};});}
 // Read aggregate luminance on the actual rendered framebuffer only, no PNG,
 // pixels, scene texture, or image bytes returned to runner or artifact.
 function measure(){
  const c=document.createElement('canvas');c.width=240;c.height=135;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(r.domElement,0,0,c.width,c.height);const data=x.getImageData(0,0,c.width,c.height).data;
  function region(x0,y0,x1,y1){let mean=0,lin=0,n=0,dark=0,bright=0,min=1,max=0;const lc=v=>v<.04045?v/12.92:((v+.055)/1.055)**2.4;
   for(let y=y0;y<y1;y++)for(let x=x0;x<x1;x++){const i=4*(x+y*c.width),v=.2126*data[i]/255+.7152*data[i+1]/255+.0722*data[i+2]/255,l=.2126*lc(data[i]/255)+.7152*lc(data[i+1]/255)+.0722*lc(data[i+2]/255);mean+=v;lin+=l;n++;dark+=v<.06;bright+=v>.7;min=Math.min(min,v);max=Math.max(max,v);}
   return {mean:mean/n,linear:lin/n,dark:dark/n,bright:bright/n,min,max,n};}
  return {full:region(0,0,240,135),center:region(45,28,195,112),floor:region(40,85,200,130),upper:region(40,10,200,55)};
 }
 function capture(name,mode){
  const [p,t,fov]=views[name];camera.position.set(...p);camera.lookAt(new T.Vector3(...t));camera.fov=fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);
  r.toneMappingExposure=1.0317451478808701;lightView840.value=mode||0;r.shadowMap.needsUpdate=true;render368();
  const q={pixels:measure(),state:state(),camera:camera.position.toArray(),quaternion:camera.quaternion.toArray(),fov,sampler:sampler()};lightView840.value=0;return q;
 }
 return {setLight,curtains,state,capture};
})();"""
s=raw.decode()
for a,b in [('start277().catch(e=>',hook+'\nstart277().catch(e=>'),('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* actual QA renders link programs */'),('reflections350(t);render368();','reflections350(t);if(!window.qaFixedWeather129)render368();')]:
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
report={'sha':sha,'phase':phase,'stage':76,'frames':{},'errors':[]}
def write():(root/'curtain-report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 page=b.new_page(viewport={'width':960,'height':540},device_scale_factor=1)
 page.on('pageerror',lambda e:report['errors'].append(str(e)[:800]))
 page.on('console',lambda m:report['errors'].append(m.text[:800]) if m.type=='error' and '404' not in m.text else None)
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=s,content_type='text/html')
  elif u=='gi-seed91.json':route.fulfill(body='{}',content_type='application/json')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 page.route('http://room.qa/**',serve)
 def wait(mode,geom):
  for i in range(340):
   st=page.evaluate('()=>qaCurtain136.state()');gi=st['gi']
   if i%10==0:print('WAIT',geom,mode,i,json.dumps({k:st[k] for k in ('hour','dayReady','lampReady','probe','blend','gi','transport')}),flush=True)
   if gi['dayValid'] and gi['artificialValid'] and not gi['busy'] and st['dayReady']>.98 and st['lampReady']>.98 and st['probe']==1 and st['blend']>.99 and st['source']['probeCurrent'] and not st['source']['probePending'] and ((mode=='day' and st['day']>.01 and st['lamp']<.01 and st['source']['solarCurrent'] and not st['source']['solarBlend'] and max(st['source']['solar'])>.01) or (mode=='lamp' and st['lamp']>1 and st['day']<.01 and max(st['source']['solar'])<1e-8)):return st
   page.wait_for_timeout(5000)
  raise RuntimeError('GI/probe readiness timeout '+geom+' '+mode)
 def capture(label,view,mode=0):
  q=page.evaluate('([n,m])=>qaCurtain136.capture(n,m)',[view,mode]);report['frames'][label+'-'+view]=q;write()
  print('FRAME',label,view,'samplers',max(x['count'] for x in q['sampler']),'luminance',q['pixels']['center']['mean'],flush=True)
 try:
  page.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=180000)
  page.wait_for_function('window.qaCurtain136&&window.roomHardMaterials129?.().applied',timeout=180000)
  if phase=='night':
   for geom in ('open','closed'):
    page.evaluate("(g)=>{qaCurtain136.setLight('lamp');qaCurtain136.curtains(g)}",geom)
    page.wait_for_timeout(2500)
    report.setdefault('settled',{})[geom+'-lamp']=wait('lamp',geom);write()
    capture(geom+'-lamp','interior');capture(geom+'-lamp-direct','interior',1);capture(geom+'-lamp-indirect','interior',2)
  else:
   page.evaluate("()=>{qaCurtain136.setLight('day');qaCurtain136.curtains('open')}")
   page.wait_for_timeout(2500)
   report.setdefault('settled',{})['open-day']=wait('day','open');write()
   for v in ('window','interior'):capture('open-day',v)
   capture('open-day-direct','interior',1);capture('open-day-indirect','interior',2)
   # Partial sheer closure: immediate only (previous exact stage validated
   # the settled state); next full bake tests both opaque curtains.
   page.evaluate("()=>qaCurtain136.curtains('tulle')");capture('tulle-day-immediate','interior')
   for geom in ('closed','reopen'):
    page.evaluate("(g)=>qaCurtain136.curtains(g==='reopen'?'open':g)",geom)
    capture(geom+'-day-immediate','interior')
    page.wait_for_timeout(2500)
    report['settled'][geom+'-day']=wait('day',geom);write()
    for v in ('window','interior'):capture(geom+'-day',v)
    if geom=='closed':
     capture(geom+'-day-direct','interior',1);capture(geom+'-day-indirect','interior',2)
  programs=[x for f in report['frames'].values() for x in f['sampler']]
  report['maxSamplers']=max(x['count'] for x in programs)
  # Actual scene-level result: preserve day and lamp sources separately.
  fr=report['frames'];mean=lambda k:fr[k]['pixels']['center']['mean']
  if phase=='day':
   report['metrics']={'open':mean('open-day-interior'),'closed':mean('closed-day-interior'),'reopen':mean('reopen-day-interior'),'tulleImmediate':mean('tulle-day-immediate-interior'),'closedImmediate':mean('closed-day-immediate-interior'),'reopenImmediate':mean('reopen-day-immediate-interior')}
   m=report['metrics'];report['effectPass']=m['open']>.03 and 0<m['closed']<m['open']*.6 and m['closedImmediate']<m['open']*.75 and .75<m['reopen']/m['open']<1.25
  else:
   report['metrics']={'open':mean('open-lamp-interior'),'closed':mean('closed-lamp-interior'),'openLampAtlas':fr['open-lamp-interior']['state']['atlas']['lamp'],'closedLampAtlas':fr['closed-lamp-interior']['state']['atlas']['lamp']}
   m=report['metrics'];report['metrics']['directRatio']=mean('closed-lamp-direct-interior')/mean('open-lamp-direct-interior');report['metrics']['indirectRatio']=mean('closed-lamp-indirect-interior')/mean('open-lamp-indirect-interior');report['effectPass']=m['open']>.03 and .75<m['closed']/m['open']<1.35 and .85<m['closedLampAtlas']/m['openLampAtlas']<1.15 and .90<m['directRatio']<1.10 and .80<m['indirectRatio']<1.20
  report['ok']=report['effectPass'] and len(report['frames'])==(6 if phase=='night' else 13) and not report['errors'] and report['maxSamplers']<=16 and all(x['linked'] for x in programs) and all(f['state']['gpu']['shaderErrors']==0 for f in report['frames'].values())
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();b.close()
if not report.get('ok'):raise SystemExit(1)
