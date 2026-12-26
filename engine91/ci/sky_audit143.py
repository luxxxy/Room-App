"""Diagnostic-only exact source/receiver audit. No product patch or private image exports."""
from pathlib import Path
import math,json,hashlib,traceback,re
from playwright.sync_api import sync_playwright
ROOT=Path('.room91qa')
BASE='aee2cce2b08fd927b98bb5c9aafee2867e10349fb67e75d601021699201598c8'
raw=(ROOT/'candidate/combined-qa.html').read_bytes();assert hashlib.sha256(raw).hexdigest()==BASE
assets={str(p.relative_to(ROOT/'candidate')):p.read_bytes() for p in (ROOT/'candidate/three').rglob('*.js')}
CPU=r"""
window.roomSkyAuditCpu143=function(points){
 const out=[],S=24,area=3*.67*1.33/(3*S*S);
 for(const item of points){
  const p=item.p,n=item.n||[0,1,0];let form=0,opaque=0,glass=0,full=0,visible=0,blocked=0,unweighted=0;
  // Actual geometry BVH and source law. Deterministic stratified 1728 rays.
  for(let pane=0;pane<3;pane++)for(let y=0;y<S;y++)for(let x=0;x<S;x++){
   const q=windowSample95((pane+(x+.5)/S)/3,(y+.5)/S);
   const v=q.map((a,k)=>a-p[k]),r=Math.hypot(...v),c=Math.max(0,dot320(n,v)/r),wc=Math.max(0,-v[2]/r);
   if(!(c>0&&wc>0))continue;
   const w=area*c*wc/(Math.PI*r*r);form+=w;
   if(!windowVisible95(p,q)){blocked++;continue;}visible++;opaque+=w;
   const g=glassSegment140(p,q,glassPlanes140),t=fabricTransmission831(p,q);
   glass+=w*g;full+=w*g*t;unweighted+=g*t;
  }
  let coarse=0,coarseVisible=0;
  for(let a=0;a<3;a++)for(let b=0;b<3;b++){
   const q=[(a-1)*.88,1.15+b*.50,-3.225];if(visible321(p,q)){coarseVisible++;coarse+=transmission350(p,q);}
  }
  out.push({...item,form,opaque,glass,full,visible,blocked,coarse:coarse/9,coarseVisible,unweighted:unweighted/Math.max(1,visible),weightedTransmission:full/Math.max(1e-12,opaque),exactVis:full/Math.max(1e-12,form)});
 }
 return out;
};
"""
hook=r"""
window.qaManualRender137=true;window.qaFixedWeather129=true;
window.qaSky143=(()=>{
 function settle(){const e=document.getElementById('hour361');auto361=false;e.value='720';e.dispatchEvent(new Event('input',{bubbles:true}));if(on)document.querySelector('#light').click();if(tvOn292)document.querySelector('#tv').click();for(let i=0;i<60;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}scene.updateMatrixWorld(true);}
 function state(){return {gi:window.roomGICacheAudit64(),ready:[daylightReady832.value,lampReady374.value,tvReady840.value],contact:window.roomContact108?.(),sky:{color:skyColor.toArray(),weight:spatial281.day.value,dayIntensity:day.intensity,trans:window.roomCurtainTransport136(),hemi:hemis.map(h=>h.intensity),diffuse303:diffuse303.intensity,windowFalloff:windowFill266.intensity,proxy:windowDiffuse309.map(w=>w.intensity)},gpu:window.roomGPUHealth42(),exposure:r.toneMappingExposure};}
 function gpuPoints(points){
  const target=new T.WebGLRenderTarget(8,8,{type:T.FloatType,depthBuffer:true,stencilBuffer:false}),cam=new T.OrthographicCamera(-.012,.012,.012,-.012,.001,.1),px=new Float32Array(8*8*4);
  const old={target:r.getRenderTarget(),tone:r.toneMapping,e:r.toneMappingExposure,bg:scene.background,view:lightView840.value,shadow:r.shadowMap.autoUpdate,clear:r.getClearColor(new T.Color()),alpha:r.getClearAlpha(),output:r.outputColorSpace};let out=[];
  try{r.setRenderTarget(target);r.toneMapping=T.NoToneMapping;r.outputColorSpace=T.LinearSRGBColorSpace;r.toneMappingExposure=1;scene.background=null;r.setClearColor(0,1);r.shadowMap.autoUpdate=false;
   for(const item of points){const [x,y,z]=item.p;cam.position.set(x,y+.02,z);cam.up.set(0,0,-1);cam.lookAt(x,y-.025,z);cam.updateMatrixWorld(true);const row={...item};
    for(const [key,mode,view] of [['albedo',0,5],['formVisSupport',1,0],['escapeContactWorld',2,0],['unitRaw',3,0],['unitActual',4,0],['probeValidity',5,0],['lumDayIngress',6,0],['actualSkyDirect',7,0],['actualSkyBounce',8,0],['artificialResidualSky',9,0],['standardDiffuse',10,0],['actualDirect',0,1],['actualIndirect',0,2]]){
     skyAudit143Mode.value=mode;lightView840.value=view;r.render(scene,cam);r.readRenderTargetPixels(target,0,0,8,8,px);
     let n=0,v=[0,0,0];for(let i=0;i<px.length;i+=4){if([px[i],px[i+1],px[i+2]].every(Number.isFinite)){v[0]+=px[i];v[1]+=px[i+1];v[2]+=px[i+2];n++;}}
     row[key]=v.map(x=>x/Math.max(1,n));row[key+'Finite']=n;
    }
    out.push(row);
   }
  }finally{skyAudit143Mode.value=0;r.setRenderTarget(old.target);r.toneMapping=old.tone;r.toneMappingExposure=old.e;r.outputColorSpace=old.output;scene.background=old.bg;lightView840.value=old.view;r.shadowMap.autoUpdate=old.shadow;r.setClearColor(old.clear,old.alpha);target.dispose();}
  return out;
 }
 function samplers(){const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);return (r.info.programs||[]).map(p=>{const pr=p.program,k=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let i=0;i<k;i++){let u=gl.getActiveUniform(pr,i);if(u&&types.has(u.type))count+=u.size;}return {count,linked:gl.getProgramParameter(pr,gl.LINK_STATUS)};});}
 return {settle,state,gpuPoints,samplers};
})();
"""
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b)
rep('const spatial281={day:', 'const skyAudit143Mode={value:0};const spatial281={day:')
# Inject only into the local bake scope with actual geometry ray320/transmission.
rep("if(typeof Worker!=='undefined'&&(navigator.deviceMemory||4)>2&&(!solar118.worker||solar118.key!==solarKey118)){", CPU+"\nif(typeof Worker!=='undefined'&&(navigator.deviceMemory||4)>2&&(!solar118.worker||solar118.key!==solarKey118)){")
rep('shader.uniforms.roomSky361={value:skyColor};','shader.uniforms.roomSky361={value:skyColor};shader.uniforms.skyAudit143Mode=skyAudit143Mode;')
rep('uniform vec3 roomSky361;\\n','uniform vec3 roomSky361; uniform float skyAudit143Mode;\\n')
rep('if(roomDay281>0.008){','vec3 auditSky143=vec3(0.0);if(roomDay281>0.008){')
rep('float lum329=dot(directional316,vec3(0.2126,0.7152,0.0722));','float lum329=dot(directional316,vec3(0.2126,0.7152,0.0722));vec3 rawDirectional143=directional316;')
# After all sky contribution variables exist; standard diffuse immediately
# before source-specific additions and actual post-world-contact factors.
marker='reflectedLight.indirectDiffuse*=mix(occlusion281,0.82*contact312,roomDay281);'
diag=r"""
if(skyAudit143Mode>0.0){
 float wc143=worldContact108(roomPos281,wn312,receiver123);
 vec3 unit143=material.diffuseColor*roomGIGain701*roomSky361*roomDay281*contact312*wc143;
 if(skyAudit143Mode==1.0)auditSky143=vec3(roomWindowForm91(roomPos281,wn312),vis313,receiverSupport123);
 else if(skyAudit143Mode==2.0)auditSky143=vec3(escape111,contact312,wc143);
 else if(skyAudit143Mode==3.0)auditSky143=rawDirectional143;
 else if(skyAudit143Mode==4.0)auditSky143=directional316;
 else if(skyAudit143Mode==5.0)auditSky143=vec3(probeSupport91,light314.r,front316.r);
 else if(skyAudit143Mode==6.0)auditSky143=vec3(lum329,roomDay281,roomIngress136);
 else if(skyAudit143Mode==7.0)auditSky143=unit143*vec3(min(irradiance312*.30,.60));
 else if(skyAudit143Mode==8.0)auditSky143=unit143*directional316*1.20;
 else if(skyAudit143Mode==9.0)auditSky143=unit143*vec3(bounce312*roomIngress136*escape111*mix(.65,min(.65,.18*(1.0-smoothstep(.015,.12,lum329))+.24*(1.0-probeSupport91)*smoothstep(.04,.25,vis313)),daylightReady832));
 else if(skyAudit143Mode==10.0)auditSky143=reflectedLight.indirectDiffuse*wc143;
}
"""
rep(marker,marker+diag)
rep("reflectedLight.indirectDiffuse*=worldContact108(roomPos281,wn312,receiver123);\n`);};m.customProgramCacheKey", "reflectedLight.indirectDiffuse*=worldContact108(roomPos281,wn312,receiver123);\n`);shader.fragmentShader=shader.fragmentShader.replace('#include <opaque_fragment>','if(skyAudit143Mode>0.0)outgoingLight=auditSky143;\\n#include <opaque_fragment>');};m.customProgramCacheKey")
rep("-energy140-emitter141';m.needsUpdate=true;return true;}","-energy140-emitter141-audit143';m.needsUpdate=true;return true;}")
for a,b in [('start277().catch(e=>{console.error(e);',hook+'\nstart277().catch(e=>{window.qaStartupError143=String(e.stack||e);console.error(e);'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* actual first draws link used programs */'),('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('reflections350(t);render368();','if(!window.qaManualRender137){reflections350(t);render368();}')]:rep(a,b)
points=[]
# Actual identical V2 open and sheltered groups from ray classification.
# Additional centre floor points are separately labelled, not asserted free
# until exact aperture tracing and actual rendered albedo confirm receiver.
for x,z in [(1.6,-2.3),(1.6,-2.05),(1.35,-1.8),(1.6,-1.8),(1.35,-1.55),(1.6,-1.55)]:points.append({'group':'open','p':[x,.023,z]})
for x in [-1.4,-1.15,-.9,-.65,-.4,-.15]:points.append({'group':'sheltered','p':[x,.023,-2.05]})
for x,z in [(0,0),(.5,0),(.8,-.4),(.85,-2.3),(.25,-.6),(-1.5,1.8)]:points.append({'group':'survey','p':[x,.023,z]})
report={'sha':BASE,'scope':'Diagnostic-only actual BVH quadrature and instrumented shader contributions, no scene visual export.', 'errors':[]}
def write():(ROOT/'sky-audit143-report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 page=b.new_page(viewport={'width':480,'height':270},device_scale_factor=1)
 page.add_init_script('localStorage.removeItem("room.graphics610");')
 page.on('pageerror',lambda e:report['errors'].append(str(e)[:800]))
 page.on('console',lambda m:report['errors'].append(m.text[:800]) if m.type=='error' and '404' not in m.text else None)
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=s,content_type='text/html')
  elif u=='gi-seed91.json':route.fulfill(body='{}',content_type='application/json')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 page.route('http://room.qa/**',serve)
 try:
  page.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=180000)
  page.wait_for_function('window.qaSky143&&window.roomHardMaterials129?.().applied',timeout=180000)
  page.evaluate('()=>qaSky143.settle()')
  for i in range(240):
   st=page.evaluate('()=>qaSky143.state()');gi=st['gi']
   if i%10==0:print('GI WAIT',i,st['ready'],gi,flush=True)
   if gi['dayValid'] and gi['artificialValid'] and not gi['busy'] and min(st['ready'])>.98 and st['contact']['valid'] and st['contact']['strength']>0 and st['contact']['shelterReady']>.98:break
   page.wait_for_timeout(5000)
  else:raise RuntimeError('fresh combined GI readiness timeout')
  report['state']=st;write()
  report['cpu']=page.evaluate('(p)=>window.roomSkyAuditCpu143(p)',points);write()
  # Each chunk 3 receivers, avoid losing all evidence if one capture fails.
  report['gpu']=[]
  for i in range(0,len(points),3):
   report['gpu']+=page.evaluate('(p)=>qaSky143.gpuPoints(p)',points[i:i+3]);write();print('GPU RECEIVERS',len(report['gpu']),flush=True)
  report['samplers']=page.evaluate('()=>qaSky143.samplers()');report['finalState']=page.evaluate('()=>qaSky143.state()')
  report['ok']=not report['errors'] and len(report['cpu'])==len(report['gpu'])==len(points) and all(x['linked'] and x['count']<=16 for x in report['samplers']) and not report['finalState']['gpu']['shaderErrors']
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();b.close()
print('FINAL',report.get('ok'),len(report.get('cpu',[])),len(report.get('gpu',[])),flush=True)
if not report.get('ok'):raise SystemExit(1)
