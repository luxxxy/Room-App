"""Reproduce the exact tested Radiance stage78 from delivered stage77, without embedded images."""
from pathlib import Path
import tempfile, hashlib, subprocess, sys, re
P=Path(__file__).resolve().parent
src,dst=map(Path,sys.argv[1:3])
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert sha(src)=='a7a4882354711ac02c6c8ba0e6778241eb13fdf8342bcafe5eaee3ed83ca9dba'
with tempfile.TemporaryDirectory() as td:
    td=Path(td)
    steps=[
      ('gi92_patch.py','35a3f93647fc395e37830ba76d425b0b09c6ff6ec32a3248fbb62314d3977059',lambda _:[]),
      ('patch_window139.py','d3c97d03e31bfebcd313a1e4b97a5205b7abb7ac5052dbebb1964ef9e39f83cb',lambda _:['--rebase']),
      ('patch_wardrobe140.py','69ea1dce22e076bf6005c2d492cee76d0d4c7c70009f2e56bfaf4efee4fea4a8',lambda _:['--rebase']),
      ('patch_retire_floor_decals.py','8f3769144f6d1de57c2d151a4dae3060191c4b05df417d5efe4ef764dfb4428c',lambda h:['--rebase',h]),
      ('patch_late_batches137.py','4e64b0c91862bb089d6b5aebe0297b02db3305d743aacab61d10898fe6898ba6',lambda h:['--expected-input-sha',h])]
    cur=src.resolve()
    for i,(p,out,flags) in enumerate(steps):
        nxt=td/f'{i}.html'
        subprocess.run([sys.executable,'-B',str(P/p),str(cur),str(nxt),*flags(sha(cur))],check=True)
        assert sha(nxt)==out,(p,sha(nxt))
        cur=nxt
    s=cur.read_text()
    for a,b in [('grouped-geometry92-stage78-wardrobe140-realism-curtain-materials|','grouped-geometry93-stage78-radiance-window-wardrobe|'),('version:"9.2-realism",stage:77','version:"9.3-radiance",stage:78')]:
        assert s.count(a)==1; s=s.replace(a,b)
    images=lambda v:re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',v)
    assert images(s)==images(src.read_text()) and len(images(s))==36
    modules=re.findall(r'<script type="module">(.*?)</script>',s,re.S);assert len(modules)==1
    subprocess.run(['node','--input-type=module','--check'],input=modules[0].encode(),check=True)
    data=s.encode()
    assert hashlib.sha256(data).hexdigest()=='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220'
    with dst.open('xb') as f:f.write(data)
print('Exact stage78 Radiance',sha(dst))
