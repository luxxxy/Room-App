"""Pack solar irradiance into the existing half-float direction atlas so GLES fragment sampler use remains at the WebView 16-unit limit."""
import hashlib,sys
from pathlib import Path
src=Path(sys.argv[1]);out=Path(sys.argv[2]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='5c8a2993a7d5bf814ac5ca30e386a546de57fbdab70890f274c2b2fdf85bbb85'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:45','version:"9.1-dev",stage:46')
rep('grouped-geometry91-stage45-motion-worker-renderopt|','grouped-geometry91-stage46-packed-solar-mobile|')
rep('''const solarTex118=new T.DataTexture(new Uint16Array(1600),8,50,T.RGBAFormat,T.HalfFloatType);
solarTex118.type=T.HalfFloatType;solarTex118.format=T.RGBAFormat;
solarTex118.minFilter=solarTex118.magFilter=T.LinearFilter;
solarTex118.needsUpdate=true;''','''// Keep the CPU solar field, but no separate sampler on the GPU. The
// independently traced solar field is stored below the directional atlas.
// Preserve the exact existing direction-array length and cache schema.
const solarTex118={image:{data:new Uint16Array(1600)}};
function uploadSolar118(){
 const data=solarTex118.image.data,offset=nx313*ny313*nz313*4,stride=nx313*4;
 for(let y=0;y<50;y++)dirPacked346.set(data.subarray(y*32,y*32+32),offset+y*stride);
 dirTex346.needsUpdate=true;
}''')
rep('solarTex118.needsUpdate=true;','uploadSolar118();',2)
rep('const dirData346=new Uint16Array(nx313*ny313*nz313*4);const dirTex346=new T.DataTexture(dirData346,nx313,ny313*nz313,T.RGBAFormat,T.HalfFloatType);','const dirRows346=ny313*nz313+50,dirPacked346=new Uint16Array(nx313*dirRows346*4),dirData346=dirPacked346.subarray(0,nx313*ny313*nz313*4);const dirTex346=new T.DataTexture(dirPacked346,nx313,dirRows346,T.RGBAFormat,T.HalfFloatType);')
rep('shader.uniforms.solarTex118={value:solarTex118};','')
rep('uniform sampler2D solarTex118; uniform vec3 solarFlux118;','uniform vec3 solarFlux118;')
rep('vec4 momentSample831=mix(texture2D(dirTex346,tex313),texture2D(dirTex346,vec2(tex313.x,(uv313.y+0.5+${ny313.toFixed(1)}*min(slice313+1.0,${(nz313-1).toFixed(1)}))/${(ny313*nz313).toFixed(1)})),fract(uv313.z));','vec4 momentSample831=mix(texture2D(dirTex346,vec2(tex313.x,tex313.y*${(ny313*nz313).toFixed(1)}/${dirRows346.toFixed(1)})),texture2D(dirTex346,vec2(tex313.x,(uv313.y+0.5+${ny313.toFixed(1)}*min(slice313+1.0,${(nz313-1).toFixed(1)}))/${dirRows346.toFixed(1)})),fract(uv313.z));')
rep('vec4 secondary91=mix(texture2D(dirTex346,backTex316),texture2D(dirTex346,vec2(backTex316.x,(backUV316.y+0.5+${ny313.toFixed(1)}*min(backSlice316+1.0,${(nz313-1).toFixed(1)}))/${(ny313*nz313).toFixed(1)})),fract(backUV316.z));','vec4 secondary91=mix(texture2D(dirTex346,vec2(backTex316.x,backTex316.y*${(ny313*nz313).toFixed(1)}/${dirRows346.toFixed(1)})),texture2D(dirTex346,vec2(backTex316.x,(backUV316.y+0.5+${ny313.toFixed(1)}*min(backSlice316+1.0,${(nz313-1).toFixed(1)}))/${dirRows346.toFixed(1)})),fract(backUV316.z));')
rep('float sunSlice118=floor(sunGrid118.z);vec2 sunUV118=vec2((sunGrid118.x+0.5)/8.0,(sunGrid118.y+0.5+5.0*sunSlice118)/50.0);','float sunSlice118=floor(sunGrid118.z);vec2 sunUV118=vec2((sunGrid118.x+0.5)/${nx313.toFixed(1)},(${(ny313*nz313).toFixed(1)}+sunGrid118.y+0.5+5.0*sunSlice118)/${dirRows346.toFixed(1)});')
rep('vec4 sunBounce118=mix(texture2D(solarTex118,sunUV118),texture2D(solarTex118,vec2(sunUV118.x,(sunGrid118.y+0.5+5.0*min(9.0,sunSlice118+1.0))/50.0)),fract(sunGrid118.z));','vec4 sunBounce118=mix(texture2D(dirTex346,sunUV118),texture2D(dirTex346,vec2(sunUV118.x,(${(ny313*nz313).toFixed(1)}+sunGrid118.y+0.5+5.0*min(9.0,sunSlice118+1.0))/${dirRows346.toFixed(1)})),fract(sunGrid118.z));')
# Explicit shader program key for modified layout.
rep("|room91-aperture-support-stable-worldcontact108-shelter111-dynamic114'","|room91-aperture-support-stable-worldcontact108-shelter111-dynamic114-packedSolar120'")
assert 'uniform sampler2D solarTex118' not in s and 'texture2D(solarTex118,' not in s
out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
