"""Geometry-driven curtain aperture transport correction. Exact integrated baseline."""
from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes()
assert '--rebase' in sys.argv[3:] or hashlib.sha256(raw).hexdigest()=='259e866eccebf7bb3a13f80f77a565a3b6e97dccfc1c6e86710cb89f4c0ff5e7'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b)
# Geometry-derived projected aperture area, sampling diffuse angular flux.
# Integrate the exact union of two opaque rectangles and overlap with porous
# tulle, rather than blacking out the room or dimming artificial sources.
a='const realVeilBounds98=new T.Box3();'
rep(a,a+r'''
const drapeBounds136=[new T.Box3(),new T.Box3()],drapeRest136=sideDrapes123.map(o=>new T.Box3().setFromBufferAttribute(o.geometry.attributes.position));
const drapeRect136=[{value:new T.Vector4()},{value:new T.Vector4()}],drapeZ136={value:new T.Vector2()};
const aperture136={raw:1,opaque:1,reference:null,ratio:1,field:null,key:'',updates:0,ratioUpdates:0};
const ingress136={value:1};
function apertureIntersection136(a,b){return [Math.max(a[0],b[0]),Math.max(a[1],b[1]),Math.min(a[2],b[2]),Math.min(a[3],b[3])];}
function apertureArea136(a){return Math.max(0,a[2]-a[0])*Math.max(0,a[3]-a[1]);}
function apertureUnion136(p,a,b){const x=apertureIntersection136(p,a),y=apertureIntersection136(p,b);return apertureArea136(x)+apertureArea136(y)-apertureArea136(apertureIntersection136(x,y));}
function apertureFlux136(rects,z,veil,zv,opacity,gather){
 let flux=0,opaque=0,weight=0;
 const panes=[-.88,0,.88].map(c=>[c-.335,.985,c+.335,2.315]);
 // Project each actual plane back onto the glass for 25 diffuse incidence
 // directions; integrate rectangular overlap exactly, including narrow gaps.
 const slopes=[-1.6,-.65,0,.65,1.6],widths=[1.15,.85,.65,.85,1.15];
 for(let i=0;i<5;i++)for(let j=0;j<5;j++){
  const u=slopes[i],v=slopes[j],c=1/Math.hypot(u,v,1),w=widths[i]*widths[j]*c**4;
  const shift=(q,h)=>[q[0]-u*(h+3.04),q[1]-v*(h+3.04),q[2]-u*(h+3.04),q[3]-v*(h+3.04)];
  const d0=shift(rects[0],z[0]),d1=shift(rects[1],z[1]),t=shift(veil,zv),tr=Math.pow(1-Math.min(.95,Math.max(0,opacity*.55))*(1-.18),gather/Math.max(.25,c));
  for(const p of panes){const area=apertureArea136(p),blocked=apertureUnion136(p,d0,d1),pt=apertureIntersection136(p,t),porous=Math.max(0,apertureArea136(pt)-apertureUnion136(pt,d0,d1));
   opaque+=w*Math.max(0,area-blocked);flux+=w*Math.max(0,area-blocked-(1-tr)*porous);weight+=w*area;}
 }
 return {raw:flux/weight,opaque:opaque/weight};
}
// Retain the old reflected field during curtain motion. Reweight only the
// existing *daylight* radiance and moment by measured incident aperture flux;
// real traced DDGI batches then overwrite these estimates normally. Never
// scale lamp/TV transport, probe confidence, or the visibility alpha.
function reweightOldDay136(){
 const cur=Math.max(.0001,aperture136.raw),old=aperture136.field;
 if(old===null){aperture136.field=cur;return;}
 if(Math.abs(Math.log(cur/old))<.007)return;
 const scale=cur/old;
 blendTarget360=null;
 for(let a=0;a<atlas313.length;a+=4)for(let k=0;k<3;k++){
  atlas313[a+1+k]=T.DataUtils.toHalfFloat(Math.min(16,Math.max(0,T.DataUtils.fromHalfFloat(atlas313[a+1+k])*scale)));
  dirData346[a+k]=T.DataUtils.toHalfFloat(T.MathUtils.clamp(T.DataUtils.fromHalfFloat(dirData346[a+k])*scale,-16,16));
 }
 visibility313.needsUpdate=dirUpload346.needsUpdate=true;
 aperture136.field=cur;aperture136.ratioUpdates++;
}
function updateDrapeIngress136(){
 for(let i=0;i<2;i++){
  const o=sideDrapes123[i];o.updateWorldMatrix(true,false);const b=drapeBounds136[i].copy(drapeRest136[i]).applyMatrix4(o.matrixWorld);
  drapeRect136[i].value.set(b.min.x,b.min.y,b.max.x,b.max.y);drapeZ136.value.setComponent(i,(b.min.z+b.max.z)*.5);
 }
 const rects=drapeRect136.map(r=>r.value.toArray()),zs=drapeZ136.value.toArray(),vr=directVeil98.rect.value.toArray(),vz=directVeil98.z.value,op=directVeil98.opacity.value,g=directVeil98.gather.value;
 const key=[...rects.flat(),...zs,...vr,vz,op,g].map(x=>Math.round(x*1000)).join(',');
 if(key!==aperture136.key){
  const next=apertureFlux136(rects,zs,vr,vz,op,g);
  aperture136.raw=next.raw;aperture136.opaque=next.opaque;
  if(aperture136.reference===null)aperture136.reference=Math.max(.0001,next.raw);
  aperture136.ratio=next.raw/aperture136.reference;ingress136.value=aperture136.ratio;aperture136.key=key;aperture136.updates++;
 }
 reweightOldDay136();updateCurtain551();
}
window.roomCurtainTransport136=()=>({raw:aperture136.raw,opaque:aperture136.opaque,reference:aperture136.reference,ratio:aperture136.ratio,field:aperture136.field,updates:aperture136.updates,ratioUpdates:aperture136.ratioUpdates,rects:drapeRect136.map(x=>x.value.toArray()),z:drapeZ136.value.toArray(),veil:directVeil98.rect.value.toArray(),tulle:cloth.scale.x,source:{day:day.intensity,lamp:light.intensity,tv:spatial281.tv.value},visibility:curtainCache551?.opaque136??null});
''')
rep('directVeil98.gather.value=Math.min(3,1/Math.max(.23,Math.abs(cloth.scale.x)));}','directVeil98.gather.value=Math.min(3,1/Math.max(.23,Math.abs(cloth.scale.x)));updateDrapeIngress136();}')
# Shader per-ray opaque geometry mask, before tulle early return.
rep('uniform float veilPlane98,veilOpacity98,veilGather98;','''uniform float veilPlane98,veilOpacity98,veilGather98,roomIngress136;
uniform vec4 drapeRectA136,drapeRectB136;uniform vec2 drapePlane136;
float roomDrapeRay136(vec3 p,vec3 d,float t,vec4 rect,float z){
 float k=(z-p.z)/d.z;
 if(k<=0.0||k>=t)return 1.0;
 vec2 q=p.xy+k*d.xy;
 vec2 a=q-rect.xy,b=rect.zw-q;
 float margin=min(min(a.x,a.y),min(b.x,b.y));
 return 1.0-smoothstep(-.004,.004,margin);
}''')
rep('if(inside<=0.0001)return 0.0;\n if(p.z<=veilPlane98','if(inside<=0.0001)return 0.0;\n inside*=roomDrapeRay136(p,towardSource,t,drapeRectA136,drapePlane136.x)*roomDrapeRay136(p,towardSource,t,drapeRectB136,drapePlane136.y);\n if(inside<=0.0001)return 0.0;\n if(p.z<=veilPlane98')
rep('shader.uniforms.veilGather98=directVeil98.gather;','shader.uniforms.veilGather98=directVeil98.gather;shader.uniforms.drapeRectA136=drapeRect136[0];shader.uniforms.drapeRectB136=drapeRect136[1];shader.uniforms.drapePlane136=drapeZ136;shader.uniforms.roomIngress136=ingress136;')
# Ensure actual current geometry is measured before lighting fallback evaluation.
rep('lightingBase303(dt,initial);\n updateDirectVeil98();','updateDirectVeil98();\n lightingBase303(dt,initial);')
# All non-ray daylight approximations derive source flux; artificial isolated.
rep('*(skyIndex===2?.18:1)*(1-bakedBounce89),lampEnergy=', '*(skyIndex===2?.18:1)*(1-bakedBounce89)*ingress136.value,lampEnergy=')
rep('*(skyIndex===2?.25:1)*(1-bakedBounce89);bounceIncident294','*(skyIndex===2?.25:1)*(1-bakedBounce89)*ingress136.value;bounceIncident294')
rep('(.0003+.285*daylight)*(1-.85*night)+.17*lamp','(.0003+.285*daylight*ingress136.value)*(1-.85*night)+.17*lamp')
rep('hemiBase[i]*(.003+.70*diffuseDay831-.38*d*daylightBalance611+.07*neutralDay58*(1-.35*bakedDay59))','hemiBase[i]*(.003+ingress136.value*(.70*diffuseDay831-.38*d*daylightBalance611+.07*neutralDay58*(1-.35*bakedDay59)))')
rep('diffuse303.intensity=.001+.55*diffuseDay831-.24*d*daylightBalance611+.14*provisionalDay88+.055*neutralDay58*(1-.35*bakedDay59)+.13*lampEffective824','diffuse303.intensity=.001+ingress136.value*(.55*diffuseDay831-.24*d*daylightBalance611+.14*provisionalDay88+.055*neutralDay58*(1-.35*bakedDay59))+.13*lampEffective824')
rep('windowFill266.intensity= .085*diffuseDay831*(1-.25*daylightBalance611);','windowFill266.intensity= .085*diffuseDay831*(1-.25*daylightBalance611)*ingress136.value;')
rep('bounce312*escape111*mix(0.65,','bounce312*roomIngress136*escape111*mix(0.65,')
# Visibility endpoints retain exact BVH-traced geometry; during opaque drape
# motion only, use ratio of surviving aperture to old field's source coverage.
rep('curtainCache551={closed,open,last:-1};','curtainCache551={closed,open,last:-1,opaque136:aperture136.opaque};')
rep('curtainCache551={closed:day349,open:open349,last:-1};','curtainCache551={closed:day349,open:open349,last:-1,opaque136:aperture136.opaque};')
rep('if(f===c.last)return;c.last=f;//','const dr=T.MathUtils.clamp(aperture136.opaque/Math.max(.0001,c.opaque136??aperture136.opaque),0,4);if(f===c.last&&Math.abs(dr-(c.lastDrape136??-1))<.006)return;c.last=f;c.lastDrape136=dr;//')
rep('const v=f===0?c.closed[i]:f===1?c.open[i]:T.DataUtils.toHalfFloat(T.MathUtils.lerp(c.closedFloat[i],c.openFloat[i],f));','const v=T.DataUtils.toHalfFloat(Math.min(1,Math.max(0,T.MathUtils.lerp(c.closedFloat[i],c.openFloat[i],f)*dr)));')
# Transactional rollback must restore field's energy coordinate and cache.
rep('function snapshotGI36(full){return {day:','function snapshotGI36(full){return {ingressField136:aperture136.field,curtain136:curtainCache551,day:')
rep('function restoreGI36(b){[blendTarget360,','function restoreGI36(b){aperture136.field=b.ingressField136;curtainCache551=b.curtain136;if(curtainCache551)curtainCache551.last=-1;[blendTarget360,')
# A newly traced day target already incorporates actual curtain transmission.
# Record current flux at cache/target acceptance, before subsequent motions.
rep('blendTarget360={atlas,dir,start:now,','aperture136.field=Math.max(.0001,aperture136.raw);blendTarget360={atlas,dir,start:now,')
# Solar diffuse bounce field follows its own exact traced geometry; while a
# prior field is retained, normalize its source to current physical ingress.
rep('Object.assign(a,{key,worker:null,pending:false,last:-Infinity});','Object.assign(a,{key,worker:null,pending:false,last:-Infinity,sourceIngress136:Math.max(.0001,aperture136.raw)});')
rep('a.dir=new T.Vector3(...dir);a.readyKey=key;','a.dir=new T.Vector3(...dir);a.readyKey=key;a.fieldIngress136=a.sourceIngress136;')
rep('day.intensity*similarity*(ready?1:.72)','day.intensity*similarity*(ready?1:.72*Math.min(4,aperture136.raw/Math.max(.0001,a.fieldIngress136??aperture136.raw)))')
# Exact existing seed must not be accepted with changed transport/fallback.
rep('grouped-geometry92-stage75-realism-physics|','grouped-geometry92-stage75-realism-curtain136|')
dst.write_text(s)
print(hashlib.sha256(dst.read_bytes()).hexdigest())
