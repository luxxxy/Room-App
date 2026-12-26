"""Actual stage65 baseline vs TEST12 remaining hard/interior materials QA. No image bytes logged."""
from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import hashlib,json,time,base64,traceback,os,sys
root=Path(os.environ.get('QA_OUT','.room91qa/interior133'));root.mkdir(parents=True,exist_ok=True);out=root/'visual';out.mkdir(exist_ok=True)
basePath=Path(os.environ['QA_BASE']);candidatePath=Path(os.environ['QA_CANDIDATE']);base=basePath.read_bytes();raw=candidatePath.read_bytes();assert hashlib.sha256(base).hexdigest()=='f1243f5a4049ff1d887763c21cdfbdae00bec9a29e094279677c978bc79113ec';sha=hashlib.sha256(raw).hexdigest();assert sha=='e7220465dd0a1086de43acca49f2be5d831bd61bea627defd496ed92dcdea99b'
apk=Path(os.environ['QA_APK']);assert hashlib.sha256(apk.read_bytes()).hexdigest()=='1e58f62c36ff1b0900af04aa9a695ed22cc7404d5aa0e242be9d4dd886f231ef'
with ZipFile(apk) as z:
 assert z.read('assets/room.html')==base
 seed_bytes=z.read('assets/gi-seed91.json');assert hashlib.sha256(seed_bytes).hexdigest()=='b57c508bf77ace12e8197f5f7742afee9aad5031bf91daf8e46111d3192f9c1d';seed=json.loads(seed_bytes)
 assets={n.removeprefix('assets/'):z.read(n) for n in z.namelist() if n.startswith('assets/three/') and n.endswith('.js')}
assert assets and seed
hook=r'''window.qaFixedWeather129=true;
window.qaHard129=(()=>{
 const views={room:[[0,1.42,1.65],[-.10,1.42,-2.25],65]};
 function worldPoint(g,x,y,z){g.updateWorldMatrix(true,false);return g.localToWorld(new T.Vector3(x,y,z));}
 function configure(name){
  camera.position.set(-.65,1.55,1.40);camera.updateMatrixWorld(true);
  for(const f of furniture34)f.target=0;
  for(let i=0;i<60;i++)animateFurniture34(.1);
  let body=null,front=null,ey=null,look=null,fov=58;
  if(name.startsWith('ward')){const idx=Number(name.slice(4));body=wardAudit125[idx].body;front=furniture34.find(f=>f.label==='Шкаф'&&f.g.parent===body);ey=worldPoint(body,idx===2?-.12:.12,1.38,1.22);look=worldPoint(body,0,1.26,-.12);fov=62;}
  else if(name==='dresser'){front=furniture34.filter(f=>f.label==='Ящик')[2];body=dresser;ey=worldPoint(body,.12,1.30,1.05);look=worldPoint(body,0,.54,.27);fov=57;}
  else if(name==='display'){front=furniture34.find(f=>f.label==='Нижняя правая дверца');body=front.g.parent;ey=worldPoint(body,.37,1.03,1.22);look=worldPoint(body,.43,.45,.02);fov=55;}
  else if(name==='room')return {position:views.room[0],target:views.room[1],fov:views.room[2],articulation:null};
  if(!front||!body)throw Error('Missing authored interaction group '+name);
  front.target=1;for(let i=0;i<60;i++)animateFurniture34(.1);scene.updateMatrixWorld(true);
  const actual=front.slide?front.g.position.z:front.g.rotation.y,expected=front.slide||front.angle;
  if(Math.abs(actual-expected)>.015)throw Error('Interior front failed to open '+name+' '+actual);
  return {position:ey.toArray(),target:look.toArray(),fov,articulation:{label:front.label,actual,expected},walkable:free(ey.x,ey.z)&&movingFree247(ey.x,ey.z)};
 }
 function setMode(mode){const e=document.getElementById('hour361');auto361=false;e.value=mode==='day'||mode==='mixed'?'720':'0';e.dispatchEvent(new Event('input',{bubbles:true}));const wantLamp=mode==='lamp'||mode==='mixed',wantTV=mode==='tv'||mode==='mixed';if(on!==wantLamp)document.querySelector('#light').click();if(tvOn292!==wantTV)document.querySelector('#tv').click();for(let i=0;i<36;i++){const dt=.25,k=1-Math.exp(-dt*2);const power=cycle361(dt);skyPower+=(power-skyPower)*k;skyColor.lerp(skyTarget,k);lighting278(dt,true);}scene.updateMatrixWorld(true);}
 function state(){return {hour:hour361,season:season362,sky:skyPower,sun:day.intensity,lamp:light.intensity,tv:tvOn292,probe:probeActive355.value,blend:probeBlend356.value,localProbe:lighting278.localProbe354,dayReady:daylightReady832.value,lampReady:lampReady374.value,gi:window.roomGICacheAudit64(),seed:window.roomGISeed104,exposure:r.toneMappingExposure,gpu:window.roomGPUHealth42(),profile:window.roomGraphicsAudit124?.().activeStartup};}
 function capture(name,exposure=null){const view=configure(name),p=view.position,t=view.target,fov=view.fov,old={p:camera.position.clone(),q:camera.quaternion.clone(),fov:camera.fov,exp:r.toneMappingExposure};try{camera.position.set(...p);camera.lookAt(new T.Vector3(...t));camera.fov=fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);if(exposure!==null)r.toneMappingExposure=exposure;r.shadowMap.needsUpdate=true;render368();return {png:r.domElement.toDataURL('image/png').split(',')[1],state:state(),view,render:{...r.info.render},hdr:window.roomHDR840?.()};}finally{camera.position.copy(old.p);camera.quaternion.copy(old.q);camera.fov=old.fov;camera.updateProjectionMatrix();camera.updateMatrixWorld(true);r.toneMappingExposure=old.exp;}}
 const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);
 function decl(s){return new Set([...s.replace(/\/\*[\s\S]*?\*\//g,'').replace(/\/\/[^\n]*/g,'').matchAll(/\buniform\s+(?:(?:lowp|mediump|highp)\s+)?(?:[iu]?sampler\w+)\s+([^;]+);/g)].flatMap(m=>m[1].split(',').map(a=>a.trim().match(/^[A-Za-z_]\w*/)?.[0]).filter(Boolean)));}
 function samplerAudit(){const records=new Map(),modes=[];const saved={ready:daylightReady832.value,h:hour361,on,tv:tvOn292,target:r.getRenderTarget(),auto:auto361};
  function collect(label,mats){let mapped=0;for(const p of r.info.programs||[]){if(records.has(p.id))continue;const pr=p.program,linked=!!gl.getProgramParameter(pr,gl.LINK_STATUS),sh=gl.getAttachedShaders(pr)||[],vs=gl.getShaderSource(p.vertexShader||sh.find(x=>gl.getShaderParameter(x,gl.SHADER_TYPE)===gl.VERTEX_SHADER))||'',fs=gl.getShaderSource(p.fragmentShader||sh.find(x=>gl.getShaderParameter(x,gl.SHADER_TYPE)===gl.FRAGMENT_SHADER))||'',v=decl(vs),f=decl(fs);let upper=0,lower=0,unknown=0;const uses=[];if(linked)for(let i=0,n=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);i<n;i++){const a=gl.getActiveUniform(pr,i);if(!a||!types.has(a.type))continue;const key=a.name.match(/^[A-Za-z_]\w*/)[0],stage=f.has(key)?(v.has(key)?'shared':'fragment'):(v.has(key)?'vertex':'unknown');if(stage!=='vertex')upper+=a.size;if(stage==='fragment')lower+=a.size;if(stage==='unknown')unknown+=a.size;uses.push([a.name,a.size,stage]);}records.set(p.id,{id:p.id,linked,sources:!!vs&&!!fs,upper,lower,unknown,uses,packed:fs.includes('hardPacked129'),interior:fs.includes('interiorDetail133'),materials:[]});}
   for(const m of mats||[]){const ps=r.properties.get(m)?.programs;if(!ps?.size)continue;mapped++;for(const p of ps.values()){const q=records.get(p.id);if(q&&!q.materials.includes(m.id))q.materials.push(m.id);}}modes.push({label,materials:mats?.size||0,mapped,programs:records.size});}
  try{collect('actual-render');for(const mode of ['mixed','day','lamp','tv','night'])for(const ready of (mode==='mixed'?[0,1]:[1])){daylightReady832.value=ready;setMode(mode);r.setRenderTarget(null);collect(mode+'-ready'+ready+'-screen',r.compile(scene,camera));if(hdrTarget840){r.setRenderTarget(hdrTarget840);collect(mode+'-ready'+ready+'-hdr',r.compile(scene,camera));}}r.setRenderTarget(null);collect('hdr-post',r.compile(hdrScene840,hdrCamera840));collect('depth/ao-post',r.compile(horizonScene831,horizonCamera831));}
  finally{daylightReady832.value=saved.ready;auto361=false;const e=document.getElementById('hour361');e.value=String(Math.round(saved.h*60));e.dispatchEvent(new Event('input',{bubbles:true}));if(on!==saved.on)document.querySelector('#light').click();if(tvOn292!==saved.tv)document.querySelector('#tv').click();auto361=saved.auto;r.setRenderTarget(saved.target);lighting278(0,true);}
  const a=[...records.values()],hard=window.roomHardMaterials129?.(),hardIDs=new Set(hard?.materials.map(m=>m.id)||[]),linkedHard=new Set(a.filter(p=>p.packed).flatMap(p=>p.materials)),missingHard=hard?.materials.filter(m=>m.normal&&!linkedHard.has(m.id))||[];const interior=window.roomInteriorAudit133?.()||null,linkedInterior=new Set(a.filter(p=>p.interior).flatMap(p=>p.materials)),missingInterior=(interior?.rows||[]).filter(m=>!linkedInterior.has(m.id));return {interiorPrograms:a.filter(p=>p.interior).length,linkedInterior:linkedInterior.size,missingInterior,interior,programs:a.length,maxUpper:Math.max(...a.map(x=>x.upper)),maxLower:Math.max(...a.map(x=>x.lower)),failed:a.filter(x=>!x.linked).length,sourceMissing:a.filter(x=>!x.sources).length,unknown:a.filter(x=>x.unknown).length,over:a.filter(x=>x.upper>16),packedPrograms:a.filter(x=>x.packed).length,linkedHard:linkedHard.size,missingHard,modes,gpu:window.roomGPUHealth42(),caps:{fragment:gl.getParameter(gl.MAX_TEXTURE_IMAGE_UNITS),combined:gl.getParameter(gl.MAX_COMBINED_TEXTURE_IMAGE_UNITS)},hard};}
 function inventory(){const mats=new Map(),sources=new Map(),types={},profiles={},signatures=new Set();let meshes=0;scene.traverse(o=>{if(!o.isMesh)return;meshes++;for(const m of Array.isArray(o.material)?o.material:[o.material]){if(!m||mats.has(m.id))continue;mats.set(m.id,m);types[m.type]=(types[m.type]||0)+1;const k=m.userData.roomMaterialProfile||m.userData.roomHardKind129||'other';profiles[k]=(profiles[k]||0)+1;signatures.add([m.type,m.color?.getHex(),Math.round((m.roughness??0)*100),Math.round((m.metalness??0)*100),!!m.map,!!m.normalMap,!!m.roughnessMap,!!m.transparent].join('/'));for(const t of Object.values(m)){if(!t?.isTexture||!t.source)continue;const id=t.source.uuid;if(sources.has(id))continue;const im=t.image,w=im?.width||0,h=im?.height||0,bytes=im?.data?.byteLength||0;sources.set(id,{name:t.name||'',w,h,bytes,mips:t.generateMipmaps,procedural:t.name?.startsWith('TEST11 ')||false});}}});const a=[...sources.values()],newSources=a.filter(t=>t.procedural);return {meshes,uniqueMaterials:mats.size,types,profiles,distinctPropertySignatures:signatures.size,textureSources:a.length,gpuAllocatedTextures:r.info.memory.textures,newProceduralSources:newSources.length,newProceduralRawBytes:newSources.reduce((n,t)=>n+t.bytes,0),newProceduralMipEstimateBytes:Math.ceil(newSources.reduce((n,t)=>n+t.bytes*(t.mips?4/3:1),0)),newSources};}
 function materialInventory(){const prev=new Set([...(window.roomHardMaterials129?.().materials||[]),...(window.roomTextileAudit132?.()||[]),...(window.roomOptics132?.().materials||[])].map(m=>m.id)),rows=new Map();let meshes=0,vertices=0,triangles=0;scene.traverse(o=>{if(!o.isMesh||!o.geometry?.attributes.position)return;meshes++;vertices+=o.geometry.attributes.position.count;triangles+=(o.geometry.index?.count||o.geometry.attributes.position.count)/3;for(const m of Array.isArray(o.material)?o.material:[o.material]){if(!m?.isMaterial||rows.has(m.id))continue;rows.set(m.id,{id:m.id,previous:prev.has(m.id),name:m.name,type:m.type,color:m.color?.getHexString(),roughness:m.roughness,metalness:m.metalness,transparent:m.transparent,opacity:m.opacity,side:m.side,depthWrite:m.depthWrite,maps:['map','bumpMap','normalMap','roughnessMap','metalnessMap','alphaMap','aoMap','lightMap','emissiveMap','clearcoatMap','clearcoatRoughnessMap','clearcoatNormalMap','transmissionMap','thicknessMap'].filter(k=>!!m[k]).map(k=>[k,m[k].name,m[k].image?.width,m[k].image?.height])});}});return {meshes,vertices,triangles,materials:rows.size,previous:[...rows.values()].filter(x=>x.previous).sort((a,b)=>a.id-b.id),all:[...rows.values()].sort((a,b)=>a.id-b.id)};}
 return {state,setMode,capture,samplerAudit,inventory,materialInventory,materialReport:()=>window.roomInteriorAudit133?.()||null};})();'''
def instrument(src):
 s=src.decode();a='start277().catch(e=>';assert s.count(a)==1;s=s.replace(a,hook+'\n'+a)
 replacements=[('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaFixedWeather129)weatherClock363+=Math.min(dt,.1)*wind363;'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA first real draws; all actual shaders linked in full audit below. */'),('reflections350(t);render368();','reflections350(t);if(!window.qaFixedWeather129)render368();')]
 for a,b in replacements:assert s.count(a)==1,a;s=s.replace(a,b)
 return s
report={'baselineSHA':hashlib.sha256(base).hexdigest(),'candidateSHA':sha,'errors':[],'captures':{},'scope':'Exact stage65 baseline and isolated interior133 candidate; initial same verified GI seed; matched actual HDR/day images using existing animated furniture fronts (diagnostic camera positions recorded). Subsequent GI may be recalculating after opening furniture; direct shadows actually rendered. This isolates material change, final integrated fresh GI and user-action tests required.'}
def write():(root/'interior133-report.json').write_text(json.dumps(report,indent=2))
quick=os.environ.get('QA_PROFILE')=='quick';shots=[('day',['ward0','dresser'])] if quick else [('day',['ward0','ward1','ward2','dresser','display'])];report['quick']=quick
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 try:
  for stage,src in [('before',base),('after',raw)]:
   source=instrument(src);p=b.new_page(viewport={'width':960,'height':540},device_scale_factor=1)
   p.on('pageerror',lambda e:report['errors'].append(str(e)[:500]));p.on('console',lambda m:report['errors'].append(m.text[:500]) if m.type=='error' else None);p.add_init_script('window.roomGITestSeed104='+json.dumps(seed,separators=(',',':'))+';')
   def serve(route):
    u=route.request.url.split('room.qa/')[-1].split('?')[0]
    if u=='room.html':route.fulfill(body=source,content_type='text/html')
    elif u=='gi-seed91.json':route.fulfill(body=json.dumps(seed,separators=(',',':')),content_type='application/json')
    elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
    else:route.fulfill(status=404)
   p.route('http://room.qa/**',serve);p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=180000);p.wait_for_function('window.qaHard129 && document.querySelector("canvas")',timeout=180000)
   if stage=='after':p.wait_for_function('window.roomInteriorAudit133?.().applied',timeout=180000);report['materialProfile']=p.evaluate('()=>qaHard129.materialReport()');write();print('ACTUAL MATERIALS',len(report['materialProfile']['rows']),flush=True)
   def wait(mode):
    for i in range(160):
     s=p.evaluate('()=>qaHard129.state()');g=s['gi'];good=g['dayValid'] and g['artificialValid'] and not g['busy'] and s['dayReady']>.98 and s['probe']==1 and s['blend']>.99 and ((mode=='day' and s['sun']>.01) or (mode=='lamp' and s['lamp']>1 and s['sun']<.01))
     if good:return s
     if i%10==0:print('WAIT',stage,mode,i,json.dumps({k:s[k] for k in ('hour','dayReady','lampReady','probe','blend','gi')}),flush=True)
     p.wait_for_timeout(5000)
    raise RuntimeError('source state readiness timeout '+stage+' '+mode)
   for mode,names in shots:
    p.evaluate('(m)=>qaHard129.setMode(m)',mode);wait(mode)
    if mode=='day':report.setdefault('inventory',{})[stage]=p.evaluate('()=>qaHard129.inventory()');report.setdefault('materialInventory',{})[stage]=p.evaluate('()=>qaHard129.materialInventory()');write();print('INVENTORY',stage,json.dumps({k:v for k,v in report['inventory'][stage].items() if k!='newSources'}),flush=True)
    for n in names:
     key=mode+'-'+n;pair=report['captures'].setdefault(key,{})
     q=p.evaluate('a=>qaHard129.capture(...a)',[n,pair.get('before',{}).get('state',{}).get('exposure') if stage=='after' else None]);(out/f'{key}-{stage}.png').write_bytes(base64.b64decode(q.pop('png')));pair[stage]=q;write();print('ACTUAL FRAME',stage,key,'HDR',q['hdr'],flush=True)
   if stage=='after' and not quick:report['sampler']=p.evaluate('()=>qaHard129.samplerAudit()');write();print('AUDIT',json.dumps({k:report['sampler'][k] for k in ('programs','maxUpper','failed','sourceMissing','unknown','packedPrograms','linkedHard','gpu')}),flush=True)
   if stage=='after':report['finalMaterialProfile']=p.evaluate('()=>qaHard129.materialReport()');report['finalGPU']=p.evaluate('()=>qaHard129.state().gpu');write()
   p.close()
  q=report.get('sampler',{});before=report['materialInventory']['before'];after=report['materialInventory']['after'];report['prior138Identical']=len(before['previous'])==len(after['previous'])==138 and before['previous']==after['previous'];report['geometryIdentical']=all(before[k]==after[k] for k in ('meshes','vertices','triangles','materials'));report['totalTextureSourcesUnchanged']=report['inventory']['before']['textureSources']==report['inventory']['after']['textureSources'];report['pairedArticulationMatched']=all(set(pair)=={'before','after'} and pair['before']['view']==pair['after']['view'] for pair in report['captures'].values());intqa=q.get('interior',report['finalMaterialProfile']);report['ok']=not report['errors'] and len(report['captures'])==sum(len(v) for _,v in shots) and report['pairedArticulationMatched'] and report['prior138Identical'] and report['geometryIdentical'] and report['totalTextureSourcesUnchanged'] and (quick or (q['maxUpper']<=16 and not q['failed'] and not q['sourceMissing'] and not q['unknown'] and q['interiorPrograms']>0 and not q['missingInterior'] and q['gpu']['shaderErrors']==0 and not q['gpu']['contextLost'])) and report['finalGPU']['shaderErrors']==0 and not report['finalGPU']['contextLost'] and intqa['rows'] and not intqa['overlap'] and not intqa['missing'] and not intqa['warnings'] and intqa['textureSourcesAdded']==intqa['samplerSlotsAdded']==0 and all(x['sameSlots'] and x['invariant'] for x in intqa['rows'])

 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();b.close()
print('FINAL',json.dumps({'ok':report.get('ok',False),'pairs':len(report['captures']),'errors':report['errors']}),flush=True)
if not report.get('ok'):raise SystemExit(1)
