"""Room Engine 9.1 stage13: stagger redundant planar reflection work under frame pressure."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='3d8387901a66842c8c9d18f247c410374e1ec79d3b6fd5d15d24ec8a9f9a8078'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:12','version:"9.1-dev",stage:13')
# Avoid relying only on wall-clock intervals: at 15 FPS even a 50 ms interval
# triggers every frame. Preserve the user's explicit unlimited mode.
rep('let mirrorFrame534=0;const groups523=[];', '''let mirrorFrame534=0;const groups523=[];
// 9.1 stage13: shared state includes lighting changes and GI completion.
// Track actual rendered frames as well as time to avoid overlapping captures
// on a slow GPU. Never change reflection resolution or remove a reflector.
function reflectionSceneKey93(){return [state348(),skyIndex,Number(on),Number(tvOn292),Number(daylightReady832.value>.5),Number(lampReady374.value>.5),Number(tvReady840.value>.5)].join('|');}
function reflectionFrameGap93(kind,rate,frameMs,moved,changed,animated){
 if(rate===0||changed)return 1;
 if(kind==='cabinet')return moved?1:frameMs>40?(animated?4:8):frameMs>26?(animated?3:5):2;
 return frameMs>40?(kind==='ceiling'?8:5):frameMs>26?(kind==='ceiling'?5:3):1;
}
window.roomReflectionSchedule93={cabinetSkipped:0,auxSkipped:0};''')
rep('groups523.state89=state348()', 'groups523.state89=reflectionSceneKey93()',2)
rep('const due89=now89-(g.updated??-Infinity)>=((rate89>0&&!moved89&&!changed89)?Math.max(interval89,250):interval89);', '''const animated93=running||Math.abs(fanSpeed)>.05||tvOn292;
 const gap93=reflectionFrameGap93('cabinet',rate89,frameAvg840,moved89,changed89,animated93);
 const timeDue93=now89-(g.updated??-Infinity)>=((rate89>0&&!moved89&&!changed89)?Math.max(interval89,animated93?250:500):interval89);
 const due89=(changed89||timeDue93)&&frame-(g.frame??-Infinity)>=gap93;
 if(g.source&&!due89)window.roomReflectionSchedule93.cabinetSkipped++;''')
rep("if(!auxiliaryReflectionDue91(ref===mirror284?'ceiling':'tv',Number(gfx610.mirrorRate)||0,now,state91,cam.matrixWorld.elements,cam.projectionMatrix.elements,key,reflectionRevision91))return;", '''const kind93=ref===mirror284?'ceiling':'tv',rate93=Number(gfx610.mirrorRate)||0;
   const fresh93=!state91.camera||state91.revision!==reflectionRevision91;
   const changed93=state91.scene!==key;
   const gap93=reflectionFrameGap93(kind93,rate93,frameAvg840,true,changed93,false);
   // If a primary reflection already rendered on this expensive frame, defer
   // a minor reflection briefly. Bound the wait and refresh after invalidation.
   const primaryRendered93=(window.roomReflectionLOD91?.cabinet||0)>0;
   if(!fresh93&&rate93>0&&!changed93&&(mirrorFrame534-lastFrame45<gap93||(frameAvg840>40&&primaryRendered93&&now-state91.time<900))){window.roomReflectionSchedule93.auxSkipped++;return;}
   if(!changed93&&!auxiliaryReflectionDue91(kind93,rate93,now,state91,cam.matrixWorld.elements,cam.projectionMatrix.elements,key,reflectionRevision91)){window.roomReflectionSchedule93.auxSkipped++;return;}''')
# Expose actual effective resolution and depth, not merely quality preset.
rep('window.roomRenderPasses894={passes:JSON.parse(JSON.stringify(passStats894)),totalCalls:r.info.render.calls,totalTriangles:r.info.render.triangles};', '''window.roomRenderPasses894={passes:JSON.parse(JSON.stringify(passStats894)),totalCalls:r.info.render.calls,totalTriangles:r.info.render.triangles,ratio:r.getPixelRatio(),hdr:!!hdrTarget840,reflectionSchedule:{...window.roomReflectionSchedule93}};''')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
