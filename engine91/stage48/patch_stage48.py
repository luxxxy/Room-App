"""TEST9 window reference geometry & material patch. No private image bytes.
Source guarded; all aperture/light model and GI cache identities unchanged.
Use --rebase only when integrating onto another explicitly validated local stage.
"""
from pathlib import Path
import sys,hashlib,re
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes()
expected='1bcfa4667ab6ba8df27fe57d2b9bfdabc9bff4c70f78f8be74e99ea23b1623b3'
if '--rebase' not in sys.argv[3:]: assert hashlib.sha256(raw).hexdigest()==expected
s=raw.decode();original=s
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
# Smooth off-white plaster reveals: continuous solids flush with the plaster
# interior wall, exact original frame position and glass openings unchanged.
rep('const pvc261=mat(0xf1f0eb,.42),seal261=mat(0x55595a,.85),grille261=mat(0xd5d4cb,.48,.15);','const pvc261=mat(0xecebe5,.43),seal261=mat(0x51534f,.78),grille261=mat(0xd8d6ca,.57,.07);')
between('const reveal262=mat(0xe4e0d8,.92), gasket262=mat(0x444746,.85);','const sashParts342=[];',"""const reveal262=mat(0xe4e1d9,.95), gasket262=mat(0x393d3b,.88);
const plaster45=mat(0xe5e2dc,.94),windowReveal123=[];
for(const q of [-1,1]){
 const o=box(q*1.356,1.655,-2.962,.106,1.64,.325,reveal262);o.name='Window smooth side plaster reveal';windowReveal123.push(o);
 // Outer wall backing: same physical aperture and insulating solid.
 box(q*1.94,1.65,-3.04,1.04,1.62,.28,wall);
}
const headReveal123=box(0,2.4475,-2.962,2.712,.095,.325,plaster45);headReveal123.name='Window smooth upper plaster reveal';windowReveal123.push(headReveal123);
const lowReveal123=box(0,.855,-2.962,2.712,.10,.325,reveal262);lowReveal123.name='Window solid lower plaster reveal';windowReveal123.push(lowReveal123);
box(0,2.575,-3.04,5,.25,.28,wall);
box(0,.40,-3.04,5,.80,.28,wall);
""")
# Label all profiled frames, seals and glass, retaining actual caster geometry and
# exact glass/aperture dimensions. Thin gasket bands and smooth PVC profiles.
rep('windowRing421(0,1.65,1.368,.82,[[0,-3.105],[0,-2.998],[.004,-2.993],[.074,-2.993],[.083,-3.008],[.083,-3.105]],pvc261);','windowRing421(0,1.65,1.368,.82,[[0,-3.105],[0,-2.998],[.004,-2.993],[.074,-2.993],[.083,-3.008],[.083,-3.105]],pvc261).name="Window continuous structural PVC frame";')
rep('for(const x of [-.44,.44])rounded(x,1.65,-3.04,.095,1.54,.105,pvc261,scene,.006);','for(const x of [-.44,.44])rounded(x,1.65,-3.04,.095,1.54,.105,pvc261,scene,.005).name="Window PVC mullion";')
rep('windowRing421(x,1.65,.404,.736,[[0,-3.075],[0,-2.962],[.004,-2.953],[.032,-2.953],[.043,-2.964],[.057,-2.964],[.062,-2.978],[.062,-3.075]],pvc261);','windowRing421(x,1.65,.404,.736,[[0,-3.075],[0,-2.962],[.004,-2.953],[.040,-2.953],[.045,-2.957],[.057,-2.964],[.062,-2.978],[.062,-3.075]],pvc261).name="Window continuous mitred sash PVC profile";')
rep('windowRing421(x,1.65,.347,.679,[[0,-2.979],[.005,-2.974],[.011,-2.979],[.011,-2.993],[0,-2.993]],gasket262);','windowRing421(x,1.65,.347,.679,[[0,-2.979],[.003,-2.974],[.007,-2.979],[.007,-2.993],[0,-2.993]],gasket262).name="Window thin interior rubber glazing seal";')
rep('windowRing421(x,1.65,.347,.679,[[0,-3.077],[.009,-3.077],[.009,-3.092],[0,-3.092]],gasket262);','windowRing421(x,1.65,.347,.679,[[0,-3.077],[.006,-3.077],[.006,-3.092],[0,-3.092]],gasket262).name="Window thin exterior rubber glazing seal";')
rep('box(x,1.65,-3.003,.682,1.346,.005,windowPane265);\n box(x,1.65,-3.095,.682,1.346,.005,windowPane265);','box(x,1.65,-3.003,.682,1.346,.005,windowPane265).name="Window interior clear pane";\n box(x,1.65,-3.095,.682,1.346,.005,windowPane265).name="Window exterior clear pane";')
rep('windowRing421(x,1.65,.344,.676,[[0,-3.087],[.006,-3.087],[.006,-3.011],[0,-3.011]],seal261);','windowRing421(x,1.65,.344,.676,[[0,-3.087],[.006,-3.087],[.006,-3.011],[0,-3.011]],seal261).name="Window double-glazing spacer edge";')
# Insect mesh is barely visible in reference; retain fine screen geometry and frame.
rep('alphaMap:netTex816,transparent:true,opacity:.48','alphaMap:netTex816,transparent:true,opacity:.17')
rep('windowRing421(x,1.65,.359,.691,[[0,-2.951],[.004,-2.946],[.013,-2.946],[.018,-2.956],[.018,-2.969],[0,-2.969]],bead815);','windowRing421(x,1.65,.359,.691,[[0,-2.951],[.004,-2.946],[.013,-2.946],[.018,-2.956],[.018,-2.969],[0,-2.969]],bead815).name="Window recessed glazing bead";')
# Real sill: one solid white board with molded edge. Keep existing envelope,
# remove overlapping sharp strips from visible face, no change to wall aperture.
rep('rounded(0,.84,-2.67,2.8,.08,.57,pvc261,scene,.015);','const sill123=rounded(0,.84,-2.67,2.8,.08,.57,pvc261,scene,.012);sill123.name="Window broad white sill";')
rep('rounded(0,.825,-2.389,2.80,.046,.026,pvc261,scene,.009);','rounded(0,.825,-2.389,2.80,.046,.026,pvc261,scene,.009).name="Window rounded sill front nose";')
rep('rounded(0,.791,-2.43,2.70,.022,.07,pvc261,scene,.004);','rounded(0,.791,-2.43,2.70,.022,.07,pvc261,scene,.004).name="Window sill underside return";')
# Fine translucent textile: one alpha texture only (same budget as parent),
# organic joined irregular marble veins, soft non-opaque woven base. No
# color map or extra shader sampler. Texture tiles are periodic.
between('const alpha816=document.createElement(\'canvas\');','const weave411=document.createElement(\'canvas\');',"""const alpha816=document.createElement('canvas');alpha816.width=alpha816.height=512;
const ac816=alpha816.getContext('2d',{willReadFrequently:true}),clothIm123=ac816.createImageData(512,512),alphaPixels123=clothIm123.data;
function hash123(a,b){let v=Math.imul(a+839,73856093)^Math.imul(b+379,19349663);v=Math.imul(v^(v>>>13),1274126177);return ((v^(v>>>16))>>>0)/4294967295;}
const cellCount123=7,wrapCell123=v=>(v%cellCount123+cellCount123)%cellCount123;
let alphaTotal123=0,alphaLow123=0,alphaHigh123=0;
for(let y=0;y<512;y++)for(let x=0;x<512;x++){
 const U=x/512,V=y/512;
 const a=U*cellCount123+.215*Math.sin(V*2*Math.PI*3+.4*Math.sin(U*2*Math.PI*2))+.075*Math.sin((U+V)*Math.PI*10);
 const b=V*cellCount123+.20*Math.sin(U*2*Math.PI*4)+.065*Math.cos((2*U-V)*Math.PI*10),i=Math.floor(a),j=Math.floor(b);
 let d1=Infinity,d2=Infinity,width=.02;
 for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){
  const cx=i+dx,cy=j+dy,hx=wrapCell123(cx),hy=wrapCell123(cy),sx=cx+.16+.68*hash123(hx,hy),sy=cy+.16+.68*hash123(hx+17,hy+31),d=(a-sx)*(a-sx)+(b-sy)*(b-sy);
  if(d<d1){d2=d1;d1=d;width=.011+.020*hash123(hx+3,hy+9);}else if(d<d2)d2=d;
 }
 const edge=Math.abs(Math.sqrt(d2)-Math.sqrt(d1));
 const fine=1-T.MathUtils.smoothstep(edge,width*.55,width*1.8);
 const thicker=fine*(.55+.45*Math.sin(U*2*Math.PI*5+Math.sin(V*2*Math.PI*7))**2);
 const weave=.65*(x%4===0)+.52*(y%4===0),grain=hash123(x,y);
 const value=Math.round(T.MathUtils.clamp(60+weave*27+grain*13+thicker*109,0,222)),k=4*(x+y*512);
 alphaPixels123[k]=alphaPixels123[k+1]=alphaPixels123[k+2]=value;alphaPixels123[k+3]=255;alphaTotal123+=value;alphaLow123+=value<110?1:0;alphaHigh123+=value>125?1:0;
}
ac816.putImageData(clothIm123,0,0);
// Irregular branching hairlines bridge the organic marble cells, as in the
// reference fabric; sparse, thin, and never an opaque rectangular overlay.
ac816.lineCap='round';ac816.lineJoin='round';
function fineBranch123(x,y,a,l,depth){
 const dx=Math.cos(a)*l,dy=Math.sin(a)*l,bend=(rand261()-.5)*l*.30;ac816.strokeStyle=depth>1?'#989898':'#777777';ac816.lineWidth=depth>1?1.05:.55;
 for(const ox of [-512,0,512])for(const oy of [-512,0,512]){ac816.beginPath();ac816.moveTo(x+ox,y+oy);ac816.quadraticCurveTo(x+dx*.5-dy*bend/l+ox,y+dy*.5+dx*bend/l+oy,x+dx+ox,y+dy+oy);ac816.stroke();}
 if(depth>0){fineBranch123(x+dx,y+dy,a+(rand261()-.5)*1.3,l*.62,depth-1);fineBranch123(x+dx*.66,y+dy*.66,a+(rand261()<.5?-1:1)*(.82+rand261()*.52),l*.54,depth-1);}
}
for(let j=0;j<20;j++)fineBranch123(rand261()*512,rand261()*512,rand261()*Math.PI*2,22+rand261()*34,2);
const laceAlpha816=new T.CanvasTexture(alpha816);laceAlpha816.wrapS=laceAlpha816.wrapT=T.RepeatWrapping;laceAlpha816.repeat.set(2.35,2.0);laceAlpha816.anisotropy=Math.min(4,r.capabilities.getMaxAnisotropy());
curtain.alphaMap=laceAlpha816;curtain.map=null;curtain.color.setHex(0xf1eee8);curtain.opacity=.82;
let cg=new T.PlaneGeometry(2.84,2.57,180,64);let pos=cg.attributes.position;
for(let i=0;i<pos.count;i++){
 const x=pos.getX(i),y=pos.getY(i),t=(1.285-y)/2.57,phase=x*29+.44*Math.sin(x*5)+t*.72*Math.sin(x*8);
 const broad=.033*Math.sin(phase)+.008*Math.sin(2*phase+.7)+.003*Math.sin(3*phase),ripple=.0035*Math.sin(x*42+t*5)*Math.sin(Math.PI*t)+.0023*Math.sin(x*69-t*11);
 let fold=(broad+ripple)*(.80+.20*Math.sin(t*Math.PI/2));
 pos.setZ(i,T.MathUtils.clamp(fold,-.042,.042));
 // A long but safe translucent hem: the plane is moved in front of the
 // sill, behind the bed, with an explicit conservative flutter envelope.
 const hem=.028+.009*Math.sin(x*15)+.006*Math.sin(x*29);
 pos.setY(i,y+hem*Math.pow(t,2.5)+.004*Math.sin(x*9)*Math.sin(Math.PI*t));
}
window.roomTulleTexture123={meanAlpha:alphaTotal123/(255*512*512),baseFraction:alphaLow123/(512*512),veinFraction:alphaHigh123/(512*512)};
""")
rep('cg.computeVertexNormals();let cloth=mesh(cg,curtain,0,1.35,-2.49);','cg.computeVertexNormals();let cloth=mesh(cg,curtain,0,1.35,-2.302);cloth.name="Window full-length marble-veined sheer tulle";')
rep('cloth.castShadow=false;cloth.renderOrder=20;box(0,2.61,-2.48,3.55,.12,.17,wood);','cloth.castShadow=false;cloth.renderOrder=20;box(0,2.61,-2.48,3.55,.12,.17,wood);const curtainRail123=rounded(0,2.628,-2.302,2.98,.024,.027,pvc261,scene,.005);curtainRail123.name="Window narrow concealed tulle rail";')
# Smaller flutter envelope keeps complete fabric clear of bed and projecting sill.
rep('state.next[k]=Math.max(-.035,Math.min(.045,z+state.v[k]/60));','state.next[k]=Math.max(-.022,Math.min(.023,z+state.v[k]/60));')
# Actual cream handle shapes, not steel blocks. Curved rounded rectangular
# cross section (same physical three handles seen in the reference).
between('// 2.61 window details','// 8.1.1 package 5:',"""// Reference ivory curved window grips, sculpted sweep with closed ends.
const handleIvory123=mat(0xddd9cb,.47),handleBase123=mat(0xd4cfc0,.56);
let windowHandle123=null;
function gripGeometry123(x){
 const curve=new T.CatmullRomCurve3([[x,1.54,-2.951],[x,1.54,-2.917],[x,1.526,-2.890],[x,1.500,-2.876],[x,1.445,-2.878],[x,1.401,-2.883],[x,1.382,-2.869]].map(v=>new T.Vector3(...v)));
 const rows=28,n=12,P=[],I=[];const axis=new T.Vector3(1,0,0);
 for(let j=0;j<=rows;j++){
  const t=j/rows,p=curve.getPoint(t),d=curve.getTangent(t).normalize(),u=new T.Vector3().crossVectors(d,axis).normalize();
  const end=T.MathUtils.smoothstep(t,.92,1),start=T.MathUtils.smoothstep(t,0,.10),rx=.0105*(.84+.16*start)*(1-.18*end),ry=.012*(.86+.14*start)*(1-.24*end);
  for(let i=0;i<n;i++){const a=i/n*Math.PI*2,c=Math.cos(a),q=Math.sin(a);const point=p.clone().addScaledVector(axis,rx*Math.sign(c)*Math.pow(Math.abs(c),.56)).addScaledVector(u,ry*Math.sign(q)*Math.pow(Math.abs(q),.58));P.push(...point.toArray());}
 }
 for(let j=0;j<rows;j++)for(let i=0;i<n;i++){const a=j*n+i,b=j*n+(i+1)%n,c=(j+1)*n+i,d=(j+1)*n+(i+1)%n;I.push(a,b,c,b,d,c);}
 for(let i=1;i<n-1;i++){I.push(0,i+1,i);const a=rows*n;I.push(a,a+i,a+i+1);}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();
 // Orient grip side against the local cross-section, not a hollow pipe.
 const sample=curve.getPoint(.5),first=new T.Vector3().fromBufferAttribute(g.attributes.position,Math.floor(rows/2)*n),normal=new T.Vector3().fromBufferAttribute(g.attributes.normal,Math.floor(rows/2)*n);
 if(normal.dot(first.sub(sample))<0){const ix=g.index.array;for(let i=0;i<ix.length;i+=3){const q=ix[i+1];ix[i+1]=ix[i+2];ix[i+2]=q;}g.computeVertexNormals();}
 return g;
}
for(const x of [-.49,-.39,.49]){
 const start=scene.children.length;
 const base=rounded(x,1.505,-2.949,.044,.104,.018,handleBase123,scene,.007);base.name='Window ivory handle mounting plate';
 const grip=mesh(gripGeometry123(x),handleIvory123,0,0,0,scene);grip.name='Window curved ivory handle';
 if(x===-.39){windowHandle123=grip;sashParts342.push(...scene.children.slice(start));}
}
""")
# Preserve public handle hook used by later materials and interactive sash children;
# remove obsolete duplicate steel block.
rep('const handle342=rounded(.75,0,.07,.025,.11,.035,steel,sash342,.006);','const handle342=windowHandle123;if(!handle342||handle342.parent!==sash342)throw new Error("Missing articulated window handle");')
rep('m551.roughness=.48;\n m551.envMapIntensity=.32;\n roomMaterials278.set(m551,.32);\n handle342.material=m551;', 'm551.color.setHex(0xddd9cb);m551.metalness=0;\n m551.roughness=.49;\n m551.envMapIntensity=.14;\n roomMaterials278.set(m551,.14);\n handle342.material=m551;')
# Wet mottled gray marble without baked shadow, same single texture map.
# Layer stack and two instanced batches remain, moved behind the clear sill nose.
between('const tile261=mat(0x92979a,.72),edge261=mat(0x514b45,.85);','// Folded fabric edge on dresser runner.',"""const tile261=mat(0xffffff,.80),edge261=mat(0x514946,.89),windowTileBatches123=[];
{
 const c=document.createElement('canvas');c.width=c.height=256;const ctx=c.getContext('2d',{willReadFrequently:true}),im=ctx.createImageData(256,256);
 function noise123(x,y){const X=Math.floor(x),Y=Math.floor(y),u=x-X,v=y-Y,a=u*u*(3-2*u),b=v*v*(3-2*v);return T.MathUtils.lerp(T.MathUtils.lerp(hash123(X,Y),hash123(X+1,Y),a),T.MathUtils.lerp(hash123(X,Y+1),hash123(X+1,Y+1),a),b);}
 for(let y=0;y<256;y++)for(let x=0;x<256;x++){
  const u=x/256,v=y/256,warp=noise123(u*3.1,v*3.1)-.5,f=noise123(u*5.2+warp*1.9,v*8.5+warp*1.3);
  const mid=noise123(u*13.4+warp*4,v*15.3+warp*2.7),high=noise123(u*39,v*44),line=Math.pow(1-Math.abs(2*noise123(u*2.9+f*2.1,v*11.7)-1),14);
  const gray=154+f*36+mid*15+high*8+line*6+(hash123(x,y)-.5)*3,k=(y*256+x)*4;
  im.data[k]=gray;im.data[k+1]=gray-1;im.data[k+2]=gray+1;im.data[k+3]=255;
 }
 ctx.putImageData(im,0,0);const tex=new T.CanvasTexture(c);tex.colorSpace=T.SRGBColorSpace;tile261.map=tex;
 const tileGeometry49=hard385(.425,.006,.29,.0015),tileDummy49=new T.Object3D();
 for(const top49 of [false,true]){
  const batch49=new T.InstancedMesh(tileGeometry49,top49?tile261:edge261,top49?4:12);let k49=0;
  for(let i=0;i<4;i++)for(let j=0;j<4;j++){if((j===3)!==top49)continue;tileDummy49.position.set(-.83+i*.43,.883+j*.0065,-2.806);tileDummy49.rotation.y=i%2?Math.PI:0;tileDummy49.updateMatrix();batch49.setMatrixAt(k49++,tileDummy49.matrix);}
  batch49.castShadow=true;batch49.receiveShadow=true;batch49.instanceMatrix.needsUpdate=true;batch49.computeBoundingSphere();batch49.computeBoundingBox();scene.add(batch49);batch49.name=top49?'Window gray marble sill tile tops':'Window dark layered sill tile edges';windowTileBatches123.push(batch49);
 }
 window.roomBatch49={sillLayers:16,batches:2,nominalDrawCallsSaved:14};
}
// Actual hollow faceted cut-crystal forms: the outer/inner wall normals are
// physically oriented, the rim has no artificial lid, and the base is merged.
const vase261=new T.MeshPhysicalMaterial({color:0xf5f2eb,transparent:true,opacity:.42,roughness:.075,metalness:0,depthWrite:false,side:T.FrontSide,ior:1.55,clearcoat:.50,clearcoatRoughness:.06,envMapIntensity:1.28,forceSinglePass:true,flatShading:true,vertexColors:true});
vase261.userData.windowCrystal123=true;const windowVases123=[];
function crystalGeometry123(h,rr,flared){
 const n=72,rows=48,P=[],I=[],C=[],stride=n,offset=(rows+1)*stride;
 const radius=t=>flared?(.035+.033*T.MathUtils.smoothstep(t,.46,1)+.003*Math.exp(-t*18)-.0035*Math.exp(-((t-.35)**2)/.027)):(rr*(.92+.08*t)-.003*Math.exp(-t*22));
 const wave=q=>1-Math.abs((q-Math.floor(q))*2-1);
 for(let layer=0;layer<2;layer++)for(let j=0;j<=rows;j++){
  const t=j/rows;
  for(let i=0;i<n;i++){
   const a=i/n*Math.PI*2;
   const lowerDiamond=wave(i/9+t*5.3)*wave(i/9-t*5.3),stars=Math.pow(Math.abs(Math.cos(i/n*Math.PI*12+t*7.5)),1.6)*Math.pow(Math.abs(Math.sin(t*Math.PI*3.1)),.6);
   const fan=Math.pow(wave(i/3.6+Math.sin(t*5)*.8),1.5);
   const bevel=T.MathUtils.smoothstep(t,.025,.10)*(1-T.MathUtils.smoothstep(t,.95,1));
   const cut=flared?(.0028*lowerDiamond*(1-T.MathUtils.smoothstep(t,.48,.69))+.0042*fan*T.MathUtils.smoothstep(t,.38,.76)):(.0030*lowerDiamond*(1-.45*T.MathUtils.smoothstep(t,.48,.72))+.0031*stars*T.MathUtils.smoothstep(t,.38,.66));
   const lip=flared?(.0017*Math.cos(a*24)*Math.pow(t,10)):0;
   let r0=radius(t)-(layer?.0048:Math.min(.0043,cut*1.35)*bevel);
   // Inner glass wall stays slightly thicker at the foot and polished at lip.
   const y=(layer?.012:0)+t*(h-(layer?.012:0))+lip;
   P.push(r0*Math.cos(a),y,r0*Math.sin(a));
   const rim=Math.max(1-T.MathUtils.smoothstep(t,.018,.12),T.MathUtils.smoothstep(t,.91,.995)),facet=Math.min(1,cut/.0035),alpha=layer?.44:.64+.23*facet+.36*rim; C.push(1,1,1,Math.min(1,alpha));
  }
 }
 for(let layer=0;layer<2;layer++)for(let j=0;j<rows;j++)for(let i=0;i<n;i++){
  const a=layer*offset+j*stride+i,b=layer*offset+j*stride+(i+1)%n,c=a+stride,d=b+stride;
  if(layer)I.push(a,b,c,b,d,c);else I.push(a,c,b,b,c,d);
 }
 // Continuous open top annular rim, serrated on shorter vase.
 for(let i=0;i<n;i++){const a=rows*stride+i,b=rows*stride+(i+1)%n,c=a+offset,d=b+offset;I.push(a,c,b,b,c,d);}
 // Bottom outer cap and separate inner cavity floor. No overlapping wall mesh.
 const bottom=P.length/3;P.push(0,0,0);const innerBottom=P.length/3;P.push(0,.012,0);C.push(1,1,1,1,1,1,1,.62);
 for(let i=0;i<n;i++){const j=(i+1)%n;I.push(bottom,i,j);I.push(innerBottom,j+offset,i+offset);}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('color',new T.Float32BufferAttribute(C,4));g.setIndex(I);g.computeVertexNormals();
 // The surface follows geometric cuts; leave outer highlights sharp but
 // preserve smooth inner wall and non-degenerate cavity lip.
 g.computeBoundingBox();g.computeBoundingSphere();return g;
}
// Both vases rest beside each other toward the right part of the original
// tile strip, outside the center sash swept envelope. The short vase may
// overhang the board at lip; its full base remains supported.
for(const [x,h,r,flared] of [[.487,.30,.055,false],[.635,.218,.068,true]]){
 const g=crystalGeometry123(h,r,flared),o=mesh(g,vase261,x,.9057,-2.806);
 o.castShadow=false;o.receiveShadow=true;o.renderOrder=7;o.name=flared?'Window short flared cut-crystal vase':'Window tall cylindrical cut-crystal vase';windowVases123.push(o);
}
// Dark solid rectangular item under crinkled blue plastic: separate opaque
// core casts geometric shadows; thin translucent wrap gets real highlights
// without the render-to-texture transmission sampler or fake emissive light.
const bagCore123=rounded(-1.087,1.063,-2.794,.355,.276,.112,mat(0x151f26,.65),scene,.009);bagCore123.name='Window dark rectangular wrapped item';
const bag261=new T.MeshStandardMaterial({color:0x5da7d2,transparent:true,opacity:.45,roughness:.22,vertexColors:true,metalness:0,depthWrite:false,side:T.FrontSide,forceSinglePass:true,envMapIntensity:.54});
bag261.userData.windowFilm123=true;
const bagBottom123=new T.MeshStandardMaterial({color:0x246e99,transparent:true,opacity:.82,roughness:.28,vertexColors:true,metalness:0,depthWrite:false,side:T.FrontSide,forceSinglePass:true,envMapIntensity:.44});
bagBottom123.userData.windowFilm123=true;
const bagMeshes123=[];
{
 const N=84,R=38,P=[],I=[],folded=[],C=[];
 const rowY=t=>.882+.332*t;
 for(let j=0;j<=R;j++){const t=j/R,y=rowY(t),active=T.MathUtils.smoothstep(y,.90,.925)*(1-T.MathUtils.smoothstep(y,1.201,1.218));
  const shoulder=T.MathUtils.smoothstep(y,.900,.925),foot=1-T.MathUtils.smoothstep(y,.886,.922);
  const wx=.103+.101*shoulder,wz=.056+.026*shoulder;
  for(let i=0;i<N;i++){const a=i/N*Math.PI*2,c=Math.cos(a),q=Math.sin(a),phase=a*7+Math.sin(t*8)*1.9+t*3;
   // Stronger near gathered bottom and distinct diagonal creases across black core.
   const crease=Math.pow(.5+.5*Math.sin(phase),7),crease2=Math.pow(.5+.5*Math.sin(a*15-t*17),8);const ridge=.003+.009*crease*active+.006*crease2*active+.013*foot*Math.pow(.5+.5*Math.sin(a*11+t*7),4);
   const X=(wx+ridge)*Math.sign(c)*Math.pow(Math.abs(c),.30);
   const Z=(wz+ridge)*Math.sign(q)*Math.pow(Math.abs(q),.30)+.018*foot;
   const localX=X-1.087;
   const support=.882+.0247*T.MathUtils.smoothstep(localX,-1.052,-1.038);
   const yy=Math.max(support,y+.003*Math.sin(a*7+t*16)*Math.sin(Math.PI*t));
   P.push(X,yy,Z);const thick=Math.min(1,crease*.67+crease2*.42+foot*.75),col=.84+.16*thick;C.push(col,col,1,.48+.52*thick);
  }
 }
 for(let j=0;j<R;j++)for(let i=0;i<N;i++){const a=j*N+i,b=j*N+(i+1)%N,c=a+N,d=b+N;const dest=j<4?folded:I;dest.push(a,c,b,b,c,d);}
 const top=P.length/3;P.push(0,1.215,0);const bottom=P.length/3;P.push(0,.882,.012);C.push(1,1,1,.75,1,1,1,1);
 for(let i=0;i<N;i++){const k=(i+1)%N;I.push(top,R*N+k,R*N+i);folded.push(bottom,i,k);}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('color',new T.Float32BufferAttribute(C,4));g.setIndex([...I,...folded]);g.addGroup(0,I.length,0);g.addGroup(I.length,folded.length,1);g.computeVertexNormals();
 const bag=mesh(g,[bag261,bagBottom123],-1.087,0,-2.794);bag.name='Window translucent wrinkled blue film wrap';bag.castShadow=false;bag.receiveShadow=true;bag.renderOrder=6;bagMeshes123.push(bag);
}
// Terracotta side drapery: irregular wavy cloth, vertex-colored woven relief
// without adding a fragment sampler to the opaque mixed-light shader.
const side261=mat(0x925941,.94);side261.vertexColors=true;side261.side=T.DoubleSide;
const sideDrapes123=[];
for(let x of [-1.52,1.52]){
 const g=new T.PlaneGeometry(.245,1.70,44,84),p=g.attributes.position,color=[];
 for(let i=0;i<p.count;i++){
  const u=p.getX(i),v=p.getY(i),t=(v+.85)/1.70,angle=u*65+.78*Math.sin(v*9)+.30*Math.sin(v*22),wave=Math.sin(angle);
  const pleat=.023*wave+.004*Math.sin(u*149-v*20)*Math.sin(Math.PI*t);
  p.setZ(i,pleat);p.setY(i,v+.005*Math.sin(u*37)*Math.pow(1-t,7));
  const tone=.79+.17*Math.pow(.5+.5*Math.sin(u*220+v*33+1.6*Math.sin(v*17)),.52)+.03*Math.sin(u*79-v*17);
  color.push(tone,tone*.994,tone*.985);
 }
 g.setAttribute('color',new T.Float32BufferAttribute(color,3));g.computeVertexNormals();
 const o=mesh(g,side261,x,1.744,-2.468);o.name='Window wavy terracotta side drape';sideDrapes123.push(o);
}
""")
# Sill contact decal follows tile stack physically, decal is not the shadow cast
# by opaque tiles (retain existing contact behavior but exact board location).
rep('o.position.set(-.185,.8808,-2.72);','o.position.set(-.185,.8808,-2.806);')
# Tulle + casement do not cross during regular interaction. Same three sash
# modes and controls; retract fabric first, and close swinging sash before
# extending fabric (in tilted mode the movement is exterior-facing).
rep("run:()=>{tulleOpen342=!tulleOpen342;}})},","run:()=>{tulleOpen342=!tulleOpen342;if(!tulleOpen342&&sashMode342===1)sashMode342=0;}})},")
rep("run:()=>{sashMode342=(sashMode342+1)%3;}})},","run:()=>{sashMode342=(sashMode342+1)%3;if(sashMode342===1)tulleOpen342=true;}})},")
rep("function animate342(dt){const k=1-Math.exp(-dt*7);cloth.scale.x+=((tulleOpen342?.23:1)-cloth.scale.x)*k;cloth.position.x+=((tulleOpen342?-1.08:0)-cloth.position.x)*k;updateCurtain551();sash342.rotation.y+=((sashMode342===1?-1.05:0)-sash342.rotation.y)*k;sash342.rotation.x+=((sashMode342===2?-.15:0)-sash342.rotation.x)*k;}","function animate342(dt){const k=1-Math.exp(-dt*7),gather=tulleOpen342||Math.abs(sash342.rotation.y)>.08||sashMode342===1;cloth.scale.x+=((gather?.23:1)-cloth.scale.x)*k;cloth.position.x+=((gather?-1.08:0)-cloth.position.x)*k;updateCurtain551();const swung=sashMode342===1&&cloth.scale.x<.34;sash342.rotation.y+=((swung?-1.05:0)-sash342.rotation.y)*k;sash342.rotation.x+=((sashMode342===2?-.15:0)-sash342.rotation.x)*k;}")
# Post-profile enforcement: dedicated glass and film are not ordinary display
# cabinet glazing, generic materials must not remove their reference gloss.
# No map added or transmission sampler used. Preserve analytic tulle lighting.
rep('start277().catch(e=>',"""function applyWindowMaterials123(){
 vase261.color.setHex(0xf5f2eb);vase261.metalness=0;vase261.roughness=.075;vase261.transmission=0;vase261.opacity=.42;vase261.clearcoat=.50;vase261.clearcoatRoughness=.06;vase261.flatShading=true;vase261.vertexColors=true;vase261.side=T.FrontSide;vase261.forceSinglePass=true;vase261.depthWrite=false;vase261.envMapIntensity=1.28;
 roomMaterials278.set(vase261,1.28);vase261.needsUpdate=true;
 for(const [m,opacity,rough,environment] of [[bag261,.45,.22,.85],[bagBottom123,.82,.28,.65]]){
  m.color.setHex(m===bag261?0x5da7d2:0x246e99);m.opacity=opacity;m.vertexColors=true;m.roughness=rough;m.metalness=0;m.depthWrite=false;m.forceSinglePass=true;m.side=T.FrontSide;m.envMapIntensity=environment;roomMaterials278.set(m,environment);m.needsUpdate=true;
 }
 // Explicitly no extra per-material texture; vertex colors authored in waves.
 side261.vertexColors=true;side261.roughness=.94;side261.map=null;side261.normalMap=null;side261.bumpMap=null;side261.roughnessMap=null;side261.metalnessMap=null;side261.needsUpdate=true;
}
applyWindowMaterials123();
window.roomWindowReference123=()=>{
 scene.updateMatrixWorld(true);
 const b=o=>{const x=new T.Box3().setFromObject(o,true);return {min:x.min.toArray(),max:x.max.toArray()};};
 const roots=[...windowReveal123,sill123,...windowTileBatches123,...windowVases123,bagCore123,...bagMeshes123,...sideDrapes123,cloth,handle342];
 return {rings:scene.children.filter(o=>o.name==='Window continuous mitred sash PVC profile').length+sash342.children.filter(o=>o.name==='Window continuous mitred sash PVC profile').length,handles:scene.children.filter(o=>o.name==='Window curved ivory handle').length+sash342.children.filter(o=>o.name==='Window curved ivory handle').length,panes:panes364.length,
  tulle:window.roomTulleTexture123,shadeRows:cg.parameters.heightSegments,shadeCols:cg.parameters.widthSegments,swing:sash342.rotation.y,tilt:sash342.rotation.x,clothScale:cloth.scale.x,veil:cloth.position.toArray(),glassOpacity:vase261.opacity,filmOpacity:bag261.opacity,shader:window.roomGPUHealth42?.().shaderErrors,
  meshes:roots.map(o=>({name:o.name,bounds:b(o),vertices:o.geometry?.attributes.position.count,cast:o.castShadow,receive:o.receiveShadow}))};
};
start277().catch(e=>""")
# Verify continued use of exact original embedded image stream and aperture coefficients.
pat=r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+'
assert re.findall(pat,s)==re.findall(pat,original)
assert re.findall(r'version:"9\.1-dev",stage:\d+',s)==re.findall(r'version:"9\.1-dev",stage:\d+',original)
for anchor in ('float xgap=max(.335-abs(h.x),.335-abs(abs(h.x)-.88));','vec2 h=p.xy+towardSource.xy*t;','box(x,1.65,-3.003,.682,1.346,.005,windowPane265)','const coverage=Math.min(.95,Math.max(0,curtain.opacity*.55));','veilOpacity98*.55'):
 assert s.count(anchor)==original.count(anchor),(anchor,s.count(anchor),original.count(anchor))
# Stage identity and exact seed invalidation for changed geometry.
rep('version:"9.1-dev",stage:47','version:"9.1-dev",stage:48')
rep('grouped-geometry91-stage47-packed-all-sources-mobile|','grouped-geometry91-stage48-window-reference|')
dst.write_text(s)
print('window candidate',dst,len(dst.read_bytes()),hashlib.sha256(dst.read_bytes()).hexdigest())
