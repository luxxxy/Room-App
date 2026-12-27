"""Diagnostic-only exact authored exterior radiance and aperture blockers."""
from pathlib import Path
import math,json,hashlib,traceback
from playwright.sync_api import sync_playwright
ROOT=Path('.room91qa')
BASE='aee2cce2b08fd927b98bb5c9aafee2867e10349fb67e75d601021699201598c8'
raw=(ROOT/'candidate/combined-qa.html').read_bytes();assert hashlib.sha256(raw).hexdigest()==BASE
assets={str(p.relative_to(ROOT/'candidate')):p.read_bytes() for p in (ROOT/'candidate/three').rglob('*.js')}
CPU=r"""
window.roomExteriorAudit144=function(points){
 const out=[],S=24,area=3*.67*1.33/(3*S*S);
 for(const item of points){
  const p=item.p,n=item.n;let form=0,opaque=0,full=0,blockers={};
  for(let pane=0;pane<3;pane++)for(let y=0;y<S;y++)for(let x=0;x<S;x++){
   const q=windowSample95((pane+(x+.5)/S)/3,(y+.5)/S);
   const v=q.map((a,k)=>a-p[k]),r=Math.hypot(...v),c=Math.max(0,dot320(n,v)/r),wc=Math.max(0,-v[2]/r);
   if(!(c>0&&wc>0))continue;
   const w=area*c*wc/(Math.PI*r*r);form+=w;
   const dz=p[2]-q[2],end=dz>.015?q.map((a,k)=>a+(a-p[k])*(.19/dz)):q;
   const dr=end.map((a,k)=>a-p[k]),len=Math.hypot(...dr);
   const hit=ray320(p,dr.map(a=>a/len),len-.008,true);
   if(hit){const b=hit.tri.auditName144||'unclassified';blockers[b]=(blockers[b]||0)+w;continue;}
   opaque+=w;full+=w*glassSegment140(p,q,glassPlanes140)*fabricTransmission831(p,q);
  }
  out.push({...item,form,opaque,full,blocked:form-opaque,blockers:Object.entries(blockers).sort((a,b)=>b[1]-a[1]).slice(0,20)});
 }
 return out;
};
"""
hook=r"""
window.qaManualRender137=true;window.qaFixedWeather129=true;
window.qaExterior144=(()=>{
 function settle(){const e=document.getElementById('hour361');auto361=false;e.value='720';e.dispatchEvent(new Event('input',{bubbles:true}));if(on)document.querySelector('#light').click();if(tvOn292)document.querySelector('#tv').click();for(let i=0;i<60;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}yardLight269();scene.updateMatrixWorld(true);}
 function state(){return {gi:window.roomGICacheAudit64(),sky:{color:skyColor.toArray(),weight:spatial281.day.value,dayIntensity:day.intensity,uniforms:Object.fromEntries(Object.entries(skyUniform362).map(([k,v])=>[k,v.value])),trans:window.roomCurtainTransport136()},gpu:window.roomGPUHealth42(),exposure:r.toneMappingExposure};}
 // Actual WebGL radiance, rendered sky-only and authored outdoor scenery, no room occluders.
 // Integrate cube-face pixel solid angles and surface-projected cosine explicitly.
 function radiance(p,includeYard,withDisc){
  const N=64,rt=new T.WebGLRenderTarget(N,N,{type:T.FloatType,depthBuffer:true,stencilBuffer:false}),cam=new T.PerspectiveCamera(90,1,.01,200),px=new Float32Array(N*N*4);
  const old={target:r.getRenderTarget(),tone:r.toneMapping,e:r.toneMappingExposure,bg:scene.background,shadow:r.shadowMap.autoUpdate,clear:r.getClearColor(new T.Color()),alpha:r.getClearAlpha(),output:r.outputColorSpace};
  const vis=scene.children.map(o=>[o,o.visible]);const faces=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],out={p,includeYard,withDisc,upperMean:[0,0,0],horizontal:[0,0,0],windowFront:[0,0,0],windowUpper:[0,0,0],lowerWindow:[0,0,0],solid:0,upperSolid:0,finite:0,max:0};const vv=new T.Vector3(),ll=[.2126,.7152,.0722];
  const oldDisc=skyUniform362.auditDisc144.value;try{skyUniform362.auditDisc144.value=withDisc?1:0;for(const [o] of vis)o.visible=o===skyDome820||(includeYard&&o===yard269);
   r.setRenderTarget(rt);r.toneMapping=T.NoToneMapping;r.outputColorSpace=T.LinearSRGBColorSpace;r.toneMappingExposure=1;scene.background=null;r.setClearColor(0,1);r.shadowMap.autoUpdate=false;
   for(const f of faces){cam.position.fromArray(p);cam.up.set(0,Math.abs(f[1])===1?0:1,Math.abs(f[1])===1?1:0);cam.lookAt(p[0]+f[0],p[1]+f[1],p[2]+f[2]);cam.updateMatrixWorld(true);
    r.render(scene,cam);r.readRenderTargetPixels(rt,0,0,N,N,px);
    for(let y=0;y<N;y++)for(let x=0;x<N;x++){const i=4*(y*N+x),rgb=[px[i],px[i+1],px[i+2]];if(!rgb.every(Number.isFinite))continue;out.finite++;const u=2*(x+.5)/N-1,v=2*(y+.5)/N-1,ds=4/(N*N*Math.pow(1+u*u+v*v,1.5));vv.set(u,v,-1).normalize().transformDirection(cam.matrixWorld);out.solid+=ds;const Y=rgb[0]*ll[0]+rgb[1]*ll[1]+rgb[2]*ll[2];out.max=Math.max(out.max,Y);
      const h=Math.max(0,vv.y),w=Math.max(0,-vv.z);if(vv.y>0)out.upperSolid+=ds;
      for(let k=0;k<3;k++){const a=rgb[k]*ds;if(vv.y>0)out.upperMean[k]+=a;out.horizontal[k]+=a*h;out.windowFront[k]+=a*w;if(vv.y>0)out.windowUpper[k]+=a*w;else out.lowerWindow[k]+=a*w;}
    }
   }
   out.upperMean=out.upperMean.map(a=>a/out.upperSolid);
  }finally{skyUniform362.auditDisc144.value=oldDisc;for(const [o,b] of vis)o.visible=b;r.setRenderTarget(old.target);r.toneMapping=old.tone;r.toneMappingExposure=old.e;r.outputColorSpace=old.output;scene.background=old.bg;r.shadowMap.autoUpdate=old.shadow;r.setClearColor(old.clear,old.alpha);rt.dispose();}
  return out;
 }
 return {settle,state,radiance};
})();
"""
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b)
rep('const skyUniform362={alt:', 'const skyUniform362={auditDisc144:{value:1},alt:')
rep('varying vec3 vSky;uniform float alt,az,cloud,phase,clock,windTime,storm364,mist364,snow825;','varying vec3 vSky;uniform float auditDisc144;uniform float alt,az,cloud,phase,clock,windTime,storm364,mist364,snow825;')
rep('c+=solarTrans*5.*smoothstep(', 'c+=auditDisc144*solarTrans*5.*smoothstep(')
rep('tris320.push({p,e:','tris320.push({auditName144:o.name||family151||o.material?.userData?.roomTextureKey||o.parent?.name||("material:"+span.mat),p,e:')
rep("if(typeof Worker!=='undefined'&&(navigator.deviceMemory||4)>2&&(!solar118.worker||solar118.key!==solarKey118)){", CPU+"\nif(typeof Worker!=='undefined'&&(navigator.deviceMemory||4)>2&&(!solar118.worker||solar118.key!==solarKey118)){")
for a,b in [('start277().catch(e=>{console.error(e);',hook+'\nstart277().catch(e=>{window.qaStartupError144=String(e.stack||e);console.error(e);'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* actual first draws link used programs */'),('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('reflections350(t);render368();','if(!window.qaManualRender137){reflections350(t);render368();}')]:rep(a,b)
points=[]
for x,z in [(1.6,-2.3),(1.6,-2.05),(1.35,-1.8),(1.6,-1.8),(1.35,-1.55),(1.6,-1.55),(0,0),(.5,0),(.8,-.4),(.85,-2.3),(.25,-.6),(-1.5,1.8),(-1.15,-2.05)]:points.append({'group':'floor','p':[x,.023,z],'n':[0,1,0]})
# Within actual room dimensions, normals face the room.
for p,n,label in [([0,2.645,-2],[0,-1,0],'ceiling'),([0,2.645,0],[0,-1,0],'ceiling'),([0,2.645,1.5],[0,-1,0],'ceiling'),([2.445,1.8,-1.0],[-1,0,0],'wall'),([-2.445,1.8,-1.0],[1,0,0],'wall'),([0,1.8,2.795],[0,0,-1],'wall')]:points.append({'group':label,'p':p,'n':n})
report={'sha':BASE,'scope':'Numeric actual authored exterior WebGL radiance and BVH aperture blockers; no raw private imagery.', 'errors':[]}
def write():(ROOT/'exterior-diffuse145-report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 browser=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 page=browser.new_page(viewport={'width':480,'height':270},device_scale_factor=1)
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
  page.wait_for_function('window.qaExterior144&&window.roomHardMaterials129?.().applied',timeout=180000)
  page.evaluate('()=>qaExterior144.settle()')
  page.wait_for_function('typeof window.roomExteriorAudit144==="function"',timeout=600000)
  report['state']=page.evaluate('()=>qaExterior144.state()');write()
  report['cpu']=page.evaluate('(p)=>roomExteriorAudit144(p)',points);write()
  report['radiance']=[]
  for p,yard,disc in [([0,1.65,-3.35],False,False),([0,1.65,-3.35],True,False),([-.88,1.65,-3.35],True,False),([.88,1.65,-3.35],True,False),([0,1.65,-3.35],False,True),([0,1.65,-3.35],True,True)]:
   report['radiance'].append(page.evaluate('([p,y,d])=>qaExterior144.radiance(p,y,d)',[p,yard,disc]));write()
  report['finalState']=page.evaluate('()=>qaExterior144.state()')
  report['ok']=not report['errors'] and len(report['cpu'])==len(points) and all(x['finite']==6*64*64 and abs(x['solid']-4*math.pi)<.01 for x in report['radiance'])
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();browser.close()
print('FINAL',report.get('ok'),len(report.get('cpu',[])),len(report.get('radiance',[])),flush=True)
if not report.get('ok'):raise SystemExit(1)
