"""Stage17: decouple internal scene scale from bounded mobile HDR output scale."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='deb5694759c7a5d08f0c8e9b3b0d9a626821856c4e153ac2d04f7c1f1360ad80'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:16','version:"9.1-dev",stage:17')
rep('r.setSize(innerWidth,innerHeight);r.setPixelRatio(Math.min(devicePixelRatio,1.5));','''r.setSize(innerWidth,innerHeight);r.setPixelRatio(Math.min(devicePixelRatio,1.5));
// Keep geometry, depth, GI, reflection and LOD passes at their requested
// internal scale. Upsample only the already rendered HDR image on mobile.
let sceneRatio97=Math.min(devicePixelRatio,1.5),postHiRes97=false;
const cssSize97=new T.Vector2();
function desiredOutputRatio97(scale,dpr,enabled){return enabled&&dpr>1.25?Math.max(scale,Math.min(dpr,1.5,scale*1.5)):scale;}
function setSceneScale97(scale){sceneRatio97=scale;const wanted=desiredOutputRatio97(scale,devicePixelRatio,postHiRes97);if(Math.abs(r.getPixelRatio()-wanted)>.001)r.setPixelRatio(wanted);}
function enablePostHiRes97(wanted){if(postHiRes97!==wanted){postHiRes97=wanted;setSceneScale97(sceneRatio97);}}
function sceneDrawingSize97(v){r.getSize(cssSize97);return v.set(Math.max(1,Math.floor(cssSize97.x*sceneRatio97)),Math.max(1,Math.floor(cssSize97.y*sceneRatio97)));}
''')
rep('r.setSize(w,h)};function free','r.setSize(w,h);setSceneScale97(sceneRatio97)};function free')
rep('r.setPixelRatio(scale260)','setSceneScale97(scale260)',3)
rep('r.setPixelRatio(base)','setSceneScale97(base)')
rep('r.setPixelRatio(next)','setSceneScale97(next)')
# Avoid reporting the higher post-process ratio as graphics/LOD quality.
rep('gfx610.adaptive?r.getPixelRatio():base','gfx610.adaptive?sceneRatio97:base')
rep('Math.abs(r.getPixelRatio()-base)','Math.abs(sceneRatio97-base)')
rep('ratio=r.getPixelRatio();','ratio=sceneRatio97;')
rep('Math.abs(r.getPixelRatio()-next)','Math.abs(sceneRatio97-next)')
rep('Math.round(r.getPixelRatio()*100)','Math.round(sceneRatio97*100)')
rep('r.getDrawingBufferSize(drawSize368)','sceneDrawingSize97(drawSize368)',3)
rep('r.getDrawingBufferSize(lodSize389)','sceneDrawingSize97(lodSize389)')
rep('ratio:r.getPixelRatio(),hdr:!!hdrTarget840','ratio:sceneRatio97,outputRatio:r.getPixelRatio(),hdr:!!hdrTarget840')
# The renderer uses the independent higher canvas resolution only after
# framebuffer completeness has been checked and the scene render succeeded.
rep("if(hdrFailed840||!r.capabilities.isWebGL2||!r.extensions.has('EXT_color_buffer_float')){if(hdrTarget840)","if(hdrFailed840||!r.capabilities.isWebGL2||!r.extensions.has('EXT_color_buffer_float')){enablePostHiRes97(false);if(hdrTarget840)")
rep('r.setRenderTarget(old);hdrMat840.uniforms.scene840.value=hdrTarget840.texture;','r.setRenderTarget(old);if(old===null)enablePostHiRes97(true);hdrMat840.uniforms.scene840.value=hdrTarget840.texture;')
rep('}catch(e){hdrFailed840=true;r.setRenderTarget(old);','}catch(e){hdrFailed840=true;r.setRenderTarget(old);enablePostHiRes97(false);')
# Luma-gradient tangent follows diagonal as well as horizontal/vertical
# edges. Retain the same number of texture reads and clamp local sharpening.
rep('float l=aaLum900(c.rgb),ln=aaLum900(n),ls=aaLum900(s),le=aaLum900(e),lw=aaLum900(w);float hi=max(l,max(max(ln,ls),max(le,lw))),lo=min(l,min(min(ln,ls),min(le,lw)));float edge=smoothstep(.04,.18,(hi-lo)/max(.05,hi));vec2 axis=abs(ln-ls)>abs(le-lw)?vec2(texel840.x,0.):vec2(0.,texel840.y);vec3 blend=.5*(texture2D(scene840,uv840+axis*.5).rgb+texture2D(scene840,uv840-axis*.5).rgb);gl_FragColor=vec4(mix(c.rgb,blend,.65*edge),c.a);','''float l=aaLum900(c.rgb),ln=aaLum900(n),ls=aaLum900(s),le=aaLum900(e),lw=aaLum900(w);
float hi=max(l,max(max(ln,ls),max(le,lw))),lo=min(l,min(min(ln,ls),min(le,lw)));
float edge=smoothstep(.025,.16,(hi-lo)/max(.035,hi));
vec2 gradient=vec2(le-lw,ln-ls);float lenG=length(gradient);
vec2 axis=(lenG>.00001?vec2(-gradient.y,gradient.x)/lenG:vec2(1.,0.))*texel840;
vec3 blend=.5*(texture2D(scene840,uv840+axis*.65).rgb+texture2D(scene840,uv840-axis*.65).rgb);
vec3 localMin=min(c.rgb,min(min(n,s),min(e,w))),localMax=max(c.rgb,max(max(n,s),max(e,w)));
vec3 detail=clamp(c.rgb+.08*(c.rgb-.25*(n+s+e+w)),localMin,localMax);
gl_FragColor=vec4(mix(detail,blend,.70*edge*smoothstep(.0005,.008,lenG)),c.a);''')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
