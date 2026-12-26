"""Distance-sensitive near diffuse return; eliminate hard 35 cm full-occlusion plateau from the wide shelter fallback."""
import hashlib,sys
from pathlib import Path
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='a75a05c26f2ba9539e2bdd443f9c991ea039f931ff8d579cbbb518192e6518dd'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:37','version:"9.1-dev",stage:38')
rep('grouped-geometry91-stage37-local-contact-albedo|','grouped-geometry91-stage38-diffuse-return|')
rep('if(best<0)return null;if(!shade)return true;if(shade===2)return max;','''if(best<0)return null;if(!shade)return true;if(shade===2)return max;
  if(shade===3){const m=materials?.[refs?.[best*2]]?.mat;return {t:max,albedo:m?Math.max(0,Math.min(.92,m[0]*.2126+m[1]*.7152+m[2]*.0722)):0};}''')
rep('''const hit=ray(p,dirs[j],reach,2);rays++;
     if(typeof hit!=='number'||!(hit>0&&hit<reach))continue;
     const w=Math.max(0,Math.min(1,(hit-.35)/Math.max(.001,reach-.35))),wideLoss111=1-w*w*(3-2*w);''','''const sample=ray(p,dirs[j],reach,3);rays++;
     const hit=sample?.t;if(!Number.isFinite(hit)||!(hit>0&&hit<reach))continue;
     // This is a bounded *fallback* diffuse return, not direct shadowing:
     // a nearby opaque surface still reflects light towards the receiver.
     // Smooth distance weighting avoids a hard zero-escape plateau through
     // the first 35 cm, which produced black smudges on open ceiling areas.
     const w=Math.max(0,Math.min(1,hit/reach)),returned=Math.max(0,Math.min(.75,.80*sample.albedo)),wideLoss111=(1-w)*(1-w)*(1-returned);''')
rep('const packet={bounds:packed91.bounds,links:packed91.links,geom:packed91.geom};','const packet={bounds:packed91.bounds,links:packed91.links,geom:packed91.geom,refs:packed91.refs,materials:packed91.materials.map(m=>({mat:m.mat}))};')
rep('const bytes100=packet.bounds.byteLength+packet.links.byteLength+packet.geom.byteLength;','const bytes100=packet.bounds.byteLength+packet.links.byteLength+packet.geom.byteLength+packet.refs.byteLength;')
rep('[packet.bounds.buffer,packet.links.buffer,packet.geom.buffer]);transportPacket91=null;','[packet.bounds.buffer,packet.links.buffer,packet.geom.buffer,packet.refs.buffer]);transportPacket91=null;')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
