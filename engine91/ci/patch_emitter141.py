#!/usr/bin/env python3
"""Optional physical-unit artificial return V2, on verified V1 candidate only.
One emitter model exactly matches currently authored Three PointLight and
SpotLight, including cutoff, cone and base calibrated powers. No arbitrary
global GI gain; all internal fields store unit-albedo Lambertian radiance.
Pending real validation; not an integration/release.
"""
import argparse,pathlib,hashlib
BASE='aaac046113485f442945d11c56194622407398f690aa214ef631305b77078d53'
a=argparse.ArgumentParser();a.add_argument('input');a.add_argument('output');a.add_argument('--rebase',action='store_true');a=a.parse_args()
raw=pathlib.Path(a.input).read_bytes();assert a.rebase or hashlib.sha256(raw).hexdigest()==BASE
s=raw.decode()
def rep(old,new,count=1):
 global s
 assert s.count(old)==count,(old[:90],s.count(old),count)
 s=s.replace(old,new)
defines="""// Shared actual real-time emitter descriptions: same positions, calibrated
// scene intensity, range and cone in direct lights and diffuse-return rays.
const sourceEmitters141={lamp:{p:[0,2.35,0],power:10,range:8},tv:[-.36,.40].map(z=>({p:[2.37,1.78,z],target:[.1,1.20,z*.65],power:.65,range:4.8,angle:Math.PI*.36,penumbra:.92}))};
function sourceReturn141(h,n,o,visible,emitters){
 function one(e){
  const x=e.p[0]-h[0],y=e.p[1]-h[1],z=e.p[2]-h[2],d=Math.hypot(x,y,z);
  if(d<.00001||d>=e.range||!Number.isFinite(d))return 0;
  const dx=x/d,dy=y/d,dz=z/d,c=Math.max(0,dx*n[0]+dy*n[1]+dz*n[2]);if(c<=0)return 0;
  let cone=1;
  if(e.target){
   const ax=e.target[0]-e.p[0],ay=e.target[1]-e.p[1],az=e.target[2]-e.p[2],alen=Math.hypot(ax,ay,az);
   const v=-(dx*ax+dy*ay+dz*az)/alen,lo=Math.cos(e.angle),hi=Math.cos(e.angle*(1-e.penumbra));
   const t=Math.max(0,Math.min(1,(v-lo)/Math.max(1e-8,hi-lo)));cone=t*t*(3-2*t);
   if(cone<=0)return 0;
  }
  if(!visible(o,e.p))return 0;
  // Three r160 getDistanceAttenuation, decay=2, with actual intensity
  // and Lambertian outgoing radiance for unit diffuse albedo.
  const cutoff=Math.max(0,1-Math.pow(d/e.range,4));
  return e.power*c*cone*cutoff*cutoff/(Math.PI*Math.max(.01,d*d));
 }
 return [one(emitters.lamp),emitters.tv.reduce((v,e)=>v+one(e),0)];
}
"""
rep('let light=new T.PointLight(0xffe3c4,10,8,2);light.position.set(0,2.35,0);',defines+'let light=new T.PointLight(0xffe3c4,sourceEmitters141.lamp.power,sourceEmitters141.lamp.range,2);light.position.set(...sourceEmitters141.lamp.p);')
rep('for(const z of [-.36,.40]){const l=new T.SpotLight(0xadc9ef,0,4.8,Math.PI*.36,.92,2);l.position.set(2.37,1.78,z);l.target.position.set(.1,1.20,z*.65);','for(const src141 of sourceEmitters141.tv){const l=new T.SpotLight(0xadc9ef,0,src141.range,src141.angle,src141.penumbra,2);l.position.set(...src141.p);l.target.position.set(...src141.target);')
rep('light.intensity=10*lampLevel278;','light.intensity=sourceEmitters141.lamp.power*lampLevel278;')
rep('source.intensity=spatial281.tv.value*.65*gfx610.tvEnergy/100;', 'source.intensity=spatial281.tv.value*sourceEmitters141.tv[0].power*gfx610.tvEnergy/100;')
# Worker and original CPU fallback use exact same emitter law at first hit.
rep('o=h.map((v,k)=>v+n[k]*.012);const emitterIndex831=(j+b*5)%16, emitterAngle831=emitterIndex831*Math.PI/8, emitterRad831=.24+(((j*.61803398875+b*.41421356237+phase808)%1)-.5)*.14, emitterSide831=(((j*.75487766625+b*.73205080757+phaseY807)%1)-.5)*.07;const q=[Math.cos(emitterAngle831)*emitterRad831-Math.sin(emitterAngle831)*emitterSide831,2.35,Math.sin(emitterAngle831)*emitterRad831+Math.cos(emitterAngle831)*emitterSide831],v=q.map((a,k)=>a-o[k]),dist=Math.hypot(...v),cos=Math.max(0,dot320(n,v)/Math.max(.001,dist));',
'o=h.map((v,k)=>v+n[k]*.012);',2)
old="""if(cos>0&&Number.isFinite(dist)&&dist>.001&&visible321(o,q)){const down831=Math.max(0,v[1]/dist), profile831=.45+1.10*down831;const gain=cos*profile831/(Math.PI*(dist*dist+.0784));for(let k=0;k<3;k++)sum[k]+=w[k]*gain;}
 const tq=[2.30,1.78+(((j*.7548776662466927+b*.73205080757+phaseY807)%1)-.5)*.45,.02+(((j*.569840290998+b*.618033988749895+phase808)%1)-.5)*.75],tvv=tq.map((a,k)=>a-o[k]),td=Math.hypot(...tvv);"""
# exact current block through end, verified duplicate (worker + fallback).
start=s.index('if(cos>0&&Number.isFinite(dist)&&dist>.001&&visible321(o,q)){const down831')
end=s.index('\n if(b>=2&&b+1<gfx610.giBounces)',start)
old=s[start:end]
assert old.count('profile831=.45+1.10*down831')==1 and 'tvSum376' in old
rep(old,'const [gain141,tvGain141]=sourceReturn141(h,n,o,visible321,sourceEmitters141);for(let k=0;k<3;k++){sum[k]+=w[k]*gain141;tvSum376[k]+=w[k]*tvGain141;}',2)
# Scope only artificial worker interpolation, not day ray worker.
rep('${direction317.toString()} ${visible321.toString()} ${windowContains95.toString()}\n function wrap', '${direction317.toString()} ${visible321.toString()} ${windowContains95.toString()} ${sourceReturn141.toString()} const sourceEmitters141=${JSON.stringify(sourceEmitters141)};\n function wrap')
# Motion worker and main fallback: no different emitter when geometry moves.
start=s.index('const from=h.map((q,k)=>q+n[k]*.012),theta=unit(j*.61803398875)')
end=s.index('\n    if(![gain,gainTV,...hit.mat].every(Number.isFinite))break;',start)
old=s[start:end]
rep(old,'const from=h.map((q,k)=>q+n[k]*.012);const [gain,gainTV]=sourceReturn141(h,n,from,visible321,sourceEmitters141);',2)
# worker119 serialized function cannot close over outer helper; bind snapshot and
# exact cloned kernel in its scope. All source descriptions share direct data.
fn=defines[defines.index('function sourceReturn141'):]
rep('function worker119(){\n const objects=[]', 'function worker119(){\n '+fn+' const objects=[]')
rep('const {region,cloth,curtain,veil350,veilZ350,glassPlanes140,surfaces317,lampReady374', 'const {sourceEmitters141,region,cloth,curtain,veil350,veilZ350,glassPlanes140,surfaces317,lampReady374')
rep('m.worker.postMessage({id,updates,region,veil350,veilZ350,glassPlanes140,surfaces317,cloth:', 'm.worker.postMessage({id,updates,region,veil350,veilZ350,glassPlanes140,sourceEmitters141,surfaces317,cloth:')
# Remove old calibrated scale and compressive tone curve on now-normalized radiance.
# Display tone mapping stays unchanged; preserve probe validity/shelter/contact.
rep('lb374*0.72*lampConfidence820','lb374*lampConfidence820')
rep('lampGI374/=1.0+0.65*dot(lampGI374,vec3(0.2126,0.7152,0.0722));','')
rep('tvGI376*0.65*tvConfidence820/(1.0+0.65*dot(tvGI376,vec3(0.2126,0.7152,0.0722)))','tvGI376*tvConfidence820')
# Bound only to finite half-float transport representability, not arbitrary 2-radiance clip.
rep('Math.min(2,Math.max(0,Number.isFinite(tvSum376[k])', 'Math.min(65504,Math.max(0,Number.isFinite(tvSum376[k])',2)
rep('Math.min(2,Math.max(0,Number.isFinite(sum[k])', 'Math.min(65504,Math.max(0,Number.isFinite(sum[k])',2)
rep('Math.min(2,Math.max(0,gain*hit.mat[k]))','Math.min(65504,Math.max(0,gain*hit.mat[k]))',2)
rep('Math.min(2,Math.max(0,gainTV*hit.mat[k]))','Math.min(65504,Math.max(0,gainTV*hit.mat[k]))',2)
rep("-energy140';m.needsUpdate=true;return true;}","-energy140-emitter141';m.needsUpdate=true;return true;}")
# Extra accounting diagnostic is independent of render and illuminance.
rep('window.roomSourceEnergy140=()=>({','window.roomEmitterReturn141=(p,n)=>sourceReturn141(p,n,p,()=>true,sourceEmitters141);\n window.roomSourceEnergy140=()=>({')
pathlib.Path(a.output).write_bytes(s.encode())
print('source',hashlib.sha256(raw).hexdigest(),'candidate',hashlib.sha256(s.encode()).hexdigest())
