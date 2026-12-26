"""Stage24: exact change-driven continuous shadow maps; pre-baked exact GI seed hook."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='3488b48cbeb571b530339ff35e7055466029892470018b85e6cc71a7724dc121'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:23','version:"9.1-dev",stage:24')
# "Every frame" is intended for moving shadows, not an identical map. When
# enabled, test actual geometry every rendered frame and refresh any moving
# fan each frame. Every static source map remains pixel-equivalent.
rep('if(t-shadowTick260>=50){shadowTick260=t;const sig352=state348();','if(gfx610.continuousShadows||t-shadowTick260>=50){shadowTick260=t;const sig352=state348();')
rep('const fanShadowInterval89=busy348?750:250;','const fanShadowInterval89=gfx610.continuousShadows?0:busy348?750:250;')
rep('if(gfx610.continuousShadows||(fanShadowActive89&&(fanStopped89||(fanMoving89&&t-(loop.lastFanShadow||0)>=fanShadowInterval89)))){','if(fanShadowActive89&&(fanStopped89||(fanMoving89&&t-(loop.lastFanShadow||0)>=fanShadowInterval89))){')
rep("gfxControl610('continuousShadows','Обновлять тени каждый кадр')","gfxControl610('continuousShadows','Тени движущихся объектов каждый кадр')")
# The previous local-reflection parallax shader ignored instance transforms,
# so repeated objects could sample different env positions after batching.
# Match the exact world coordinate calculation used by Three and spatial GI.
rep(r'probeWorld355=(modelMatrix*vec4(transformed,1.0)).xyz;',r'vec4 probePosition104=vec4(transformed,1.0);\n#ifdef USE_BATCHING\nprobePosition104=batchingMatrix*probePosition104;\n#endif\n#ifdef USE_INSTANCING\nprobePosition104=instanceMatrix*probePosition104;\n#endif\nprobeWorld355=(modelMatrix*probePosition104).xyz;')
# A changed solar time slot does not change independent lamp and pane maps.
# Existing source-specific signatures and pending flags still handle all
# light position/projection changes, including during automatic time.
rep('if(slot!==shadowSlot361){shadowSlot361=slot;r.shadowMap.needsUpdate=true;}','if(slot!==shadowSlot361){shadowSlot361=slot;if(day.castShadow)day.shadow.needsUpdate=true;if(moonLight371.castShadow)moonLight371.shadow.needsUpdate=true;}')
# Precomputed cache is optional, strictly exact and only read from the APK's
# existing offline origin. It contains the same validated transport payload
# the engine already caches in IndexedDB. Different geometry/quality misses
# use the normal physical bake; no new approximation or geometry omitted.
rep('async function restoreCompleteGI91(signature,daySnapshot,artificialSnapshot,appliedKey){','''let shippedGI104=null,shippedGIRead104=false;
async function readShippedGI104(signature){
 if(!shippedGIRead104){
  shippedGIRead104=true;
  try{
   if(location.origin==='https://room.local'){
    const result=await fetch('./gi-seed91.json',{cache:'no-store'});
    if(result.ok)shippedGI104=await result.json();
   }
   // QA's explicit local test hook never affects a packaged scene.
   else if(globalThis.roomGITestSeed104)shippedGI104=globalThis.roomGITestSeed104;
  }catch(e){window.roomGISeed104={hit:false,reason:String(e)};}
 }
 const good=giValid885(completeGIKey91,shippedGI104,signature);
 window.roomGISeed104={hit:!!good,fingerprint:giChecksum885({signature}),reason:good?'exact validated shipped transport':'no matching shipped state'};
 return good?shippedGI104:null;
}
async function restoreCompleteGI91(signature,daySnapshot,artificialSnapshot,appliedKey){''')
rep('entry=await giRead883(completeGIKey91,signature);','entry=await giRead883(completeGIKey91,signature);if(!entry)entry=await readShippedGI104(signature);')
# Avoid falsely reporting a 0s bake; cache restoration records actual elapsed.
rep("total:atlas313.length/4,cacheHit:true,transportFast:true};","total:atlas313.length/4,cacheHit:true,transportFast:true,elapsedMs:Math.round(now-started)};")
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
