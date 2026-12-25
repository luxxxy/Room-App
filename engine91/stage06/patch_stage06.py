"""Room 9.1 stage 06: evidence-driven reflection budget; cabinet quality intact.
Exact stage05 only. No changes to scene geometry, texture sources or main LOD.
"""
from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='efdc30016c372a114e05c45967ecfe7cb539dcb5605dc400868f154280b5e4b9'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
# Actual prior CI found 2,064 reflected draws / 2.05M triangles vs
# 535 main-scene draws / 0.583M triangles at cabinet view. Preserve the
# chosen cabinet target size; auxiliary matte ceiling and inactive TV
# reflection targets are lower resolution, not the primary mirror.
rep('function gfxApply610(){envLevel278=-1;',
    'let reflectionRevision91=0;\nfunction gfxApply610(){reflectionRevision91++;envLevel278=-1;')
rep('const samples=Math.min(gfx610.mirrorMSAA,r.capabilities.maxSamples||0);',
    'const samples=Math.min(gfx610.mirrorMSAA,r.capabilities.maxSamples||0,ref===mirror284?0:ref===tvReflect292?2:Infinity);')
rep('const n=Math.max(128,Math.min(gfx610.mirrorSize,r.capabilities.maxTextureSize));const h=ref===tvReflect292?Math.max(128,Math.round(n*.58)):n;',
    '''const requested91=gfx610.mirrorSize;
const n=Math.max(128,Math.min(ref===mirror284?Math.min(512,Math.round(requested91*.5)):ref===tvReflect292?Math.min(768,Math.round(requested91*.75)):requested91,r.capabilities.maxTextureSize));
const h=ref===tvReflect292?Math.max(128,Math.round(n*.58)):n;''')
# Primary cabinet mirrors still synchronize textures/matrices every frame.
# Refresh after target recreation, context restore or a renderer setting change.
rep('if(!g.source||(g.frame!==frame&&due89)){','if(!g.source||g.rev91!==reflectionRevision91||(g.frame!==frame&&due89)){')
rep('g.source=this;g.frame=frame;g.updated=performance.now();','g.source=this;g.frame=frame;g.rev91=reflectionRevision91;g.updated=performance.now();')
# Aux-only cadence: default ceiling low reflect mix; TV standby smaller. A
# user selecting uncapped (0) bypasses auxiliary rate limits.
old='''for(const ref of [mirror284,tvReflect292,...displayMirrors516]){
 const render701=ref.onBeforeRender;let last701=-Infinity,lastFrame45=-1;
 ref.onBeforeRender=function(...args){const renderer=args[0],sc=args[1],now=performance.now();
  if((renderer.getRenderTarget()!==null&&renderer.getRenderTarget()!==hdrTarget840)||sc.overrideMaterial)return;
  if(lastFrame45===mirrorFrame534)return;
  // Limit expensive planar passes even while the camera moves. Cabinet panes
  // must still run their shared texture/matrix synchronization every frame.
  if(!displayMirrors516.includes(ref)&&gfx610.mirrorRate&&now-last701<1000/gfx610.mirrorRate)return;
  render701.apply(this,args);last701=now;lastFrame45=mirrorFrame534;
 };
}'''
new='''// 9.1: rate-limit minor reflections separately from primary cabinet mirrors.
function auxiliaryReflectionDue91(kind,rate,now,state,cameraMatrix,projectionMatrix,sceneKey,revision){
 if(!state.camera||state.revision!==revision||rate===0)return true;
 const moved=cameraMatrix.some((v,i)=>Math.abs(v-state.camera[i])>0.0025)||projectionMatrix.some((v,i)=>Math.abs(v-state.projection[i])>0.0005);
 const changed=sceneKey!==state.scene;
 const base=1000/Math.max(1,rate);
 const interval=Math.max(base,kind==='ceiling'?(moved||changed?160:450):(moved||changed?100:300));
 return now-state.time>=interval;
}
for(const ref of [mirror284,tvReflect292,...displayMirrors516]){
 const render701=ref.onBeforeRender;let lastFrame45=-1;const state91={time:-Infinity,revision:-1};
 ref.onBeforeRender=function(...args){const renderer=args[0],sc=args[1],cam=args[2],now=performance.now();
  if((renderer.getRenderTarget()!==null&&renderer.getRenderTarget()!==hdrTarget840)||sc.overrideMaterial)return;
  if(lastFrame45===mirrorFrame534)return;
  const primary=displayMirrors516.includes(ref);
  if(!primary){
   const key=groups523.stateFrame89===mirrorFrame534?groups523.state89:(groups523.stateFrame89=mirrorFrame534,groups523.state89=state348());
   if(!auxiliaryReflectionDue91(ref===mirror284?'ceiling':'tv',Number(gfx610.mirrorRate)||0,now,state91,cam.matrixWorld.elements,cam.projectionMatrix.elements,key,reflectionRevision91))return;
   state91.camera=Array.from(cam.matrixWorld.elements);state91.projection=Array.from(cam.projectionMatrix.elements);state91.scene=key;state91.revision=reflectionRevision91;state91.time=now;
  }
  render701.apply(this,args);lastFrame45=mirrorFrame534;
 };
}'''
rep(old.replace("\n  ","\n "),new)
# Recovery must not sample a disposed or context-lost target.
rep("r.domElement.addEventListener('webglcontextrestored',()=>{gpuHealth42.restored++;",
    "r.domElement.addEventListener('webglcontextrestored',()=>{gpuHealth42.restored++;reflectionRevision91++;")
# Reflected geometry LOD uses the virtual camera's actual projection and target
# height. Restore every prior geometry in finally, including main-view LOD.
anchor='function endLOD389(){for(const e of activeLOD850)if(e.o.geometry===e.alt)e.o.geometry=e.g;activeLOD850.length=0;}'
extra=r'''
// 9.1: temporary reflection-only LOD, not camera main-view LOD or CPU geometry.
const reflectionScratch91={center:new T.Vector3(),scale:new T.Vector3()};
function reflectionLOD91(entries,virtualCamera,targetHeight,limit,fn,tmp=reflectionScratch91){
 if(!(limit>0)||!virtualCamera.isPerspectiveCamera||targetHeight<=0)return fn();
 const focal=Math.abs(virtualCamera.projectionMatrix.elements[5])*targetHeight*.5;
 const saved=[];
 try{
  for(const e of entries){
   const previous=e.o.geometry;if(previous!==e.g&&previous!==e.alt)continue;
   let visible=true;for(let p=e.o;p;p=p.parent)if(!p.visible){visible=false;break;}if(!visible)continue;
   const b=e.g.boundingSphere;if(!b)continue;
   tmp.center.copy(b.center).applyMatrix4(e.o.matrixWorld).applyMatrix4(virtualCamera.matrixWorldInverse);
   tmp.scale.setFromMatrixScale(e.o.matrixWorld);
   const radius=b.radius*Math.max(tmp.scale.x,tmp.scale.y,tmp.scale.z),depth=-tmp.center.z;
   const pixels=radius*focal/Math.max(.01,depth-radius);
   const wanted=depth>radius+.15&&pixels<limit?e.alt:e.g;
   if(previous!==wanted){saved.push([e.o,previous]);e.o.geometry=wanted;}
  }
  return fn();
 }finally{for(const [o,g] of saved)o.geometry=g;}
}
let reflectionScope91=null;
const renderWithReflectionLOD91=r.render;
r.render=function(sc,cam,...args){
 const target=r.getRenderTarget();
 if(reflectionScope91&&sc===scene&&cam!==camera&&target){
  const stats=window.roomReflectionLOD91??=( {passes:0,ceiling:0,tv:0,cabinet:0} );
  stats.passes++;stats[reflectionScope91]++;
  return reflectionLOD91(lod389,cam,target.height,gfx610.lod,()=>renderWithReflectionLOD91.call(this,sc,cam,...args));
 }
 return renderWithReflectionLOD91.call(this,sc,cam,...args);
};
'''
rep(anchor,anchor+extra)
rep('refs860.forEach((o,i)=>{o.onBeforeRender=busy348?noopRender63:function(...args){const oldScope=shadowScope894;shadowScope894=false;try{return measurePass894("planarReflection",()=>hooks860[i].apply(this,args));}finally{shadowScope894=oldScope;}};});',
    '''window.roomReflectionLOD91={passes:0,ceiling:0,tv:0,cabinet:0};
 refs860.forEach((o,i)=>{o.onBeforeRender=busy348?noopRender63:function(...args){const oldScope=shadowScope894,oldReflection=reflectionScope91;shadowScope894=false;reflectionScope91=o===mirror284?'ceiling':o===tvReflect292?'tv':'cabinet';try{return measurePass894("planarReflection",()=>hooks860[i].apply(this,args));}finally{shadowScope894=oldScope;reflectionScope91=oldReflection;}};});''')
rep('version:"9.1-dev",stage:5','version:"9.1-dev",stage:6')
out.write_text(s)
print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
