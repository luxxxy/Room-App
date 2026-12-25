from pathlib import Path
import re
import urllib.request
root = Path("app/src/main/assets")
base = "https://cdn.jsdelivr.net/npm/three@0.160.0/"
scene = root / "room.html"
queue = [scene]
seen = set()
while queue:
    p = queue.pop()
    if p in seen:
        continue
    seen.add(p)
    s = p.read_text(encoding="utf-8")
    def replace(m):
        url = m.group(0)
        rel = url[len(base):]
        dest = root / "three" / rel
        if not dest.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            with urllib.request.urlopen(url, timeout=60) as response:
                dest.write_bytes(response.read())
        queue.append(dest)
        import os
        return "./" + os.path.relpath(dest, p.parent)
    s = re.sub(re.escape(base) + r"[A-Za-z0-9_./-]+\.js", replace, s)
    p.write_text(s, encoding="utf-8")


# Room 5.42: one planar render per coplanar group, with correct projection.
s = scene.read_text(encoding="utf-8")
s = s.replace("Room 5.21","Room 5.42").replace("ROOM 5.21","ROOM 5.42")
s = s.replace("textureWidth:1024,textureHeight:1024,clipBias:.001","textureWidth:1024,textureHeight:1024,clipBias:.001")
anchor = "// 5.14: reduce transparent overdraw"
assert anchor in s
s = s.replace(anchor, """
scene.updateMatrixWorld(true);
const groups523=[];
for(const ref of displayMirrors516){
 const normal=new T.Vector3(0,0,1).transformDirection(ref.matrixWorld);
 const pos=new T.Vector3().setFromMatrixPosition(ref.matrixWorld);
 let g=groups523.find(q=>q.normal.dot(normal)>.99999&&Math.abs(q.distance-normal.dot(pos))<.002);
 if(!g){g={normal,distance:normal.dot(pos),source:null,frame:-1};groups523.push(g);}
 const original=ref.onBeforeRender;
 const ownTexture=ref.material.uniforms.tDiffuse.value;
 const inv=new T.Matrix4();
 ref.onBeforeRender=function(renderer,scene,camera,...rest){
 const frame=renderer.info.render.frame;
 if(!g.source||g.frame!==frame){
 this.material.uniforms.tDiffuse.value=ownTexture;
 const others=[mirror284,tvReflect292,...displayMirrors516];
 const states=others.map(o=>o.visible);
 others.forEach(o=>{if(o!==this)o.visible=false;});
 try{original.call(this,renderer,scene,camera,...rest);}
 finally{others.forEach((o,i)=>o.visible=states[i]);}
 g.source=this;g.frame=renderer.info.render.frame;
 }else if(g.source!==this){
 this.material.uniforms.tDiffuse.value=g.source.material.uniforms.tDiffuse.value;
 this.material.uniforms.textureMatrix.value.copy(g.source.material.uniforms.textureMatrix.value).multiply(inv.copy(g.source.matrixWorld).invert()).multiply(this.matrixWorld);
 }
 };
}
""" + anchor)
scene.write_text(s,encoding="utf-8")

# Remove detached duplicate desk edge; the extruded tabletop already has a bevel.
s=scene.read_text(encoding="utf-8")
s=s.replace("mesh(new T.TubeGeometry(edgeCurve,256,.0018,6,true),deskEdge,0,0,0,desk);","// duplicate edge removed")
s=s.replace("textureWidth:1024,textureHeight:1024,clipBias:.001","textureWidth:768,textureHeight:768,clipBias:.001")
s=s.replace("const frame=renderer.info.render.frame;","const frame=Math.floor(performance.now()/50);")
s=s.replace("g.frame=renderer.info.render.frame;","g.frame=frame;")
s=s.replace("if(!g.source||g.frame!==frame){","if(!g.source||g.frame!==frame){")
s=s.replace("}else if(g.source!==this){","}else if(g.source!==this){")
s=s.replace("initLOD389();","deskLam.roughness=.84;deskEdge.roughness=.8;initLOD389();")
scene.write_text(s,encoding="utf-8")

# 5.42 material and reflection pass
s=scene.read_text(encoding="utf-8")
anchor="initLOD389();"
assert anchor in s
s=s.replace(anchor,"""
deskLam.map=wood.map;deskLam.color.setHex(0xb9a39a);deskLam.roughness=.82;
deskEdge.roughness=.82;seatFabric.roughness=.98;tubeDark.roughness=.56;
wm.roughness=.76;wm.envMapIntensity=.24;trim.roughness=.78;
doorFinish302.roughness=.83;doorInset302.roughness=.85;
pvc261.roughness=.65;seal261.roughness=.94;grille261.roughness=.62;
scene.traverse(o=>{
 if(!o.isMesh)return;
 for(const m of Array.isArray(o.material)?o.material:[o.material]){
 if(!m)continue;
 if(m.userData.displayCrystal){m.opacity=.24;m.roughness=.075;m.forceSinglePass=true;m.depthWrite=false;m.envMapIntensity=.8;}
 if(m.userData.roomFloralUpholstery){m.roughness=.98;m.envMapIntensity=.08;}
 m.needsUpdate=true;
 }
});
for(const ref of displayMirrors516){
 const original=ref.onBeforeRender;
 ref.onBeforeRender=function(renderer,sc,cam,...rest){
 const old=renderer.shadowMap.autoUpdate, pending=renderer.shadowMap.needsUpdate;
 renderer.shadowMap.autoUpdate=false;renderer.shadowMap.needsUpdate=false;
 try{original.call(this,renderer,sc,cam,...rest);}
 finally{renderer.shadowMap.autoUpdate=old;renderer.shadowMap.needsUpdate=pending;}
 };
}
initLOD389();
""")
scene.write_text(s,encoding="utf-8")

# 5.42: stable cutout lace and restrained television standby screen.
s=scene.read_text(encoding="utf-8")
s=s.replace("screenMat.emissive.setHex(tvOn292?0x477cc9:0);screenMat.emissiveIntensity=tvOn292?1.8:0","screenMat.emissive.setHex(tvOn292?0x243b51:0);screenMat.emissiveIntensity=tvOn292?.65:0")
s=s.replace("l.intensity=tvOn292?3.2:0;l.castShadow=tvOn292","l.intensity=tvOn292?.65:0;l.castShadow=false")
s=s.replace("initLOD389();","curtain.transparent=false;curtain.opacity=1;curtain.alphaTest=.57;curtain.depthWrite=true;curtain.alphaToCoverage=true;curtain.needsUpdate=true;wm.color.multiplyScalar(.84);initLOD389();")
scene.write_text(s,encoding="utf-8")

# 5.42: daylight bounce, stable lace and targeted shadow corrections.
s=scene.read_text(encoding="utf-8")
def required(old,new):
    global s
    assert old in s, old
    s=s.replace(old,new,1)
# Room 6.0: retain current source lighting coefficients.
assert "diffuse303.intensity=.001+.22*d+.13*l+(tvOn292?.012:0);" in s
required("day.intensity=.70*d*sun361;","day.intensity=.58*d*sun361;")
required("curtain.transparent=false;curtain.opacity=1;curtain.alphaTest=.57;curtain.depthWrite=true;curtain.alphaToCoverage=true;","curtain.transparent=true;curtain.opacity=.72;curtain.alphaTest=.025;curtain.depthWrite=false;curtain.alphaToCoverage=false;curtain.forceSinglePass=true;curtain.roughness=1;curtain.metalness=0;")
required("const o=sewnPillow520(-2.035,0,z,.23,.43,.46,m);","const o=sewnPillow520(-2.035,0,z,.23,.43,.46,m);o.material.side=T.FrontSide;o.material.color.setHex(0xffffff);o.material.envMapIntensity=.18;o.receiveShadow=false;")
required("const frame=Math.floor(performance.now()/50);","const frame=Math.floor(performance.now()/80);")
scene.write_text(s,encoding="utf-8")

# 5.42: reflection pass isolation and outward pillow rim winding.
s=scene.read_text(encoding="utf-8")
required("idx.push(a,b,a+layer,b,b+layer,a+layer);","idx.push(a,a+layer,b,b,a+layer,b+layer);")
required("o.material.envMapIntensity=.18;o.receiveShadow=false;","o.material.envMapIntensity=.18;o.receiveShadow=true;")
# Skip auxiliary render targets and avoid sharing stale texture matrices across sources.
required("const frame=Math.floor(performance.now()/80);","if(renderer.getRenderTarget()!==null||scene.overrideMaterial)return;const frame=Math.floor(performance.now()/65);")
required("if(!g.source||g.frame!==frame){","if(!g.source||g.frame!==frame){")
required("const ownTexture=ref.material.uniforms.tDiffuse.value;","const ownTexture=ref.material.uniforms.tDiffuse.value;")
# Prevent TV and other mirrors from launching nested renders in auxiliary passes.
required("// 5.14: reduce transparent overdraw", """
for(const ref of [mirror284,tvReflect292]){
 const render=ref.onBeforeRender;
 ref.onBeforeRender=function(renderer,sc,cam,...rest){
 if(renderer.getRenderTarget()!==null||sc.overrideMaterial)return;
 const old=renderer.shadowMap.autoUpdate,pending=renderer.shadowMap.needsUpdate;
 renderer.shadowMap.autoUpdate=false;renderer.shadowMap.needsUpdate=false;
 try{render.call(this,renderer,sc,cam,...rest);}
 finally{renderer.shadowMap.autoUpdate=old;renderer.shadowMap.needsUpdate=pending;}
 };
}
// 5.14: reduce transparent overdraw""")
# Softer contact shadow gradient, retaining existing furniture footprints.
required("ag.addColorStop(0,'rgba(40,28,20,.58)');ag.addColorStop(.55,'rgba(40,28,20,.24)');","ag.addColorStop(0,'rgba(32,27,23,.46)');ag.addColorStop(.55,'rgba(32,27,23,.18)');")
scene.write_text(s,encoding="utf-8")

# 5.42: smooth cloth surface normals independently of the thin edge.
s=scene.read_text(encoding="utf-8")
required("out.setIndex(idx);out.computeVertexNormals();return out;","out.setIndex(idx);out.computeVertexNormals();const nn=out.attributes.normal;for(let i=0;i<N;i++){nn.setXYZ(i,n.getX(i),n.getY(i),n.getZ(i));nn.setXYZ(i+N,-n.getX(i),-n.getY(i),-n.getZ(i));}nn.needsUpdate=true;return out;")
required("const mm=m.clone();mm.side=T.DoubleSide;mesh(thicken29(g,.004),mm,0,0,0);","const mm=m.clone();mm.side=T.FrontSide;mm.roughness=.97;mesh(thicken29(g,.004),mm,0,0,0);")
required("m.opacity=.24;m.roughness=.075;m.forceSinglePass=true;","m.opacity=.15;m.roughness=.045;m.forceSinglePass=true;")
# A stable source owns each reflection target; no time bucket can change it mid-frame.
required("const frame=Math.floor(performance.now()/65);","const frame=mirrorFrame534;")
required("const groups523=[];","let mirrorFrame534=0;const groups523=[];")
required(" r.render(scene,camera);"," mirrorFrame534++;r.render(scene,camera);")
scene.write_text(s,encoding="utf-8")

# 5.42: quilt drape follows the mattress edge, with continuous curvature.
s=scene.read_text(encoding="utf-8")
required("const quiltGeo=new T.PlaneGeometry(1.02,1.20,40,36);","const quiltGeo=new T.PlaneGeometry(1.02,1.20,40,36);")
required("const z=-1.95+Math.min(v,.70)*1.02+.075*Math.sin(bend*Math.PI/2);","const z=-1.95+Math.min(v,.70)*1.02+.075*Math.sin(bend*Math.PI/2)+.008*bend*Math.sin(u*11);")
required("const y=.598+.043*fold*(1-bend)+.008*Math.sin(u*19+v*5)*edge*(1-bend)-.36*bend*bend+.008*Math.sin(u*24)*bend;","const y=.598+.032*fold*(1-bend)+.007*Math.sin(u*19+v*5)*edge*(1-bend)-.32*bend*bend+.006*Math.sin(u*24)*bend;")
required("quiltMat.side=T.DoubleSide;quiltMat.userData.roomFabricFix535=true;mesh(thicken29(quiltGeo,.012)","quiltMat.side=T.FrontSide;quiltMat.userData.roomFabricFix535=true;mesh(thicken29(quiltGeo,.008)")
required("pi.push(a,b,a+layer,b,b+layer,a+layer);","pi.push(a,a+layer,b,b,a+layer,b+layer);")
# Retain a modest camera clearance around the fan base.
required("Math.hypot(x-fg.position.x,z-fg.position.z)>.37","Math.hypot(x-fg.position.x,z-fg.position.z)>.43")
scene.write_text(s,encoding="utf-8")

# 5.42: fan guard continuous spokes and smoother blade surfaces.
s=scene.read_text(encoding="utf-8")
required("new T.TorusGeometry(rr,.0018,6,64)","new T.TorusGeometry(rr,.0018,8,128)")
required("new T.TubeGeometry(new T.CatmullRomCurve3(pts),8,.00135,5,false)","new T.TubeGeometry(new T.CatmullRomCurve3(pts,false,'centripetal'),24,.00155,8,false)")
required("wire(profile.map(p));wire(rear.map(p));","wire([...profile,...rear.slice(0,-1).reverse()].map(p));")
required("bevelSegments:1,curveSegments:16","bevelSegments:3,curveSegments:32")
required("let o=mesh(geo,white,0,0,0,rotor);","smoothSoft384(geo);const bladeMat536=white.clone();bladeMat536.roughness=.68;bladeMat536.metalness=0;let o=mesh(geo,bladeMat536,0,0,0,rotor);")
scene.write_text(s,encoding="utf-8")

# 5.42: upholstery curvature and chair shell normals.
s=scene.read_text(encoding="utf-8")
required("Math.max(8,Math.ceil(w/.055)),Math.max(8,Math.ceil(h/.045)),Math.max(8,Math.ceil(d/.055))","Math.max(16,Math.ceil(w/.025)),Math.max(16,Math.ceil(h/.025)),Math.max(16,Math.ceil(d/.025))")
required("if(kind==='seat')b+=.009*Math.max(0,v)*Math.max(0,1-u*u)*mask;","if(kind==='seat'){b+=.014*Math.max(0,v)*Math.max(0,1-u*u)*mask;b-=.004*Math.max(0,v)*Math.exp(-((u+.12)**2+t*t)*5);}")
required("if(kind==='arm'){b+=.014*Math.max(0,v)*Math.max(0,1-u*u);","if(kind==='arm'){b+=.023*Math.max(0,v)*Math.max(0,1-u*u)*(.65+.35*mask);")
required("bg.computeVertexNormals();mesh(bg,[ply,ply,ply,ply,seatFabric,ply]","smoothSoft384(bg);mesh(bg,[ply,ply,ply,ply,seatFabric,ply]")
required("rounded(0,.473,0,.407,.018,.405,seatFabric,chair,.009);","soft(0,.473,0,.407,.024,.405,seatFabric,chair,.011,'seat',2.4);")
scene.write_text(s,encoding="utf-8")

# 5.42: balance directional bounce and diffuse fill without exposure pumping.
s=scene.read_text(encoding="utf-8")
required("const dayEnergy=Math.max(0,skyPower)*.32,lampEnergy=lamp*.28","const dayEnergy=Math.max(0,skyPower)*.46,lampEnergy=lamp*.36")
# Preserve Room 6.0 bounce balance.
assert "floorBounce279.intensity*=.65;ceilingBounce279.intensity*=.55;" in s
# Room 6.0: retain current source lighting coefficients.
assert "diffuse303.intensity=.001+.22*d+.13*l+(tvOn292?.012:0);" in s
# Preserve current window fill.
assert "windowFill266.intensity=.065*d;" in s
# Preserve current exposure response.
assert "(1+d*(.06-.18*facing330))" in s
required("meterGain331*(.7+.3*correction),.78,1.25","meterGain331*(.88+.12*correction),.90,1.12")
scene.write_text(s,encoding="utf-8")


# 5.42: consolidated ceiling and reflection changes, no duplicate anchors.
s=scene.read_text(encoding="utf-8")
required("box(0,2.735,0,5.1,.15,5.8,wall);","box(0,2.73,0,5.12,.16,5.82,wall);")
required("rounded(0,2.644,0,len,.012,.014,upper415,g,.003);","rounded(0,2.651,-.005,len,.006,.008,upper415,g,.001);")
required("if(!g.source||g.frame!==frame){","if(!g.source||(g.frame!==frame&&performance.now()-(g.updated??-Infinity)>=50)){")
required("g.source=this;g.frame=frame;","g.source=this;g.frame=frame;g.updated=performance.now();")
scene.write_text(s,encoding="utf-8")

# 5.42: restore original pillow winding and albedo, isolate ceiling shadows, refine TV.
s=scene.read_text(encoding="utf-8")
required("idx.push(a,a+layer,b,b,a+layer,b+layer);","idx.push(a,b,a+layer,b,b+layer,a+layer);")
required("pi.push(a,a+layer,b,b,a+layer,b+layer);","pi.push(a,b,a+layer,b,b+layer,a+layer);")
required("o.material.side=T.FrontSide;o.material.color.setHex(0xffffff);o.material.envMapIntensity=.18;o.receiveShadow=true;","o.material.side=T.FrontSide;o.material.envMapIntensity=.18;o.receiveShadow=false;")
required("screenMat.color.setHex(0x08070a);screenMat.roughness=.28;","screenMat.color.setHex(0x18191c);screenMat.roughness=.20;")
required("tvReflect292.position.set(2.406,1.78,.02);","tvReflect292.position.set(2.418,1.78,.02);")
required("let tv=box(2.44,1.78,.02,.065,.68,1.17,black.clone());","let tv=box(2.445,1.78,.02,.046,.68,1.17,black.clone());")
required("ceiling.rotation.x=Math.PI/2;","ceiling.rotation.x=Math.PI/2;ceiling.castShadow=false;ceiling.receiveShadow=false;")
scene.write_text(s,encoding="utf-8")

# Separate ceiling slab and finish; keep television trim flush with screen.
s=scene.read_text(encoding="utf-8")
required("box(0,2.73,0,5.12,.16,5.82,wall);","box(0,2.77,0,5.12,.16,5.82,new T.MeshStandardMaterial({color:0xffffff,roughness:.95}));")
required("mirror284.position.set(0,2.648,0);","mirror284.position.set(0,2.643,0);")
required("mirror284.visible=true;mirror284.material.uniforms.reflectionMix284","mirror284.visible=false;mirror284.material.uniforms.reflectionMix284")
required("tvReflect292.position.set(2.418,1.78,.02);","tvReflect292.position.set(2.421,1.78,.02);")
required("rounded(2.404,1.78,z,.012,.68,.009,edge414","rounded(2.422,1.78,z,.004,.68,.009,edge414")
required("rounded(2.404,y,.02,.012,.009,1.17,edge414","rounded(2.422,y,.02,.004,.009,1.17,edge414")
scene.write_text(s,encoding="utf-8")

# Separate emissive LCD from the opaque television chassis.
s=scene.read_text(encoding="utf-8")
required("let screenMat=tv.material;","let screenMat=tv.material.clone();tv.material.color.setHex(0x171719);tv.material.roughness=.65;tv.material.metalness=0;const lcd544=box(2.420,1.78,.02,.004,.654,1.144,screenMat);lcd544.castShadow=false;lcd544.receiveShadow=false;")
required("tvReflect292.position.set(2.421,1.78,.02);","tvReflect292.position.set(2.417,1.78,.02);")
required("new T.PlaneGeometry(1.158,.665)","new T.PlaneGeometry(1.144,.654)")
required("rounded(2.422,1.78,z,.004,.68,.009,edge414","rounded(2.420,1.78,z,.004,.68,.009,edge414")
required("rounded(2.422,y,.02,.004,.009,1.17,edge414","rounded(2.420,y,.02,.004,.009,1.17,edge414")
scene.write_text(s,encoding="utf-8")

# 5.44: diffuse daylight and stable shadow bias; no additional shadow maps.
s=scene.read_text(encoding="utf-8")
# Room 6.0: retain current source lighting coefficients.
assert "diffuse303.intensity=.001+.22*d+.13*l+(tvOn292?.012:0);" in s
required("diffuse303.groundColor.setHex(0xb6a28e).lerp(warm306,l*.30);","diffuse303.groundColor.setHex(0xc5b9aa).lerp(warm306,l*.22);")
# Preserve Room 6.0 bounce balance.
assert "floorBounce279.intensity*=.65;ceilingBounce279.intensity*=.55;" in s
# Retain current shadow bias settings.
assert "day.shadow.normalBias=.003;" in s and "day.shadow.normalBias=.004;" in s
required("light.shadow.normalBias=.012;","light.shadow.normalBias=.008;")
required("meterGain331*(.88+.12*correction),.90,1.12","meterGain331*(.94+.06*correction),.94,1.08")
scene.write_text(s,encoding="utf-8")

# Spatial daylight: reuse existing visibility atlas and surface normals.
s=scene.read_text(encoding="utf-8")
required("float contact312=mix(0.72,1.0,corner416);","float contact312=mix(0.84,1.0,corner416);")
required("0.48*contact312,roomDay281","0.68*contact312,roomDay281")
# Preserve current indirect/contact lighting.
assert "directional316*1.15*mix(0.55,1.0,vis313)" in s
required("float dynamicContact332=mix(0.72,1.0,corner416);","float dynamicContact332=mix(0.84,1.0,corner416);")
required("aoMat.opacity=.08+.18*Math.max(daylight,lampLevel278);","aoMat.opacity=.06+.12*Math.max(daylight,lampLevel278);")
required("o.material.opacity=.08+.18*Math.max(daylight,lampLevel278);","o.material.opacity=.06+.12*Math.max(daylight,lampLevel278);")
scene.write_text(s,encoding="utf-8")

# Final lighting pass: preserve contact correction in the actual frame update.
s=scene.read_text(encoding="utf-8")
# Preserve current indirect/contact lighting.
assert "aoMat.opacity=.10+.22*Math.max(d,l,spatial281.tv.value*.35);" in s
required("const desired=skyIndex===2?(on?.29:.12):.39;","const desired=skyIndex===2?(on?.29:.12):.34+.05*T.MathUtils.clamp(skyPower/1.55,0,1);")
required("Math.exp(-dt*(target330<exposure330?2.8:1.15))","Math.exp(-dt*(target330<exposure330?1.8:.85))")
required("diffuse303.color.copy(skyColor).lerp(warm306,(.12+.78*(1-d))*l);","diffuse303.color.copy(skyColor).lerp(neutral306,.22*d).lerp(warm306,(.12+.78*(1-d))*l);")
scene.write_text(s,encoding="utf-8")

# Extended window source approximation and restrained reflected color.
s=scene.read_text(encoding="utf-8")
required("float irradiance312=6.0*max(dot(wn312,dir313),0.0)*max(-dir313.z,0.0)/(dist313+1.05)*mix(0.025,1.0,vis313);","float irradiance312=5.4*max((dot(wn312,dir313)+0.12)/1.12,0.0)*max(-dir313.z,0.0)/(dist313+1.25)*mix(0.025,1.0,vis313);")
required("directional316=mix(vec3(lum329),directional316,0.86)/(1.0+0.78*lum329);","directional316=mix(vec3(lum329),directional316,0.72)/(1.0+0.78*lum329);")
# Retain current shadow bias settings.
assert "day.shadow.normalBias=.003;" in s and "day.shadow.normalBias=.004;" in s
scene.write_text(s,encoding="utf-8")

# 5.45: remove redundant TV trim; opaque chassis itself forms the bezel.
s=scene.read_text(encoding="utf-8")
required("rounded(2.405,1.445,.02,.018,.022,1.14,black,scene,.004);","/* legacy lower bezel removed */")
required("for(const z of [-.568,.608])rounded(2.420,1.78,z,.004,.68,.009,edge414,scene,.003);","/* chassis side edges form bezel */")
required("for(const y of [1.445,2.115])rounded(2.420,y,.02,.004,.009,1.17,edge414,scene,.003);","/* chassis top and bottom form bezel */")
required("const lcd544=box(2.420,1.78,.02,.004,.654,1.144,screenMat);","const lcd544=box(2.422,1.78,.02,.002,.654,1.144,screenMat);")
required("tvReflect292.position.set(2.417,1.78,.02);","tvReflect292.position.set(2.4205,1.78,.02);")
required("let hx=(i===2?-.1: .1);ball(hx,1.10,.055,.025,.025,.012,ringMat,g);let ring=mesh(new T.TorusGeometry(.025,.004,12,40),ringMat,hx,1.074,.071,g);ring.scale.y=1.25;","/* obsolete static handles removed; moving doors carry their own hardware */")
# Preserve opaque-only table shadow handling.
assert "table.traverse(o=>{if(o.isMesh){const opaque=!Array.isArray(o.material)&&!o.material.transparent;o.receiveShadow=opaque;if(o.geometry.type==='TorusGeometry'||!opaque)o.castShadow=false;else o.castShadow=true;}});" in s
scene.write_text(s,encoding="utf-8")

# 5.45: cloth faces and stable diffuse response.
s=scene.read_text(encoding="utf-8")
# Retain current fabric material and GI shader without legacy emissive injection.
assert "m.roughness=.96;m.metalness=0;m.envMapIntensity=.10;m.bumpMap=weave;m.bumpScale=.00045;" in s
required("quiltMat.side=T.FrontSide;quiltMat.userData.roomFabricFix535=true;mesh(thicken29(quiltGeo,.008)","quiltMat.side=T.DoubleSide;quiltMat.userData.roomFabricFix535=true;mesh(thicken29(quiltGeo,.008)")
required("const quiltGeo=new T.PlaneGeometry(1.02,1.20,40,36);","const quiltGeo=new T.PlaneGeometry(1.02,1.20,40,36);")
scene.write_text(s,encoding="utf-8")

# 5.46: remove external hinge plates, restore handles and eliminate legacy overlaps.
s=scene.read_text(encoding="utf-8")
required("/* obsolete static handles removed; moving doors carry their own hardware */","let hx=(i===2?-.1: .1);ball(hx,1.10,.055,.025,.025,.012,ringMat,g);let ring=mesh(new T.TorusGeometry(.025,.004,12,40),ringMat,hx,1.074,.071,g);ring.scale.y=1.25;")
required("rounded(-sign*.027,y,-.021,.048,.065,.012,hingeMetal,g,.004);","/* concealed hinge */")
required("mesh(new T.CylinderGeometry(.008,.008,.055,12),rail,0,y,-.012,g);","/* concealed hinge pin */")
required("rounded(g.position.x-sign*.026,y,-.052,.048,.055,.014,hingeMetal,g.parent,.004);","/* concealed hinge plate */")
required("for(const y of [1.451,2.109])rounded(2.404,y,.02,.008,.009,1.155,polymer46,scene,.002);","/* redundant TV horizontal trim removed */")
required("for(const z of [-.556,.596])rounded(2.404,1.78,z,.008,.65,.009,polymer46,scene,.002);","/* redundant TV vertical trim removed */")
required("box(0,.60,0,.16,.025,.07,black,table);","/* obsolete tabletop placeholder removed */")
required("box(0,0,.023,w,h,.015,mat(0xffffff,.8,0,key),g)","const artMat=mat(0xffffff,.95,0,key);artMat.emissiveMap=artMat.map;artMat.emissive.setHex(0xffffff);artMat.emissiveIntensity=.08;box(0,0,.023,w,h,.015,artMat,g)")
scene.write_text(s,encoding="utf-8")

# 5.47 batch: mobile reflection budget, fabric folds and stable materials.
s=scene.read_text(encoding="utf-8")
required("tvReflect292.visible=!tvOn292&&(skyIndex!==2||lampLevel278>.08);","tvReflect292.visible=!tvOn292&&(window.roomShadowQuality293??1)===2&&(skyIndex!==2||lampLevel278>.08);")
required("tvReflect292.visible=!tvOn292;","tvReflect292.visible=!tvOn292&&(window.roomShadowQuality293??1)===2;")
required("const quiltGeo=new T.PlaneGeometry(1.02,1.20,40,36);","const quiltGeo=new T.PlaneGeometry(1.02,1.20,40,36);")
required("const z=-1.95+Math.min(v,.70)*1.02+.075*Math.sin(bend*Math.PI/2)+.008*bend*Math.sin(u*11);","const z=-1.95+Math.min(v,.70)*1.02+.075*Math.sin(bend*Math.PI/2)+.012*bend*bend;")
required("const y=.598+.032*fold*(1-bend)+.007*Math.sin(u*19+v*5)*edge*(1-bend)-.32*bend*bend+.006*Math.sin(u*24)*bend;","const y=.598+.034*fold*(1-bend)+.005*Math.sin(u*19+v*5)*edge*(1-bend)-.32*bend*bend+.005*Math.sin(u*24)*bend;")
required("const mm=m.clone();mm.side=T.FrontSide;mm.roughness=.97;mesh(thicken29(g,.004),mm,0,0,0);","const mm=m.clone();mm.side=T.DoubleSide;mm.roughness=.97;mm.metalness=0;mm.userData.roomFabricFix535=true;mesh(thicken29(g,.004),mm,0,0,0);")
required("if(t-shadowTick260>=120)","if(t-shadowTick260>=180)")
# Retain current fabric material and GI shader without legacy emissive injection.
assert "m.roughness=.96;m.metalness=0;m.envMapIntensity=.10;m.bumpMap=weave;m.bumpScale=.00045;" in s
scene.write_text(s,encoding="utf-8")

# 5.47 batch 2: quality-dependent cabinet mirrors and less redundant GI work.
s=scene.read_text(encoding="utf-8")
required("textureWidth:768,textureHeight:768,clipBias:.001","textureWidth:512,textureHeight:512,clipBias:.001")
required("ceiling284();reflections350(t);","ceiling284();reflections350(t);for(let i=0;i<displayMirrors516.length;i++){const planar=(window.roomShadowQuality293??1)===2;displayMirrors516[i].visible=planar;rearPanels516[i].visible=!planar;}")
required("if(t-poll348<250)return;","if(t-poll348<400)return;")
required("t-changed348>2500&&t-lastBake348>30000","t-changed348>3500&&t-lastBake348>45000")
required("t-changed348>1100&&t-lastBake348>12000","t-changed348>1800&&t-lastBake348>18000")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 3: robust picking and collision substeps.
s=scene.read_text(encoding="utf-8")
required("if(!hits.length)return null;let o=hits[0].object;","const hit=hits.find(h=>{let o=h.object;while(o){if(!o.visible)return false;o=o.parent;}return true;});if(!hit)return null;let o=hit.object;")
required("const dx=x-m.g.position.x,dz=z-m.g.position.z,k=Math.min(1,dt*1.1/Math.max(.001,Math.hypot(dx,dz)));","const dx=x-m.g.position.x,dz=z-m.g.position.z,k=Math.min(1,Math.min(dt,.035)*1.1/Math.max(.001,Math.hypot(dx,dz)));")
required("camera.getWorldDirection(forward259);forward259.y=0;forward259.normalize();","camera.getWorldDirection(forward259);forward259.y=0;if(forward259.lengthSq()<.0001)forward259.set(-Math.sin(yaw),0,-Math.cos(yaw));forward259.normalize();")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 4: prevent inappropriate generic relief on smooth surfaces.
s=scene.read_text(encoding="utf-8")
required("if(m.roughness>=.94&&!m.bumpMap){m.bumpMap=weaveHeight;m.bumpScale=.0012;m.needsUpdate=true;}","if(m.roughness>=.94&&!m.bumpMap&&['bedpillow','linen','blanket','floral'].includes(m.userData.roomTextureKey)){m.bumpMap=weaveHeight;m.bumpScale=.0006;m.needsUpdate=true;}")
required("m.map.anisotropy=Math.min(8,r.capabilities.getMaxAnisotropy());","m.map.anisotropy=Math.min(4,r.capabilities.getMaxAnisotropy());")
required("wt411.anisotropy=4;","wt411.anisotropy=Math.min(4,r.capabilities.getMaxAnisotropy());")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 5: avoid hidden-tab rendering and nested reflections in depth prepass.
s=scene.read_text(encoding="utf-8")
required("function loop(t){window.roomMeter247?.(t);","function loop(t){if(document.hidden){prev=t;velX340=velZ340=0;requestAnimationFrame(loop);return;}window.roomMeter247?.(t);")
required("if(!o.isMesh||ms.some(m=>m&&(m.transparent||m.depthWrite===false||m.alphaTest>0)))","if(!o.isMesh||o===mirror284||o===tvReflect292||displayMirrors516.includes(o)||ms.some(m=>m&&(m.transparent||m.depthWrite===false||m.alphaTest>0)))")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 6: reset input after focus loss.
s=scene.read_text(encoding="utf-8")
required('window.addEventListener("blur",()=>{velX340=velZ340=0;});document.addEventListener("visibilitychange",()=>{velX340=velZ340=0;});','function resetInput547(){velX340=velZ340=0;for(const k of Object.keys(keys))keys[k]=false;joyStop335();}window.addEventListener("blur",resetInput547);document.addEventListener("visibilitychange",()=>{resetInput547();prev=performance.now();});')
scene.write_text(s,encoding="utf-8")

# 5.47 batch 7: suppress planar mirrors during cube probe capture.
s=scene.read_text(encoding="utf-8")
required("const shadowPending=r.shadowMap.needsUpdate;try{camera350.update(r,scene);next=env350.fromCubemap(cube350.texture);}finally{r.shadowMap.needsUpdate=shadowPending;}","const shadowPending=r.shadowMap.needsUpdate,mirrorStates547=displayMirrors516.map(o=>o.visible);displayMirrors516.forEach(o=>o.visible=false);try{camera350.update(r,scene);next=env350.fromCubemap(cube350.texture);}finally{displayMirrors516.forEach((o,i)=>o.visible=mirrorStates547[i]);r.shadowMap.needsUpdate=shadowPending;}")
required("for(const k of Object.keys(keys))keys[k]=false;joyStop335();","for(const k of Object.keys(keys))keys[k]=false;touch=null;joyStop335();")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 8: wet glass pass must not trigger planar reflections.
s=scene.read_text(encoding="utf-8")
required("try{for(const o of wetOverlays369)o.visible=false;volume365.visible=false;","const mirrors547=[mirror284,tvReflect292,...displayMirrors516],mirrorVis547=mirrors547.map(o=>o.visible),wetVis547=wetOverlays369.map(o=>o.visible);try{mirrors547.forEach(o=>o.visible=false);for(const o of wetOverlays369)o.visible=false;volume365.visible=false;")
required("finally{for(const o of wetOverlays369)o.visible=true;volume365.visible=vis;","finally{mirrors547.forEach((o,i)=>o.visible=mirrorVis547[i]);wetOverlays369.forEach((o,i)=>o.visible=wetVis547[i]);volume365.visible=vis;")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 9: adaptive geometry detail by quality tier.
s=scene.read_text(encoding="utf-8")
required("function beginLOD389(){scene.updateMatrixWorld(true);","function beginLOD389(){if((window.roomShadowQuality293??1)===2){window.roomLOD389={eligible:lod389.length,active:0,trianglesSaved:0};return;}scene.updateMatrixWorld(true);")
required("const limit=(window.roomShadowQuality293??1)===2?0:10;","const limit=(window.roomShadowQuality293??1)===0?18:12;")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 10: skip zero-displacement collision queries and clamp frame time.
s=scene.read_text(encoding="utf-8")
required("let dt=Math.min(.15,(t-prev)/1000);","let dt=Math.max(0,Math.min(.15,(t-prev)/1000));")
required("if(free(camera.position.x+dx,camera.position.z)&&movingFree247(camera.position.x+dx,camera.position.z))","if(dx!==0&&free(camera.position.x+dx,camera.position.z)&&movingFree247(camera.position.x+dx,camera.position.z))")
required("if(free(camera.position.x,camera.position.z+dz)&&movingFree247(camera.position.x,camera.position.z+dz))","if(dz!==0&&free(camera.position.x,camera.position.z+dz)&&movingFree247(camera.position.x,camera.position.z+dz))")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 11: prevent pillow shell self-intersection at gathered edges.
s=scene.read_text(encoding="utf-8")
required("side*(.004+.092*fullness+fold)","side*Math.max(.003,.004+.092*fullness+fold)")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 12: keep pillow piping aligned with the actual shell.
s=scene.read_text(encoding="utf-8")
required("rim.filter((_,i)=>i%4===0).map(i=>[(pv[i*3]+pv[(i+layer)*3])*.5,pv[i*3+1],pv[i*3+2]])","rim.filter((_,i)=>i%2===0).map(i=>[(pv[i*3]+pv[(i+layer)*3])*.5,pv[i*3+1],pv[i*3+2]])")
required("piping(pillowRim283,.0018,seam283);","piping(pillowRim283,.0015,seam283);")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 13: quilt top faces upward, thickness extends below fabric.
s=scene.read_text(encoding="utf-8")
required("quiltGeo.computeVertexNormals();const quiltMat","const qi547=quiltGeo.index.array;for(let i=0;i<qi547.length;i+=3){const q=qi547[i+1];qi547[i+1]=qi547[i+2];qi547[i+2]=q;}quiltGeo.index.needsUpdate=true;quiltGeo.computeVertexNormals();const quiltMat")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 14: allocate seam segments according to actual path complexity.
s=scene.read_text(encoding="utf-8")
required("new T.TubeGeometry(curve,64,radius,6,true)","new T.TubeGeometry(curve,Math.max(24,Math.min(256,points.length*2,Math.ceil(curve.getLength()/.012))),radius,6,true)")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 15: refresh bounds for thickened fabric and pillow shell.
s=scene.read_text(encoding="utf-8")
required("nn.needsUpdate=true;return out;","nn.needsUpdate=true;out.computeBoundingBox();out.computeBoundingSphere();return out;")
required("pillowG.setIndex(pi);pillowG.computeVertexNormals();","pillowG.setIndex(pi);pillowG.computeVertexNormals();pillowG.computeBoundingBox();pillowG.computeBoundingSphere();")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 16: exclude background time from adaptive resolution measurements.
s=scene.read_text(encoding="utf-8")
required("function meter(t){frames++;if(t-start>=1000)","function meter(t){if(t-start>2500||t<start){frames=0;start=t;low260=high260=0;return;}frames++;if(t-start>=1000)")
required("window.roomMeter247=meter;","window.roomMeter247=meter;document.addEventListener('visibilitychange',()=>{frames=0;start=performance.now();low260=high260=0;});")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 17: release auxiliary shadow buffers when changing resolution.
s=scene.read_text(encoding="utf-8")
required("if(l.shadow.map){l.shadow.map.dispose();l.shadow.map=null;}","if(l.shadow.map){l.shadow.map.dispose();l.shadow.map=null;}if(l.shadow.mapPass){l.shadow.mapPass.dispose();l.shadow.mapPass=null;}")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 18: suspend scene work during WebGL context loss.
s=scene.read_text(encoding="utf-8")
required("function loop(t){if(document.hidden){","function loop(t){if(document.hidden||r.getContext().isContextLost()){")
required("window.addEventListener(\"blur\",resetInput547);","r.domElement.addEventListener('webglcontextlost',e=>{e.preventDefault();resetInput547();});r.domElement.addEventListener('webglcontextrestored',()=>{prev=performance.now();r.shadowMap.needsUpdate=true;});window.addEventListener(\"blur\",resetInput547);")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 19: stop camera inertia when opening menus or resizing.
s=scene.read_text(encoding="utf-8")
required("function stop335(){keys={};touch=null;joyStop335();}","function stop335(){keys={};touch=null;joyStop335();velX340=velZ340=0;}")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 20: ignore transient zero-size Android viewport and redundant resize.
s=scene.read_text(encoding="utf-8")
required("onresize=()=>{camera.aspect=innerWidth/innerHeight;camera.fov=innerWidth<innerHeight?49:62;camera.updateProjectionMatrix();r.setSize(innerWidth,innerHeight)};","let resizeW547=innerWidth,resizeH547=innerHeight;onresize=()=>{const w=innerWidth,h=innerHeight;if(w<1||h<1||(w===resizeW547&&h===resizeH547))return;resizeW547=w;resizeH547=h;camera.aspect=w/h;camera.fov=w<h?49:62;camera.updateProjectionMatrix();r.setSize(w,h)};")
scene.write_text(s,encoding="utf-8")

# 5.47 batch 21: free high-quality-only render targets when leaving high quality.
s=scene.read_text(encoding="utf-8")
required("function render368(){","function render368(){if((window.roomShadowQuality293??1)!==2){if(wetTarget369){wetTarget369.dispose();wetTarget369=null;}if(depthTarget368){depthTarget368.dispose();depthTarget368=null;}}")
scene.write_text(s,encoding="utf-8")

# 5.48: remove artificial diffuse emission and remaining exposed hinge leaf.
s=scene.read_text(encoding="utf-8")
required("rounded(-sign*.027,y,-.025,.045,.055,.012,hingeMetal,g,.004);","/* remaining concealed hinge leaf */")
required("artMat.emissiveIntensity=.08;","artMat.emissiveIntensity=0;artMat.emissiveMap=null;artMat.emissive.setHex(0);")
# Retain current fabric material and GI shader without legacy emissive injection.
assert "m.roughness=.96;m.metalness=0;m.envMapIntensity=.10;m.bumpMap=weave;m.bumpScale=.00045;" in s
scene.write_text(s,encoding="utf-8")

# 5.48: ceiling receives direct shadows; keep passive switch surfaces matte.
s=scene.read_text(encoding="utf-8")
required("ceiling.castShadow=false;ceiling.receiveShadow=false;","ceiling.castShadow=false;ceiling.receiveShadow=true;")
required("const plate341=mat(0xe9e5d9,.62),rockerMat341=mat(0xf4f0e5,.48);","const plate341=mat(0xc9c5ba,.88),rockerMat341=mat(0xd2cec3,.85);for(const m of [plate341,rockerMat341]){m.userData.roomSwitchPlastic549=true;m.envMapIntensity=0;m.emissive.setHex(0);m.emissiveIntensity=0;}")
scene.write_text(s,encoding="utf-8")

# 5.48: prevent indirect lighting from washing out occluded surfaces.
s=scene.read_text(encoding="utf-8")
# Preserve current indirect/contact lighting.
assert "directional316*1.15*mix(0.55,1.0,vis313)" in s
required("float occlusion281=mix(0.82,1.0,corner416);","float occlusion281=mix(0.60,1.0,corner416);")
required("float contact312=mix(0.84,1.0,corner416);","float contact312=mix(0.52,1.0,corner416);")
scene.write_text(s,encoding="utf-8")

# 5.48: isolate fan plastic from shared white material and soften lamp emission.
s=scene.read_text(encoding="utf-8")
required("bladeMat536.roughness=.68;bladeMat536.metalness=0;","bladeMat536.color.setHex(0xc8c5bb);bladeMat536.roughness=.85;bladeMat536.metalness=0;bladeMat536.emissive.setHex(0);bladeMat536.emissiveIntensity=0;bladeMat536.userData.roomFanPlastic549=true;")
required("ball(0,1.24,.126,.069,.069,.018,white,fg);","const hubMat548=mat(0xc8c5bb,.85,0);hubMat548.userData.roomFanPlastic549=true;ball(0,1.24,.126,.069,.069,.018,hubMat548,fg);")
required("glow.emissiveIntensity=1.65*lampLevel278;","glow.emissiveIntensity=.85*lampLevel278;")
scene.write_text(s,encoding="utf-8")

# 5.48: restore shadow reception on pillows and casting on solid table parts.
s=scene.read_text(encoding="utf-8")
required("o.material.side=T.FrontSide;o.material.envMapIntensity=.18;o.receiveShadow=false;","o.material.side=T.FrontSide;o.material.envMapIntensity=.18;o.receiveShadow=true;o.castShadow=true;")
# Preserve opaque-only table shadow handling.
assert "table.traverse(o=>{if(o.isMesh){const opaque=!Array.isArray(o.material)&&!o.material.transparent;o.receiveShadow=opaque;if(o.geometry.type==='TorusGeometry'||!opaque)o.castShadow=false;else o.castShadow=true;}});" in s
required("if(t-shadowTick260>=180)","if(t-shadowTick260>=((window.roomShadowQuality293??1)===2?80:180))")
required("if(sig352!==loop.shadowState352)","if(sig352!==loop.shadowState352||((window.roomShadowQuality293??1)===2&&running))")
scene.write_text(s,encoding="utf-8")

# 5.48: remove duplicate wardrobe hinge hardware from later detail pass.
s=scene.read_text(encoding="utf-8")
required("if(!f.slide&&(f.label==='Шкаф'||f.label.includes('Нижняя')))","if(!f.slide&&f.label.includes('Нижняя'))")
scene.write_text(s,encoding="utf-8")

# 5.48: preserve the spatial lighting shader on fabric instead of replacing it with a no-op.
s=scene.read_text(encoding="utf-8")
# Retain current fabric material and GI shader without legacy emissive injection.
assert "m.roughness=.96;m.metalness=0;m.envMapIntensity=.10;m.bumpMap=weave;m.bumpScale=.00045;" in s
scene.write_text(s,encoding="utf-8")

# 5.48: correct outward winding of the sewn pillow perimeter.
s=scene.read_text(encoding="utf-8")
required("idx.push(a,b,a+layer,b,b+layer,a+layer);","idx.push(a,a+layer,b,b,a+layer,b+layer);")
scene.write_text(s,encoding="utf-8")

# 5.48: reduce sharp specular peaks on chandelier hardware and crystals.
s=scene.read_text(encoding="utf-8")
required("color:0xc9c6c1,metalness:.94,roughness:.16","color:0xc9c6c1,metalness:.78,roughness:.46")
required("color:0xf4f3ef,metalness:0,roughness:.035,clearcoat:1,transparent:true,opacity:.32,depthWrite:false","color:0xf4f3ef,metalness:0,roughness:.18,clearcoat:.35,clearcoatRoughness:.24,transparent:true,opacity:.32,depthWrite:false")
scene.write_text(s,encoding="utf-8")

# 5.48: mount wardrobe ring pulls at a consistent distance from the free door edge.
s=scene.read_text(encoding="utf-8")
required("let hx=(i===2?-.1: .1);ball(hx,1.10,.055,.025,.025,.012,ringMat,g);let ring=mesh(new T.TorusGeometry(.025,.004,12,40),ringMat,hx,1.074,.071,g);ring.scale.y=1.25;","let hx=(i===2?-1:1)*(w/2-.075);ball(hx,1.10,.047,.018,.018,.009,ringMat,g);ball(hx,1.092,.061,.008,.009,.012,ringMat,g);let ring=mesh(new T.TorusGeometry(.022,.0035,12,40),ringMat,hx,1.069,.065,g);ring.scale.y=1.18;")
scene.write_text(s,encoding="utf-8")

# 5.48: continue refreshing moving shadows during fan spin-down.
s=scene.read_text(encoding="utf-8")
required("((window.roomShadowQuality293??1)===2&&running)","((window.roomShadowQuality293??1)===2&&(running||Math.abs(fanSpeed)>.05))")
scene.write_text(s,encoding="utf-8")

# 5.48: prevent the final local ceiling override from undoing shadow reception.
s=scene.read_text(encoding="utf-8")
required("cm.normalMap=null;cm.bumpMap=null;cm.roughnessMap=null;cm.roughness=.32;","cm.normalMap=null;cm.bumpMap=null;cm.roughnessMap=null;cm.roughness=.92;")
required("cm.metalness=0;cm.envMapIntensity=0;ceiling.receiveShadow=false;cm.needsUpdate=true;","cm.metalness=0;cm.envMapIntensity=0;roomMaterials278.delete(cm);ceiling.receiveShadow=true;cm.needsUpdate=true;")
scene.write_text(s,encoding="utf-8")

# 5.48: keep fabric reflection intensity consistent with the room dielectric cap.
s=scene.read_text(encoding="utf-8")
required("m.envMapIntensity=.22;roomMaterials278.set(m,.22);m.needsUpdate=true;","m.envMapIntensity=.12;roomMaterials278.set(m,.12);m.needsUpdate=true;")
scene.write_text(s,encoding="utf-8")

# 5.48: explicitly preserve shadow participation of upholstered sofa geometry.
s=scene.read_text(encoding="utf-8")
required("smoothSoft384(g);const o=mesh(g,m,x,y,z);return kind==='pillow'?o:sofaUV(o,w,h,d);","smoothSoft384(g);g.computeBoundingBox();g.computeBoundingSphere();const o=mesh(g,m,x,y,z);o.castShadow=true;o.receiveShadow=true;return kind==='pillow'?o:sofaUV(o,w,h,d);")
scene.write_text(s,encoding="utf-8")

# 5.48: explicitly preserve pillow texture color space and refresh UV sampling.
s=scene.read_text(encoding="utf-8")
required("m.map.wrapS=m.map.wrapT=T.ClampToEdgeWrapping;m.map.repeat.set(1,1);m.map.offset.set(0,0);","m.map.colorSpace=T.SRGBColorSpace;m.map.wrapS=m.map.wrapT=T.ClampToEdgeWrapping;m.map.repeat.set(1,1);m.map.offset.set(0,0);m.map.needsUpdate=true;")
scene.write_text(s,encoding="utf-8")

# 5.48: enforce passive switch material settings after global material processing.
s=scene.read_text(encoding="utf-8")
required("start277().catch(","for(const m of [plate341,rockerMat341]){m.envMapIntensity=0;roomMaterials278.set(m,0);m.emissive.setHex(0);m.emissiveIntensity=0;m.metalness=0;m.roughness=.88;m.needsUpdate=true;}\nstart277().catch(")
scene.write_text(s,encoding="utf-8")

# Material registry pilot: artwork and passive surfaces, applied after legacy overrides.
s=scene.read_text(encoding="utf-8")
required("ringMat=mat(0x9b8060,.35,.72);","ringMat=mat(0x9b8060,.35,.72);ringMat.userData.roomAgedBrass549=true;")
required("const crystal284=new T.MeshPhysicalMaterial(","chrome284.userData.roomChrome549=true;const crystal284=new T.MeshPhysicalMaterial(")
required("let glow=new T.MeshStandardMaterial","crystal284.userData.roomCrystal549=true;let glow=new T.MeshStandardMaterial")
required("window.roomShadowQuality293=mode;","window.roomShadowQuality293=mode;window.roomMaterialSystem549?.updateQuality();")
required("lighting278.localProbe354=false;probeActive355.value=0;probeBlend356.value=0;pending356=null;key350='';return;","lighting278.localProbe354=false;probeActive355.value=0;probeBlend356.value=0;pending356=null;key350='';if(reflections350.target){last350=-Infinity;probeSecond356.value=fallback350;reflections350.target.dispose();reflections350.target=null;}if(targetSecond356){probeSecond356.value=fallback350;targetSecond356.dispose();targetSecond356=null;}if(cube350){last350=-Infinity;cube350.dispose();cube350=null;camera350=null;}if(env350){env350.dispose();env350=null;}if(envLevel278===1){const env=.002+.285*T.MathUtils.clamp(skyPower/1.85,0,1)+.17*lampLevel278+(tvOn292?.018:0);for(const [m,base] of roomMaterials278)m.envMapIntensity=base*env;envLevel278=env;}return;")
required("pending356=null;console.warn('Reflection probe',e);","pending356=null;key350='';probeSecond356.value=fallback350;console.warn('Reflection probe',e);")
required("start277().catch(", """const roomMaterialSystem549=(()=>{
 const profiles=Object.freeze({
  artwork:{roughness:.92,metalness:0,env:.28},
  textile:{roughness:.94,metalness:0,env:.22},
  upholstery:{roughness:.96,metalness:0,env:.18},
  linen:{roughness:.91,metalness:0,env:.24},
  pillow:{roughness:.98,metalness:0,env:.22},
  wallpaper:{roughness:.96,metalness:0,env:.08},
  plastic:{roughness:.82,metalness:0,env:.10},
  fanPlastic:{roughness:.88,metalness:0,env:.04},
  wood:{roughness:.78,metalness:0,env:.22},
  veneer:{roughness:.62,metalness:0,env:.26},
  lacqueredWood:{roughness:.48,metalness:0,env:.32},
  brass:{roughness:.38,metalness:.85,env:.65},
  steel:{roughness:.42,metalness:.88,env:.65},
  agedBrass:{roughness:.48,metalness:.72,env:.48},
  chrome:{roughness:.46,metalness:.78,env:.45},
  glass:{roughness:.12,metalness:0,env:.35},
  crystal:{roughness:.23,metalness:0,env:.22}
 });
 const registry=new Map();
 const shaderAudit=new Map();
 const textureCache=new Map();
 function canonicalTexture(t){
  if(!t)return t;
  const source=t.source?.uuid||t.uuid;
  const key=[source,t.colorSpace,t.wrapS,t.wrapT,t.repeat.x,t.repeat.y,t.offset.x,t.offset.y,t.rotation,t.center.x,t.center.y,t.flipY,t.minFilter,t.magFilter,t.anisotropy,t.channel,t.mapping,t.generateMipmaps,t.premultiplyAlpha,t.unpackAlignment,t.format,t.type,t.internalFormat,t.compareFunction,t.matrixAutoUpdate,...t.matrix.elements].join(':');
  if(textureCache.has(key))return textureCache.get(key);
  textureCache.set(key,t);return t;
 }
 function apply(m,kind){
  const p=profiles[kind];if(!p||!m?.isMeshStandardMaterial||registry.get(m)===kind)return;
  m.roughness=p.roughness;m.metalness=p.metalness;
  // Legacy roughness textures were calibrated against a scalar of 1.
  // Avoid multiplying the new absolute roughness by that old calibration.
  if(m.roughnessMap)m.roughnessMap=null;
  if(m.metalnessMap)m.metalnessMap=null;
  m.emissive.setHex(0);m.emissiveIntensity=0;m.emissiveMap=null;
  m.envMapIntensity=p.env*(typeof envLevel278==='number'&&envLevel278>=0?envLevel278:1);roomMaterials278.set(m,p.env);
  if(m.isMeshPhysicalMaterial&&p.metalness===0){
   const f0={artwork:.035,textile:.022,upholstery:.022,linen:.025,pillow:.022,wallpaper:.024,plastic:.033,fanPlastic:.03,wood:.03,veneer:.035,lacqueredWood:.04,glass:.04,crystal:.04}[kind];
   if(f0!==undefined){const root=Math.sqrt(f0);m.ior=(1+root)/(1-root);m.specularIntensity=1;}
  }
  if(m.map){if(m.map.colorSpace!==T.SRGBColorSpace){m.map.colorSpace=T.SRGBColorSpace;m.map.needsUpdate=true;}m.map=canonicalTexture(m.map);}
  for(const slot of ['normalMap','bumpMap','aoMap','lightMap','alphaMap']){
   if(m[slot])m[slot]=canonicalTexture(m[slot]);
  }
  const shaderKey=String(m.customProgramCacheKey());
  if(shaderKey.includes('f0388:')){
   const prior=m.onBeforeCompile;
   m.onBeforeCompile=function(shader,renderer){
    prior.call(this,shader,renderer);
    shader.fragmentShader=shader.fragmentShader.replace(/material\\.specularColor \\*= [0-9.]+;/g,'');
   };
   const normalizedKey=shaderKey.replace(/f0388:[0-9.]+/g,'f0388:neutral');
   m.customProgramCacheKey=()=>normalizedKey+'|material549-native-fresnel';
  }
  shaderAudit.set(m,{kind,legacyFresnel:shaderKey.includes('f0388:'),localFabric:shaderKey.includes('fabric-local-535'),customHook:m.onBeforeCompile!==T.Material.prototype.onBeforeCompile});
  m.userData.roomMaterialProfile=kind;registry.set(m,kind);m.needsUpdate=true;
 }
 const artKeys=new Set(['hats','dogs','landscape','art','lion']);
 const canvasData=new Uint8Array(64*64*4);
 for(let y=0;y<64;y++)for(let x=0;x<64;x++){
  const i=(y*64+x)*4;
  const v=Math.round(128+18*Math.sin(x*Math.PI/2)+18*Math.sin(y*Math.PI/2));
  canvasData[i]=canvasData[i+1]=canvasData[i+2]=v;canvasData[i+3]=255;
 }
 const canvasBump=new T.DataTexture(canvasData,64,64);
 canvasBump.wrapS=canvasBump.wrapT=T.RepeatWrapping;
 canvasBump.repeat.set(8,8);canvasBump.magFilter=T.LinearFilter;
 canvasBump.minFilter=T.LinearMipmapLinearFilter;canvasBump.generateMipmaps=true;
 canvasBump.needsUpdate=true;
 scene.traverse(o=>{
  if(!o.isMesh)return;
  for(const m of Array.isArray(o.material)?o.material:[o.material]){
   if(!m?.isMeshStandardMaterial)continue;
   if(registry.has(m)){if(['artwork','plastic','fanPlastic','textile','upholstery','linen','pillow'].includes(registry.get(m)))o.receiveShadow=true;continue;}
   let key=m.userData.roomTextureKey;
   if(!key&&m.map){
    const original=[wood,wall,floral,blanket].find(base=>base.map&&base.map.source===m.map.source);
    if(original?.userData.roomTextureKey)m.userData.roomTextureKey=original.userData.roomTextureKey;
   }
   const inheritedKey=m.userData.roomTextureKey;key=inheritedKey;
   if(artKeys.has(key)){apply(m,'artwork');m.normalMap=null;m.roughnessMap=null;m.metalnessMap=null;m.bumpMap=canvasBump;m.bumpScale=.00012;m.needsUpdate=true;o.receiveShadow=true;}
   else if(inheritedKey==='wall'||m===wall)apply(m,'wallpaper');
   else if(m.userData.roomSwitchPlastic549||m.userData.roomFanPlastic549||(typeof plate341!=='undefined'&&m===plate341)||(typeof rockerMat341!=='undefined'&&m===rockerMat341)||(typeof bladeMat536!=='undefined'&&m===bladeMat536)||(typeof hubMat548!=='undefined'&&m===hubMat548)){
    const fan=m.userData.roomFanPlastic549||(typeof bladeMat536!=='undefined'&&m===bladeMat536)||(typeof hubMat548!=='undefined'&&m===hubMat548);
    apply(m,fan?'fanPlastic':'plastic');
    const baseEnv=fan ? .04 : 0;roomMaterials278.set(m,baseEnv);m.envMapIntensity=baseEnv*(typeof envLevel278==='number'&&envLevel278>=0?envLevel278:1);
    if(m.isMeshPhysicalMaterial){m.clearcoat=0;m.specularIntensity=.45;}
    m.normalMap=null;m.metalnessMap=null;m.roughnessMap=null;m.needsUpdate=true;o.receiveShadow=true;
   }
   else if(m.userData.roomFabricFix535||m.userData.roomFloralUpholstery||m===floral||m===blanket||['bedpillow','linen','blanket','floral'].includes(inheritedKey)){
    const fabricKind=m.userData.roomFabricFix535||inheritedKey==='bedpillow'?'pillow':m===floral||m.userData.roomFloralUpholstery||inheritedKey==='floral'?'upholstery':inheritedKey==='linen'?'linen':'textile';
    apply(m,fabricKind);
    if(m.userData.roomFabricFix535){m.normalMap=null;m.bumpMap=null;m.roughnessMap=null;m.metalnessMap=null;m.needsUpdate=true;}
    if(m.bumpMap)m.bumpScale=Math.min(Math.abs(m.bumpScale),.0004);
    if(m.isMeshPhysicalMaterial){m.clearcoat=0;m.sheen=fabricKind==='upholstery'?.12:fabricKind==='pillow'?.15:.22;m.sheenRoughness=.9;m.sheenColor.setHex(0x777777);}
    o.receiveShadow=true;
   }
   else if(inheritedKey==='realWardrobe')apply(m,'lacqueredWood');
   else if(typeof trim!=='undefined'&&m===trim)apply(m,'veneer');
   else if(inheritedKey==='wood'||m===wood||(typeof edgeWood!=='undefined'&&m===edgeWood))apply(m,'wood');
   else if(m.userData.roomAgedBrass549||(typeof ringMat!=='undefined'&&m===ringMat))apply(m,'agedBrass');
   else if(m.userData.roomChrome549||(typeof chrome284!=='undefined'&&m===chrome284))apply(m,'chrome');
   else if(m===brass)apply(m,'brass');
   else if(m===steel)apply(m,'steel');
   else if(m.userData.roomCrystal549||(typeof crystal284!=='undefined'&&m===crystal284)){
    apply(m,'crystal');m.clearcoat=.12;m.clearcoatRoughness=.35;m.ior=1.5;m.specularIntensity=.65;
   }
   else if(m===glass){apply(m,'glass');if(m.isMeshPhysicalMaterial){m.ior=1.5;m.clearcoat=0;m.specularIntensity=.75;}}
  }
 });
 const shadowMeshes=[];
 scene.traverse(o=>{
  if(!o.isMesh||!o.visible)return;
  const mats=Array.isArray(o.material)?o.material:[o.material];
  if(!mats.length||!mats.every(m=>registry.has(m)&&!m.transparent&&m.opacity===1))return;
  if(mats.some(m=>['wallpaper','artwork','glass'].includes(registry.get(m))))return;
  o.receiveShadow=true;
  shadowMeshes.push([o,o.castShadow]);
 });
 const fabricBumps=new Map();
 for(const [m,kind] of registry){
  if(!['textile','upholstery','linen','pillow'].includes(kind)||(!m.bumpMap&&!m.normalMap))continue;
  fabricBumps.set(m,{map:m.bumpMap,normal:m.normalMap,normalScale:m.normalScale.clone(),scale:Math.min(Math.abs(m.bumpScale),kind==='upholstery'?.00025:.0004)});
 }
 let lastQuality=-1;
 function updateQuality(){
  const q=window.roomShadowQuality293??1;
  if(q===lastQuality)return;lastQuality=q;
  for(const [o,original] of shadowMeshes)o.castShadow=q===2||original;
  if(typeof r!=='undefined'&&r.shadowMap)r.shadowMap.needsUpdate=true;
  for(const [m,kind] of registry){
   const fabric=fabricBumps.get(m);
   if(fabric){
    const bump=q===0?null:fabric.map;
    if(m.bumpMap!==bump){m.bumpMap=bump;m.needsUpdate=true;}
    m.bumpScale=q===0?0:q===2?fabric.scale:fabric.scale*.6;
    const normal=q===0?null:fabric.normal;
    if(m.normalMap!==normal){m.normalMap=normal;m.needsUpdate=true;}
    m.normalScale.copy(fabric.normalScale).multiplyScalar(q===2?1:.6);
   }
   if(kind==='artwork'){
    const bump=q===0?null:canvasBump;
    if(m.bumpMap!==bump){m.bumpMap=bump;m.needsUpdate=true;}
   }
   if(['textile','upholstery','linen','pillow'].includes(kind)&&m.isMeshPhysicalMaterial){
    const sheen=q===0?0:kind==='upholstery'?.12:kind==='pillow'?.15:.22;
    if(m.sheen!==sheen){const toggle=(m.sheen>0)!==(sheen>0);m.sheen=sheen;if(toggle)m.needsUpdate=true;}
   }
  }
 }
 updateQuality();
 // Quality changes are applied synchronously by the quality selector.
 return {profiles,registry,shaderAudit,textureCache,apply,updateQuality,inspect:()=>Array.from(registry,([m,kind])=>({kind,key:m.userData.roomTextureKey,roughness:m.roughness,metalness:m.metalness}))};
})();
window.roomMaterialSystem549=roomMaterialSystem549;
window.roomShaderAudit549=()=>Array.from(roomMaterialSystem549.shaderAudit.values());
window.roomUnregistered549=()=>{
 const seen=new Set(),rows=[];
 scene.traverse(o=>{
  if(!o.isMesh)return;
  for(const m of Array.isArray(o.material)?o.material:[o.material]){
   if(!m?.isMeshStandardMaterial||seen.has(m)||roomMaterialSystem549.registry.has(m))continue;
   seen.add(m);
   rows.push({id:m.id,name:m.name,object:o.name,key:m.userData.roomTextureKey||null,roughness:m.roughness,metalness:m.metalness,transparent:m.transparent,emissive:m.emissive.getHex(),customShader:m.onBeforeCompile!==T.Material.prototype.onBeforeCompile});
  }
 });
 return rows;
};
window.roomGPUReport549=()=>{
 const materials=new Set(),textures=new Set(),geometries=new Set();
 scene.traverse(o=>{
  if(!o.isMesh)return;
  if(o.geometry)geometries.add(o.geometry);
  for(const m of Array.isArray(o.material)?o.material:[o.material]){
   if(!m||materials.has(m))continue;materials.add(m);
   for(const v of Object.values(m))if(v?.isTexture)textures.add(v);
  }
 });
 const sources=new Set(Array.from(textures,t=>t.source?.uuid||t.uuid));
 return {materials:materials.size,textures:textures.size,textureSources:sources.size,geometries:geometries.size,registered:roomMaterialSystem549.registry.size};
};
window.roomMaterialReport549=()=>{
 const sys=roomMaterialSystem549;
 const counts={};const warnings=[];let meshes=0,registered=0,casters=0,receivers=0;
 scene.traverse(o=>{
  if(!o.isMesh)return;meshes++;
  if(o.castShadow)casters++;if(o.receiveShadow)receivers++;
  const mats=Array.isArray(o.material)?o.material:[o.material];
  if(mats.some(m=>sys.registry.has(m)))registered++;
 });
 for(const [m,kind] of sys.registry){
  counts[kind]=(counts[kind]||0)+1;
  if(!Number.isFinite(m.roughness)||m.roughness<0||m.roughness>1)warnings.push({kind,id:m.uuid,issue:'roughness'});
  if(m.map&&m.map.colorSpace!==T.SRGBColorSpace)warnings.push({kind,id:m.uuid,issue:'colorSpace'});
 }
 return {quality:window.roomShadowQuality293??1,counts,meshes,registered,casters,receivers,cachedTextureEntries:sys.textureCache.size,warnings,render:typeof r!=='undefined'&&r.info?{...r.info.render}:null};
};

start277().catch(""")
scene.write_text(s,encoding="utf-8")

# 5.49: separate frame backing, rails and canvas.
s=scene.read_text(encoding="utf-8")
required("box(0,0,0,w+.045,h+.045,.035,key==='lion'?white:key==='hats'?steel:wood,g);","const frameMat=key==='lion'?white:key==='hats'?steel:wood;box(0,0,-.008,w+.045,h+.045,.018,frameMat,g);for(const side of [-1,1]){box(side*(w/2+.01125),0,.012,.0225,h+.045,.038,frameMat,g);box(0,side*(h/2+.01125),.012,w,.0225,.038,frameMat,g);}")
required("box(0,0,.023,w,h,.015,artMat,g)","box(0,0,.018,w,h,.012,artMat,g)")
scene.write_text(s,encoding="utf-8")
