"""Exact final stage70 full actual rendering/material QA, old seed rejection, no private frame bytes logged."""
from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import hashlib,json,time,base64,traceback,os
root=Path('.room91qa');candidate=root/'candidate';out=root/'stage70-visuals';out.mkdir(parents=True,exist_ok=True)
raw=(candidate/'room.html').read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha=='a00570409f1f243f864434a61e4127346cc48ab9f4cc057a96ef6fd951361b73'
assets={str(p.relative_to(candidate)):p.read_bytes() for p in (candidate/'three').rglob('*.js')}
apk=Path(os.environ['QA_APK']);assert hashlib.sha256(apk.read_bytes()).hexdigest()=='1e58f62c36ff1b0900af04aa9a695ed22cc7404d5aa0e242be9d4dd886f231ef'
with ZipFile(apk) as z:
 assert hashlib.sha256(z.read('assets/room.html')).hexdigest()=='f1243f5a4049ff1d887763c21cdfbdae00bec9a29e094279677c978bc79113ec'
 seed_bytes=z.read('assets/gi-seed91.json');assert hashlib.sha256(seed_bytes).hexdigest()=='b57c508bf77ace12e8197f5f7742afee9aad5031bf91daf8e46111d3192f9c1d';seed=json.loads(seed_bytes)
phase=os.environ.get('QA_PHASE','all')
assert phase in ('preview','audit','all')
fresh_path=root/'stage70-local-seed.json'
old_seed=seed
fresh_audit=phase=='audit' and fresh_path.exists()
if fresh_audit:
 seed=json.loads(fresh_path.read_text())
 assert 'grouped-geometry91-stage70-optical-materials' in seed['signature']
hook=r'''window.qaFixedWeather129=true;
window.qaHard129=(()=>{
 const views={
 room:[[0,1.42,1.65],[-.10,1.42,-2.25],65],
 wardrobe:[[.35,1.50,1.05],[1.49,1.31,1.94],58],
 dresser:[[.16,1.30,1.20],[.23,1.03,2.53],52],
 door:[[-1.42,1.36,2.34],[-2.50,1.30,2.35],58],
 table:[[-.40,1.12,-.20],[-1.12,.50,-.72],55],
 desk:[[1.05,1.25,.65],[2.15,.88,.02],58],
 window:[[-.75,1.35,-1.67],[-.12,1.22,-2.94],58],
 floor:[[-.75,1.25,1.60],[-.35,.03,2.38],62],
 ceiling:[[-.72,1.35,.90],[0,2.48,0],62],radiator:[[.65,1.08,-1.92],[.10,.42,-2.67],58],skirting:[[-.40,.74,2.10],[-1.95,.07,2.44],55]
 };
 function setMode(mode){const e=document.getElementById('hour361');auto361=false;e.value=mode==='day'||mode==='mixed'?'720':'0';e.dispatchEvent(new Event('input',{bubbles:true}));const wantLamp=mode==='lamp'||mode==='mixed',wantTV=mode==='tv'||mode==='mixed';if(on!==wantLamp)document.querySelector('#light').click();if(tvOn292!==wantTV)document.querySelector('#tv').click();for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}scene.updateMatrixWorld(true);}
 function state(){return {hour:hour361,season:season362,sky:skyPower,sun:day.intensity,lamp:light.intensity,tv:tvOn292,probe:probeActive355.value,blend:probeBlend356.value,localProbe:lighting278.localProbe354,dayReady:daylightReady832.value,lampReady:lampReady374.value,gi:window.roomGICacheAudit64(),seed:window.roomGISeed104,exposure:r.toneMappingExposure,gpu:window.roomGPUHealth42(),profile:window.roomGraphicsAudit124?.().activeStartup};}
 function capture(name,exposure=null){const [p,t,fov]=views[name],old={p:camera.position.clone(),q:camera.quaternion.clone(),fov:camera.fov,exp:r.toneMappingExposure};try{camera.position.set(...p);camera.lookAt(new T.Vector3(...t));camera.fov=fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);if(exposure!==null)r.toneMappingExposure=exposure;r.shadowMap.needsUpdate=true;render368();return {png:r.domElement.toDataURL('image/png').split(',')[1],state:state(),render:{...r.info.render},hdr:window.roomHDR840?.()};}finally{camera.position.copy(old.p);camera.quaternion.copy(old.q);camera.fov=old.fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.toneMappingExposure=old.exp;}}
 const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);
 function decl(s){return new Set([...s.replace(/\/\*[\s\S]*?\*\//g,'').replace(/\/\/[^\n]*/g,'').matchAll(/\buniform\s+(?:(?:lowp|mediump|highp)\s+)?(?:[iu]?sampler\w+)\s+([^;]+);/g)].flatMap(m=>m[1].split(',').map(a=>a.trim().match(/^[A-Za-z_]\w*/)?.[0]).filter(Boolean)));}
 function refractionEnabled(want){const e=[...graphics610.querySelectorAll('label')].find(x=>x.textContent.includes('Преломление хрусталя в витрине и на окне'))?.querySelector('input[type=checkbox]');if(!e)throw Error('Missing actual crystal control');if(e.checked!==want){e.checked=want;e.dispatchEvent(new Event('change',{bubbles:true}));}const actual=window.roomOptics132().materials.filter(m=>m.kind==='cutCrystal').map(m=>m.transmission);return {checked:e.checked,actual};}
 function samplerAudit(){const records=new Map(),modes=[];const saved={ready:daylightReady832.value,h:hour361,on,tv:tvOn292,target:r.getRenderTarget(),auto:auto361};
  function collect(label,mats){let mapped=0;for(const p of r.info.programs||[]){if(records.has(p.id))continue;const pr=p.program,linked=!!gl.getProgramParameter(pr,gl.LINK_STATUS),sh=gl.getAttachedShaders(pr)||[],vs=gl.getShaderSource(p.vertexShader||sh.find(x=>gl.getShaderParameter(x,gl.SHADER_TYPE)===gl.VERTEX_SHADER))||'',fs=gl.getShaderSource(p.fragmentShader||sh.find(x=>gl.getShaderParameter(x,gl.SHADER_TYPE)===gl.FRAGMENT_SHADER))||'',v=decl(vs),f=decl(fs);let upper=0,lower=0,unknown=0;const uses=[];if(linked)for(let i=0,n=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(pr,i);if(!a||!types.has(a.type))continue;const key=a.name.match(/^[A-Za-z_]\w*/)[0],stage=f.has(key)?(v.has(key)?'shared':'fragment'):(v.has(key)?'vertex':'unknown');if(stage!=='vertex')upper+=a.size;if(stage==='fragment')lower+=a.size;if(stage==='unknown')unknown+=a.size;uses.push([a.name,a.size,stage]);}records.set(p.id,{id:p.id,linked,sources:!!vs&&!!fs,upper,lower,unknown,uses,packed:fs.includes('hardPacked129'),weave:fs.includes('textileWeave132'),materials:[]});}
   for(const m of mats||[]){const ps=r.properties.get(m)?.programs;if(!ps?.size)continue;mapped++;for(const p of ps.values()){const q=records.get(p.id);if(q&&!q.materials.includes(m.id))q.materials.push(m.id);}}modes.push({label,materials:mats?.size||0,mapped,programs:records.size});}
  const controls=[],opticalIDs=new Set(),sceneIDs=new Set(),actualStates=[];
  scene.traverse(o=>{if(!o.isMesh)return;for(const m of Array.isArray(o.material)?o.material:[o.material]){if(!m)continue;sceneIDs.add(m.id);if(String(m.customProgramCacheKey()).includes('thin-optics132'))opticalIDs.add(m.id);}});
  const compileMode=(mode,ready,tag,render=true)=>{daylightReady832.value=ready;setMode(mode);r.setRenderTarget(null);if(render){r.shadowMap.needsUpdate=true;render368();collect(tag+'-actual');actualStates.push({label:tag,mode,state:state(),passes:window.roomRenderPasses894??null,hdr:window.roomHDR840?.()});}collect(tag+'-screen',r.compile(scene,camera));if(hdrTarget840){r.setRenderTarget(hdrTarget840);collect(tag+'-hdr',r.compile(scene,camera));}r.setRenderTarget(null);};
  try{
   controls.push(refractionEnabled(false));collect('actual-render');
   // Startup fallback (ready=0) and settled all-sources mode, plus isolated
   // real day, lamp, TV and night controller modes. Compile full scene in
   // screen/HDR for each, and trigger actual shadow/depth/post draws.
   compileMode('mixed',0,'mixed-startup');compileMode('mixed',1,'mixed-ready');
   for(const mode of ['day','lamp','tv','night'])compileMode(mode,1,mode);
   controls.push(refractionEnabled(true));compileMode('mixed',1,'refraction-on-mixed');compileMode('day',1,'refraction-on-day');
   controls.push(refractionEnabled(false));compileMode('mixed',1,'refraction-off-mixed');
   r.setRenderTarget(null);collect('hdr-post',r.compile(hdrScene840,hdrCamera840));collect('depth/ao-post',r.compile(horizonScene831,horizonCamera831));
  }
  finally{refractionEnabled(false);daylightReady832.value=saved.ready;auto361=false;const e=document.getElementById('hour361');e.value=String(Math.round(saved.h*60));e.dispatchEvent(new Event('input',{bubbles:true}));if(on!==saved.on)document.querySelector('#light').click();if(tvOn292!==saved.tv)document.querySelector('#tv').click();auto361=saved.auto;r.setRenderTarget(saved.target);lighting278(0,true);}
  const a=[...records.values()],allLinked=new Set(a.filter(p=>p.linked).flatMap(p=>p.materials)),missingScene=[...sceneIDs].filter(id=>!allLinked.has(id)),missingOptical=[...opticalIDs].filter(id=>!allLinked.has(id)),hard=window.roomHardMaterials129?.(),hardIDs=new Set(hard?.materials.map(m=>m.id)||[]),linkedHard=new Set(a.filter(p=>p.packed).flatMap(p=>p.materials)),missingHard=hard?.materials.filter(m=>m.normal&&!linkedHard.has(m.id))||[];const textile=window.roomTextileAudit132?.()||[],linkedTextile=new Set(a.filter(p=>p.weave).flatMap(p=>p.materials)),missingTextile=textile.filter(m=>!linkedTextile.has(m.id));const newLists={remainingTextiles:window.roomRemainingTextiles133().materials,interior:window.roomInteriorAudit133().rows,smallOptics:window.roomOpticalSmall134().materials};const newLinked=Object.fromEntries(Object.entries(newLists).map(([k,a])=>[k,{count:a.length,linked:a.filter(m=>allLinked.has(m.id)).length,missing:a.filter(m=>!allLinked.has(m.id)).map(m=>m.id)}]));return {newLinked,controls,actualStates,sceneMaterials:sceneIDs.size,linkedScene:[...sceneIDs].filter(id=>allLinked.has(id)).length,missingScene,thinOpticalMaterials:opticalIDs.size,missingOptical,opticalProfile:window.roomOptics132(),textileCount:textile.length,textilePrograms:a.filter(p=>p.weave).length,linkedTextile:linkedTextile.size,missingTextile,overlap:a.filter(p=>p.weave&&p.packed).length,textile,programs:a.length,maxUpper:Math.max(...a.map(x=>x.upper)),maxLower:Math.max(...a.map(x=>x.lower)),failed:a.filter(x=>!x.linked).length,sourceMissing:a.filter(x=>!x.sources).length,unknown:a.filter(x=>x.unknown).length,over:a.filter(x=>x.upper>16),packedPrograms:a.filter(x=>x.packed).length,linkedHard:linkedHard.size,missingHard,modes,gpu:window.roomGPUHealth42(),caps:{fragment:gl.getParameter(gl.MAX_TEXTURE_IMAGE_UNITS),combined:gl.getParameter(gl.MAX_COMBINED_TEXTURE_IMAGE_UNITS)},hard};}
 function inventory(){const mats=new Map(),sources=new Map(),types={},profiles={},signatures=new Set();let meshes=0;scene.traverse(o=>{if(!o.isMesh)return;meshes++;for(const m of Array.isArray(o.material)?o.material:[o.material]){if(!m||mats.has(m.id))continue;mats.set(m.id,m);types[m.type]=(types[m.type]||0)+1;const k=m.userData.roomTextileMaterial132||m.userData.roomMaterialProfile||m.userData.roomHardKind129||'other';profiles[k]=(profiles[k]||0)+1;signatures.add([m.type,m.color?.getHex(),Math.round((m.roughness??0)*100),Math.round((m.metalness??0)*100),!!m.map,!!m.normalMap,!!m.roughnessMap,!!m.transparent].join('/'));for(const t of Object.values(m)){if(!t?.isTexture||!t.source)continue;const id=t.source.uuid;if(sources.has(id))continue;const im=t.image,w=im?.width||0,h=im?.height||0,bytes=im?.data?.byteLength||0;sources.set(id,{name:t.name||'',w,h,bytes,mips:t.generateMipmaps,procedural:t.name?.startsWith('TEST11 ')||false});}}});const a=[...sources.values()],newSources=a.filter(t=>t.procedural);return {meshes,uniqueMaterials:mats.size,types,profiles,distinctPropertySignatures:signatures.size,textureSources:a.length,gpuAllocatedTextures:r.info.memory.textures,newProceduralSources:newSources.length,newProceduralRawBytes:newSources.reduce((n,t)=>n+t.bytes,0),newProceduralMipEstimateBytes:Math.ceil(newSources.reduce((n,t)=>n+t.bytes*(t.mips?4/3:1),0)),newSources};}
 function geometryAudit(){let meshes=0,vertices=0,triangles=0,visible=0;const kinds={};scene.traverse(o=>{if(!o.isMesh||!o.geometry?.attributes.position)return;meshes++;if(o.visible)visible++;vertices+=o.geometry.attributes.position.count;triangles+=(o.geometry.index?.count||o.geometry.attributes.position.count)/3;const k=o.geometry.type;kinds[k]=(kinds[k]||0)+1;});return {meshes,visible,vertices,triangles,kinds};}
 function tableAudit(){const rows=[];table.traverse(o=>{if(!o.isMesh)return;const g=o.geometry,p=g.attributes.position;let sums=[0,0,0,0];for(let i=0;i<p.count;i++){sums[0]+=p.getX(i);sums[1]+=p.getY(i);sums[2]+=p.getZ(i);sums[3]+=Math.abs(p.getX(i))+Math.abs(p.getY(i))+Math.abs(p.getZ(i));}rows.push({geometry:{type:g.type,vertices:p.count,indices:g.index?.count||0,sums,groups:g.groups.map(q=>({start:q.start,count:q.count,materialIndex:q.materialIndex})),position:o.position.toArray(),quaternion:o.quaternion.toArray(),scale:o.scale.toArray()},radius:g.parameters?.radiusTop||0,materials:(Array.isArray(o.material)?o.material:[o.material]).map(m=>({kind:m.userData.roomHardKind129||m.userData.roomTextureKey||null,color:m.color?.getHex(),roughness:m.roughness}))});});return rows;}
 function exportFresh(){for(const [id,row] of giSession883){if(!id.startsWith(completeGIKey91+'|'))continue;const e=row.entry;try{if(JSON.parse(e.signature)[0]===daylightState832()&&giValid885(completeGIKey91,e,e.signature))return e;}catch{}}return null;}
 return {state,setMode,capture,samplerAudit,inventory,tableAudit,geometryAudit,exportFresh,materialReport:()=>window.roomHardMaterials129?.()||null};})();'''
def instrument(src):
 s=src.decode();a='start277().catch(e=>';assert s.count(a)==1;s=s.replace(a,hook+'\n'+a)
 replacements=[('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA first real draws; all actual shaders linked in full audit below. */'),('reflections350(t);render368();','reflections350(t);if(!window.qaFixedWeather129)render368();')]
 for a,b in replacements:assert s.count(a)==1,a;s=s.replace(a,b)
 return s
report={'candidateSHA':sha,'errors':[],'captures':{},'scope':'Exact final stage70 with intentionally supplied old stage65 seed; production cache check must reject it and freshly calculate transport. Default settings, real day/lamp snapshots after probe/transport settles. Compile all real modes plus actual refraction switch. Software renderer is not physical phone FPS.'}
def write():(root/('stage70-preview-report.json' if phase=='preview' else 'stage70-report.json')).write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 p=b.new_page(viewport={'width':960,'height':540},device_scale_factor=1)
 source=instrument(raw)
 p.on('pageerror',lambda e:(report['errors'].append(str(e)[:500]),print('PAGEERROR',str(e)[:500],flush=True)))
 p.on('console',lambda m:(report['errors'].append(m.text[:500]),print('ERROR',m.text[:500],flush=True)) if m.type=='error' else None)
 p.add_init_script('window.roomGITestSeed104='+json.dumps(seed,separators=(',',':'))+';')
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=source,content_type='text/html')
  elif u=='gi-seed91.json':route.fulfill(body=json.dumps(seed,separators=(',',':')),content_type='application/json')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 p.route('http://room.qa/**',serve)
 def wait(mode):
  for i in range(240):
   s=p.evaluate('()=>qaHard129.state()');g=s['gi'];good=g['dayValid'] and g['artificialValid'] and not g['busy'] and s['dayReady']>.98 and s['probe']==1 and s['blend']>.99 and ((mode=='day' and s['sun']>.01) or (mode=='lamp' and s['lamp']>1 and s['sun']<.01))
   if good:return s
   if i%10==0:print('WAIT',mode,i,json.dumps({k:s[k] for k in ('hour','dayReady','lampReady','probe','blend','gi','seed')}),flush=True)
   p.wait_for_timeout(5000)
  raise RuntimeError('source state readiness timeout '+mode)
 try:
  p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=180000)
  p.wait_for_function('window.qaHard129 && document.querySelector("canvas") && window.roomInteriorAudit133?.().applied',timeout=180000)
  report['identity']=p.evaluate('()=>({stage:window.roomEngineBuild,graphics:window.roomGraphicsAudit124(),dayKey:window.roomGICacheAudit64(),optical:window.roomOptics132()})');write()
  if phase in ('preview','all'):
   for mode in ('day','lamp'):
    p.evaluate('(m)=>qaHard129.setMode(m)',mode);settled=wait(mode);report.setdefault('settled',{})[mode]=settled;write()
    if mode=='day':
     report['inventory']=p.evaluate('()=>qaHard129.inventory()');write()
    q=p.evaluate("()=>qaHard129.capture('room')");(out/f'{mode}-room-final.png').write_bytes(base64.b64decode(q.pop('png')));report['captures'][mode]=q;write();print('ACTUAL FRAME',mode,'HDR',q['hdr'],'seed',q['state']['seed'],flush=True)
   report['seedPass']=all(s['seed'] and not s['seed']['hit'] and s['seed']['fingerprint']!=733621853 and s['gi']['dayValid'] and s['gi']['artificialValid'] and not s['gi']['busy'] for s in report['settled'].values())
   if phase=='preview':
    entry=p.evaluate('()=>qaHard129.exportFresh()')
    if entry:
     fresh_path.write_text(json.dumps(entry,separators=(',',':')))
     report['freshExport']={'bytes':fresh_path.stat().st_size,'sha256':hashlib.sha256(fresh_path.read_bytes()).hexdigest(),'stage70Identity':'grouped-geometry91-stage70-optical-materials' in entry['signature']}
    else:report['freshExport']={'reason':'Fresh transport complete but not retained as exportable entry; audit will rebake'}
    report['ok']=not report['errors'] and len(report['captures'])==2 and report['seedPass']
  if phase in ('audit','all'):
   if phase=='audit':
    p.evaluate("()=>qaHard129.setMode('day')");s=wait('day');report['freshAuditSeed']=s['seed'];report['seedPass']=bool(s['seed']['hit'])==fresh_audit and s['seed']['fingerprint']!=733621853
   report['sampler']=p.evaluate('()=>qaHard129.samplerAudit()');write();q=report['sampler']
   print('AUDIT',json.dumps({k:q[k] for k in ('programs','maxUpper','failed','sourceMissing','unknown','packedPrograms','linkedHard','linkedTextile','sceneMaterials','linkedScene','thinOpticalMaterials','missingOptical','controls','gpu')}),flush=True)
   report['controlPass']=len(q['controls'])==3 and all(c['checked']==want and len(c['actual'])==2 and all(abs(v-(.94 if want else 0))<.001 for v in c['actual']) for c,want in zip(q['controls'],(False,True,False)))
   report['ok']=not report['errors'] and all(not x['missing'] and x['linked']==x['count'] for x in q['newLinked'].values()) and q['maxUpper']<=16 and not q['failed'] and not q['sourceMissing'] and not q['unknown'] and q['packedPrograms']>0 and not q['missingHard'] and q['textileCount']>0 and not q['missingTextile'] and q['thinOpticalMaterials']>0 and not q['missingOptical'] and q['gpu']['shaderErrors']==0 and not q['gpu']['contextLost'] and report['seedPass'] and report['controlPass'] and len(q['actualStates'])==9
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();b.close()
print('FINAL',json.dumps({'ok':report.get('ok',False),'seedPass':report.get('seedPass'),'controlPass':report.get('controlPass'),'captures':len(report['captures']),'errors':report['errors']}),flush=True)
if not report.get('ok'):raise SystemExit(1)
