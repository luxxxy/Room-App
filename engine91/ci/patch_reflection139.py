"""Guarded post-stage78 reflection freshness: no PMREM or shader change."""
from pathlib import Path
import hashlib,sys
BASE='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220'
a,b=map(Path,sys.argv[1:]);raw=a.read_bytes();assert hashlib.sha256(raw).hexdigest()==BASE
s=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b)
helper="""// R139: invalidate stale radiance before the PMREM cadence gate. The same
// prefiltered roughness convolution is kept; no hidden resolution reduction.
// Continuous object animation keeps the existing bounded capture cadence;
// once real geometry settles, reject the obsolete pair promptly.
const reflectionAudit139={sourceInvalidations:0,geometryInvalidations:0,autoInvalidations:0,captureWaits:0};
function invalidateReflection139(resetDeadline){
 scene.environment=fallback350;lighting278.localProbe354=false;probeActive355.value=0;probeBlend356.value=0;probeSecond356.value=fallback350;pending356=null;key350='';
 if(resetDeadline)last350=-Infinity;
 // Source switch happens after lighting278 in the render loop. Apply actual
 // fallback intensity now, not one overbright frame until the next tick.
 const env=environmentFallback89();
 for(const [m,base] of roomMaterials278)m.envMapIntensity=materialEnv611(m,base)*env;
 envLevel278=env;ceiling284();
}
function reflectionSkyKey139(){
 // Manual time/astronomical controls are exact; automatic solar time uses
 // the old bounded half-hour capture key instead of constant invalidation.
 return [auto361?'auto':Math.round(hour361*60),season362,latitude362,heading362,cloud362,moon362].join(',');
}
window.roomReflectionFreshness139=()=>({...reflectionAudit139,active:probeActive355.value,blend:probeBlend356.value,pending:!!pending356,capturedHour:reflections350.hour139??null,capturedSky:reflections350.sky139??null,sky:reflectionSkyKey139(),sourceKey:reflections350.lightKey89??null,readySky:Math.abs(skyPower-(animateRoom.skyTarget139??skyPower))});
"""
rep('function reflections350(t){',helper+'\nfunction reflections350(t){')
old="""const lightKey89=[skyIndex,on,tvOn292,tvLevel712,clockLevel342,gfx610.lampEnergy,gfx610.tvEnergy,gfx610.clockEnergy].join('|');if(reflections350.lightKey89!==lightKey89){reflections350.lightKey89=lightKey89;scene.environment=fallback350;lighting278.localProbe354=false;probeActive355.value=0;probeBlend356.value=0;probeSecond356.value=fallback350;pending356=null;key350='';last350=-Infinity;}"""
new="""const skyKey139=reflectionSkyKey139();
const lightKey89=[skyIndex,on,tvOn292,tvLevel712,clockLevel342,gfx610.lampEnergy,gfx610.tvEnergy,gfx610.clockEnergy,Math.round((loop.clockEnergy324??0)*128),skyKey139].join('|');
if(reflections350.lightKey89!==lightKey89){
 const skyChanged=reflections350.skyKey139!==skyKey139;reflections350.lightKey89=lightKey89;reflections350.skyKey139=skyKey139;
 if(skyChanged)reflections350.skyChanged139=t;
 invalidateReflection139(true);reflectionAudit139.sourceInvalidations++;
}
const geometry139=tick348.geometry||loop.shadowState352||null;
if(geometry139&&reflections350.geometry139&&geometry139!==reflections350.geometry139&&t-(tick348.geometryChanged||0)>=500){
 // No extra serialization in the frame loop: this is the already-polled
 // real geometry signature. A moving fan is not a permanent cache miss.
 reflections350.geometry139=geometry139;invalidateReflection139(true);reflectionAudit139.geometryInvalidations++;
}
if(auto361&&key350&&Number.isFinite(reflections350.hour139)&&Math.abs(((hour361-reflections350.hour139+36)%24)-12)>.75){
 invalidateReflection139(false);reflectionAudit139.autoInvalidations++;
}
// Do not publish a sun/time probe while the sky is transitioning to a
// new source. Fluctuating weather keeps its normal capture cadence.
const target139=animateRoom.skyTarget139;
if(t-(reflections350.skyChanged139??-Infinity)<500||
 (Number.isFinite(target139)&&Math.abs(skyPower-target139)>Math.max(.018,Math.abs(target139)*.035))){
 reflectionAudit139.captureWaits++;return;
}
"""
rep(old,new)
rep('key350=key;}catch(e){scene.environment=fallback350;', 'key350=key;reflections350.hour139=hour361;reflections350.sky139=skyKey139;reflections350.geometry139=geometry139;}catch(e){scene.environment=fallback350;')
rep('const power361=cycle361(dt);skyPower+=(power361-skyPower)*k;', 'const power361=cycle361(dt);animateRoom.skyTarget139=power361;skyPower+=(power361-skyPower)*k;')
assert not b.exists();b.write_text(s);print(hashlib.sha256(b.read_bytes()).hexdigest())
