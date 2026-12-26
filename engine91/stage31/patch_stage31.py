"""Conservative separation of dresser figurine from its neighbours, based on actual rendered bounds."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='019b28cf2a178d74740713235e7f363a1a4ba3c66ff9cf2a3197ab2860ed220d'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:30','version:"9.1-dev",stage:31')
rep('grouped-geometry91-stage30-furniture-reference|','grouped-geometry91-stage31-furniture-reference|')
# Actual conservative full-model AABB test returned speaker 12.56mm,
# laundry container 25.56mm and loose cloth 29.95mm overlap. Move the
# complete supported figurine away from all three, keeping tabletop footprint.
rep('fig.position.set(-.035,.879,.055);','fig.position.set(.035,.879,.100);')
rep('tubeColors105,.245,.899,.091,dresser','tubeColors105,.260,.899,.091,dresser')
rep('tubeCap105,.174,.899,.091,dresser','tubeCap105,.189,.899,.091,dresser')
rep('tubeBand105,.189,.899,.091,dresser','tubeBand105,.204,.899,.091,dresser')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
