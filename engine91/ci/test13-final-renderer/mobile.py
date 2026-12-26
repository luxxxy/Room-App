"""Final exact stage76 actual mobile HDR/graphics regression, numeric only.
Tests actual production startup renderer before requiring GI; fresh GI is
covered by separate exact focused test and APK seed gate."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,traceback
root=Path('.room91qa');candidate=root/'candidate';raw=(candidate/'room.html').read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha=='23fceeb11db6fab7c4ffe793130f4921cd15e5b23f4ed824edc62319f2cfdc52'
assets={str(p.relative_to(candidate)):p.read_bytes() for p in (candidate/'three').rglob('*.js')}
settings={"scale":50,"sun":512,"lamp":256,"mirrorSize":128,"mirrorMSAA":0,"volume":0,"wet":0,"probe":0,"geometryDetail":1,"textureDetail":1,"giAtlas":50,"giGrid":50,"giSamples":1,"giBounces":2,"lampAtlas":50,"diagnostics":True,"fpsLimit":30,"adaptive":False,"horizonAO":False,"volumeDepth":False,"giIdle":False}
report={'sha':sha,'settings':settings,'errors':[],'warnings':[],'scope':'Actual mobile-sized Chromium WebGL2 renderer, reduced identical prior broad settings, HDR output ratio and graphics defaults, no physical Android FPS claim. Fresh transport separately verified.'}
# Identify actual startup failures rather than time out; do not alter any
# scene, shader, render quality or schedule. Suppress unrelated console data.
source=raw.decode();a='start277().catch(e=>{console.error(e);';assert source.count(a)==1;source=source.replace(a,'start277().catch(e=>{window.qaMobileStartupError=String(e.stack||e);console.error(e);')
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 c=b.new_context(viewport={'width':720,'height':480},device_scale_factor=2,is_mobile=True,has_touch=True);p=c.new_page()
 p.add_init_script('localStorage.setItem("room.graphics610",'+json.dumps(json.dumps(settings))+');')
 p.on('pageerror',lambda e:report['errors'].append(str(e)[:1000]))
 p.on('console',lambda m:report['errors'].append(m.text[:1000]) if m.type=='error' else report['warnings'].append(m.text[:500]) if m.type=='warning' else None)
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=source,content_type='text/html')
  elif u=='gi-seed91.json':route.fulfill(body='null',content_type='application/json')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 p.route('http://room.qa/**',serve)
 def status():return p.evaluate("""()=>({startupError:window.qaMobileStartupError||null,build:window.roomEngineBuild||null,passes:window.roomRenderPasses894||null,hdr:window.roomHDR840?.()||null,graphics:window.roomGraphicsAudit124?.()||null,gpu:window.roomGPUHealth42?.()||null,profile:window.roomRuntimeProfile135?.()||null,dpr:devicePixelRatio,canvas:[...document.querySelectorAll('canvas')].filter(c=>c.style.visibility==='visible').map(c=>({width:c.width,height:c.height,clientWidth:c.clientWidth,clientHeight:c.clientHeight}))})""")
 try:
  p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=240000)
  p.wait_for_function('window.qaMobileStartupError||(window.roomRenderPasses894?.hdr&&window.roomRenderPasses894.outputRatio>window.roomRenderPasses894.ratio)',timeout=300000)
  s=status();report['state']=s
  assert not s['startupError'],s['startupError'];assert s['build']['stage']==76,s['build']
  passes=s['passes'];gpu=s['gpu'];defs=s['graphics']['defaults']
  report['hdrPass']=passes['hdr'] is True and passes['outputRatio']>passes['ratio'] and s['hdr']['format']=='RGBA16F' and s['hdr']['active']
  report['defaultsPass']=defs['adaptive'] is False and defs['sunShadows'] and defs['lampShadows'] and defs['probe']==1 and defs['giSamples']>0
  report['gpuPass']=gpu['shaderErrors']==0 and not gpu['contextLost']
  report['ok']=report['hdrPass'] and report['defaultsPass'] and report['gpuPass'] and not report['errors']
 except Exception as e:
  report['failure']=str(e);traceback.print_exc()
  try:report['state']=status()
  except Exception:pass
 finally:
  (root/'test13-final-mobile-report.json').write_text(json.dumps(report,indent=2));b.close()
print('FINAL',json.dumps({k:report.get(k) for k in ['ok','hdrPass','defaultsPass','gpuPass','failure','errors']}),flush=True)
if not report.get('ok'):raise SystemExit(1)
