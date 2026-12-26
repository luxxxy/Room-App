#!/usr/bin/env python3
"""TEST10 exact floor/rug receiver geometry extension, no new sampler.
Usage: patch_floor126.py INPUT OUTPUT [--rebase EXPECTED_SHA256]
"""
from pathlib import Path
import argparse,hashlib
a=argparse.ArgumentParser();a.add_argument("input",type=Path);a.add_argument("output",type=Path);a.add_argument("--rebase",metavar="EXPECTED_SHA256");args=a.parse_args()
s=args.input.read_text();sha=hashlib.sha256(s.encode()).hexdigest()
expected=args.rebase or "b31411fc5edc85ca318354a5a9dd835e8f1867ec0de1605893249bcee4cf9b7f"
assert sha==expected, f"Unexpected SHA {sha}; use --rebase exact reviewed candidate"
def rep(old,new,count=1):
 global s
 assert s.count(old)==count,(old[:90],s.count(old),count);s=s.replace(old,new)
rep("+'|surface124|'+","+'|surface126|'+")
rep("next[next.length-1]!==124","next[next.length-1]!==126")
# Only exact floor receiver rays request a shorter origin rejection epsilon.
# All original transport/direct oracle callers retain the default .003.
rep("return function ray320(p,d,max=1e9,shade=false){\n  if(!Number.isFinite(p[0])","return function ray320(p,d,max=1e9,shade=false,minHit=.003){\n  if(!Number.isFinite(p[0])")
rep("if(z>.003&&z<max){max=z;best=ti;bu=u;bv=v;if(!shade)return;}","if(z>minHit&&z<max){max=z;best=ti;bu=u;bv=v;if(!shade)return;}")
rep("// Rows store ceiling, east, west, south and north receiver planes.","// Rows store ceiling/east/west/south/north, then exposed wood and rug receiver planes.\n // Floor rays start 0.5 mm above each authored surface to avoid crossing\n // the tiny actual bed/sofa clearance before measuring obstruction.")
rep("{row:211,w:51,h:28,n:[0,0,1],point:(u,v)=>[-2.44+4.88*u,.008+2.634*v,-2.792]}","""{row:211,w:51,h:28,n:[0,0,1],point:(u,v)=>[-2.44+4.88*u,.008+2.634*v,-2.792]},
  {row:239,w:51,h:61,n:[0,1,0],floor126:true,bias:.0005,minHit:.0002,point:(u,v)=>[-2.44+4.88*u,.0005,-2.79+5.58*v]},
  {row:300,w:51,h:61,n:[0,1,0],floor126:true,bias:.0005,minHit:.0002,point:(u,v)=>[-2.325+4.65*u,.0190,-2.60+5.20*v]}""")
rep("const sample=ray(p,dir,reach,3);boundaryRays123++;","const sample=ray(p,dir,reach,3,face.minHit??.003);boundaryRays123++;")
rep("const hit=ray(p,n,reach,2);boundaryRays123++;\n    const clearance=Number.isFinite(hit)?Math.max(0,Math.min(1,(hit+.008)/reach)):1;","""const hit=ray(p,n,reach,2,face.minHit??.003);boundaryRays123++;
    const clearance=Number.isFinite(hit)?Math.max(0,Math.min(1,(hit+(face.bias??.008))/reach)):1;""")
rep("result[k+nx*8]=Math.round(255*clearance);","// Floor clearance is conservative at byte precision: never shift\n    // a probe into an opposing surface due to rounding up a tiny gap.\n    result[k+nx*8]=face.floor126?Math.floor(255*clearance):Math.round(255*clearance);")
rep("result[result.length-1]=124;","result[result.length-1]=126;")
rep("+9383", "+15605",2)
rep("else if(n.z>.999&&abs(p.z+2.80)<.0025)v=vec2(x,211.0+y);","""else if(n.z>.999&&abs(p.z+2.80)<.0025)v=vec2(x,211.0+y);
 else if(n.y>.999&&abs(p.y)<.0008)v=vec2(x,239.0+z);
 else if(n.y>.999&&abs(p.y-.0185)<.0008)v=vec2(clamp((p.x+2.325)/4.65,0.0,1.0)*50.0,300.0+clamp((p.z+2.60)/5.20,0.0,1.0)*60.0);""")
# Exact floor UV is disjoint from wall/ceiling rows. All nonfloor behavior
# remains exactly the verified stage54 shader.
rep("float clear123=boundaryClearance123(receiver123,roomPos281);","""float clear123=boundaryClearance123(receiver123,roomPos281);
bool floorReceiver126=receiver123.x>=0.0&&abs(wn312.y-1.0)<.001&&receiver123.y>239.0/1708.0;
float minOffset126=floorReceiver126?.0003:.008;
float backMin126=floorReceiver126?.0003:.012;""")
rep("float cavityRisk124=receiver123.x>=0.0&&abs(wn312.y)<.01?","float cavityRisk124=receiver123.x>=0.0&&(abs(wn312.y)<.01||floorReceiver126)?")
rep("max(.008,clear123*.45)","max(minOffset126,clear123*.45)",3)
rep("max(.012,clear123*.75)","max(backMin126,clear123*.75)")
rep("packedSources121-boundaryReceiver124-retained125'","packedSources121-boundaryReceiver124-retained125-floor126'")
# Committed stage identity and cache version for changed contact layout.
rep('version:"9.1-dev",stage:54','version:"9.1-dev",stage:55')
rep('grouped-geometry91-stage54-retained-boundary125|','grouped-geometry91-stage55-floor126|')
args.output.write_text(s);print("Input",sha,"output",hashlib.sha256(s.encode()).hexdigest())
