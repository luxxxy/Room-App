"""Stage18: calibrated shadowed daylight and per-fragment aperture/cloth transmission."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='d85fb334b1886da9340f39149a4e32c52b57c259f2674b15c52289e0772c7fc2'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:17','version:"9.1-dev",stage:18')
# Measured stage14: lamp-only direct mean .0604, noon direct .0054,
# rack daylight shadow peak .00392 (none above .008); strengthen the
# physically positioned sources, not ambient or exposure. Reduce the coarse
# direct window term to avoid paying for it twice. Keep true indirect bounce.
rep('day.intensity=.64*d*sun361;day.color.copy(solarTint371);','day.intensity=1.30*d*sun361;day.color.copy(solarTint371);')
rep('(.32/windowDiffuse309.length)*diffuseDay831','(2.40/windowDiffuse309.length)*diffuseDay831')
rep('min(irradiance312*0.62,0.95)','min(irradiance312*0.38,0.68)')
# Per-fragment exact aperture eligibility plus direction-dependent mean fabric
# transmittance. This is separate from opaque-object shadow maps and from GI.
rep('const roomWindowGLSL91=`','''const realVeilBounds98=new T.Box3();
const directVeil98={rect:{value:new T.Vector4(-1.42,.9,1.42,2.64)},z:{value:-2.49},opacity:{value:0},gather:{value:1}};
function updateDirectVeil98(){cloth.updateWorldMatrix(true,false);realVeilBounds98.copy(restVeilBounds91).applyMatrix4(cloth.matrixWorld);directVeil98.rect.value.set(realVeilBounds98.min.x,realVeilBounds98.min.y,realVeilBounds98.max.x,realVeilBounds98.max.y);directVeil98.z.value=(realVeilBounds98.min.z+realVeilBounds98.max.z)*.5;directVeil98.opacity.value=curtain.opacity;directVeil98.gather.value=Math.min(3,1/Math.max(.23,Math.abs(cloth.scale.x)));}
const roomWindowGLSL91=`
uniform vec4 veilRect98;
uniform float veilPlane98,veilOpacity98,veilGather98;
float roomDirectTransmission98(vec3 p,vec3 towardSource){
 // Exterior-facing fixtures themselves must still be illuminated normally.
 if(p.z<=-3.039||towardSource.z>=-.0001)return 1.0;
 float t=(-3.04-p.z)/towardSource.z;
 vec2 h=p.xy+towardSource.xy*t;
 float xgap=max(.335-abs(h.x),.335-abs(abs(h.x)-.88));
 float inside=smoothstep(0.0,.008,xgap)*smoothstep(0.0,.008,.665-abs(h.y-1.65));
 if(inside<=0.0001)return 0.0;
 if(p.z<=veilPlane98||veilOpacity98<=0.0001)return inside;
 float v=(veilPlane98-p.z)/towardSource.z;
 if(v<=0.0||v>=t)return inside;
 vec2 q=p.xy+towardSource.xy*v;
 vec2 nearMin=q-veilRect98.xy,nearMax=veilRect98.zw-q;
 float margin=min(min(nearMin.x,nearMin.y),min(nearMax.x,nearMax.y));
 float veilCoverage=smoothstep(-.012,.012,margin);
 float absorption=min(.95,max(0.0,veilOpacity98*.55))*(1.0-.18);
 float transmission=pow(1.0-absorption,veilGather98/max(.25,abs(towardSource.z)));
 return inside*mix(1.0,transmission,veilCoverage);
}
''')
# Only override the actual direct sunlight/sky slots. World-space spot
# origin distinguishes external window emitters from the interior TV/clock.
rep('shader.uniforms.visibility313={value:visibility313};','''shader.uniforms.veilRect98=directVeil98.rect;shader.uniforms.veilPlane98=directVeil98.z;shader.uniforms.veilOpacity98=directVeil98.opacity;shader.uniforms.veilGather98=directVeil98.gather;
 shader.uniforms.visibility313={value:visibility313};''')
rep("'+shader.fragmentShader;shader.fragmentShader=shader.fragmentShader.replace('#include <lights_fragment_end>',", """'+shader.fragmentShader;
 const directChunk98=T.ShaderChunk.lights_fragment_begin.replace('getSpotLightInfo( spotLight, geometryPosition, directLight );',`getSpotLightInfo( spotLight, geometryPosition, directLight );
 {vec3 sourceWorld98=cameraPosition+ (vec4(spotLight.position,0.0)*viewMatrix).xyz;
 if(sourceWorld98.z < -3.21 && directLight.visible)directLight.color*=roomDirectTransmission98(roomPos281,inverseTransformDirection(directLight.direction,viewMatrix));}`)
 .replace('getDirectionalLightInfo( directionalLight, directLight );',`getDirectionalLightInfo( directionalLight, directLight );
 {vec3 worldDirection98=inverseTransformDirection(directLight.direction,viewMatrix);
 if(worldDirection98.z<-.0001 && directLight.visible)directLight.color*=roomDirectTransmission98(roomPos281,worldDirection98);}`);
 shader.fragmentShader=shader.fragmentShader.replace('#include <lights_fragment_begin>',directChunk98);
 shader.fragmentShader=shader.fragmentShader.replace('#include <lights_fragment_end>',""")
# Update shared state through the existing actual lamp/sun controller.
rep('lightingBase303(dt,initial);\n const d=','lightingBase303(dt,initial);\n updateDirectVeil98();\n const d=')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
