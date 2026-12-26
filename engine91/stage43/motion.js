// Sparse, reversible preview. Never promotes a revision to a cache hit.
const preview118=new Map(),previewArt118=new Map(),motionBounds118=new WeakMap(),stats118=window.roomMotion118={revision:0,passes:0,samples:0,lit:0,blocked:0,cells:0,artificial:0,artificialCells:0};
function clearMotion118(){
 if(!preview118.size&&!previewArt118.size)return;
 for(const [a,s] of preview118){atlas313.set(s.rgb,a+1);dirData346.set(s.dir,a);}
 for(const [a,s] of previewArt118){lampData374.set(s.lamp,a);tvData376.set(s.tv,a);}
 if(previewArt118.size)lampTex374.needsUpdate=tvTex376.needsUpdate=true;
 preview118.clear();previewArt118.clear();stats118.cells=0;stats118.artificialCells=0;visibility313.needsUpdate=dirTex346.needsUpdate=true;
}
function motion118(t){
 const m=motion118,s=stats118;
 if(t-(m.poll??-Infinity)<(frameAvg840>45?250:frameAvg840>33?150:90))return;
 m.poll=t;
 const start=performance.now(),geo=state348(),key=daylightState832(geo);
 if(m.geo!==geo){
  if(m.geo!==undefined){m.change=t;s.revision++;}
  m.geo=geo;
 }
 if(key===fullState357){clearMotion118();return;}
 if(!s.revision||busy348||blendTarget360||daylightReady832.value<.5||t-m.change>2800)return;
 try{
  // Use world matrices from this frame, including children of moving roots.
  scene.updateMatrixWorld(true);
  const region=contactMotionRegion114(geo),veil350=veilTransportBounds91(cloth),veilZ350=(veil350.min.z+veil350.max.z)*.5;
  const valid=a=>a?.isMeshStandardMaterial&&a.visible&&!a.transparent&&a!==windowPane265&&!(a.userData.displayCrystal&&a.transmission>0);
  const caster=new T.Raycaster(),normal=new T.Matrix3(),hits=[],objects=[],end=new T.Vector3(),dynamic=new Set(contactObjects114());
  function gather(o){
   if(!o.visible||o===yard269)return;
   if(o.isMesh&&o.geometry?.attributes.position&&(Array.isArray(o.material)?o.material.some(valid):valid(o.material))){
    let movable=false;for(let q=o;q;q=q.parent)if(dynamic.has(q)){movable=true;break;}
    let box=motionBounds118.get(o);
    if(!box||movable){if(o.isInstancedMesh){if(!o.boundingBox)o.computeBoundingBox();box=o.boundingBox.clone().applyMatrix4(o.matrixWorld);}else{if(!o.geometry.boundingBox)o.geometry.computeBoundingBox();box=o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld);}if(!movable)motionBounds118.set(o,box);}
    if(!box.isEmpty())objects.push({o,box});
   }
   for(const c of o.children)gather(c);
  }
  gather(scene);
  function ray320(p,d,max,shade=false){
   caster.ray.origin.fromArray(p);caster.ray.direction.fromArray(d);caster.near=.002;caster.far=max;
   let best=null;
   for(const {o,box} of objects){
    if(!box.containsPoint(caster.ray.origin)&&(!caster.ray.intersectBox(box,end)||end.distanceToSquared(caster.ray.origin)>caster.far*caster.far))continue;
    hits.length=0;o.raycast(caster,hits);
    for(const h of hits){
     const a=Array.isArray(o.material)?o.material[h.face.materialIndex]:o.material;
     if(!valid(a)||h.distance>=caster.far)continue;
     if(!shade)return true;
     caster.far=h.distance;
     let world=o.matrixWorld;
     if(o.isInstancedMesh){world=new T.Matrix4();o.getMatrixAt(h.instanceId,world);world.premultiply(o.matrixWorld);}
     const n=h.face.normal.clone().applyNormalMatrix(normal.getNormalMatrix(world));
     if(n.dot(caster.ray.direction)>0)n.negate();
     best={t:h.distance,n:n.toArray(),mat:a.color.toArray().map(c=>Math.min(.92,c*(1-a.metalness)))};
    }
   }
   return best;
  }
  /*HELPERS*/
  const min=[-2.5,0,-3.04],span=[5,2.65,5.9];
  const unit=x=>x-Math.floor(x);
  for(let i=0;i<(frameAvg840>33?1:2);i++){
   // Alternate swept-region and room samples. Never restart on revision.
   const j=++s.samples,local=region&&j%2,art=(j%3===0)&&(lampReady374.value>.5||tvReady840.value>.5),dims=art?[lx611,ly611,lz611]:[nx313,ny313,nz313];
   let a=0;
   const p=dims.map((n,k)=>{
    let u=unit(j*[.754877666,.569840291,.438447187][k]);
    if(local){
     const lo=Math.max(0,(region.lo[k]-min[k]-.35)/span[k]),hi=Math.min(1,(region.hi[k]-min[k]+.35)/span[k]);
     u=lo+(hi-lo)*u;
    }
    const q=T.MathUtils.clamp(Math.round(u*(n-1)),1,n-2);
    a+=4*q*[1,dims[0],dims[0]*dims[1]][k];return min[k]+span[k]*q/(n-1);
   });
   const y=2*unit(j*.618033989)-1,radius=Math.sqrt(1-y*y),phi=6.283185307*unit(j*.414213562);
   const d=[radius*Math.cos(phi),y,radius*Math.sin(phi)],hit=trace317(p,d),h=hit.h;
   const n=hit.n||[0,1,2].map(k=>k===hit.axis?hit.sign:0);
   if(art){
    const from=h.map((q,k)=>q+n[k]*.012),theta=unit(j*.61803398875)*2*Math.PI,rad=.24+(unit(j*.41421356237)-.5)*.14;
    const lamps=[Math.cos(theta)*rad,2.35,Math.sin(theta)*rad],screen=[2.30,1.78+(unit(j*.754877666)-.5)*.45,.02+(unit(j*.569840291)-.5)*.75];
    const sample=(q,isTV)=>{const v=q.map((v,k)=>v-from[k]),dist=Math.hypot(...v),cos=Math.max(0,v.reduce((sum,v,k)=>sum+v*n[k],0)/Math.max(.001,dist));if(cos<=0||dist<=.001||!visible321(from,q))return 0;return isTV?cos*Math.max(0,v[0]/dist)/(Math.PI*(dist*dist+.3375/Math.PI)):cos*(.45+1.10*Math.max(0,v[1]/dist))/(Math.PI*(dist*dist+.0784));};
    const gain=sample(lamps,false),gainTV=sample(screen,true);
    if(![gain,gainTV,...hit.mat].every(Number.isFinite))break;
    if(!previewArt118.has(a))previewArt118.set(a,{lamp:lampData374.slice(a,a+4),tv:tvData376.slice(a,a+4)});
    for(let k=0;k<3;k++){
     lampData374[a+k]=T.DataUtils.toHalfFloat(T.MathUtils.lerp(T.DataUtils.fromHalfFloat(lampData374[a+k]),Math.min(2,Math.max(0,gain*hit.mat[k])),.08));
     tvData376[a+k]=T.DataUtils.toHalfFloat(T.MathUtils.lerp(T.DataUtils.fromHalfFloat(tvData376[a+k]),Math.min(2,Math.max(0,gainTV*hit.mat[k])),.08));
    }
    s.artificial++;if(performance.now()-start>=2)break;continue;
   }
   const w=windowSample95(unit(j*.732050808),unit(j*.31662479));
   const v=w.map((q,k)=>q-h[k]),len=Math.hypot(...v),o=h.map((q,k)=>q+n[k]*.008);
   let g=0;
   if(len>.001&&v[2]<0&&(hit.geometry||hit.axis!==2||hit.sign!==1||!windowContains95(h))){
    const cos=Math.max(0,v.reduce((z,q,k)=>z+q*n[k],0)/len);
    if(cos>0){
     if(windowVisible95(o,w))g=2.6733*cos*(-v[2])*transmission350(o,w)/(Math.PI*len**3);
     else s.blocked++;
    }
   }
   if(!Number.isFinite(g)||!hit.mat.every(Number.isFinite))break;
   if(g>0)s.lit++;
   if(!preview118.has(a))preview118.set(a,{rgb:atlas313.slice(a+1,a+4),dir:dirData346.slice(a,a+4)});
   const rgb=hit.mat.map(c=>c*Math.min(g,.25)),lum=.2126*rgb[0]+.7152*rgb[1]+.0722*rgb[2];
   const mix=(h,x)=>T.DataUtils.toHalfFloat(T.MathUtils.lerp(T.DataUtils.fromHalfFloat(h),x,.08));
   for(let k=0;k<3;k++){
    atlas313[a+1+k]=mix(atlas313[a+1+k],rgb[k]);
    dirData346[a+k]=mix(dirData346[a+k],lum*d[k]);
   }
   if(performance.now()-start>=2)break;
  }
  visibility313.needsUpdate=dirTex346.needsUpdate=true;
  if(previewArt118.size)lampTex374.needsUpdate=tvTex376.needsUpdate=true;
  s.cells=preview118.size;s.artificialCells=previewArt118.size;s.passes++;s.published=s.revision;s.lastMs=performance.now()-start;s.at=t;
 }catch(e){clearMotion118();s.error=String(e);}
}
