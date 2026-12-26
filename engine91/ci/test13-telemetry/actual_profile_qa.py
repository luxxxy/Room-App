"""Actual paired stage74 vs telemetry-only candidate startup renderer QA.
No raw scene images; diagnostic manually invokes real probe/render path and
one accepted loop frame, using identical reduced settings. No fresh GI claim.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,traceback
root=Path('.room91qa');base=(root/'candidate/room.html').read_bytes();candidate=(root/'telemetry/room.html').read_bytes()
assert hashlib.sha256(base).hexdigest()=='3088ea3a5024995482a443291a63a9bfc11d703f47833a684f316bc8453d2e1a'
assert hashlib.sha256(candidate).hexdigest()=='3f0bf21c41b76fc2e3df6dc79541c60207813add5810ebb2b7917012f2d2e6d3'
assets={str(p.relative_to(root/'candidate')):p.read_bytes() for p in (root/'candidate/three').rglob('*.js')}
settings={"scale":50,"sun":512,"lamp":256,"mirrorSize":128,"mirrorMSAA":0,"volume":12,"volumeDepth":True,"wet":1,"probe":1,"probeSize":32,"probeRefresh":1,"geometryDetail":1,"textureDetail":1,"diagnostics":True,"fpsLimit":30,"adaptive":False}
hook=r"""
window.qaManualFrames135=true;
window.qaProfile135=(()=>{
 const have=typeof runtimeProfile135!=='undefined';
 let tracking=false,tc=0,tt=0,rc=0,rt=0,rs=0;
 function add(){if(!tracking)return;const x=r.info.render;tc+=x.calls-rc;tt+=x.triangles-rt;rc=x.calls;rt=x.triangles;}
 const reset=r.info.reset;
 r.info.reset=function(...args){if(tracking){add();rs++;}try{return reset.apply(this,args);}finally{rc=r.info.render.calls;rt=r.info.render.triangles;}};
 function begin(){tracking=true;tc=tt=rs=0;rc=r.info.render.calls;rt=r.info.render.triangles;}
 function end(){add();tracking=false;return {calls:tc,triangles:tt,resets:rs};}
 function status(){return {gpu:window.roomGPUHealth42(),graphics:window.roomGraphicsAudit124(),legacy:window.roomRenderPasses894||null,profile:window.roomRuntimeProfile135?.()||null,probeActive:probeActive355.value,blend:probeBlend356.value,localProbe:lighting278.localProbe354,gi:window.roomGI870||null,scene:{meshes:0}};}
 function probeFrame(){
  const t=performance.now();
  // Same real initialized sources; complete the current clock transition
  // to make the existing local reflection controller eligible, rather than
  // synthesizing a replacement probe or invoking unreal rendering.
  const clockTarget=(.004+.28*T.MathUtils.clamp(loop.clockEnergy324??0,0,1))*clockLevel342*T.MathUtils.clamp(gfx610.clockEnergy/100,0,3);
  clockLight324.intensity=clockTarget;
  last350=-Infinity;key350='';pending356=null;reflections350.deferSince89=t-2000;
  r.shadowMap.needsUpdate=true;
  begin();if(have)runtimeProfile135.begin(t,16);
  try{
   reflections350(t);add();const pre={calls:tc,triangles:tt,resets:rs};
   render368();
   if(have)runtimeProfile135.end();
   const counts=end();return {counts,pre,status:status()};
  }finally{if(have)runtimeProfile135.end();tracking=false;}
 }
 function acceptedFrame(){
  const t=performance.now();loop.gate91=null;begin();
  try{loop(t);const counts=end();return {counts,status:status()};}finally{tracking=false;}
 }
 function ordinaryFrame(){
  const t=performance.now();begin();if(have)runtimeProfile135.begin(t,16);
  try{render368();if(have)runtimeProfile135.end();return {counts:end(),status:status()};}
  finally{if(have)runtimeProfile135.end();tracking=false;}
 }
 return {status,probeFrame,acceptedFrame,ordinaryFrame};
})();
"""
def instrument(raw):
 s=raw.decode()
 for a,b in [('start277().catch(e=>{console.error(e);',hook+'\nstart277().catch(e=>{window.qaStartupError135=String(e.stack||e);console.error(e);'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA: actual first draws link used programs. */'),('function nextFrame119(){','function nextFrame119(){if(window.qaManualFrames135)return;'),('r.domElement.style.visibility="visible";prev=performance.now();requestAnimationFrame(loop);setTimeout(()=>run348(true),500);','r.domElement.style.visibility="visible";prev=performance.now();window.qaReady135=true;')]:
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
 return s
report={'baselineSHA':hashlib.sha256(base).hexdigest(),'candidateSHA':hashlib.sha256(candidate).hexdigest(),'settings':settings,'errors':[],'sources':{},'scope':'Actual real renderer startup fallback (no fresh GI claim), matching reduced settings; probeFrame uses existing real reflections350 then render368, acceptedFrame uses actual loop. Independent counter-reset observer checks full totals. Software timings are not phone FPS.'}
def write():(root/'telemetry-actual-report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 try:
  for variant,raw in [('baseline',base),('candidate',candidate)]:
   source=instrument(raw);p=b.new_page(viewport={'width':480,'height':270},device_scale_factor=1)
   p.add_init_script('localStorage.setItem("room.graphics610",'+json.dumps(json.dumps(settings))+');')
   p.on('pageerror',lambda e:report['errors'].append(str(e)[:1000]))
   p.on('console',lambda m:report['errors'].append(m.text[:1000]) if m.type=='error' else None)
   def serve(route):
    u=route.request.url.split('room.qa/')[-1].split('?')[0]
    if u=='room.html':route.fulfill(body=source,content_type='text/html')
    elif u=='gi-seed91.json':route.fulfill(body='null',content_type='application/json')
    elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
    else:route.fulfill(status=404)
   p.route('http://room.qa/**',serve)
   p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=240000)
   p.wait_for_function('window.qaReady135||window.qaStartupError135',timeout=240000)
   err=p.evaluate('()=>window.qaStartupError135||null')
   if err:raise RuntimeError('Actual startup: '+err)
   a=report['sources'][variant]={'initial':p.evaluate('()=>qaProfile135.status()'),'frames':{}}
   for name in ['probeFrame','acceptedFrame','ordinaryFrame']:
    q=p.evaluate('(n)=>qaProfile135[n]()',name)
    a['frames'][name]=q;write()
    print('FRAME',variant,name,json.dumps({'counts':q['counts'],'pre':q.get('pre'),'legacy':q['status']['legacy'],'profile':q['status']['profile']}),flush=True)
   p.close()
  x=report['sources']['candidate']['frames'];baseFrames=report['sources']['baseline']['frames']
  def gate(q):
   p=q['status']['profile'];f=p['frame'];a=q['counts'];ps=p['passes']
   return f['totalCalls']==a['calls'] and f['totalTriangles']==a['triangles'] and f['resetCount']==a['resets'] and f['counterAnomalies']==0 and sum(v['calls'] for v in ps.values())==a['calls'] and sum(v['triangles'] for v in ps.values())==a['triangles'] and f['preRenderCalls']+f['render368Calls']+f['postRenderCalls']==a['calls']
  report['counterPass']=all(gate(q) for q in x.values())
  q=x['probeFrame'];f=q['status']['profile']['frame'];ps=q['status']['profile']['passes']
  report['probePass']=f['preRenderCalls']==q['pre']['calls'] and f['preRenderTriangles']==q['pre']['triangles'] and f['preRenderCalls']>0 and ps['probeCapture']['calls']>0 and ps['probeCapture']['renderInvocations']==6 and ps['pmrem']['calls']>0 and f['totalCalls']>f['legacyRender368Calls']
  report['baselineGap']=baseFrames['probeFrame']['counts']['calls']-baseFrames['probeFrame']['status']['legacy']['totalCalls']
  report['gpuPass']=all(not q['status']['gpu']['contextLost'] and q['status']['gpu']['shaderErrors']==0 for s in report['sources'].values() for q in s['frames'].values())
  report['ok']=not report['errors'] and report['counterPass'] and report['probePass'] and report['gpuPass'] and report['baselineGap']>0
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();b.close()
print('FINAL',json.dumps({k:report.get(k) for k in ('ok','counterPass','probePass','baselineGap','gpuPass','failure','errors')}),flush=True)
if not report.get('ok'):raise SystemExit(1)
