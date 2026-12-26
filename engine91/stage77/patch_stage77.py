#!/usr/bin/env python3
"""Realism wardrobe tuple compatibility. No GI or material changes."""
import hashlib,pathlib,re,subprocess,sys,tempfile
here=pathlib.Path(__file__).resolve().parent
src=pathlib.Path(sys.argv[1]).resolve();out=pathlib.Path(sys.argv[2]).resolve()
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
assert sha(src)=='23fceeb11db6fab7c4ffe793130f4921cd15e5b23f4ed824edc62319f2cfdc52'
with tempfile.TemporaryDirectory() as d:
    patched=pathlib.Path(d)/'patched.html'
    subprocess.run(['python3',str(here/'patch_tuple_layout77.py'),str(src),str(patched)],check=True)
    assert sha(patched)=='ee45a1d8121a42361a57316cbdaab0b8fd8552156411c75f585dee219084db80'
    s=patched.read_text();old='window.roomEngineBuild=Object.freeze({version:"9.2-realism",stage:76});';new='window.roomEngineBuild=Object.freeze({version:"9.2-realism",stage:77});'
    assert s.count(old)==1;s=s.replace(old,new)
    # GI signature unchanged: no source/geometry/material transport change.
    assert s.count('grouped-geometry92-stage76-realism-curtain-materials|')==1
    subprocess.run(['node','--input-type=module','--check'],input=re.search(r'<script type="module">(.*?)</script>',s,re.S).group(1).encode(),check=True)
    out.write_text(s)
    print('Stage77 final',sha(out))
