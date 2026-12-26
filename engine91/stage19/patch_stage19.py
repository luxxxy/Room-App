"""Stage19: reuse opaque depth on literally unchanged view/geometry, including instance state."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='8481f642362abb12d6785e8352ec957efb820bee88700300bcd0b1ea3a857ccf'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:18','version:"9.1-dev",stage:19')
rep('let depthLastUse63=performance.now();','''let depthLastUse63=performance.now(),depthCache99=null,depthLastView99=null;
const depthFrustum99=new T.Frustum(),depthProjection99=new T.Matrix4();
const depthStats99={hits:0,misses:0};
function depthReject99(o){const m=o.material;return !o.isMesh||o===mirror284||o===tvReflect292||displayMirrors516.includes(o)||(Array.isArray(m)?m.some(v=>v&&((v.visible===false&&o.children.length===0)||v.transparent||v.depthWrite===false||v.alphaTest>0)):m&&((m.visible===false&&o.children.length===0)||m.transparent||m.depthWrite===false||m.alphaTest>0));}
function depthStatesEqual99(a,b){if(!a||!b||a.length!==b.length)return false;for(let i=0;i<a.length;i++)if(a[i]!==b[i])return false;return true;}
function depthView99(w,h){camera.updateMatrixWorld(true);return [w,h,reflectionRevision91,camera.layers.mask,...camera.matrixWorld.elements,...camera.projectionMatrix.elements];}
function depthSnapshot99(w,h,check=true){
 // The depth-only view depends on opaque mesh transforms and actual vertex
 // buffers, not light strength. Do not rely on the approximate GI state key.
 camera.updateMatrixWorld(true);scene.updateMatrixWorld(true);
 const key=depthView99(w,h),excluded=[];let safe=check;
 if(check)depthFrustum99.setFromProjectionMatrix(depthProjection99.multiplyMatrices(camera.projectionMatrix,camera.matrixWorldInverse));
 scene.traverseVisible(o=>{if(!(o.isMesh||o.isPoints||o.isLine))return;
  if(depthReject99(o)){excluded.push(o);return;}
  if(!check||!o.layers.test(camera.layers)||(o.frustumCulled&&!depthFrustum99.intersectsObject(o)))return;
  const g=o.geometry;if(!g?.attributes.position){safe=false;return;}
  if(o.isSkinnedMesh||o.isBatchedMesh||g.attributes.position.isInterleavedBufferAttribute||Object.keys(g.morphAttributes).length||o.customDepthMaterial||o.onBeforeRender!==T.Object3D.prototype.onBeforeRender){safe=false;}
  key.push(o.id,g.id,g.attributes.position,g.attributes.position.version,g.index,g.index?.version??-1,g.drawRange.start,g.drawRange.count,o.layers.mask,...o.matrixWorld.elements);
  for(const a of g.groups)key.push(a.start,a.count,a.materialIndex);
  if(o.isInstancedMesh)key.push(o.count,o.instanceMatrix,o.instanceMatrix.version);
 });return {key,excluded,safe};
}
window.roomDepthCache99=()=>({...depthStats99,valid:!!depthCache99});''')
rep('function releaseDepth43(){volumeU365.depth368.value=null;','function releaseDepth43(){depthCache99=null;depthLastView99=null;volumeU365.depth368.value=null;')
rep('window.roomDepthPass89={calls:0,excluded:0};','window.roomDepthPass89={calls:0,excluded:0,cached:false};')
rep('if(depthTarget368.width!==w||depthTarget368.height!==h)depthTarget368.setSize(w,h);','if(depthTarget368.width!==w||depthTarget368.height!==h){depthCache99=null;depthTarget368.setSize(w,h);}')
rep('  const hidden=[],oldOverride=scene.overrideMaterial,oldBackground89=scene.background,oldTarget=r.getRenderTarget(),oldShadow=r.shadowMap.enabled,oldNeeds=r.shadowMap.needsUpdate,oldAuto30=r.shadowMap.autoUpdate;','''  const view99=depthView99(w,h),stable99=depthStatesEqual99(depthLastView99,view99);depthLastView99=view99;
  const snap99=depthSnapshot99(w,h,stable99);
  const reuse99=snap99.safe&&depthCache99?.target===depthTarget368&&depthStatesEqual99(depthCache99.key,snap99.key);
  if(reuse99){depthStats99.hits++;window.roomDepthPass89.cached=true;window.roomDepthPass89.excluded=snap99.excluded.length;}
  else{depthStats99.misses++;depthCache99=null;
  const hidden=[],oldOverride=scene.overrideMaterial,oldBackground89=scene.background,oldTarget=r.getRenderTarget(),oldShadow=r.shadowMap.enabled,oldNeeds=r.shadowMap.needsUpdate,oldAuto30=r.shadowMap.autoUpdate;''')
rep('   scene.traverseVisible(o=>{if(o.visible&&(o.isMesh||o.isPoints||o.isLine)){const m=o.material;if(!o.isMesh||o===mirror284||o===tvReflect292||displayMirrors516.includes(o)||(Array.isArray(m)?m.some(v=>v&&((v.visible===false&&o.children.length===0)||v.transparent||v.depthWrite===false||v.alphaTest>0)):m&&((m.visible===false&&o.children.length===0)||m.transparent||m.depthWrite===false||m.alphaTest>0))){hidden.push(o);o.visible=false;}}});','   for(const o of snap99.excluded){hidden.push(o);o.visible=false;}')
rep('   horizonReady831=true;u.depth368.value=depthTarget368.depthTexture;u.screen368.value.copy(size);camera.getWorldDirection(u.forward368.value);u.depthOn368.value=1;volumeM365.depthTest=false;','   if(snap99.safe)depthCache99={target:depthTarget368,key:snap99.key};')
rep('  finally{for(const o of hidden)o.visible=true;scene.overrideMaterial=oldOverride;scene.background=oldBackground89;r.setRenderTarget(oldTarget);r.shadowMap.enabled=oldShadow;r.shadowMap.autoUpdate=oldAuto30;r.shadowMap.needsUpdate=oldNeeds;}','''  finally{for(const o of hidden)o.visible=true;scene.overrideMaterial=oldOverride;scene.background=oldBackground89;r.setRenderTarget(oldTarget);r.shadowMap.enabled=oldShadow;r.shadowMap.autoUpdate=oldAuto30;r.shadowMap.needsUpdate=oldNeeds;}}
  if(depthTarget368){horizonReady831=true;u.depth368.value=depthTarget368.depthTexture;u.screen368.value.copy(size);camera.getWorldDirection(u.forward368.value);u.depthOn368.value=1;volumeM365.depthTest=false;}''')
# Context restoration invalidates target object even before next snapshot.
rep('depthTarget368=null;wetTarget369=null;hdrTarget840=null;wetU369','depthCache99=null;depthLastView99=null;depthTarget368=null;wetTarget369=null;hdrTarget840=null;wetU369')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
