"""Avoid wasted GI after scene edits, improve worker scheduling while keeping
identical transport samples/quality, and report foreground/background time."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='6419ab6b2591a6c869c938a6e52a2e5fd667c76700d48f494c09a09d89adaba4'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:34','version:"9.1-dev",stage:35')
rep('grouped-geometry91-stage34-visual-reference|','grouped-geometry91-stage35-visual-responsive-gi|')
# Guard EVERY slow worker operation and cooperative CPU yield against the
# exact snapshot. Existing code waited until the end of a full stale bake.
rep('''let last=performance.now();function yield323(){if(document.hidden)''','''let last=performance.now(),lastStale113=-Infinity;
function checkStale113(force=false){const now=performance.now();if(!force&&now-lastStale113<150)return;lastStale113=now;const geo=state348();if((daySnapshot870&&daylightState832(geo)!==daySnapshot870)||(artificialSnapshot870&&giState611(geo)!==artificialSnapshot870)){const e=new Error('GI snapshot changed');e.roomGIStale113=true;throw e;}}
function watchStale113(p){let timer;const cancel=new Promise((_,reject)=>{timer=setInterval(()=>{try{checkStale113(true);}catch(e){reject(e);}},250);});return Promise.race([p,cancel]).finally(()=>clearInterval(timer));}
function yield323(){checkStale113();if(document.hidden)''')
rep("const tree=await new Promise((resolve,reject)=>{timer=setTimeout(()=>reject(Error('BVH worker timeout')),60000);", "const tree=await watchStale113(new Promise((resolve,reject)=>{timer=setTimeout(()=>reject(Error('BVH worker timeout')),60000);")
rep('worker.postMessage(bounds.buffer,[bounds.buffer]);});','worker.postMessage(bounds.buffer,[bounds.buffer]);}));')
rep("}catch(e){console.warn('BVH worker fallback',e);", "}catch(e){if(e.roomGIStale113)throw e;console.warn('BVH worker fallback',e);")
rep('await Promise.all(Array.from({length:count},(_,j)=>new Promise((resolve,reject)=>{','await watchStale113(Promise.all(Array.from({length:count},(_,j)=>new Promise((resolve,reject)=>{')
rep(' })));\n for(const r of results){',' }))));\n checkStale113(true);for(const r of results){')
rep('}catch(e){window.roomGIWorker850={active:false,error:String(e)};','}catch(e){if(e.roomGIStale113)throw e;window.roomGIWorker850={active:false,error:String(e)};')
# Other workers must not fall through to a full expensive CPU fallback
# on an intentional cancellation. All outer finally blocks terminate workers.
for prefix in ["const result=await new Promise((resolve,reject)=>{const heartbeat=()=>{clearTimeout(timer);timer=setTimeout(()=>reject(Error('Artificial GI stalled'))", "const result=await new Promise((resolve,reject)=>{const heartbeat=()=>{clearTimeout(timer);timer=setTimeout(()=>reject(new Error('visibility stalled'))"]:
 start=s.index(prefix);end=s.index('\n',start);line=s[start:end];assert line.endswith('});'),line[-70:];s=s[:start]+line.replace('await new Promise','await watchStale113(new Promise',1)[:-3]+'}));'+s[end:]
rep("}catch(e){console.warn('Artificial GI worker fallback',e);","}catch(e){if(e.roomGIStale113)throw e;console.warn('Artificial GI worker fallback',e);")
rep("}catch(e){console.warn('Visibility worker fallback',e);","}catch(e){if(e.roomGIStale113)throw e;console.warn('Visibility worker fallback',e);")
# Actual number of path samples and GI quality stay identical. When measured
# frame delay is mainly GPU-side (low CPU render submission share), don't
# starve the CPU GI by forcing a big multicore phone to one worker forever.
rep('''let activeCount889=Math.max(1,Math.min(count,frameAvg840>45?1:frameAvg840>30?2:count)),lastAdjust890=performance.now();
 const adjust890=()=>{const now=performance.now();if(now-lastAdjust890<1500)return;lastAdjust890=now;if(frameAvg840>45)activeCount889=1;else if(frameAvg840>34)activeCount889=Math.min(activeCount889,2);else if(frameAvg840<27)activeCount889=Math.min(count,activeCount889+1);};''','''function workerTarget113(){const frame=frameAvg840,passes=window.roomRenderPasses894?.passes;let cpu=0,measured=false;for(const p of Object.values(passes||{})){if(Number.isFinite(p.cpuMs)){measured=true;cpu+=p.cpuMs;}}const likelyGpuBound=measured&&cpu<frame*.35&&cores881>=6&&memory881>=4;return Math.max(1,Math.min(count,frame>45?(likelyGpuBound?2:1):frame>34?2:count));}
 let activeCount889=workerTarget113(),lastAdjust890=performance.now();
 const adjust890=()=>{const now=performance.now();if(now-lastAdjust890<1500)return;lastAdjust890=now;const target=workerTarget113();activeCount889=target<activeCount889?target:Math.min(target,activeCount889+1);window.roomGIWorkPlan113={workers:activeCount889,available:count,cores:cores881,grid:[gx317,gy317,gz317],samples:gfx610.giSamples,bounces:gfx610.giBounces,frameMs:frameAvg840};};''')
# Distinguish foreground time from background wall time on Android. Worker may
# be throttled while hidden; do not misrepresent foreground as pure CPU time.
rep('let busy348=false, signature348=', '''let giHiddenSince113=null,giHiddenMs113=0;
window.roomGIElapsed113=()=>{const wall=window.roomBakeStarted881==null?0:Math.max(0,performance.now()-window.roomBakeStarted881);const hidden=giHiddenMs113+(giHiddenSince113==null?0:Math.max(0,performance.now()-giHiddenSince113));return {wallMs:wall,hiddenMs:Math.min(wall,hidden),foregroundMs:Math.max(0,wall-hidden)};};
document.addEventListener('visibilitychange',()=>{if(!busy348)return;const now=performance.now();if(document.hidden){if(giHiddenSince113===null)giHiddenSince113=now;}else if(giHiddenSince113!==null){giHiddenMs113+=now-giHiddenSince113;giHiddenSince113=null;}});
let busy348=false, signature348=''')
rep('window.roomBakeStarted881=started809;window.roomBakeFull881=full;', 'window.roomBakeStarted881=started809;giHiddenMs113=0;giHiddenSince113=document.hidden?started809:null;window.roomBakeFull881=full;')
rep('p.elapsedMs=Math.round(performance.now()-started809);p.stale=', 'p.elapsedMs=Math.round(performance.now()-started809);const elapsed113=window.roomGIElapsed113();p.foregroundMs=Math.round(elapsed113.foregroundMs);p.hiddenMs=Math.round(elapsed113.hiddenMs);p.stale=')
rep('''}catch(e){restoreGI36(backup36);if(window.roomLightingProgress800){window.roomLightingProgress800.stage='error';window.roomLightingProgress800.error=String(e);}retryAfter860=performance.now()+Math.min(60000,2000*2**Math.min(5,failures860++));console.warn('GI refresh',e);}''','''}catch(e){restoreGI36(backup36);if(e.roomGIStale113){window.roomGICancel113={count:(window.roomGICancel113?.count||0)+1,elapsedMs:Math.round(performance.now()-started809),stage:window.roomLightingProgress800?.stage||'unknown'};window.roomLightingProgress800.stage='stale';window.roomLightingProgress800.stale=true;retryAfter860=0;failures860=0;}else{if(window.roomLightingProgress800){window.roomLightingProgress800.stage='error';window.roomLightingProgress800.error=String(e);}retryAfter860=performance.now()+Math.min(60000,2000*2**Math.min(5,failures860++));console.warn('GI refresh',e);}}''')
rep('}finally{window.roomGIBackupBytes38=0;busy348=false;', '}finally{if(giHiddenSince113!==null){giHiddenMs113+=performance.now()-giHiddenSince113;giHiddenSince113=null;}window.roomGIBackupBytes38=0;busy348=false;')
# The existing standalone progress label deliberately exposes wall time; if
# a user switches away, also show the portion spent in background.
rep("const elapsed=p.elapsedMs??(window.roomBakeStarted881!=null?performance.now()-window.roomBakeStarted881:0);", "const elapsed=p.elapsedMs??(window.roomBakeStarted881!=null?performance.now()-window.roomBakeStarted881:0),hidden113=p.hiddenMs??window.roomGIElapsed113?.().hiddenMs??0;")
# Append a label without shortening reported wall-clock elapsed time.
needle="(elapsed/1000).toFixed(1)+' с'";assert s.count(needle)==1,s.count(needle);rep(needle,needle+"+(hidden113>1500?' · в фоне '+(hidden113/1000).toFixed(0)+' с':'')")
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
