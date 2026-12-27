"""Semantic source correction: bulb substrate diffuse color is independent
of emitted power. Keep exact existing fully-on diffuse value, same emitted
source power/fade, and invalidate old inconsistent unit-transport caches.
"""
import argparse,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('input');p.add_argument('output');p.add_argument('--expected-sha');a=p.parse_args()
raw=Path(a.input).read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha in {'aee2cce2b08fd927b98bb5c9aafee2867e10349fb67e75d601021699201598c8','64f3cb62890e6d02a20dd2047807544623e0b385a3950c46354bfedad8f1f409','d72d46f596e98f43987d6b093250f3e44ff34a8b42311fea1f2d957b54f246ee'} or sha==a.expected_sha
s=raw.decode()
old='glow.color.setRGB(.22+.78*lampLevel278,.22+.72*lampLevel278,.22+.60*lampLevel278);'
assert s.count(old)==1
s=s.replace(old,'glow.color.setRGB(1,.94,.82); // bulb diffuse reflectance is invariant; emitted power fades separately\n ')
markers=['grouped-geometry93-post78-solid151-energy140-emitter141|','grouped-geometry93-post78-solid151-energy140-emitter141-local155|']
matched=[m for m in markers if s.count(m)==1];assert len(matched)==1
marker=matched[0];s=s.replace(marker,marker[:-1]+'-stable-glow93|')
Path(a.output).write_text(s);print(hashlib.sha256(Path(a.output).read_bytes()).hexdigest())
