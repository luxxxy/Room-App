#!/usr/bin/env python3
"""Independent TEST12 optical materials, exact stage65 or uniquely guarded rebase."""
import hashlib,pathlib,argparse
p=argparse.ArgumentParser()
p.add_argument('source');p.add_argument('output');p.add_argument('--rebase',action='store_true');a=p.parse_args()
raw=pathlib.Path(a.source).read_bytes()
sha=hashlib.sha256(raw).hexdigest()
expected='f1243f5a4049ff1d887763c21cdfbdae00bec9a29e094279677c978bc79113ec'
if sha!=expected and not a.rebase:raise SystemExit('unexpected source '+sha)
s=raw.decode()
def one(old,new):
 global s
 assert s.count(old)==1,('anchor',old[:120],s.count(old))
 s=s.replace(old,new)
# Separate true materials from the generic black/white/steel instances at creation
# so the normal renderer, GI, reflection registry and batching see correct identity.
one("let tape=mesh(new T.TorusGeometry(.032,.009,10,40),white,", "const tapePolymer134=mat(0xe4ddca,.43);let tape=mesh(new T.TorusGeometry(.032,.009,10,40),tapePolymer134,")
one("const charger105=rounded(.329,.886,.188,.144,.018,.065,black,", "const powerBankABS134=mat(0x17191b,.51),chargeCableRubber134=mat(0x151618,.86);const charger105=rounded(.329,.886,.188,.144,.018,.065,powerBankABS134,")
one("mesh(new T.TubeGeometry(cord105,36,.0028,6,false),black,", "mesh(new T.TubeGeometry(cord105,36,.0028,6,false),chargeCableRubber134,")
one("for(const side of [-1,1]){const k=mesh(new T.CylinderGeometry(.035,.035,.012,48),steel,.75,1.04,side*.034,door);k.rotation.x=Math.PI/2;k.name='Entry door knob rosette';const stem=mesh(new T.CylinderGeometry(.014,.014,.025,32),steel,.75,1.04,side*.051,door);stem.rotation.x=Math.PI/2;ball(.75,1.04,side*.073,.028,.028,.030,steel,door).name='Entry door round chrome knob';}",
"const doorChrome134=mat(0xc9c9c7,.22,.96),doorBrushed134=mat(0xbcbdbb,.38,.94);for(const side of [-1,1]){const k=mesh(new T.CylinderGeometry(.035,.035,.012,48),doorBrushed134,.75,1.04,side*.034,door);k.rotation.x=Math.PI/2;k.name='Entry door knob rosette';const stem=mesh(new T.CylinderGeometry(.014,.014,.025,32),doorChrome134,.75,1.04,side*.051,door);stem.rotation.x=Math.PI/2;ball(.75,1.04,side*.073,.028,.028,.030,doorChrome134,door).name='Entry door round chrome knob';}")
one("for(const y of [.32,1.78])mesh(new T.CylinderGeometry(.012,.012,.09,24),steel,", "for(const y of [.32,1.78])mesh(new T.CylinderGeometry(.012,.012,.09,24),doorBrushed134,")
code=r'''
// TEST12: distinct dielectric and conductive optical finishes on small objects.
// No new textures, shader samplers or geometry; use existing scene irradiance
// and reflection system. Preserve the blue film's alpha-based visibility,
// not a claim of full transmission; existing crystal mode stays unchanged.
const opticalSmall134=(()=>{
 const records=new Map();
 function profile(m,kind,color,roughness,metalness,environment,smooth=false){
  if(!m?.isMeshStandardMaterial)throw Error('Missing small optical material: '+kind);
  if(records.has(m))return;
  m.color.setHex(color);m.roughness=roughness;m.metalness=metalness;
  if(smooth){m.normalMap=null;m.roughnessMap=null;m.bumpMap=null;m.bumpScale=0;}
  roomMaterials278.set(m,environment);m.envMapIntensity=environment*(envLevel278>=0?envLevel278:1);
  m.userData.opticalSmall134=kind;m.needsUpdate=true;records.set(m,kind);
 }
 // Movable grip has its own existing material, and must retain the same
 // ivory ABS response as the stationary grips. Glazing bead is satin PVC;
 // the hinge is enamel-covered metal with dielectric coating.
 profile(handleIvory123,'ivory molded ABS',0xddd8c9,.48,0,.32,true);
 profile(handle342.material,'ivory molded ABS',0xddd8c9,.48,0,.32,true);
 profile(handleBase123,'ivory handle backing',0xd6d2c5,.58,0,.24,true);
 profile(bead815,'white glazing PVC',0xe8e7e0,.60,0,.24,true);
 profile(hinge815,'painted window hinge',0xd7d8d1,.47,0,.34,true);
 profile(doorChrome134,'polished chrome',0xc9c9c7,.22,.96,.78,true);
 profile(doorBrushed134,'brushed steel hardware',0xbcbdbb,.40,.94,.62,true);
 profile(bagCore123.material,'dark rigid ABS',0x172128,.56,0,.22,true);
 profile(bag261,'thin blue polyethylene',0x5da7d2,.27,0,.68,true);
 profile(bagBottom123,'folded blue polyethylene',0x246e99,.34,0,.53,true);
 // Decorative metal-effect sculpture, likely lacquered cast resin or
 // bronze-look cast metal rather than a bare mirror. Green is painted
 // sculptural relief, not woven cloth and not emissive.
 profile(bronze,'satin bronze finish',0x9a6548,.39,.68,.60);
 profile(jade,'green lacquered relief',0x12876d,.34,.12,.43);
 profile(wrapMaterial112,'black wrapping polymer',0x151618,.32,0,.45,true);
 profile(powerBankABS134,'satin black ABS',0x17191b,.51,0,.25,true);
 profile(chargeCableRubber134,'matte black cable rubber',0x151618,.86,0,.08,true);
 profile(tapePolymer134,'adhesive tape roll',0xe4ddca,.43,0,.39,true);
 return {audit:()=>({materials:[...records].map(([m,kind])=>({id:m.id,kind,roughness:m.roughness,metalness:m.metalness,environment:roomMaterials278.get(m),opacity:m.opacity,transparent:m.transparent})),newTextures:0,newSamplers:0})};
})();
window.roomOpticalSmall134=opticalSmall134.audit;
'''
one('window.roomOptics132=roomOptics132.audit;', 'window.roomOptics132=roomOptics132.audit;\n'+code)
pathlib.Path(a.output).write_text(s)
print('source',sha,'output',hashlib.sha256(s.encode()).hexdigest())
