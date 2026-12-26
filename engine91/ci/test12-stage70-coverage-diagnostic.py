"""Actual combined stage70 material inventory, numeric only."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,traceback
root=Path('.room91qa');candidate=root/'candidate';raw=(candidate/'room.html').read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha=='a00570409f1f243f864434a61e4127346cc48ab9f4cc057a96ef6fd951361b73'
assets={str(p.relative_to(candidate)):p.read_bytes() for p in (candidate/'three').rglob('*.js')}
coverage=r"""
function qaCombinedCoverage134(){
 const lists={hard:window.roomHardMaterials129().materials,textiles:window.roomTextileAudit132(),optics:window.roomOptics132().materials,remainingTextiles:window.roomRemainingTextiles133().materials,interior:window.roomInteriorAudit133().rows,smallOptics:window.roomOpticalSmall134().materials};
 const groups=Object.fromEntries(Object.entries(lists).map(([k,a])=>[k,new Set(a.map(m=>m.id))]));
 const union=new Set(Object.values(groups).flatMap(s=>[...s])),all=new Map(),visible=new Map(),unknown=new Map(),membership=new Map();
 let meshes=0,visibleMeshes=0,updatedMeshes=0,visibleUpdatedMeshes=0,allSlotsUpdated=0,visibleAllSlotsUpdated=0,slots=0,updatedSlots=0,visibleSlots=0,visibleUpdatedSlots=0,vertices=0,triangles=0;
 function isVisible(o){for(let p=o;p;p=p.parent)if(!p.visible)return false;return true;}
 function label(o){for(let p=o;p&&p!==scene;p=p.parent)if(p.name)return p.name;return '(unnamed)';}
 function exterior(o){for(let p=o;p;p=p.parent)if(p===yard269||p===skyDome820)return true;return false;}
 for(const [k,s] of Object.entries(groups))for(const id of s){if(!membership.has(id))membership.set(id,[]);membership.get(id).push(k);}
 scene.traverse(o=>{if(!o.isMesh)return;meshes++;if(o.geometry?.attributes.position){vertices+=o.geometry.attributes.position.count;triangles+=(o.geometry.index?.count||o.geometry.attributes.position.count)/3;}
  const ms=(Array.isArray(o.material)?o.material:[o.material]).filter(Boolean),isVis=isVisible(o),u=ms.filter(m=>union.has(m.id));slots+=ms.length;updatedSlots+=u.length;if(isVis){visibleMeshes++;visibleSlots+=ms.length;visibleUpdatedSlots+=u.length;}if(u.length){updatedMeshes++;if(isVis)visibleUpdatedMeshes++;}if(ms.length&&u.length===ms.length){allSlotsUpdated++;if(isVis)visibleAllSlotsUpdated++;}
  for(const m of ms){all.set(m.id,m);if(isVis)visible.set(m.id,m);if(isVis&&!union.has(m.id)&&m.isMeshStandardMaterial&&!exterior(o)){let l=label(o);if(!unknown.has(l))unknown.set(l,{name:l,count:0,materials:new Set()});let x=unknown.get(l);x.count++;x.materials.add(m.id);}}
 });
 const counts=Object.fromEntries(Object.entries(groups).map(([k,s])=>[k,{registered:s.size,actual:[...s].filter(id=>all.has(id)).length,visible:[...s].filter(id=>visible.has(id)).length,missing:[...s].filter(id=>!all.has(id))}]));
 return {counts,updatedUnion:[...union].filter(id=>all.has(id)).length,visibleUnion:[...union].filter(id=>visible.has(id)).length,overlap:[...membership].filter(([id,k])=>k.length>1).map(([id,k])=>({id,k})),allMaterials:all.size,allPBR:[...all.values()].filter(m=>m.isMeshStandardMaterial).length,visibleMaterials:visible.size,visiblePBR:[...visible.values()].filter(m=>m.isMeshStandardMaterial).length,meshes,visibleMeshes,updatedMeshes,visibleUpdatedMeshes,allSlotsUpdated,visibleAllSlotsUpdated,slots,updatedSlots,visibleSlots,visibleUpdatedSlots,vertices,triangles,remainingInterior:[...unknown.values()].map(q=>({...q,materials:[...q.materials]})).sort((a,b)=>b.count-a.count).slice(0,45)};
}
window.qaCombinedCoverage134=qaCombinedCoverage134;
"""
source=raw.decode()
for a,b in [('start277().catch(e=>',coverage+'\nstart277().catch(e=>'),('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA coverage actual scene; no unrelated shader warmup */'),('reflections350(t);render368();','reflections350(t);/* QA inventory only */')]:
 assert source.count(a)==1,a;source=source.replace(a,b)
old='start277().catch(e=>{console.error(e);'
assert source.count(old)==1
source=source.replace(old,'start277().catch(e=>{window.qaStartupError134=String(e.stack||e);console.error(e);')
report={'sha':sha,'errors':[],'consoleErrors':[]}
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 p=b.new_page(viewport={'width':640,'height':360});p.on('pageerror',lambda e:report['errors'].append(str(e)));p.on('console',lambda m:report['consoleErrors'].append(m.text[:1000]) if m.type=='error' else None)
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=source,content_type='text/html')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 p.route('http://room.qa/**',serve)
 try:
  p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=240000)
  p.wait_for_function('window.qaStartupError134 || (window.qaCombinedCoverage134 && window.roomHardMaterials129?.().applied && window.roomRemainingTextiles133?.().applied && window.roomInteriorAudit133?.().applied)',timeout=240000)
  report['flags']=p.evaluate('()=>({error:window.qaStartupError134,hard:window.roomHardMaterials129?.().applied,remaining:window.roomRemainingTextiles133?.().applied,interior:window.roomInteriorAudit133?.().applied,probe:!!window.qaCombinedCoverage134,hardCount:window.roomHardMaterials129?.().materials?.length,remainingCount:window.roomRemainingTextiles133?.().materials?.length,interiorCount:window.roomInteriorAudit133?.().rows?.length})')
  if report['flags'].get('error'):raise RuntimeError('Actual startup: '+report['flags']['error'])
  q=p.evaluate('()=>qaCombinedCoverage134()');report['coverage']=q
  report['ok']=not report['errors'] and not q['overlap'] and all(not x['missing'] and x['registered']==x['actual'] for x in q['counts'].values()) and q['updatedUnion']==sum(x['actual'] for x in q['counts'].values())
 except Exception as e:
  report['failure']=str(e);traceback.print_exc()
  try:report['flags']=p.evaluate('()=>({error:window.qaStartupError134,hard:window.roomHardMaterials129?.().applied,remaining:window.roomRemainingTextiles133?.().applied,interior:window.roomInteriorAudit133?.().applied,probe:!!window.qaCombinedCoverage134,hardCount:window.roomHardMaterials129?.().materials?.length,remainingCount:window.roomRemainingTextiles133?.().materials?.length,interiorCount:window.roomInteriorAudit133?.().rows?.length})')
  except Exception:pass
 finally:b.close()
(root/'stage70-coverage-report.json').write_text(json.dumps(report,indent=2))
print('FINAL',json.dumps(report),flush=True)
if not report.get('ok'):raise SystemExit(1)
