"""Reference visual correction, not just neutral geometry checks.
The private photos are NOT embedded or published; use existing approved
textures and code-native fabric, fabric folds and hardware geometry.
"""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='8992cafb5b8a865096273737117457fc58c987ae32a9702fc5fe1579544f8878'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:33','version:"9.1-dev",stage:34')
rep('grouped-geometry91-stage33-directional-shelter|','grouped-geometry91-stage34-visual-reference|')
# Bed material: the actual complaint was not a UV ratio but the WRONG image
# under the pillow. The continuous beige bedlinen is the relevant asset.
rep('const linen=mat(0xffffff,.96,0,"bedlinen",2,2), pillowcloth=mat(0xffffff,.96,0,"bedpillow")','const linen=mat(0xe4d8c3,.96,0,"bedlinen",2,2), pillowcloth=mat(0xe9e0d1,.96,0,"bedpillow")')
rep('const pm=pillowcloth.clone();pm.side=T.FrontSide;','''const pm=pillowcloth.clone();pm.map=pillowcloth.map.clone();pm.map.wrapS=pm.map.wrapT=T.ClampToEdgeWrapping;pm.map.repeat.set(.61,1);pm.map.offset.set(.195,0);pm.map.needsUpdate=true;pm.side=T.FrontSide;''')
a=s.index('const upperSheetMat105=pillowcloth.clone();'); b=s.index('// Continuous quilt surface',a)
s=s[:a]+'''const upperSheetMat105=linen.clone();upperSheetMat105.side=T.DoubleSide;upperSheetMat105.userData.roomFabricFix535=true;
upperSheetMat105.map=linen.map.clone();upperSheetMat105.map.wrapS=upperSheetMat105.map.wrapT=T.MirroredRepeatWrapping;
// Same real beige linen and physical texel density as the draped duvet.
upperSheetMat105.map.repeat.set((.69*1.35)/.60,(.68*1.10)/(.60*260/420));upperSheetMat105.map.offset.set(.10,.10);upperSheetMat105.map.needsUpdate=true;
upperSheetMat105.userData.roomReferenceUV109=true;upperSheetMat105.userData.roomBedLinen112=true;
const upperSheet105=mesh(thicken29(upperSheetG105,.003),upperSheetMat105,0,0,0);upperSheet105.name='Bed continuous beige upper sheet';
''' + s[b:]
rep('const quiltMat=linen.clone();quiltMat.side=T.DoubleSide;','''const quiltMat=linen.clone();quiltMat.map=linen.map.clone();quiltMat.map.wrapS=quiltMat.map.wrapT=T.MirroredRepeatWrapping;quiltMat.map.repeat.set(3.35,2.4);quiltMat.map.offset.set(1.48,.10);quiltMat.map.needsUpdate=true;quiltMat.side=T.DoubleSide;''')
# Soften broad flat arms with a fuller rounded bevel. Preserve the existing
# curved reference envelope and one pillow. Actual leather is dark brown.
rep('armShape105,{depth:.062,bevelEnabled:true,bevelThickness:.020,bevelSize:.020,bevelSegments:5','armShape105,{depth:.062,bevelEnabled:true,bevelThickness:.026,bevelSize:.026,bevelSegments:6')
# A generated woven-fabric material for the uncovered sofa foundation, based
# on the coarse mottled beige sides and dark patterned side/front in photos.
rep('const sofaBase109=mat(0x8c8173,.98);const sofaBase109Mesh=rounded(-1.93,.305,.28,.83,.43,2.44,sofaBase109,scene,.055);', '''function sofaWeave112(patterned){const W=patterned?768:256,H=128,data=new Uint8Array(W*H*4);for(let y=0;y<H;y++)for(let x=0;x<W;x++){
 const n=((x*73856093^y*19349663)>>>0)%256/255-.5,thread=7*Math.sin(x*2.7)+5*Math.sin(y*2.5)+7*n;
 const u=x/W,v=y/H,blocks=Math.sin(u*48+v*5)*Math.cos(u*23-v*11),lines=Math.sin(u*147+v*12),margin=Math.min(u,1-u);
 const print=patterned?T.MathUtils.smoothstep(margin,.065,.12)*(.65*T.MathUtils.smoothstep(blocks,-.26,.25)+.35*T.MathUtils.smoothstep(lines,.45,.8)):0;
 const k=4*(x+y*W);data[k]=T.MathUtils.clamp(136+thread-79*print,0,255);data[k+1]=T.MathUtils.clamp(125+thread-72*print,0,255);data[k+2]=T.MathUtils.clamp(112+thread-67*print,0,255);data[k+3]=255;
 }const t=new T.DataTexture(data,W,H,T.RGBAFormat);t.colorSpace=T.SRGBColorSpace;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.generateMipmaps=true;t.wrapS=t.wrapT=T.RepeatWrapping;t.needsUpdate=true;return t;}
const sofaBase109=mat(0xffffff,.99),sofaFront112=mat(0xffffff,.99);sofaBase109.map=sofaWeave112(false);sofaFront112.map=sofaWeave112(true);sofaBase109.bumpMap=sofaBase109.map;sofaBase109.bumpScale=.0007;sofaFront112.bumpMap=sofaFront112.map;sofaFront112.bumpScale=.0006;const sofaBase109Mesh=rounded(-1.93,.305,.28,.83,.43,2.44,[sofaFront112,sofaBase109,sofaBase109,sofaBase109,sofaBase109,sofaBase109],scene,.070);''')
rep("const back40=tailored56(-2.28,.83,.28,.28,.75,2.44,flowers,.065,'back');","const back40=tailored56(-2.28,.795,.28,.28,.68,2.44,flowers,.080,'back');")
rep("for(const z of [-.89,1.45]){const o=tailored56(-1.92,.565,z,.78,.15,.18,flowers,.050,'arm');","for(const z of [-.89]){const o=tailored56(-1.92,.625,z,.76,.19,.17,flowers,.064,'arm');")
# Preserve soft hem only, not a rigid conspicuous seam band.
rep('Math.min(96,edge.length*2),.0018,6,true','Math.min(96,edge.length*2),.0011,6,true')
# actual seat uses light sheet, with irregular hanging folds. Flowers remain
# on back and folded duvet side; do not make uniform stretched floral seat.
rep('const cover109=cloth250(floralCover110(3.2,1.35),(u,v)=>{','''const seatCover112=sheets.clone();seatCover112.color.setHex(0xe2ddd5);seatCover112.map=sheets.map.clone();seatCover112.map.wrapS=seatCover112.map.wrapT=T.MirroredRepeatWrapping;seatCover112.map.repeat.set(2.5,1.10);seatCover112.map.needsUpdate=true;
const cover109=cloth250(seatCover112,(u,v)=>{''')
rep('f=.006*(.5+.5*Math.sin(u*29-v*13))+.008*Math.pow(Math.sin(u*17+v*6),4);','f=.008*(.5+.5*Math.sin(u*29-v*13))+.017*Math.pow(Math.sin(u*13+v*8),4)*(.55+.45*Math.sin(v*Math.PI));')
rep('const y=top-t*(.23+.045*Math.sin(u*11)+.018*Math.sin(u*28));const x=frontSeat521(y,z)+.010+.014*t*t+.006*Math.sin(u*27+v*5)*t;','const y=top-t*(.24+.060*Math.sin(u*11)+.028*Math.sin(u*28)+.018*Math.sin(u*43));const x=frontSeat521(y,z)+.010+.022*t*t+.013*Math.sin(u*27+v*5)*t;')
rep("cover109.name='Big sofa continuous floral seat cover';","cover109.name='Big sofa continuous loose light seat cover';")
rep('const backCover109=cloth250(floralCover110(3.3,.80),(u,v)=>{','''const backCover112=flowers.clone();backCover112.color.setHex(0xe7e2da);backCover112.map=flowers.map.clone();backCover112.map.wrapS=backCover112.map.wrapT=T.MirroredRepeatWrapping;backCover112.map.repeat.set(2.75,.85);backCover112.map.needsUpdate=true;
const backCover109=cloth250(backCover112,(u,v)=>{''')
rep('const z=-.87+2.30*u+.010*Math.sin(u*16+v*9),y=1.185-.53*v+.012*Math.sin(u*19)*Math.pow(1-v,4);','''const z=-.91+2.38*u+.012*Math.sin(u*16+v*9),top=1.131+.013*Math.sin(u*19)+.007*Math.sin(u*33);
 if(v<.085){const t=v/.085;return [-2.32+.14*Math.sin(t*Math.PI/2),top-.015*t,z];}const y=top-.015-.54*(v-.085)/.915;''')
rep('const folds=.005+.017*Math.pow(.5+.5*Math.sin(u*37+v*4),4)*Math.sin(Math.PI*v)+.009*Math.pow(Math.sin(u*12-v*7),2);','const folds=.007+.033*Math.pow(.5+.5*Math.sin(u*30+v*5),4)*Math.sin(Math.PI*v)+.018*Math.pow(Math.sin(u*11-v*6),2)*(.3+.7*v);')
# Replace the long triangular white ridge with actual bunched, nonlinear
# folds of blanket covering the center. Curvature varies along its length,
# fabric edges overlap in a soft fold, not a continuous tent ridge.
rep('const z=-.53+1.53*u+.05*Math.sin(v*5.2+u*7),x=-2.06+.44*v+.025*Math.sin(u*14+v*4);','''const z=-.43+1.39*u+.058*Math.sin(v*5.2+u*7),bunch=.5+.5*Math.sin(u*10+1.2),x=-2.09+.42*v+.045*Math.sin(v*11+u*12)*Math.sin(Math.PI*v)+.041*Math.sin(u*13+v*4);''')
rep('const ridge=.132*Math.exp(-((v-.43-.19*Math.sin(u*10))**2)/.022)+.090*Math.exp(-((u-.35-.12*Math.sin(v*8))**2)/.028)+.048*Math.pow(.5+.5*Math.sin(u*26-v*11),3);','''const bunch1=Math.exp(-((u-.28)**2)/.055),bunch2=Math.exp(-((u-.65)**2)/.036);const ridge=(.065+.065*bunch1)*Math.exp(-((v-.35-.17*Math.sin(u*12))**2)/.023)+.115*bunch2*Math.exp(-((v-.65-.12*Math.sin(u*8))**2)/.035)+.055*Math.pow(.5+.5*Math.sin(u*27-v*14),3)*(.3+.7*bunch);''')
rep('return [x,seatHeight510(x,z)+.025+mask*ridge,z];','return [x,seatHeight510(x,z)+.031+mask*ridge,z];')
rep('const throwMat110=sheets.clone();throwMat110.map=','const throwMat110=sheets.clone();throwMat110.color.setHex(0xe7e1d7);throwMat110.map=')
# Add visible floral underside folded across the same bundle edge, with
# controlled contact against the seat and an irregularly rolled strip.
rep("},54,38);throw109.name='Big sofa naturally folded blanket';", """},54,38);throw109.name='Big sofa naturally folded blanket';
const underside112=cloth250(floralCover110(1.3,.48),(u,v)=>{const z=.49+.46*u+.040*Math.sin(v*5+u*7),x=-1.98+.24*v+.025*Math.sin(u*11+v*6),mask=Math.max(0,Math.sin(Math.PI*u)*Math.sin(Math.PI*v));return [x,seatHeight510(x,z)+.032+.06*mask*(.6+.4*Math.sin(u*13+v*7)**2),z];},32,20);underside112.name='Big sofa turned floral blanket edge';""")
# Actual two pillows lean toward wall, with a flatter pillow section and
# irregular wrinkles instead of standing square blocks. Fit them to real back.
rep('[[.36,green],[-.17,stripe]]','[[.32,green],[-.16,stripe]]')
rep('sewnPillow520(-2.27,0,z,.23,.43,.46,m)','sewnPillow520(-2.24,0,z,.16,.40,.45,m)')
rep('o.rotation.z=.10;o.rotation.x=z>0?.045:-.065;','o.rotation.z=.37;o.rotation.x=z>0?.10:-.10;')
rep('o.position.y+=1.17-bb.min.y;','o.position.y+=1.12-bb.min.y;')
# Real lace runner is scalloped and oblong, exposing wood around edges;
# source texture happens to match the real aspect without repeating 2.4x.
rep('box(0,.87,0,1.02,.008,.42,mat(0xffffff,.9,0,"lace"),dresser);','''{const lace112=mat(0xece7da,.91,0,'newlace');lace112.map.wrapS=lace112.map.wrapT=T.ClampToEdgeWrapping;const V=[0,.875,0],UV=[.5,.5],I=[],N=128;for(let i=0;i<N;i++){const a=i/N*Math.PI*2,c=Math.cos(a),q=Math.sin(a),ruffle=1-.009*(.5-.5*Math.cos(a*36));const x=.503*Math.sign(c)*Math.pow(Math.abs(c),.42)*ruffle,z=.211*Math.sign(q)*Math.pow(Math.abs(q),.42)*ruffle;V.push(x,.875+.0005*Math.sin(a*17),z);UV.push(x/1.006+.5,z/.422+.5);}for(let i=0;i<N;i++)I.push(0,1+(i+1)%N,1+i);const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(V,3));g.setAttribute('uv',new T.Float32BufferAttribute(UV,2));g.setIndex(I);g.computeVertexNormals();lace112.side=T.DoubleSide;const cloth112=mesh(thicken29(g,.0015),lace112,0,0,0,dresser);cloth112.name='Dresser scalloped lace runner';cloth112.castShadow=false;}''')
# thicken29 expects a UV & normals and indexed triangles; radial runner has both.
rep('for(let x of [-.505,.505])rod([x,.878,-.20],[x,.878,.20],.003,blanket,dresser);','// The scalloped lace runner already has its own cloth perimeter.')
# Knitted hat: sculpted slouch with folded cuff and code-native loop pattern.
a=s.index('const capGrey110=mat(0xb9b4a9,.99);');b=s.index('// Laundry stack',a)
s=s[:a]+'''const knit112=document.createElement('canvas');knit112.width=knit112.height=256;const kc112=knit112.getContext('2d');kc112.fillStyle='#a8a39a';kc112.fillRect(0,0,256,256);
for(let r=0;r<20;r++)for(let c=0;c<16;c++){const x=c*16+(r%2?3:0),y=r*12.8,shade=((r*43+c*91)%17)-8;kc112.lineWidth=3.3;kc112.lineCap='round';kc112.strokeStyle='rgb('+(123+shade)+','+(119+shade)+','+(113+shade)+')';kc112.beginPath();kc112.moveTo(x+2,y+2);kc112.bezierCurveTo(x+1,y+7,x+6,y+11,x+8,y+12);kc112.bezierCurveTo(x+10,y+11,x+15,y+6,x+14,y+2);kc112.stroke();kc112.lineWidth=2;kc112.strokeStyle='rgb('+(202+shade)+','+(197+shade)+','+(187+shade)+')';kc112.beginPath();kc112.moveTo(x+4,y+2);kc112.bezierCurveTo(x+3,y+6,x+6,y+9,x+8,y+10);kc112.bezierCurveTo(x+11,y+8,x+13,y+4,x+12,y+2);kc112.stroke();}
const knitTex112=new T.CanvasTexture(knit112);knitTex112.colorSpace=T.SRGBColorSpace;knitTex112.wrapS=knitTex112.wrapT=T.RepeatWrapping;knitTex112.repeat.set(5.5,1.8);knitTex112.needsUpdate=true;
const capGrey110=mat(0xe5e0d8,.98);capGrey110.map=knitTex112;capGrey110.bumpMap=knitTex112;capGrey110.bumpScale=.0013;capGrey110.userData.roomFabricFix535=true;capGrey110.userData.roomKnit112=true;
const capProfile112=[[-.088,.077],[-.077,.091],[-.057,.095],[-.048,.092],[-.031,.102],[.008,.111],[.038,.106],[.063,.090],[.084,.055],[.092,.014],[.092,0]];
const capN112=64,capRows112=48,cp112=[],cu112=[],ci112=[];
for(let j=0;j<=capRows112;j++){const t=j/capRows112,q=t*(capProfile112.length-1),k=Math.min(capProfile112.length-2,Math.floor(q)),f=q-k,y0=T.MathUtils.lerp(capProfile112[k][0],capProfile112[k+1][0],f),r0=T.MathUtils.lerp(capProfile112[k][1],capProfile112[k+1][1],f);
 for(let i=0;i<=capN112;i++){const u=i/capN112,a=u*2*Math.PI,fold=.0045*Math.sin(a*7+t*9)*Math.sin(Math.PI*t)+.0023*Math.sin(a*21-t*4)*Math.sin(Math.PI*t),rad=Math.max(0,r0+fold*(r0/.111));cp112.push(rad*Math.sin(a)-.024*t*t,y0+.012*Math.cos(a)*(1-t)-.014*Math.sin(a*2+1)*Math.sin(Math.PI*t),.86*rad*Math.cos(a)+.017*t*t);cu112.push(u,t);}}
for(let j=0;j<capRows112;j++)for(let i=0;i<capN112;i++){const a=j*(capN112+1)+i,b=a+capN112+1;ci112.push(a,b,a+1,b,b+1,a+1);}
const hatGeo110=new T.BufferGeometry();hatGeo110.setAttribute('position',new T.Float32BufferAttribute(cp112,3));hatGeo110.setAttribute('uv',new T.Float32BufferAttribute(cu112,2));hatGeo110.setIndex(ci112);hatGeo110.computeVertexNormals();const k112=24*(capN112+1)+16;if(hatGeo110.attributes.normal.getX(k112)<0){for(let i=0;i<ci112.length;i+=3){const q=ci112[i+1];ci112[i+1]=ci112[i+2];ci112[i+2]=q;}hatGeo110.setIndex(ci112);hatGeo110.computeVertexNormals();}
const hat105=mesh(hatGeo110,capGrey110,-.010,.313,.033,fig);hat105.rotation.z=-.42;hat105.name="Dresser slumped knitted cap";hat105.material.side=T.DoubleSide;
''' +s[b:]
# A tapered faceted speaker cabinet with a REAL circular recessed grille
# aperture, shaped face and two visible metallic-chevron fascia members.
a=s.index('const speakerBody109=mat(');b=s.index('const tote105=',a)
s=s[:a]+'''const speakerBody109=mat(0x242527,.62),speakerGrille105=mat(0x383a3d,.85),speakerEdge105=mat(0x55585a,.53),speakerFascia112=mat(0xb0b0ad,.54,.35);
const speakerOutline112=new T.Shape();speakerOutline112.moveTo(-.141,-.075);speakerOutline112.lineTo(-.142,.092);speakerOutline112.lineTo(-.122,.111);speakerOutline112.lineTo(.122,.111);speakerOutline112.lineTo(.142,.092);speakerOutline112.lineTo(.141,-.075);speakerOutline112.lineTo(.112,-.111);speakerOutline112.lineTo(-.112,-.111);speakerOutline112.closePath();
const aperture112=new T.Path();aperture112.absarc(0,.016,.083,0,Math.PI*2,true);speakerOutline112.holes.push(aperture112);
const enclosure112=new T.ExtrudeGeometry(speakerOutline112,{depth:.252,bevelEnabled:true,bevelThickness:.004,bevelSize:.004,bevelSegments:3,curveSegments:32,steps:1});
const speaker105=mesh(enclosure112,speakerBody109,-.325,.989,-.135,dresser);speaker105.name='Dresser shaped speaker cabinet';
const rear112=rounded(-.325,.989,-.139,.272,.215,.008,speakerBody109,dresser,.004);rear112.name='Dresser speaker rear panel';
const driver109=[new T.Vector2(0,.001),new T.Vector2(.023,.002),new T.Vector2(.046,.008),new T.Vector2(.069,.016),new T.Vector2(.078,.017),new T.Vector2(.083,.012)];
const cone109=mesh(new T.LatheGeometry(driver109.slice().reverse(),64),speakerGrille105,-.325,1.005,.101,dresser);cone109.rotation.x=Math.PI/2;cone109.name='Dresser round recessed speaker driver';
const W112=128,grilleData112=new Uint8Array(W112*W112*4);for(let y=0;y<W112;y++)for(let x=0;x<W112;x++){const dx=(x%8)-3.5,dy=(y%8)-3.5,d=Math.hypot(dx,dy),v=Math.round(24+137*T.MathUtils.smoothstep(d,1.6,2.7));const k=(y*W112+x)*4;grilleData112[k]=grilleData112[k+1]=grilleData112[k+2]=v;grilleData112[k+3]=255;}
const grilleTex112=new T.DataTexture(grilleData112,W112,W112,T.RGBAFormat);grilleTex112.colorSpace=T.SRGBColorSpace;grilleTex112.wrapS=grilleTex112.wrapT=T.RepeatWrapping;grilleTex112.repeat.set(3,3);grilleTex112.minFilter=T.LinearMipmapLinearFilter;grilleTex112.magFilter=T.LinearFilter;grilleTex112.generateMipmaps=true;grilleTex112.needsUpdate=true;
const grilleMat112=mat(0x78797b,.83,.15);grilleMat112.map=grilleTex112;grilleMat112.bumpMap=grilleTex112;grilleMat112.bumpScale=.00035;
mesh(new T.CircleGeometry(.080,64),grilleMat112,-.325,1.005,.123,dresser).name='Dresser perforated circular speaker grille';
mesh(new T.TorusGeometry(.081,.0035,10,64),speakerEdge105,-.325,1.005,.123,dresser).name='Dresser round speaker surround';
for(const sign of [-1,1]){rod([-.325+sign*.076,.885,.126],[-.325,.929,.133],.0045,speakerFascia112,dresser).name='Dresser silver speaker chevron';rod([-.325+sign*.048,.883,.126],[-.325,.909,.133],.0038,speakerFascia112,dresser).name='Dresser silver speaker chevron';}
''' +s[b:]
# A structured fabric container, flatter printed front and softly rounded corners.
rep('x=(rx+seam)*Math.sin(a),z=(rz+seam)*Math.cos(a);','x=(rx+seam)*Math.sign(Math.sin(a))*Math.pow(Math.abs(Math.sin(a)),.70),z=(rz+seam)*Math.sign(Math.cos(a))*Math.pow(Math.abs(Math.cos(a)),.70);')
rep('new T.CylinderGeometry(.163,.145,.004,64),white,-.325,1.106','new T.CylinderGeometry(.145,.145,.004,64),white,-.325,1.106')
rep('y=1.647-v*(kind===\'green\'?.237:.178)+.012*Math.sin(u*11)*v,rx=.168+.010*Math.sin(u*20+v*5)*Math.sin(Math.PI*v),rz=.142+.008*Math.sin(u*17+v*6);','y=1.647-v*(kind===\'green\'?.19+.068*Math.sin(Math.PI*u):.13+.055*Math.sin(Math.PI*u))+.018*Math.sin(u*11)*v,rx=.168+.018*Math.sin(u*20+v*5)*Math.sin(Math.PI*v),rz=.142+.012*Math.sin(u*17+v*6);')
# Real wrapped black items are rolled cylindrical packets, not tiny rock-like
# soft cushions. Distinct shrink-wrapped folds without intersecting neighbours.
a=s.index("for(let i=0;i<3;i++){\n const o=soft(-.475");b=s.index('let tape=',a)
s=s[:a]+'''const wrapMaterial112=mat(0x151618,.39,.02);
for(let i=0;i<3;i++){
 const g=new T.CylinderGeometry(.030,.032,.075,32,14),a=g.attributes.position;for(let j=0;j<a.count;j++){const x=a.getX(j),y=a.getY(j),z=a.getZ(j),phi=Math.atan2(z,x),t=y/.075+.5,r=1+.035*Math.sin(phi*7+t*15+i)+.022*Math.sin(phi*19-t*9);a.setXYZ(j,x*r,y+.002*Math.sin(phi*4+i)*Math.pow(Math.abs(t-.5)*2,4),z*r);}smoothSoft384(g);
 const o=mesh(g,wrapMaterial112,-.475+i*.105,.907,.183,dresser);o.rotation.x=Math.PI/2;o.rotation.z=.025+i*.020;o.name='Dresser small black wrapped item';
 const tape112=rounded(o.position.x,.939,.173,.016,.002,.025,mat(0xc8c7c1,.87),dresser,.001);tape112.rotation.y=.12+i*.07;tape112.castShadow=false;
}
''' +s[b:]
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
