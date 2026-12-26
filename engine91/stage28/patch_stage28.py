"""Stage28: replace broken full-screen AO with geometry-linked directional contact transport."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='02a61562abd98ead7edd4b06b5697e706504db41a2883cd5615dd5773ded72b8'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:27','version:"9.1-dev",stage:28')
rep('grouped-geometry91-stage27-photo-furniture|','grouped-geometry91-stage28-world-contact|')
rep('gfx610.giAtlas,Number(gfx610.giAdaptiveSampling)].join', 'gfx610.giAtlas,Number(gfx610.giAdaptiveSampling),gfx610.horizonSteps].join')
# One packed 2D texture, two horizontal halves for +XYZ and -XYZ.
rep('const atlas313=new Uint16Array(nx313*ny313*nz313*4);','''const contactSpec108={nx:51,ny:28,nz:61,lo:[-2.5,0,-3.04],hi:[2.5,2.65,2.86],radius:.22};
const contactData108=new Uint8Array(contactSpec108.nx*contactSpec108.ny*contactSpec108.nz*8);contactData108.fill(255);
const contactTex108=new T.DataTexture(contactData108,contactSpec108.nx*2,contactSpec108.ny*contactSpec108.nz,T.RGBAFormat,T.UnsignedByteType);contactTex108.minFilter=contactTex108.magFilter=T.LinearFilter;contactTex108.needsUpdate=true;
const contactStrength108={value:0};let contactKey108=null;
function contactState108(geometry=state348()){return geometry+'|'+(gfx610.horizonSteps===3?3:2);}
function applyContact108(next,key){
 if(!(next instanceof Uint8Array)||next.length!==contactData108.length)throw Error('World contact atlas size');
 contactData108.set(next);contactTex108.needsUpdate=true;contactKey108=key;
}
function updateContact108(geometry=state348()){
 // Stale AO cannot leave a stationary shadow after the geometry moves.
 const goal=gfx610.horizonAO&&contactKey108===contactState108(geometry)?.68:0;
 contactStrength108.value=goal;
}
window.roomContact108=()=>({key:contactKey108,valid:contactKey108===contactState108(),strength:contactStrength108.value,bytes:contactData108.byteLength,grid:[contactSpec108.nx,contactSpec108.ny,contactSpec108.nz],stats:window.roomContactStats108??null});
const atlas313=new Uint16Array(nx313*ny313*nz313*4);''')
# Exact complete transport cache includes the new geometry-derived field.
rep("['signature','atlas','dir','lamp','tv','dynamic','closed','open']","['signature','atlas','dir','lamp','tv','dynamic','closed','open','contact']")
rep("fields=complete91?['atlas','dir','lamp','tv','dynamic','closed','open']","fields=complete91?['atlas','dir','lamp','tv','dynamic','closed','open','contact']")
rep("atlas313.byteLength/4,atlas313.byteLength/4]:day?", "atlas313.byteLength/4,atlas313.byteLength/4,contactData108.byteLength]:day?")
rep("closed=giDecode91(entry,'closed',atlas313.byteLength/4),open=giDecode91(entry,'open',atlas313.byteLength/4);","closed=giDecode91(entry,'closed',atlas313.byteLength/4),open=giDecode91(entry,'open',atlas313.byteLength/4),contact=giDecode91(entry,'contact',contactData108.byteLength,false);")
rep("const now=performance.now();\n  blendTarget360={atlas,dir", "const now=performance.now();\n  applyContact108(contact,contactState108());\n  blendTarget360={atlas,dir")
rep("if(!signature)return fail('not a complete-state bake');","if(!signature)return fail('not a complete-state bake');\n if(contactKey108!==contactState108())return fail('missing or stale world contact atlas');")
rep("open:giEncode91(open)};","open:giEncode91(open),contact:giEncode91(contactData108)};")
# The packed ray tracer already finds nearest geometry. Mode 2 returns just
# distance, without touching or cloning material/texture data.
rep('if(best<0)return null;if(!shade)return true;','if(best<0)return null;if(!shade)return true;if(shade===2)return max;')
core=Path(__file__).with_name('contact-core.js').read_text()
rep('let transportPacket91=null;',core+'\nlet transportPacket91=null;')
# Ensure same state and quadrature for both worker and fallback.
rep('const appliedKey884=appliedKey91;','const appliedKey884=appliedKey91,contactSnapshot108=contactState108(),contactParams108={...contactSpec108,quality:gfx610.horizonSteps===3?3:2};let contactNext108=null;')
rep('if(appliedVisibility884===appliedKey884 && (!artificialSnapshot870','if(appliedVisibility884===appliedKey884 && contactKey108===contactSnapshot108 && (!artificialSnapshot870')
rep('window.roomVisibilityCache860={hit:hit860,bytes:geometry860?.byteLength||0};','if(contactKey108!==contactSnapshot108)hit860=false;\nwindow.roomVisibilityCache860={hit:hit860,bytes:geometry860?.byteLength||0};')
# Worker handles both existing visibility and world contact, reusing the last
# owned geometry transfer rather than copying the 80MB geometry a second time.
rep('const source=`self.onmessage=e=>{try{const {packet,nx313,ny313,nz313,patches334,veil350,veilZ350,cloth,curtain}=e.data;${makePackedRay91.toString()} const ray320=makePackedRay91(packet,null);','const source=`self.onmessage=async e=>{try{const {packet,nx313,ny313,nz313,patches334,veil350,veilZ350,cloth,curtain,contactParams108}=e.data;${makePackedRay91.toString()} ${computeContact108.toString()} const ray320=makePackedRay91(packet,null);')
rep('self.postMessage({next348,day349,open349},[next348.buffer,day349.buffer,open349.buffer]);','const started108=performance.now(),contact108=await computeContact108(packet,contactParams108,ray320,n=>self.postMessage({done:day349.length+n}));contact108.elapsedMs=Math.round(performance.now()-started108);self.postMessage({next348,day349,open349,contact108},[next348.buffer,day349.buffer,open349.buffer,contact108.result.buffer]);')
rep('worker.postMessage({packet,nx313,ny313,nz313,patches334,veil350:', 'window.roomLightingProgress800.total=day349.length+contactSpec108.nx*contactSpec108.ny*contactSpec108.nz;worker.postMessage({packet,nx313,ny313,nz313,patches334,contactParams108,veil350:')
rep('next348.set(result.next348);for(let i=0;i<day349.length;i++){','if(result.contact108?.result?.length!==contactData108.length)throw Error("World contact worker size");contactNext108=result.contact108.result;window.roomContactStats108={...result.contact108,result:undefined,worker:true};\n next348.set(result.next348);for(let i=0;i<day349.length;i++){')
rep('window.roomLightingProgress800.done=day349.length;return true;','window.roomLightingProgress800.done=window.roomLightingProgress800.total;return true;')
# Fallback exact ray traversal, cooperative slices. Prepare only if the
# already-verified worker did not furnish a field for this geometry.
rep('transportPacket91=null;\nif(!hit860&&geometry860', '''if(!contactNext108&&contactKey108!==contactSnapshot108){
 const packed=await getTransportPacket91(),ray=makePackedRay91(packed,null),started=performance.now();
 window.roomLightingProgress800.total=day349.length+contactSpec108.nx*contactSpec108.ny*contactSpec108.nz;
 const c=await computeContact108(packed,contactParams108,ray,n=>{window.roomLightingProgress800.done=day349.length+n;},()=>yield323());
 contactNext108=c.result;window.roomContactStats108={...c,result:undefined,worker:false,elapsedMs:Math.round(performance.now()-started)};
}
transportPacket91=null;
if(!hit860&&geometry860''')
rep('appliedVisibility884=appliedKey884;\ncurtainCache551=', 'if(contactNext108)applyContact108(contactNext108,contactSnapshot108);\nif(contactKey108!==contactSnapshot108)throw Error("World contact state mismatch");\nappliedVisibility884=appliedKey884;\ncurtainCache551=')
# Directional world-space contact from two stacked linear-sampled halves.
# Apply to indirect diffuse only, after baked transport and source bounce.
rep('shader.uniforms.veilRect98=directVeil98.rect;','shader.uniforms.contactTex108={value:contactTex108};shader.uniforms.contactStrength108=contactStrength108;shader.uniforms.veilRect98=directVeil98.rect;')
rep("shader.fragmentShader=roomWindowGLSL91+'varying vec3 roomPos281;",'''shader.fragmentShader=roomWindowGLSL91+`
uniform sampler2D contactTex108;
uniform float contactStrength108;
float worldContact108(vec3 p,vec3 n){
 if(contactStrength108<=0.0)return 1.0;
 vec3 q=p+n*.086;
 vec3 r=(q-vec3(-2.5,0.0,-3.04))/vec3(5.0,2.65,5.9);
 if(any(lessThan(r,vec3(-.03)))||any(greaterThan(r,vec3(1.03))))return 1.0;
 vec3 g=clamp(r,vec3(0.0),vec3(1.0))*vec3(50.0,27.0,60.0);
 float z=floor(g.z),zz=min(60.0,z+1.0),f=fract(g.z);
 vec2 a=vec2((g.x+.5)/102.0,(g.y+.5+z*28.0)/1708.0),b=vec2(a.x,(g.y+.5+zz*28.0)/1708.0);
 vec3 plus=mix(texture2D(contactTex108,a).rgb,texture2D(contactTex108,b).rgb,f);
 vec3 minus=mix(texture2D(contactTex108,a+vec2(.5,0.0)).rgb,texture2D(contactTex108,b+vec2(.5,0.0)).rgb,f);
 vec3 na=abs(n);float vis=dot(na,mix(minus,plus,step(vec3(0.0),n)))/max(.00001,na.x+na.y+na.z);
 return mix(1.0,clamp(vis,0.0,1.0),contactStrength108);
}
`+'varying vec3 roomPos281;''')
rep("\n`);};m.customProgramCacheKey=()=>priorKey+'|room91-aperture-support-stable';","\nreflectedLight.indirectDiffuse*=worldContact108(roomPos281,wn312);\n`);};m.customProgramCacheKey=()=>priorKey+'|room91-aperture-support-stable-worldcontact108';")
# Disable old screen-darkening draw entirely; existing real depth buffer
# still serves volumetric lighting independently. The same toggle now uses
# baked geometry-linked ambient visibility and is enabled by default.
rep('horizonAO:false,horizonSteps:2','horizonAO:true,horizonSteps:2')
rep("gfxControl610('horizonAO','Экранное контактное затенение')","gfxControl610('horizonAO','Геометрическое контактное затенение (GI)')")
rep("gfxControl610('horizonSteps','Качество контактного затенения'","gfxControl610('horizonSteps','Качество геометрического затенения'")
rep('if(horizonReady)measurePass894("ao",drawHorizon831);','',3)
rep('(!gfx610.horizonAO&&!volume365.visible)','(!volume365.visible)')
rep('(gfx610.horizonAO||(volume365.visible&&volumeInView551()))','(volume365.visible&&volumeInView551())')
# On every rendered frame, direct shadows and GI weights remain independently
# controlled. World AO is camera-invariant and shuts off if geometry is stale.
rep('lighting278(dt);update365(dt);','lighting278(dt);updateContact108(loop.shadowState352||state348());update365(dt);')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
