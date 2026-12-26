"""Guarded post-stage78 renderer-only physical radius/continuous PCF experiment."""
from pathlib import Path
import hashlib,sys
BASE='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220'
a,b=map(Path,sys.argv[1:]);raw=a.read_bytes();assert hashlib.sha256(raw).hexdigest()==BASE
s=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b)
helper="""// R138: continuous comparisons for packed RGBA depths. Interpolate the
// binary comparison, not packed normalized depth. Each tap remains local to
// its real atlas tile. There are no extra texture samplers or random seeds.
function installContinuousShadow138(T){
 const c=T.ShaderChunk.shadowmap_pars_fragment,marker='float getShadow( sampler2D shadowMap';
 const k=c.indexOf(marker);
 if(T.REVISION!=='160'||k<0)throw Error('Shadow R138 chunk guard failed');
 const helpers=`float roomShadowBilinear138(sampler2D sm,vec2 uv,float depth,vec2 texel,vec2 low,vec2 high){
    vec2 grid=uv/texel-0.5,f=fract(grid),base=(floor(grid)+0.5)*texel;
    vec4 z=vec4(unpackRGBAToDepth(texture2D(sm,clamp(base,low,high))),
      unpackRGBAToDepth(texture2D(sm,clamp(base+vec2(texel.x,0.0),low,high))),
      unpackRGBAToDepth(texture2D(sm,clamp(base+vec2(0.0,texel.y),low,high))),
      unpackRGBAToDepth(texture2D(sm,clamp(base+texel,low,high))));
    vec4 w=vec4((1.0-f.x)*(1.0-f.y),f.x*(1.0-f.y),(1.0-f.x)*f.y,f.x*f.y);
    return dot(w,step(vec4(depth),z));
 }
 float roomCubeTap138(sampler2D sm,vec3 direction,float depth,vec2 texel,vec2 faceSize){
    vec2 uv=cubeToUV(direction,texel.y);
    vec2 tile=floor(uv*vec2(4.0,2.0));
    vec2 low=(tile*faceSize+0.5)*texel,high=((tile+1.0)*faceSize-0.5)*texel;
    return roomShadowBilinear138(sm,uv,depth,texel,low,high);
 }
 `;
 // cubeToUV is declared after getShadow in Three r160. Forward declaration
 // preserves GLSL ordering without copying any projection logic.
 T.ShaderChunk.shadowmap_pars_fragment=c.slice(0,k)+'vec2 cubeToUV( vec3 v, float texelSizeY );\\n'+helpers+c.slice(k);
 return true;
}
window.roomContinuousShadow138=installContinuousShadow138(T);
"""
rep('window.roomPointShadowKernel96=installPointShadowKernel96(T);','window.roomPointShadowKernel96=installPointShadowKernel96(T);\n'+helper)
# Recover physical blocker separation for an orthographic shadow,
# encoded by negative per-light radius slope (texels per normalized depth).
a=s.index('     float rad91=clamp(shadowRadius,0.0,8.0);')
b=s.index('     shadow=clamp(shadow,0.0,1.0);',a)
old=s[a:b]
new="""     float rad91=clamp(abs(shadowRadius),0.0,12.0);
     float blocker91=clamp(1.0-center91,0.0,1.0);
     float gapSum138=dot(weight91,max(vec4(shadowCoord.z)-z91,vec4(0.0)));
     vec2 lo138=texel91*0.5,hi138=vec2(1.0)-lo138;
     // Negative slope identifies a fitted orthographic angular emitter.
     // Probe nearby real blocker depths even on the lit side of an edge.
     if(shadowRadius<0.0){
       float search138=clamp(-shadowRadius*0.14,1.0,8.0);
       for(int i138=0;i138<4;i138++){
         vec2 axis138=i138==0?vec2(1,0):i138==1?vec2(-1,0):i138==2?vec2(0,1):vec2(0,-1);
         float d138=unpackRGBAToDepth(texture2D(shadowMap,clamp(shadowCoord.xy+axis138*texel91*search138,lo138,hi138)));
         float blocked138=step(d138+0.00015,shadowCoord.z);
         blocker91+=blocked138*.25;gapSum138+=max(shadowCoord.z-d138,0.0)*blocked138*.25;
       }
       rad91=clamp((-shadowRadius)*gapSum138/max(blocker91,0.00001),0.0,12.0);
     }else{
       float gap138=gapSum138/max(blocker91,0.00001);
       float near138=smoothstep(.10,.78,blocker91)*(1.0-smoothstep(.0015,.009,gap138));
       rad91*=mix(1.0,.55,near138);
     }
     // Center bilinear is the pixel-resolution limit at physical contact.
     // Four symmetric off-axis *bilinear comparison* taps, no stochastic noise.
     float mix138=smoothstep(.65,1.6,rad91);
     if(mix138>.0001){
       vec2 uv=shadowCoord.xy,q=texel91*rad91*.70710678;
       float edge138=(roomShadowBilinear138(shadowMap,uv+q,shadowCoord.z,texel91,lo138,hi138)+
         roomShadowBilinear138(shadowMap,uv-q,shadowCoord.z,texel91,lo138,hi138)+
         roomShadowBilinear138(shadowMap,uv+vec2(q.x,-q.y),shadowCoord.z,texel91,lo138,hi138)+
         roomShadowBilinear138(shadowMap,uv+vec2(-q.x,q.y),shadowCoord.z,texel91,lo138,hi138))*.25;
       shadow=mix(center91,center91*.35+edge138*.65,mix138);
     }else shadow=center91;
"""
rep(old,new)
a=s.index('   float radius96=clamp(shadowRadius,0.0,8.0);')
b=s.index('  #elif defined( SHADOWMAP_TYPE_PCF_SOFT )',a)
old=s[a:b]
new="""   float radius96=clamp(abs(shadowRadius),0.0,12.0);
   vec2 uv96=cubeToUV(bd3D,texelSize.y);
   vec2 tile96=floor(uv96*vec2(4.0,2.0));
   vec2 lo96=(tile96*shadowMapSize+0.5)*texelSize,hi96=((tile96+1.0)*shadowMapSize-0.5)*texelSize;
   vec2 grid96=uv96/texelSize-0.5,f96=fract(grid96),b96=(floor(grid96)+0.5)*texelSize;
   vec4 w96=vec4((1.0-f96.x)*(1.0-f96.y),f96.x*(1.0-f96.y),(1.0-f96.x)*f96.y,f96.x*f96.y);
   vec4 z96=vec4(unpackRGBAToDepth(texture2D(shadowMap,clamp(b96,lo96,hi96))),
                 unpackRGBAToDepth(texture2D(shadowMap,clamp(b96+vec2(texelSize.x,0.0),lo96,hi96))),
                 unpackRGBAToDepth(texture2D(shadowMap,clamp(b96+vec2(0.0,texelSize.y),lo96,hi96))),
                 unpackRGBAToDepth(texture2D(shadowMap,clamp(b96+texelSize,lo96,hi96))));
   float center96=dot(w96,step(vec4(dp),z96));
   float blockers96=clamp(1.0-center96,0.0,1.0);
   float sum96=dot(w96,z96*(vec4(1.0)-step(vec4(dp),z96)));
   vec3 tangent96=normalize(cross(abs(bd3D.y)<.9?vec3(0,1,0):vec3(1,0,0),bd3D));
   vec3 bitangent96=cross(bd3D,tangent96);
   if(shadowRadius<0.0){
     // A negative radius is the finite emitter radius in scene metres.
     // Cube depth is linear world distance. Search and filtering use angular
     // offsets, never unrelated texels in adjacent packed faces.
     float receiver138=max(length(lightToPosition),.001),emitter138=-shadowRadius;
     float search138=clamp(emitter138/receiver138*.25,texelSize.y,texelSize.y*12.0);
     for(int i138=0;i138<4;i138++){
       vec3 axis138=i138==0?tangent96:i138==1?-tangent96:i138==2?bitangent96:-bitangent96;
       float depth138=unpackRGBAToDepth(texture2D(shadowMap,cubeToUV(bd3D+axis138*search138,texelSize.y)));
       float b138=step(depth138+.00015,dp)*.25;blockers96+=b138;sum96+=b138*depth138;
     }
     float block138=shadowCameraNear+(shadowCameraFar-shadowCameraNear)*sum96/max(blockers96,.00001);
     float angular138=emitter138*max(receiver138-block138,0.0)/max(block138*receiver138,.001);
     radius96=blockers96>.00001?clamp(angular138/texelSize.y,0.0,12.0):0.0;
   }else{
     float block138=shadowCameraNear+(shadowCameraFar-shadowCameraNear)*sum96/max(blockers96,.00001);
     float gap138=max(length(lightToPosition)-block138,0.0);
     radius96*=blockers96<.00001?1.0:mix(.55,1.0,smoothstep(.018,.19,gap138));
   }
   float blend96=smoothstep(.65,1.6,radius96)*.65;
   if(blend96<.0001)return center96;
   float offset96=texelSize.y*radius96*.70710678;
   vec3 a96=(tangent96+bitangent96)*offset96,bv96=(tangent96-bitangent96)*offset96;
   float ring96=(roomCubeTap138(shadowMap,bd3D+a96,dp,texelSize,shadowMapSize)+roomCubeTap138(shadowMap,bd3D-a96,dp,texelSize,shadowMapSize)+roomCubeTap138(shadowMap,bd3D+bv96,dp,texelSize,shadowMapSize)+roomCubeTap138(shadowMap,bd3D-bv96,dp,texelSize,shadowMapSize))*.25;
   return clamp(mix(center96,ring96,blend96),0.0,1.0);
"""
rep(old,new)
# Helpers must be available to getShadow and getPointShadow from compilation,
# but are inserted after both installers change the original chunks at JS load.
rep(' light.shadow.radius=shadowRadius825(light,3,512);',' light.shadow.radius=-.24*Math.max(0,gfx610.softShadow/100); // effective emissive ring radius in model metres')
rep(' day.shadow.radius=shadowRadius825(day,2.8,1536);',' day.shadow.radius=directionalShadowSlope138(day,0.00465);')
rep(' moonLight371.shadow.radius=shadowRadius825(moonLight371,2,1024);',' moonLight371.shadow.radius=directionalShadowSlope138(moonLight371,0.00436);')
# Width and depth of the actual fitted ortho light camera, not fixed pixels.
rep('function shadowRadius825(l,base,reference){','''function directionalShadowSlope138(l,angularRadius){
 const c=l.shadow.camera,extent=Math.max(.001,Math.min(c.right-c.left,c.top-c.bottom));
 return -Math.tan(angularRadius)*Math.max(0,c.far-c.near)*l.shadow.mapSize.x/extent*Math.max(0,gfx610.softShadow/100);
}
function shadowRadius825(l,base,reference){''')
# Delete obsolete post-install hook that was searching removed PCF code.
a=s.index('// 3.54: bounded receiver-depth-dependent PCF for directional and spot shadows.')
b=s.index('// 3.67: exterior precipitation',a)
rep(s[a:b], '// R138 uses one guarded comparison-space PCF path; no legacy post-hook.\n\n')
b=Path(sys.argv[2]);assert not b.exists();b.write_text(s);print(hashlib.sha256(b.read_bytes()).hexdigest())
