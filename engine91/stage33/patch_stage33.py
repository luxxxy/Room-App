"""Bound the non-local ambient fallback with true geometry directional escape.
Actual stage32 analysis: sheltered wall indirect irradiance drops 87–89%
when uniform hemisphere/environment lights are removed, while ray-derived
GI is already much lower behind the wardrobe than on its exposed same wall.
Do not change real sun, lamp, or true bounced GI source weights.
"""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='928580d54c6066678319bab4d93999cfd76cac43777c3eb2a5e6010dead7fc02'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:32','version:"9.1-dev",stage:33')
rep('grouped-geometry91-stage32-furniture-reference|','grouped-geometry91-stage33-directional-shelter|')
# Keep near-contact RGB in the first two atlas tiles. The next two tiles
# store six long-range directional escape estimates, sampled by receiver
# normal. One closest-hit BVH query produces BOTH estimates.
rep('hi:[2.5,2.65,2.86],radius:.22};','hi:[2.5,2.65,2.86],radius:.22,reach:.65};')
rep('contactSpec108.nz*8);contactData108.fill(255);','contactSpec108.nz*16);contactData108.fill(255);')
rep('contactData108,contactSpec108.nx*2,contactSpec108.ny*contactSpec108.nz','contactData108,contactSpec108.nx*4,contactSpec108.ny*contactSpec108.nz')
rep('const contactStrength108={value:0};let contactKey108=null;','const contactStrength108={value:0},shelterReady111={value:0};let contactKey108=null;')
rep('const goal=gfx610.horizonAO&&contactKey108===contactState108(geometry)?.68:0;\n contactStrength108.value=goal;', 'const valid=contactKey108===contactState108(geometry);\n const goal=gfx610.horizonAO&&valid?.68:0;\n contactStrength108.value=goal;shelterReady111.value=valid?1:0;')
rep('contactData108.set(next);contactTex108.needsUpdate=true;contactKey108=key;','contactData108.set(next);contactTex108.needsUpdate=true;contactKey108=key;shelterReady111.value=key===contactState108()?1:0;')
rep('strength:contactStrength108.value,bytes:contactData108.byteLength','strength:contactStrength108.value,shelterReady:shelterReady111.value,bytes:contactData108.byteLength')
rep('const {nx,ny,nz,lo,hi,radius,quality}=spec,N=nx*ny*nz;','const {nx,ny,nz,lo,hi,radius,quality}=spec,N=nx*ny*nz,reach=Math.max(radius,spec.reach||.65);')
rep('Math.min(px,qx,rx)-radius','Math.min(px,qx,rx)-reach');rep('Math.max(px,qx,rx)+radius','Math.max(px,qx,rx)+reach');rep('Math.min(py,qy,ry)-radius','Math.min(py,qy,ry)-reach');rep('Math.max(py,qy,ry)+radius','Math.max(py,qy,ry)+reach');rep('Math.min(pz,qz,rz)-radius','Math.min(pz,qz,rz)-reach');rep('Math.max(pz,qz,rz)+radius','Math.max(pz,qz,rz)+reach')
rep('const result=new Uint8Array(N*8);result.fill(255);','const result=new Uint8Array(N*16);result.fill(255);')
rep('const sums=new Float64Array(6),p=[0,0,0];','const sums=new Float64Array(6),wideSums111=new Float64Array(6),p=[0,0,0];')
rep('count++;sums.fill(0);','count++;sums.fill(0);wideSums111.fill(0);')
rep('''     const hit=ray(p,dirs[j],radius,2);rays++;
     if(typeof hit!=='number'||!(hit>0&&hit<radius))continue;
     blocked++;
     const u=Math.max(0,Math.min(1,(hit-.012)/(radius-.012))),loss=1-u*u*(3-2*u);
     for(let k=0;k<6;k++)sums[k]+=loss*basis[j][k];''','''     const hit=ray(p,dirs[j],reach,2);rays++;
     if(typeof hit!=='number'||!(hit>0&&hit<reach))continue;
     const w=Math.max(0,Math.min(1,(hit-.35)/Math.max(.001,reach-.35))),wideLoss111=1-w*w*(3-2*w);
     for(let k=0;k<6;k++)wideSums111[k]+=wideLoss111*basis[j][k];
     if(hit>=radius)continue;
     blocked++;
     const u=Math.max(0,Math.min(1,(hit-.012)/(radius-.012))),loss=1-u*u*(3-2*u);
     for(let k=0;k<6;k++)sums[k]+=loss*basis[j][k];''')
rep('''    const i=4*(x+nx*2*(y+ny*z)),j=i+nx*4;
    for(let k=0;k<3;k++){result[i+k]=Math.round(255*Math.max(0,1-sums[k]/norm[k]));result[j+k]=Math.round(255*Math.max(0,1-sums[k+3]/norm[k+3]));}''','''    const i=4*(x+nx*4*(y+ny*z)),j=i+nx*4,a=j+nx*4,b=a+nx*4;
    for(let k=0;k<3;k++){result[i+k]=Math.round(255*Math.max(0,1-sums[k]/norm[k]));result[j+k]=Math.round(255*Math.max(0,1-sums[k+3]/norm[k+3]));result[a+k]=Math.round(255*Math.max(0,1-wideSums111[k]/norm[k]));result[b+k]=Math.round(255*Math.max(0,1-wideSums111[k+3]/norm[k+3]));}''')
rep('shader.uniforms.contactStrength108=contactStrength108;','shader.uniforms.contactStrength108=contactStrength108;shader.uniforms.shelterReady111=shelterReady111;')
rep('uniform float contactStrength108;\nfloat worldContact108','''uniform float contactStrength108;
uniform float shelterReady111;
// Geometry-based directional escape, independent of optional contact AO.
// Offset just 5 cm into the real receiving hemisphere, not the coarse GI
// probe offset (~16 cm), to stay inside the actual rear-cabinet gap.
float worldEscape111(vec3 p,vec3 n){
 if(shelterReady111<0.5)return 1.0;
 vec3 q=p+n*.050;
 vec3 u=(q-vec3(-2.5,0.0,-3.04))/vec3(5.0,2.65,5.9);
 if(any(lessThan(u,vec3(-.03)))||any(greaterThan(u,vec3(1.03))))return 1.0;
 vec3 g=clamp(u,0.0,1.0)*vec3(50.0,27.0,60.0);float z=floor(g.z),zz=min(60.0,z+1.0),f=fract(g.z);
 vec2 a=vec2((g.x+.5)/204.0+.5,(g.y+.5+z*28.0)/1708.0),b=vec2(a.x,(g.y+.5+zz*28.0)/1708.0);
 vec3 na=abs(n);float vis;
 // A flat axis-aligned wall only needs two atlas reads.
 if(max(na.x,max(na.y,na.z))>0.999){float signAxis=na.x>.999?n.x:na.y>.999?n.y:n.z;vec2 offset=vec2(signAxis<0.0?.25:0.0,0.0);vec3 v=mix(texture2D(contactTex108,a+offset).rgb,texture2D(contactTex108,b+offset).rgb,f);vis=dot(na,v)/max(.00001,na.x+na.y+na.z);}
 else {vec3 plus=mix(texture2D(contactTex108,a).rgb,texture2D(contactTex108,b).rgb,f),minus=mix(texture2D(contactTex108,a+vec2(.25,0.0)).rgb,texture2D(contactTex108,b+vec2(.25,0.0)).rgb,f);vis=dot(na,mix(minus,plus,step(vec3(0.0),n)))/max(.00001,na.x+na.y+na.z);}
 return clamp(vis,0.0,1.0);
}
float worldContact108''')
rep('(g.x+.5)/102.0,(g.y+.5+z*28.0)/1708.0','(g.x+.5)/204.0,(g.y+.5+z*28.0)/1708.0')
rep('texture2D(contactTex108,a+vec2(.5,0.0)).rgb,texture2D(contactTex108,b+vec2(.5,0.0)).rgb','texture2D(contactTex108,a+vec2(.25,0.0)).rgb,texture2D(contactTex108,b+vec2(.25,0.0)).rgb')
# This is the demonstrated culprit: uniform Three irradiance prior to
# actual bounced atlas contributions. Apply a geometry-dependent visibility
# factor here, never to real direct sources or the traced bounce itself.
rep('vec3 wn312=normalize(inverseTransformDirection(nonPerturbedNormal,viewMatrix));\nif(roomDay281>0.008){','''vec3 wn312=normalize(inverseTransformDirection(nonPerturbedNormal,viewMatrix));
float escape111=worldEscape111(roomPos281,wn312);
// Physical solid-angle accessibility limits the uniform, visibility-free
// ambient/environment fallback. Actual traced GI terms below are preserved.
reflectedLight.indirectDiffuse*=escape111;
if(roomDay281>0.008){''')
rep('bounce312*mix(0.65,min(0.65,0.18*','bounce312*escape111*mix(0.65,min(0.65,0.18*')
rep('mix(vec3(lampBounce330),lb374*0.72','mix(vec3(lampBounce330*escape111),lb374*0.72')
rep('mix(vec3(tvBounce330+tvRef333),tvGI376*0.65','mix(vec3((tvBounce330+tvRef333)*escape111),tvGI376*0.65')
rep("priorKey+'|room91-aperture-support-stable-worldcontact108'","priorKey+'|room91-aperture-support-stable-worldcontact108-shelter111'")
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
