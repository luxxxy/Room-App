"""Actual UI toggle and exact source predicates, no synthetic material objects."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,re,traceback
root=Path('.room91qa');base=(root/'candidate/room.html').read_text();patched=(root/'classification/room.html').read_text()
assert hashlib.sha256(base.encode()).hexdigest()=='e8bbe01ca8c704155970317d022f34c25c513389ff352894f095ec4ab9761e66'
assert hashlib.sha256(patched.encode()).hexdigest()=='c92022b28bf2acfd98ecc9e6f742bc75338b742fd843052600b52373ab436b4d'
def predicates(s):
 r=re.findall(r'if\((!m\?\.isMeshStandardMaterial[^\n]+)\)\{audit\.skippedMaterials\+\+;return null;\}',s);assert len(r)==1,r
 v=re.findall(r'const valid=a=>(a\?\.isMeshStandardMaterial[^\n]+);',s);assert len(v)==2,v
 return '[m=>!('+r[0]+'),'+','.join('a=>('+x+')' for x in v)+']'
old=predicates(base);new=predicates(patched)
hook=r'''
window.qaRefractionClass133=(()=>{
 const old=__OLD__,fixed=__FIXED__;
 const mats=new Map();scene.traverse(o=>{if(o.isMesh)for(const m of Array.isArray(o.material)?o.material:[o.material])if(m){if(!mats.has(m.id))mats.set(m.id,{m,meshes:0});mats.get(m.id).meshes++;}});
 const control=[...graphics610.querySelectorAll('label')].find(x=>x.textContent.includes('Преломление хрусталя в витрине и на окне'))?.querySelector('input[type=checkbox]');if(!control)throw Error('Missing actual control');
 const phase=want=>{
  if(control.checked!==want){control.checked=want;control.dispatchEvent(new Event('change',{bubbles:true}));}
  const out=[],diff=[];
  for(const {m,meshes} of mats.values()){
   const a=old.map(fn=>!!fn(m)),b=fixed.map(fn=>!!fn(m)),kind=m.userData.windowCrystal123?'windowCrystal':m.userData.displayCrystal?'cabinetCrystal':'other';
   const q={id:m.id,kind,meshes,transmission:m.transmission??0,transparent:m.transparent,old:a,fixed:b};
   if(kind!=='other')out.push(q);
   if(a.some((x,i)=>x!==b[i]))diff.push(q);
  }
  return {checked:control.checked,all:mats.size,crystals:out,diff};
 };
 return ()=>({before:phase(false),on:phase(true),off:phase(false)});
})();
'''.replace('__OLD__',old).replace('__FIXED__',new)
source=base.replace('start277().catch(e=>',hook+'\nstart277().catch(e=>')
source=source.replace('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA classification only: skip unrelated shader warmup */')
source=source.replace('reflections350(t);render368();','reflections350(t);/* QA no drawing needed to inspect actual material objects */')
assets={str(p.relative_to(root/'candidate')):p.read_bytes() for p in (root/'candidate/three').rglob('*.js')}
report={'errors':[],'scope':'Actual stage64 scene materials and real UI control. Exact original and patched collector/motion initializer/motion fallback predicates extracted from guarded sources and evaluated on those same material objects; no GI transport simulation.'}
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 p=b.new_page(viewport={'width':640,'height':360})
 p.on('pageerror',lambda e:report['errors'].append(str(e)))
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=source,content_type='text/html')
  elif u in assets:route.fulfill(body=assets[u],content_type='text/javascript')
  else:route.fulfill(status=404)
 p.route('http://room.qa/**',serve)
 try:
  p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=120000)
  p.wait_for_function('window.qaRefractionClass133',timeout=120000)
  report['actual']=p.evaluate('()=>qaRefractionClass133()')
  a=report['actual'];v=[m for m in a['on']['crystals'] if m['kind']=='windowCrystal'];c=[m for m in a['on']['crystals'] if m['kind']=='cabinetCrystal']
  report['ok']=not report['errors'] and not a['before']['diff'] and not a['off']['diff'] and len(v)==1 and len(c)==1 and v[0]['meshes']==2 and v[0]['transmission']>.9 and not v[0]['transparent'] and all(v[0]['old']) and not any(v[0]['fixed']) and not any(c[0]['old']) and not any(c[0]['fixed']) and len(a['on']['diff'])==1 and a['on']['diff'][0]['kind']=='windowCrystal'
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:b.close()
(root/'classification-report.json').write_text(json.dumps(report,indent=2))
print('FINAL',json.dumps(report),flush=True)
if not report.get('ok'):raise SystemExit(1)
