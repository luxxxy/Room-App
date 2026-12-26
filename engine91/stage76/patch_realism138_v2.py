#!/usr/bin/env python3
"""Reference-backed remaining hard/material detail, exact combined stage75.
No imagery, geometry, interactions, prior profile, GI or stage identity changes.
Reuses existing derivative-filtered, zero-sampler metric surface detail path.
"""
from pathlib import Path
import hashlib,sys,re
argv=[x for x in sys.argv[1:] if x!='--rebase'];assert len(argv)==2
src,dst=map(Path,argv);raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()=='259e866eccebf7bb3a13f80f77a565a3b6e97dccfc1c6e86710cb89f4c0ff5e7' or '--rebase' in sys.argv
s=original=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
# Mark only authored material variables with known physical usage, never colors
# or a global geometry-type heuristic. Existing material ownership wins.
def mark(a,k):rep(a,f'realismMark138({a},\'{k}\')')
# Scoped variable declarations are semantically unambiguous. Replacement
# only marks the existing material, without duplicating textures or meshes.
for prefix,expr,kind in [
 ('feet418=','mat(0x242321,.72)','rubberFoot138'),
 ('const sofaSeam378=','mat(0x51463e,.94)','wovenBinding138'),
 ('const seam429=','mat(0xb7b5ad,.83)','paintedSeal138'),
 ('const sealDetail280=','new T.MeshStandardMaterial({color:0x626765,roughness:.88})','rubberSeal138'),
 ('const padMat=','mat(0xc89136,.95)','siliconeGrip138'),
 ('const polymer46=','new T.MeshStandardMaterial({color:0x242526,roughness:.83,metalness:0})','absHousing138'),
 ('const vent46=','new T.MeshStandardMaterial({color:0x101112,roughness:.92})','absRecess138'),
 ('tubeDark=','mat(0x343936,.38,.65)','coatedSteel138'),
 ('ply=','mat(0xb29b72,.82)','exposedPlywood138'),
 ('const paper=','mat(0xf0eee4,.95)','tissuePaper138'),
 ('core=','mat(0x9b927e,.9)','paperCore'),
 ('let packmat=','mat(0xffffff,.48,0,\'pack\')','printedFilm138'),
 ('const seam47=','new T.MeshStandardMaterial({color:0x493328,roughness:.94})','rawGroove'),
 ('const edge47=','new T.MeshStandardMaterial({color:0x80563c,roughness:.78})','exposedPlywood138'),
 ('const fastener47=','new T.MeshStandardMaterial({color:0x77736b,metalness:.65,roughness:.48})','nickelHardware'),
 ('metal419=','mat(0x8c8275,.45,.65)','nickelHardware'),
 ('const nickel426=','mat(0x918b80,.49,.65)','nickelHardware'),
 ('slot426=','mat(0x36332f,.85)','oxidizedMetal138'),
 ('oak426=','mat(0x87694e,.82)','exposedPlywood138'),
 ('const foot43=','mat(0x302d29,.92)','rubberFoot138'),
 ('const edge42=','mat(0x684b37,.78)','exposedPlywood138'),
 ('back42=','mat(0x8b7159,.88)','rawJoinery'),
 ('steel42=','mat(0x77736c,.48,.65)','nickelHardware'),
 ('const rail=','mat(0x777a79,.38,.65)','coatedSteel138'),
 ('hingeMetal=','mat(0x99938a,.42,.65)','nickelHardware'),
 ('edge=','mat(0x624536,.78)','exposedPlywood138'),
 ('const metal=','mat(0x929da5,.32,.65)','rackEnamel138'),
 ('teal=','mat(0x57b8b2,.65)','moldedPP'),
 ('plastic=','mat(0x202126,.7)','absHousing138'),
 ('silver=','mat(0x92979c,.45,.45)','drawnMetal138'),
 ('const cable423=','mat(0x171719,.87)','rubberSeal138'),
 ('plug423=','mat(0x292a2c,.73)','absHousing138'),
 ('const vent414=','mat(0x101113,.92)','absRecess138'),
 ('trim414=','mat(0x55585c,.62,.35)','coatedSteel138'),
 ('const pad=','mat(0x287e78,.92)','siliconeGrip138'),
 ('const ivory=','mat(0xd3d1c7,.8)','electricalABS138'),
 ('socketFaceMat551=','mat(0xa6a59d,.9)','electricalABS138'),
 ('const metal=','mat(0xa6a7a3,.43,.55)','rackEnamel138'),
 ('cap=','mat(0x83c9bd,.7)','moldedPP'),
 ('const seam414=','mat(0x151619,.83)','absRecess138'),
 ('edge414=','mat(0x303236,.65)','absHousing138'),
 ('const trim415=','mat(0x9b8064,.87)','exposedPlywood138'),
 ('seam415=','mat(0x736452,.96)','rawGroove'),
 ('upper415=','mat(0xe5e1d9,.98)','mattePaint138'),
 ('const casing415=','mat(0x392b24,.76)','lacquerWood138'),
 ('const ceramic=','mat(0xe4ddca,.32)','glazedCeramic138'),
 ('rimGold=','mat(0xbca16a,.35,.55)','gildedTrim138'),
 ('const seam=','mat(0x302724,.92)','wovenBinding138'),
 ('thread=','mat(0x877b69,.95)','wovenBinding138'),
 ('const stitch=','mat(0x514039,.95)','wovenBinding138'),
 ('clothEdge=','mat(0x24232a,.95)','wovenBinding138'),
 ('const screwMat=','mat(0x514b45,.68,.35)','oxidizedMetal138'),
 ]:
 rep(prefix+expr,prefix+f'realismMark138({expr},\'{kind}\')')
# Object-specific inline material slots remain associated with same meshes.
for a,b in [
 ('let charger=rounded(.02,.805,.11,.055,.033,.039,mat(0xf5f5ee,.38),desk,.004);','let charger=rounded(.02,.805,.11,.055,.033,.039,realismMark138(mat(0xf5f5ee,.38),\'electricalABS138\'),desk,.004);'),
 ('mat(0x181615),0,0,0,desk);let blue=',"realismMark138(mat(0x181615),'rubberSeal138'),0,0,0,desk);let blue="),
 ('rounded(.37,.793,.16,.13,.012,.085,mat(0x16465b,.9),desk,.006)','rounded(.37,.793,.16,.13,.012,.085,realismMark138(mat(0x16465b,.9),\'absHousing138\'),desk,.006)'),
 ('rounded(-1.65,.692,-.69,.13,.017,.041,mat(0x161719,.75),scene,.007)','rounded(-1.65,.692,-.69,.13,.017,.041,realismMark138(mat(0x161719,.75),\'absHousing138\'),scene,.007)'),
 ('const frame=mat(c,.48,.12);const inner=mat(key===\'lion\'?0xf0e3c9:key===\'upperart\'?0xc29a51:c,.45,.15);','const frame=realismMark138(mat(c,.48,.12),key===\'upperart\'?\'gildedTrim138\':key===\'hats\'?\'coatedSteel138\':\'lacquerWood138\');const inner=realismMark138(mat(key===\'lion\'?0xf0e3c9:key===\'upperart\'?0xc29a51:c,.45,.15),key===\'upperart\'?\'gildedTrim138\':\'lacquerWood138\');'),
 ('const art=mesh(new T.PlaneGeometry(w,h),mat(0xffffff,.94,0,key),0,0,.019,g);','const art=mesh(new T.PlaneGeometry(w,h),realismMark138(mat(0xffffff,.94,0,key),key===\'upperart\'?\'artCanvas138\':\'artPrint138\'),0,0,.019,g);'),
 ('new T.MeshStandardMaterial({map:tex,roughness:1,envMapIntensity:0});const o=mesh(new T.PlaneGeometry(length,.065)',"realismMark138(new T.MeshStandardMaterial({map:tex,roughness:1,envMapIntensity:0}),'mattePaint138');const o=mesh(new T.PlaneGeometry(length,.065)"),
 ]:rep(a,b)
# Additional actual-runtime gaps found in exact baseline inventory. No global
# color classifier: folded drawer fabric, known plastic lids, garments and
# named construction parts are authored at these precise creation sites.
rep("mat(0x655b51,.65));const backReflect=", "realismMark138(mat(0x655b51,.65),'exposedPlywood138'));const backReflect=")
rep("let tv=box(2.445,1.78,.02,.046,.68,1.17,black.clone());", "let tv=box(2.445,1.78,.02,.046,.68,1.17,realismMark138(black.clone(),'absHousing138'));")
# screenMat is cloned immediately after chassis: remove tag from display clone,
# preserving the physical optical screen response and its prior ownership.
rep("let screenMat=tv.material.clone();tv.material.color", "let screenMat=tv.material.clone();delete screenMat.userData.roomRealism138;tv.material.color")
rep("let hanger=mat(0x26243b);", "let hanger=realismMark138(mat(0x26243b),'hangerPlastic');")
rep("mat(0x26243b),0,0,0,clothes);}", "realismMark138(mat(0x26243b),'hangerPlastic'),0,0,0,clothes);}")
rep(".003,mat(0xa03d68,.5));wardBag125", ".003,realismMark138(mat(0xa03d68,.5),'softVinyl'));wardBag125")
rep("const o=mesh(geo,M(c,.96),x+.005*Math.sin(j*3),", "const o=mesh(geo,realismMark138(M(c,.96),'foldedFabric138'),x+.005*Math.sin(j*3),")
rep("for(let j=0;j<3;j++)B(g,x+.006*Math.sin(j*3),y+.025+j*h*.19,z,w*.70,h*.16,d*.66,[0xb9b5a8,0x697d87,0xd4c9b8][j]);", "for(let j=0;j<3;j++){const textile=B(g,x+.006*Math.sin(j*3),y+.025+j*h*.19,z,w*.70,h*.16,d*.66,[0xb9b5a8,0x697d87,0xd4c9b8][j]);realismMark138(textile.material,'foldedFabric138');}")
rep("B(g,x,y+h+.006,z,w+.006,.012,d+.006,0xc3c3b4);rounded(x,y+h*.80,z+d*.49,w*.38,.026,.014,M(0xe4e1d5),g,.004);", "realismMark138(B(g,x,y+h+.006,z,w+.006,.012,d+.006,0xc3c3b4).material,'moldedPP');rounded(x,y+h*.80,z+d*.49,w*.38,.026,.014,realismMark138(M(0xe4e1d5),'moldedPP'),g,.004);")
rep("B(p,x,y+.015,-.07,.23,.03,.19,0x9d6338);", "realismMark138(B(p,x,y+.015,-.07,.23,.03,.19,0x9d6338).material,'carton');")
rep("B(p,x+.08,y+.035,-.06,.17,.07,.09,0xe5e1d6);", "realismMark138(B(p,x+.08,y+.035,-.06,.17,.07,.09,0xe5e1d6).material,'carton');")
rep("B(p,x+.06,y+.025,-.08,.22,.05,.14,0xa47c43);", "realismMark138(B(p,x+.06,y+.025,-.08,.22,.05,.14,0xa47c43).material,'carton');")
rep("B(p,x+.08,y+.025,.11,.18,.05,.14,0x242323);", "realismMark138(B(p,x+.08,y+.025,.11,.18,.05,.14,0x242323).material,'absHousing138');")
rep("g.computeVertexNormals();let m=mat(color,.98);m.side=T.DoubleSide;const o=mesh(thicken29(g,.0025),m,0,0,0,chair);", "g.computeVertexNormals();let m=realismMark138(mat(color,.98),'foldedFabric138');m.side=T.DoubleSide;const o=mesh(thicken29(g,.0025),m,0,0,0,chair);")
rep("mat(0x36383a,.8),pc);", "realismMark138(mat(0x36383a,.8),'absHousing138'),pc);")
rep("new T.MeshStandardMaterial({map:tex,roughness:.82,metalness:0}),0,.28,.203,pc)", "realismMark138(new T.MeshStandardMaterial({map:tex,roughness:.82,metalness:0}),'artPrint138'),0,.28,.203,pc)")
rep("rounded(.105,.337,-.085,.48,.65,.13,mat(0x17191b,.88),desk,.025);", "rounded(.105,.337,-.085,.48,.65,.13,realismMark138(mat(0x17191b,.88),'absHousing138'),desk,.025);")
rep("const wireMat=new T.MeshStandardMaterial({color:0x9b9b94,metalness:.45,roughness:.55});", "const wireMat=realismMark138(new T.MeshStandardMaterial({color:0x9b9b94,metalness:.45,roughness:.55}),'coatedSteel138');")
rep("const tape112=rounded(o.position.x,.939,.173,.016,.002,.025,mat(0xc8c7c1,.87),dresser,.001);", "const tape112=rounded(o.position.x,.939,.173,.016,.002,.025,realismMark138(mat(0xc8c7c1,.87),'label'),dresser,.001);")
rep("mat(0x75633d,.9),scene,.035);}", "realismMark138(mat(0x75633d,.9),'wovenBinding138'),scene,.035);}")
# The generic old roughness map already encodes a roughness scalar; leaving it
# multiplies calibrated roughness again (false over-gloss). Track only legacy
# procedural map identities, never approved photo maps or old profile slots.
rep("function surfaces383(){", "const legacyMicro138 = new WeakSet();\nfunction surfaces383(){")
rep("const pair=[tex(normal),tex(rough)];maps.set(kind,pair);return pair;}", "const pair=[tex(normal),tex(rough)];for(const tex of pair)legacyMicro138.add(tex);maps.set(kind,pair);return pair;}")
rep("const slots=interiorSlots133(m),old={color:m.color.getHexString()", "const discardedLegacy138=[];if(m.userData.roomRealism138&&!m.userData.roomInteriorMaterial133){for(const k of ['normalMap','roughnessMap'])if(m[k]&&legacyMicro138.has(m[k])){discardedLegacy138.push(k);m[k]=null;}if(discardedLegacy138.includes('normalMap'))m.normalScale.setScalar(1);}const slots=interiorSlots133(m),old={color:m.color.getHexString()")
rep("old,now,slots:slots.map(a=>a[0]),sameSlots:true,invariant", "old,now,slots:slots.map(a=>a[0]),discardedLegacy138,sameSlots:true,invariant")
# Separate source tag so old ownership remains intact. Hoisted like the
# existing interiorMark133 helper, does not alter material at authoring time.
rep('function interiorMark133(material,kind){',"function realismMark138(material,kind){if(!material?.isMaterial)throw Error('Realism material expected');const old=material.userData.roomRealism138;if(old&&old!==kind)throw Error('Ambiguous new material '+old+' / '+kind);material.userData.roomRealism138=kind;return material;}\nfunction interiorMark133(material,kind){")
profiles='''
 rubberFoot138:{r:.88,m:0,env:.09,f:[160,180,160],mode:0,rough:.055,albedo:.006,height:.000028},
 rubberSeal138:{r:.83,m:0,env:.09,f:[180,210,180],mode:0,rough:.035,albedo:.004,height:.000015},
 foldedFabric138:{r:.89,m:0,env:.14,f:[200,320,290],mode:0,rough:.045,albedo:.018,height:.000085},
 wovenBinding138:{r:.91,m:0,env:.12,f:[250,330,280],mode:0,rough:.04,albedo:.013,height:.000050},
 paintedSeal138:{r:.71,m:0,env:.18,f:[170,190,170],mode:0,rough:.025,albedo:.004,height:.000012},
 siliconeGrip138:{r:.81,m:0,env:.12,f:[125,170,145],mode:0,rough:.048,albedo:.007,height:.000025},
 absHousing138:{r:.54,m:0,env:.24,f:[145,180,165],mode:0,rough:.038,albedo:.005,height:.000018},
 absRecess138:{r:.82,m:0,env:.11,f:[155,190,170],mode:0,rough:.025,albedo:.003,height:.000010},
 electricalABS138:{r:.47,m:0,env:.25,f:[150,190,170],mode:0,rough:.028,albedo:.004,height:.000014},
 coatedSteel138:{r:.48,m:0,env:.29,f:[160,200,150],mode:0,rough:.034,albedo:.004,height:.000012},
 rackEnamel138:{r:.43,m:0,env:.31,f:[145,200,145],mode:0,rough:.032,albedo:.005,height:.000014},
 drawnMetal138:{r:.38,m:.87,env:.57,f:[190,40,190],mode:1,rough:.030,albedo:.004,height:.000009},
 oxidizedMetal138:{r:.61,m:.68,env:.32,f:[120,165,155],mode:0,rough:.052,albedo:.012,height:.000021},
 exposedPlywood138:{r:.76,m:0,env:.16,f:[50,170,180],mode:1,rough:.045,albedo:.025,height:.000060},
 lacquerWood138:{r:.53,m:0,env:.31,f:[65,150,155],mode:1,rough:.035,albedo:.018,height:.000018},
 tissuePaper138:{r:.97,m:0,env:.055,f:[240,360,300],mode:0,rough:.022,albedo:.012,height:.000035},
 printedFilm138:{r:.45,m:0,env:.33,f:[130,170,145],mode:0,rough:.041,albedo:.005,height:.000012},
 mattePaint138:{r:.90,m:0,env:.10,f:[185,240,190],mode:0,rough:.037,albedo:.006,height:.000026},
 glazedCeramic138:{r:.28,m:0,env:.48,f:[150,200,170],mode:0,rough:.014,albedo:.002,height:.000004},
 gildedTrim138:{r:.39,m:.72,env:.54,f:[115,180,145],mode:0,rough:.046,albedo:.010,height:.000012},
 artCanvas138:{r:.85,m:0,env:.14,f:[200,280,250],mode:0,rough:.032,albedo:.008,height:.000035},
 artPrint138:{r:.78,m:0,env:.17,f:[280,350,310],mode:0,rough:.024,albedo:.004,height:.000008},
'''
rep('const interiorProfiles133=Object.freeze({','const interiorProfiles133=Object.freeze({'+profiles)
# Old profiles remain identical. Expanded assignments filtered against all
# previous material owners (including exact V3 leather and table eight).
rep('const found=new Map();scene.traverse(o=>{if(!o.isMesh)return;for(const m of Array.isArray(o.material)?o.material:[o.material]){const k=m?.userData?.roomInteriorMaterial133;if(!k)continue;', '''const realismPrevious138=new Set([...previous,...(window.roomRemainingTextiles133?.().materials||[]).map(x=>x.id),...(window.roomOpticalSmall134?.().materials||[]).map(x=>x.id)]);
 const realismExcluded138=[];
 const found=new Map();scene.traverse(o=>{if(!o.isMesh)return;for(const m of Array.isArray(o.material)?o.material:[o.material]){const old=m?.userData?.roomInteriorMaterial133,newKind=m?.userData?.roomRealism138;if(!old&&newKind&&(realismPrevious138.has(m.id)||m.userData.roomTableProp136)){if(!realismExcluded138.some(x=>x.id===m.id))realismExcluded138.push({id:m.id,kind:newKind,reason:'existing approved profile'});continue;}const k=old||newKind;if(!k)continue;''')
rep('window.roomInteriorAudit133=()=>({applied:interiorAudit133.applied,', '''window.roomRealism138=()=>({rows:interiorAudit133.rows.filter(x=>{const a=[...found.values()].find(a=>a.m.id===x.id);return !!a?.m.userData.roomRealism138&&!a.m.userData.roomInteriorMaterial133}),excluded:realismExcluded138,marked:[...found.values()].filter(a=>a.m.userData.roomRealism138&&!a.m.userData.roomInteriorMaterial133).map(a=>({id:a.m.id,kind:a.k,visible:a.visible,meshes:a.objects.length})),samplersAdded:0,texturesAdded:0});
 window.roomInteriorAudit133=()=>({applied:interiorAudit133.applied,''')
assert re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',s)==re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',original)
for v in ['bedLeather','roomLeather','roomTableProp136']:
 if v!='roomTableProp136':assert [l for l in original.splitlines() if v in l]==[l for l in s.splitlines() if v in l]
dst.write_text(s);print(hashlib.sha256(dst.read_bytes()).hexdigest())
