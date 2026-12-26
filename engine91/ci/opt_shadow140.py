"""Exact algebraic packed-depth shadow optimization on R138, no radius change."""
from pathlib import Path
import hashlib,sys
BASE='5dd523f69f065aa0954ff319316d59432aedaf285624e1af2eb8f81b4bc6d915'
a,b=map(Path,sys.argv[1:]);raw=a.read_bytes();assert hashlib.sha256(raw).hexdigest()==BASE
s=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b)
a=s.index(' const helpers=`float roomShadowBilinear138')
b=s.index(' // cubeToUV is declared',a)
old=s[a:b]
new=""" const helpers=`// R140: exact comparison samples, integer addressing on WebGL2.
 float roomDepth140(sampler2D sm,vec2 texel,ivec2 p,ivec2 low,ivec2 high){
    #if __VERSION__ >= 300
    return unpackRGBAToDepth(texelFetch(sm,clamp(p,low,high),0));
    #else
    return unpackRGBAToDepth(texture2D(sm,(clamp(vec2(p),vec2(low),vec2(high))+.5)*texel));
    #endif
 }
 vec4 roomFour140(sampler2D sm,vec2 texel,ivec2 p,ivec2 low,ivec2 high){
    return vec4(roomDepth140(sm,texel,p,low,high),
      roomDepth140(sm,texel,p+ivec2(1,0),low,high),
      roomDepth140(sm,texel,p+ivec2(0,1),low,high),
      roomDepth140(sm,texel,p+ivec2(1,1),low,high));
 }
 float roomCompareFour140(vec4 z,vec2 f,float depth){
    vec4 w=vec4((1.0-f.x)*(1.0-f.y),f.x*(1.0-f.y),(1.0-f.x)*f.y,f.x*f.y);
    return dot(w,step(vec4(depth),z));
 }
 float roomShadowBilinear138(sampler2D sm,vec2 uv,float depth,vec2 texel,vec2 low,vec2 high){
    vec2 grid=uv/texel-0.5;
    ivec2 p=ivec2(floor(grid)),lo=ivec2(floor(low/texel)),hi=ivec2(floor(high/texel));
    return roomCompareFour140(roomFour140(sm,texel,p,lo,hi),fract(grid),depth);
 }
 // An off-axis footprint within one texel overlaps a centre footprint.
 // Reuse only the exact same texel, not an assumed lit/shaded neighborhood.
 float roomReuseDepth140(sampler2D sm,vec2 texel,ivec2 p,ivec2 low,ivec2 high,ivec2 center,vec4 z){
    ivec2 d=p-center;
    if(d.x==0){if(d.y==0)return z.x;if(d.y==1)return z.z;}
    if(d.x==1){if(d.y==0)return z.y;if(d.y==1)return z.w;}
    return roomDepth140(sm,texel,p,low,high);
 }
 float roomReuseBilinear140(sampler2D sm,vec2 uv,float depth,vec2 texel,vec2 low,vec2 high,ivec2 center,vec4 cz){
    vec2 grid=uv/texel-.5;ivec2 p=ivec2(floor(grid)),lo=ivec2(floor(low/texel)),hi=ivec2(floor(high/texel));
    vec4 z=vec4(roomReuseDepth140(sm,texel,p,lo,hi,center,cz),
      roomReuseDepth140(sm,texel,p+ivec2(1,0),lo,hi,center,cz),
      roomReuseDepth140(sm,texel,p+ivec2(0,1),lo,hi,center,cz),
      roomReuseDepth140(sm,texel,p+ivec2(1,1),lo,hi,center,cz));
    return roomCompareFour140(z,fract(grid),depth);
 }
 float roomRingPlanar140(sampler2D sm,vec2 uv,float depth,vec2 texel,vec2 lo,vec2 hi,ivec2 center,vec4 z,bool reuse){
    return reuse?roomReuseBilinear140(sm,uv,depth,texel,lo,hi,center,z):roomShadowBilinear138(sm,uv,depth,texel,lo,hi);
 }
 float roomCubeTap138(sampler2D sm,vec3 direction,float depth,vec2 texel,vec2 faceSize){
    vec2 uv=cubeToUV(direction,texel.y);
    vec2 tile=floor(uv*vec2(4.0,2.0));
    vec2 grid=uv/texel-.5;
    ivec2 low=ivec2(tile*faceSize),high=ivec2((tile+1.0)*faceSize)-ivec2(1);
    return roomCompareFour140(roomFour140(sm,texel,ivec2(floor(grid)),low,high),fract(grid),depth);
 }
 `;
"""
# Exact old helper from R138.
rep(old,new)
# Replace direct four-tap centre; nearest source mapping and compare unchanged.
rep("""     vec4 z91=vec4(
        unpackRGBAToDepth(texture2D(shadowMap,base91)),
        unpackRGBAToDepth(texture2D(shadowMap,base91+vec2(texel91.x,0.0))),
        unpackRGBAToDepth(texture2D(shadowMap,base91+vec2(0.0,texel91.y))),
        unpackRGBAToDepth(texture2D(shadowMap,base91+texel91)));""",
"""     ivec2 center140=ivec2(floor(grid91));
     vec4 z91=roomFour140(shadowMap,texel91,center140,ivec2(0),ivec2(shadowMapSize)-ivec2(1));""")
rep('     if(shadowRadius<0.0){\n       float search138=',"""     if(shadowRadius<0.0&&-shadowRadius*max(shadowCoord.z,0.0)<=.65){
       // The nearest possible blocker cannot enlarge the filter at all.
       // Identical centre result without the four unnecessary search reads.
       rad91=0.0;
     }else if(shadowRadius<0.0){
       float search138=""")
rep("""       float edge138=(roomShadowBilinear138(shadowMap,uv+q,shadowCoord.z,texel91,lo138,hi138)+
         roomShadowBilinear138(shadowMap,uv-q,shadowCoord.z,texel91,lo138,hi138)+
         roomShadowBilinear138(shadowMap,uv+vec2(q.x,-q.y),shadowCoord.z,texel91,lo138,hi138)+
         roomShadowBilinear138(shadowMap,uv+vec2(-q.x,q.y),shadowCoord.z,texel91,lo138,hi138))*.25;""",
"""       bool reuse140=rad91<=1.41421356;
       float edge138=(roomRingPlanar140(shadowMap,uv+q,shadowCoord.z,texel91,lo138,hi138,center140,z91,reuse140)+
         roomRingPlanar140(shadowMap,uv-q,shadowCoord.z,texel91,lo138,hi138,center140,z91,reuse140)+
         roomRingPlanar140(shadowMap,uv+vec2(q.x,-q.y),shadowCoord.z,texel91,lo138,hi138,center140,z91,reuse140)+
         roomRingPlanar140(shadowMap,uv+vec2(-q.x,q.y),shadowCoord.z,texel91,lo138,hi138,center140,z91,reuse140))*.25;""")
rep("""   vec4 z96=vec4(unpackRGBAToDepth(texture2D(shadowMap,clamp(b96,lo96,hi96))),
                 unpackRGBAToDepth(texture2D(shadowMap,clamp(b96+vec2(texelSize.x,0.0),lo96,hi96))),
                 unpackRGBAToDepth(texture2D(shadowMap,clamp(b96+vec2(0.0,texelSize.y),lo96,hi96))),
                 unpackRGBAToDepth(texture2D(shadowMap,clamp(b96+texelSize,lo96,hi96))));""",
"""   ivec2 cubeLow140=ivec2(tile96*shadowMapSize),cubeHigh140=ivec2((tile96+1.0)*shadowMapSize)-ivec2(1);
   vec4 z96=roomFour140(shadowMap,texelSize,ivec2(floor(grid96)),cubeLow140,cubeHigh140);""")
# No extra sampler, geometry, settings, physical radius or ring sample positions.
b=Path(sys.argv[2]);assert not b.exists();b.write_text(s);print(hashlib.sha256(b.read_bytes()).hexdigest())
