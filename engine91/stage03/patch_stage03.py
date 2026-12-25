"""Room 9.1 stage 03 experimental projection-aware PCF kernel.
Only applies to exact stage02; retains point shadows and original shader fallback.
"""
from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='246a757084350752e99db59a3b72394460d47ed2781740ac36ce10c846a0d948'
s=raw.decode()
anchor="import * as T from './three/build/three.module.js';"
assert s.count(anchor)==1
install=r'''
// 9.1 stage 03: subtexel-stable, depth-adaptive planar PCF.
// Keep the original point-light cube shader and all non-PCF branches.
function installShadowKernel91(T){
 const original=T.ShaderChunk.shadowmap_pars_fragment;
 const begin='#if defined( SHADOWMAP_TYPE_PCF )',finish='#elif defined( SHADOWMAP_TYPE_PCF_SOFT )';
 const start=original.indexOf(begin,original.indexOf('float getShadow('));
 const end=original.indexOf(finish,start);
 if(T.REVISION!=='160'||start<0||end<=start||!original.slice(start,end).includes('1.0 / 17.0'))return false;
 const kernel=`#if defined( SHADOWMAP_TYPE_PCF )
     // Four exact texel-center comparisons, bilinearly interpolated in comparison space.
     vec2 texel91=1.0/shadowMapSize;
     vec2 grid91=shadowCoord.xy*shadowMapSize-0.5;
     vec2 f91=fract(grid91),base91=(floor(grid91)+0.5)*texel91;
     vec4 weight91=vec4((1.0-f91.x)*(1.0-f91.y),f91.x*(1.0-f91.y),(1.0-f91.x)*f91.y,f91.x*f91.y);
     vec4 z91=vec4(
        unpackRGBAToDepth(texture2D(shadowMap,base91)),
        unpackRGBAToDepth(texture2D(shadowMap,base91+vec2(texel91.x,0.0))),
        unpackRGBAToDepth(texture2D(shadowMap,base91+vec2(0.0,texel91.y))),
        unpackRGBAToDepth(texture2D(shadowMap,base91+texel91)));
     vec4 lit91=step(vec4(shadowCoord.z),z91);
     float center91=dot(weight91,lit91);
     float rad91=clamp(shadowRadius,0.0,8.0);
     if(rad91<1.0){
       shadow=mix(texture2DCompare(shadowMap,shadowCoord.xy,shadowCoord.z),center91,rad91);
     }else{
       // Near-blocker confidence uses depth separation, not a screen-space dark overlay.
       // Normalized shadow depth is a conservative proxy for separation; do not call it PCSS.
       float blocker91=clamp(1.0-center91,0.0,1.0);
       float gap91=dot(weight91,max(vec4(shadowCoord.z)-z91,vec4(0.0)))/max(blocker91,0.00001);
       float near91=smoothstep(0.10,0.78,blocker91)*(1.0-smoothstep(0.0015,0.009,gap91));
       float blend91=(1.0-near91)*smoothstep(1.0,2.0,rad91);
       if(blend91>0.0001){
         vec2 uv91=shadowCoord.xy,r91=texel91*rad91;
         vec2 q91=r91*0.70710678;
         float ring91=(
           texture2DCompare(shadowMap,uv91+vec2(r91.x,0.0),shadowCoord.z)+
           texture2DCompare(shadowMap,uv91-vec2(r91.x,0.0),shadowCoord.z)+
           texture2DCompare(shadowMap,uv91+vec2(0.0,r91.y),shadowCoord.z)+
           texture2DCompare(shadowMap,uv91-vec2(0.0,r91.y),shadowCoord.z)+
           texture2DCompare(shadowMap,uv91+q91,shadowCoord.z)+
           texture2DCompare(shadowMap,uv91-q91,shadowCoord.z)+
           texture2DCompare(shadowMap,uv91+vec2(q91.x,-q91.y),shadowCoord.z)+
           texture2DCompare(shadowMap,uv91+vec2(-q91.x,q91.y),shadowCoord.z)) * 0.125;
         shadow=mix(center91,0.30*center91+0.70*ring91,blend91);
       }else shadow=center91;
     }
     shadow=clamp(shadow,0.0,1.0);
\t\t`;
 T.ShaderChunk.shadowmap_pars_fragment=original.slice(0,start)+kernel+original.slice(end);
 return true;
}
window.roomShadowKernel91=installShadowKernel91(T);
'''
s=s.replace(anchor,anchor+install)

# Fit sun/moon orthographic shadow projection to the unchanged model's known
# room envelope. Leave near/far and spotlight projection unchanged. Outer
# casters on the same light rays remain representable within the existing
# depth range; no receiver/caster geometry is edited.
fit_anchor="const lightingBase303=lighting278;"
assert s.count(fit_anchor)==1
fit=r"""
// 9.1: stable, conservative directional shadow receiver envelope, in light view.
// Room shell plus window recess and ceiling; guard band preserves boundary texels.
const shadowBounds91=new T.Box3(new T.Vector3(-2.70,-0.10,-3.22),new T.Vector3(2.70,2.88,3.12));
const shadowFitScratch91={eye:new T.Vector3(),target:new T.Vector3(),matrix:new T.Matrix4(),right:new T.Vector3(),up:new T.Vector3(),corner:new T.Vector3()};
function fitRoomDirectional91(light,bounds=shadowBounds91,tmp=shadowFitScratch91){
 if(!light.castShadow||!light.isDirectionalLight||!light.shadow.camera.isOrthographicCamera)return false;
 const camera=light.shadow.camera;
 light.getWorldPosition(tmp.eye);light.target.getWorldPosition(tmp.target);
 if(tmp.eye.distanceToSquared(tmp.target)<1e-8)return false;
 tmp.matrix.lookAt(tmp.eye,tmp.target,camera.up);
 tmp.right.setFromMatrixColumn(tmp.matrix,0);tmp.up.setFromMatrixColumn(tmp.matrix,1);
 let xmin=Infinity,xmax=-Infinity,ymin=Infinity,ymax=-Infinity;
 for(let i=0;i<8;i++){
  tmp.corner.set(i&1?bounds.max.x:bounds.min.x,i&2?bounds.max.y:bounds.min.y,i&4?bounds.max.z:bounds.min.z).sub(tmp.eye);
  const x=tmp.corner.dot(tmp.right),y=tmp.corner.dot(tmp.up);
  xmin=Math.min(xmin,x);xmax=Math.max(xmax,x);ymin=Math.min(ymin,y);ymax=Math.max(ymax,y);
 }
 // Quantize span and align center to shadow texels to limit shimmer.
 const quant=(a,b,n)=>{
  n=Math.max(128,n);
  const span=Math.ceil((b-a+0.20)*32)/32,texel=span/n,mid=Math.round((a+b)*0.5/texel)*texel,half=span*0.5;
  return [mid-half,mid+half];
 };
 const [left,right]=quant(xmin,xmax,light.shadow.mapSize.x),[bottom,top]=quant(ymin,ymax,light.shadow.mapSize.y);
 if(![left,right,bottom,top].every(Number.isFinite))return false;
 if(Math.max(Math.abs(camera.left-left),Math.abs(camera.right-right),Math.abs(camera.bottom-bottom),Math.abs(camera.top-top))<1e-6)return false;
 Object.assign(camera,{left,right,bottom,top});camera.updateProjectionMatrix();light.shadow.needsUpdate=true;
 return true;
}
"""
s=s.replace(fit_anchor,fit+fit_anchor,1)
fit_call="setShadowSource91(light,lampShadow816);"
assert s.count(fit_call)==1
s=s.replace(fit_call,fit_call+"\n fitRoomDirectional91(day);fitRoomDirectional91(moonLight371);",1)
s=s.replace('version:"9.1-dev",stage:2','version:"9.1-dev",stage:3',1)
out.write_text(s)
print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
