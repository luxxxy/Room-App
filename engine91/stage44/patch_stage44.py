"""Bound the near-field clock patch BRDF energy and expose actual source health for device smoke."""
import hashlib,sys
from pathlib import Path
src=Path(sys.argv[1]);out=Path(sys.argv[2]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='100d093a41da3025903b7a9c7c02d1701af95229f601b1a2f28a77a0ed1143ff'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:43','version:"9.1-dev",stage:44')
rep('grouped-geometry91-stage43-motion-irradiance|','grouped-geometry91-stage44-source-health|')
# Bound near-field energy by a hemisphere solid-angle ceiling for the
# discretized local clock transport. Preserve chromatic ratios.
rep('  }\n }\n return values;\n}\nfunction installClockReturn91(){','''  }
  const i=j*3,peak=Math.max(values[i],values[i+1],values[i+2]),scale=peak>.65?.65/peak:1;
  for(let k=0;k<3;k++)values[i+k]*=scale;
 }
 return values;
}
function installClockReturn91(){''')
# For device QA, distinguish valid cache and supplementary source readiness.
rep('const solarFlux118={value:new T.Color(0)},solar118={last:-Infinity};','''const solarFlux118={value:new T.Color(0)},solar118={last:-Infinity};
window.roomDynamicSources44=()=>({solarSupported:typeof Worker!=='undefined'&&(navigator.deviceMemory||4)>2,solarWorker:!!solar118.worker,solarBytes:window.roomSolarWorker118?.bytes||0,solarError:window.roomSolar118?.error||'',solarField:!!solar118.dir,solarFlux:solarFlux118.value.toArray(),clock:window.roomClockReturn91?.()??null,ddgi:!!window.roomDDGI115,motion:!!window.roomMotion118});''')
out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
