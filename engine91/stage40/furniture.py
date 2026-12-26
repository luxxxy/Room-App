"""TEST8 local reference furniture patch. Unique anchors; no stage/cache identity edits."""
from pathlib import Path
import sys, hashlib, re
src=Path(sys.argv[1]);dst=Path(sys.argv[2]);s=src.read_text()
original=s
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
def between(a,b,replacement):
 global s
 assert s.count(a)==1,(a,s.count(a))
 assert s.count(b)==1,(b,s.count(b))
 start=s.index(a);end=s.index(b,start+len(a))
 s=s[:start]+replacement+s[end:]
# Use already-approved local images, extracting mostly neutral print instead of baking
# photographed folding/shading twice. No additional image bytes or personal reference photos.
rep("// Bed below window and sofa on west wall.", """// TEST8: neutral fabric albedo from existing approved photo crops only.
// Convert to a bounded high-pass plus source hue; preserve small print/knit detail,
// suppress long broad photographed folds which would otherwise be lit twice.
function neutralFabric114(source,kind){
 const canvas=document.createElement('canvas');canvas.width=canvas.height=2;
 const c=canvas.getContext('2d',{willReadFrequently:true});c.fillStyle=kind==='pillow'?'#d9cdb8':kind==='knit'?'#b3b0a7':'#ddd6c9';c.fillRect(0,0,2,2);
 const map=new T.CanvasTexture(canvas);map.colorSpace=T.SRGBColorSpace;
 map.wrapS=source.wrapS;map.wrapT=source.wrapT;map.repeat.copy(source.repeat);map.offset.copy(source.offset);map.flipY=source.flipY;
 map.userData={...source.userData,roomNeutralFabric114:kind};map.anisotropy=Math.min(8,r.capabilities.getMaxAnisotropy());
 function build(){
  const im=source.image;if(!im||!(im.width>0&&im.height>0))return;
  const w=Math.min(im.width,512),h=Math.min(im.height,512);canvas.width=w;canvas.height=h;
  c.drawImage(im,0,0,w,h);const out=c.getImageData(0,0,w,h),a=out.data;
  const integral=new Float32Array((w+1)*(h+1));const luminance=new Float32Array(w*h);
  let mean=0;for(let y=0;y<h;y++){let row=0;for(let x=0;x<w;x++){const i=4*(x+y*w),l=.2126*a[i]+.7152*a[i+1]+.0722*a[i+2];luminance[x+y*w]=l;row+=l;mean+=l;integral[(x+1)+(y+1)*(w+1)]=row+integral[x+1+y*(w+1)];}}mean/=w*h;
  const radius=kind==='pillow'?Math.max(8,Math.round(h*.13)):kind==='knit'?Math.max(4,Math.round(h*.12)):Math.max(8,Math.round(h*.085));
  const rect=(x0,y0,x1,y1)=>integral[x1+y1*(w+1)]-integral[x0+y1*(w+1)]-integral[x1+y0*(w+1)]+integral[x0+y0*(w+1)];
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){
   const k=x+y*w,i=4*k,l=luminance[k],x0=Math.max(0,x-radius),y0=Math.max(0,y-radius),x1=Math.min(w,x+radius+1),y1=Math.min(h,y+radius+1),local=rect(x0,y0,x1,y1)/((x1-x0)*(y1-y0));
   let target,retain;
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
   for(let j=0;j<3;j++)a[i+j]=Math.round(T.MathUtils.clamp(target+tint[j]+retain*(a[i+j]-l),0,255));
  }
  c.putImageData(out,0,0);map.needsUpdate=true;
 }
 // Loader manager resolves before initial GI texture sampling. This is a shared
 // canvas source, so all map clones see the same processed pixels.
 textureReady277.then(build);if(source.image?.complete&&source.image.width)build();
 return map;
}
// Bed below window and sofa on west wall.""")
rep('const linen=mat(0xe4d8c3,.96,0,"bedlinen",2,2), pillowcloth=mat(0xe9e0d1,.96,0,"bedpillow"), leather=mat(0x302725,.48);', 'const linen=mat(0xf1e9db,.96,0,"bedlinen",2,2), pillowcloth=mat(0xf0e8da,.96,0,"bedpillow"), leather=mat(0x382a23,.50);linen.map=neutralFabric114(linen.map,"linen");pillowcloth.map=neutralFabric114(pillowcloth.map,"pillow");')
# Preserve IDs/articulated furniture transforms, sculpt original bed envelope.
rep('armShape105.bezierCurveTo(.075,.150,.095,.295,.087,.445);\narmShape105.bezierCurveTo(.080,.605,.006,.687,-.175,.716);\narmShape105.bezierCurveTo(-.420,.742,-.825,.746,-1.095,.735);',
'''armShape105.bezierCurveTo(.062,.173,.086,.311,.078,.452);
armShape105.bezierCurveTo(.070,.606,-.013,.692,-.182,.716);
armShape105.bezierCurveTo(-.455,.754,-.817,.752,-1.095,.735);''')
rep('const arm=mesh(armG105,leather,0,0,z-.031);arm.name=\'Bed sculpted leather arm\';',
'''const arm=mesh(armG105,leather,0,0,z-.031);arm.name='Bed sculpted leather arm';
 // Curved welt runs outside the sewn padded upper/front edge, not over duvet.
 const welt114=[[-1.077,.706],[-.83,.721],[-.51,.723],[-.28,.701],[-.12,.659],[-.025,.574],[.023,.465],[.031,.317],[.013,.202]];
 const outward114=z<-1.57?-1:1,weltMat114=mat(0x48342b,.60);
 const weltCurve114=new T.CatmullRomCurve3(welt114.map(([x,y])=>new T.Vector3(x,y,z+outward114*.057)));
 const weltMesh114=mesh(new T.TubeGeometry(weltCurve114,44,.0019,5,false),weltMat114,0,0,0);weltMesh114.name='Bed curved sewn arm welt';''')
rep('const height=.195*v-dent-.064*foldTop105+.025*u*v+.010*Math.sin(u*5+v*3)*fullness;', 'const height=.211*v*(1-.055*Math.pow(Math.abs(u),5))-dent-.067*foldTop105+.023*u*v+.010*Math.sin(u*5+v*3)*fullness;')
rep('pv.push(-.90-.085*v+frontFold105+side*Math.max(.003,.004+.086*fullness+fold),.779+height,-1.57+.352*u*(.91+.09*Math.abs(v))+.018*foldTop105);','pv.push(-.906-.095*v+frontFold105+side*Math.max(.003,.004+.094*fullness+fold),.795+height,-1.57+.355*u*(.93+.07*Math.abs(v))+.018*foldTop105);')
# Crop source more generously, actual pillow fabric occupies a wider visible patch.
rep('pm.map.repeat.set(.61,1);pm.map.offset.set(.195,0);', 'pm.map.repeat.set(.79,1);pm.map.offset.set(.105,0);')
# Upper sheet is continuous pale paisley, color matches duvet. Avoid changing its validated physical texel aspect.
rep('const wrinkle=.006*Math.sin(u*19+v*7)+.008*Math.exp(-((u-.71-.08*Math.sin(v*6))**2)/.027);','const wrinkle=.004*Math.sin(u*18+v*7)+.005*Math.exp(-((u-.71-.08*Math.sin(v*6))**2)/.027);')
rep('const rumple=.034*Math.exp(-a*a/.055)+.023*Math.exp(-b*b/.030)+.010*Math.sin(span*26+vside*12)*Math.sin(Math.PI*span);','const rumple=.029*Math.exp(-a*a/.058)+.026*Math.exp(-b*b/.025)+.011*Math.sin(span*22+vside*10)*Math.sin(Math.PI*span)+.008*Math.sin(vside*15-span*19)*Math.pow(Math.sin(Math.PI*span),2);')
rep('const transverse=.018*Math.exp(-((span-.28-.08*Math.sin(vside*4))**2)/.018)+.013*Math.exp(-((span-.68+.10*Math.sin(vside*5))**2)/.016);','const transverse=.023*Math.exp(-((span-.28-.08*Math.sin(vside*4))**2)/.018)+.020*Math.exp(-((span-.68+.10*Math.sin(vside*5))**2)/.016);')
rep('quiltMat.map.repeat.set(3.35,2.4);quiltMat.map.offset.set(1.48,.10);','quiltMat.map.repeat.set(3.18,2.58);quiltMat.map.offset.set(.20,.10);')
# Sofa base actual reference has dark brown woven architectural motifs plus
# mottled lighter ends, not a checkerboard. Produce a neutral woven albedo.
between('function sofaWeave112(patterned){','const sofaBase109=mat',"""function sofaWeave112(patterned){
 const W=patterned?768:256,H=128,canvas=document.createElement('canvas');canvas.width=W;canvas.height=H;
 const ctx=canvas.getContext('2d',{willReadFrequently:true});ctx.fillStyle=patterned?'#a28b72':'#948b7d';ctx.fillRect(0,0,W,H);
 if(patterned){
  // Broken archival/architectural tapestry motifs like the brown sofa front;
  // repeat staggered pilasters, narrow arch and relief lines, never a square grid.
  for(let i=-1;i<10;i++){
   const x=i*86+((i%3)*13),w=38+(i*19%23),y=8+((i*17)%42);
   ctx.fillStyle=i%2?'#5e493b':'#6d5645';ctx.fillRect(x,y,9,H-y);
   ctx.fillRect(x+w,y+8,7,H-y-8);
   ctx.fillStyle='#755b48';ctx.fillRect(x-4,y+11,w+16,5);ctx.fillRect(x-2,H-19,w+10,7);
   ctx.strokeStyle='#4c3b32';ctx.lineWidth=3.0;ctx.beginPath();ctx.moveTo(x+7,H-7);ctx.lineTo(x+7,y+35);ctx.quadraticCurveTo(x+w*.5,y+7,x+w-2,y+35);ctx.lineTo(x+w-2,H-8);ctx.stroke();
   for(let j=0;j<6;j++){ctx.strokeStyle=j%2?'#705745':'#b09a80';ctx.lineWidth=1.5;ctx.beginPath();ctx.moveTo(x-3,y+j*13);ctx.lineTo(x+w+7,y+j*13+2*Math.sin(i+j));ctx.stroke();}
   ctx.strokeStyle='#c1ab8d';ctx.lineWidth=1.8;ctx.strokeRect(x+13,y+36,Math.max(9,w-25),46);
  }
  ctx.fillStyle='rgba(56,43,35,.23)';for(let i=0;i<11;i++){const x=i*69+7;ctx.fillRect(x,0,3,H);}
 }
 const im=ctx.getImageData(0,0,W,H),d=im.data;
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){
  const n=((x*73856093^y*19349663)>>>0)%256/255-.5,thread=7*Math.sin(x*2.7)+5*Math.sin(y*2.5)+9*n+4*Math.sin(x*.31)*Math.sin(y*.27),k=4*(x+y*W);
  for(let c=0;c<3;c++)d[k+c]=T.MathUtils.clamp(d[k+c]+thread,0,255);
 }ctx.putImageData(im,0,0);
 const t=new T.CanvasTexture(canvas);t.colorSpace=T.SRGBColorSpace;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.wrapS=t.wrapT=T.RepeatWrapping;t.needsUpdate=true;return t;
}
""")
# Neutralize the photographed wrinkles on pale seat-cover source; true folds via geometry.
rep('seatCover112.color.setHex(0xe2ddd5);seatCover112.map=sheets.map.clone();','seatCover112.color.setHex(0xece7df);seatCover112.map=neutralFabric114(sheets.map,"linen");')
# Spatial acceleration for exact mesh support in the authoring step. A projected
# triangle bin replaces repeated whole-sofa ray traversals; max depth matches
# the first ray hit along the corresponding axis, including rounded edges.
rep("const seatRay510=new T.Raycaster(),down510=new T.Vector3(0,-1,0);\nfor(const o of seatMeshes510)o.updateMatrixWorld(true);\nfunction seatHeight510(x,z){seatRay510.set(new T.Vector3(x,1.1,z),down510);const hit=seatRay510.intersectObjects(seatMeshes510,false)[0];return hit?hit.point.y:.635;}",
"""const down510=new T.Vector3(0,-1,0);
function projectedSupport114(meshes,planeA,planeB,depth){
 const spacing=.055,bins=new Map(),tmp=new T.Vector3(),coord=(x)=>Math.floor(x/spacing),key=(a,b)=>a+':'+b;
 for(const mesh of meshes){
  mesh.updateMatrixWorld(true);const g=mesh.geometry,p=g.attributes.position,index=g.index,pts=[];
  for(let i=0;i<p.count;i++){tmp.fromBufferAttribute(p,i).applyMatrix4(mesh.matrixWorld);pts.push([tmp.getComponent(planeA),tmp.getComponent(planeB),tmp.getComponent(depth)]);}
  const count=index?index.count:p.count;
  for(let i=0;i<count;i+=3){const p0=pts[index?index.getX(i):i],p1=pts[index?index.getX(i+1):i+1],p2=pts[index?index.getX(i+2):i+2];
   const u=p1[0]-p0[0],v=p1[1]-p0[1],x=p2[0]-p0[0],y=p2[1]-p0[1],det=u*y-v*x;if(Math.abs(det)<1e-10)continue;
   const tr=[p0,u,v,x,y,(p1[2]-p0[2]),(p2[2]-p0[2]),1/det];
   const a0=coord(Math.min(p0[0],p1[0],p2[0])-1e-7),a1=coord(Math.max(p0[0],p1[0],p2[0])+1e-7),b0=coord(Math.min(p0[1],p1[1],p2[1])-1e-7),b1=coord(Math.max(p0[1],p1[1],p2[1])+1e-7);
   for(let a=a0;a<=a1;a++)for(let b=b0;b<=b1;b++){const k=key(a,b);if(!bins.has(k))bins.set(k,[]);bins.get(k).push(tr);}
  }
 }
 return(a,b,fallback=0)=>{
  const candidates=bins.get(key(coord(a),coord(b)))||[];let best=-Infinity;
  for(const [p,u,v,x,y,z1,z2,id] of candidates){const da=a-p[0],db=b-p[1],w=(da*y-db*x)*id,t=(u*db-v*da)*id;if(w>=-1e-7&&t>=-1e-7&&w+t<=1+1e-7)best=Math.max(best,p[2]+w*z1+t*z2);}
  return Number.isFinite(best)?best:fallback;
 };
}
const seatSupport114=projectedSupport114(seatMeshes510,0,2,1);
function seatHeight510(x,z){return seatSupport114(x,z,.635);}""")
rep("function frontSeat521(y,z){frontRay521.set(new T.Vector3(-1.35,y,z),frontDir521);sofaBase109Mesh.updateMatrixWorld(true);const hit=frontRay521.intersectObjects([...seatMeshes510,sofaBase109Mesh],false)[0];return hit?hit.point.x:-1.51;}",
"""const frontSupport114=projectedSupport114([...seatMeshes510,sofaBase109Mesh],1,2,0);
function frontSeat521(y,z){return frontSupport114(y,z,-1.51);}""")
# Remove abrupt top-front break. Seat's known positive-x boundary is -1.54.
# Keep top surface above actual seat, and front hanging surface above actual base.
between('const cover109=cloth250(seatCover112,(u,v)=>{','// A hanging floral back cover',"""const cover109=cloth250(seatCover112,(u,v)=>{
 const z=-.81+2.238*u+.005*Math.sin(v*13+u*24);
 const fold=.004*(.5+.5*Math.sin(u*29-v*13))+.014*Math.pow(Math.sin(u*13+v*8),4)*(.55+.45*Math.sin(v*Math.PI));
 const xStart=-2.185,xEdge=-1.52;
 if(v<=.66){const t=v/.66,x=T.MathUtils.lerp(xStart,xEdge,t);return [x,seatHeight510(x,z)+.018+fold,z];}
 const t=(v-.66)/.34,top=seatHeight510(xEdge,z)+.018+fold;
 const hang=.19+.060*Math.sin(u*11)+.025*Math.sin(u*27)+.013*Math.sin(u*39);
 const y=top-t*hang;
 // A smooth roll around the upholstery front. Clearance includes mesh thickness
 // and the small between-vertex sag rather than allowing cover/base crossings.
 const support=frontSeat521(y,z),x=Math.max(xEdge+.004,support+.022+.006*Math.sin(u*24+v*5)*t)+.026*t*t;
 return [x,y,z];
},64,48);cover109.name='Big sofa continuous loose light seat cover';
// Raycast the actual resulting cloth, so folded layers follow its irregular
// surface instead of the bare cushion. Keep a safe positive physical gap.
cover109.updateMatrixWorld(true);
const coverTop114=projectedSupport114([cover109],0,2,1);
function coverSurface114(x,z){return coverTop114(x,z,seatHeight510(x,z)+.032);}
""")
# Folded floral back cover clearance and soften giant repeated printed motifs.
rep('backCover112.color.setHex(0xe7e2da);backCover112.map=flowers.map.clone();', 'backCover112.color.setHex(0xeee9e1);backCover112.map=flowers.map.clone();')
rep('const folds=.007+.033*Math.pow(.5+.5*Math.sin(u*30+v*5),4)*Math.sin(Math.PI*v)+.018*Math.pow(Math.sin(u*11-v*6),2)*(.3+.7*v);', 'const folds=.016+.028*Math.pow(.5+.5*Math.sin(u*28+v*5),4)*Math.sin(Math.PI*v)+.016*Math.pow(Math.sin(u*11-v*6),2)*(.3+.7*v);')
rep('throwMat110.color.setHex(0xe7e1d7);throwMat110.map=sheets.map.clone();','throwMat110.color.setHex(0xe9e4dc);throwMat110.map=neutralFabric114(sheets.map,"linen");')
rep('return [x,seatHeight510(x,z)+.031+mask*ridge,z];','return [x,coverSurface114(x,z)+.012+mask*ridge,z];')
# The floral turned edge is a material region on the very same closed blanket,
# not a separate mesh that can cut through it. Reorder only triangle indices.
rep("},54,38);throw109.name='Big sofa naturally folded blanket';","},54,38);throw109.name='Big sofa naturally folded blanket';throw109.updateMatrixWorld(true);\nconst throwTop114=projectedSupport114([throw109],0,2,1);\nfunction throwSurface114(x,z){return Math.max(coverSurface114(x,z),throwTop114(x,z,0));}")
between("const underside112=cloth250(floralCover110(1.3,.48),","const folded110=cloth250", """{
 const g=throw109.geometry,uv=g.attributes.uv,originalIndex=g.index.array,plain=[],floralIndex=[];
 for(let i=0;i<originalIndex.length;i+=3){const a=originalIndex[i],b=originalIndex[i+1],c=originalIndex[i+2];
  const u=(uv.getX(a)+uv.getX(b)+uv.getX(c))/3,v=(uv.getY(a)+uv.getY(b)+uv.getY(c))/3;
  const edge=(u>.70+.045*Math.sin(v*9)&&v>.36+.06*Math.sin(u*11))||(v>.83+.045*Math.sin(u*10)&&u>.28);
  (edge?floralIndex:plain).push(a,b,c);
 }
 g.clearGroups();g.setIndex([...plain,...floralIndex]);g.addGroup(0,plain.length,0);g.addGroup(plain.length,floralIndex.length,1);
 const edgeMat114=floralCover110(1.3,.48);edgeMat114.roughness=.97;edgeMat114.metalness=0;edgeMat114.side=T.DoubleSide;edgeMat114.userData.roomFabricFix535=true;
 throw109.material=[throw109.material,edgeMat114];throw109.userData.roomIntegratedFloralEdge114=true;
}
""")
rep('return [x,seatHeight510(x,z)+.021+mask*h,z];','return [x,throwSurface114(x,z)+.016+mask*h,z];')
# Dresser: figure is bronze rather than toy yellow, retain photo silhouette and shape.
rep('const bronze=mat(0xb78a47,.32,.55), jade=mat(0x168c72,.34,.25), pink=mat(0x9c2751,.35,.3), capMat=mat(0xffffff,.96,0,\'newcap\');','const bronze=mat(0x9a6548,.39,.50), jade=mat(0x12876d,.36,.25), pink=mat(0x9c2751,.35,.3), capMat=mat(0xffffff,.96,0,\'newcap\');')
# Replace the rigid spherical toy figure by contoured forms and a true draped green panel.
between('ball(0,.018,0,.085,.023,.064,bronze,fig);','const knit112=document.createElement(\'canvas\');',"""const baseFig114=ball(0,.012,0,.082,.013,.064,bronze,fig);baseFig114.name='Dresser bronze sculptural pedestal';
const leftFoot114=ball(-.033,.027,.030,.028,.019,.033,bronze,fig),rightFoot114=ball(.032,.025,.033,.028,.017,.031,bronze,fig);
for(const x of [-.033,.032])for(let i=0;i<4;i++){const t=ball(x+(i-1.6)*.0085,.022,.052+.003*Math.sin(i),.0062,.009,.009,bronze,fig);t.name='Dresser sculptural toe';}
const legL114=ball(-.031,.085,.006,.025,.067,.027,bronze,fig);legL114.rotation.x=-.19;legL114.rotation.z=.13;
const legR114=ball(.031,.085,-.006,.025,.067,.027,bronze,fig);legR114.rotation.x=.18;legR114.rotation.z=-.11;
const kneeL114=ball(-.032,.137,.020,.030,.032,.030,bronze,fig),kneeR114=ball(.028,.142,.006,.031,.033,.031,bronze,fig);
const hip114=ball(0,.168,-.004,.052,.045,.045,bronze,fig),torso114=ball(.007,.216,-.008,.055,.083,.045,bronze,fig);torso114.rotation.z=.14;
const head114=ball(-.010,.283,.003,.045,.055,.043,bronze,fig);head114.name='Dresser sculptural head under beanie';
for(const side of [-1,1]){const arm=ball(side*.043,.225,.025,.020,.055,.021,bronze,fig);arm.rotation.z=side*.51;ball(side*.030,.185,.035,.017,.044,.017,bronze,fig).rotation.z=-side*.22;}
const sashGeo114=new T.PlaneGeometry(1,1,16,24),sashP114=sashGeo114.attributes.position;
for(let i=0;i<sashP114.count;i++){
 const u=sashP114.getX(i)+.5,v=sashP114.getY(i)+.5,center=.005+.051*v+.012*Math.sin(v*Math.PI),width=.056+.024*Math.sin((1-v)*Math.PI*.65);
 const y=.017+.260*v+.007*Math.sin(u*17)*(1-v),x=center+(u-.5)*width;
 const z=.037+.014*Math.sin(Math.PI*v)+.009*Math.sin(u*19+v*5)*Math.sin(Math.PI*u)+.009*Math.cos(Math.PI*(u-.5));
 sashP114.setXYZ(i,x,y,z);
}sashGeo114.computeVertexNormals();jade.side=T.DoubleSide;
const sash114=mesh(thicken29(sashGeo114,.0022),jade,0,0,0,fig);sash114.name='Dresser sculptural draped green cloth';
""")
# Real light gray knit from pre-existing approved texture; neutralize only baked darker fold.
rep('const capGrey110=mat(0xe5e0d8,.98);capGrey110.map=knitTex112;capGrey110.bumpMap=knitTex112;capGrey110.bumpScale=.0013;', 'const capGrey110=mat(0xe1dfd9,.98,0,\'newcap\');capGrey110.map=neutralFabric114(capGrey110.map,"knit");capGrey110.map.wrapS=capGrey110.map.wrapT=T.RepeatWrapping;capGrey110.map.repeat.set(5.3,1.7);capGrey110.bumpMap=knitTex112;capGrey110.bumpScale=.0008;')
# Ensure hanging laundry cloth follows and clears the actual superellipse of the tote.
rep('const y=1.647-v*(kind===\'green\'?.19+.068*Math.sin(Math.PI*u):.13+.055*Math.sin(Math.PI*u))+.018*Math.sin(u*11)*v,rx=.168+.018*Math.sin(u*20+v*5)*Math.sin(Math.PI*v),rz=.142+.012*Math.sin(u*17+v*6);\n  p.setXYZ(i,-.325+rx*Math.sin(a),y,-.015+rz*Math.cos(a));',
'''const y=1.647-v*(kind==='green'?.19+.068*Math.sin(Math.PI*u):.13+.055*Math.sin(Math.PI*u))+.014*Math.sin(u*11)*v;
  const t=T.MathUtils.clamp((y-1.104)/.48,0,1),radial=.014+.013*(.5+.5*Math.sin(u*20+v*5))*Math.sin(Math.PI*v);
  const sx=Math.sin(a),cz=Math.cos(a),rx=.145+.018*t+radial,rz=.119+.014*t+radial;
  p.setXYZ(i,-.325+rx*Math.sign(sx)*Math.pow(Math.abs(sx),.70),y,-.015+rz*Math.sign(cz)*Math.pow(Math.abs(cz),.70));''')
# Keep original pose and tops separate: tape and tube must not touch clock body.
rep('white,.125,.884,-.074,dresser);tape.rotation.x=Math.PI/2;', 'white,.128,.886,-.082,dresser);tape.rotation.x=Math.PI/2;')
# Flattened closed squeeze tube, separate cap and ring, with body seam not clock collision.
rep('const tube105=mesh(new T.CylinderGeometry(.020,.025,.12,20),tubeColors105,.260,.899,.091,dresser);tube105.rotation.z=Math.PI/2;tube105.name=\'Dresser horizontal cream tube\';\nconst cap105=mesh(new T.CylinderGeometry(.020,.020,.023,20),tubeCap105,.189,.899,.091,dresser);cap105.rotation.z=Math.PI/2;\nconst band105=mesh(new T.CylinderGeometry(.021,.021,.005,20),tubeBand105,.204,.899,.091,dresser);band105.rotation.z=Math.PI/2;',
'''const creamG114=new T.BufferGeometry(),creamP114=[],creamUV114=[],creamI114=[],C114=32,L114=24;
for(let i=0;i<=L114;i++){
 const t=i/L114,x=-.056+.112*t,r=.013+.011*Math.sin(Math.PI*t*.83),f=T.MathUtils.smoothstep(t,.69,1);
 for(let j=0;j<=C114;j++){const a=j/C114*Math.PI*2;creamP114.push(x,(r*(1-.90*f))*Math.sin(a),r*(1+.07*f)*Math.cos(a));creamUV114.push(t,j/C114);}
}
for(let i=0;i<L114;i++)for(let j=0;j<C114;j++){const a=i*(C114+1)+j,b=(i+1)*(C114+1)+j;creamI114.push(a,b,a+1,b,b+1,a+1);}
creamI114.push();for(let j=1;j<C114-1;j++){creamI114.push(0,j,j+1);const a=L114*(C114+1);creamI114.push(a,a+j+1,a+j);}
creamG114.setAttribute('position',new T.Float32BufferAttribute(creamP114,3));creamG114.setAttribute('uv',new T.Float32BufferAttribute(creamUV114,2));creamG114.setIndex(creamI114);creamG114.computeVertexNormals();
const creamLabel114=document.createElement('canvas');creamLabel114.width=256;creamLabel114.height=128;
const creamC114=creamLabel114.getContext('2d');creamC114.fillStyle='#f0eee3';creamC114.fillRect(0,0,256,128);creamC114.fillStyle='#d5d9d4';creamC114.fillRect(18,19,32,28);creamC114.fillStyle='#666a66';creamC114.fillRect(69,26,94,5);for(let i=0;i<6;i++)creamC114.fillRect(71,39+i*7,83-(i%3)*14,2);creamC114.fillStyle='#536482';creamC114.fillRect(44,0,5,128);const creamMap114=new T.CanvasTexture(creamLabel114);creamMap114.colorSpace=T.SRGBColorSpace;tubeColors105.map=creamMap114;tubeColors105.side=T.DoubleSide;
const tube105=mesh(creamG114,tubeColors105,.247,.898,.119,dresser);tube105.name='Dresser horizontal cream tube';
const cap105=mesh(new T.CylinderGeometry(.015,.015,.023,32),tubeCap105,.179,.893,.119,dresser);cap105.rotation.z=Math.PI/2;cap105.name='Dresser cream cap';
const band105=mesh(new T.CylinderGeometry(.016,.016,.005,32),tubeBand105,.190,.893,.119,dresser);band105.rotation.z=Math.PI/2;band105.name='Dresser cream band';''')
rep('const charger105=rounded(.285,.886,.19,.144,.018,.065,black,dresser,.006);','const charger105=rounded(.329,.886,.188,.144,.018,.065,black,dresser,.006);')
rep("const cord105=new T.CatmullRomCurve3([[.354,.892,.19],[.401,.881,.185],[.419,.88,.154],[.38,.88,.137],[.275,.88,.139],[.197,.88,.157],[.187,.88,.205],[.243,.881,.231],[.335,.881,.229],[.36,.891,.21]].map(p=>new T.Vector3(...p)));","const cord105=new T.CatmullRomCurve3([[.402,.887,.188],[.420,.883,.188],[.442,.881,.192],[.431,.880,.225],[.391,.880,.232],[.306,.880,.231],[.223,.880,.231],[.178,.880,.215],[.166,.880,.182],[.196,.880,.158],[.227,.880,.163],[.247,.880,.183]].map(p=>new T.Vector3(...p)));")
# Preserve exact original approved embedded image stream, regardless of earlier lighting edits.
pattern=r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+'
assert re.findall(pattern,s)==re.findall(pattern,original)
assert re.findall(r'version:"9\.1-dev",stage:\d+',s)==re.findall(r'version:"9\.1-dev",stage:\d+',original)
dst.write_text(s)
print('furniture candidate',str(dst),len(dst.read_bytes()),hashlib.sha256(dst.read_bytes()).hexdigest())
