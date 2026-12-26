"""TEST12 isolated material-only remainder, exact stage65 base.
Preserve existing TEST11 tagged profiles, material texture slots, source image
bytes, alpha/transport, all geometry and interactions. No new samplers.
"""
from pathlib import Path
import sys,hashlib,re
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes();s=raw.decode();orig=s
expected='f1243f5a4049ff1d887763c21cdfbdae00bec9a29e094279677c978bc79113ec'
if '--rebase' not in sys.argv[3:]: assert hashlib.sha256(raw).hexdigest()==expected
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
# Stable authored identities rather than color matching across unrelated room
# objects. Marker creation is metadata-only; no new material or geometry.
rep('leather.userData.roomPlainUpholstery=true;','leather.userData.roomRemainingTextile133="bedLeather";leather.userData.roomPlainUpholstery=true;')
rep('base418.userData.roomPlainUpholstery=true;','base418.userData.roomRemainingTextile133="bedBase";base418.userData.roomPlainUpholstery=true;')
rep('const bedSeam378=mat(0x51433d,.85);','const bedSeam378=mat(0x51433d,.85);bedSeam378.userData.roomRemainingTextile133="leatherSeam";')
rep('weltMat114=mat(0x48342b,.60);','weltMat114=mat(0x48342b,.60);weltMat114.userData.roomRemainingTextile133="leatherWelt";')
rep('const mattressEdge714=mat(0xc5bdb0,.94);','const mattressEdge714=mat(0xc5bdb0,.94);mattressEdge714.userData.roomRemainingTextile133="mattressBinding";')
rep("let m=mat([0x4c4a51,0x353942,0x88949e][k],.96);m.side=T.DoubleSide;mesh(g,m,0,0,0,rack);","let m=mat([0x4c4a51,0x353942,0x88949e][k],.96);m.userData.roomRemainingTextile133=['rackCotton','rackJersey','rackWoven'][k];m.side=T.DoubleSide;mesh(g,m,0,0,0,rack);")
rep("let m=k===1?mat(0x17171c,.95):mat(0xffffff,.95,0,k===0?'robe':'colorrobe');m.side=T.DoubleSide;","let m=k===1?mat(0x17171c,.95):mat(0xffffff,.95,0,k===0?'robe':'colorrobe');if(k===1)m.userData.roomRemainingTextile133='blackGarment';m.side=T.DoubleSide;")
rep("seatFabric=mat(0x77796a,.96), tubeDark=mat(0x343936,.38,.65);","seatFabric=mat(0x77796a,.96), tubeDark=mat(0x343936,.38,.65);seatFabric.userData.roomRemainingTextile133='chairUpholstery';")
rep("redCloth=mat(0x984f50,.96), cord=mat(0x171719,.85);","redCloth=mat(0x984f50,.96), cord=mat(0x171719,.85);redCloth.userData.roomRemainingTextile133='redCotton';")
rep("groundedFabric(-1.94,-2.08,.27,.15,.48,mat(0x803b43,.95),scene,redBase-.015,6);","const redFold133=mat(0x803b43,.95);redFold133.userData.roomRemainingTextile133='redCotton';groundedFabric(-1.94,-2.08,.27,.15,.48,redFold133,scene,redBase-.015,6);")
# The tulle's optical coverage stays exact. Keep quality toggle's captured
# restore amplitude consistent with the physically scaled base yarn relief.
rep('const curtainRelief611=curtain.bumpMap;const curtainScale611=curtain.bumpScale;','const curtainRelief611=curtain.bumpMap;const curtainScale611=.00012;curtain.bumpScale=curtainScale611;')
# Ensure the fastTransparency toggle never bypasses the relief slider.
rep('curtain.bumpScale=curtainScale611;curtain.needsUpdate=true;windowPane265.needsUpdate=true;','curtain.bumpScale=curtainScale611*gfx610.relief/100;curtain.needsUpdate=true;windowPane265.needsUpdate=true;')
# Expose only membership of existing optical registry, not new behavior.
rep('return {audit:()=>({materials:[...records].map(([m,kind])=>','return {has:m=>records.has(m),audit:()=>({materials:[...records].map(([m,kind])=>')
# Run after delayed hard profiles, but before existing transport preparation.
rep('applyHardMaterials129();prepareBounce294();','applyHardMaterials129();applyRemainingTextiles133();prepareBounce294();')
anchor='start277().catch(e=>{console.error(e);'
rep(anchor,r'''// TEST12 remainder: intentionally excludes all TEST11 material IDs, unrelated
// hard/optical surfaces, existing patterned coverings, and alpha transport.
const remainingTextiles133={applied:false,records:[],warnings:[]};
function applyRemainingTextiles133(){
 if(remainingTextiles133.applied)return;
 remainingTextiles133.applied=true;
 const profiles={
  bedLeather:{r:.53,env:.31,amp:.17,rou:.060,alb:.040,style:1,u:420,v:420},
  bedBase:{r:.79,env:.20,amp:.12,rou:.040,alb:.026,style:1,u:350,v:350},
  leatherSeam:{r:.82,env:.17,amp:0,rou:0,alb:0,style:0,u:1,v:1},
  leatherWelt:{r:.74,env:.20,amp:0,rou:0,alb:0,style:0,u:1,v:1},
  mattressBinding:{r:.91,env:.18,amp:0,rou:0,alb:0,style:0,u:1,v:1},
  rackCotton:{r:.87,env:.20,amp:.14,rou:.045,alb:.035,style:2,u:.28/.003,v:.72/.003},
  rackJersey:{r:.91,env:.18,amp:.15,rou:.040,alb:.028,style:3,u:.32/.003,v:.96/.004},
  rackWoven:{r:.84,env:.22,amp:.13,rou:.040,alb:.025,style:4,u:.35/.003,v:1.36/.003},
  blackGarment:{r:.87,env:.21,amp:.13,rou:.035,alb:.032,style:4,u:.32/.003,v:.95/.003},
  chairUpholstery:{r:.89,env:.19,amp:.19,rou:.050,alb:.038,style:3,u:.42/.004,v:.43/.004},
  redCotton:{r:.93,env:.17,amp:.15,rou:.038,alb:.030,style:3,u:.34/.004,v:.59/.004},
  tulle:{r:.96,env:null,amp:.050,rou:.020,alb:.010,style:5,u:2.84/.0025,v:2.57/.0025},
  stitchedThread:{r:.92,env:.14,amp:0,rou:0,alb:0,style:0,u:1,v:1}
 };
 const hard=new Set(hardMaterials129.materials.map(r=>r.id)), chosen=new Map();
 // Each exact material's actual complete mesh scope is recorded, including all
 // unnamed meshes and material-array slots. Refuse any old tagged material.
 scene.traverse(o=>{
  if(!o.isMesh)return;
  for(const m of Array.isArray(o.material)?o.material:[o.material]){
   if(!m?.isMeshStandardMaterial)continue;
   let key=m===curtain?'tulle':m.userData.roomRemainingTextile133;
   if(!key&&/^Wardrobe (denim stitched cuff|denim center stitched seam|trouser stitched side seam)$/.test(o.name))key='stitchedThread';
   if(!key||!profiles[key])continue;
   if(m.userData.roomTextileMaterial132||hard.has(m.id)||roomOptics132.has(m)||m.metalness>.05||(m.transparent&&m!==curtain)){
    remainingTextiles133.warnings.push({id:m.id,key,reason:'existing profile / non-textile guard'});continue;
   }
   if(!chosen.has(m))chosen.set(m,{key,objects:new Set()});
   chosen.get(m).objects.add(o);
  }
 });
 // Record old values and slot identities; albedo/alpha/geometry/transport
 // remain unchanged (fine surface shading only). No opacity or emission edits.
 const slots=['map','alphaMap','bumpMap','normalMap','roughnessMap','metalnessMap','aoMap','lightMap','emissiveMap'];
 for(const [m,a] of chosen){
  const p=profiles[a.key],oldR=m.roughness,oldEnv=roomMaterials278.get(m),oldBump=m.bumpScale,oldSlots=slots.map(k=>m[k]?.uuid||null),oldColor=m.color.toArray();
  m.roughness=p.r;
  if(p.env!==null){roomMaterials278.set(m,p.env);m.envMapIntensity=p.env*(envLevel278>=0?envLevel278:1);}
  // Preserve actual existing bump map, but prevent oversized duplicate relief.
  // Tulle fast mode still removes/restores the same original map.
  if(m.bumpMap){const scale=Math.min(Math.abs(gfxReliefBase610.get(m)??m.bumpScale),m===curtain?.00012:.00025);gfxReliefBase610.set(m,scale);m.bumpScale=scale*gfx610.relief/100;}
  if(p.amp>0){
   const old=m.onBeforeCompile,key=m.customProgramCacheKey(),q=textileMaterials132.quality;
   const ctrl=new T.Vector4(p.amp,p.rou,p.alb,p.style),uvScale=new T.Vector2(p.u/(p.style===5?Math.abs(m.alphaMap?.repeat.x??1)||1:1),p.v/(p.style===5?Math.abs(m.alphaMap?.repeat.y??1)||1:1));
   m.onBeforeCompile=function(sh,renderer){
    old.call(this,sh,renderer);
    if(sh.fragmentShader.includes('remainderWeave133'))return;
    if(p.style===1&&!sh.fragmentShader.includes('varying vec3 roomPos281;')){remainingTextiles133.warnings.push({id:m.id,key:a.key,reason:'missing world coordinate'});return;}
    sh.uniforms.remainderCtrl133={value:ctrl};sh.uniforms.remainderScale133={value:uvScale};sh.uniforms.remainderQuality133=q;
    // Fixed leather uses existing world-metre varying (UV seams irrelevant).
    // Movable cloth uses its authored local UV, never world/screen coordinates.
    const extra=p.style!==1&&p.style!==5;
    if(extra){sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\nvarying vec2 remainderUV133;').replace('#include <begin_vertex>','#include <begin_vertex>\nremainderUV133=uv;');}
    sh.fragmentShader='uniform vec4 remainderCtrl133;\nuniform vec2 remainderScale133;\nuniform float remainderQuality133;\n'+(extra?'varying vec2 remainderUV133;\n':'')+sh.fragmentShader;
    if(p.style===1){
     sh.fragmentShader=sh.fragmentShader.replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
      vec3 rp133=roomPos281*remainderScale133.x;
      // Fine irregular grain plus extremely gentle larger-scale leather
      // roughness mottling. Both disappear at unresolved pixel frequencies.
      float footprint133=max(length(dFdx(rp133)),length(dFdy(rp133)));
      float fade133=(1.0-smoothstep(.22,.62,footprint133))*remainderQuality133;
      float broadFade133=(1.0-smoothstep(.22,.62,footprint133*.12))*remainderQuality133;
      vec3 slope133=vec3(0.0);float remainderWeave133=0.0;
      if(broadFade133>.001){
       vec3 coarse=rp133*.12;
       float w=sin(dot(coarse,vec3(4.19,3.05,2.77))+.7*sin(dot(coarse,vec3(1.43,-2.39,3.83))));
       roughnessFactor=clamp(roughnessFactor+.032*broadFade133*w,.38,.94);
       diffuseColor.rgb*=1.0+.012*broadFade133*w;
      }
      if(fade133>.001){
       vec3 a133=vec3(3.83,1.71,4.27),b133=vec3(-2.87,4.61,1.93),c133=vec3(1.29,-3.11,4.97);
       float ax=dot(rp133,a133),bx=dot(rp133,b133),cx=dot(rp133,c133);
       float sa=sin(ax),sb=sin(bx),sc=sin(cx);
       remainderWeave133=.58*sa*sb+.28*sc+.14*sa;
       slope133=.58*(a133*cos(ax)*sb+b133*cos(bx)*sa)+.28*c133*cos(cx)+.14*a133*cos(ax);
       roughnessFactor=clamp(roughnessFactor+remainderCtrl133.y*fade133*remainderWeave133,.38,.94);
       diffuseColor.rgb*=1.0+remainderCtrl133.z*fade133*remainderWeave133;
      }`);
     sh.fragmentShader=sh.fragmentShader.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
      if(fade133>.001){
       vec3 slopeView133=mat3(viewMatrix)*slope133*.18;
       slopeView133-=normal*dot(slopeView133,normal);
       normal=normalize(normal+remainderCtrl133.x*fade133*slopeView133);
      }`);
    }else{
     // Use actual existing alpha-map UV for sheer cloth. No alpha changes,
     // no emission changes, and no detail in fastTransparency mode.
     const coord=p.style===5?'vAlphaMapUv':'remainderUV133';
     const pre=p.style===5?'#if defined(USE_ALPHAMAP) && defined(USE_BUMPMAP)\n':'';
     const end=p.style===5?'\n#endif':'';
     sh.fragmentShader=sh.fragmentShader.replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
      ${pre}
      vec2 uv133=${coord}*remainderScale133;
      vec2 dx133=dFdx(uv133),dy133=dFdy(uv133),fw133=abs(dx133)+abs(dy133);
      float fade133=(1.0-smoothstep(.20,.60,max(fw133.x,fw133.y)))*step(.000001,dot(dx133,dx133)+dot(dy133,dy133))*remainderQuality133;
      vec2 phase133=uv133*6.28318530718;
      float sx133=0.0,sy133=0.0,remainderWeave133=0.0;
      if(fade133>.001){
       if(remainderCtrl133.w>3.5&&remainderCtrl133.w<4.5)phase133.x+=.68*phase133.y;
       else if(remainderCtrl133.w>2.5&&remainderCtrl133.w<3.5)phase133+=.60*vec2(sin(phase133.y*.5),sin(phase133.x*.5));
       sx133=sin(phase133.x);sy133=sin(phase133.y);
       remainderWeave133=.65*sx133*sy133+.175*(sx133+sy133);
       roughnessFactor=clamp(roughnessFactor+remainderCtrl133.y*fade133*remainderWeave133,.72,.99);
       diffuseColor.rgb*=1.0+remainderCtrl133.z*fade133*remainderWeave133;
      }${end}`);
     sh.fragmentShader=sh.fragmentShader.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
      ${pre}
      vec3 pdx133=dFdx(-vViewPosition),pdy133=dFdy(-vViewPosition);
      if(fade133>.001){
       vec3 tx133=pdx133*dy133.y-pdy133*dx133.y,bx133=pdy133*dx133.x-pdx133*dy133.x;
       tx133-=normal*dot(tx133,normal);bx133-=normal*dot(bx133,normal);
       float tl133=dot(tx133,tx133),bl133=dot(bx133,bx133);
       if(min(tl133,bl133)>1e-12){
        float sg133=sign(dx133.x*dy133.y-dx133.y*dy133.x);
        vec3 n133=sg133*(tx133*inversesqrt(tl133)*cos(phase133.x)*(.55+.35*sy133)+bx133*inversesqrt(bl133)*cos(phase133.y)*(.55+.35*sx133));
        normal=normalize(normal+remainderCtrl133.x*fade133*n133);
       }
      }${end}`);
    }
   };
   m.customProgramCacheKey=()=>key+'|remaining-textile133:'+p.style;
  }
  m.userData.roomRemainingApplied133=a.key;m.needsUpdate=true;
  const objects=[...a.objects];
  remainingTextiles133.records.push({id:m.id,key:a.key,objects:objects.map(o=>o.name||o.geometry.type),meshIds:objects.map(o=>o.id),roughnessBefore:oldR,roughnessAfter:m.roughness,envBefore:oldEnv,envAfter:roomMaterials278.get(m),bumpBefore:oldBump,bumpAfter:m.bumpScale,colorUnchanged:m.color.toArray().every((v,i)=>v===oldColor[i]),slotsUnchanged:slots.every((k,i)=>(m[k]?.uuid||null)===oldSlots[i]),opacity:m.opacity,transparent:m.transparent,emissiveIntensity:m.emissiveIntensity,grainSlope:p.amp});
 }
 gfxTextures610();
}
window.roomRemainingTextiles133=()=>({applied:remainingTextiles133.applied,materials:remainingTextiles133.records,warnings:remainingTextiles133.warnings});
'''+anchor)
# No modifications to image bytes or transport key; parent invalidates release
# stage key normally after all material changes integrate.
assert re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',s)==re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',orig)
assert re.findall(r'version:"9\.1-dev",stage:\d+',s)==re.findall(r'version:"9\.1-dev",stage:\d+',orig)
assert 'uniform sampler2D remainder' not in s
dst.write_text(s)
print('remaining textile candidate',dst,hashlib.sha256(dst.read_bytes()).hexdigest())
