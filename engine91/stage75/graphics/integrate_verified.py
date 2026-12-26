#!/usr/bin/env python3
"""Apply independently verified observation/optimization helpers, no stamp.
Exact stage74 by default; rebase requires caller-provided expected input SHA.
All constituent patches retain their unique-anchor guards. No in-place writes.
"""
import argparse,hashlib,pathlib,re,subprocess,tempfile
import patch as codex
here=pathlib.Path(__file__).resolve().parent
BASE='3088ea3a5024995482a443291a63a9bfc11d703f47833a684f316bc8453d2e1a'
p=argparse.ArgumentParser()
p.add_argument('source');p.add_argument('output')
p.add_argument('--expected-input-sha',default=BASE)
a=p.parse_args()
src=pathlib.Path(a.source).resolve();out=pathlib.Path(a.output).resolve()
if out.exists() or src==out:raise SystemExit('Refuse existing/in-place output')
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
rawsha=sha(src);assert rawsha==a.expected_input_sha,('input SHA mismatch',rawsha)
exact=rawsha==BASE
with tempfile.TemporaryDirectory() as d:
 d=pathlib.Path(d);a1=d/'telemetry.html';a2=d/'presentation.html'
 flag=[] if exact else ['--rebase']
 subprocess.run(['python3',str(here/'patch_stage75_telemetry.py'),str(src),str(a1),*flag],check=True)
 if exact:assert sha(a1)=='3f0bf21c41b76fc2e3df6dc79541c60207813add5810ebb2b7917012f2d2e6d3'
 subprocess.run(['python3',str(here/'patch_stage75_profile_presentation.py'),str(a1),str(a2),*flag],check=True)
 if exact:assert sha(a2)=='b63e0d10e6487bf494c31b23105645edcab0170a5949f0ae5e6d335ee3dff569'
 s=a2.read_text()
 assert 'function fanShadow77()' not in s and 'const surface78=' not in s
 s=codex.stage77(s);s=codex.stage78(s)
 s=codex.swap(s,"const radiance=changed('probe','probeSize','limitMaterialEnv'","const radiance=changed('probe','probeSize','ceilingMirror','limitMaterialEnv'")
 finalsha=hashlib.sha256(s.encode()).hexdigest()
 if exact:assert finalsha=='b053fcc72878895917896d18819b1224c9c86d2297ff4f141ec05bc265c6f2b8'
 modules=re.findall(r'<script\b[^>]*type=["\']module["\'][^>]*>(.*?)</script>',s,re.S);assert modules
 for m in modules:subprocess.run(['node','--input-type=module','--check'],input=m.encode(),check=True)
 out.write_text(s)
 print('input',rawsha,'telemetry',sha(a1),'presentation',sha(a2),'output',finalsha)
