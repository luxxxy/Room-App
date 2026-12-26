"""Stage15: use real three-pane aperture for GI and shadowed sky sources."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='550ba8defbef805a3b44e2080f28751dcbf749b2b2f60b6ef38bafacf2d88b07'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:14','version:"9.1-dev",stage:15')
rep("'grouped-geometry91-stage14-plain-reflectance|'","'grouped-geometry91-stage15-three-pane-aperture|'")
rep('JSON.stringify([nx313,ny313,nz313,patches334,...','JSON.stringify([nx313,ny313,nz313,patches334,"panes95",...')
rep('zmin<-3.2||zmax>3.1','zmin<-3.28||zmax>3.1')
# Actual authored clear glazing widths are .682 x 1.346, inset a few mm
# conservatively to .67 x 1.33. Sample each pane uniformly with identical PDF.
rep('function visible321(o,w){','''function windowSample95(u,v){const t=Math.min(2.999999999,Math.max(0,3*u)),i=Math.floor(t);return [(i-1)*.88+(t-i-.5)*.67,.985+Math.max(0,Math.min(1,v))*1.33,-3.04];}
function windowContains95(h){return h[1]>.985&&h[1]<2.315&&(Math.abs(h[0])<.335||Math.abs(Math.abs(h[0])-.88)<.335);}
// Check the actual exterior grille, not only the mathematical aperture plane.
function windowVisible95(o,w){const dz=o[2]-w[2];if(dz<=.015)return visible321(o,w);const q=w.map((v,k)=>v+(v-o[k])*(.19/dz));return visible321(o,q);}
function visible321(o,w){''')
rep('${visible321.toString()} ${fabricTransmission831.toString()} ${transmission350.toString()} ${sphere318.toString()}','${visible321.toString()} ${windowSample95.toString()} ${windowContains95.toString()} ${windowVisible95.toString()} ${fabricTransmission831.toString()} ${transmission350.toString()} ${sphere318.toString()}')
rep('${trace317.toString()} ${direction317.toString()} ${visible321.toString()}\n','${trace317.toString()} ${direction317.toString()} ${visible321.toString()} ${windowContains95.toString()}\n')
rep('Math.abs(h[0])<1.04&&h[1]>1.13&&h[1]<2.15','windowContains95(h)',4)
rep('[(rand317()-.5)*2.08,1.13+rand317()*1.02,-3.04]','windowSample95(rand317(),rand317())',2)
rep('2.1216','2.6733',6)
rep('&&visible321(o,w)){const pdfSky373=','&&windowVisible95(o,w)){const pdfSky373=',2)
rep('const g=Math.max(0,Math.min(1,transmission350(prevNEE373.o,h)||0))*pdfBounce','const g=Number(windowVisible95(prevNEE373.o,h))*Math.max(0,Math.min(1,transmission350(prevNEE373.o,h)||0))*pdfBounce',2)
# Actual three-pane center samples, extending to grille for visibility.
rep('[(a-1)*.68,1.30+b*.34,-3.015]','[(a-1)*.88,1.15+b*.50,-3.225]',2)
# Near-field analytic clipped solid angle of the real three panes;
# far field 2x2 Gauss quadrature per pane removes expensive trig in most room pixels.
rep('float roomWindowForm91(vec3 p,vec3 n){\n if(p.z < -3.0401)return 0.0;\n p.z=max(p.z,-3.035);','float roomWindowRect95(vec3 p,vec3 n,float center){')
rep('v[0]=vec3(-1.04,1.13,-3.04)-p;\n v[1]=vec3(-1.04,2.15,-3.04)-p;\n v[2]=vec3( 1.04,2.15,-3.04)-p;\n v[3]=vec3( 1.04,1.13,-3.04)-p;','''v[0]=vec3(center-.335,.985,-3.04)-p;
 v[1]=vec3(center-.335,2.315,-3.04)-p;
 v[2]=vec3(center+.335,2.315,-3.04)-p;
 v[3]=vec3(center+.335,.985,-3.04)-p;''')
rep('return clamp(dot(n,sum)*0.15915494309189535,0.0,1.0);\n}\n`;','''return clamp(dot(n,sum)*0.15915494309189535,0.0,1.0);
}
float roomWindowGauss95(vec3 p,vec3 n,float dz){
 float sum=0.0;
 for(int pane=0;pane<3;pane++)for(int j=0;j<2;j++)for(int i=0;i<2;i++){
  vec3 v=vec3((float(pane)-1.0)*.88+(float(i)*2.0-1.0)*.19341234,1.65+(float(j)*2.0-1.0)*.38393793,-3.04)-p;
  float r2=max(dot(v,v),.000001);
  sum+=max(dot(n,v),0.0)*dz/(r2*r2);
 }
 return clamp(sum*.070910854,0.0,1.0);
}
float roomWindowForm91(vec3 p,vec3 n){
 if(p.z < -3.0401)return 0.0;
 p.z=max(p.z,-3.035);float dz=p.z+3.04;
 if(dz>=1.50)return roomWindowGauss95(p,n,dz);
 float exact=clamp(roomWindowRect95(p,n,-.88)+roomWindowRect95(p,n,0.0)+roomWindowRect95(p,n,.88),0.0,1.0);
 if(dz<=1.15)return exact;
 return mix(exact,roomWindowGauss95(p,n,dz),smoothstep(1.15,1.50,dz));
}
`;''')
# Keep two shadow maps but put their emitters behind the actual aperture and
# grille, not inside the room ahead of both window and curtain.
rep("for(const x of [-.38,.38]){const l=new T.SpotLight(0xe8efff,0,7,Math.PI*.42,.65,2);l.position.set(x,1.85,-2.48);l.target.position.set(x,.85,.7);l.castShadow=false;l.shadow.mapSize.set(1024,1024);l.shadow.camera.near=.08;", "for(const x of [-.88,.88]){const l=new T.SpotLight(0xe8efff,0,7,Math.PI*.42,.65,2);l.position.set(x,1.65,-3.27);l.target.position.set(x*.35,.85,.7);l.castShadow=false;l.shadow.mapSize.set(1024,1024);l.shadow.camera.near=.025;")
rep('const transfer90=.35*windowFill266.intensity;','const transfer90=windowFill266.intensity;')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
