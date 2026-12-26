"""Actual Three.js isolated authored bedside geometry, not a room/GI render."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,os,base64
base=Path(os.environ['QA_BASE']).read_text();candidate=Path(os.environ['QA_CANDIDATE']).read_text();assets=Path(os.environ['QA_ASSETS']);out=Path(os.environ['QA_OUT']);out.mkdir(parents=True,exist_ok=True)
assert hashlib.sha256(base.encode()).hexdigest()=='3088ea3a5024995482a443291a63a9bfc11d703f47833a684f316bc8453d2e1a'
assert hashlib.sha256(candidate.encode()).hexdigest()=='a569c5bc81f93f0bfea289a3b8a467f08cb2051be05d7818f37755ba0a49dcdb'
start='for(const [i,[x,z,h,c]] of [[-.12,.04,.22';end='\nfor(const o of dresser.children)';a=base.index(start);b=base.index(end,a);old=base[a:b];new=Path(__file__).with_name('tableProps136.js').read_text();assert new in candidate
prefix='''<!doctype html><meta charset=utf-8><style>body{margin:0;background:#252628}</style><script type=importmap>{"imports":{"three":"/three/build/three.module.js"}}</script><script type=module>
import * as T from 'three';import {RoundedBoxGeometry} from '/three/examples/jsm/geometries/RoundedBoxGeometry.js';
const scene=new T.Scene();scene.background=new T.Color(0x555453);const camera=new T.PerspectiveCamera(36,1.4,.015,8);const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(1008,720);r.setPixelRatio(1);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.outputColorSpace=T.SRGBColorSpace;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.12;document.body.appendChild(r.domElement);
const table=new T.Group();scene.add(table);const mat=(c,r=.7,m=0)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m});const black=mat(0x101214,.18,.3);function mesh(g,m,x,y,z,parent=table){const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=true;o.receiveShadow=true;parent.add(o);return o;}function hard385(w,h,d,r){const radius=Math.min(r,w*.49,h*.49,d*.49);return new RoundedBoxGeometry(w,h,d,Math.ceil(radius<.003?1:radius<.009?2:radius<.025?3:5),radius);}function rounded(x,y,z,w,h,d,m,parent=table,r=.04){return mesh(hard385(w,h,d,r),m,x,y,z,parent);}function ball(x,y,z,a,b,c,m,parent=table){const o=mesh(new T.SphereGeometry(1,Math.ceil(Math.max(a,b,c)<.025?20:Math.max(a,b,c)<.08?32:48),Math.ceil(Math.max(a,b,c)<.025?12:Math.max(a,b,c)<.08?24:32)),m,x,y,z,parent);o.scale.set(a,b,c);return o;}function markProp134(o,k){o.userData.pickup134=k;return o;}
// Same original table disk dimensions and support; approximate plain wood
// colour only in this isolated fixture (actual scene uses existing full maps).
const wood=mat(0xc3a67a,.56),edge=mat(0x39291e,.50),steel=mat(0xb9b8ae,.35,.8);mesh(new T.CylinderGeometry(.24,.24,.035,72),[edge,wood,wood],0,.57,0);mesh(new T.CylinderGeometry(.225,.225,.025,72),[edge,wood,wood],0,.045,0);for(let i=0;i<3;i++){let a=i*2.094,x=Math.cos(a)*.16,z=Math.sin(a)*.16;mesh(new T.CylinderGeometry(.013,.013,.53,24),steel,x,.285,z);}
mesh(new T.PlaneGeometry(10,10),mat(0x76736b,.9),0,0,0,scene).rotation.x=-Math.PI/2;
const hemi=new T.HemisphereLight(0xfff4e3,0x67696b,2.1);scene.add(hemi);const key=new T.DirectionalLight(0xfff0d7,3.8);key.position.set(-1.6,2.8,1.2);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.camera.left=key.shadow.camera.bottom=-.8;key.shadow.camera.right=key.shadow.camera.top=.8;key.shadow.normalBias=.002;scene.add(key,key.target);const fill=new T.DirectionalLight(0xdce9ff,1.2);fill.position.set(.9,1.6,-1.3);scene.add(fill);
'''
suffix='''
window.captureFixture=()=>{camera.position.set(.62,1.19,.74);camera.lookAt(0,.655,.015);camera.updateMatrixWorld(true);r.render(scene,camera);return {png:r.domElement.toDataURL('image/png').split(',')[1],draws:r.info.render.calls,triangles:r.info.render.triangles,programs:r.info.programs.length,webgl:r.getContext().isContextLost()};};
</script>'''
report={'scope':'Actual isolated authored Three geometry; identical neutral direct light and camera; no room GI, plain fixture tabletop only.','errors':[],'captures':{}}
with sync_playwright() as pw:
 browser=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 for name,code in [('before',old),('after',new)]:
  p=browser.new_page(viewport={'width':1008,'height':720});p.on('pageerror',lambda e:report['errors'].append(str(e)));p.on('console',lambda m:report['errors'].append(m.text) if m.type=='error' else None)
  def serve(route):
   path=route.request.url.split('room.qa/')[-1];f=assets/path
   if path=='fixture.html':route.fulfill(body=prefix+code+suffix,content_type='text/html')
   elif f.is_file():route.fulfill(body=f.read_bytes(),content_type='text/javascript')
   else:route.fulfill(status=404)
  p.route('http://room.qa/**',serve);p.goto('http://room.qa/fixture.html');p.wait_for_function('window.captureFixture',timeout=120000);q=p.evaluate('()=>captureFixture()');(out/f'fixture-{name}.png').write_bytes(base64.b64decode(q.pop('png')));report['captures'][name]=q;p.close()
 browser.close()
report['ok']=not report['errors'] and len(report['captures'])==2 and all(not x['webgl'] for x in report['captures'].values());(out/'fixture-report.json').write_text(json.dumps(report,indent=2));print('FIXTURE',report);assert report['ok']
