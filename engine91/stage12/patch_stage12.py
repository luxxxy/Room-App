"""Room 9.1 stage12: fix actual shader redefinition from cloned material hooks."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='6c085f9d40b1b21925ec106476aecf07383e4cbe464292058b8531064b3b84c0'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep(' const prior=m.onBeforeCompile;const priorKey=m.customProgramCacheKey();m.onBeforeCompile=function(shader,renderer){prior.call(this,shader,renderer);shader.uniforms.visibility313=',
    ''' const prior=m.onBeforeCompile;const priorKey=String(m.customProgramCacheKey());
 // Some legacy material clones explicitly copy BOTH the shader callback
 // and cache key. They already inherit the installed spatial shader.
 if(priorKey.includes('|room91-aperture-support-stable'))return false;
 m.onBeforeCompile=function(shader,renderer){prior.call(this,shader,renderer);
 // Also guard callbacks composed without copying their cache key. Compile
 // from the original shader each time, never introduce a second declaration.
 if(shader.vertexShader.includes('varying vec3 roomPos281;')&&shader.fragmentShader.includes('vec3 roomWindowEdge91('))return;
 shader.uniforms.visibility313=''')
rep('version:"9.1-dev",stage:11','version:"9.1-dev",stage:12')
out=Path(sys.argv[2]);out.write_text(s)
print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
