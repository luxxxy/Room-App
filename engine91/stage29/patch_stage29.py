"""TEST6 first furniture geometry pass; exact TEST5 source only."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='02a449126bd69ae58521f9b9fd38827ee43408469b595702a1cab9158973956c'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:28','version:"9.1-dev",stage:29')
rep('grouped-geometry91-stage28-world-contact|','grouped-geometry91-stage29-furniture-reference|')
# Bed: the original 440:135 pillow photograph was mapped over almost square
# sheeting; respect physical texel aspect with independent mirrored texture.
rep('sheetP105.setXYZ(i,x,.581+wrinkle,z);','sheetP105.setXYZ(i,x,.584+Math.max(-.002,wrinkle*.6),z);')
rep('const upperSheetMat105=pillowcloth.clone();upperSheetMat105.side=T.DoubleSide;upperSheetMat105.userData.roomFabricFix535=true;', '''const upperSheetMat105=pillowcloth.clone();upperSheetMat105.side=T.DoubleSide;upperSheetMat105.userData.roomFabricFix535=true;
upperSheetMat105.map=pillowcloth.map.clone();upperSheetMat105.map.wrapS=upperSheetMat105.map.wrapT=T.MirroredRepeatWrapping;
// 0.9315 x 0.748 m surface, original image 440 x 135: isotropic texels.
upperSheetMat105.map.repeat.set(.90,.90*(.68*1.10)/(.69*1.35)*(440/135));upperSheetMat105.map.offset.set(.05,.13);upperSheetMat105.map.needsUpdate=true;
upperSheetMat105.userData.roomReferenceUV109=true;''')
# Dresser: enclosed sculpted speaker body, round recessed grille/cone and
# low-profile cabinet details. Actual curved body, not a circle photo.
a=s.index('const speaker105=rounded(-.32,.965')
b=s.index('const tote105=',a)
s=s[:a]+'''const speakerBody109=mat(0x171719,.77),speakerGrille105=mat(0x181a1b,.89),speakerEdge105=mat(0x303236,.53);
const speaker105=rounded(-.325,.989,-.015,.30,.23,.27,speakerBody109,dresser,.048);speaker105.name='Dresser rounded speaker cabinet';
// Rotationally symmetric driver has concave cone, surround and dust cap.
const driver109=[new T.Vector2(0,.001),new T.Vector2(.023,.002),new T.Vector2(.046,.008),new T.Vector2(.069,.016),new T.Vector2(.078,.017),new T.Vector2(.083,.012),new T.Vector2(.086,.004)];
const cone109=mesh(new T.LatheGeometry(driver109,64),speakerGrille105,-.325,1.007,.122,dresser);cone109.rotation.x=Math.PI/2;cone109.name='Dresser round recessed speaker driver';
mesh(new T.TorusGeometry(.081,.005,10,64),speakerEdge105,-.325,1.007,.139,dresser).name='Dresser round speaker surround';
ball(-.325,1.007,.129,.025,.025,.009,speakerBody109,dresser);
for(const sign of [-1,1]){rod([-.325+sign*.077,.889,.114],[-.325,.936,.143],.004,speakerEdge105,dresser);rod([-.325+sign*.047,.886,.115],[-.325,.916,.143],.0035,speakerEdge105,dresser);}
''' +s[b:]
# Laundry container: actual smooth elliptical fabric shell, printed front
# sector with cylindrical UVs (existing photo), base sits on speaker.
a=s.index('if(tote105){\n const front=tote105.material[0]')
b=s.index('for(let i=0;i<4;i++){',a)
s=s[:a]+'''if(tote105){
 const front=tote105.material[0],N=80,H=32,verts=[],uv=[],idx=[],g=new T.BufferGeometry();
 for(let j=0;j<=H;j++)for(let i=0;i<=N;i++){
  const t=j/H,a=(i/N-.5)*Math.PI*2,rx=.145+.018*t,rz=.119+.014*t;
  const seam=.0022*Math.sin(a*7+t*16)*Math.sin(Math.PI*t),x=(rx+seam)*Math.sin(a),z=(rz+seam)*Math.cos(a);
  verts.push(x,(t-.5)*.48,z);uv.push(i/N,t);
 }
 for(let j=0;j<H;j++)for(let i=0;i<N;i++){const a=j*(N+1)+i,b=a+N+1;idx.push(a,b,a+1,b,b+1,a+1);}
 for(let j=0;j<H;j++)for(let i=0;i<N;i++){const print=i>=N*.30&&i<N*.70;g.addGroup((j*N+i)*6,6,print?1:0);if(print)for(const e of [i,i+1]){uv[(j*(N+1)+e)*2]=(e-N*.30)/(N*.40);uv[((j+1)*(N+1)+e)*2]=(e-N*.30)/(N*.40);}}
 // Combine adjacent equal-material groups into bounded draw count by
 // reordering triangles; no geometry duplicated, no coplanar decal.
 const groups=g.groups.slice(),reordered=[];g.clearGroups();for(let materialIndex=0;materialIndex<2;materialIndex++){const start=reordered.length;for(const q of groups)if(q.materialIndex===materialIndex)reordered.push(...idx.slice(q.start,q.start+q.count));g.addGroup(start,reordered.length-start,materialIndex);}
 g.setAttribute('position',new T.Float32BufferAttribute(verts,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(reordered);g.computeVertexNormals();
 // The side wall is outward-facing; flip if needed (parametric a uses sin/cos).
 const normal=g.attributes.normal;const k=Math.floor(H/2)*(N+1)+Math.floor(N/2);if(normal.getZ(k)<0){for(let i=0;i<g.index.count;i+=3){const q=g.index.array[i+1];g.index.array[i+1]=g.index.array[i+2];g.index.array[i+2]=q;}g.computeVertexNormals();}
 g.computeBoundingBox();g.computeBoundingSphere();tote105.geometry=g;tote105.material=[white,front];tote105.position.set(-.325,1.344,-.015);tote105.scale.set(1,1,1);tote105.name='Dresser curved printed laundry container';
 const lid109=mesh(new T.CylinderGeometry(.163,.145,.004,64),white,-.325,1.103,-.015,dresser);lid109.scale.z=.82;lid109.name='Dresser laundry container bottom';
 const upper109=mesh(new T.TorusGeometry(.162,.003,8,64),white,-.325,1.584,-.015,dresser);upper109.rotation.x=Math.PI/2;upper109.scale.y=.82;
}
''' +s[b:]
rep('let a=soft(-.32+(i%2)*.035,1.587+i*.032,0,.30-i*.014,.068,.25,','let a=soft(-.325+(i%2)*.030,1.607+i*.039,-.015,.29-i*.012,.065,.23,')
rep('const o=soft(-.43+i*.087,.903,.16,.075,.064,.125,black,dresser,.028,\'pillow\',i+2);','const o=soft(-.467+i*.095,.907,.183,.081,.064,.082,black,dresser,.028,\'pillow\',i+2);')
rep('o.rotation.y=.18+i*.31;o.name=\'Dresser small black wrapped item\';','o.rotation.y=.08+i*.05;o.name=\'Dresser small black wrapped item\';')
rep('fig.position.set(.04,.88,.08);','fig.position.set(-.035,.879,.055);')
rep('let tape=mesh(new T.TorusGeometry(.035,.010,10,32),white,.16,.882,.042,dresser);','let tape=mesh(new T.TorusGeometry(.032,.009,10,40),white,.125,.884,-.074,dresser);')
rep('tubeColors105,.22,.899,.115,dresser','tubeColors105,.245,.899,.091,dresser')
rep('tubeCap105,.149,.899,.115,dresser','tubeCap105,.174,.899,.091,dresser')
rep('tubeBand105,.164,.899,.115,dresser','tubeBand105,.189,.899,.091,dresser')
rep('const charger105=rounded(.28,.886,.185,.144,.018,.065,black,dresser,.006);','const charger105=rounded(.285,.886,.19,.144,.018,.065,black,dresser,.006);')
rep('[[.35,.892,.19],[.405,.89,.18],[.415,.882,.11],[.375,.881,.085],[.30,.881,.095],[.245,.881,.15],[.29,.89,.18],[.32,.893,.19]]','[[.354,.892,.19],[.401,.881,.185],[.419,.88,.154],[.38,.88,.137],[.275,.88,.139],[.197,.88,.157],[.187,.88,.205],[.243,.881,.231],[.335,.881,.229],[.36,.891,.21]]')
rep('let rag=rounded(-.17,.89,.16,.19,.04,.16,mat(0xb89ba8,.95),dresser,.019);rag.rotation.y=.35;','let rag=soft(.005,.892,-.116,.132,.032,.090,mat(0xb89ba8,.95),dresser,.014,"pillow",8);rag.rotation.y=.18;rag.name="Dresser folded pink cloth";')
# Door: separate rail/panel geometry around inset frosted strips, not opaque
# slab plus decals. Preserve hinge, dimensions, and actual interactive group.
a=s.index('const doorFinish302=mat(0x30231e,.52);')
b=s.index('// Door jamb and stop',a)
s=s[:a]+'''const doorFinish302=mat(0xffffff,.82,0,'doorPhoto300');
const doorInset302=mat(0xffffff,.84,0,'doorPhoto300');
const doorGlass302=mat(0x859391,.46,.05);
for(const o of [...door.children]){if(o.isMesh)door.remove(o);}
const doorStile109=doorFinish302.clone();doorStile109.map=doorFinish302.map.clone();doorStile109.map.center.set(.5,.5);doorStile109.map.rotation=Math.PI/2;doorStile109.map.needsUpdate=true;
for(const x of [.065,.785])rounded(x,1.055,0,.13,2.07,.055,doorStile109,door,.003).name='Entry door vertical stile';
const glassYs109=[.098,.507,.916,1.325,1.734],glassH109=.039,doorPanelW109=.59;
let bottom109=.020;
for(const y of [...glassYs109,2.110]){
 const hi=Math.min(2.090,y-glassH109/2),height=hi-bottom109;
 if(height>.007){const seam=height>.22?.0014:0;const n=seam?2:1;for(let i=0;i<n;i++)rounded(.425,bottom109+(i+.5)*height/n,0,doorPanelW109,height/n-seam,.055,doorInset302,door,.002).name='Entry door horizontal wood panel';}
 if(y<2.09){const g=rounded(.425,y,0,doorPanelW109,glassH109,.009,doorGlass302,door,.0015);g.name='Entry door recessed frosted strip';}
 bottom109=y+glassH109/2;
}
for(const side of [-1,1]){const k=mesh(new T.CylinderGeometry(.035,.035,.012,48),steel,.75,1.04,side*.034,door);k.rotation.x=Math.PI/2;k.name='Entry door knob rosette';const stem=mesh(new T.CylinderGeometry(.014,.014,.025,32),steel,.75,1.04,side*.051,door);stem.rotation.x=Math.PI/2;ball(.75,1.04,side*.073,.028,.028,.030,steel,door).name='Entry door round chrome knob';}
for(const y of [.32,1.78])mesh(new T.CylinderGeometry(.012,.012,.09,24),steel,.025,y,.041,door).name='Entry hinge barrel';
''' +s[b:]
# Sofa: preserve footprint and collisions; expose woven upholstery at base,
# drape geometry over seat and back, reposition pillows on top of backrest.
rep('rounded(-1.93,.27,.28,.83,.5,2.44,dark,scene,.045); const sofaSeam378=', '''const sofaBase109=mat(0x8c8173,.98);const sofaBase109Mesh=rounded(-1.93,.27,.28,.83,.5,2.44,sofaBase109,scene,.055);sofaBase109Mesh.name='Big sofa woven upholstery base';sofaBase109Mesh.userData.referenceFurniture105='sofa';
for(const x of [-2.235,-1.62])for(const z of [-.84,1.40]){const foot=rod([x,.11,z],[x+.026,.015,z+(z<0?-.024:.024)],.018,steel);foot.name='Big sofa metal foot';foot.userData.referenceFurniture105='sofa';}
const sofaSeam378=''')
rep("const back40=tailored56(-2.28,.83,.28,.28,.75,2.44,flowers,.065,'back');", "const back40=tailored56(-2.28,.83,.28,.28,.75,2.44,flowers,.065,'back');back40.name='Big sofa upholstered backrest';back40.userData.referenceFurniture105='sofa';")
rep("for(const z of [-.89,1.45])tailored56(-1.92,.65,z,.8,.30,.22,flowers,.065,'arm');", "for(const z of [-.89,1.45]){const o=tailored56(-1.92,.565,z,.78,.15,.18,flowers,.050,'arm');o.name='Big sofa low curved arm';o.userData.referenceFurniture105='sofa';}")
rep("const seatMeshes510=[];for(let i=0;i<3;i++)seatMeshes510.push(tailored56(-1.93,.52,.28+(i-1)*.746,.78,.23,.738,seat40,.045,'seat'));", "const seatMeshes510=[];for(let i=0;i<3;i++){const o=tailored56(-1.93,.52,.28+(i-1)*.746,.78,.23,.738,seat40,.045,'seat');o.name='Big sofa seat cushion';o.userData.referenceFurniture105='sofa';seatMeshes510.push(o);}")
rep('const hit=frontRay521.intersectObjects(seatMeshes510,false)[0];return hit?hit.point.x:-1.54;', 'sofaBase109Mesh.updateMatrixWorld(true);const hit=frontRay521.intersectObjects([...seatMeshes510,sofaBase109Mesh],false)[0];return hit?hit.point.x:-1.51;')
# Mark cloth geometry explicitly for targeted validation (return the actual mesh).
rep('mesh(thicken29(g,.004),mm,0,0,0);const edge=[];','const clothMesh109=mesh(thicken29(g,.004),mm,0,0,0);clothMesh109.userData.referenceFurniture105="sofa";const edge=[];')
rep('mesh(new T.TubeGeometry(curve,Math.min(96,edge.length*2),.0018,6,true),em,0,0,0).castShadow=false;}','mesh(new T.TubeGeometry(curve,Math.min(96,edge.length*2),.0018,6,true),em,0,0,0).castShadow=false;return clothMesh109;}')
a=s.index('cloth250(sheets,(u,v)=>{const z=-.82+2.2*u;')
b=s.index('// 5.21: closed sewn cushion',a)
s=s[:a]+'''const cover109=cloth250(floral,(u,v)=>{
 const z=-.84+2.24*u+.007*Math.sin(v*13+u*24),f=.006*(.5+.5*Math.sin(u*29-v*13))+.008*Math.pow(Math.sin(u*17+v*6),4);
 if(v<=.66){const x=-2.24+.67*v/.66;return [x,seatHeight510(x,z)+.008+f,z];}
 const t=(v-.66)/.34,top=seatHeight510(-1.57,z)+.008;
 const y=top-t*(.23+.045*Math.sin(u*11)+.018*Math.sin(u*28));const x=frontSeat521(y,z)+.010+.014*t*t+.006*Math.sin(u*27+v*5)*t;return [x,y,z];
},64,48);cover109.name='Big sofa continuous floral seat cover';
// A hanging floral back cover with real folds attached to the padded back.
back40.updateMatrixWorld(true);const backRay109=new T.Raycaster();
const backCover109=cloth250(floral,(u,v)=>{
 const z=-.87+2.30*u+.010*Math.sin(u*16+v*9),y=1.185-.53*v+.012*Math.sin(u*19)*Math.pow(1-v,4);
 backRay109.set(new T.Vector3(-1.45,y,z),frontDir521);const hit=backRay109.intersectObject(back40,false)[0];
 const folds=.005+.017*Math.pow(.5+.5*Math.sin(u*37+v*4),4)*Math.sin(Math.PI*v)+.009*Math.pow(Math.sin(u*12-v*7),2);
 return [(hit?hit.point.x:-2.12)+folds,y,z];
},60,38);backCover109.name='Big sofa draped floral back cover';
// One crumpled blanket, following the real seat with elevated irregular folds.
const throw109=cloth250(sheets,(u,v)=>{
 const z=-.53+1.53*u+.05*Math.sin(v*5.2+u*7),x=-2.06+.44*v+.025*Math.sin(u*14+v*4);
 const mask=Math.pow(Math.max(0,Math.sin(Math.PI*u)*Math.sin(Math.PI*v)),.60);
 const ridge=.078*Math.exp(-((v-.43-.19*Math.sin(u*10))**2)/.022)+.050*Math.exp(-((u-.35-.12*Math.sin(v*8))**2)/.028)+.025*Math.pow(.5+.5*Math.sin(u*26-v*11),3);
 return [x,seatHeight510(x,z)+.025+mask*ridge,z];
},54,38);throw109.name='Big sofa naturally folded blanket';
const remote109=rounded(-1.67,.692,-.67,.15,.017,.041,mat(0x161719,.75),scene,.007);remote109.rotation.y=.24;remote109.name='Big sofa black remote';remote109.userData.referenceFurniture105='sofa';
''' +s[b:]
a=s.index('// 5.9: fit rotated pillow mesh to the actual seat and backrest surfaces.')
b=s.index('block(-1.93,.28,.83,2.44);',a)
s=s[:a]+'''// Two real decorative pillows rest on the top of the backrest, not seat.
for(const [z,m] of [[.36,green],[-.17,stripe]]){
 const o=sewnPillow520(-2.27,0,z,.23,.43,.46,m);o.material.side=T.FrontSide;o.material.envMapIntensity=.18;o.receiveShadow=true;o.castShadow=true;
 o.name='Big sofa upper-back decorative pillow';o.userData.referenceFurniture105='sofa';o.rotation.z=.10;o.rotation.x=z>0?.045:-.065;
 o.updateMatrixWorld(true);let bb=new T.Box3().setFromObject(o,true);o.position.y+=1.17-bb.min.y;
 if(bb.min.x< -2.435)o.position.x+=-2.435-bb.min.x;
 o.updateMatrixWorld(true);
 // Raycast downward onto actual padded backrest and find supported bottom.
 const ray=new T.Raycaster(),p=o.geometry.attributes.position,pt=new T.Vector3();let clearance=Infinity;
 for(let i=0;i<p.count;i++){
  pt.fromBufferAttribute(p,i).applyMatrix4(o.matrixWorld);ray.set(new T.Vector3(pt.x,2,pt.z),down510);const hit=ray.intersectObject(back40,false)[0];if(hit)clearance=Math.min(clearance,pt.y-hit.point.y);
 }
 if(Number.isFinite(clearance))o.position.y-=clearance+.003;
 o.updateMatrixWorld(true);
}
''' +s[b:]
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
