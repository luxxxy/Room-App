from pathlib import Path
import sys,hashlib
if len(sys.argv)!=3:raise SystemExit('INPUT OUTPUT')
p,q=map(Path,sys.argv[1:3]);s=p.read_text();expected="0ac0ca3a76f93ff86ce2816316f06fc032b9da33e0e0a07ef98ef1c118d00949";assert hashlib.sha256(s.encode()).hexdigest()==expected
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
rep('float d=.65*texture2D(contactTex108,uv+vec2(.5,0.0)).a;\n return mix(.65,d,contactConfidence114(p));','// Clearance is the last measured geometric distance, not optical\n // visibility. Do not invent extra distance while a door is moving.\n // Local BVH refresh will replace it with a newly measured hit/miss.\n return .65*texture2D(contactTex108,uv+vec2(.5,0.0)).a;')
rep('return mix(1.0,texture2D(contactTex108,uv+vec2(.75,0.0)).a,contactConfidence114(p));','return texture2D(contactTex108,uv+vec2(.75,0.0)).a;')
rep('cavityRisk124*=1.0-smoothstep(.45,.75,cavityReturn124);','// One confidence crossfade on contribution, never on geometric\n// distance or measured first-hit return. Retain the previous cavity\n// while the local exact triangle field is being refreshed.\ncavityRisk124*=(1.0-smoothstep(.45,.75,cavityReturn124))*contactConfidence114(roomPos281);')
rep('version:"9.1-dev",stage:53','version:"9.1-dev",stage:54')
rep('grouped-geometry91-stage53-boundary-light124|','grouped-geometry91-stage54-retained-boundary125|')
rep("boundaryReceiver124';m.needsUpdate=true;return true;}","boundaryReceiver124-retained125';m.needsUpdate=true;return true;}")
q.write_text(s);print('Input',expected,'output',hashlib.sha256(s.encode()).hexdigest())
