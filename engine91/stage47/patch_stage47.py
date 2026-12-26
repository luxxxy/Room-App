"""Pack all four half-float GI fields horizontally into one texture: direction, sun, lamp and TV.
No sampler or value loss; preserve CPU seed arrays and all source shaders.
"""
import hashlib,sys
from pathlib import Path
src=Path(sys.argv[1]);out=Path(sys.argv[2]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='38f8ec6c921531a48e405d1ff6fd6fa4aa23b42dc2f9e3fd501a9cc470e75104'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:46','version:"9.1-dev",stage:47')
rep('grouped-geometry91-stage46-packed-solar-mobile|','grouped-geometry91-stage47-packed-all-sources-mobile|')
# Solar upload reuses same packed texture; keep the original CPU field.
rep('''function uploadSolar118(){
 const data=solarTex118.image.data,offset=nx313*ny313*nz313*4,stride=nx313*4;
 for(let y=0;y<50;y++)dirPacked346.set(data.subarray(y*32,y*32+32),offset+y*stride);
 dirTex346.needsUpdate=true;
}''','''function uploadSolar118(){uploadPacked121(solarTex118.image.data,8,50,solarX121);}
''')
# Route writes from the existing direction field through a per-region uploader.
# Keep the real shader texture separate from the CPU update proxies.
s=s.replace('dirTex346.needsUpdate','dirUpload346.needsUpdate')
rep('''const lampData374=new Uint16Array(lx611*ly611*lz611*4),lampTex374=new T.DataTexture(lampData374,lx611,ly611*lz611,T.RGBAFormat,T.HalfFloatType),lampReady374={value:0};lampTex374.minFilter=lampTex374.magFilter=T.LinearFilter;lampTex374.needsUpdate=true;
const tvData376=new Uint16Array(lampData374.length),tvTex376=new T.DataTexture(tvData376,lx611,ly611*lz611,T.RGBAFormat,T.HalfFloatType);tvTex376.minFilter=tvTex376.magFilter=T.LinearFilter;tvTex376.needsUpdate=true;
const dirRows346=ny313*nz313+50,dirPacked346=new Uint16Array(nx313*dirRows346*4),dirData346=dirPacked346.subarray(0,nx313*ny313*nz313*4);const dirTex346=new T.DataTexture(dirPacked346,nx313,dirRows346,T.RGBAFormat,T.HalfFloatType);dirTex346.minFilter=dirTex346.magFilter=T.LinearFilter;dirUpload346.needsUpdate=true;''','''const lampData374=new Uint16Array(lx611*ly611*lz611*4),lampReady374={value:0};
const tvData376=new Uint16Array(lampData374.length),dirData346=new Uint16Array(nx313*ny313*nz313*4);
// Four independent RGBA16F fields in adjacent horizontal panels. This
// preserves the original maximum atlas height at all quality settings and
// avoids crossing the GLES minimum fragment sampler count in mixed light.
// Each CPU source buffer is still exact and independently cacheable.
const solarX121=nx313,lampX121=solarX121+8,tvX121=lampX121+lx611,dirWidth121=tvX121+lx611,dirRows346=Math.max(ny313*nz313,50,ly611*lz611);
const dirPacked346=new Uint16Array(dirWidth121*dirRows346*4),dirTex346=new T.DataTexture(dirPacked346,dirWidth121,dirRows346,T.RGBAFormat,T.HalfFloatType);
dirTex346.minFilter=dirTex346.magFilter=T.LinearFilter;dirTex346.needsUpdate=true;
function uploadPacked121(data,w,h,x){const stride=dirWidth121*4,row=w*4;for(let y=0;y<h;y++)dirPacked346.set(data.subarray(y*row,(y+1)*row),y*stride+x*4);dirTex346.needsUpdate=true;}
const dirUpload346={set needsUpdate(v){if(v)uploadPacked121(dirData346,nx313,ny313*nz313,0);}},lampTex374={set needsUpdate(v){if(v)uploadPacked121(lampData374,lx611,ly611*lz611,lampX121);}},tvTex376={set needsUpdate(v){if(v)uploadPacked121(tvData376,lx611,ly611*lz611,tvX121);}};
window.roomPackedSources121=()=>({width:dirWidth121,height:dirRows346,bytes:dirPacked346.byteLength,offsets:{direction:0,solar:solarX121,lamp:lampX121,tv:tvX121},cpuLengths:[dirData346.length,solarTex118.image.data.length,lampData374.length,tvData376.length]});''')
rep('shader.uniforms.tvTex376={value:tvTex376};shader.uniforms.lampTex374={value:lampTex374};','')
rep('uniform sampler2D tvTex376;\\nuniform sampler2D lampTex374;\\n','')
# Map direction UVs to the leftmost packed panel, preserving texel centres.
rep('texture2D(dirTex346,vec2(tex313.x,tex313.y*','texture2D(dirTex346,vec2(tex313.x*${nx313.toFixed(1)}/${dirWidth121.toFixed(1)},tex313.y*')
rep('texture2D(dirTex346,vec2(tex313.x,(uv313.y','texture2D(dirTex346,vec2(tex313.x*${nx313.toFixed(1)}/${dirWidth121.toFixed(1)},(uv313.y')
rep('texture2D(dirTex346,vec2(backTex316.x,backTex316.y*','texture2D(dirTex346,vec2(backTex316.x*${nx313.toFixed(1)}/${dirWidth121.toFixed(1)},backTex316.y*')
rep('texture2D(dirTex346,vec2(backTex316.x,(backUV316.y','texture2D(dirTex346,vec2(backTex316.x*${nx313.toFixed(1)}/${dirWidth121.toFixed(1)},(backUV316.y')
# Solar moves from lower rows of the old direction texture to its own
# horizontal panel. Its 8x50 RGBA data and interpolation remain unchanged.
rep('float sunSlice118=floor(sunGrid118.z);vec2 sunUV118=vec2((sunGrid118.x+0.5)/${nx313.toFixed(1)},(${(ny313*nz313).toFixed(1)}+sunGrid118.y+0.5+5.0*sunSlice118)/${dirRows346.toFixed(1)});','float sunSlice118=floor(sunGrid118.z);vec2 sunUV118=vec2((${solarX121.toFixed(1)}+sunGrid118.x+0.5)/${dirWidth121.toFixed(1)},(sunGrid118.y+0.5+5.0*sunSlice118)/${dirRows346.toFixed(1)});')
rep('vec2(sunUV118.x,(${(ny313*nz313).toFixed(1)}+sunGrid118.y+0.5+5.0*min(9.0,sunSlice118+1.0))/${dirRows346.toFixed(1)})','vec2(sunUV118.x,(sunGrid118.y+0.5+5.0*min(9.0,sunSlice118+1.0))/${dirRows346.toFixed(1)})')
# The artificial fields have identical grids; sample their adjacent panels.
rep('vec2 lt374=vec2((lp374.x+0.5)/${lx611.toFixed(1)},(lp374.y+0.5+${ly611.toFixed(1)}*lz374)/${(ly611*lz611).toFixed(1)});','vec2 lt374=vec2((${lampX121.toFixed(1)}+lp374.x+0.5)/${dirWidth121.toFixed(1)},(lp374.y+0.5+${ly611.toFixed(1)}*lz374)/${dirRows346.toFixed(1)});vec2 tt376=vec2((${tvX121.toFixed(1)}+lp374.x+0.5)/${dirWidth121.toFixed(1)},lt374.y);')
rep('vec4 lb374Sample6=mix(texture2D(lampTex374,lt374),texture2D(lampTex374,vec2(lt374.x,(lp374.y+0.5+${ly611.toFixed(1)}*min(lz374+1.0,${(lz611-1).toFixed(1)}))/${(ly611*lz611).toFixed(1)})),fract(lp374.z));','vec4 lb374Sample6=mix(texture2D(dirTex346,lt374),texture2D(dirTex346,vec2(lt374.x,(lp374.y+0.5+${ly611.toFixed(1)}*min(lz374+1.0,${(lz611-1).toFixed(1)}))/${dirRows346.toFixed(1)})),fract(lp374.z));')
rep('vec4 tvGI376Sample6=mix(texture2D(tvTex376,lt374),texture2D(tvTex376,vec2(lt374.x,(lp374.y+0.5+${ly611.toFixed(1)}*min(lz374+1.0,${(lz611-1).toFixed(1)}))/${(ly611*lz611).toFixed(1)})),fract(lp374.z));','vec4 tvGI376Sample6=mix(texture2D(dirTex346,tt376),texture2D(dirTex346,vec2(tt376.x,(lp374.y+0.5+${ly611.toFixed(1)}*min(lz374+1.0,${(lz611-1).toFixed(1)}))/${dirRows346.toFixed(1)})),fract(lp374.z));')
rep("|room91-aperture-support-stable-worldcontact108-shelter111-dynamic114-packedSolar120'","|room91-aperture-support-stable-worldcontact108-shelter111-dynamic114-packedSources121'")
rep('motionGeometryBytes:window.roomMotion118?.geometryBytes||0','motionGeometryBytes:window.roomMotion118?.geometryBytes||0,lampOn:on,tvOn:tvOn292,dayStrength:spatial281.day.value,frame:r.info.render.frame,packed:window.roomPackedSources121?.()??null')
assert not any(a in s for a in ['uniform sampler2D solarTex118','uniform sampler2D lampTex374','uniform sampler2D tvTex376','texture2D(lampTex374,','texture2D(tvTex376,'])
out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
