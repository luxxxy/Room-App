#!/usr/bin/env python3
"""Realism: physically responsive curtains, supported player, material completion, exact prop return.
Deterministic guarded composition of separately tested code. No reference data changes.
"""
import hashlib, pathlib, re, subprocess, sys, tempfile
p=pathlib.Path(__file__).resolve().parent
src=pathlib.Path(sys.argv[1]).resolve();out=pathlib.Path(sys.argv[2]).resolve()
sha=lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
assert sha(src)=='259e866eccebf7bb3a13f80f77a565a3b6e97dccfc1c6e86710cb89f4c0ff5e7'
def run(script,prev,nxt,expected,*args):
    subprocess.run(['python3',str(p/script),str(prev),str(nxt),*args],check=True)
    assert sha(nxt)==expected,(script,sha(nxt))
    return nxt
with tempfile.TemporaryDirectory() as d:
    d=pathlib.Path(d)
    f=run('patch_curtain136.py',src,d/'curtain.html','d1564b42d17d0a685db2ba58d2eb161ae9763d28719d54c70110b11dd3dd976a')
    f=run('patch_collision_rebase.py',f,d/'collision.html','c73a8829a9fdd54d98e13fba8b72bd9d9e15561ad439a6e24c9a5275f57f4c80','--rebase',sha(f))
    f=run('patch_realism138_v2.py',f,d/'v2.html','3e154df58882c4081315bb15805f27d5fc83069a11f4e92772092fe19d9a3ce0','--rebase')
    f=run('patch_realism138_supplement.py',f,d/'v3.html','d593f8e6d81670d0e7080dce6507cc885d6f8637b092efb7d470a04c35087dce','--rebase')
    f=run('return-ux.py',f,d/'ux.html','c24da22a8cac97c780f4bb7f0f5a6b6189731a018f93b214e9059f763c1ff731','--rebase')
    s=f.read_text()
    original=src.read_text()
    embeds=lambda q:re.findall(r'data:image/[^\s"\']+',q)
    assert len(embeds(original))==36 and embeds(original)==embeds(s)
    for name in ('bedLeather','roomLeather'):
        assert [l for l in original.splitlines() if name in l and len(l)<2000]==[l for l in s.splitlines() if name in l and len(l)<2000]
    for old,new in (('grouped-geometry92-stage75-realism-curtain136|','grouped-geometry92-stage76-realism-curtain-materials|'),('window.roomEngineBuild=Object.freeze({version:"9.1-dev",stage:74});','window.roomEngineBuild=Object.freeze({version:"9.2-realism",stage:76});'),('<title>Room Engine 9.1-dev</title>','<title>Room Engine 9.2 Realism</title>')):
        assert s.count(old)==1;s=s.replace(old,new)
    subprocess.run(['node','--input-type=module','--check'],input=re.search(r'<script type="module">(.*?)</script>',s,re.S).group(1).encode(),check=True)
    out.write_text(s)
    assert sha(out)=='23fceeb11db6fab7c4ffe793130f4921cd15e5b23f4ed824edc62319f2cfdc52'
    print('Stage76 exact',sha(out))
