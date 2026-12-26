#!/usr/bin/env python3
"""Stage74 exact source to isolated telemetry-only candidate. No scene/scheduler changes."""
import argparse,hashlib,pathlib
p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('output');p.add_argument('--rebase',action='store_true');a=p.parse_args()
raw=pathlib.Path(a.source).read_bytes();sha=hashlib.sha256(raw).hexdigest()
expected='3088ea3a5024995482a443291a63a9bfc11d703f47833a684f316bc8453d2e1a'
if not a.rebase and sha!=expected:raise SystemExit('unexpected source '+sha)
s=raw.decode()
def one(old,new):
 global s
 assert s.count(old)==1,('anchor',old[:120],s.count(old))
 s=s.replace(old,new)
# Explicit scopes use the existing render pass entry points. No quality flags,
# shadow invalidations, cache or pass order touched.
one('function measurePass894(name,fn){const t=performance.now(),c=r.info.render.calls,tr=r.info.render.triangles;try{return fn();}finally{','function measurePass894(name,fn){const t=performance.now(),c=r.info.render.calls,tr=r.info.render.triangles,profileScope135=runtimeProfile135.enter(name);try{return fn();}finally{runtimeProfile135.leave(profileScope135);')
one('camera350.update(r,scene);next=env350.fromCubemap(cube350.texture);','runtimeProfile135.scope("probeCapture",()=>camera350.update(r,scene));next=runtimeProfile135.scope("pmrem",()=>env350.fromCubemap(cube350.texture));')
one('function render368(){r.info.autoReset=false;r.info.reset();','function render368(){runtimeProfile135.beforeRender368();r.info.autoReset=false;r.info.reset();')
one('reflectionSchedule:{...window.roomReflectionSchedule93}};}\n}','reflectionSchedule:{...window.roomReflectionSchedule93}};runtimeProfile135.afterRender368();}\n}')
one('if(document.hidden||context714.isContextLost()){prev=t;loop.gate91=null;','if(document.hidden||context714.isContextLost()){runtimeProfile135.suspend();prev=t;loop.gate91=null;')
one('window.roomMeter247?.(t);const rawFrame33=t-prev;','runtimeProfile135.begin(t,t-prev);try{window.roomMeter247?.(t);const rawFrame33=t-prev;')
one('if(!busy348)measure331(t);if(gfx610.diagnostics','if(!busy348)measure331(t);runtimeProfile135.end();if(gfx610.diagnostics')
one('diagRoom.hidden=!gfx610.diagnostics;if(fps)fps.hidden=!!gfx610.diagnostics;nextFrame119()}async function start277()', 'diagRoom.hidden=!gfx610.diagnostics;if(fps)fps.hidden=!!gfx610.diagnostics;nextFrame119()}finally{runtimeProfile135.end();}}async function start277()')
# Keep previous diagnostic and scheduler-facing metrics intact; add truthful
# full-frame totals on existing FPS panel (includes pre-render probe/PMREM).
one('${r.info.render.calls} calls · ${r.info.render.triangles} triangles · depth','${runtimeProfile135.frame().totalCalls} calls · ${runtimeProfile135.frame().totalTriangles} triangles · pre ${runtimeProfile135.frame().preRenderCalls} · depth')
code=pathlib.Path(__file__).with_name('runtime_profile135.js').read_text()
assert 'const runtimeProfile135=' not in s
one('start277().catch(e=>{console.error(e);',code+'\nstart277().catch(e=>{console.error(e);')
pathlib.Path(a.output).write_text(s)
print('source',sha,'output',hashlib.sha256(s.encode()).hexdigest())
