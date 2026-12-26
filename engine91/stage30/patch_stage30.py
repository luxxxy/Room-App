"""Refine stage29 geometry after source/mesh inspection, with exact parent guard."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='5a45d9cf61826c0a1ac56ddf668d378e163f0b484c9c688c290ccc85260940b2'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:29','version:"9.1-dev",stage:30')
rep('grouped-geometry91-stage29-furniture-reference|','grouped-geometry91-stage30-furniture-reference|')
# Actual Three LatheGeometry normals measured using bundled v0.160.0:
# center-out profile pointed -Y (inward); reverse for front +Z after rotation.
rep('new T.LatheGeometry(driver109,64)','new T.LatheGeometry(driver109.slice().reverse(),64)')
# Small repeating perforation pattern on the true round driver, mipmapped.
rep('const driver109=[new T.Vector2(0,.001)', '''const grilleSize110=64,grilleData110=new Uint8Array(grilleSize110*grilleSize110*4);
for(let y=0;y<grilleSize110;y++)for(let x=0;x<grilleSize110;x++){
 const dx=(x%8)-3.5,dy=(y%8)-3.5,d=Math.hypot(dx,dy),v=Math.round(85+65*T.MathUtils.smoothstep(d,1.3,2.7));const k=(y*grilleSize110+x)*4;
 grilleData110[k]=grilleData110[k+1]=grilleData110[k+2]=v;grilleData110[k+3]=255;
}
const grilleTex110=new T.DataTexture(grilleData110,grilleSize110,grilleSize110,T.RGBAFormat);grilleTex110.wrapS=grilleTex110.wrapT=T.RepeatWrapping;grilleTex110.repeat.set(16,3);grilleTex110.minFilter=T.LinearMipmapLinearFilter;grilleTex110.magFilter=T.LinearFilter;grilleTex110.generateMipmaps=true;grilleTex110.needsUpdate=true;speakerGrille105.bumpMap=grilleTex110;speakerGrille105.bumpScale=.00025;
const driver109=[new T.Vector2(0,.001)''')
# Actual cap photo is visibly warm light grey, old material was dark green.
# Closed asymmetric knitted shell with a drooping crown and tiny knit relief;
# no new photo/asset or personally identifiable image is embedded.
a=s.index('const hat105=soft(-.012,.320,.024,.195,.165,.158,capMat,fig,.060,"pillow",5);')
b=s.index('// Laundry stack',a)
s=s[:a]+'''const capGrey110=mat(0xb9b4a9,.99);capGrey110.userData.roomFabricFix535=true;
const hatGeo110=new T.SphereGeometry(1,48,32),hatPos110=hatGeo110.attributes.position;
for(let i=0;i<hatPos110.count;i++){
 const x=hatPos110.getX(i),y=hatPos110.getY(i),z=hatPos110.getZ(i),a=Math.atan2(z,x),t=Math.acos(T.MathUtils.clamp(y,-1,1))/Math.PI;
 const rib=1+.025*Math.cos(a*18+1.6*Math.sin(t*8))*(1-y*y)+.018*Math.sin(t*26+a*3)*(1-y*y);
 hatPos110.setXYZ(i,.105*x*rib-.016*Math.max(0,y),.103*y+.011*x+.007*Math.sin(a*4)*(1-y*y),.092*z*rib+.013*Math.max(0,y));
}
hatGeo110.computeVertexNormals();const hat105=mesh(hatGeo110,capGrey110,-.010,.313,.033,fig);hat105.rotation.z=-.42;hat105.name="Dresser slumped knitted cap";
''' +s[b:]
# The figure's old magenta front placeholder is not visible in reference:
# keep the bronze silhouette and green draped sash instead.
rep('ball(0,.24,.046,.048,.045,.026,pink,fig);','ball(0,.24,.037,.039,.041,.018,bronze,fig);')
# Stage29 measured conservative AABB pair overlaps of 4 and 9.75 mm.
# Give the three individually wrapped items genuine clearance, preserving
# their placement in front of the speaker and on the tabletop.
rep("const o=soft(-.467+i*.095,.907,.183,.081,.064,.082,black,dresser,.028,'pillow',i+2);", "const o=soft(-.475+i*.105,.907,.183,.065,.064,.074,black,dresser,.025,'pillow',i+2);")
rep("o.rotation.y=.08+i*.05;o.name='Dresser small black wrapped item';", "o.rotation.y=.025+i*.020;o.name='Dresser small black wrapped item';")
# Support disk tangent to the speaker top instead of crossing it by 3 mm.
rep("white,-.325,1.103,-.015,dresser);lid109.scale.z", "white,-.325,1.106,-.015,dresser);lid109.scale.z")
# Garments visibly hang over the rim of the laundry bag, instead of only
# featureless horizontal pancakes. They sit outside the curved container.
rep("for(let i=0;i<3;i++){\n const o=soft(-.475", """for(const [kind,m] of [['green',mat(0x256c43,.97)],['purple',mat(0xffffff,.97,0,'purplecloth')]]){
 const canvas110=new T.PlaneGeometry(1,1,24,24),p=canvas110.attributes.position;
 for(let i=0;i<p.count;i++){
  const u=p.getX(i)+.5,v=p.getY(i)+.5,a=kind==='green'?Math.PI/2+(u-.5)*1.0:.24+(u-.5)*1.10;
  const y=1.647-v*(kind==='green'?.237:.178)+.012*Math.sin(u*11)*v,rx=.168+.010*Math.sin(u*20+v*5)*Math.sin(Math.PI*v),rz=.142+.008*Math.sin(u*17+v*6);
  p.setXYZ(i,-.325+rx*Math.sin(a),y,-.015+rz*Math.cos(a));
 }
 canvas110.computeVertexNormals();m.side=T.DoubleSide;m.userData.roomFabricFix535=true;
 const hanging110=mesh(thicken29(canvas110,.003),m,0,0,0,dresser);hanging110.name='Dresser laundry hanging cloth '+kind;
}
for(let i=0;i<3;i++){
 const o=soft(-.475""")
# Expose legs under the existing sofa silhouette without changing top height.
rep('rounded(-1.93,.27,.28,.83,.5,2.44,sofaBase109,scene,.055)','rounded(-1.93,.305,.28,.83,.43,2.44,sofaBase109,scene,.055)')
# Retain physically plausible flower scale on the continuous sofa covers;
# use independent mirrored UV maps with texel density in metres.
rep('const cover109=cloth250(floral,(u,v)=>{','''function floralCover110(rx,ry){const m=floral.clone();m.map=floral.map.clone();m.map.wrapS=m.map.wrapT=T.MirroredRepeatWrapping;m.map.repeat.set(rx,ry);m.map.needsUpdate=true;return m;}
const cover109=cloth250(floralCover110(3.2,1.35),(u,v)=>{''')
rep('const backCover109=cloth250(floral,(u,v)=>{','const backCover109=cloth250(floralCover110(3.3,.80),(u,v)=>{')
# The folded blanket photo is wide; map to the actual ~1.5 x .44m surface
# without using the same texture coordinates as the back cover.
rep('const throw109=cloth250(sheets,(u,v)=>{','''const throwMat110=sheets.clone();throwMat110.map=sheets.map.clone();throwMat110.map.wrapS=throwMat110.map.wrapT=T.MirroredRepeatWrapping;throwMat110.map.repeat.set(1.35,1.35*(.44/1.53)*(426/184));throwMat110.map.needsUpdate=true;
const throw109=cloth250(throwMat110,(u,v)=>{''')
# Broad soft irregular quilt folds and a second folded section at the right
# end of the actual sofa, keeping both laid on the fitted seat.
rep('const ridge=.078*Math.exp(-((v-.43-.19*Math.sin(u*10))**2)/.022)+.050*Math.exp(-((u-.35-.12*Math.sin(v*8))**2)/.028)+.025*Math.pow(.5+.5*Math.sin(u*26-v*11),3);','const ridge=.132*Math.exp(-((v-.43-.19*Math.sin(u*10))**2)/.022)+.090*Math.exp(-((u-.35-.12*Math.sin(v*8))**2)/.028)+.048*Math.pow(.5+.5*Math.sin(u*26-v*11),3);')
rep("const remote109=rounded(-1.67,.692,-.67,.15,.017,.041,mat(0x161719,.75),scene,.007);", """const folded110=cloth250(floralCover110(.62,.85),(u,v)=>{
 const z=-.87+.34*u+.020*Math.sin(v*7+u*5),x=-2.13+.44*v+.029*Math.sin(u*7+v*9);
 const mask=Math.pow(Math.max(0,Math.sin(Math.PI*u)*Math.sin(Math.PI*v)),.55);
 const h=.14*Math.exp(-((v-.25-.12*Math.sin(u*6))**2)/.032)+.10*Math.exp(-((v-.63-.10*Math.sin(u*11))**2)/.024)+.025*Math.sin(u*15+v*5)**2;
 return [x,seatHeight510(x,z)+.021+mask*h,z];
},36,32);folded110.name='Big sofa right folded floral cloth';
const remote109=rounded(-1.65,.692,-.69,.13,.017,.041,mat(0x161719,.75),scene,.007);""")
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
