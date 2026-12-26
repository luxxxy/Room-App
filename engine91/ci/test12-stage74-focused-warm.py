"""QA-only exact stage74 browser persisted-cache cold/warm diagnostic.
Runs only cache path at broad suite's reduced settings. No images, no source changes.
Shipped seed deliberately unavailable so warm hit must come from this same origin's browser store.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,time,traceback
root=Path('.room91qa');candidate=root/'candidate';raw=(candidate/'room.html').read_bytes()
sha=hashlib.sha256(raw).hexdigest();assert sha=='3088ea3a5024995482a443291a63a9bfc11d703f47833a684f316bc8453d2e1a'
assets={str(p.relative_to(candidate)):p.read_bytes() for p in (candidate/'three').rglob('*.js')}
settings={"scale":50,"sun":512,"lamp":256,"mirrorSize":128,"mirrorMSAA":0,"volume":0,"wet":0,"probe":0,"geometryDetail":1,"textureDetail":1,"giAtlas":50,"giGrid":50,"giSamples":1,"giBounces":2,"lampAtlas":50,"diagnostics":True,"fpsLimit":30,"adaptive":False,"horizonAO":False,"volumeDepth":False,"giIdle":False}
source=raw.decode()
# Skip unrelated full-scene warmup and redundant frame rendering on software
# Chromium, preserving actual startup, cache access, geometry, GI workers and
# their readiness/persistence code. First actual startup render is retained.
for a,b in [('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA focused GI cache; first actual startup render retained. */'),('reflections350(t);render368();','reflections350(t);/* QA cache path only, no repeated software draws */'),('start277().catch(e=>{console.error(e);','start277().catch(e=>{window.qaWarmStartupError=String(e.stack||e);console.error(e);')]:
 assert source.count(a)==1,(a,source.count(a));source=source.replace(a,b)
report={'sha':sha,'settings':settings,'errors':[],'warnings':[],'states':{},'scope':'Actual browser cold persist then same-origin warm reload; no shipped seed, reduced broad QA settings; focused cache/transport path not performance benchmark.'}
def write():(root/'stage74-focused-warm-cache.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 c=b.new_context(viewport={'width':960,'height':540},device_scale_factor=1);p=c.new_page()
 p.on('pageerror',lambda e:report['errors'].append(str(e)[:1000]))
 p.on('console',lambda m:report['errors'].append(m.text[:1000]) if m.type=='error' else report['warnings'].append(m.text[:500]) if m.type=='warning' else None)
 p.add_init_script('localStorage.setItem("room.graphics610",'+json.dumps(json.dumps(settings))+');')
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=source,content_type='text/html')
  elif u=='gi-seed91.json':route.fulfill(body='null',content_type='application/json')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 p.route('http://room.qa/**',serve)
 def state():
  return p.evaluate("""()=>({startupError:window.qaWarmStartupError||null,build:window.roomEngineBuild||null,gi:window.roomLightingProgress800||null,valid:window.roomGI870||null,cache:window.roomGIFast91||null,persist:window.roomGICompletePersist91||null,geometry:window.roomGIGeometry91||null,packet:window.roomGIPacket91||null,gpu:window.roomGPUHealth42?.()||null,firstPaint:!!document.querySelector('canvas')&&getComputedStyle(document.querySelector('canvas')).visibility!=='hidden'})""")
 def wait(phase,launch):
  for i in range(120):
   s=state();report['states'][phase]=s;write()
   if s['startupError']:raise RuntimeError('Startup '+phase+': '+s['startupError'])
   if i%6==0:print('STATE',phase,i,json.dumps({k:s[k] for k in ('cache','persist','valid','firstPaint','startupError')}),flush=True)
   v=s['valid'] or {};cache=s['cache'] or {};persist=s['persist'] or {}
   if v.get('daylightValid') and v.get('artificialValid') and cache.get('fingerprint') is not None and (phase=='warm' or persist.get('ok')):
    s['elapsedIncludingLaunchMs']=int((time.monotonic()-launch)*1000);report['states'][phase]=s;write();return s
   p.wait_for_timeout(5000)
  raise RuntimeError(phase+' cache readiness timeout, state retained')
 try:
  launch=time.monotonic();p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=240000)
  cold=wait('cold',launch)
  # The same entry must survive browser reload; no new context or altered setting.
  launch=time.monotonic();p.reload(wait_until='domcontentloaded',timeout=240000);warm=wait('warm',launch)
  report['fingerprintPass']=not cold['cache']['hit'] and cold['persist']['ok'] and warm['cache']['hit'] and cold['cache']['fingerprint']==cold['persist']['fingerprint']==warm['cache']['fingerprint']
  report['gpuPass']=all(s['gpu'] and not s['gpu']['contextLost'] and s['gpu']['shaderErrors']==0 for s in (cold,warm))
  report['ok']=report['fingerprintPass'] and report['gpuPass'] and not report['errors']
 except Exception as e:
  report['failure']=str(e);traceback.print_exc()
 finally:
  write();b.close()
print('FINAL',json.dumps({k:report.get(k) for k in ('ok','fingerprintPass','gpuPass','failure','errors')}),flush=True)
if not report.get('ok'):raise SystemExit(1)
