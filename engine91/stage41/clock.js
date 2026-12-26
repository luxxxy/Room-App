// One diffuse bounce in the rigid dresser assembly. Unit intensity, linear RGB.
// Receiver attributes travel with the dresser even in mirrored/instanced passes.
const clockReceivers91=new Set([tube105,cap105,band105,...dresser.children.filter(o=>
 o.isMesh&&!o.isInstancedMesh&&(([clockGlass326,clockBody326,clockBezel326].includes(o.material)&&o.position.z>=0&&o.position.y<.99)||['Dresser scalloped lace runner','Dresser black power bank','Dresser adhesive tape'].includes(o.name)))]);
const clockFlux91={value:new T.Color(0)};
function updateClockReturn91(){
 const l=clockLight324;
 clockFlux91.value.copy(l.color).multiplyScalar(l.visible?Math.max(0,l.intensity):0);
}
function clockPatches91(root,l){
 root.updateWorldMatrix(true,true);
 const origin=l.getWorldPosition(new T.Vector3()),axis=l.target.getWorldPosition(new T.Vector3()).sub(origin).normalize();
 const frame=root.getWorldQuaternion(new T.Quaternion());
 const rotation=frame.clone().multiply(new T.Quaternion().setFromUnitVectors(new T.Vector3(0,0,1),axis.applyQuaternion(frame.invert())));
 const objects=[];
 root.traverseVisible(o=>{
  if(!o.isMesh||o.material?.transparent||o.material?.visible===false)return;
  const box=new T.Box3().setFromObject(o);
  if(box.distanceToPoint(origin)<l.distance)objects.push({o,box});
 });
 const ray=new T.Raycaster(),end=new T.Vector3(),hits=[];
 function trace(p,d,far){
  ray.set(p,d);ray.near=.0001;ray.far=far;
  hits.length=0;
  for(const {o,box} of objects){
   if(!box.containsPoint(p)&&(!ray.ray.intersectBox(box,end)||end.distanceToSquared(p)>far*far))continue;
   o.raycast(ray,hits);
  }
  let first=null;
  for(const h of hits)if(!first||h.distance<first.distance)first=h;
  return first;
 }
 const patches=[],N=48,outer=Math.cos(l.angle),inner=Math.cos(l.angle*(1-l.penumbra));
 // Uniform solid-angle quadrature. dA*cos/r^2 = dOmega at the first hit.
 for(let i=0;i<N;i++){
  const z=1-(1-outer)*(i+.5)/N,r=Math.sqrt(1-z*z),a=i*2.399963229728653;
  const d=new T.Vector3(r*Math.cos(a),r*Math.sin(a),z).applyQuaternion(rotation);
  const h=trace(origin,d,l.distance);
  if(!h||!h.face||h.object.isInstancedMesh)continue;
  const m=Array.isArray(h.object.material)?h.object.material[h.face.materialIndex]:h.object.material;
  if(!m?.isMeshStandardMaterial)continue;
  const n=h.face.normal.clone().applyNormalMatrix(new T.Matrix3().getNormalMatrix(h.object.matrixWorld));
  if(n.dot(d)>=0)continue;
  const cone=inner>outer?T.MathUtils.smoothstep(z,outer,inner):1;
  const cutoff=(1-(h.distance/l.distance)**4)**2;
  const power=cone*cutoff*h.distance**2/Math.max(h.distance**l.decay,.01)*2*Math.PI*(1-outer)/N;
  const rho=m.color.clone().multiplyScalar(1-m.metalness);
  patches.push({p:h.point.clone().addScaledVector(n,.0002),n,rho,power});
 }
 return {patches,trace};
}
function clockTransfer91(o,field){
 const g=o.geometry,{position,normal}=g.attributes,values=new Float32Array(position.count*3);
 const mat=new T.Matrix3().getNormalMatrix(o.matrixWorld),p=new T.Vector3(),n=new T.Vector3(),d=new T.Vector3(),memo=new Map();
 for(let j=0;j<position.count;j++){
  p.fromBufferAttribute(position,j).applyMatrix4(o.matrixWorld);
  n.fromBufferAttribute(normal,j).applyNormalMatrix(mat);
  const key=[p.x,p.y,p.z,n.x,n.y,n.z].join(',');
  if(memo.has(key)){values.copyWithin(j*3,memo.get(key),memo.get(key)+3);continue;}
  memo.set(key,j*3);
  p.addScaledVector(n,.0002);
  for(const q of field.patches){
   d.subVectors(p,q.p);
   const dist=d.length();
   if(dist<.0005)continue;
   d.multiplyScalar(1/dist);
   const c=Math.max(0,d.dot(q.n))*Math.max(0,-d.dot(n));
   if(!c||field.trace(q.p,d,dist-.0001))continue;
   // Two Lambertian BRDFs. Bound the solid angle of a finite patch at close range.
   const gain=q.power*c/(Math.PI**2*Math.max(dist*dist,.0001));
   values[j*3]+=q.rho.r*gain;values[j*3+1]+=q.rho.g*gain;values[j*3+2]+=q.rho.b*gain;
  }
 }
 return values;
}
function installClockReturn91(){
 const field=clockPatches91(dresser,clockLight324);
 updateClockReturn91();
 const installed=new Set(),audit=[];
 for(const o of clockReceivers91){
  const ms=(Array.isArray(o.material)?o.material:[o.material]).filter(m=>m?.isMeshStandardMaterial);
  if(!o.parent||!ms.length||!o.geometry?.attributes?.normal)continue;
  const values=clockTransfer91(o,field);
  let peak=0,nonzero=0;for(const v of values){peak=Math.max(peak,v);if(v>1e-10)nonzero++;}
  audit.push({name:o.name||ms[0].name||'clockPart',vertices:values.length/3,peak,nonzero});
  o.geometry=o.geometry.clone();
  o.geometry.setAttribute('clockReturn91',new T.BufferAttribute(values,3));
  for(const m of ms){
  if(installed.has(m))continue;
  installed.add(m);
  // Shared clock screws/keys have no transfer attribute.
  m.defaultAttributeValues={...m.defaultAttributeValues,clockReturn91:[0,0,0]};
  const prior=m.onBeforeCompile,key=m.customProgramCacheKey();
  m.onBeforeCompile=function(s,r){
   prior.call(this,s,r);
   const anchor='reflectedLight.indirectDiffuse*=worldContact108(roomPos281,wn312);';
   if(!s.fragmentShader.includes(anchor))return;
   s.uniforms.clockFlux91=clockFlux91;
   s.vertexShader='attribute vec3 clockReturn91; varying vec3 vClock91;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvClock91=clockReturn91;');
   s.fragmentShader='uniform vec3 clockFlux91; varying vec3 vClock91;\n'+s.fragmentShader.replace(anchor,'reflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*clockFlux91*vClock91;\n'+anchor);
  };
  m.customProgramCacheKey=()=>key+'|clock-return91';
  m.needsUpdate=true;
  }
 }
 window.roomClockReturn91=()=>({patches:field.patches.length,receivers:audit,flux:clockFlux91.value.toArray(),actualColor:clockLight324.color.toArray(),actualIntensity:clockLight324.intensity});
}
