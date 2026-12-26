#!/usr/bin/env python3
"""Independent sky unit model prototype after measured V1/V2.
Single existing calibrated sky radiance for analytic aperture and unit-MIS
transport. Retain all exact visibility/contact, source tint, sun field,
material geometry and specular probes. No absolute lux assertion.
"""
import argparse,pathlib,hashlib
BASE='8c3e940a5f8f3a7b9069ae16684ac330dcbbe0d9c93fae2789f3a086799a2678'
a=argparse.ArgumentParser();a.add_argument('input');a.add_argument('output');a.add_argument('--rebase',action='store_true');a=a.parse_args()
raw=pathlib.Path(a.input).read_bytes();assert a.rebase or hashlib.sha256(raw).hexdigest()==BASE
s=raw.decode()
def rep(old,new,count=1):
 global s
 assert s.count(old)==count,(old[:90],s.count(old),count)
 s=s.replace(old,new)
# The previous unobstructed direct-aperture coefficient was 8*0.30.
# Sky unit MIS tracer computes normalised outgoing radiance for sky L=1.
# Use the same calibrated far-field radiance for both, once.
rep('const spatial281={day:{value:1},lamp:{value:1},tv:{value:0},gi:{value:1},lampGI:{value:1},tvGI:{value:0}};',
'''const spatial281={day:{value:1},lamp:{value:1},tv:{value:0},gi:{value:1},lampGI:{value:1},tvGI:{value:0}};
const skyRadiance142={value:2.4};''')
rep('shader.uniforms.roomSky361={value:skyColor};', 'shader.uniforms.roomSky361={value:skyColor};shader.uniforms.skyRadiance142=skyRadiance142;')
rep('uniform vec3 roomSky361;\\n', 'uniform vec3 roomSky361; uniform float skyRadiance142;\\n')
# Three IBL diffuse/provisional ambient duplicates our actual transported
# diffuse once available. Preserve specular IBL and real direct sources.
rep('reflectedLight.indirectDiffuse*=escape111;', '''float fallbackDiffuse142=0.0;
if(roomDay281>.008)fallbackDiffuse142=max(fallbackDiffuse142,1.0-daylightReady832);
if(roomLamp281>.008)fallbackDiffuse142=max(fallbackDiffuse142,1.0-lampReady374);
if(roomTV330>.008)fallbackDiffuse142=max(fallbackDiffuse142,1.0-tvReady840);
reflectedLight.indirectDiffuse*=escape111*clamp(fallbackDiffuse142,0.0,1.0);''')
rep('directional316=mix(vec3(lum329),directional316,0.90)/(1.0+0.35*lum329);',
    '// Unit linear sky return; no source-specific desaturation or compression.')
rep('float irradiance312=8.0*aperture91*vis313*receiverSupport123;', 'float irradiance312=aperture91*vis313*receiverSupport123;')
old='reflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*roomSky361*roomDay281*contact312*(vec3(min(irradiance312*0.30,0.60))+directional316*1.20+vec3(1.0)*(bounce312*roomIngress136*escape111*mix(0.65,min(0.65,0.18*(1.0-smoothstep(0.015,0.12,lum329))+0.24*(1.0-probeSupport91)*smoothstep(0.04,0.25,vis313)),daylightReady832)));'
new='''// Analytic rectangular form factor = cosine integral / pi, i.e. the
// direct diffuse radiance fraction of the same unit sky L used by MIS.
// World receiver occlusion is retained here, not silently removed by
// moving this term into the true direct-light diagnostic channel.
vec3 skyDirect142=material.diffuseColor*roomSky361*roomDay281*skyRadiance142*contact312*irradiance312;
reflectedLight.directDiffuse+=skyDirect142*worldContact108(roomPos281,wn312,receiver123);
vec3 skyReturn142=material.diffuseColor*roomSky361*roomDay281*skyRadiance142*contact312*directional316;
reflectedLight.indirectDiffuse+=roomGIGain701*(skyReturn142+material.diffuseColor*roomSky361*roomDay281*contact312*vec3(bounce312*roomIngress136*escape111*.65*(1.0-daylightReady832)));'''
rep(old,new)
# Provisional sky lights should vanish once the exact analytic + MIS field
# is complete. Existing independent artificial fallback readiness unchanged.
rep('hemiBase[i]*(.003+ingress136.value*(.70*diffuseDay831-.38*d*daylightBalance611+.07*neutralDay58*(1-.35*bakedDay59)))',
    'hemiBase[i]*(.003+ingress136.value*(.70*diffuseDay831-.38*d*daylightBalance611+.07*neutralDay58*(1-.35*bakedDay59)))*(1-bakedDay59)')
rep('diffuse303.intensity=.001+ingress136.value*(.55*diffuseDay831-.24*d*daylightBalance611+.14*provisionalDay88+.055*neutralDay58*(1-.35*bakedDay59))+.13*lampEffective824',
    'diffuse303.intensity=(.001+ingress136.value*(.55*diffuseDay831-.24*d*daylightBalance611+.14*provisionalDay88+.055*neutralDay58*(1-.35*bakedDay59)))*(1-bakedDay59)+.13*lampEffective824')
rep('const windowProxyFade128=1-T.MathUtils.smoothstep(daylightReady832.value,.18,.98);',
    'const windowProxyFade128=1-T.MathUtils.smoothstep(daylightReady832.value,.18,.98);windowFill266.intensity*=windowProxyFade128;')
rep("sky:{weight:spatial281.day.value,color:skyColor.toArray()}", "sky:{weight:spatial281.day.value,color:skyColor.toArray(),radiance:skyRadiance142.value,hemisphere:hemis.map(h=>h.intensity),diffuseFallback:diffuse303.intensity,windowFallback:windowFill266.intensity,spotFallback:windowDiffuse309.map(w=>w.intensity)}")
rep("-energy140-emitter141';m.needsUpdate=true;return true;}","-energy140-emitter141-sky142';m.needsUpdate=true;return true;}")
# Isolated prototype uses a distinct semantic stamp. Final root may restamp
# the combined receiver/geometry build after independent rebase.
rep('grouped-geometry93-stage78-radiance-window-wardrobe','grouped-geometry93-stage78-energy140-emitter141-sky142')
pathlib.Path(a.output).write_bytes(s.encode())
print('Source',hashlib.sha256(raw).hexdigest(),'sky prototype',hashlib.sha256(s.encode()).hexdigest())
