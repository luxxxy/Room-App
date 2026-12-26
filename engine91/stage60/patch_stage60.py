#!/usr/bin/env python3
"""Capture local PMREM only after discrete artificial source interpolation settles.
Weather, solar and continuous daytime motion are deliberately not gated.
No sampler, atlas, render-pass or transport changes. Preserve immediate stale
probe invalidation and physically weighted fallback during source transitions.
"""
from pathlib import Path
import hashlib,sys
args=sys.argv[1:];rebase='--rebase' in args;args=[x for x in args if x!='--rebase']
if len(args)!=2: raise SystemExit('usage: patch_pmrem_lamp132.py IN OUT [--rebase]')
src=Path(args[0]).read_bytes()
assert hashlib.sha256(src).hexdigest()=='66e1a4dfd93e1a8c844e21084df781a4dd85e8c9f69a0c8c679fb63b84b79958','expected exact stage59'
s=src.decode()
def repl(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
repl("const lightKey89=[skyIndex,on,tvOn292,gfx610.lampEnergy,gfx610.tvEnergy,gfx610.clockEnergy].join('|');", "const lightKey89=[skyIndex,on,tvOn292,tvLevel712,clockLevel342,gfx610.lampEnergy,gfx610.tvEnergy,gfx610.clockEnergy].join('|');")
repl("pending356=null;key350='';last350=-Infinity;}if((busy348&&(frameAvg840>34||t-last350<Math.max(8000,gfx610.probeRefresh*1000)))", "pending356=null;key350='';last350=-Infinity;}/* P132: never permanently cache transitional artificial source radiance. Old probe invalidated above; physically weighted fallback remains live. Solar/weather continue naturally. */const tvTarget132=tvOn292?tvLevel712:0,clockTarget132=(.004+.28*T.MathUtils.clamp(loop.clockEnergy324??0,0,1))*clockLevel342*T.MathUtils.clamp(gfx610.clockEnergy/100,0,3);if(lampLevel278!==(on?1:0)||spatial281.tv.value!==tvTarget132||Math.abs(clockTarget132-clockLight324.intensity)>.00001)return;if((busy348&&(frameAvg840>34||t-last350<Math.max(8000,gfx610.probeRefresh*1000)))")
repl("spatial281.tv.value+=((tvOn292?tvLevel712:0)-spatial281.tv.value)*(initial?1:1-Math.exp(-dt*5));", "const tvTarget132=tvOn292?tvLevel712:0;spatial281.tv.value+=(tvTarget132-spatial281.tv.value)*(initial?1:1-Math.exp(-dt*5));if(Math.abs(spatial281.tv.value-tvTarget132)<.00001)spatial281.tv.value=tvTarget132;")
repl('version:"9.1-dev",stage:59','version:"9.1-dev",stage:60')
repl('grouped-geometry91-stage59-occupancy129-proxy128|','grouped-geometry91-stage60-settled-pmrem132|')
Path(args[1]).write_text(s)
print(hashlib.sha256(s.encode()).hexdigest())
