#!/usr/bin/env python3
"""Stage78 post-release energy consistency + exact optical pane path.
No scene/layout/geometry, material texture, sampler count, probe grid or absolute
artist brightness calibration changes. Re-stamp transport in final integration.
"""
import argparse,hashlib,pathlib,re
BASE='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220'
a=argparse.ArgumentParser();a.add_argument('input');a.add_argument('output');a.add_argument('--rebase',action='store_true');a=a.parse_args()
raw=pathlib.Path(a.input).read_bytes();assert a.rebase or hashlib.sha256(raw).hexdigest()==BASE
s=raw.decode()
def rep(old,new,count=1):
 global s
 assert s.count(old)==count,(old[:90],s.count(old),count)
 s=s.replace(old,new)
# One pane: two dielectric interfaces and half double-pane absorption.
# The same actual local rectangle plane test runs in every CPU/worker path.
helper=r"""function glassSegment140(p,q,planes){
 const vx=q[0]-p[0],vy=q[1]-p[1],vz=q[2]-p[2],len=Math.hypot(vx,vy,vz);
 if(!(len>1e-8))return 1;
 const dx=vx/len,dy=vy/len,dz=vz/len;
 // NEE uses an aperture point between panes. Extend to exterior grille
 // so both real panes are traversed; never extend rays elsewhere.
 const end=q[2]<-3.037&&q[2]>-3.225&&dz<-.00001?Math.max(len,(-3.225-p[2])/dz):len;
 let tr=1;
 for(const g of planes){
  const [cx,cy,cz,ux,uy,uz,hw,wx,wy,wz,hh]=g;
  const nx=uy*wz-uz*wy,ny=uz*wx-ux*wz,nz=ux*wy-uy*wx;
  const den=dx*nx+dy*ny+dz*nz;if(Math.abs(den)<1e-7)continue;
  const t=((cx-p[0])*nx+(cy-p[1])*ny+(cz-p[2])*nz)/den;
  if(t<=.00001||t>end+.00001)continue;
  const x=p[0]+t*dx-cx,y=p[1]+t*dy-cy,z=p[2]+t*dz-cz;
  if(Math.abs(x*ux+y*uy+z*uz)>hw||Math.abs(x*wx+y*wy+z*wz)>hh)continue;
  const c=Math.min(1,Math.abs(den)),f=.04+.96*Math.pow(1-c,5);
  tr*=Math.pow(1-f,2)*Math.exp(-.0125/Math.max(.15,c));
 }
 return tr;
}
"""
old="""function transmission350(p,q,scale=cloth.scale.x,offset=cloth.position.x){
 const dx=q[0]-p[0],dy=q[1]-p[1],dz=q[2]-p[2];
 const distance350=Math.hypot(dx,dy,dz);
 const c=Math.min(1,Math.abs(dz)/Math.max(1e-8,distance350));
 const f=.04+.96*Math.pow(1-c,5);
 const glass=Math.pow(1-f,4)*Math.exp(-.025/Math.max(.15,c));
 return glass*fabricTransmission831(p,q,scale,offset,Math.abs(dz)/Math.max(1e-6,distance350));
}"""
new="""function transmission350(p,q,scale=cloth.scale.x,offset=cloth.position.x){
 return glassSegment140(p,q,glassPlanes140)*fabricTransmission831(p,q,scale,offset);
}"""
rep(old,helper+new,3)
ins="""// Exact six authored glass pane rectangles, including the moving sash.
// No additional samplers: 18 vec4 uniforms, shared by every spatial shader.
let glassPlanes140=[],glassKey140='';
const glassCenters140={value:Array.from({length:6},()=>new T.Vector4())},glassRight140={value:Array.from({length:6},()=>new T.Vector4())},glassUp140={value:Array.from({length:6},()=>new T.Vector4())};
function updateWindowGlass140(){
 const key=[sash342.rotation.x,sash342.rotation.y,sash342.rotation.z].map(x=>Math.round(x*10000)).join(':');
 if(key===glassKey140&&glassPlanes140.length===6)return;
 if(panes364.length!==6)throw Error('Expected six authored window panes');
 glassPlanes140=panes364.map((o,i)=>{
  o.updateWorldMatrix(true,false);const e=o.matrixWorld.elements;
  const xl=Math.hypot(e[0],e[1],e[2]),yl=Math.hypot(e[4],e[5],e[6]),p=[e[12],e[13],e[14],e[0]/xl,e[1]/xl,e[2]/xl,o.geometry.parameters.width*.5*xl,e[4]/yl,e[5]/yl,e[6]/yl,o.geometry.parameters.height*.5*yl];
  glassCenters140.value[i].set(p[0],p[1],p[2],.0125);
  glassRight140.value[i].set(p[3],p[4],p[5],p[6]);
  glassUp140.value[i].set(p[7],p[8],p[9],p[10]);return p;
 });
 glassKey140=key;
}
"""
# ONLY main copy (worker119 and CPU motion already see local/global snapshot).
assert s.count('const tris320=[],geometryLayout117=[];')==1
rep('const tris320=[],geometryLayout117=[];',ins+'const tris320=[],geometryLayout117=[];')
# Solar transport uses actual glass and fabric only when appropriate.
rep('function solarField118(s,trace,ray,pane,fabric){','function solarField118(s,trace,ray,pane,fabric,glazing){')
rep('const through=fabric(h,outside);','const through=fabric(h,outside)*glazing(h,outside);')
rep('const {packet,surfaces317,veil350,veilZ350,cloth,curtain}=scene;', 'const {packet,surfaces317,veil350,veilZ350,cloth,curtain,glassPlanes140}=scene;')
rep('${makePackedRay91} ${trace317} ${windowSample95} ${fabricTransmission831} ${solarField118}', '${makePackedRay91} ${trace317} ${windowSample95} ${fabricTransmission831} ${glassSegment140} ${solarField118}')
rep('solarField118(data.dir,trace317,ray320,windowSample95,fabricTransmission831);','solarField118(data.dir,trace317,ray320,windowSample95,fabricTransmission831,(p,q)=>glassSegment140(p,q,glassPlanes140));')
rep('surfaces317,veil350,veilZ350,cloth:{scale:{x:cloth.scale.x},position:{x:cloth.position.x}},curtain:{opacity:curtain.opacity}});','surfaces317,veil350,veilZ350,glassPlanes140,cloth:{scale:{x:cloth.scale.x},position:{x:cloth.position.x}},curtain:{opacity:curtain.opacity}});')
# All sky worker copies receive the actual glass snapshot.
rep('gfx610,veil350,veilZ350,cloth,curtain,surfaces317,probeMask129','gfx610,veil350,veilZ350,cloth,curtain,glassPlanes140,surfaces317,probeMask129')
rep('${fabricTransmission831.toString()} ${transmission350.toString()}','${fabricTransmission831.toString()} ${glassSegment140.toString()} ${transmission350.toString()}',2)
rep('veilZ350,cloth:{scale:{x:cloth.scale.x},position:{x:cloth.position.x}},curtain:{opacity:curtain.opacity},surfaces317,probeMask129','veilZ350,glassPlanes140,cloth:{scale:{x:cloth.scale.x},position:{x:cloth.position.x}},curtain:{opacity:curtain.opacity},surfaces317,probeMask129')
rep('patches334,veil350,veilZ350,cloth,curtain,contactParams108','patches334,veil350,veilZ350,cloth,curtain,glassPlanes140,contactParams108')
rep('veilZ350,cloth:{scale:{x:cloth.scale.x},position:{x:cloth.position.x}},curtain:{opacity:curtain.opacity}},[packet.bounds.buffer','veilZ350,glassPlanes140,cloth:{scale:{x:cloth.scale.x},position:{x:cloth.position.x}},curtain:{opacity:curtain.opacity}},[packet.bounds.buffer')
rep('const {region,cloth,curtain,veil350,veilZ350,surfaces317,lampReady374','const {region,cloth,curtain,veil350,veilZ350,glassPlanes140,surfaces317,lampReady374')
rep('m.worker.postMessage({id,updates,region,veil350,veilZ350,surfaces317,cloth:', 'm.worker.postMessage({id,updates,region,veil350,veilZ350,glassPlanes140,surfaces317,cloth:')
# Source power before glazing: don't multiply exterior astronomical illumination
# by a second unrelated glass attenuation. Direct and solar transport now apply it.
rep('const glass370=.90*(1-.18*Math.pow(1-front,2));sun361=direct*front*(1-.65*cover363)*shadow363*glass370*Math.exp(-.065*(air370-1));',
    'sun361=direct*front*(1-.65*cover363)*shadow363*Math.exp(-.065*(air370-1));')
rep('function updateDirectVeil98(){cloth.updateWorldMatrix', 'function updateDirectVeil98(){updateWindowGlass140();cloth.updateWorldMatrix')
glsl=r"""
uniform vec4 glassCenters140[6];
uniform vec4 glassRight140[6];
uniform vec4 glassUp140[6];
float glassRay140(vec3 p,vec3 d){
 float end=(-3.225-p.z)/d.z,tr=1.0;
 for(int i=0;i<6;i++){
  vec3 n=cross(glassRight140[i].xyz,glassUp140[i].xyz);
  float den=dot(d,n);
  if(abs(den)<0.0000001)continue;
  float t=dot(glassCenters140[i].xyz-p,n)/den;
  if(t<=.00001||t>end+.00001)continue;
  vec3 hit=p+t*d-glassCenters140[i].xyz;
  if(abs(dot(hit,glassRight140[i].xyz))>glassRight140[i].w||abs(dot(hit,glassUp140[i].xyz))>glassUp140[i].w)continue;
  float c=clamp(abs(den),0.0,1.0),f=.04+.96*pow(1.0-c,5.0);
  tr*=pow(1.0-f,2.0)*exp(-glassCenters140[i].w/max(.15,c));
 }
 return tr;
}
"""
rep('uniform vec4 drapeRectA136,drapeRectB136;uniform vec2 drapePlane136;', 'uniform vec4 drapeRectA136,drapeRectB136;uniform vec2 drapePlane136;'+glsl)
rep('if(inside<=0.0001)return 0.0;\n if(p.z<=veilPlane98||veilOpacity98<=0.0001)return inside;', 'if(inside<=0.0001)return 0.0;\n inside*=glassRay140(p,towardSource);\n if(p.z<=veilPlane98||veilOpacity98<=0.0001)return inside;')
rep('shader.uniforms.roomIngress136=ingress136;', 'shader.uniforms.roomIngress136=ingress136;shader.uniforms.glassCenters140=glassCenters140;shader.uniforms.glassRight140=glassRight140;shader.uniforms.glassUp140=glassUp140;')
# Coarse retained sky weighting only, no replacement of real traced transport.
# Weight the aperture integral by actual panes, but no arbitrary new global multiplier.
rep('const aperture136={raw:1,opaque:1,reference:null,ratio:1,field:null,key:', 'const aperture136={raw:1,opaque:1,glass140:1,reference:null,ratio:1,field:null,key:')
rep('let flux=0,opaque=0,weight=0;\n const panes=', 'let flux=0,opaque=0,weight=0,glassWeight=0;\n const panes=')
rep('opaque+=w*Math.max(0,area-blocked);flux+=w*Math.max(0,area-blocked-(1-tr)*porous);weight+=w*area;',
"""let g=0;for(const ax of [.25,.75])for(const ay of [.25,.75]){
    const x=p[0]+(p[2]-p[0])*ax,y=p[1]+(p[3]-p[1])*ay;
    g+=.25*glassSegment140([x+u*1.10,y+v*1.10,-1.94],[x-u*.185,y-v*.185,-3.225],glassPlanes140);
   }
   opaque+=w*Math.max(0,area-blocked);glassWeight+=w*area*g;flux+=w*g*Math.max(0,area-blocked-(1-tr)*porous);weight+=w*area;""")
rep('return {raw:flux/weight,opaque:opaque/weight};','return {raw:flux/weight,opaque:opaque/weight,glass140:glassWeight/weight};')
rep("const key=[...rects.flat(),...zs,...vr,vz,op,g].map(x=>Math.round(x*1000)).join(',');","const key=[...rects.flat(),...zs,...vr,vz,op,g].map(x=>Math.round(x*1000)).join(',')+'|'+glassKey140;")
rep('aperture136.raw=next.raw;aperture136.opaque=next.opaque;', 'aperture136.raw=next.raw;aperture136.opaque=next.opaque;aperture136.glass140=next.glass140;')
rep('opaque136:aperture136.opaque}', 'opaque136:aperture136.opaque,glass140:aperture136.glass140}',2)
rep('const dr=T.MathUtils.clamp(aperture136.opaque/Math.max(.0001,c.opaque136??aperture136.opaque),0,4);','const dr=T.MathUtils.clamp(aperture136.opaque/Math.max(.0001,c.opaque136??aperture136.opaque)*aperture136.glass140/Math.max(.0001,c.glass140??aperture136.glass140),0,4);')
rep('raw:aperture136.raw,opaque:aperture136.opaque,reference:', 'raw:aperture136.raw,opaque:aperture136.opaque,glass140:aperture136.glass140,reference:')
# Direct, return and apparent emitted surface use one device power/tint.
# Keep the existing unit transport calibration; do not pretend measured lumens.
rep('shader.uniforms.roomLamp281=spatial281.lampGI;', 'shader.uniforms.roomLamp281=spatial281.lampGI;shader.uniforms.lampTint140={value:light.color};shader.uniforms.tvTint140={value:tvLights292[0].color};')
rep('uniform float roomTV330;\\n\'+shader.fragmentShader;', 'uniform float roomTV330; uniform vec3 lampTint140; uniform vec3 tvTint140;\\n\'+shader.fragmentShader;')
rep('vec3(1.0,0.87,0.73)*lampGI374*roomLamp281+vec3(0.84,0.90,1.0)*mix', 'lampTint140*lampGI374*roomLamp281+tvTint140*mix')
rep('mix(roomSky361,solarTint371,solarWeight371*vis313)*roomDay281','roomSky361*roomDay281')
rep('vec3(0.97,0.98,1.0)*min(irradiance312*0.30,0.60)+directional316*1.20+vec3(0.95,0.97,1.0)*','vec3(min(irradiance312*0.30,0.60))+directional316*1.20+vec3(1.0)*')
# No day/night change in a fixed electrical source. Exposure separately adapts.
rep('light.intensity*=1-.04*night;\n  glow.emissiveIntensity*=1-.08*night;', '// Fixed chandelier power; only exposure/background changes with time.')
rep('spatial281.tv.value*T.MathUtils.lerp(.65,.60,night*(1-.55*Math.min(1,lampEffective824)))*gfx610.tvEnergy/100','spatial281.tv.value*.65*gfx610.tvEnergy/100')
rep('screenMat.emissiveIntensity=spatial281.tv.value*T.MathUtils.lerp(.65,.82,night)*gfx610.tvEnergy/100;', '''screenMat.emissiveIntensity=spatial281.tv.value*.65*gfx610.tvEnergy/100;
 // Preserve former daytime peak display emission, match actual emitter chromaticity.
 if(tvOn292||spatial281.tv.value>0){screenMat.emissive.copy(tvLights292[0].color).multiplyScalar(screenEmissionScale140);}else screenMat.emissive.setHex(0);
 glow.emissive.copy(light.color);
''')
rep('const tvLights292=[];', 'const tvLights292=[];const screenEmissionScale140=new T.Color(0x243b51).b/new T.Color(0xadc9ef).b;')
# The existing lamp and TV startup approximations fully yield to real fields.
rep('(1-.85*lampReady374.value)', '(1-lampReady374.value)',2)
rep('(1-.85*tvReady840.value)', '(1-tvReady840.value)',2)
# Existing startup bounce proxy uses the real spectral tint too.
rep('bounceLamp294.r*lampEnergy+bounceTV294.r*tvEnergy','light.color.r*lampEnergy+tvLights292[0].color.r*tvEnergy')
rep('bounceLamp294.g*lampEnergy+bounceTV294.g*tvEnergy','light.color.g*lampEnergy+tvLights292[0].color.g*tvEnergy')
rep('bounceLamp294.b*lampEnergy+bounceTV294.b*tvEnergy','light.color.b*lampEnergy+tvLights292[0].color.b*tvEnergy')
# Expose actual source accounting without new visual/UI state.
rep("window.roomClockReturn91=()=>({patches:field.patches.length,receivers:audit,flux:clockFlux91.value.toArray(),actualColor:clockLight324.color.toArray(),actualIntensity:clockLight324.intensity});",
"""window.roomClockReturn91=()=>({patches:field.patches.length,receivers:audit,flux:clockFlux91.value.toArray(),actualColor:clockLight324.color.toArray(),actualIntensity:clockLight324.intensity});
 window.roomSourceEnergy140=()=>({lamp:{power:light.intensity,weight:spatial281.lampGI.value,color:light.color.toArray(),emission:glow.emissiveIntensity},tv:{power:tvLights292.map(l=>l.intensity),weight:spatial281.tvGI.value,color:tvLights292[0].color.toArray(),emission:screenMat.emissiveIntensity},clock:window.roomClockReturn91(),sun:{power:day.intensity,color:day.color.toArray(),returned:solarFlux118.value.toArray()},sky:{weight:spatial281.day.value,color:skyColor.toArray()},glass:{count:glassPlanes140.length,aggregate:aperture136.glass140,normal:glassSegment140([0,1.65,-2.1],[0,1.65,-3.225],glassPlanes140),side:glassSegment140([-.88,1.65,-2.1],[-.88,1.65,-3.225],glassPlanes140)}});""")
# Exact shader cache-key change, no samplers. Root owns final transport/build stamp.
rep("-retained125-floor126';m.needsUpdate=true;return true;}", "-retained125-floor126-energy140';m.needsUpdate=true;return true;}")
pathlib.Path(a.output).write_bytes(s.encode())
print('Source',hashlib.sha256(raw).hexdigest(),'candidate',hashlib.sha256(s.encode()).hexdigest())
