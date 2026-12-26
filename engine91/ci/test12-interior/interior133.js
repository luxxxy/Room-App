/* TEST12 unmodified existing hard/textile/optical materials excluded. Interior
 * microstructure works in metric object-local position: no UV/texture/sampler
 * dependency, safe for authored mapless bags, bins and merged carton meshes.
 * Original base reflectance, alpha/transparency, textures and geometry remain.
 */
const interiorProfiles133=Object.freeze({
 rawJoinery:{r:.79,m:0,env:.15,f:[39,175,185],mode:1,rough:.055,albedo:.030,height:.000065},
 rawGroove:{r:.87,m:0,env:.10,f:[42,175,185],mode:1,rough:.038,albedo:.022,height:.000045},
 toolWood:{r:.64,m:0,env:.19,f:[110,35,110],mode:1,rough:.045,albedo:.027,height:.000055},
 paper:{r:.96,m:0,env:.055,f:[260,410,330],mode:0,rough:.027,albedo:.018,height:.000045},
 paperCore:{r:.88,m:0,env:.075,f:[180,265,215],mode:0,rough:.044,albedo:.024,height:.000055},
 carton:{r:.88,m:0,env:.085,f:[150,210,120],mode:0,rough:.052,albedo:.025,height:.000055},
 printedBoard:{r:.83,m:0,env:.10,f:[195,270,220],mode:0,rough:.027,albedo:.009,height:0},
 label:{r:.80,m:0,env:.11,f:[220,330,290],mode:0,rough:.025,albedo:.010,height:0},
 moldedPP:{r:.50,m:0,env:.25,f:[150,190,170],mode:0,rough:.040,albedo:.006,height:.000025},
 frostedPP:{r:.41,m:0,env:.25,f:[180,220,200],mode:0,rough:.034,albedo:.004,height:.000015},
 opaquePE:{r:.37,m:0,env:.23,f:[125,160,140],mode:0,rough:.055,albedo:.007,height:.000025},
 thinFilm:{r:.32,m:0,env:.30,f:[130,200,170],mode:0,rough:.038,albedo:0,height:.000012},
 softVinyl:{r:.43,m:0,env:.26,f:[125,170,145],mode:0,rough:.045,albedo:.008,height:.000022},
 zipper:{r:.58,m:0,env:.18,f:[220,280,240],mode:0,rough:.036,albedo:.008,height:.000018},
 bottleHDPE:{r:.48,m:0,env:.24,f:[145,185,170],mode:0,rough:.040,albedo:.005,height:.000018},
 bottleCap:{r:.58,m:0,env:.19,f:[140,190,160],mode:0,rough:.042,albedo:.006,height:.000021},
 amberBottle:{r:.28,m:0,env:.31,f:[120,155,130],mode:0,rough:.025,albedo:0,height:.000010},
 hangerWire:{r:.36,m:.90,env:.52,f:[160,30,160],mode:1,rough:.035,albedo:.005,height:.000010},
 hangerPlastic:{r:.62,m:0,env:.17,f:[150,185,170],mode:0,rough:.042,albedo:.007,height:.000025},
 paintedRail:{r:.46,m:0,env:.26,f:[130,40,130],mode:0,rough:.045,albedo:.008,height:.000018},
 nickelHardware:{r:.36,m:.88,env:.53,f:[190,40,190],mode:1,rough:.035,albedo:.005,height:.000012}
});
// All early authoring calls use this hoisted tag-only helper, not profile table
// (initialized after scene authoring). Unknown profile validation happens at apply.
function interiorMark133(material,kind){if(!material?.isMaterial)throw Error('Interior material expected');const old=material.userData.roomInteriorMaterial133;if(old&&old!==kind)throw Error('Ambiguous interior material '+old+' / '+kind);material.userData.roomInteriorMaterial133=kind;return material;}
const interiorAudit133={applied:false,rows:[],overlap:[],missing:[],warnings:[],profiles:Object.keys(interiorProfiles133),shaderHooks:0};
function interiorSlots133(m){return ['map','normalMap','bumpMap','roughnessMap','metalnessMap','alphaMap','aoMap','lightMap','emissiveMap','clearcoatMap','clearcoatRoughnessMap','clearcoatNormalMap','transmissionMap','thicknessMap'].filter(k=>!!m[k]).map(k=>[k,m[k].uuid]);}
function applyInteriorMaterials133(){
 if(interiorAudit133.applied)return;interiorAudit133.applied=true;
 const optics=window.roomOptics132?.().materials||[];if(optics.some(m=>!Number.isInteger(m.id)))throw Error('Missing previous optical material IDs');
 const previous=new Set([...(window.roomHardMaterials129?.().materials||[]),...(window.roomTextileAudit132?.()||[]),...optics].map(m=>m.id));interiorAudit133.previousCount=previous.size;
 const quality={value:1};const refresh=()=>{quality.value=Math.max(0,Math.min(1,(gfx610.relief??100)/100))*(gfx610.textureDetail===0?0:1);};const oldGfx=gfxApply610;gfxApply610=function(...args){const result=oldGfx.apply(this,args);refresh();return result;};refresh();
 const found=new Map();scene.traverse(o=>{if(!o.isMesh)return;for(const m of Array.isArray(o.material)?o.material:[o.material]){const k=m?.userData?.roomInteriorMaterial133;if(!k)continue;let a=found.get(m);if(!a){a={m,k,objects:[],visible:0,mapless:0};found.set(m,a);}a.objects.push(o);let visible=true;for(let p=o;p;p=p.parent)if(!p.visible){visible=false;break;}if(visible)a.visible++;if(!o.geometry?.attributes.uv)a.mapless++;}});
 for(const a of found.values()){
  const {m,k,objects,visible,mapless}=a,p=interiorProfiles133[k];
  if(previous.has(m.id)){interiorAudit133.overlap.push({id:m.id,kind:k,meshes:objects.length});continue;}
  if(!p||!m.isMeshStandardMaterial||m.emissive?.getHex()!==0||!visible){interiorAudit133.warnings.push({id:m.id,kind:k,meshes:objects.length,reason:!p?'unknown profile':!visible?'no visible mesh':'non-PBR/emissive excluded'});continue;}
  const slots=interiorSlots133(m),old={color:m.color.getHexString(),roughness:m.roughness,metalness:m.metalness,env:roomMaterials278.get(m)??m.envMapIntensity,opacity:m.opacity,transparent:m.transparent,side:m.side,depthWrite:m.depthWrite,alphaTest:m.alphaTest,forceSinglePass:m.forceSinglePass};
  // Preserve base colour exactly (no multiplicative darkening), texture slots,
  // all transparent settings, and normal maps if already authored.
  m.roughness=p.r;m.metalness=p.m;roomMaterials278.set(m,p.env);m.envMapIntensity=p.env*(envLevel278>=0?envLevel278:1);
  const prior=m.onBeforeCompile,priorKey=m.customProgramCacheKey();
  const controls={value:new T.Vector4(p.rough,p.albedo,p.height,p.mode)},freq={value:new T.Vector3(...p.f)};
  m.onBeforeCompile=function(sh,renderer){prior.call(this,sh,renderer);
   const va='#include <begin_vertex>',fa='#include <roughnessmap_fragment>',na='#include <normal_fragment_maps>';
   if(!sh.vertexShader.includes(va)||!sh.fragmentShader.includes(fa)||!sh.fragmentShader.includes(na)){if(!interiorAudit133.missing.includes(m.id))interiorAudit133.missing.push(m.id);return;}
   sh.uniforms.interiorFrequency133=freq;sh.uniforms.interiorControls133=controls;sh.uniforms.interiorQuality133=quality;
   sh.vertexShader='varying vec3 interiorPosition133;\n'+sh.vertexShader;
   sh.vertexShader=sh.vertexShader.replace(va,va+`\nvec3 interiorScale133=vec3(length(modelMatrix[0].xyz),length(modelMatrix[1].xyz),length(modelMatrix[2].xyz));\n#ifdef USE_INSTANCING\ninteriorScale133*=vec3(length(instanceMatrix[0].xyz),length(instanceMatrix[1].xyz),length(instanceMatrix[2].xyz));\n#endif\ninteriorPosition133=transformed*interiorScale133;`);
   sh.fragmentShader='varying vec3 interiorPosition133;\nuniform vec3 interiorFrequency133;\nuniform vec4 interiorControls133;\nuniform float interiorQuality133;\n'+sh.fragmentShader;
   sh.fragmentShader=sh.fragmentShader.replace(fa,`${fa}
    // Surface coordinates follow the object (and articulated drawers) without UVs.
    vec3 interiorQ133=interiorPosition133*interiorFrequency133;
    vec3 interiorDx133=dFdx(interiorQ133),interiorDy133=dFdy(interiorQ133);
    float interiorFoot133=max(length(interiorDx133),length(interiorDy133));
    float interiorFilter133=(1.0-smoothstep(0.35,1.65,interiorFoot133))*interiorQuality133;
    float interiorField133=0.0;
    if(interiorControls133.w>0.5){
      // Fine non-photographic grain for exposed timber and lightly drawn metal.
      float warp133=sin(interiorQ133.x*.13+interiorQ133.z*.21)*.65+sin(interiorQ133.y*.09)*.28;
      interiorField133=.58*sin(interiorQ133.z+interiorQ133.y*.73+warp133)+.26*sin(interiorQ133.y*1.67+interiorQ133.x*.17)+.16*sin(interiorQ133.z*2.43-interiorQ133.x*.11);
    }else{
      // Fine matte fibres / polymer roughness. Bounded and zero-centred;
      // no fake shadow, pigment or photographic exposure pattern.
      interiorField133=.52*sin(interiorQ133.x+sin(interiorQ133.z*.70))*sin(interiorQ133.y+interiorQ133.z*.31)+.30*sin(interiorQ133.z*1.41+interiorQ133.y*.67)+.18*sin(interiorQ133.x*1.77-interiorQ133.y*.53+interiorQ133.z*.31);
    }
    float interiorDetail133=interiorField133*interiorFilter133;
    roughnessFactor=clamp(roughnessFactor+interiorControls133.x*interiorDetail133,0.18,0.99);
    diffuseColor.rgb*=1.0+interiorControls133.y*interiorDetail133;
    // Derivatives evaluated in uniform flow before normal-map chunk.
    float interiorGradX133=dFdx(interiorDetail133)*interiorControls133.z;
    float interiorGradY133=dFdy(interiorDetail133)*interiorControls133.z;
    `);
   sh.fragmentShader=sh.fragmentShader.replace(na,`${na}
    vec3 interiorSx133=dFdx(-vViewPosition),interiorSy133=dFdy(-vViewPosition);
    vec3 interiorR1133=cross(interiorSy133,normal),interiorR2133=cross(normal,interiorSx133);
    float interiorDet133=dot(interiorSx133,interiorR1133);
    if(abs(interiorDet133)>1e-10 && interiorControls133.z>0.0){
      vec3 interiorSlope133=sign(interiorDet133)*(interiorGradX133*interiorR1133+interiorGradY133*interiorR2133)/abs(interiorDet133);
      float interiorSlopeLength133=length(interiorSlope133);
      if(interiorSlopeLength133>0.16)interiorSlope133*=0.16/interiorSlopeLength133;
      normal=normalize(normal-interiorSlope133);
    }
    `);
  };
  m.customProgramCacheKey=()=>priorKey+'|interiorMaterial133';m.needsUpdate=true;interiorAudit133.shaderHooks++;
  const now={color:m.color.getHexString(),roughness:m.roughness,metalness:m.metalness,env:roomMaterials278.get(m),opacity:m.opacity,transparent:m.transparent,side:m.side,depthWrite:m.depthWrite,alphaTest:m.alphaTest,forceSinglePass:m.forceSinglePass};
  const afterSlots=interiorSlots133(m);const invariant=old.color===now.color&&old.opacity===now.opacity&&old.transparent===now.transparent&&old.side===now.side&&old.depthWrite===now.depthWrite&&old.alphaTest===now.alphaTest&&old.forceSinglePass===now.forceSinglePass&&JSON.stringify(slots)===JSON.stringify(afterSlots);
  if(!invariant)throw Error('Interior material lost base invariant '+k);
  interiorAudit133.rows.push({id:m.id,kind:k,meshes:objects.length,visible,mapless,names:objects.slice(0,8).map(o=>o.name||o.parent?.name||o.geometry.type),old,now,slots:slots.map(a=>a[0]),sameSlots:true,invariant});
 }
 window.roomInteriorAudit133=()=>({applied:interiorAudit133.applied,previousCount:interiorAudit133.previousCount,rows:interiorAudit133.rows,overlap:interiorAudit133.overlap,missing:interiorAudit133.missing,warnings:interiorAudit133.warnings,profiles:interiorAudit133.profiles,shaderHooks:interiorAudit133.shaderHooks,textureSourcesAdded:0,samplerSlotsAdded:0});
}
