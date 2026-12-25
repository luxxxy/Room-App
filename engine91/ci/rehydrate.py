"""Reconstruct the exact user-provided 9.0 scene using only textures already public
in the existing Room-App branch baseline. No personal media copied into this template."""
from pathlib import Path
import hashlib,re,sys
# usage: python rehydrate.py PUBLIC_HTML TEMPLATE_HTML OUTPUT_HTML
public,template,out=map(Path,sys.argv[1:4])
pat=rb'data:image/[a-zA-Z0-9.+-]+;base64,[A-Za-z0-9+/=]+'
available={hashlib.sha256(m.group()).hexdigest().encode():m.group() for m in re.finditer(pat,public.read_bytes())}
count=0
def put(m):
 global count
 digest=m.group(1)
 if digest not in available:raise ValueError('Missing pre-existing public texture: '+digest.decode())
 count+=1
 return available[digest]
raw=re.sub(rb'ROOM91_TEXTURE_([a-f0-9]{64})',put,template.read_bytes())
assert count==36,count
assert hashlib.sha256(raw).hexdigest()=='61e29892a9eee728e0450bfcd3c89964caf34b85073c887188a436838c8c5256','Baseline hash mismatch'
out.parent.mkdir(parents=True,exist_ok=True)
out.write_bytes(raw)
print('Verified exact 9.0 source and',count,'existing public textures.')
