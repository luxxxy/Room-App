"""Stage25: photo-based bed, corner wardrobe, dresser & tabletop geometry."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='753833e76a4ec6ef833cac412dd78de02a2f6ddeb5b929a8bb18d2389e53e0a7'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:24','version:"9.1-dev",stage:25')
# New geometry requires fresh physical transport. This is part of every
# full and incremental GI snapshot; old installed or shipped data cannot hit.
rep('grouped-geometry91-stage15-three-pane-aperture|','grouped-geometry91-stage25-photo-furniture|')
# Curved, solid upholstered arm profile with rounded front and genuine
# return down to the underside. Keep old bed footprint/head/mattress geometry.
rep('for(let z of [-1.99,-1.15])soft(-.62,.54,z,1.02,.30,.095,leather,scene,.045,"back",2);soft(-1.14,.55,-1.57,.095,.62,.86,leather,scene,.043,"back",4.1);// Single slumped floral pillow, with continuous front/back UVs.',
'''leather.userData.roomLeatherReference105=true;
const armShape105=new T.Shape();
armShape105.moveTo(-1.095,.135);armShape105.lineTo(-.035,.135);
armShape105.bezierCurveTo(.075,.150,.095,.295,.087,.445);
armShape105.bezierCurveTo(.080,.605,.006,.687,-.175,.716);
armShape105.bezierCurveTo(-.420,.742,-.825,.746,-1.095,.735);
armShape105.closePath();
const armG105=new T.ExtrudeGeometry(armShape105,{depth:.062,bevelEnabled:true,bevelThickness:.020,bevelSize:.020,bevelSegments:5,curveSegments:18,steps:1});
smoothSoft384(armG105);
for(const z of [-1.99,-1.15]){
 const arm=mesh(armG105,leather,0,0,z-.031);arm.name='Bed sculpted leather arm';
}
const head105=rounded(-1.14,.55,-1.57,.095,.62,.86,leather,scene,.016);head105.name='Bed flat leather headboard';
// Two independently slumped floral pillows, each a closed thin shell.''')
rep('const mattress41=rounded(-.12,.48,-1.57,1.98,.19,.79,linen,scene,.035);','const mattress41=rounded(-.12,.48,-1.57,1.98,.19,.79,linen,scene,.035);mattress41.name="Bed mattress";')
# Narrow the previously full-width single pillow, offset to one side.
rep('pv.push(-.90-.085*v+side*Math.max(.003,.004+.092*fullness+fold),.775+height,-1.57+.35*u*(.91+.09*Math.abs(v)));','pv.push(-.90-.085*v+side*Math.max(.003,.004+.080*fullness+fold),.779+height,-1.43+.235*u*(.91+.09*Math.abs(v)));')
rep('pm.userData.roomFabricFix535=true;mesh(pillowG,pm,0,0,0);','pm.userData.roomFabricFix535=true;const firstPillow105=mesh(pillowG,pm,0,0,0);firstPillow105.name="Bed pillow right";')
rep('const pillowSeam89=piping(pillowRim283,.0015,seam283);pillowSeam89.castShadow=false;','''const pillowSeam89=piping(pillowRim283,.0015,seam283);pillowSeam89.castShadow=false;
const secondPillowG105=pillowG.clone(),p105=secondPillowG105.attributes.position;
for(let i=0;i<p105.count;i++){
 const x=p105.getX(i),y=p105.getY(i),z=p105.getZ(i),u=(z+1.43)/.235,v=(y-.779)/.18;
 const dent=.045*Math.exp(-((u+.32)**2)/.14)*T.MathUtils.clamp((v+.2)/1.2,0,1);
 p105.setXYZ(i,x+.047+.040*v+.016*Math.sin(u*6+v*7)*(1-Math.min(1,Math.abs(u))),y-.024-dent+.014*u,-1.72+(z+1.43)*.94);
}
secondPillowG105.computeVertexNormals();secondPillowG105.computeBoundingBox();secondPillowG105.computeBoundingSphere();
const secondPillow105=mesh(secondPillowG105,pm,0,0,0);secondPillow105.name='Bed pillow left slumped';
const secondRim105=rim.filter((_,i)=>i%2===0).map(i=>[(p105.getX(i)+p105.getX(i+layer))*.5,(p105.getY(i)+p105.getY(i+layer))*.5,(p105.getZ(i)+p105.getZ(i+layer))*.5]);
piping(secondRim105,.0015,seam283).castShadow=false;
// Floral upper sheet beneath the pillows, naturally resting on the mattress.
const upperSheetG105=new T.PlaneGeometry(.66,.68,18,16),sheetP105=upperSheetG105.attributes.position;
for(let i=0;i<sheetP105.count;i++){
 const u=sheetP105.getX(i)/.66+.5,v=sheetP105.getY(i)/.68+.5;
 const x=-1.05+u*.69,z=-1.57+(v-.5)*.68;
 const wrinkle=.006*Math.sin(u*19+v*7)+.008*Math.exp(-((u-.71-.08*Math.sin(v*6))**2)/.027);
 sheetP105.setXYZ(i,x,.581+wrinkle,z);
}
for(let i=0;i<upperSheetG105.index.count;i+=3){const q=upperSheetG105.index.array[i+1];upperSheetG105.index.array[i+1]=upperSheetG105.index.array[i+2];upperSheetG105.index.array[i+2]=q;}
upperSheetG105.computeVertexNormals();
const upperSheetMat105=pillowcloth.clone();upperSheetMat105.side=T.DoubleSide;upperSheetMat105.userData.roomFabricFix535=true;
const upperSheet105=mesh(thicken29(upperSheetG105,.003),upperSheetMat105,0,0,0);upperSheet105.name='Bed floral upper sheet';''')
# One continuous duvet over the foot edge and exposed side edges with thick
# textile folds. Width at head stays between the padded arms.
rep(''' const edge=Math.sin(Math.PI*u), bend=Math.max(0,(v-.70)/.30), fold=Math.exp(-((u-.38-.06*Math.sin(v*5))**2)/.022);
 const x=.03+u*.98+.012*Math.sin(v*8)*edge;
 const z=-1.95+Math.min(v,.70)*1.02+.075*Math.sin(bend*Math.PI/2)+.012*bend*bend;
 const y=.598+.034*fold*(1-bend)+.005*Math.sin(u*19+v*5)*edge*(1-bend)-.32*bend*bend+.005*Math.sin(u*24)*bend;
 qp.setXYZ(i,x,y,z);''',
''' const vside=v*2-1,foot=T.MathUtils.clamp((u-.82)/.18,0,1),span=Math.min(u,.82)/.82;
 const x=-.40+span*1.265+.098*Math.sin(foot*Math.PI/2)+.017*foot;
 const clearArm=T.MathUtils.smoothstep(x,.08,.36),side=T.MathUtils.clamp((Math.abs(vside)-.78)/.22,0,1)*clearArm;
 const sideBand=T.MathUtils.clamp((Math.abs(vside)-.78)/.22,0,1);
 const z=-1.57+Math.sign(vside)*T.MathUtils.lerp(Math.abs(vside)*.342,Math.min(Math.abs(vside),.78)/.78*.387+.083*Math.sin(sideBand*Math.PI/2),clearArm);
 const a=(vside-.18-.20*Math.sin(span*6.4)),b=(vside+.44+.15*Math.sin(span*9.0+1.3));
 const rumple=.034*Math.exp(-a*a/.055)+.023*Math.exp(-b*b/.030)+.010*Math.sin(span*26+vside*12)*Math.sin(Math.PI*span);
 const transverse=.018*Math.exp(-((span-.28-.08*Math.sin(vside*4))**2)/.018)+.013*Math.exp(-((span-.68+.10*Math.sin(vside*5))**2)/.016);
 const drape=.53*Math.pow(foot,1.62)+.27*Math.pow(side,1.65)*(1-foot);
 const y=Math.max(.052,.605+rumple*(1-foot*.75)+transverse*(1-foot)-drape+.012*Math.sin(vside*17+foot*6)*foot);
 qp.setXYZ(i,x,y,z);''')
rep('mesh(thicken29(quiltGeo,.008),quiltMat,0,0,0);','const quilt105=mesh(thicken29(quiltGeo,.008),quiltMat,0,0,0);quilt105.name="Bed continuous draped duvet";')
# Track actual source bed meshes; this is also used for isolated geometry QA.
rep(';for(const o of scene.children.slice(first)){o.position.x=o.position.x*1.35-0.18;', ';for(const o of scene.children.slice(first)){o.userData.referenceFurniture105="bed";o.position.x=o.position.x*1.35-0.18;',1)
# Match existing geometry to the observed continuous crown: retain all top
# decks, use a joined mitered front and exposed-side profile instead of three
# overlapping projecting boxes.
rep('for(const [yy,hh,over] of [[2.435,.025,.012],[2.455,.018,.022],[2.475,.022,.032]])rounded(0,yy,-dep/2,w+over,hh,dep+over,wm,g,.005);','for(const [yy,hh] of [[2.435,.025],[2.455,.018],[2.475,.022]])rounded(0,yy,-dep/2,w-.006,hh,dep-.006,wm,g,.003);g.userData.referenceFurniture105="wardrobe";')
rep('let hx=(i===2?-1:1)*(w/2-.075);ball(hx,1.10,.047,.018,.018,.009,ringMat,g);ball(hx,1.092,.061,.008,.009,.012,ringMat,g);let ring=mesh(new T.TorusGeometry(.022,.0035,12,40),ringMat,hx,1.069,.065,g);ring.scale.y=1.18;','''let hx=(i===2?-1:1)*(w/2-.075);
const plate105=ball(hx,1.10,.040,.016,.018,.009,ringMat,g);plate105.name='Wardrobe brass ring plate';
ball(hx,1.092,.054,.008,.009,.012,ringMat,g);
let ring=mesh(new T.TorusGeometry(.022,.0035,10,28),ringMat,hx,1.069,.058,g);ring.scale.y=1.18;ring.name='Wardrobe brass ring handle';''')
rep('block(2.04,1.58,.55,.72);block(1.91,2.15,.42,.45);block(1.23,2.49,.50,.53);','''// Single continuous mitered crown with side returns, front and rear surfaces
// closed. Use the same existing timber material, no new reference photo.
{
 const path105=[new T.Vector2(fronts[0][0],fronts[0][1]),...fronts.map(a=>new T.Vector2(a[2],a[3]))];
 const nStart105=new T.Vector2(-(path105[1].y-path105[0].y),path105[1].x-path105[0].x).normalize(),nEnd105=new T.Vector2(-(path105[3].y-path105[2].y),path105[3].x-path105[2].x).normalize();
 path105.unshift(path105[0].clone().addScaledVector(nStart105,-.53));path105.push(path105[path105.length-1].clone().addScaledVector(nEnd105,-.53));
 const normals105=path105.slice(0,-1).map((p,i)=>{const d=path105[i+1].clone().sub(p);return new T.Vector2(-d.y,d.x).normalize();});
 const offset105=(dist)=>path105.map((p,i)=>{
  if(i===0)return p.clone().addScaledVector(normals105[0],dist);
  if(i===path105.length-1)return p.clone().addScaledVector(normals105[normals105.length-1],dist);
  const a=normals105[i-1],b=normals105[i],m=a.clone().add(b).normalize();return p.clone().addScaledVector(m,dist/Math.max(.35,m.dot(b)));
 });
 for(const [yy,hh,over] of [[2.435,.025,.012],[2.455,.018,.022],[2.475,.022,.035]]){
  const poly=offset105(over).concat(offset105(-.032).reverse()),shape=new T.Shape(poly.map(p=>new T.Vector2(p.x,-p.y)));shape.closePath();
  const g=new T.ExtrudeGeometry(shape,{depth:hh,bevelEnabled:true,bevelThickness:.002,bevelSize:.002,bevelSegments:1,curveSegments:1});
  const o=mesh(g,wm,0,yy-hh/2,0);o.rotation.x=-Math.PI/2;o.name='Wardrobe jointed crown';o.userData.referenceFurniture105="wardrobe";
 }
}
block(2.04,1.58,.55,.72);block(1.91,2.15,.42,.45);block(1.23,2.49,.50,.53);''')
# Four drawers, true profiled inset panels, two sculpted curved handles on
# each (no decorative balls at the center). Keep exact dresser shell footprint.
old='for(let i=0;i<3;i++){const oldY=.16+i*.25,y=.084+(i+.5)*.25;const old=dresser.children.filter(o=>Math.abs(o.position.y-oldY)<.002&&o.position.z>.20);for(const o of old)dresser.remove(o);const drawer=new T.Group();dresser.add(drawer);const parts=[];parts.push(rounded(0,y,.247,1.046,.246,.035,wood,drawer,.004));parts.push(rounded(0,y,.267,.94,.166,.012,wood,drawer,.004));parts.push(ball(0,y,.282,.045,.027,.014,brass,drawer));box(0,y-.105,.015,.97,.018,.39,inside34,drawer);for(const x of [-.475,.475])box(x,y-.025,.015,.018,.15,.39,inside34,drawer);box(0,y-.025,-.18,.97,.15,.018,inside34,drawer);furniture34.push({g:drawer,target:0,slide:.27,label:\'Ящик\',parts});}'
rep(old,'''for(let i=0;i<3;i++){const oldY=.16+i*.25;for(const o of dresser.children.filter(o=>Math.abs(o.position.y-oldY)<.002&&o.position.z>.20))dresser.remove(o);}
const drawerBrass105=mat(0x89633d,.36,.68);drawerBrass105.userData.roomAgedBrass549=true;
for(let i=0;i<4;i++){
 const y=.084+(i+.5)*.1875,drawer=new T.Group();drawer.name='Dresser drawer '+(i+1);dresser.add(drawer);
 drawer.userData.drawerCenter105=y;const parts=[];
 parts.push(rounded(0,y,.247,1.046,.246,.035,wood,drawer,.004));
 parts.push(rounded(0,y,.267,.94,.166,.012,wood,drawer,.004));
 for(const center of [-.305,.305]){
  const h=new T.Group();h.name='Dresser curved brass handle';h.position.set(center,y,.278);drawer.add(h);
  for(const sign of [-1,1]){
   ball(sign*.052,.024,.002,.013,.018,.006,drawerBrass105,h);
   ball(sign*.052,.020,.013,.007,.008,.010,drawerBrass105,h);
  }
  const pts=[];
  for(let j=0;j<=16;j++){const t=j/16,theta=Math.PI*t;pts.push(new T.Vector3(-.052*Math.cos(theta),.020-.067*Math.sin(theta),.011+.016*Math.sin(theta)));}
  mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts),20,.0048,8,false),drawerBrass105,0,0,0,h);
  ball(0,-.047,.027,.008,.007,.007,drawerBrass105,h);
 }
 box(0,y-.105,.015,.97,.018,.39,inside34,drawer);for(const x of [-.475,.475])box(x,y-.025,.015,.018,.15,.39,inside34,drawer);box(0,y-.025,-.18,.97,.15,.018,inside34,drawer);
 furniture34.push({g:drawer,target:0,slide:.27,label:'Ящик',parts});
}
dresser.userData.referenceFurniture105="dresser";''')
rep('for(const y of [.084,.334,.584,.834])rounded(0,y,.211,1.052,.009,.025,wood,dresser,.002);','for(const y of Array.from({length:5},(_,i)=>.084+i*.1875))rounded(0,y,.211,1.052,.009,.025,wood,dresser,.002);')
rep('front.geometry=profile420(1.046,.246,.035,[[.001,-.0175],[0,-.0165],[0,.0155],[.002,.0175]]);overlay.visible=false;','front.geometry=profile420(1.046,.246,.035,[[.001,-.0175],[0,-.0165],[0,.0155],[.005,.0175],[.025,.0175],[.033,.0115],[.037,.0100]]);front.name="Dresser recessed drawer front";overlay.visible=false;')
rep('door.geometry=profile420(w-.012,2.34,.045,[[.001,-.0225],[0,-.0215],[0,.0205],[.002,.0225]]);','door.geometry=profile420(w-.012,2.34,.045,[[.001,-.0225],[0,-.0215],[0,.0205],[.005,.0225],[.041,.0225],[.050,.013],[.057,.011]]);door.name="Wardrobe recessed door panel";')
# Scale all original independent drawer joinery, internal content, handles and
# rails about their own center (including parts added by existing later loops).
# Do it before collision bounds/GI/material pass.
rep('const moving247=furniture34.map(f=>{','''for(const f of furniture34)if(f.g.userData.drawerCenter105!==undefined){
 const y=f.g.userData.drawerCenter105;f.g.scale.y=.75;f.g.position.y=.25*y;
}
const moving247=furniture34.map(f=>{''')
# Speaker, tapered laundry container, realistic objects and loosely draped cap.
rep('rounded(-.32,.965,0,.27,.19,.25,black,dresser,.035);for(let i=0;i<4;i++){let a=rounded(-.32+(i%2)*.035,1.50+i*.035,0,.29-i*.018,.07,.23, i===1?mat(0x256c43):i===2?mat(0xffffff,.95,0,\'purplecloth\'):mat(0x30252c),dresser,.03);a.rotation.y=i*.38;}','''const speaker105=rounded(-.32,.965,0,.27,.19,.25,black,dresser,.019);speaker105.name='Dresser speaker cabinet';
const speakerGrille105=mat(0x171719,.96),speakerEdge105=mat(0x2d3034,.42);
for(const [y,rad] of [[.982,.065],[.915,.031]]){
 mesh(new T.CircleGeometry(rad,28),speakerGrille105,-.32,y,.126,dresser);
 mesh(new T.TorusGeometry(rad+.003,.004,6,28),speakerEdge105,-.32,y,.128,dresser);
}
for(const sign of [-1,1])rod([-.32+sign*.087,.896,.128],[-.32+sign*.023,.932,.128],.005,speakerEdge105,dresser);
const tote105=dresser.children.find(o=>o.geometry?.type==='CylinderGeometry'&&o.geometry.parameters.height===.48);
if(tote105){
 const front=tote105.material[0],g=new RoundedBoxGeometry(.33,.48,.26,4,.038),p=g.attributes.position;
 for(let i=0;i<p.count;i++){
  const y=p.getY(i),x=p.getX(i),z=p.getZ(i),t=(y+.24)/.48;
  p.setXYZ(i,x*(.92+.08*t),y,z*(.94+.06*t)+.004*Math.sin(18*y+13*x)*(1-Math.abs(x)/.165));
 }
 smoothSoft384(g);tote105.geometry=g;tote105.material=[white,white,white,white,front,white];tote105.position.y=1.325;tote105.name='Dresser tapered printed laundry container';
}
for(let i=0;i<4;i++){
 let a=soft(-.32+(i%2)*.035,1.587+i*.032,0,.30-i*.014,.068,.25,i===1?mat(0x256c43):i===2?mat(0xffffff,.95,0,'purplecloth'):mat(0x30252c),dresser,.030,'pillow',i+1);
 a.rotation.y=i*.34;a.rotation.z=(i%2?-.12:.10);
}
for(let i=0;i<3;i++){
 const o=soft(-.43+i*.087,.903,.16,.075,.064,.125,black,dresser,.028,'pillow',i+2);
 o.rotation.y=.18+i*.31;o.name='Dresser small black wrapped item';
}''')
rep('let tape=mesh(new T.TorusGeometry(.046,.014,12,48),white,.18,.89,.12,dresser);tape.rotation.x=Math.PI/2;mesh(new T.CylinderGeometry(.023,.026,.13,32),mat(0xe4c76c),.18,.96,.12,dresser);box(.18,.99,.144,.035,.075,.003,mat(0x263344),dresser);','''let tape=mesh(new T.TorusGeometry(.035,.010,10,32),white,.16,.882,.042,dresser);tape.rotation.x=Math.PI/2;tape.name='Dresser adhesive tape';
const tubeColors105=mat(0xf4f2e7,.68),tubeCap105=mat(0xf9f8f2,.45),tubeBand105=mat(0x283b61,.52);
const tube105=mesh(new T.CylinderGeometry(.020,.025,.12,20),tubeColors105,.22,.899,.115,dresser);tube105.rotation.z=Math.PI/2;tube105.name='Dresser horizontal cream tube';
const cap105=mesh(new T.CylinderGeometry(.020,.020,.023,20),tubeCap105,.149,.899,.115,dresser);cap105.rotation.z=Math.PI/2;
const band105=mesh(new T.CylinderGeometry(.021,.021,.005,20),tubeBand105,.164,.899,.115,dresser);band105.rotation.z=Math.PI/2;
const charger105=rounded(.28,.886,.185,.144,.018,.065,black,dresser,.006);charger105.name='Dresser black power bank';
const cord105=new T.CatmullRomCurve3([[.35,.892,.19],[.405,.89,.18],[.415,.882,.11],[.375,.881,.085],[.30,.881,.095],[.245,.881,.15],[.29,.89,.18],[.32,.893,.19]].map(p=>new T.Vector3(...p)));
mesh(new T.TubeGeometry(cord105,36,.0028,6,false),black,0,0,0,dresser).name='Dresser loose charging cable';''')
# The reference cap is a slumped knit volume, not a shallow sphere. Keep
# the existing actual cap texture and bronze/jade figurine below it.
rep('ball(0,.32,0,.095,.043,.076,capMat,fig);ball(-.035,.307,.045,.072,.022,.047,capMat,fig);','const hat105=soft(-.012,.320,.024,.195,.165,.158,capMat,fig,.060,"pillow",5);hat105.rotation.z=-.30;hat105.name="Dresser slumped knitted cap";')
# Show actual seven-segment digits in the existing live clock texture.
rep('function loop(t){', '''function drawClockDigits105(c,now){
 c.fillStyle='#08090b';c.fillRect(0,0,256,96);
 const segments=['abcdef','bc','abdeg','abcdg','bcfg','acdfg','acdefg','abc','abcdefg','abcdfg'];
 const digits=now.replace(/[^0-9]/g,'').slice(0,4);
 const bars={a:[8,5,27,6],g:[8,31,27,6],d:[8,57,27,6],f:[3,9,6,23],b:[34,9,6,23],e:[3,35,6,23],c:[34,35,6,23]};
 c.save();c.translate(18,14);c.shadowColor='#9fd4f9';c.shadowBlur=3;c.fillStyle='#eaf8ff';
 for(let i=0;i<digits.length;i++){
  const offset=i*53+(i>=2?12:0);
  for(const key of segments[Number(digits[i])]||''){
   const [x,y,w,h]=bars[key];c.beginPath();if(c.roundRect)c.roundRect(offset+x,y,w,h,Math.min(w,h)*.42);else c.rect(offset+x,y,w,h);c.fill();
  }
 }
 c.beginPath();c.arc(108,24,2.7,0,Math.PI*2);c.fill();c.beginPath();c.arc(108,45,2.7,0,Math.PI*2);c.fill();c.restore();
}
function loop(t){''')
rep("ctx.fillStyle='#050505';ctx.fillRect(0,0,256,96);ctx.fillStyle='#fffdf9';ctx.font='bold 65px monospace';ctx.textAlign='center';ctx.fillText(clockNow,128,72);","drawClockDigits105(ctx,clockNow);")
# Correct satin leather instead of treating it as high-roughness cloth.
rep('m.roughness=Math.max(m.roughness,.60);m.metalness=0;','m.roughness=m.userData.roomLeatherReference105?.48:Math.max(m.roughness,.60);m.metalness=0;')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
