"""Room 9.1 stage 02: stable single ownership of shadow invalidation and render deadlines."""
import sys,hashlib
from pathlib import Path
src=Path(sys.argv[1]);out=Path(sys.argv[2])
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='d13d6f45639bee0f62f351145558612ec7f59ea7d4947071104ef566a8935c90'
s=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b,1)
rep(' const dayShadow293=gfx610.sunShadows&&day.intensity>0.00001, lampShadow293=gfx610.lampShadows&&lampLevel278>0.00001;\n if(day.castShadow!==dayShadow293||light.castShadow!==lampShadow293){day.castShadow=dayShadow293;light.castShadow=lampShadow293;r.shadowMap.needsUpdate=true;}',
''' // 9.1: final lighting controller has sole ownership of shadow source state.
 // Do not toggle against its final intensity thresholds here.''')
rep('if(slot!==weatherSlot363){weatherSlot363=slot;r.shadowMap.needsUpdate=true;}','if(slot!==weatherSlot363){weatherSlot363=slot;} /* Intensity modulation alone does not invalidate depth maps. */')
rep('w.userData.shadowProjection90={angle:w.angle,distance:w.distance};w.shadow.needsUpdate=true;r.shadowMap.needsUpdate=true;',
    'w.userData.shadowProjection90={angle:w.angle,distance:w.distance};w.shadow.needsUpdate=true;')
rep('else w.userData.shadowAim89=aim89.clone();w.shadow.needsUpdate=true;r.shadowMap.needsUpdate=true;',
    'else w.userData.shadowAim89=aim89.clone();w.shadow.needsUpdate=true;')
rep('if(w.castShadow!==enabled){w.castShadow=enabled;w.shadow.needsUpdate=enabled;r.shadowMap.needsUpdate=true;}',
    'setShadowSource91(w,enabled);')
rep('if(day.castShadow!==sunShadow816){day.castShadow=sunShadow816;day.shadow.needsUpdate=sunShadow816;r.shadowMap.needsUpdate=true;}',
    'setShadowSource91(day,sunShadow816);')
rep('if(light.castShadow!==lampShadow816){light.castShadow=lampShadow816;light.shadow.needsUpdate=lampShadow816;r.shadowMap.needsUpdate=true;}',
    'setShadowSource91(light,lampShadow816);')
rep('const lightingBase303=lighting278;',
'''// 9.1: mark only the changed source; the final render loop schedules its pending map.
function setShadowSource91(source,wanted){
 if(source.castShadow===wanted)return false;
 source.castShadow=wanted;source.shadow.needsUpdate=wanted;
 return true;
}
const lightingBase303=lighting278;''')
rep('if(r.shadowMap.needsUpdate)for(const o of loop.shadowCache812)if(o.castShadow)o.shadow.needsUpdate=true;',
'''// Full invalidation remains for moving geometry, quality and explicit legacy callers.
// Local light changes are not promoted to full-scene invalidation.
const fullShadow91=!!r.shadowMap.needsUpdate;
if(fullShadow91)for(const o of loop.shadowCache812)if(o.castShadow)o.shadow.needsUpdate=true;''')
rep('for(const l of loop.shadowCache812)if(l.castShadow&&(!l.shadow.map||l.shadow.needsUpdate)){l.shadow.needsUpdate=true;r.shadowMap.needsUpdate=true;}reflections350(t);render368();',
'''let activeShadow91=0,dirtyShadow91=0;
for(const l of loop.shadowCache812)if(l.castShadow){activeShadow91++;if(!l.shadow.map||l.shadow.needsUpdate){dirtyShadow91++;l.shadow.needsUpdate=true;r.shadowMap.needsUpdate=true;}}
window.roomShadowDispatch91={active:activeShadow91,dirty:dirtyShadow91,full:fullShadow91};
reflections350(t);render368();''')
# Preserve actual frame delta and use accumulated deadlines; no simulated extra frames.
rep('function loop(t){if(document.hidden||context714.isContextLost()){prev=t;',
'''function acceptRender91(t,cap,state){
 if(!(cap>0)||!Number.isFinite(t)){state.cap=0;state.next=NaN;return true;}
 const interval=1000/cap;
 if(state.cap!==cap||!Number.isFinite(state.next)){state.cap=cap;state.next=t+interval;return true;}
 if(t+0.5<state.next)return false;
 state.next+=interval*(1+Math.floor(Math.max(0,t-state.next)/interval));
 return true;
}
function loop(t){if(document.hidden||context714.isContextLost()){prev=t;loop.gate91=null;''')
rep('const interval=1000/(gfx610.fpsLimit||1000);if(gfx610.fpsLimit&&t-prev<interval-1){requestAnimationFrame(loop);return;}',
    'if(!acceptRender91(t,gfx610.fpsLimit,loop.gate91??=( {cap:0,next:NaN} ))){requestAnimationFrame(loop);return;}')
rep('version:"9.1-dev",stage:1','version:"9.1-dev",stage:2')
out.write_text(s)
print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
