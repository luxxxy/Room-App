#!/usr/bin/env python3
"""Integrated reference-backed textiles/props, physical actions, and verified rendering optimization."""
import hashlib, pathlib, re, subprocess, sys, tempfile
p=pathlib.Path(__file__).resolve().parent
src=pathlib.Path(sys.argv[1]).resolve();out=pathlib.Path(sys.argv[2]).resolve()
sha=lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
assert sha(src)=='3088ea3a5024995482a443291a63a9bfc11d703f47833a684f316bc8453d2e1a'
def run(script,prev,nxt,*args):
    subprocess.run(['python3',str(p/script),str(prev),str(nxt),*args],check=True)
    return nxt
with tempfile.TemporaryDirectory() as d:
    d=pathlib.Path(d)
    f=run('patch_reference135.py',src,d/'sofa.html')
    assert sha(f)=='8382ca4ddb5759b22be614dc9c855065193170ebca6a1aaf16bc1510d833dd3d'
    f=run('furniture/patch_table_props136.py',f,d/'realism.html','--rebase')
    assert sha(f)=='d722c50acde5f3a40daa52f7429b29161205bd1b1a073af2059808b0ed2dc703'
    for i,name in enumerate(('physics','shelf-return','shelf-proxy','carry-axis')):
        f=run('physics/'+name+'.py',f,d/f'physics{i}.html','--rebase')
    assert sha(f)=='c149c60f0d046707e07c423846d8485dd9b0ed0b87b7b5cf5440fafbf300845c'
    f=run('graphics/integrate_verified.py',f,d/'graphics.html','--expected-input-sha',sha(f))
    assert sha(f)=='c504f596e4d45d88df64ce322bdabbce3b619079e6eed71c9487b2bafe790d07'
    f=run('physics/shelf-return-feedback.py',f,d/'feedback.html','--rebase')
    assert sha(f)=='037b7b51406c9d977e414d603c7c86677833a350580d8637e5875026f383705f'
    s=f.read_text();old='grouped-geometry91-stage74-center-closure';new='grouped-geometry92-stage75-realism-physics'
    assert s.count(old)==1;s=s.replace(old,new)
    original=src.read_text()
    embeds=lambda q:re.findall(r'data:image/[^\s"\']+',q)
    assert len(embeds(original))==36 and embeds(original)==embeds(s)
    for name in ('bedLeather','roomLeather'):
        assert [l for l in original.splitlines() if name in l and len(l)<2000]==[l for l in s.splitlines() if name in l and len(l)<2000]
    subprocess.run(['node','--input-type=module','--check'],input=re.search(r'<script type="module">(.*?)</script>',s,re.S).group(1).encode(),check=True)
    out.write_text(s)
    assert sha(out)=='259e866eccebf7bb3a13f80f77a565a3b6e97dccfc1c6e86710cb89f4c0ff5e7'
    print('Stage75 final',sha(out))
