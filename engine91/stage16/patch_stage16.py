"""Stage16: seam-safe point-light depth-adaptive PCF, no extra shadow passes."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='f288e0cb5c231c66eb5af2131d0d1ee85537967ee870d5336310f30b14f11c83'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:15','version:"9.1-dev",stage:16')
rep('window.roomShadowKernel91=installShadowKernel91(T);','''window.roomShadowKernel91=installShadowKernel91(T);
// Fine lamp/point-light shadows also need subtexel stability. Retain the
// original non-PCF cube modes and all planar shadow code.
function installPointShadowKernel96(T){
 const original=T.ShaderChunk.shadowmap_pars_fragment;
 const begin=original.indexOf('float getPointShadow(');
 const condition='#if defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_PCF_SOFT ) || defined( SHADOWMAP_TYPE_VSM )';
 const pos=original.indexOf(condition,begin);
 if(T.REVISION!=='160'||begin<0||pos<begin||!original.slice(pos).includes('vec2 offset = vec2( - 1, 1 ) * shadowRadius * texelSize.y;'))return false;
 const kernel=`#if defined( SHADOWMAP_TYPE_PCF )
   float radius96=clamp(shadowRadius,0.0,8.0);
   vec2 uv96=cubeToUV(bd3D,texelSize.y);
   if(radius96<0.25)return texture2DCompare(shadowMap,uv96,dp);
   // Each cube face is one tile in Three's 4x2 packed layout. Clamp
   // bilinear taps to that face, so atlas neighbors cannot leak shadows.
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
   float gap96=dot(w96,max(vec4(dp)-z96,vec4(0.0)))/max(blockers96,.00001)*(shadowCameraFar-shadowCameraNear);
   // Preserve contact and thin blockers, widen for separated occluders.
   // Four center samples plus four ring samples, rather than nine wide taps.
   float spread96=blockers96<.0001?1.0:smoothstep(.018,.19,gap96);
   float blend96=.48*spread96*smoothstep(.75,2.0,radius96);
   if(blend96<.0001)return center96;
   vec3 tangent96=normalize(cross(abs(bd3D.y)<.9?vec3(0,1,0):vec3(1,0,0),bd3D));
   vec3 bitangent96=cross(bd3D,tangent96);
   float offset96=texelSize.y*radius96*.70710678;
   vec3 a96=(tangent96+bitangent96)*offset96,bv96=(tangent96-bitangent96)*offset96;
   float ring96=(texture2DCompare(shadowMap,cubeToUV(bd3D+a96,texelSize.y),dp)+texture2DCompare(shadowMap,cubeToUV(bd3D-a96,texelSize.y),dp)+texture2DCompare(shadowMap,cubeToUV(bd3D+bv96,texelSize.y),dp)+texture2DCompare(shadowMap,cubeToUV(bd3D-bv96,texelSize.y),dp))*.25;
   return clamp(mix(center96,ring96,blend96),0.0,1.0);
  #elif defined( SHADOWMAP_TYPE_PCF_SOFT ) || defined( SHADOWMAP_TYPE_VSM )`;
 T.ShaderChunk.shadowmap_pars_fragment=original.slice(0,pos)+kernel+original.slice(pos+condition.length);
 return true;
}
window.roomPointShadowKernel96=installPointShadowKernel96(T);''')
rep('light.shadow.bias=-.0003;light.shadow.normalBias=.008;','light.shadow.bias=-.0002;light.shadow.normalBias=.004;')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
