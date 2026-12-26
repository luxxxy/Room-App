"""Preserve accurate reflection content, avoid redundant renders in unchanged scenes.
No graphics quality/lighting reductions. Manual mirror rate zero still means every rendered frame.
"""
import hashlib,sys
from pathlib import Path
src,out=map(Path,sys.argv[1:3])
raw=src.read_bytes()
if '--rebase' not in sys.argv[3:]: assert hashlib.sha256(raw).hexdigest()=='bd59eee25d25bda732e5733643734d7337ccaa59a9b38748c5e22541ae98d7be'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('function reflectionSceneKey93(){return [state348(),skyIndex,Number(on),Number(tvOn292),Number(daylightReady832.value>.5),Number(lampReady374.value>.5),Number(tvReady840.value>.5)].join(\'|\');}', '''function reflectionAnimated124(){return running||Math.abs(fanSpeed)>.05||tvOn292||wet364>.025||weather363==='rain'||weather363==='storm'||Math.abs(flash364)>.005;}
function reflectionSceneKey93(){
 const q=(v,n=50)=>Math.round(v*n);
 // A cached planar image is valid only for the same camera and render state.
 // Include actual light position, intensity and environment, not just switch flags.
 return [state348(),skyIndex,Number(on),Number(tvOn292),q(day.position.x,100),q(day.position.y,100),q(day.position.z,100),q(day.intensity),q(day.color.r),q(day.color.g),q(day.color.b),q(moonLight371.position.x,100),q(moonLight371.position.y,100),q(moonLight371.position.z,100),q(moonLight371.intensity),q(lampLevel278),q(spatial281.tv.value),q(clockLight324.intensity),lastClock,q(skyPower),q(fog364),q(wet364),q(flash364),scene.environment?.id??0,q(probeBlend356.value),q(envLevel278),Number(daylightReady832.value>.5),Number(lampReady374.value>.5),Number(tvReady840.value>.5),window.roomBakeRuns870||0].join('|');
}''')
rep('const animated93=running||Math.abs(fanSpeed)>.05||tvOn292;','const animated93=reflectionAnimated124();')
rep('const due89=(changed89||timeDue93)&&frame-(g.frame??-Infinity)>=gap93;','''const idleReusable124=rate89>0&&!moved89&&!changed89&&!animated93;
 const due89=!idleReusable124&&timeDue93&&frame-(g.frame??-Infinity)>=gap93;
 if(idleReusable124)window.roomReflectionSchedule93.staticCacheHits=(window.roomReflectionSchedule93.staticCacheHits||0)+1;''')
rep(' const changed=sceneKey!==state.scene;\n const base=1000/Math.max(1,rate);',''' const changed=sceneKey!==state.scene;
 if(!moved&&!changed&&!reflectionAnimated124()){
  window.roomReflectionSchedule93.staticCacheHits=(window.roomReflectionSchedule93.staticCacheHits||0)+1;
  return false;
 }
 const base=1000/Math.max(1,rate);''')
rep("if(!changed93&&!auxiliaryReflectionDue91(kind93,rate93,now,state91,cam.matrixWorld.elements,cam.projectionMatrix.elements,key,reflectionRevision91))","if(!auxiliaryReflectionDue91(kind93,rate93,now,state91,cam.matrixWorld.elements,cam.projectionMatrix.elements,key,reflectionRevision91))")
rep('version:"9.1-dev",stage:51','version:"9.1-dev",stage:52')
rep('grouped-geometry91-stage51-sofa-side|','grouped-geometry91-stage52-reflection-reuse|')
out.write_text(s)
print('reflection cache candidate',hashlib.sha256(out.read_bytes()).hexdigest())
