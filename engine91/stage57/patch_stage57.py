#!/usr/bin/env python3
"""Retire redundant diffuse-window point proxies after true aperture transport,
and replace sharp additive ceiling reflector with rough PBR environment sheen.
No geometry/GI buffer/shadow map filter or other reflection changes."""
from pathlib import Path
import argparse,hashlib
BASE='4fc7855703b818fdda62205cbc7604cb1e6b7d1e59b76a49753e2b0f7df6c480'
p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path);p.add_argument('--rebase',action='store_true');a=p.parse_args()
raw=a.input.read_bytes();sha=hashlib.sha256(raw).hexdigest()
if sha!=BASE:raise SystemExit('Unexpected source '+sha)
s=raw.decode()
def rep(old,new):
 global s
 if s.count(old)!=1:raise SystemExit('Missing/ambiguous stage54 anchor: '+old[:100])
 s=s.replace(old,new)
old='''function ceiling284(){mirror284.visible=gfx610.ceilingMirror&&(skyIndex!==2||lampLevel278>.15);mirror284.material.uniforms.reflectionMix284.value= (.035+.045*T.MathUtils.clamp(Math.max(skyPower/1.55,lampLevel278),0,1))*(skyIndex===2?.55:1);}'''
new='''// 9.1: matte stretch ceiling uses physically rough, prefiltered live local
// environment radiance, not a sharp second projected room image. The setting
// disables only this indirect sheen; direct PBR specular and all shadows stay.
function ceiling284(){
 mirror284.visible=false;
 ceiling.material.envMapIntensity=gfx610.ceilingMirror&&gfx610.probe&&lighting278.localProbe354===true?.35:0;
}'''
rep(old,new)
rep("gfxControl610('ceilingMirror','Отражение потолка');","gfxControl610('ceilingMirror','Матовое отражение потолка (локальные пробы)');")
# Place fade immediately before shadow-source evaluation (after every light intensity update).
old=''' // 8.9 package 1: window sky shadows remain independent of chandelier state.
 for(const w of windowDiffuse309){'''
new=''' // The analytic cosine-form-factor aperture already integrates the extended
 // diffuse sky, and the dynamic transport field accounts for blockers. The
 // legacy three point spots are only an initial fallback while that field
 // appears. Fade them against real receiver readiness; hide zero-energy lights
 // so neither direct programs nor shadow map passes retain duplicate skylight.
 const windowProxyFade128=1-T.MathUtils.smoothstep(daylightReady832.value,.18,.98);
 for(const w of windowDiffuse309){w.intensity*=windowProxyFade128;w.visible=windowProxyFade128>.0005&&w.intensity>.0001;}
 // 8.9 package 1: fallback window sky shadows remain independent of chandelier state.
 for(const w of windowDiffuse309){'''
rep(old,new)
rep('const enabled=gfx610.sunShadows&&w.intensity*windowDiffuse309.length>(w.castShadow?.008:.015);','const enabled=w.visible&&gfx610.sunShadows&&w.intensity*windowDiffuse309.length>(w.castShadow?.008:.015);')
rep('windowShadow:windowDiffuse309.some(w=>w.castShadow),lamp:light.intensity','windowShadow:windowDiffuse309.some(w=>w.visible&&w.castShadow),analyticWindowReady:daylightReady832.value,windowProxyFade:windowProxyFade128,lamp:light.intensity')
rep('version:"9.1-dev",stage:56','version:"9.1-dev",stage:57')
rep('grouped-geometry91-stage56-floor126-wardrobe125|','grouped-geometry91-stage57-floor126-wardrobe125-window128|')
a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(s);print('input',sha,'output',hashlib.sha256(s.encode()).hexdigest())
