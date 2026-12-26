#!/usr/bin/env python3
"""Full real-engine browser/WebView-input QA harness. No build or workflow trigger.
Usage after approved combined candidate exists:
  python live_player_qa.py --candidate path/room.html --asset-apk path/Room.apk --out path/report.json [--gi-ready]
Use exact candidate and renderer assets from the corresponding authorized APK.
The diagnostic hook only relocates the camera to geometry-selected test positions,
counts real animation frames and invokes the dormant seat API for its own gate.
Movement/keyboard and touch actions are actual browser events, not direct inputs.
"""
from pathlib import Path
from zipfile import ZipFile
from playwright.sync_api import sync_playwright
import argparse,base64,hashlib,json,math,re,traceback
p=argparse.ArgumentParser();p.add_argument('--candidate',type=Path,required=True);p.add_argument('--asset-apk',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--gi-ready',action='store_true');p.add_argument('--chromium');p.add_argument('--desktop',action='store_true',help='Use desktop viewport and keyboard context; native touch still enabled for combined gate');p.add_argument('--frames-dir',type=Path);a=p.parse_args()
raw=a.candidate.read_bytes();s=raw.decode();sha=hashlib.sha256(raw).hexdigest()
with ZipFile(a.asset_apk) as z: assets={n.removeprefix('assets/'):z.read(n) for n in z.namelist() if n.startswith('assets/three/') or n=='assets/gi-seed91.json'}
hook=r'''
window.playerLiveQA132=(()=>{
 let sim=0,frames=0,maxY=0,launches=0,lastGround=true,started=performance.now(),frameTimes=[],cpuTimes=[];const original=playerFrame132;
 playerFrame132=function(dt){const t=performance.now();original(dt);cpuTimes.push(performance.now()-t);if(cpuTimes.length>120)cpuTimes.shift();if(menu335.hidden&&!document.hidden){sim+=dt;frames++;frameTimes.push(performance.now());if(frameTimes.length>120)frameTimes.shift();maxY=Math.max(maxY,player132.feetY);if(lastGround&&!player132.grounded)launches++;lastGround=player132.grounded;}};
 const status=()=>({...window.roomPlayer132(),sim,frames,maxY,launches,wallMs:performance.now()-started,playerCpuMeanMs:cpuTimes.reduce((a,b)=>a+b,0)/Math.max(1,cpuTimes.length),playerCpuP95Ms:([...cpuTimes].sort((a,b)=>a-b))[Math.max(0,Math.ceil(cpuTimes.length*.95)-1)]||0,actualFPS:frameTimes.length>1?(frameTimes.length-1)*1000/(frameTimes[frameTimes.length-1]-frameTimes[0]):0,camera:camera.position.toArray(),yaw,pitch,joy:joy335.slice(),joyId:joyId335,look:touch,keys:Object.keys(keys).filter(k=>keys[k]),playerKeys:[...playerKeys132],pointers:[...playerPointers132],queued:player132.jumpQueued,seat:!!player132.seat,source:state348(),gi:window.roomGICacheAudit64(),contact:window.roomContact108(),menu:!menu335.hidden,draws:r.info.render.calls});
 function valid(x,z,h=1.70){return playerWorld132.free(x,z,0,h);}
 function locate(){refreshPlayerCollision132();let best=null;for(let x=-2.15;x<2.15;x+=.14)for(let z=-2.45;z<2.45;z+=.14){if(!valid(x,z)||playerClearance132(x,z,0)<2.13)continue;for(let j=0;j<8;j++){const yaw=j*Math.PI/4;let d=0;for(let k=.05;k<=1.35;k+=.05){if(!valid(x-Math.sin(yaw)*k,z-Math.cos(yaw)*k))break;d=k;}if(!best||d>best.space)best={x,z,yaw,space:d};}}if(!best||best.space<.75)throw Error('No safe actual room walking test corridor');return best;}
 function place(q){stop335();refreshPlayerCollision132();if(!valid(q.x,q.z))throw Error('Unsafe test position');Object.assign(player132,makePlayer132(q.x,q.z));camera.position.set(q.x,1.55,q.z);yaw=q.yaw;pitch=0;orient();maxY=0;launches=0;lastGround=true;return status();}
 function wallPose(){refreshPlayerCollision132();for(let z=-2.4;z<2.5;z+=.08)for(const side of [-1,1]){const x=side*2.27;if(valid(x,z)&&valid(x,z-.30)&&!valid(x+side*.10,z))return {x,z,yaw:side>0?-Math.PI/4:Math.PI/4,side};}return null;}
 function roofPose(){refreshPlayerCollision132();for(let z=-2.6;z<2.6;z+=.1)for(let x=-2.3;x<2.3;x+=.1){const top=playerClearance132(x,z,0);if(top>1.74&&top<2.09&&valid(x,z))return {x,z,yaw:0,top};}return null;}
 function crouchPose(){refreshPlayerCollision132();for(let z=-2.5;z<2.5;z+=.12)for(let x=-2.2;x<2.2;x+=.12){const top=playerClearance132(x,z,0);if(top>1.10&&top<1.69&&valid(x,z,1.08)&&!valid(x,z,1.70))return {x,z,top};}return null;}
 function seatCheck(){refreshPlayerCollision132();const x=-1.85,z=.15,cushions=[];scene.traverse(o=>{if(o.isMesh&&o.name==='Big sofa seat cushion')cushions.push(o);});const ray=new T.Raycaster(new T.Vector3(x,1.5,z),new T.Vector3(0,-1,0),0,1.4);const support=ray.intersectObjects(cushions,false)[0],surface=support?.point.y;if(cushions.length!==3||!(surface>.40&&surface<.85))throw Error('Actual sofa cushion triangle not identified: '+surface+' / '+cushions.length);let exit=null,best=Infinity;for(let xx=-1.55;xx<-.5;xx+=.05)for(let zz=z-.5;zz<z+.5;zz+=.05){const d=Math.hypot(xx-x,zz-z);if(d<best&&d<1.4&&valid(xx,zz)){best=d;exit={x:xx,z:zz};}}if(!exit)throw Error('No collision-valid sofa exit');const enter=enterPlayerSeat132({x,z,feetY:0,eyeY:surface+.64});const blockedExit=leavePlayerSeat132(x,z);return {enter,blockedExit,exit,surface,supportMesh:support.object.name,supportPoint:support.point.toArray(),status:status()};}
 function leave(q){return {ok:leavePlayerSeat132(q.x,q.z),status:status()};}
 function setCrouchTest(q){stop335();refreshPlayerCollision132();if(!valid(q.x,q.z,1.08))throw Error('Unsafe actual crouch test point');Object.assign(player132,makePlayer132(q.x,q.z),{height:1.08,stance:'crouch'});camera.position.set(q.x,.93,q.z);yaw=0;pitch=0;orient();return status();}
 function image(){render368();return r.domElement.toDataURL('image/png').split(',')[1];}
 return {status,locate,place,wallPose,roofPose,crouchPose,seatCheck,leave,setCrouchTest,image};
})();
'''
anchor='start277().catch(e=>';assert s.count(anchor)==1;s=s.replace(anchor,hook+'\n'+anchor)
report={'sourceSha':sha,'errors':[],'gates':{},'note':'Actual room engine and real keyboard/CDP multitouch; QA hook camera relocation and dormant seat validation only.'}
a.out.parent.mkdir(parents=True,exist_ok=True)
def write():a.out.write_text(json.dumps(report,indent=2,ensure_ascii=False))
with sync_playwright() as pw:
 args=dict(args=['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader'])
 if a.chromium: args['executable_path']=a.chromium
 browser=pw.chromium.launch(**args)
 context=browser.new_context(viewport={'width':960,'height':540},device_scale_factor=1,has_touch=True,is_mobile=not a.desktop)
 page=context.new_page();page.on('pageerror',lambda e:report['errors'].append(str(e)));page.on('console',lambda m:report['errors'].append(re.sub(r'data:[^\s]+','[data omitted]',m.text)[:500]) if m.type=='error' else None)
 # Low-cost actual mobile settings, no GI/shader bypass. Real renderer renders on RAF.
 page.add_init_script("localStorage.setItem('room.graphics610',JSON.stringify({scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,diagnostics:true,fpsLimit:30,adaptive:false,volumeDepth:false,giIdle:false}));")
 if 'gi-seed91.json' in assets:page.add_init_script('window.roomGITestSeed104='+assets['gi-seed91.json'].decode()+';')
 def serve(route):
  u=route.request.url.split('room.qa/')[-1].split('?')[0]
  if u=='room.html':route.fulfill(body=s,content_type='text/html')
  elif u in assets:route.fulfill(body=assets[u],content_type='application/json' if u.endswith('.json') else 'text/javascript')
  else:route.fulfill(status=404)
 page.route('http://room.qa/**',serve)
 def js(expr,arg=None):return page.evaluate(expr,arg)
 def status():return js('()=>playerLiveQA132.status()')
 def frame(name,ui=False):
  if not a.frames_dir:return
  a.frames_dir.mkdir(parents=True,exist_ok=True)
  if ui:page.screenshot(path=str(a.frames_dir/(name+'.png')))
  else:(a.frames_dir/(name+'.png')).write_bytes(base64.b64decode(js('()=>playerLiveQA132.image()')))
  print('FRAME',name,flush=True)
 def until_sim(dt):
  end=status()['sim']+dt;page.wait_for_function('(end)=>playerLiveQA132.status().sim>=end',arg=end,timeout=120000);return status()
 def place(q):return js('q=>playerLiveQA132.place(q)',q)
 def held(key,dt):page.keyboard.down(key);q=until_sim(dt);page.keyboard.up(key);return q
 def distance(q,b):return math.hypot(q['x']-b['x'],q['z']-b['z'])
 try:
  page.goto('http://room.qa/room.html',wait_until='domcontentloaded',timeout=180000)
  page.wait_for_function('window.playerLiveQA132&&playerLiveQA132.status().frames>1',timeout=240000)
  if a.gi_ready:page.wait_for_function('window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid&&window.roomContact108()?.valid',timeout=600000)
  report['seed']=js('()=>window.roomGISeed104');print('READY',report['seed'],flush=True)
  corridor=js('()=>playerLiveQA132.locate()');report['corridor']=corridor
  b=place(corridor);frame('01-standing',True);walk=held('w',.40);page.keyboard.up('w');b2=place(corridor);page.keyboard.down('Shift');run=held('w',.40);page.keyboard.up('Shift');report['keyboard']={'walk':walk,'run':run,'walkDistance':distance(walk,b),'runDistance':distance(run,b2)};report['gates']['sprint']=run['sprint'] and distance(run,b2)>distance(walk,b)*1.3
  b=place(corridor);page.keyboard.down('Space');mid=until_sim(.20);report['jumpMid']=mid;frame('02-jump');jump=until_sim(.70);page.keyboard.up('Space');report['jump']=jump;report['gates']['jump']=jump['grounded'] and jump['launches']==1 and .25<jump['maxY']<.42
  b=place(corridor);page.keyboard.down('c');c=until_sim(.4);frame('03-crouch');page.keyboard.up('c');stand=until_sim(.4);report['crouch']={'held':c,'released':stand};report['gates']['crouch']=c['stance']=='crouch' and abs(c['camera'][1]-.93)<.03 and stand['stance']=='stand' and abs(stand['camera'][1]-1.55)<.03
  wall=js('()=>playerLiveQA132.wallPose()');report['wallPose']=wall
  if wall:
   b=place(wall);page.keyboard.down('Shift');q=held('w',.40);page.keyboard.up('Shift');report['wall']=q;report['gates']['wall']=abs(q['x'])<2.32 and abs(q['z']-b['z'])>.15
  else:report['wallSkipped']='No actual perimeter test cell; combined interaction QA must verify door and wall.'
  roof=js('()=>playerLiveQA132.roofPose()');report['roofPose']=roof
  if roof:
   place(roof);q=held('Space',.80);report['roof']=q;report['gates']['roof']=q['maxY']<=roof['top']-1.70+.002 and q['grounded']
  crouch=js('()=>playerLiveQA132.crouchPose()');report['blockedStandPose']=crouch
  if crouch:
   js('q=>playerLiveQA132.setCrouchTest(q)',crouch);q=until_sim(.6);report['blockedStand']=q;report['gates']['blockedStand']=q['stance']=='crouch' and q['height']<=crouch['top']+.002
  seat=js('()=>playerLiveQA132.seatCheck()');report['seat']=seat;frame('04-seated');page.keyboard.down('w');page.keyboard.down('Space');q=until_sim(.4);page.keyboard.up('w');page.keyboard.up('Space');exit=js('q=>playerLiveQA132.leave(q)',seat['exit']);report['seatHeld']=q;report['seatExit']=exit;report['gates']['seatApi']=seat['enter'] and not seat['blockedExit'] and q['stance']=='seated' and distance(q,seat['status'])<1e-6 and exit['ok'] and not exit['status']['seat']
  # Actual CDP simultaneous touch contact: left joystick + right look + sprint.
  b=place(corridor);cdp=context.new_cdp_session(page)
  joy=page.locator('#pad').bounding_box();button=page.locator('#playerControls132 button').nth(0).bounding_box();assert joy and button
  jx,jy=joy['x']+joy['width']/2,joy['y']+joy['height']/2;bx,by=button['x']+button['width']/2,button['y']+button['height']/2
  def pt(x,y,i):return {'x':x,'y':y,'id':i,'radiusX':3,'radiusY':3,'force':1}
  def touch(kind,points):cdp.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':points})
  touch('touchStart',[pt(jx,jy,1),pt(720,240,2),pt(bx,by,3)]);touch('touchMove',[pt(jx,jy-joy['height']*.28,1),pt(731,242,2),pt(bx,by,3)]);q=until_sim(.30);report['multiHeld']=q;report['gates']['multitouch']=q['joyId'] is not None and q['look'] is not None and bool(q['pointers']) and q['sprint']
  # CDP cancel ends all native touches; the scoped per-button handler also
  # unit-checks one synthetic pointercancel while independent real contacts live.
  if q['pointers']:
   pointer=q['pointers'][0][0];js('id=>document.querySelector("#playerControls132 button").dispatchEvent(new PointerEvent("pointercancel",{pointerId:id,bubbles:true}))',pointer);scoped=status();report['scopedCancel']=scoped;report['gates']['scopeCancel']=not scoped['pointers'] and scoped['joyId'] is not None and scoped['look'] is not None
  touch('touchCancel',[]);q=until_sim(.15);report['cancelled']=q;report['gates']['cancelAll']=q['joyId'] is None and q['look'] is None and not q['pointers'] and not q['queued']
  # Menu clears real held keys; then resize/blur clear movement again.
  place(corridor);page.keyboard.down('Shift');page.keyboard.down('w');until_sim(.1);page.locator('#menuButton336').click();page.wait_for_function('playerLiveQA132.status().menu');q=status();report['menuReset']=q;report['gates']['menuReset']=not q['keys'] and not q['playerKeys'] and not q['pointers'] and not q['queued'] and q['speed']==0;page.keyboard.up('Shift');page.keyboard.up('w')
  page.locator('#close336').click();page.wait_for_function('!playerLiveQA132.status().menu');place(corridor);page.keyboard.down('w');until_sim(.1);page.set_viewport_size({'width':540,'height':960});page.wait_for_timeout(300);q=status();report['resizeReset']=q;frame('05-portrait',True);report['gates']['resizeReset']=not q['keys'] and not q['playerKeys'] and not q['pointers'];page.keyboard.up('w')
  # Source signature is actual geometry state; movement alone must leave it unchanged.
  report['gates']['giUntouched']=b['source']==jump['source'] and b['gi']['runs']==jump['gi']['runs'] if a.gi_ready else b['source']==jump['source']
  report['ok']=not report['errors'] and all(report['gates'].values());write();print(json.dumps({'ok':report['ok'],'gates':report['gates'],'errors':report['errors']},ensure_ascii=False))
 except Exception as e:report['failure']=str(e);traceback.print_exc()
 finally:write();browser.close()
if not report.get('ok'):raise SystemExit(1)
