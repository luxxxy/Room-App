"""TEST11 scoped textile material update, stage59 guarded, no raw image bytes.
The exact furniture positions, geometry, interactions and GI shader path stay
unchanged. Add a bounded UV-space analytic weave to PBR shading (no samplers).
"""
from pathlib import Path
import sys,hashlib,re
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes();s=raw.decode();original=s
expected='e9a737cba8893907cdf21dac1ebc756cdffdb9ff0bb979cf6c5ab7afe734dc43'
assert hashlib.sha256(raw).hexdigest()==expected
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
# Preserve the actual beige floral pillow and pale paisley bed linen; remove
# low-frequency photographed folds/exposure, not intentional pigments.
rep('''   let target,retain;
   if(kind==='pillow'){
    // Brown botanical leaves remain brown; only broad low-frequency shadow is lifted.
    const chroma=Math.max(0,a[i]-a[i+2]);const signal=Math.max(-28,Math.min(31,l-local));
    target=199+.63*(l-mean)+.22*signal-.16*chroma;retain=.72;
   }else if(kind==='knit'){target=172+.20*(l-mean)+.74*Math.max(-31,Math.min(36,l-local));retain=.16;}
   else{
    // Linen has pale paisley, unlike the dark photographic creases. Keep print
    // contrast bounded while the real mesh provides the large folds and occlusion.
    target=211+.13*(local-mean)+.75*Math.max(-17,Math.min(24,l-local));retain=.32;
   }
   const tint=kind==='pillow'?[7,2,-6]:kind==='knit'?[1,0,-1]:[5,1,-7];
   for(let j=0;j<3;j++)a[i+j]=Math.round(T.MathUtils.clamp(target+tint[j]+retain*(a[i+j]-l),0,255));''','''   // Two scales: broad capture exposure, and small genuine printed/thread
   // detail. Soft-clip the extreme photographed crease contrast rather than
   // flatten the actual botanical or paisley motif.
   const tiny=Math.max(2,Math.round(h*.012)),sx0=Math.max(0,x-tiny),sy0=Math.max(0,y-tiny),sx1=Math.min(w,x+tiny+1),sy1=Math.min(h,y+tiny+1);
   const fine=rect(sx0,sy0,sx1,sy1)/((sx1-sx0)*(sy1-sy0)),grain=5.0*Math.tanh((l-fine)/7.0);
   let target,retain;
   if(kind==='pillow'){
    const chroma=Math.max(0,a[i]-a[i+2]),pigment=T.MathUtils.smoothstep(chroma,7,30);
    const rel=l-local,wide=local-mean;
    // Keep broad brown printed leaf colour; suppress neutral shadows cast
    // by the photographed folds. The underlying shape gives live shading.
    target=200+(.33+.25*pigment)*wide+(.44+.15*pigment)*(l-local)-.09*chroma+grain*.36;
    retain=.78;
   }else if(kind==='knit'){
    target=174+.08*(local-mean)+16*Math.tanh((l-local)/22)+grain*.7;retain=.18;
   }else{
    target=213+.055*(local-mean)+10.5*Math.tanh((l-local)/14)+grain*.7;retain=.44;
   }
   const tint=kind==='pillow'?[6,2,-5]:kind==='knit'?[1,0,-1]:[4,1,-5];
   for(let j=0;j<3;j++)a[i+j]=Math.round(T.MathUtils.clamp(target+tint[j]+retain*(a[i+j]-l),0,255));''')
# Existing sofa print is retained exactly (same source, same placement and
# repeat transforms from TEST9/10). Only reduce low chroma photographed folds
# and preserve violet/green pigments with a bounded cotton albedo.
rep('const target=T.MathUtils.lerp(print,226+T.MathUtils.clamp((l-base)*.23,-11,11),textileFlat*.92);','const target=T.MathUtils.lerp(print,226+T.MathUtils.clamp((l-base)*.12,-6,6),textileFlat*.94);')
rep('const pigment=(d[i+j]-l)*T.MathUtils.clamp(218/base,1.1,1.75)*(1-.60*textileFlat);','const pigment=(d[i+j]-l)*T.MathUtils.clamp(220/base,1.1,1.78)*(1-.57*textileFlat);')
# Distinguish shared wardrobe cloth at authored geometry creation, before
# material registration and existing per-compartment batching. Reuse one
# material per actual cloth construction, not a random variant per object.
rep("function wardFinish125(o,name){o.name='Wardrobe '+name;return o;}", "const wardTextiles132=new Map();function wardFinish125(o,name){o.name='Wardrobe '+name;const k=o.geometry?.userData.textileKind132;if(k&&o.material===W125.cloth){if(!wardTextiles132.has(k)){const m=W125.cloth.clone();m.userData.textileKind132=k;wardTextiles132.set(k,m);}o.material=wardTextiles132.get(k);}return o;}")
rep("geo.setAttribute('color',new T.Float32BufferAttribute(C,3));return geo;}","geo.setAttribute('color',new T.Float32BufferAttribute(C,3));geo.userData.textileKind132=kind;return geo;}")
# Private laundry reference: printed white woven container, separate from
# generic white plastic used by unrelated objects.
rep("tote105.geometry=g;tote105.material=[white,front];","tote105.geometry=g;tote105.material=[white.clone(),front.clone()];")
rep("a.rotation.y=i*.34;a.rotation.z=(i%2?-.12:.10);","a.name='Dresser folded laundry garment '+i;a.rotation.y=i*.34;a.rotation.z=(i%2?-.12:.10);")
# Apply only to identifiable textile materials, before renderer startup.
# No alpha-map changes or optical transmission changes to window tulle.
rep('applyWindowMaterials123();\nwindow.roomWindowReference123=()=>{',"""applyWindowMaterials123();
// TEST11 fabric PBR: real neutral material scale and small strand-height
// slopes, analytically filtered by screen derivatives. No extra textures /
// material samplers. The geometric nonPerturbedNormal used by the spatial GI,
// source visibility and contact field is deliberately never changed.
const textileMaterials132=(()=>{
 const chosen=new Map(),records=[];
 const P=(kind,u,v,r,amp,dr,al,env,style=0)=>({kind,u,v,r,amp,dr,al,env,style});
 // UV frequencies correspond to 2-4mm yarn bundles / coarse stitches
 // over actual measured envelope in metres, not arbitrary high frequency.
 function classify(o,m){
  const n=o.name||'',k=m.userData.roomTextureKey||'',key=m.map?.userData||{};
  if(m===curtain)return P('fine translucent tulle',2.84/.003,2.57/.003,.94,.055,.022,.020,0,0);
  if(m===side261)return P('woven terracotta drape',.27/.0035,1.74/.0035,.88,.12,.038,.045,.18,0);
  if(n==='Big sofa woven upholstery base'||n==='Big sofa seat cushion'){
   return key.roomSofaLeftWrap126?P('dark woven tapestry front',2.44/.004,.43/.004,.84,.18,.065,.060,.24,1):P('coarse grey-brown loop-pile',.83/.004,.43/.004,.88,.20,.052,.045,.22,1);
  }
  if(n==='Big sofa continuous loose light seat cover')return P('printed cotton seat cover',2.24/.003,.86/.003,.86,.12,.045,.030,.22,0);
  if(n==='Big sofa draped floral back cover')return P('printed cotton back cover',2.38/.003,.61/.003,.86,.12,.045,.030,.22,0);
  if(n==='Big sofa naturally folded blanket')return m.userData.roomFloralUpholstery?P('cotton turned floral hem',1.49/.003,.40/.003,.88,.13,.042,.032,.21,0):P('plain soft cotton throw',1.49/.0035,.40/.0035,.90,.16,.038,.036,.23,1);
  if(n==='Big sofa right folded floral cloth'||n==='Big sofa low curved arm')return P('folded floral cotton',.45/.003,.39/.003,.87,.13,.04,.034,.22,0);
  if(n==='Big sofa upholstered backrest')return P('upholstery under cover',2.44/.004,.68/.004,.89,.16,.048,.045,.23,1);
  if(n==='Big sofa upper-back decorative pillow')return o.position.z>0?P('dark green soft velvet cushion',.45/.0025,.42/.0025,.92,.11,.025,.025,.19,3):P('striped woven decorative cushion',.45/.003,.42/.003,.85,.13,.04,.035,.23,0);
  if(n==='Bed pillow single slumped'||k==='bedpillow')return P('botanical pillow cotton',.71/.003,.36/.003,.86,.13,.038,.03,.24,0);
  if(n==='Bed continuous beige upper sheet')return P('pale paisley linen sheet',1.20/.003,1.10/.003,.86,.12,.038,.027,.24,0);
  if(n==='Bed continuous draped duvet')return P('pale paisley quilt',1.25/.0035,2.03/.0035,.90,.13,.038,.028,.23,0);
  if(k==='bedlinen'||k==='linen')return P('linen under bedding',.8/.003,.6/.003,.88,.12,.038,.027,.24,0);
  if(n==='Dresser slumped knitted cap'||k==='newcap')return P('soft knitted cap',.20/.004,.18/.004,.92,.19,.04,.032,.20,1);
  if(n==='Dresser curved printed laundry container')return P('coarse printed canvas container',1.0/.0038,.48/.0038,.90,.17,.04,.028,.20,0);
  if(n==='Dresser folded pink cloth')return P('soft folded terry cloth',.13/.004,.09/.004,.94,.18,.04,.030,.18,1);
  if(n.startsWith('Dresser folded laundry garment')||n.startsWith('Dresser laundry hanging cloth')){
   return n.endsWith('green')||n.endsWith(' 1')?P('green soft jersey knit',.30/.003,.26/.003,.91,.11,.033,.026,.21,1):n.endsWith('purple')||n.endsWith(' 2')?P('purple smooth garment jersey',.30/.0028,.26/.0035,.84,.09,.028,.025,.26,3):P('dark woven folded garments',.30/.003,.26/.003,.90,.12,.034,.028,.20,0);
  }
  if(['robe','newrobe','purplecloth','colorrobe'].includes(k))return P('matte woven clothing',.40/.003,.50/.003,.89,.13,.04,.035,.20,0);
  if(n==='Dresser scalloped lace runner'||k==='newlace')return P('lace textile runner',.8/.003,.35/.003,.89,.10,.045,.03,.20,0);
  if(m.userData.textileKind132){
   switch(m.userData.textileKind132){
    case 'denim':return P('denim diagonal twill',.30/.003,.50/.003,.86,.15,.035,.038,.22,2);
    case 'towel':return P('looped terrycloth bath towel',.30/.004,.25/.004,.96,.20,.045,.04,.16,1);
    case 'floral':return P('printed folded cotton linen',.30/.003,.25/.003,.88,.12,.032,.030,.21,0);
    case 'dots':return P('fine patterned synthetic garment',.30/.0025,.50/.0025,.81,.07,.025,.020,.29,3);
    case 'speckle':return P('charcoal fine woven trouser fabric',.30/.003,.54/.003,.88,.13,.034,.028,.22,2);
   }
  }
  if(n.startsWith('Wardrobe ')&&m.vertexColors&&m.roughness>=.90)return P('folded wardrobe fabric',.30/.0035,.20/.0035,.91,.15,.038,.04,.20,1);
  if(k==='floral'||m.userData.roomFloralUpholstery)return P('printed cotton fabric',.60/.003,.50/.003,.88,.12,.04,.03,.22,0);
  if(k==='blanket')return P('woven spare blanket',.8/.0035,.7/.0035,.91,.14,.038,.03,.20,1);
  return null;
 }
 const meshes=new Map();
 scene.traverse(o=>{
  if(!o.isMesh||!o.geometry?.attributes.uv)return;
  for(const m of Array.isArray(o.material)?o.material:[o.material]){
   if(!m?.isMeshStandardMaterial||m.metalness>.05||(m.emissiveIntensity>0&&m.emissive?.getHex()!==0))continue;
   const p=classify(o,m);if(!p)continue;
   if(!chosen.has(m)){chosen.set(m,p);meshes.set(m,[]);}
   const names=meshes.get(m);if(!names.includes(o.name))names.push(o.name);
  }
 });
 const quality={value:Math.min(1,Math.max(0,(gfx610.relief??100)/100))};
 function refresh(){quality.value=Math.min(1,Math.max(0,(gfx610.relief??100)/100))*((gfx610.textureDetail??1)===0?0:1);}
 const prevGfx=gfxApply610;gfxApply610=function(...args){const result=prevGfx.apply(this,args);refresh();return result;};
 refresh();
 for(const [m,p] of chosen){
  if(m.userData.roomTextileMaterial132)continue;
  const oldR=m.roughness,oldEnv=roomMaterials278.get(m)??m.envMapIntensity;
  m.roughness=p.r;m.metalness=0;
  // Do not change tulle's optical alpha/transmission or its special GI
  // attenuation path; existing transparency mode controls still work.
  if(m!==curtain){m.emissive.setHex(0);m.emissiveIntensity=0;roomMaterials278.set(m,p.env);m.envMapIntensity=p.env*(envLevel278>=0?envLevel278:1);}
  const prior=m.onBeforeCompile,priorKey=m.customProgramCacheKey();
  // Reuse standard transformed map UV (divide out map repetitions for
  // stable physical frequency). Mapless cloth gets only one vec2 varying,
  // not a texture. If UV derivatives collapse, detail naturally vanishes.
  const scale=new T.Vector2(p.u/(Math.abs(m.map?.repeat.x??1)||1),p.v/(Math.abs(m.map?.repeat.y??1)||1));
  const controls=new T.Vector4(p.amp,p.dr,p.al,p.style);
  m.onBeforeCompile=function(sh,renderer){
   prior.call(this,sh,renderer);
   if(sh.fragmentShader.includes('textileWeave132'))return;
   sh.uniforms.textileScale132={value:scale};
   sh.uniforms.textileControls132={value:controls};
   sh.uniforms.textileQuality132=quality;
   sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\n#ifndef USE_MAP\\nvarying vec2 textileUV132;\\n#endif');
   sh.vertexShader=sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\n#ifndef USE_MAP\\ntextileUV132=uv;\\n#endif');
   sh.fragmentShader='uniform vec2 textileScale132;\\nuniform vec4 textileControls132;\\nuniform float textileQuality132;\\n#ifndef USE_MAP\\nvarying vec2 textileUV132;\\n#endif\\n'+sh.fragmentShader;
   sh.fragmentShader=sh.fragmentShader.replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
    #ifdef USE_MAP
    vec2 weaveUV132=vMapUv*textileScale132;
    #else
    vec2 weaveUV132=textileUV132*textileScale132;
    #endif
    vec2 wux132=dFdx(weaveUV132),wuy132=dFdy(weaveUV132);
    vec2 wfp132=abs(wux132)+abs(wuy132);
    float weaveFade132=(1.0-smoothstep(.22,.62,max(wfp132.x,wfp132.y)))*step(.000001,dot(wux132,wux132)+dot(wuy132,wuy132))*textileQuality132;
    // A crossing warp/weft or staggered coarse loop; no noise octaves,
    // hash fetches or screen-space coordinates. Fade before sub-pixel alias.
    vec2 wphase132=weaveUV132*6.28318530718;
    float wx132=0.0,wy132=0.0,textileWeave132=0.0;
    // At room/mid distances the yarn frequencies are below pixel size.
    // Avoid even the trigonometric weave work there; only derivative
    // filter remains. No divergence across smooth far fabric interiors.
    if(weaveFade132>.001){
     vec2 wphaseDetail132=wphase132;
     if(textileControls132.w>2.5)wphaseDetail132.x+=.22*wphase132.y;
     else if(textileControls132.w>1.5)wphaseDetail132.x+=.70*wphase132.y;
     else if(textileControls132.w>.5)wphaseDetail132+=.65*vec2(sin(wphase132.y*.5),sin(wphase132.x*.5));
     wx132=sin(wphaseDetail132.x);wy132=sin(wphaseDetail132.y);
     textileWeave132=textileControls132.w>1.5?.7*wx132+.3*wy132:.65*wx132*wy132+.175*(wx132+wy132);
     roughnessFactor=clamp(roughnessFactor+textileControls132.y*weaveFade132*textileWeave132,.72,.99);
     diffuseColor.rgb*=1.0+textileControls132.z*weaveFade132*textileWeave132;
    }
   `);
   sh.fragmentShader=sh.fragmentShader.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
    // Bounded tangent-frame slope only, leaves nonPerturbedNormal for all
    // geometry-based GI tests and contact/proxy lookup.
    vec3 dpX132=dFdx(-vViewPosition),dpY132=dFdy(-vViewPosition);
    if(weaveFade132>.001){
     vec3 tangent132=dpX132*wuy132.y-dpY132*wux132.y;
     vec3 bitan132=dpY132*wux132.x-dpX132*wuy132.x;
     tangent132-=normal*dot(tangent132,normal);
     bitan132-=normal*dot(bitan132,normal);
     float tlen132=dot(tangent132,tangent132),blen132=dot(bitan132,bitan132);
     if(min(tlen132,blen132)>1e-12){
      float orient132=sign(wux132.x*wuy132.y-wux132.y*wuy132.x);
      vec3 micro132=orient132*(tangent132*inversesqrt(tlen132)*cos(wphase132.x)*(.55+.35*wy132)+bitan132*inversesqrt(blen132)*cos(wphase132.y)*(.55+.35*wx132));
      normal=normalize(normal+textileControls132.x*weaveFade132*micro132);
     }
    }
   `);
  };
  m.customProgramCacheKey=()=>priorKey+'|woven-textile132';
  m.userData.roomTextileMaterial132=p.kind;m.needsUpdate=true;
  records.push({material:m,kind:p.kind,objects:meshes.get(m),oldR,roughness:p.r,oldEnv,env:m===curtain?oldEnv:p.env,uvCycles:[p.u,p.v],normalSlope:p.amp,roughnessVariation:p.dr,albedoVariation:p.al,textureSlots:['map','alphaMap','bumpMap','normalMap','roughnessMap','metalnessMap'].filter(k=>!!m[k])});
 }
 return {records,quality};
})();
window.roomTextileAudit132=()=>textileMaterials132.records.map(({material,...a})=>({...a,id:material.id,metalness:material.metalness,roughness:material.roughness,transparent:material.transparent,opacity:material.opacity,currentSlots:['map','alphaMap','bumpMap','normalMap','roughnessMap','metalnessMap'].filter(k=>!!material[k])}));
window.roomWindowReference123=()=>{""")
# Exact guards: source imagery, stage/cache stamps, geometry are untouched.
assert re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',s)==re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',original)
assert re.findall(r'version:"9\.1-dev",stage:\d+',s)==re.findall(r'version:"9\.1-dev",stage:\d+',original)
assert "uniform sampler2D textile" not in s
rep('version:"9.1-dev",stage:60','version:"9.1-dev",stage:61')
rep('grouped-geometry91-stage60-settled-pmrem132|','grouped-geometry91-stage61-textiles132|')
dst.write_text(s)
print('textile candidate',dst,len(dst.read_bytes()),hashlib.sha256(dst.read_bytes()).hexdigest())
