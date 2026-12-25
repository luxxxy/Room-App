"""Room 9.1 stage 04: separate diffuse aperture from bounced transport;
distinguish missing probe support from actual darkness.
Exact stage03 only; no geometry, texture, interaction or release changes.
"""
from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='faef776f110c0fce41760448c341988c18e6ae446526e9a5c1e09bceef479dcf'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
# Both the worker and fallback currently bake direct rays that escape the window
# on the FIRST hit, on top of a separate direct window term in the material.
# Keep indirect (bounce>=1) only; preserve MIS and all per-probe sampling.
old='if(bounce===0){const g=Math.max(0,Math.min(1,transmission350(p,h)||0));const e=g;lum359+=e;for(let k=0;k<3;k++){probes317[i+k]+=g;moments346[i+k]+=first346[k]*e;}}else if(prevNEE373){'
rep(old,'if(bounce>0&&prevNEE373){',2)
# Directional atlas alpha was redundant luminance: RGB of radiance atlas has
# exactly the same weighted energy. Use that channel for interpolation support.
rep('nextDir357[i+3]=T.DataUtils.toHalfFloat(Math.min(16,Math.max(0,energy346*support831)));',
    'nextDir357[i+3]=T.DataUtils.toHalfFloat(T.MathUtils.clamp(fade15,0,1)); // 9.1: support, not radiance')
rep('grouped-geometry91-stage01|','grouped-geometry91-stage04-indirect-confidence|')
# GLSL form factor: exact cosine-weighted irradiance of a uniformly luminous
# unobstructed rectangle, clipped by the receiver hemisphere. Visibility and
# glass/fabric transmission remain from the real geometry's baked atlas.
glsl=r"""
const roomWindowGLSL91=`
vec3 roomWindowEdge91(vec3 a,vec3 b){
 a*=inversesqrt(max(dot(a,a),0.00000001));
 b*=inversesqrt(max(dot(b,b),0.00000001));
 vec3 c=cross(a,b);float sinTheta=length(c);
 if(sinTheta<0.000001)return vec3(0.0);
 return c*(atan(sinTheta,clamp(dot(a,b),-1.0,1.0))/sinTheta);
}
float roomWindowForm91(vec3 p,vec3 n){
 if(p.z < -3.0401)return 0.0;
 p.z=max(p.z,-3.035);
 vec3 v[4];
 // Clockwise as viewed from the room, oriented toward the window.
 v[0]=vec3(-1.04,1.13,-3.04)-p;
 v[1]=vec3(-1.04,2.15,-3.04)-p;
 v[2]=vec3( 1.04,2.15,-3.04)-p;
 v[3]=vec3( 1.04,1.13,-3.04)-p;
 vec3 clipped[6];int count=0;
 for(int k=0;k<4;k++){
  vec3 a=v[k],b=v[(k+1)%4];
  float da=dot(n,a),db=dot(n,b);
  if(da>=0.0){clipped[count]=a;count++;}
  if((da<0.0&&db>0.0)||(da>0.0&&db<0.0)){
   clipped[count]=mix(a,b,clamp(da/(da-db),0.0,1.0));count++;
  }
 }
 if(count<3)return 0.0;
 vec3 sum=vec3(0.0);
 for(int k=0;k<6;k++){
  if(k>=count)break;
  int j=k+1<count?k+1:0;
  sum+=roomWindowEdge91(clipped[k],clipped[j]);
 }
 return clamp(dot(n,sum)*0.15915494309189535,0.0,1.0);
}
`;
"""
anchor='for(const m of interior281){const prior=m.onBeforeCompile;'
assert s.count(anchor)==1
s=s.replace(anchor,glsl+anchor,1)
rep("shader.fragmentShader='varying vec3 roomPos281;\\nuniform sampler2D visibility313;",
    "shader.fragmentShader=roomWindowGLSL91+'varying vec3 roomPos281;\\nuniform sampler2D visibility313;")
# Recover from a hole in the primary interpolation only when a second point
# along the outward normal has actual support and compatible window visibility.
# Preserve genuinely dark, valid probes. The additional two lookups are
# conditional on weak support; the normal path keeps the existing fetch count.
old='''vec3 moment346=momentSample831.rgb/max(momentSample831.a,0.0001);
 moment346/=max(1.0,length(moment346));'''
# Original GLSL lines have no indentation.
old=old.replace('\n ','\n')
new='''float probeSupport91=clamp(momentSample831.a,0.0,1.0);
vec3 momentVector91=momentSample831.rgb;
float momentEnergy91=dot(max(light314.gba,vec3(0.0)),vec3(0.2126,0.7152,0.0722));
if(probeSupport91<0.98){
 vec4 secondary91=mix(texture2D(dirTex346,backTex316),texture2D(dirTex346,vec2(backTex316.x,(backUV316.y+0.5+${ny313.toFixed(1)}*min(backSlice316+1.0,${(nz313-1).toFixed(1)}))/${(ny313*nz313).toFixed(1)})),fract(backUV316.z));
 float secondarySupport91=clamp(secondary91.a,0.0,1.0);
 float relation91=1.0-smoothstep(0.035,0.22,abs(light314.r-front316.r));
 float recovery91=(1.0-probeSupport91)*secondarySupport91*relation91;
 directional316=mix(directional316,max(front316.gba,vec3(0.0)),recovery91);
 momentVector91=mix(momentVector91,secondary91.rgb,recovery91);
 momentEnergy91=mix(momentEnergy91,dot(max(front316.gba,vec3(0.0)),vec3(0.2126,0.7152,0.0722)),recovery91);
 probeSupport91=mix(probeSupport91,secondarySupport91,recovery91);
}
vec3 moment346=momentVector91/max(momentEnergy91,0.0001);
moment346/=max(1.0,length(moment346));'''
rep(old,new)
rep('0.80*smoothstep(0.0001,0.003,momentSample831.a)','0.80*smoothstep(0.0001,0.003,momentEnergy91)')
old='''float windowGate820=smoothstep(0.035,0.40,vis313);
vec3 ray313=vec3(0.0,1.64,-3.04)-roomPos281;
float dist313=max(dot(ray313,ray313),0.18);
vec3 dir313=ray313*inversesqrt(dist313);
float irradiance312=5.4*max((dot(wn312,dir313)+0.12)/1.12,0.0)*max(-dir313.z,0.0)/(dist313+1.25)*windowGate820;'''
new='''// Calibrated source radiance in the existing scene units, with an exact
// unobstructed rectangular cosine form factor and baked visibility/transmission.
// Separate from bounced GI; no direct light baked into the validity channel.
float aperture91=vis313>0.0005?roomWindowForm91(roomPos281,wn312):0.0;
float irradiance312=8.0*aperture91*vis313;'''
rep(old,new)
# Keep no extra fallback on valid dark probes, and cap recovery to a modest
# level dependent on same-side direct visibility; never multiply black texels
# or emissive color. The previous fully unsupported diffuse floor is retained.
rep('bounce312*mix(0.65,0.18*(1.0-smoothstep(0.015,0.12,lum329)),daylightReady832)',
    'bounce312*mix(0.65,min(0.65,0.18*(1.0-smoothstep(0.015,0.12,lum329))+0.24*(1.0-probeSupport91)*smoothstep(0.04,0.25,vis313)),daylightReady832)')
rep("priorKey+'|room840b3'","priorKey+'|room91-aperture-support'")
rep('version:"9.1-dev",stage:3','version:"9.1-dev",stage:4')
out.write_text(s)
print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
