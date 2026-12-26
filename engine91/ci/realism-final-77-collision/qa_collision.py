from pathlib import Path
from playwright.sync_api import sync_playwright
import zipfile,json,hashlib,math,sys
D=Path('.room91qa/collision');D.mkdir(exist_ok=True)
raw=(Path('.room91qa/candidate/room.html')).read_text()
assets={str(p.relative_to('.room91qa/candidate')):p.read_bytes() for p in Path('.room91qa/candidate/three').rglob('*.js')}
hook="""
window.qaCollision132={
 start(){refreshPlayerCollision132();return {bed:playerCollision132.bed.map(({box:b,name,standable})=>({name,standable,min:b.min.toArray(),max:b.max.toArray()})),obstacles,raised:playerCollision132.count,dynamic:playerCollision132.dynamic.length};},
 place(x,z,a=0){stop335();Object.assign(player132,makePlayer132(x,z));camera.position.set(x,1.55,z);yaw=a;pitch=-.18;orient();refreshPlayerCollision132();return window.roomPlayer132();},
 turn(a){yaw=a;orient();},
 free(x,z,y=0){return playerWorld132.free(x,z,y,PLAYER132.stand);},
 oldFree(x,z){return free(x,z)&&movingFree247(x,z)&&playerClearance132(x,z,0)>=PLAYER132.stand;},
 grid(){const pts=[];for(let x=-2.3;x<2.32;x+=.025)for(let z=-2.65;z<2.67;z+=.025)if(playerFloorFree132(x,z)&&!free(x,z)&&playerWorld132.free(x,z,0,PLAYER132.stand))pts.push([x,z]);return pts;},
 gapPath(){const pts=this.grid();for(const [x,z] of pts)for(const yaw of [0,Math.PI/2,Math.PI,-Math.PI/2]){const dx=-Math.sin(yaw),dz=-Math.cos(yaw),a=x-dx*.20,b=z-dz*.20;if(!this.oldFree(a,b))continue;let ok=true;for(let t=0;t<=.36;t+=.01)if(!this.free(a+dx*t,b+dz*t)){ok=false;break;}if(ok)return {a,b,yaw,target:[x,z],end:[a+dx*.36,b+dz*.36],points:pts.length};}return {points:pts.length};},
 step(n){for(let i=0;i<n;i++)playerFrame132(1/120);return {...window.roomPlayer132(),joy:[...joy335],held:[...playerPointers132.values()],ready:player132.jumpQueued};},
 capture(){scene.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;r.render(scene,camera);return {renderer:r.info.render,health:window.roomGPUHealth42()};},
 coords(){let p=pad335.getBoundingClientRect(),b=playerButtons132.get('jump').getBoundingClientRect();return {joy:[p.left+p.width/2,p.top+p.height/2],jump:[b.left+b.width/2,b.top+b.height/2]};}
};
"""
def replace(a,b):
 global raw
 assert raw.count(a)==1,(a[:100],raw.count(a));raw=raw.replace(a,b)
replace('start277().catch(e=>{console.error(e);',hook+'\nstart277().catch(e=>{window.qaStartupError137=String(e.stack||e);console.error(e);')
replace('if(r.compileAsync)await r.compileAsync(scene,camera);else r.compile(scene,camera);','/* QA actual first draw links used programs. */')
replace('for(let i=0;i<3;i++){if(i===0)r.shadowMap.needsUpdate=true;r.render(scene,camera);await new Promise(resolve=>requestAnimationFrame(resolve));}','/* QA render only on capture to isolate controller and actual geometry. */')
replace('r.domElement.style.visibility="visible";prev=performance.now();requestAnimationFrame(loop);setTimeout(()=>run348(true),500);','r.domElement.style.visibility="visible";prev=performance.now();window.qaCollisionReady=true;')
settings={"scale":50,"sun":256,"lamp":128,"tvShadow":128,"moonShadowSize":256,"mirrorSize":0,"mirrorMSAA":0,"volume":0,"wet":0,"probe":0,"probeSize":32,"probeRefresh":1,"probePairDelay":0,"diagnostics":False,"fpsLimit":30,"adaptive":False}
report={'errors':[],'scope':'Actual integrated stage77 / 9.2-realism scene; trusted mobile CDP pointer gestures and actual fixed-step frame controller. GI disabled only in QA to isolate collision and actual renderer executes a direct/fallback frame, not final GI. No screenshot is saved.'}
def save(): (D/'report.json').write_text(json.dumps(report,indent=2))
with sync_playwright() as pw:
 br=pw.chromium.launch(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 p=br.new_page(viewport={'width':960,'height':432},device_scale_factor=1,is_mobile=True,has_touch=True)
 p.add_init_script('localStorage.setItem("room.graphics610",'+json.dumps(json.dumps(settings))+');')
 p.on('pageerror',lambda e:report['errors'].append(str(e)[:800]))
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0];route.fulfill(body=raw if u=='room.html' else assets.get(u,b''),status=200 if u=='room.html' or u in assets else 404,content_type='text/html' if u=='room.html' else 'text/javascript')
 p.route('http://room.qa/**',serve)
 p.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=120000)
 p.wait_for_function('window.qaCollisionReady||window.qaStartupError137',timeout=120000)
 assert p.evaluate('window.qaCollisionReady'),p.evaluate('window.qaStartupError137')
 ev=lambda e,arg=None:p.evaluate(e,arg)
 report['build']=ev('()=>window.roomEngineBuild');assert report['build']=={'version':'9.2-realism','stage':77},report['build'];
 geo=ev('()=>qaCollision132.start()');report['geometry']=geo;save();print('GEOMETRY',geo,flush=True)
 bb=next(b for b in geo['bed'] if b['standable']);x=bb['max'][0]+.16; z=(bb['min'][2]+bb['max'][2])/2
 cdp=p.context.new_cdp_session(p)
 def touch(kind,points):cdp.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':[{'x':a,'y':b,'id':i,'radiusX':3,'radiusY':3,'force':1} for i,a,b in points]})
 def setpos(a,b,yaw):return ev('q=>qaCollision132.place(...q)',[a,b,yaw])
 def step(n):return ev('n=>qaCollision132.step(n)',n)
 start=setpos(x,z,math.pi/2);coords=ev('()=>qaCollision132.coords()');print('START',start,coords,flush=True)
 jx,jy=coords['joy'];bx,by=coords['jump']
 def holdjoy():touch('touchStart',[(1,jx,jy)]);touch('touchMove',[(1,jx,jy-39)])
 def release():touch('touchEnd',[])
 holdjoy();before=step(90);release();report['walkBlocked']=before;print('WALK',before,flush=True)
 start=setpos(x,z,math.pi/2);holdjoy();touch('touchStart',[(1,jx,jy-39),(2,bx,by)]);q=step(1);seq=[q];print('INPUT',q,flush=True)
 for i in range(25):seq.append(step(6))
 release();settled=step(60);report['jump']=seq;report['landed']=settled;save();print('LANDED',settled,'APEX',max(q['feetY'] for q in seq),flush=True)
 # Capture actual normal renderer from landed stance.
 report['render']=ev('()=>qaCollision132.capture()');save()
 # Descend normally off the mattress, no teleport: reverse the actual touch joystick.
 ev("()=>qaCollision132.turn(-Math.PI/2)");holdjoy();down=[step(12) for _ in range(25)];release();report['descent']=down;report['descended']=step(60);save()
 # Find an actual scene gap formerly blocked only by the square footprint rule.
 path=ev('()=>qaCollision132.gapPath()');report['gapPath']=path;print('GAP',path,flush=True)
 if 'a' in path:
  setpos(path['a'],path['b'],path['yaw']);holdjoy();gap=[step(3) for _ in range(30)];release();report['gap']=gap
 # Actual solid room bounds and wardrobe geometry controls.
 report['negative']={'wall':ev('()=>qaCollision132.free(2.42,0)'), 'wardrobe':ev('()=>qaCollision132.free(2.10,1.58)'), 'headboard':ev('()=>qaCollision132.free(-1.72,-1.67,.69)')}
 report['checks']={'walkingBlocked':before['x']>=bb['max'][0]+.10,'actualMobileJump':max(q['feetY'] for q in seq)>.61,'landed':settled['grounded'] and abs(settled['feetY']-bb['max'][1])<.015 and settled['x']<bb['max'][0],'descent':report['descended']['grounded'] and report['descended']['feetY']<.015,'gap':bool(report.get('gap')) and any(math.hypot(q['x']-path['target'][0],q['z']-path['target'][1])<.04 for q in report.get('gap',[])), 'solid':not any(report['negative'].values())}
 print('CHECKS',report['checks'],flush=True);save();br.close()
 assert all(report['checks'].values()),report['checks']
 assert not report['errors'] and not report['render']['health']['contextLost'] and report['render']['health']['shaderErrors']==0,report['render']
