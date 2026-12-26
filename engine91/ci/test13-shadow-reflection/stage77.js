// Only replace the fan timer request. Geometry, source and recovery paths win.
function fanShadow77(){
 const full=()=>{r.shadowMap.needsUpdate=true;};
 if(r.shadowMap.needsUpdate||!loop.shadowCache812||r.shadowMap.type!==T.PCFShadowMap)return full();
 try{
  rotor.updateWorldMatrix(true,true);
  const parent=rotor.parent.matrixWorld, pose=[...parent.elements,...rotor.position.toArray(),...rotor.scale.toArray()];
  if(rotor.children.length!==3||!pose.every(Number.isFinite))return full();
  // Enclose every blade throughout its rotation, including the last captured pose.
  let radius=0;
  for(const blade of rotor.children){
   const g=blade.geometry,p=g?.attributes.position;
   if(!blade.isMesh||blade.isInstancedMesh||blade.isSkinnedMesh||blade.children.length||
      !p||!p.count||blade.customDepthMaterial||blade.material?.displacementMap||
      blade.material?.isShaderMaterial||g.morphAttributes.position)return full();
   if(!g.boundingSphere)g.computeBoundingSphere();
   const s=g.boundingSphere.clone().applyMatrix4(blade.matrix);
   radius=Math.max(radius,s.center.length()+s.radius);
   pose.push(blade.id,g.id,p.version,...blade.matrix.elements);
  }
  const swept=new T.Box3(new T.Vector3(),new T.Vector3())
    .expandByScalar(radius*Math.max(...rotor.scale.toArray().map(Math.abs))+.002)
    .translate(rotor.position).applyMatrix4(parent);
  const old=loop.fanPose77;
  loop.fanPose77=pose;
  if(!old||!Number.isFinite(radius)||radius<=0||pose.some((x,i)=>x!==old[i]||!Number.isFinite(x)))return full();
  const dirty=[];
  for(const l of loop.shadowCache812){
   if(!l.castShadow)continue;
   const sh=l.shadow;
   if(!sh?.map||sh.autoUpdate||sh.needsUpdate||!l.isSpotLight){dirty.push(l);continue;}
   // Test the frustum of the actual cached map. Any independently dirty map
   // remains dirty. Never infer absence from the player's viewport.
   const f=sh.getFrustum();
   if(f.planes.length!==6||!f.planes.every(p=>Number.isFinite(p.constant)&&
       Math.abs(p.normal.lengthSq()-1)<1e-5))return full();
   if(f.intersectsBox(swept))dirty.push(l);
  }
  for(const l of dirty)l.shadow.needsUpdate=true;
 }catch{return full();}
}
