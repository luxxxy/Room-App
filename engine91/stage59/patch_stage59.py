#!/usr/bin/env python3
"""Fade synthetic bounce approximations to zero as traced source fields become valid;
retain transient fallback, gated by existing measured geometry visibility.
Usage: patch_proxy128.py INPUT OUTPUT [--rebase EXPECTED_SHA256]
"""
from pathlib import Path
import argparse,hashlib
a=argparse.ArgumentParser();a.add_argument('input',type=Path);a.add_argument('output',type=Path);a.add_argument('--rebase');o=a.parse_args();s=o.input.read_text();h=hashlib.sha256(s.encode()).hexdigest();assert h=='b2f5725f52d3af34b081f526e163d9a2f053268012b5aa737a320916d74732cc',h
def rep(x,y,n=1):
 global s
 assert s.count(x)==n,(x,s.count(x),n);s=s.replace(x,y)
# Only synthetic point approximations, never actual light/window/sun/TV sources.
rep('(1-.55*bakedBounce89)','(1-bakedBounce89)');rep('(1-.40*bakedBounce89)','(1-bakedBounce89)')
rep('lamp*.36*gfx610.lampEnergy/100*(1-.85*lampReady374.value)','lamp*.36*gfx610.lampEnergy/100*(1-T.MathUtils.clamp(lampReady374.value,0,1))')
rep('spatial281.tv.value*(skyIndex===2?.012:.045)*gfx610.tvEnergy/100*(1-.85*tvReady840.value)','spatial281.tv.value*(skyIndex===2?.012:.045)*gfx610.tvEnergy/100*(1-T.MathUtils.clamp(tvReady840.value,0,1))')
rep('fill.intensity*=gfx610.lampEnergy/100*(1-.85*lampReady374.value)','fill.intensity*=gfx610.lampEnergy/100*(1-T.MathUtils.clamp(lampReady374.value,0,1))')
# At transient only, one true angular receiver escape lookup outside light loop.
# Direct sources unaffected; identify exactly the static synthetic source positions.
rep("const directChunk98=T.ShaderChunk.lights_fragment_begin.replace(","""const directChunk98=`float proxyEscape128=1.0;
 if((roomDay281>.008&&daylightReady832<.999)||(roomLamp281>.008&&lampReady374<.999)||(roomTV330>.008&&tvReady840<.999)){
  proxyEscape128=0.0;if(shelterReady111>.5){
  vec3 proxyNormal128=normalize(inverseTransformDirection(nonPerturbedNormal,viewMatrix));
  vec2 proxyReceiver128=boundaryReceiver123(roomPos281,proxyNormal128);
  proxyEscape128=worldEscape111(roomPos281,proxyNormal128,proxyReceiver128);
  if(proxyReceiver128.x>=0.0){float pc128=boundaryClearance123(proxyReceiver128,roomPos281);if(pc128<.2)proxyEscape128=min(proxyEscape128,mix(boundaryRoomReturn124(proxyReceiver128,roomPos281),proxyEscape128,smoothstep(.04,.2,pc128)));}
  }
 }
 `+T.ShaderChunk.lights_fragment_begin.replace('getPointLightInfo( pointLight, geometryPosition, directLight );',`getPointLightInfo( pointLight, geometryPosition, directLight );
 if(directLight.visible&&proxyEscape128<.999){vec3 sourceWorld128=cameraPosition+(vec4(pointLight.position,0.0)*viewMatrix).xyz;
 if(distance(sourceWorld128,vec3(0.0,.35,-1.7))<.002||distance(sourceWorld128,vec3(0.0,2.38,.2))<.002||distance(sourceWorld128,vec3(-1.0,1.8,-1.0))<.002)directLight.color*=proxyEscape128;}`)
 .replace(""")
# Geometry availability is not the optional AO toggle. No unshadowed
# fallback proxy before actual shelter data; fade in smoothly afterward.
rep('function updateBounce294(lamp){','let proxyGeometryFade128=0;\nfunction updateBounce294(lamp){')
rep(' updateBounce294(lampLevel278);',' proxyGeometryFade128=shelterReady111.value>.5?1-(1-proxyGeometryFade128)*Math.exp(-5*Math.max(0,dt)):0;\n updateBounce294(lampLevel278);')
rep('floorBounce279.intensity*=gfx610.indirectEnergy/100;ceilingBounce279.intensity*=gfx610.indirectEnergy/100;','floorBounce279.intensity*=gfx610.indirectEnergy/100*proxyGeometryFade128;ceilingBounce279.intensity*=gfx610.indirectEnergy/100*proxyGeometryFade128;fill.intensity*=proxyGeometryFade128;')
# Deliberately leave windowFill266 no-shadow graphics setting untouched.
rep('version:"9.1-dev",stage:58','version:"9.1-dev",stage:59')
rep('grouped-geometry91-stage58-occupancy129|','grouped-geometry91-stage59-occupancy129-proxy128|')
o.output.write_text(s);print('Input',h,'output',hashlib.sha256(s.encode()).hexdigest())
