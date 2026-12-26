"""Equivalent fragment-shader work elimination, no scene/source/quality changes.

Inactive solar, lamp, TV, and absent fallback contributions skip their reads;
contact AO uses one hemisphere's two bilinear slices when the opposite sign
weight is <= 1e-5 of total (maximum AO visibility difference <= 1e-5);
flat HDR postprocess pixels skip the extra blend reads when its exact weight=0.
"""
from pathlib import Path
import hashlib,sys
s=Path(sys.argv[1]).read_text()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep(''' vec3 plus=mix(texture2D(contactTex108,a).rgb,texture2D(contactTex108,b).rgb,f);
 vec3 minus=mix(texture2D(contactTex108,a+vec2(.25,0.0)).rgb,texture2D(contactTex108,b+vec2(.25,0.0)).rgb,f);
 vec3 na=abs(n);float vis=dot(na,mix(minus,plus,step(vec3(0.0),n)))/max(.00001,na.x+na.y+na.z);''',''' vec3 na=abs(n);float sum119=na.x+na.y+na.z;float vis;
 // All contributing signs agree on flat/single-octant receivers. Tiny
 // opposite-axis weights from inverse view transforms can be discarded
 // with a bounded <=1e-5 visibility error for [0,1] contact atlas texels.
 float negative119=dot(max(-n,vec3(0.0)),vec3(1.0));
 float positive119=dot(max(n,vec3(0.0)),vec3(1.0));
 if(min(negative119,positive119)<=sum119*0.00001){
  vec2 offset119=vec2(negative119>positive119?.25:0.0,0.0);
  vec3 v119=mix(texture2D(contactTex108,a+offset119).rgb,texture2D(contactTex108,b+offset119).rgb,f);
  vis=dot(na,v119)/max(.00001,sum119);
 }else{
  vec3 plus=mix(texture2D(contactTex108,a).rgb,texture2D(contactTex108,b).rgb,f);
  vec3 minus=mix(texture2D(contactTex108,a+vec2(.25,0.0)).rgb,texture2D(contactTex108,b+vec2(.25,0.0)).rgb,f);
  vis=dot(na,mix(minus,plus,step(vec3(0.0),n)))/max(.00001,sum119);
 }''')
rep('vec3 sunGrid118=clamp(','// A zero-flux source contributes nothing; do not sample its field.\nif(any(notEqual(solarFlux118,vec3(0.0)))){\nvec3 sunGrid118=clamp(')
rep('reflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*solarFlux118*min(vec3(0.31831),sunBounce118.rgb*facing118)*contact312*escape111;','reflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*solarFlux118*min(vec3(0.31831),sunBounce118.rgb*facing118)*contact312*escape111;\n}')
rep('''vec3 du334=clamp(''','''// Exact uniform gates: tiny positive crossfade values still contribute.
// A fully ready active source does not need its fallback visibility field;
// an inactive source or zero-ready source does not need its GI texture.
bool lampActive119=roomLamp281!=0.0;
bool tvActive119=roomTV330!=0.0;
bool lampFallback119=lampActive119&&lampReady374!=1.0;
bool tvFallback119=tvActive119&&tvReady840!=1.0;
bool lampAtlas119=lampActive119&&lampReady374!=0.0;
bool tvAtlas119=tvActive119&&tvReady840!=0.0;
vec4 dv334=vec4(0.0);
if(lampFallback119||tvFallback119){
vec3 du334=clamp(''')
rep('vec4 dv334=mix(texture2D(dynamic334,dt334),','dv334=mix(texture2D(dynamic334,dt334),')
rep('''dv334=clamp(dv334,0.0,1.0);
float dynamicContact332=mix(0.55,1.0,corner416);''','''dv334=clamp(dv334,0.0,1.0);
}
float dynamicContact332=mix(0.55,1.0,corner416);
float lampBounce330=0.0,tvBounce330=0.0,tvRef333=0.0;
if(lampFallback119){''')
rep('float lampBounce330=dynamicContact332*','lampBounce330=dynamicContact332*')
rep('vec3 tvDelta330=roomPos281-vec3(2.37,1.78,0.02);','}\nif(tvFallback119){\nvec3 tvDelta330=roomPos281-vec3(2.37,1.78,0.02);')
rep('float tvBounce330=0.095*','tvBounce330=0.095*')
rep('float tvRef333=0.035*','tvRef333=0.035*')
rep('''vec3 lp374=clamp(''','''}
vec3 lb374=vec3(0.0),tvGI376=vec3(0.0);
float lampConfidence820=0.0,tvConfidence820=0.0;
if(lampAtlas119||tvAtlas119){
vec3 lp374=clamp(''')
rep('vec4 lb374Sample6=mix(texture2D(lampTex374,lt374),','if(lampAtlas119){\nvec4 lb374Sample6=mix(texture2D(lampTex374,lt374),')
rep('vec3 lb374=max(lb374Sample6.rgb,vec3(0.0))/max(lb374Sample6.a,0.25);','lb374=max(lb374Sample6.rgb,vec3(0.0))/max(lb374Sample6.a,0.25);')
rep('float lampConfidence820=smoothstep(0.05,0.65,lb374Sample6.a);','lampConfidence820=smoothstep(0.05,0.65,lb374Sample6.a);\n}\nif(tvAtlas119){')
rep('vec3 tvGI376=max(tvGI376Sample6.rgb,vec3(0.0))/max(tvGI376Sample6.a,0.25);','tvGI376=max(tvGI376Sample6.rgb,vec3(0.0))/max(tvGI376Sample6.a,0.25);')
rep('float tvConfidence820=smoothstep(0.05,0.65,tvGI376Sample6.a);','tvConfidence820=smoothstep(0.05,0.65,tvGI376Sample6.a);\n}\n}')
# Skip additional HDR two-read directional blend only when its effect is
# exactly zero. The same tone mapping, detail, alpha, and blend otherwise.
rep('''vec3 blend=.5*(texture2D(scene840,uv840+axis*.65).rgb+texture2D(scene840,uv840-axis*.65).rgb);
vec3 localMin=min(c.rgb,min(min(n,s),min(e,w))),localMax=max(c.rgb,max(max(n,s),max(e,w)));
vec3 detail=clamp(c.rgb+.08*(c.rgb-.25*(n+s+e+w)),localMin,localMax);
gl_FragColor=vec4(mix(detail,blend,.70*edge*smoothstep(.0005,.008,lenG)),c.a);''','''vec3 localMin=min(c.rgb,min(min(n,s),min(e,w))),localMax=max(c.rgb,max(max(n,s),max(e,w)));
vec3 detail=clamp(c.rgb+.08*(c.rgb-.25*(n+s+e+w)),localMin,localMax);
float weight119=.70*edge*smoothstep(.0005,.008,lenG);
vec3 out119=detail;
if(weight119!=0.0){
 vec3 blend=.5*(texture2D(scene840,uv840+axis*.65).rgb+texture2D(scene840,uv840-axis*.65).rgb);
 out119=mix(detail,blend,weight119);
}
gl_FragColor=vec4(out119,c.a);''')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
