"""Refine all three wardrobe compartments using the four private reference photos.
No private image bytes, unchanged shell/hinges/exterior, preserved pickup roots.
"""
from pathlib import Path
import sys,hashlib
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes()
assert '--rebase' in sys.argv[3:] or hashlib.sha256(raw).hexdigest()=='a7a4882354711ac02c6c8ba0e6778241eb13fdf8342bcafe5eaee3ed83ca9dba'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b)
def fn(a,b,new):
 global s
 i=s.index(a);j=s.index(b,i)
 assert i<j
 s=s[:i]+new.rstrip()+'\n'+s[j:]
# New shared packaging and folded textile detail, within existing material
# registry. Real fabric forms and color, no new texture samplers.
rep('const wardAudit125=[];','const wardAudit125=[];const wardPartAudit140=[];')
rep('const wardInteriorKinds133=',"const wardPaperCore140=interiorMark133(mat(0xb7a58d,.95),'paper');const wardPackInk140=interiorMark133(mat(0xa34b36,.89),'label');\nconst wardInteriorKinds133=")
# Dark patterned clothes reference uses cream/tan/green on dark fabric rather
# than floral bed linen colors. Fold edge density and denim panel fade.
rep("}else if(kind==='dots'){",''' }else if(kind==='darkfloral'){const U=u*8+q*.7,V=v*12.5+q*.5,petal=Math.sin(U*Math.PI*2+seed)*Math.cos(V*Math.PI*2),leaf=Math.sin(U*4.7+V*1.6)*Math.sin(V*5.7-U*2);if(petal>.55)col.lerp(new T.Color(0xd7cec0),.80);else if(leaf>.72)col.lerp(new T.Color(0x9b8064),.62);else if(leaf<-.80)col.lerp(new T.Color(0x486454),.60);
 }else if(kind==='dots'){''')
rep("}else if(kind==='towel'){grain*=.92+.08*Math.abs(Math.sin(u*132+v*46)*Math.cos(q*100+v*52));}",''' }else if(kind==='towel'){const foldedEdge=q>.70?Math.exp(-(((v-.22)/.055)**2))+Math.exp(-(((v-.72)/.050)**2)):0;grain*=.93+.065*Math.abs(Math.sin(u*132+v*46)*Math.cos(q*100+v*52))-.065*foldedEdge;
 }''')
# Compress / round folded fabric as a closed textile volume, with actual
# folded front edge relief. Keep footprint and stack height exactly.
fn('function wardFold125(','function wardStack125(',r'''
function wardFold125(parent,name,x,y,z,w,h,d,c,kind='towel',seed=1){
 const g=new T.BoxGeometry(w,h,d,14,5,10),p=g.attributes.position,R=Math.min(h*.26,w*.09,d*.09);
 for(let i=0;i<p.count;i++){
  let a=p.getX(i),b=p.getY(i),v=p.getZ(i);
  const A=T.MathUtils.clamp(a,-w/2+R,w/2-R),B=T.MathUtils.clamp(b,-h/2+R,h/2-R),V=T.MathUtils.clamp(v,-d/2+R,d/2-R),dx=a-A,dy=b-B,dz=v-V,L=Math.hypot(dx,dy,dz)||1;
  a=A+R*dx/L;b=B+R*dy/L;v=V+R*dz/L;
  const u=a/(w*.5),q=v/(d*.5),t=b/(h*.5);
  const edge=Math.pow(Math.abs(u),7)+Math.pow(Math.abs(q),7);
  const crimp=Math.min(.0027,h*.045)*Math.sin(u*13+seed)*Math.cos(q*5);
  const foldLips=Math.exp(-(((t-.45)/.22)**2))+.55*Math.exp(-(((t+.36)/.2)**2));
  a*=1-.025*Math.abs(t)*Math.pow(Math.abs(q),6);
  b*=1-.12*Math.min(1,edge);b+=crimp;
  v+=Math.max(0,q)**6*(Math.min(.004,h*.09)*foldLips+.0016*Math.sin(u*14+seed));
  p.setXYZ(i,a,b,v);
 }
 wardNormalize125(g,w,h,d);wardColor125(g,c,kind,seed);
 return wardFinish125(mesh(g,W125.cloth,x,y,z,parent),name);
}
''')
# Lilac towel in the right-hand reference is a soft rounded roll, not a
# rectangular slab. Retain the exact previous stack support and footprint.
rep("wardFold125(g,'thick lilac bath towel',-.104,.073,z-.025,.184,.114,.270,0xb98aa6,'towel',22);","wardRolledTowel140(g,'thick lilac bath towel',-.104,.073,z-.025,.184,.114,.270,0xb98aa6,22);")
anchor='function wardStack125(parent,name,x,y,z,w,d,items){'
rep(anchor,r'''
function wardRolledTowel140(parent,name,x,y,z,w,h,d,c,seed){
 const N=32,R=16,P=[],I=[];for(let j=0;j<=R;j++){const u=2*j/R-1,t=1-.12*Math.pow(Math.abs(u),7);for(let i=0;i<N;i++){const a=i*Math.PI*2/N,v=Math.sin(a),q=Math.cos(a),r=1+.025*Math.sin(a*7+u*10+seed)+.015*Math.sin(a*13-u*17);P.push(w*.5*u+(w*.008*Math.sin(a*3+seed))*Math.pow(Math.abs(u),6),h*.5*Math.max(-.87,v*t*r)+.003*Math.sin(u*11+seed),d*.5*q*t*r);}}
 for(let j=0;j<R;j++)for(let i=0;i<N;i++){let a=j*N+i,b=j*N+(i+1)%N,c=a+N,e=b+N;I.push(a,c,b,b,c,e);}let b=P.length/3;P.push(-w*.5,0,0);let t=P.length/3;P.push(w*.5,0,0);for(let i=0;i<N;i++){let j=(i+1)%N;I.push(b,j,i,t,R*N+i,R*N+j);}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);wardNormalize125(g,w,h,d);wardColor125(g,c,'towel',seed);return wardFinish125(mesh(g,W125.cloth,x,y,z,parent),'soft rolled bath towel');
}
'''+anchor)

# Add real cardboard core, recessed within exact pickup roll geometry, never
# enlarge or change the pickup root pose.
rep("wardFinish125(mesh(g,W125.paper,0,0,0,a),'hollow paper roll');if(horizontal)",'''wardFinish125(mesh(g,W125.paper,0,0,0,a),'hollow paper roll');
const coreG=new T.CylinderGeometry(r*.329,r*.329,h*.965,26,1,true);const core=wardFinish125(mesh(coreG,wardPaperCore140,0,h*.5,0,a),'recessed cardboard roll core');core.material.side=T.DoubleSide;
if(horizontal)''')
# Different storage bag profiles. Keep vertex topology for existing seam paths,
# all dimensions normalized to the exact authored extents, static location unchanged.
fn('function wardBagGeo125(','function wardBagPath125(',r'''
function wardBagGeo125(w,h,d,seed,style='soft'){
 const N=40,R=18,P=[],I=[];
 for(let j=0;j<=R;j++){const t=j/R;
  for(let i=0;i<N;i++){const a=i/N*2*Math.PI,c=Math.cos(a),q=Math.sin(a);
   let exponent=.53,bulge=Math.pow(Math.sin(Math.PI*(.11+.78*t)),.36)*(1-.16*Math.pow(t,6)),cx=0,cz=0,dy=.026*Math.sin(a*6+t*18)*Math.sin(Math.PI*t);
   if(style==='zip'){exponent=.32;bulge=.81+.18*Math.sin(Math.PI*t)-.18*Math.pow(t,5);cx=.045*Math.sin(t*5+seed)*t;cz=-.035*t*t;dy+=.042*Math.sin(a+seed)*t*t;}
   if(style==='pale'){exponent=.64;bulge=Math.pow(Math.sin(Math.PI*(.16+.74*t)),.36)*(1-.24*t*t);cx=.13*t*t-.07;cz=.035*Math.sin(t*5);dy+=.05*Math.cos(a*2+seed)*t*t;}
   if(style==='red'){exponent=.50;bulge=.72+.27*Math.sin(Math.PI*t)-.48*Math.pow(t,5);cx=.08*Math.sin(t*5);cz=-.08*t*t;dy+=.045*Math.sin(a+seed)*t*t;}
   if(style==='tied'){exponent=.46;bulge=.69+.31*Math.sin(Math.PI*t)-.58*Math.pow(t,6);cx=-.085*t*t;cz=.07*t;dy+=.05*Math.cos(a+seed)*t*t;}
   if(style==='packed'){exponent=.35;bulge=.86+.13*Math.sin(Math.PI*t)-.09*Math.pow(t,3);dy*=.50;}
   const wrinkle=.023*Math.sin(a*7+t*23+seed)+.029*Math.pow(Math.sin(a*13+t*15),5)+.013*Math.sin(a*23-t*32);
   let rr=bulge+wrinkle;P.push(w*.5*(Math.sign(c)*Math.pow(Math.abs(c),exponent)*rr+cx),h*T.MathUtils.clamp(t+dy,0,1.02),d*.5*(Math.sign(q)*Math.pow(Math.abs(q),exponent)*rr+cz));
  }
 }
 for(let j=0;j<R;j++)for(let i=0;i<N;i++){let a=j*N+i,b=j*N+(i+1)%N,c=a+N,e=b+N;I.push(a,c,b,b,c,e);}
 const bot=P.length/3;P.push(0,0,0);const top=P.length/3;P.push(style==='red'?w*.06:0,h,style==='tied'?d*.07:0);
 for(let i=0;i<N;i++){let j=(i+1)%N;I.push(bot,i,j,top,R*N+j,R*N+i);}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(I);return wardNormalize125(g,w,h,d);
}
''')
fn('function wardBag125(','function wardText125(',r'''
function wardBag125(parent,name,x,y,z,w,h,d,m,seed=1,inside=null,zip=false){
 const a=wardObject125(parent,name,x,y,z);
 const style=zip?'zip':name.includes('magenta')?'red':name.includes('tied')?'tied':name.includes('bedding')||name.includes('grayish')?'pale':name.includes('wrapped')||name.includes('packed')||name.includes('bundle')?'packed':'soft';
 if(inside){
  if(zip){const colors=[0x242c28,0x30332e,0x40473f,0x545e54];let yy=h*.05;
   for(let j=0;j<4;j++){wardFold125(a,'visible folded textile inside clear zip bag',w*.035*Math.sin(j),yy,-d*.03,w*(.71-.03*j),h*.17,d*(.70-.025*j),colors[j],'towel',seed+j);yy+=h*.169;}
  }else{const inner=wardBagGeo125(w*.83,h*.84,d*.84,seed+3,style);wardColor125(inner,inside,'speckle',seed);wardFinish125(mesh(inner,W125.cloth,0,h*.035,0,a),name+' contents');}
 }
 const g=wardBagGeo125(w,h,d,seed,style),bagMaterial=zip?m.clone():m;if(zip)bagMaterial.opacity=.23;const o=wardFinish125(mesh(g,bagMaterial,0,0,0,a),name+' folded plastic');
 if(bagMaterial.transparent){o.castShadow=false;o.renderOrder=5;}
 if(zip){
  const upper=[],lower=[],left=[],right=[];
  for(let i=2;i<=18;i++){upper.push([Math.round(13+3*Math.sin((i-2)/16*Math.PI)),i]);lower.push([1,i]);}
  for(let j=1;j<=14;j++){left.push([j,2]);right.push([j,18]);}
  wardBagPath125(a,g,'teal zip track',upper,.0033,W125.greenZip);wardBagPath125(a,g,'teal lower binding',lower,.0031,W125.greenZip);
  wardBagPath125(a,g,'teal left gusset binding',left,.0029,W125.greenZip);wardBagPath125(a,g,'teal right gusset binding',right,.0029,W125.greenZip);
  const v=g.attributes.position,k=14*40+10,px=v.getX(k),py=v.getY(k),pz=v.getZ(k);
  wardTube125(a,'teal fabric zipper pull',[[px-.012,py,pz],[px,py-.016,pz+.003],[px+.01,py-.009,pz]],.0028,W125.greenZip);
 }else if(style==='red'){
  wardBagPath125(a,g,'soft red bag stitched front edge',[[2,11],[5,11],[8,11],[11,11],[14,11],[17,11]],.0018,W125.badge);
 }else if(style==='tied'){
  wardBagPath125(a,g,'black plastic gathered neck',[[16,6],[17,9],[17,12],[16,15]],.0028,W125.darkBag);
 }
 return a;
}
''')
# Existing reference arrangement had two avoidable small overlaps. Move only
# the tiny tissue box forward 8 mm and replace cloth over bag with a supported
# drape derived by raycasts against the actual outer pack mesh.
rep("wardCarton125(g,'white tissue box',.126,0,cz+.119,.103,.106,.085,0xe8e5da);","wardCarton125(g,'white tissue box',.126,0,cz+.127,.103,.106,.085,0xe8e5da);")
rep("wardBag125(g,'pale green bedding in clear pack',0,0,z,.37,.327,.377,W125.film,25,0xaeb292);wardFold125(g,'light cloth over bag',-.054,.318,z-.010,.258,.025,.267,0xd7cbb4,'towel',25);","const bag=wardBag125(g,'pale green bedding in clear pack',0,0,z,.37,.327,.377,W125.film,25,0xaeb292);wardCover140(g,bag,-.054,z-.010,.258,.267);")

# More accurate REDMOND appliance packaging: vertex color printed cream
# product illustration and actual brand strokes. Other cartons stay subtle.
fn('function wardCarton125(','function wardBin125(',r'''
function wardCarton125(parent,name,x,y,z,w,h,d,c,print=false){
 const a=wardObject125(parent,name,x,y,z),mm=interiorMark133(mat(c,.87),'carton');
 wardBox125(a,name+' body',0,0,0,w,h-.012,d,mm,.0025);wardBox125(a,name+' lid',0,h-.012,0,w+.006,.012,d+.005,mm,.0015);
 if(print){
  const appliance=c<0x444444,pg=new T.PlaneGeometry(w*.83,h*.59,appliance?40:18,appliance?24:10),p=pg.attributes.position,C=[];
  const base=new T.Color(appliance?0xd1b795:0xa98b6f),cream=new T.Color(0xe4ccb0),ink=new T.Color(appliance?0x383633:0x5e493b),steel=new T.Color(0x77766c);
  for(let i=0;i<p.count;i++){
   const u=p.getX(i)/(w*.83)+.5,v=p.getY(i)/(h*.59)+.5;let col=base.clone();
   if(appliance){const q=(u-.51)/.22,r=(v-.39)/.27;
    if(v>.80)col.lerp(ink,.65);else if(Math.abs(q)<.95&&r>-.87&&r<.70)col.lerp(steel,.82-.22*Math.max(0,q));else if(q*q+((v-.66)/.105)**2<1)col.lerp(ink,.82);else if(u>.70&&u<.91&&v>.19&&v<.66)col.lerp(cream,.45);
    if(u>.10&&u<.28&&v>.1&&v<.43)col.lerp(ink,.28);
   }else if(v>.56&&v<.61||v<.12&&u>.15&&u<.82)col.lerp(ink,.30);
   col.multiplyScalar(.94+.05*Math.sin(u*37+v*17)*Math.cos(v*19));C.push(col.r,col.g,col.b);
  }
  pg.setAttribute('color',new T.Float32BufferAttribute(C,3));wardFinish125(mesh(pg,W125.print,0,h*.40,d/2+.001,a),name+' packaging illustration');
  if(appliance){wardText125(a,'REDMOND',0,h*.78,d/2+.002,w*.69,.019,W125.badge);}
 }
 return a;
}
''')
# Molded bin visible frame, shallow recessed ribs within the existing lid
# envelope. Clear sides still individually sorted.
rep("wardBox125(a,'recessed pull',0,h*.68,d*.49+.002,w*.43,.022,.010,clear?m:W125.badge,.005);",'''wardBox125(a,'recessed pull',0,h*.68,d*.49+.002,w*.43,.022,.010,clear?m:W125.badge,.005);
if(clear){const rib=W125.smokeDark;for(const q of [-1,1])wardBox125(a,'molded clear bin vertical rib',q*w*.30,h*.15,d*.495,w*.012,h*.65,.003,rib,.001);wardBox125(a,'bin lower reinforcing band',0,h*.095,d*.46,w*.69,.009,.003,rib,.001);}
''')

# Amber bottle's rounded rectangular body and green-capped pale bottle retain
# the prior exact body AABB; the pickup root and home pose remain untouched.
# Bottom detergent jug is a molded asymmetric body with an actual handle hole.
fn('function wardBottle125(','function wardHanger125(',r'''
function wardBottle125(parent,name,x,y,z,r,h,color,cap,amber=false,jug=false){
 const a=wardObject125(parent,name,x,y,z),m=amber?W125.amber:interiorMark133(mat(color,.56),'bottleHDPE');
 const prof=[[0,0],[r*.80,0],[r*.95,.005],[r,.015],[r,h*.57],[r*.98,h*.74],[r*.79,h*.81],[r*.48,h*.89],[r*.39,h*.91],[r*.39,h*.94],[0,h*.94]];
 let g=new T.LatheGeometry(prof.map(p=>new T.Vector2(...p)),32),pp=g.attributes.position;
 for(let i=0;i<pp.count;i++){let xx=pp.getX(i),yy=pp.getY(i),zz=pp.getZ(i),t=yy/h;if(amber&&t>.08&&t<.77){let a=Math.atan2(zz,xx),k=1-.055*(1-Math.cos(14*a))*(.8+.2*Math.cos(t*38));pp.setXYZ(i,xx*k,yy,zz*k);}}
 g.computeBoundingBox();const oldBox=g.boundingBox.clone();
 if(amber||name==='light green cap bottle'){
  for(let i=0;i<pp.count;i++){const xx=pp.getX(i),yy=pp.getY(i),zz=pp.getZ(i),t=yy/h,a=Math.atan2(zz,xx),r0=Math.hypot(xx,zz),blend=1-T.MathUtils.smoothstep(t,.70,.90),power=1-(amber?.36:.18)*blend;pp.setXYZ(i,r0*Math.sign(Math.cos(a))*Math.pow(Math.abs(Math.cos(a)),power),yy,r0*Math.sign(Math.sin(a))*Math.pow(Math.abs(Math.sin(a)),power));}
  g.computeBoundingBox();const q=g.boundingBox.clone(),sz=q.getSize(new T.Vector3()),old=oldBox.getSize(new T.Vector3());
  // Match original volume bounds exactly, to keep physics home/return safe.
  for(let i=0;i<pp.count;i++)pp.setXYZ(i,oldBox.min.x+(pp.getX(i)-q.min.x)*old.x/sz.x,pp.getY(i),oldBox.min.z+(pp.getZ(i)-q.min.z)*old.z/sz.z);
 }else if(jug){
  const shape=new T.Shape(),W=r,H=h*.94;
  shape.moveTo(-W*.75,0);shape.quadraticCurveTo(-W,0,-W,H*.15);shape.lineTo(-W*.94,H*.60);shape.quadraticCurveTo(-W*.87,H*.76,-W*.48,H*.84);shape.lineTo(-W*.31,H);shape.lineTo(W*.31,H);shape.lineTo(W*.43,H*.88);shape.quadraticCurveTo(W*.94,H*.89,W,H*.70);shape.lineTo(W,H*.16);shape.quadraticCurveTo(W,0,W*.70,0);shape.closePath();
  const hole=new T.Path();hole.moveTo(W*.27,H*.57);hole.quadraticCurveTo(W*.13,H*.59,W*.14,H*.73);hole.quadraticCurveTo(W*.18,H*.81,W*.40,H*.82);hole.quadraticCurveTo(W*.74,H*.82,W*.74,H*.71);hole.quadraticCurveTo(W*.71,H*.57,W*.47,H*.57);hole.closePath();shape.holes.push(hole);
  g.dispose();g=new T.ExtrudeGeometry(shape,{depth:r*1.38,bevelEnabled:true,bevelSize:.003,bevelThickness:.003,bevelSegments:2,steps:1,curveSegments:16});
  wardNormalize125(g,r*2,H,r*1.70);
 }
 g.computeVertexNormals();g.computeBoundingBox();
 wardFinish125(mesh(g,m,0,0,0,a),name+(jug?' molded body with open handle':' shaped ribbed body'));
 const cg=new T.CylinderGeometry(r*.43,r*.46,h*.095,32,1),cp=cg.attributes.position;
 for(let i=0;i<cp.count;i++){const xx=cp.getX(i),zz=cp.getZ(i),a=Math.atan2(zz,xx),k=1-.045*(1-Math.cos(16*a));cp.setXYZ(i,xx*k,cp.getY(i),zz*k);}
 cg.computeVertexNormals();
 wardFinish125(mesh(cg,interiorMark133(mat(cap,.65),'bottleCap'),0,h*.951,0,a),name+' threaded grip cap');
 if(amber){
  // Visible narrow dark gold print strip on the liquid bottle; all vertices
  // inside the original maximum body bounds, no pickup AABB enlargement.
  const label=wardBox125(a,'amber bottle narrow printed label',0,h*.19,oldBox.max.z-.004,r*.70,h*.27,.0015,interiorMark133(mat(0x887044,.80),'label'),.0018);
 }else if(jug){
  const lab=wardFinish125(mesh(new T.CircleGeometry(1,32),interiorMark133(mat(0x69478c,.74),'label'),-r*.07,h*.39,r*.856,a),'purple oval detergent label');lab.scale.set(r*.66,h*.20,1);
  wardBox125(a,'detergent label light marking',-r*.07,h*.40,r*.858,r*.77,.006,.001, W125.badge,.001);
 }else wardBox125(a,name+' label',0,h*.16,r*.985,r*1.20,h*.39,.002,interiorMark133(mat(0xe9e5d7,.76),'label'),.008);
 return a;
}
''')

# Better silhouettes for hanging pieces: closed volumetric drape, front and
# rear panels, sleeves in flattened elliptical garment-depth slots.
fn('function wardHanger125(','function wardBatch125(',r'''
function wardHanger125(parent,x,y,z,m,w=.32){
 const a=wardObject125(parent,'clothes hanger',x,y,z),wire=m===W125.wire,r=wire?.0025:.0047;
 wardTube125(a,'hanger shoulders',[[-w*.49,-.072,0],[-w*.39,-.050,0],[-.045,.014,0],[0,.025,0],[.045,.014,0],[w*.39,-.050,0],[w*.49,-.072,0]],r,m);
 wardTube125(a,'hanger lower bar',[[-w*.49,-.072,0],[0,-.078,0],[w*.49,-.072,0]],wire?.0022:.0038,m);
 wardTube125(a,'hanger curved hook',[[0,.025,0],[0,.047,0],[.015,.064,0],[.015,.082,0],[0,.092,0],[-.017,.082,0],[-.017,.071,0]],wire?.0023:.0038,wire?W125.wire:m);
 if(!wire)for(const q of [-1,1])wardTube125(a,'hanger shoulder molded notch',[[q*w*.32,-.035,0],[q*w*.35,-.049,0],[q*w*.39,-.047,0]],.0027,m);
 return a;
}
function wardClothPanel140(w,h,depth,c,kind,seed,jacket=false){
 const g=new T.BoxGeometry(w,h,depth,18,28,2),p=g.attributes.position;
 for(let i=0;i<p.count;i++){
  let x=p.getX(i),y=p.getY(i),z=p.getZ(i),u=x/(w*.5),v=y/h+.5;
  const shoulder=T.MathUtils.smoothstep(v,.75,1),neck=Math.exp(-((u/.30)**2))*shoulder;
  x*=.87+.13*shoulder+.035*(1-v);
  y=y-h*.5-.027*neck-.016*Math.abs(u)*shoulder+.004*Math.sin(u*11+seed)*(1-v);
  z+=.0045*Math.sin(u*13+seed+v*3)+.0025*Math.sin(u*32-v*8)*(1-v);
  p.setXYZ(i,x,y,z);
 }
 g.computeVertexNormals();wardColor125(g,c,kind,seed);return g;
}
function wardTrousers125(parent,x,z,y,w,h){
 const a=wardObject125(parent,'folded charcoal trousers on hanger',x,y,z);
 // Folded trousers over the hanger bar: a front and a slightly shorter
 // rear cloth panel, with real hems and side seams, not one solid cube.
 for(let j=0;j<2;j++){const m=wardClothPanel140(w*(j?.96:1),h*(j?.96:1),.008,0x353a38,'speckle',9+j);wardFinish125(mesh(m,W125.cloth,0,0,j?-.010:.009,a),'folded charcoal trouser '+(j?'rear':'front')+' panel');}
 const thread=mat(0x686b64,.93);
 wardTube125(a,'trouser stitched side seam',[[-w*.40,-.045,.017],[-w*.39,-h*.45,.017],[-w*.38,-h*.94,.017]],.0012,thread);
 wardTube125(a,'trouser folded lower hem',[[-w*.42,-h*.94,.016],[0,-h*.967,.017],[w*.42,-h*.94,.016]],.0011,thread);
 return a;
}
function wardGarment125(parent,name,x,z,y,w,h,c,kind,seed,jacket=false){
 const a=wardObject125(parent,name,x,y,z);
 const body=wardClothPanel140(w,h,jacket?.027:.018,c,kind,seed,jacket);
 wardFinish125(mesh(body,W125.cloth,0,0,0,a),name+' shaped closed fabric shell');
 if(jacket){
  for(const q of [-1,1]){
   const N=16,R=16,P=[],I=[];
   for(let j=0;j<=R;j++){let t=j/R,cy=-h*(.06+.88*t),cx=q*w*(.475+.026*t)+q*.006*Math.sin(t*3),rx=.037-.012*t,rz=.017-.004*t;
    for(let i=0;i<N;i++){const a=i*Math.PI*2/N,r=1+.08*Math.sin(a*5+t*18+seed);P.push(cx+rx*Math.cos(a)*r,cy+.003*Math.sin(a*3)*Math.sin(Math.PI*t),rz*Math.sin(a)*r+.002*Math.sin(t*14)+(q<0?.009:.004));}}
   for(let j=0;j<R;j++)for(let i=0;i<N;i++){let a=j*N+i,b=j*N+(i+1)%N,c=a+N,d=b+N;I.push(a,c,b,b,c,d);}
   const sg=new T.BufferGeometry();sg.setAttribute('position',new T.Float32BufferAttribute(P,3));sg.setIndex(I);sg.computeVertexNormals();wardColor125(sg,c,'denim',seed);
   wardFinish125(mesh(sg,W125.cloth,0,0,0,a),'denim jacket shaped sleeve');
   const cuff=[];for(let i=0;i<=12;i++){const t=i*Math.PI*2/12;cuff.push([q*w*.501+q*.006*Math.sin(3)+.025*Math.cos(t),-h*.94,.013*Math.sin(t)+.002*Math.sin(14)+(q<0?.009:.004)]);}
   wardTube125(a,'denim stitched cuff',cuff,.0016,mat(0x81796a,.90));
   // Folded collar points, genuine denim vertex color; depth stays in slot.
   const cg=new T.BufferGeometry();cg.setAttribute('position',new T.Float32BufferAttribute([q*.014,-.025,.011,q*.070,-.039,.014,q*.044,-.111,.020,q*.018,-.064,.020],3));cg.setIndex([0,1,2,0,2,3]);cg.computeVertexNormals();wardColor125(cg,c,'denim',seed);wardFinish125(mesh(cg,W125.cloth,0,0,0,a),'denim folded collar lapel');
   const pocket=wardFold125(a,'denim breast pocket',q*.065,-h*.36,.013,.067,.068,.008,c,'denim',seed);
   wardTube125(a,'denim pocket stitched upper edge',[[q*.065-.030,-h*.293,.018],[q*.065,-h*.29,.019],[q*.065+.030,-h*.293,.018]],.0012,mat(0x807566,.90));
  }
  const thread=mat(0x817e72,.89);
  wardTube125(a,'denim center stitched seam',[[0,-h*.10,.018],[0,-h*.4,.019],[0,-h*.95,.018]],.0015,thread);
  for(let i=0;i<5;i++){const b=wardFinish125(mesh(new T.CylinderGeometry(.0034,.0034,.002,10),W125.wire,0,-h*(.18+i*.16),.017,a),'denim jacket metal button');b.rotation.x=Math.PI/2;}
 }
 return a;
}
''')
# Reference upper center garments dark cream/pattern and authentic metal vs
# ivory hangers; widen front folded charcoal trousers while staying in shell.
rep("const zs=[-.327,-.284,-.240,-.196,-.152,-.108,-.065];const ct=[0x243b2b,0x292321,0x201e21,0x433e31,0x354452,0x314453,0x343936];const ks=['floral','floral','dots','floral','denim','denim','speckle'];","const zs=[-.334,-.291,-.248,-.205,-.162,-.116,-.053];const ct=[0x243b2b,0x292321,0x201e21,0x433e31,0x354452,0x314453,0x343936];const ks=['darkfloral','darkfloral','dots','darkfloral','denim','denim','speckle'];")
rep("wardTrousers125(contents,.045,zs[j],hy-.070,.22,.77);","wardTrousers125(contents,.075,zs[j],hy-.070,.220,.77);")
# Slightly offset patterned rear garments like the reference, so fabric
# remains visible behind the larger denim and charcoal front pieces.
rep(",-.016+(j%3)*.008,zs[j],hy-.072,.285",",j<4?-.043+(j%3)*.004:-.016+(j%3)*.008,zs[j],hy-.072,.285")

# A recognizable bulk paper pack on center bottom: individual hollow rolls
# behind folded transparent wrapper and bounded red printing, instead of cloth blob.
rep("wardBag125(g,'wrapped light bulk paper pack',.085,0,-.216,.205,.295,.286,W125.film,7,0xe3e0c8);",'''wardBulkPaper140(g,.085,0,-.216,.205,.295,.286);''')
anchor='function wardBatch125(root){'
rep(anchor,r'''
function wardBulkPaper140(parent,x,y,z,w,h,d){
 const a=wardObject125(parent,'wrapped light bulk paper pack',x,y,z),r=Math.min(w*.205,d*.142),rh=h*.405;
 for(let k=0;k<2;k++)for(let j=0;j<3;j++)for(let i=0;i<2;i++){
  const g=new T.LatheGeometry([[r*.32,0],[r*.95,0],[r,rh*.05],[r,rh*.95],[r*.95,rh],[r*.32,rh],[r*.32,0]].map(p=>new T.Vector2(...p)),16);
  wardFinish125(mesh(g,W125.paper,(i-.5)*r*2.08,.015+k*(rh+.003),(j-1)*r*2.08,a),'visible individual wrapped paper roll');
 }
 const g=wardBagGeo125(w,h,d,7,'packed'),film=wardFinish125(mesh(g,W125.film,0,0,0,a),'crinkled translucent retail wrapper');film.castShadow=false;film.renderOrder=5;
 // Red graphic bands are placed on the actual wrapper front vertices;
 // never an opaque rectangle that obscures the individual rolls.
 wardBagPath125(a,g,'red wrapper printed upper band',[[11,4],[12,7],[12,10],[11,13],[12,16]],.0033,wardPackInk140);
 wardBagPath125(a,g,'red wrapper printed lower band',[[8,5],[8,9],[7,12],[8,15]],.0023,wardPackInk140);
 return a;
}
function wardCover140(parent,bag,x,z,w,d){
 parent.updateWorldMatrix(true,true);
 const shell=bag.children.find(o=>o.isMesh&&o.material===W125.film),g=new T.PlaneGeometry(w,d,24,22),p=g.attributes.position,ray=new T.Raycaster(),up=new T.Vector3(0,-1,0),clearance=.008;
 const rayHeight=(xx,zz)=>{const a=parent.localToWorld(new T.Vector3(xx,.38,zz));ray.set(a,up);const hit=ray.intersectObject(shell,false)[0];return hit?parent.worldToLocal(hit.point.clone()).y:null;};
 let missed=0,minGap=Infinity;
 for(let i=0;i<p.count;i++){
  const xx=x+p.getX(i),zz=z+p.getY(i),h=rayHeight(xx,zz);
  // Unsupported trailing cloth naturally wraps down toward a soft edge;
  // keep it above shelf and never add a solid intersecting slab.
  const yy=h===null?.278+Math.max(0,1-Math.abs(p.getX(i)/(w*.5)))*.025:Math.max(.278,h+clearance);
  if(h===null)missed++;else minGap=Math.min(minGap,yy-h);
  p.setXYZ(i,xx,yy,zz);
 }
 g.computeVertexNormals();wardColor125(g,0xd7cbb4,'towel',25);const o=wardFinish125(mesh(g,W125.cloth,0,0,0,parent),'light folded cloth supported over clear pack');
 o.userData.wardContact140={support:bag.name,minGap,missed,vertices:p.count};return o;
}
function wardRecordParts140(root,contents,w,dep,idx){
 root.updateWorldMatrix(true,true);const inv=contents.matrixWorld.clone().invert(),items=[];
 for(const a of root.children){
  if(!a.isGroup&&!a.isMesh)continue;const b=new T.Box3();let tris=0,meshes=0;
  a.traverse(o=>{if(!o.isMesh)return;o.geometry.computeBoundingBox();b.union(o.geometry.boundingBox.clone().applyMatrix4(new T.Matrix4().multiplyMatrices(inv,o.matrixWorld)));meshes++;tris+=(o.geometry.index?.count||o.geometry.attributes.position.count)/3;});
  if(!b.isEmpty())items.push({name:a.name,lo:b.min.toArray(),hi:b.max.toArray(),meshes,tris,pickup:a.userData.pickupGroup145||null,contact:a.userData.wardContact140||null});
 }
 const shelf=root.userData.wardShelf125;
 const overlap=[];for(let i=0;i<items.length;i++)for(let j=i+1;j<items.length;j++){const a=items[i],b=items[j],d=a.lo.map((v,k)=>Math.min(a.hi[k],b.hi[k])-Math.max(v,b.lo[k]));if(d.every(x=>x>.003)&&a.contact?.support!==b.name&&b.contact?.support!==a.name)overlap.push({a:a.name,b:b.name,depth:d,volume:d.reduce((x,y)=>x*y,1)});}
 wardPartAudit140.push({idx,level:shelf.level,shelf:[shelf.min,shelf.max],w,dep,items,overlap});
}
window.roomWardrobeDetail140=()=>wardPartAudit140;
window.roomWardrobeHanging140=()=>{
 const a=wardAudit125.find(q=>q.idx===1);if(!a)return null;const c=a.contents;c.updateWorldMatrix(true,true);const inv=c.matrixWorld.clone().invert(),items=[];
 for(const o of c.children){
  if(!/hanging garment|blue denim jacket|folded charcoal trousers on hanger|clothes hanger/i.test(o.name))continue;
  const b=new T.Box3();o.traverse(m=>{if(!m.isMesh)return;m.geometry.computeBoundingBox();b.union(m.geometry.boundingBox.clone().applyMatrix4(new T.Matrix4().multiplyMatrices(inv,m.matrixWorld)));});
  if(!b.isEmpty())items.push({name:o.name,lo:b.min.toArray(),hi:b.max.toArray(),hanger:o.name.includes('clothes hanger')});
 }
 const garments=items.filter(o=>!o.hanger),overlap=[];for(let i=0;i<garments.length;i++)for(let j=i+1;j<garments.length;j++){const x=garments[i],y=garments[j],d=x.lo.map((v,k)=>Math.min(x.hi[k],y.hi[k])-Math.max(v,y.lo[k]));if(d.every(v=>v>.003))overlap.push({a:x.name,b:y.name,depth:d});}
 return {items,overlap,w:a.w,dep:a.dep};
};

'''+anchor)
rep("for(const o of contents.children)if(o.userData.wardShelf125)wardBatch125(o);","for(const o of contents.children)if(o.userData.wardShelf125){wardRecordParts140(o,contents,w,dep,idx);wardBatch125(o);}")
# Distinct source fingerprint; wardrobe geometry participates in true transport.
rep('grouped-geometry92-stage76','grouped-geometry92-stage78-wardrobe140')
dst.write_text(s)
print(hashlib.sha256(dst.read_bytes()).hexdigest())
