#!/usr/bin/env python3
"""Stage77 window fidelity pass. Only exact source anchored changes.
No scene layout, apertures, device interactions or previous material profiles altered.
"""
import argparse,hashlib,pathlib,re
BASE="a7a4882354711ac02c6c8ba0e6778241eb13fdf8342bcafe5eaee3ed83ca9dba"
p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('output');p.add_argument('--rebase',action='store_true');a=p.parse_args()
raw=pathlib.Path(a.input).read_bytes()
assert a.rebase or hashlib.sha256(raw).hexdigest()==BASE,'Wrong source SHA'
s=raw.decode()
def rep(old,new):
 global s
 assert s.count(old)==1,('anchor',old[:150],s.count(old))
 s=s.replace(old,new,1)
rep("const gray=154+f*36+mid*15+high*8+line*6+(hash123(x,y)-.5)*3,k=(y*256+x)*4;",
"""// Clouded grey stone composite, earlier noise had weak cloudy contrast.
  const cloud=noise123(u*8.2+warp*2.7,v*8.2+warp*3.1),swirl=noise123(u*17.0+f*4,v*12.7+cloud*3);
  const gray=T.MathUtils.clamp(141+f*49+mid*21+cloud*13+swirl*5+high*6+line*2+(hash123(x,y)-.5)*2,139,220),k=(y*256+x)*4;""")
rep("const tileGeometry49=hard385(.425,.006,.29,.0015),tileDummy49=new T.Object3D();",
"""const tileGeometry49=hard385(.425,.006,.29,.0015),tileEdgeGeometry139=hard385(.425,.0055,.29,.0008),tileDummy49=new T.Object3D();""")
rep("const batch49=new T.InstancedMesh(tileGeometry49,top49?tile261:edge261,top49?4:12);let k49=0;",
"""const batch49=new T.InstancedMesh(top49?tileGeometry49:tileEdgeGeometry139,top49?tile261:edge261,top49?4:12);let k49=0;""")
rep("tileDummy49.updateMatrix();batch49.setMatrixAt(k49++,tileDummy49.matrix);",
"""tileDummy49.updateMatrix();batch49.setMatrixAt(k49,tileDummy49.matrix);
   // Thin separated dark laminate layers, with subdued real edge variation.
   batch49.setColorAt(k49,new T.Color().setScalar(top49?[1,.965,.985,.955][i]:[.86,.99,.92][j]));k49++;""")
rep("batch49.instanceMatrix.needsUpdate=true;batch49.computeBoundingSphere();batch49.computeBoundingBox();scene.add(batch49);batch49.name=top49?",
"""batch49.instanceMatrix.needsUpdate=true;batch49.instanceColor.needsUpdate=true;batch49.computeBoundingSphere();batch49.computeBoundingBox();scene.add(batch49);batch49.name=top49?""")
# Tulle: match sparse high-opacity crack veins; keep physical base coverage close.
rep("const cellCount123=7,wrapCell123", "const cellCount123=6,wrapCell123")
rep("width=.011+.020*hash123(hx+3,hy+9);","width=.007+.012*hash123(hx+3,hy+9);")
rep("60+weave*27+grain*13+thicker*109", "63+weave*24+grain*13+thicker*130")
rep("ac816.strokeStyle=depth>1?'#989898':'#777777';ac816.lineWidth=depth>1?1.05:.55;",
"""ac816.strokeStyle=depth>1?'#c3c3c3':'#9b9b9b';ac816.lineWidth=depth>1?.95:.53;""")
rep("for(let j=0;j<20;j++)fineBranch123(rand261()*512,rand261()*512,rand261()*Math.PI*2,22+rand261()*34,2);",
"""for(let j=0;j<15;j++)fineBranch123(rand261()*512,rand261()*512,rand261()*Math.PI*2,24+rand261()*40,2);
// Report actual final texture pixels, rather than statistics before branch overdraw.
const finalAlpha139=ac816.getImageData(0,0,512,512).data;alphaTotal123=alphaLow123=alphaHigh123=0;
for(let k=0;k<finalAlpha139.length;k+=4){const v=finalAlpha139[k+1];alphaTotal123+=v;alphaLow123+=v<110?1:0;alphaHigh123+=v>125?1:0;}""")
# Actual faceted glass cut lines. Same envelope, support/rim and hollow cavity.
rep("const n=72,rows=48,P=[],I=[],C=[],stride=n,offset=(rows+1)*stride;","const n=72,rows=40,P=[],I=[],C=[],stride=n,offset=(rows+1)*stride;")
rep("""   const lowerDiamond=wave(i/9+t*5.3)*wave(i/9-t*5.3),stars=Math.pow(Math.abs(Math.cos(i/n*Math.PI*12+t*7.5)),1.6)*Math.pow(Math.abs(Math.sin(t*Math.PI*3.1)),.6);
   const fan=Math.pow(wave(i/3.6+Math.sin(t*5)*.8),1.5);
   const bevel=T.MathUtils.smoothstep(t,.025,.10)*(1-T.MathUtils.smoothstep(t,.95,1));
   const cut=flared?(.0028*lowerDiamond*(1-T.MathUtils.smoothstep(t,.48,.69))+.0042*fan*T.MathUtils.smoothstep(t,.38,.76)):(.0030*lowerDiamond*(1-.45*T.MathUtils.smoothstep(t,.48,.72))+.0031*stars*T.MathUtils.smoothstep(t,.38,.66));
   const lip=flared?(.0017*Math.cos(a*24)*Math.pow(t,10)):0;
   let r0=radius(t)-(layer?.0048:Math.min(.0043,cut*1.35)*bevel);""",
"""   // Photo: deep diagonal crossed cuts on the tall straight body; a narrow
   // waist with longitudinal flared fan ribs and a smaller cut base on the short vase.
   const crossA=Math.pow(wave(i/9+t*3.6),2.6),crossB=Math.pow(wave(i/9-t*3.6),2.6);
   const lowerDiamond=Math.max(crossA,crossB),fineDiamond=wave(i/6+t*7.1)*wave(i/6-t*7.1);
   const fan=Math.pow(wave(i/3),2.0);
   const bevel=T.MathUtils.smoothstep(t,.035,.11)*(1-T.MathUtils.smoothstep(t,.94,1));
   const cut=flared?(.0027*lowerDiamond*(1-T.MathUtils.smoothstep(t,.37,.61))+.0039*fan*T.MathUtils.smoothstep(t,.32,.72)):(.0035*lowerDiamond+.0011*fineDiamond*(1-T.MathUtils.smoothstep(t,.44,.67)));
   const lip=flared?(.0015*Math.cos(a*24)*Math.pow(t,10)):0;
   let r0=radius(t)-(layer?.0048:Math.min(.0042,cut)*bevel);""")
# Tight rectangular film, diagonal creases on actual flat faces. Preserve opaque core and wraps.
rep("const N=84,R=38,P=[],I=[],folded=[],C=[];","const N=80,R=36,P=[],I=[],folded=[],C=[];")
rep("""const wx=.103+.101*shoulder,wz=.056+.026*shoulder;
  for(let i=0;i<N;i++){const a=i/N*Math.PI*2,c=Math.cos(a),q=Math.sin(a),phase=a*7+Math.sin(t*8)*1.9+t*3;
   // Stronger near gathered bottom and distinct diagonal creases across black core.
   const crease=Math.pow(.5+.5*Math.sin(phase),7),crease2=Math.pow(.5+.5*Math.sin(a*15-t*17),8);const ridge=.003+.009*crease*active+.006*crease2*active+.013*foot*Math.pow(.5+.5*Math.sin(a*11+t*7),4);
   const X=(wx+ridge)*Math.sign(c)*Math.pow(Math.abs(c),.30);
   const Z=(wz+ridge)*Math.sign(q)*Math.pow(Math.abs(q),.30)+.018*foot;""",
"""const wx=.110+.073*shoulder,wz=.051+.012*shoulder;
  for(let i=0;i<N;i++){
   // Four straight face spans meeting at subtly softened corners. Uniform
   // samples across each face instead of a round inflated superellipse.
   const f=i*4/N,side=Math.floor(f),p=2*(f-side)-1,a=i/N*Math.PI*2;
   let c,q;if(side===0){c=1;q=p;}else if(side===1){c=-p;q=1;}else if(side===2){c=-1;q=-p;}else{c=p;q=-1;}
   const corner=.99-.02*Math.pow(Math.abs(p),8);
   const front=side===1||side===3,u=(c+1)/2;
   // Taut film across the dark rectangular face; diagonal tension lines
   // converge near the gathered lower edge rather than regular radial waves.
   const diagonal=front?Math.max(Math.exp(-Math.pow((u-.17-.63*t)/.035,2)),Math.exp(-Math.pow((u-.84+.53*t)/.045,2)),.67*Math.exp(-Math.pow((u-.51-.28*t)/.035,2))):0;
   const crease=front?diagonal:Math.pow(.5+.5*Math.sin(a*7+t*9),8);
   const crease2=Math.pow(.5+.5*Math.sin(a*13-t*13),9)*(.28+.72*foot);
   const ridge=.0015+.011*crease*active+.004*crease2*active+.016*foot*Math.pow(.5+.5*Math.sin(a*9+t*6),4);
   const X=(wx+ridge)*c*corner;
   const Z=(wz+ridge)*q*corner+.014*foot;""")
rep("const thick=Math.min(1,crease*.67+crease2*.42+foot*.75),col=.84+.16*thick;C.push(col,col,1,.48+.52*thick);",
"""const thick=Math.min(1,crease*.83+crease2*.36+foot*.83),col=.77+.23*thick;
   // Clear taut face still shows the opaque object, overlapping folds thicken naturally.
   C.push(col,col,1,.31+.69*thick);""")
# Avoid changing prior optical profile material settings; all changes via local geometry and existing texture.
assert s.count("const windowVases123=[];")==1 and s.count("function updateCurtain551()")==1
for keep in ["windowRing421(0,1.65,1.368,.82","const restVeilBounds91=","const curtainRail123=","function windowAction135(","sashParts342.push(...scene.children.slice(start815))","const roomOptics132=","const bagCore123=rounded(-1.087,1.063,-2.794,.355,.276,.112"]:
 assert keep in s,keep
pathlib.Path(a.output).write_bytes(s.encode())
print("stage77 input",hashlib.sha256(raw).hexdigest(),"output",hashlib.sha256(s.encode()).hexdigest())
