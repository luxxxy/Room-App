#!/usr/bin/env python3
"""Stage59 optical surface correction; exact source hash, unique anchored rebase."""
import hashlib,sys,pathlib,argparse
p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('output');p.add_argument('--rebase',action='store_true');a=p.parse_args()
raw=pathlib.Path(a.source).read_bytes();sha=hashlib.sha256(raw).hexdigest()
expected='e2660117b569780428049197013026c0562a4b883311a601ffb8678015d9dec9'
if sha!=expected:raise SystemExit('unexpected source '+sha)
s=raw.decode()
# Restore the previously inert optional crystal-refraction UI. The default
# stays thin alpha (transmission=0). Both true cut-crystal meshes now qualify.
old='crystal=new T.MeshStandardMaterial({color:0xffffff,metalness:.12,roughness:.035,transparent:true,opacity:.16,depthWrite:false,side:T.FrontSide,envMapIntensity:1.1})'
new='crystal=new T.MeshPhysicalMaterial({color:0xffffff,metalness:.12,roughness:.035,transparent:true,opacity:.16,depthWrite:false,side:T.FrontSide,envMapIntensity:1.1,ior:1.55,transmission:0})'
assert s.count(old)==1
s=s.replace(old,new)
old="m?.isMeshPhysicalMaterial&&m.userData.displayCrystal&&!materials.has(m)"
new="m?.isMeshPhysicalMaterial&&(m.userData.displayCrystal||m.userData.windowCrystal123)&&!materials.has(m)"
assert s.count(old)==1
s=s.replace(old,new)
old="Преломление хрусталя (эксперимент, высокая нагрузка)"
new="Преломление хрусталя в витрине и на окне (эксперимент, высокая нагрузка)"
assert s.count(old)==1
s=s.replace(old,new)
anchor='window.roomGraphicsAudit124=()=>'

assert s.count(anchor)==1 and 'roomOptics132' not in s
code=r'''
// 9.1 TEST11: thin dielectric optics; one existing environment sampler, no new texture units.
// Transparent alpha is loss of background radiance, not arbitrary grey paint.
// The native GGX specular lobe is already Fresnel-weighted. Compensate its
// alpha blend, remove diffuse from clear dielectric, and keep physical
// transmission shader untouched when the existing crystal experiment is on.
const roomOptics132=(()=>{
 const records=new Map();
 function env(m,base){roomMaterials278.set(m,base);m.envMapIntensity=base;}
 function record(m,kind){records.set(m,kind);m.needsUpdate=true;}
 function thin(m,kind,f0,absorb,rough,environment,scatter=0,redirect=0){
  if(records.has(m))return;
  m.metalness=0;m.color.setHex(0xfafafa);m.roughness=rough;
  if(m.isMeshPhysicalMaterial){m.ior=kind==='cutCrystal'?1.55:1.50;m.specularIntensity=1;m.clearcoat=0;}
  env(m,environment);m.depthWrite=false;
  // Preserve previous onBeforeCompile hooks (window rain and light audit).
  const prior=m.onBeforeCompile,key=m.customProgramCacheKey();
  m.onBeforeCompile=function(shader,renderer){
   prior.call(this,shader,renderer);
   // Small geometric crystal facets can span a pixel on mobile. Preserve
   // bounded highlight contrast while retaining anti-alias roughness.
   if(kind==='cutCrystal'){const physical='#include <lights_physical_fragment>';if(shader.fragmentShader.includes(physical))shader.fragmentShader=shader.fragmentShader.replace(physical,physical+'\nmaterial.roughness=clamp(material.roughness,0.075,0.32);');}
   const marker='#include <opaque_fragment>';
   if(!shader.fragmentShader.includes(marker))throw Error('Missing thin dielectric output');
   shader.fragmentShader=shader.fragmentShader.replace(marker,`
    #ifndef USE_TRANSMISSION
     float ndv132=clamp(abs(dot(normalize(normal),normalize(vViewPosition))),0.0,1.0);
     float fresnel132=${f0.toFixed(5)}+(1.0-${f0.toFixed(5)})*pow(1.0-ndv132,5.0);
     float extinction132=1.0-(1.0-fresnel132)*exp(-${absorb.toFixed(5)}/max(ndv132,0.12));
     // Vertex alpha on cut facets records geometry-derived thickness at
     // ribs/rims. Redirect a bounded fraction of otherwise transmitted
     // energy through the existing environment probe. Background loses
     // the same fraction, rather than adding fake glow to clear glass.
     float facet132=0.5;
     #ifdef USE_COLOR_ALPHA
       facet132=clamp(vColor.a,0.35,1.0);
     #endif
     float redirectedFraction132=0.0;vec3 redirectedLight132=vec3(0.0);
     #if ${redirect>0?1:0}
       #if defined(USE_ENVMAP) && defined(ENVMAP_TYPE_CUBE_UV)
        redirectedFraction132=(1.0-extinction132)*${redirect.toFixed(5)}*mix(0.55,1.0,facet132);
        vec3 through132=refract(-normalize(vViewPosition),normalize(normal),1.0/1.55);
        through132=inverseTransformDirection(normalize(through132),viewMatrix);
        // Same room-box parallax correction and dual actual local probes
        // as the engine uses for specular, but evaluated along the
        // transmitted direction. This is a cheap bounded approximation,
        // not full screen-space refraction.
        vec3 dir132=through132,hit132=vec3(0.0);
        if(probeActive355>0.5){
         vec3 lo132=vec3(-2.48,0.02,-3.02),hi132=vec3(2.48,2.63,2.84);
         vec3 p132=clamp(probeWorld355,lo132+vec3(.002),hi132-vec3(.002));
         vec3 d132=mix(vec3(-1.0),vec3(1.0),step(vec3(0.0),through132))*max(abs(through132),vec3(.0001));
         vec3 far132=max((lo132-p132)/d132,(hi132-p132)/d132);
         hit132=p132+through132*max(0.0,min(far132.x,min(far132.y,far132.z)));
         dir132=normalize(hit132-vec3(0.0,1.45,.1));
        }
        vec3 color132=textureCubeUV(envMap,dir132,0.18).rgb;
        if(probeActive355>0.5&&probeBlend356>0.5){
         vec3 dirB132=normalize(hit132-vec3(0.0,1.45,-1.65));
         float mix132=1.0-smoothstep(-1.65,0.1,probeWorld355.z);
         color132=mix(color132,textureCubeUV(probeSecond356,dirB132,0.18).rgb,mix132);
        }
        redirectedLight132=color132*envMapIntensity*redirectedFraction132;
       #endif
     #endif
     diffuseColor.a=clamp(extinction132+redirectedFraction132,0.035,0.98);
     // No fake milky diffuse body in transparent solid glass. Native
     // reflection is premultiplied physically; divide before standard alpha
     // blending so a clear pane retains its real specular highlights.
     // Cut crystal redirects a small bounded fraction of incident light
     // through its many unresolved interior facets. The scattering
     // fraction is energy within extinction, not emissive/opaque paint.
     vec3 internalScatter132=${scatter.toFixed(5)}*mix(.75,1.25,facet132)*(reflectedLight.directDiffuse+reflectedLight.indirectDiffuse);
     vec3 indirectSpecular132=reflectedLight.indirectSpecular;
     #if ${kind==='cabinetPane'?1:0}
       #ifdef USE_ENVMAP
        // Front cabinet panes have exact direct reflection, but a small
        // room-box probe cannot resolve nearby cabinetry/curtain parallax.
        // Filter this low-confidence indirect lobe to broad dynamic Fresnel
        // instead of amplifying false miniature mirrored geometry. The real
        // planar mirror behind the glass remains unmodified and sharp.
        if(probeActive355>0.5)indirectSpecular132=getIBLRadiance(normalize(vViewPosition),normalize(normal),0.70)*fresnel132;
       #endif
     #endif
     outgoingLight=max(vec3(0.0),reflectedLight.directSpecular+indirectSpecular132+internalScatter132+redirectedLight132)/diffuseColor.a;
    #endif
    #include <opaque_fragment>`);
  };
  m.customProgramCacheKey=()=>key+'|thin-optics132|'+kind+'|'+f0+'|'+absorb+'|'+scatter+'|'+redirect;
  record(m,kind);
 }
 // Local non-parallax-corrected PMREM has limited confidence on planar panes;
 // keep direct GGX response and existing rear cabinet planar mirror, but avoid
 // boosting the approximate probe into false bright geometry blobs.
 // Double glazed slab has two air/glass interfaces per pane, hence normal
 // Fresnel near .078 per slab rather than artificially increasing opacity.
 thin(windowPane265,'doublePane',.078,.005,.065,.38);
 const paneSet=new Set(),shelfSet=new Set();
 scene.traverse(o=>{
  if(!o.isMesh||!o.material)return;
  for(const m of Array.isArray(o.material)?o.material:[o.material]){
   if(!m?.isMeshStandardMaterial)continue;
   if(o.name==='Display door glass'){paneSet.add(m);thin(m,'cabinetPane',.078,.005,.075,.22);}
   else if(m.userData.displayCrystal){thin(m,'cutCrystal',.046,.060,.105,.63,.036,.055);}
   else if(o.name==='Display glass shelf'||(o.parent===displayCab&&m.isMeshPhysicalMaterial&&m.transparent&&m.color.getHex()===0x9caeaa)){shelfSet.add(m);thin(m,'cabinetShelf',.078,.010,.09,.28);}
  }
 });
 thin(vase261,'cutCrystal',.046,.045,.095,.85,.038,.18);
 thin(crystal284,'fixtureCrystal',.040,.050,.13,.65,.025);
 // Keep optical profile roughness/intrinsic metallicity compared with
 // diffuse reflectance. Do not introduce any relief maps or extra texture
 // units. Metals use energy-conserving native BRDF and existing local probe.
 const metals={brass:[.33,.94,.85],agedBrass:[.46,.86,.72],steel:[.37,.94,.82],chrome:[.22,.97,.94]};
 for(const [m,kind] of roomMaterialSystem549.registry){
  if(!metals[kind]||records.has(m))continue;const [rough,metal,environment]=metals[kind];
  m.roughness=rough;m.metalness=metal;env(m,environment);record(m,kind);
 }
 function plastic(m,kind,rough,environment,metal=0){m.roughness=rough;m.metalness=metal;env(m,environment);record(m,kind);}
 // Preserve optical differences between molded PVC, soft speaker grille,
 // satin plastic control housing and brushed metal speaker trim.
 plastic(pvc261,'pvc',.42,.34);plastic(seal261,'rubber',.88,.08);plastic(speakerBody109,'speakerBody',.55,.24);plastic(speakerGrille105,'speakerGrille',.88,.09);plastic(speakerEdge105,'speakerTrim',.48,.33);plastic(speakerFascia112,'speakerMetal',.46,.66,.72);
 // Distinct physically meaningful dielectric finishes. The frosted entry
 // inserts remain an opaque diffuser approximation: there is no modeled
 // hallway behind them, so they must not reveal the empty outside scene.
 plastic(doorGlass302,'frostedDoorGlass',.74,.26);doorGlass302.color.setHex(0x9ca6a4);
 plastic(gasket262,'windowGasketRubber',.94,.07);plastic(rubber,'rubberFeet',.93,.05);
 plastic(grille261,'paintedExteriorMetal',.53,.32);
 plastic(grilleMat112,'perforatedSpeakerMesh',.64,.42,.38);
 plastic(tubeColors105,'flexiblePrintedLaminate',.39,.31);plastic(tubeCap105,'moldedCap',.57,.23);plastic(tubeBand105,'satinBand',.47,.28);
 const remote132=scene.getObjectByName('Big sofa black remote');if(remote132?.material?.isMeshStandardMaterial)plastic(remote132.material,'matteRemoteABS',.72,.18);
 // The actual fan/switch use cloned local materials. Restrict changes to
 // their existing tagged registry, not shared generic white materials.
 for(const [m,kind] of roomMaterialSystem549.registry){
  if(records.has(m))continue;
  if(kind==='fanPlastic')plastic(m,'fanMoldedABS',.68,.16);
  else if(kind==='plastic')plastic(m,'switchSatinABS',.59,.18);
 }
 // Colored translucent storage polymer is not crystal. Retain its own
 // pigment/absorption and substantially rougher transmission appearance.
 scene.traverse(o=>{
  if(!o.isMesh||!o.name.startsWith('Wardrobe '))return;
  for(const m of Array.isArray(o.material)?o.material:[o.material]){
   if(!m?.isMeshStandardMaterial||records.has(m))continue;const hex=m.color.getHex();
   if(m.transparent&&hex===0xc38b20)plastic(m,'amberBottlePolymer',.30,.43);
   else if(m.transparent&&hex===0xd9e4dc)plastic(m,'clearStoragePolymer',.30,.42);
   else if(m.transparent&&hex===0x9a968c)plastic(m,'frostedStoragePolymer',.58,.26);
   else if(m.transparent&&hex===0x67665f)plastic(m,'smokedStoragePolymer',.61,.22);
   else if(m.transparent&&(hex===0xf0f0d7||o.name.includes('folded plastic')))plastic(m,'thinPolyethyleneFilm',.40,.38);
   else if(!m.transparent&&hex===0xeee9df&&o.name.includes('storage bin'))plastic(m,'opaqueStoragePolymer',.64,.22);
  }
 });
 plastic(clockBody326,'clockBody',.48,.23);plastic(clockBezel326,'clockBezel',.31,.38);plastic(clockGlass326,'clockGlassBacking',.19,.30);
 // TV keeps its real planar reflection and dynamic emitted light. The
 // existing overlay was 16% at normal incidence; typical coated display
 // glass is much nearer 4–6%, increasing toward grazing angles.
 const tvShader=tvReflect292.material.fragmentShader;
 if(!tvShader.includes('0.16+0.30*pow'))throw Error('Missing expected TV reflection profile');
 tvReflect292.material.fragmentShader=tvShader.replace('0.16+0.30*pow','0.048+0.36*pow');tvReflect292.material.needsUpdate=true;
 screenMat.roughness=.24;screenMat.metalness=0;record(screenMat,'TVDisplay');
 // Clock digits stay exact unlit canvas + dynamic source. Add the actual
 // thin optical cover immediately in front of that mesh so glare and
 // reflections no longer disappear behind the otherwise opaque digits.
 const clockFaces=[];dresser.traverse(o=>{if(o.isMesh&&o.material===cm)clockFaces.push(o);});
 let clockCover=null;
 if(clockFaces.length===1){
  const face=clockFaces[0],coverMat=new T.MeshPhysicalMaterial({color:0xffffff,transparent:true,opacity:.08,roughness:.13,metalness:0,depthWrite:false,ior:1.50});
  thin(coverMat,'clockCover',.048,.010,.13,.70);
  clockCover=new T.Mesh(face.geometry,coverMat);clockCover.position.copy(face.position);clockCover.quaternion.copy(face.quaternion);clockCover.scale.copy(face.scale);
  clockCover.position.add(new T.Vector3(0,0,.0016).applyQuaternion(face.quaternion));
  clockCover.castShadow=false;clockCover.receiveShadow=false;clockCover.renderOrder=8;clockCover.name='Clock thin reflective display cover';clockCover.raycast=()=>{};face.parent.add(clockCover);
 }
 // All materials are tuned before transport startup; exact seed key follows
 // changed opaque reflectance, and transparency is excluded as before.
 return {audit:()=>({materials:[...records].map(([m,kind])=>({kind,roughness:m.roughness,metalness:m.metalness,environment:roomMaterials278.get(m),transparent:m.transparent,opacity:m.opacity,transmission:m.transmission??0,shader:m.customProgramCacheKey()})),cabinetPanes:paneSet.size,shelves:shelfSet.size,clockCover:!!clockCover,newSamplers:0})};
})();
window.roomOptics132=roomOptics132.audit;
'''
s=s.replace(anchor,code+'\n'+anchor)
for before,after in [('version:"9.1-dev",stage:62','version:"9.1-dev",stage:63'),('grouped-geometry91-stage62-hard129|','grouped-geometry91-stage63-optics132-materials|')]:
 assert s.count(before)==1
 s=s.replace(before,after)
out=pathlib.Path(a.output);out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(s.encode());print('input',sha,'output',hashlib.sha256(s.encode()).hexdigest())
