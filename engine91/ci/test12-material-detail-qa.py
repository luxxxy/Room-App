"""Actual stage65 scene shared-material coverage; no private image data, no production changes."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,traceback
root=Path('.room91qa');candidate=root/'candidate';raw=(candidate/'room.html').read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha=='f1243f5a4049ff1d887763c21cdfbdae00bec9a29e094279677c978bc79113ec'
assets={str(p.relative_to(candidate)):p.read_bytes() for p in (candidate/'three').rglob('*.js')}
source=raw.decode();opt='({kind,roughness:m.roughness';assert source.count(opt)==1;source=source.replace(opt,'({id:m.id,kind,roughness:m.roughness')
hook=r"""window.qaCoverage133=(()=>{
 function coverage(){
  const hard=new Set((window.roomHardMaterials129?.().materials||[]).map(m=>m.id)),textile=new Set((window.roomTextileAudit132?.()||[]).map(m=>m.id)),optic=new Set((window.roomOptics132().materials||[]).map(m=>m.id));
  const union=new Set([...hard,...textile,...optic]),all=new Map(),visible=new Map(),stats={meshes:0,updatedMeshes:0,allSlotsUpdated:0,visibleMeshes:0,visibleUpdatedMeshes:0,visibleAllSlotsUpdated:0},generic=new Map();
  function label(o){for(let p=o;p&&p!==scene;p=p.parent)if(p.name)return p.name;return '(unnamed)';}
  function isVisible(o){for(let p=o;p;p=p.parent)if(!p.visible)return false;return true;}
  scene.traverse(o=>{if(!o.isMesh)return;stats.meshes++;const mats=(Array.isArray(o.material)?o.material:[o.material]).filter(Boolean),v=isVisible(o),updates=mats.filter(m=>union.has(m.id));for(const m of mats){all.set(m.id,m);if(v)visible.set(m.id,m);}if(updates.length)stats.updatedMeshes++;if(mats.length&&updates.length===mats.length)stats.allSlotsUpdated++;if(v){stats.visibleMeshes++;if(updates.length)stats.visibleUpdatedMeshes++;if(mats.length&&updates.length===mats.length)stats.visibleAllSlotsUpdated++;
    if(!updates.length&&mats.some(m=>m.isMeshStandardMaterial)){let outdoor=false;for(let p=o;p;p=p.parent)if(p===yard269||p===skyDome820)outdoor=true;if(!outdoor){const k=label(o);if(!generic.has(k))generic.set(k,{name:k,meshes:0,mats:new Set(),mapped:0});const q=generic.get(k);q.meshes++;for(const m of mats)if(m.isMeshStandardMaterial){q.mats.add(m.id);if(m.map)q.mapped++;}}}
  }});
  const groupCount=(set,map)=>[...set].filter(id=>map.has(id)).length;const pbr=map=>[...map.values()].filter(m=>m.isMeshStandardMaterial).length;
  const detail=new Map();
  scene.traverse(o=>{
   if(!o.isMesh)return;let outdoor=false;for(let p=o;p;p=p.parent)if(p===yard269||p===skyDome820)outdoor=true;if(outdoor||o.isReflector)return;
   for(const m of Array.isArray(o.material)?o.material:[o.material]){
    if(!m?.isMeshStandardMaterial||union.has(m.id))continue;
    if(!detail.has(m.id)){
     const textures={};for(const k of ['map','normalMap','bumpMap','roughnessMap','metalnessMap','alphaMap','aoMap','emissiveMap','lightMap','sheenColorMap','sheenRoughnessMap'])if(m[k])textures[k]={name:m[k].name||'',width:m[k].image?.width||0,height:m[k].image?.height||0,src:m[k].source?.uuid||'',colorSpace:m[k].colorSpace};
     detail.set(m.id,{id:m.id,type:m.type,profile:m.userData.roomMaterialProfile||null,textureKey:m.userData.roomTextureKey||null,flags:Object.keys(m.userData).sort(),color:m.color.getHexString(),roughness:m.roughness,metalness:m.metalness,transparent:m.transparent,opacity:m.opacity,transmission:m.transmission??null,ior:m.ior??null,clearcoat:m.clearcoat??null,emissive:m.emissive?.getHexString()||null,emissiveIntensity:m.emissiveIntensity,environment:roomMaterials278.get(m)??m.envMapIntensity,bumpScale:m.bumpScale,normalScale:m.normalScale?.toArray()||null,side:m.side,depthWrite:m.depthWrite,textures,meshes:0,visible:0,unnamed:0,uv:0,examples:new Set(),geometryTypes:new Set(),groups:new Set(),customShader:m.onBeforeCompile!==T.Material.prototype.onBeforeCompile});
    }
    const q=detail.get(m.id);q.meshes++;if(isVisible(o))q.visible++;if(!o.name)q.unnamed++;if(o.geometry?.attributes.uv)q.uv++;q.geometryTypes.add(o.geometry?.type||'');if(o.name)q.examples.add(o.name);for(let p=o.parent;p&&p!==scene;p=p.parent)if(p.name){q.groups.add(p.name);break;}
   }
  });
  const unchangedInteriorMaterials=[...detail.values()].map(q=>({...q,examples:[...q.examples],geometryTypes:[...q.geometryTypes],groups:[...q.groups]})).sort((a,b)=>b.visible-a.visible);
  return {unchangedInteriorMaterials,allMaterials:all.size,allPBR:pbr(all),visibleMaterials:visible.size,visiblePBR:pbr(visible),hard:groupCount(hard,all),textile:groupCount(textile,all),optics:groupCount(optic,all),updatedUnion:groupCount(union,all),unchanged:all.size-groupCount(union,all),visibleHard:groupCount(hard,visible),visibleTextile:groupCount(textile,visible),visibleOptics:groupCount(optic,visible),visibleUnion:groupCount(union,visible),visibleUnchanged:visible.size-groupCount(union,visible),stats,unchangedVisibleNamedGroups:[...generic.values()].map(q=>({name:q.name,meshes:q.meshes,materials:q.mats.size,mappedSlots:q.mapped})).filter(q=>q.name!=='(unnamed)').sort((a,b)=>b.meshes-a.meshes).slice(0,40),unnamed:generic.get('(unnamed)')?.meshes||0,scope:'Visibility means actual ancestor visibility, not every mesh inside one camera frustum. Unchanged materials can already be visually correct; Basic/Shader helpers and exterior are not candidate material targets.'};
 }
 return coverage;
})();"""
source=source.replace('start277().catch(e=>',hook+'\nstart277().catch(e=>')
source=source.replace('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA coverage actual scene; no unrelated shader warmup */')
source=source.replace('reflections350(t);render368();','reflections350(t);/* QA inventory only */')
report={'sha':sha,'errors':[]}
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 p=b.new_page(viewport={'width':640,'height':360});p.on('pageerror',lambda e:report['errors'].append(str(e)))
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=source,content_type='text/html')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 p.route('http://room.qa/**',serve)
 try:
  p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=120000)
  p.wait_for_function('window.qaCoverage133',timeout=120000)
  report['coverage']=p.evaluate('()=>qaCoverage133()')
  q=report['coverage'];report['ok']=not report['errors'] and q['allMaterials']==419 and q['hard']==43 and q['textile']==40 and q['optics']==55 and q['updatedUnion']>100
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:b.close()
(root/'stage65-material-detail-report.json').write_text(json.dumps(report,indent=2))
print('FINAL',json.dumps({'ok':report.get('ok',False),'errors':report['errors'],'materials':len(report.get('coverage',{}).get('unchangedInteriorMaterials',[]))}),flush=True)
if not report.get('ok'):raise SystemExit(1)
