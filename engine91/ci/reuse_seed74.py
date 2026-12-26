#!/usr/bin/env python3
"""Android-only retry from retained exact stage74 precheck (not release)."""
from pathlib import Path
import hashlib,json,os,shutil,zipfile
qa=Path('.room91qa');rdir=qa/'retained';exact='3088ea3a5024995482a443291a63a9bfc11d703f47833a684f316bc8453d2e1a'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def unique(name):
 a=list(rdir.rglob(name));assert len(a)==1,(name,len(a));return a[0]
source=qa/'candidate/room.html';seed=unique('gi-seed91.json');reportFile=unique('gi-seed-report.json');r=json.loads(reportFile.read_text());v=r['seed'];f=r['cold']['persist']['fingerprint'];entry=json.loads(seed.read_text())
assert sha(source)==r['sceneSha256']==exact and r['ok'] is True and sha(seed)==v['sha256'] and seed.stat().st_size==v['bytes']
assert len(entry)==10 and isinstance(entry['signature'],str) and isinstance(entry['checksum'],int)
assert v['seed']['hit'] and v['seed']['fingerprint']==f and v['cache']['hit'] and v['cache']['geometrySkipped'] and v['cache']['fingerprint']==f and v['gi']['cacheHit'] and v['gpu']['shaderErrors']==0 and not v['gpu']['contextLost'] and v['contact']['valid'] and v['contact']['strength']>0 and v['contact']['shelterReady']==1 and v['dynamic']['clock']['patches']>0 and any(q['nonzero']>0 for q in v['dynamic']['clock']['receivers']) and v['dynamic']['ddgi'] and v['dynamic']['motion'] and v['dynamic']['solarWorker'] and v['dynamic']['motionWorker'] and not v['dynamic'].get('solarError') and not v['dynamic'].get('motionError')
shutil.copy2(seed,qa/'gi-seed91.json');shutil.copy2(reportFile,qa/'gi-seed-report.json');print('RETAINED_SEED_VERIFIED',sha(seed),f)
if os.environ.get('REUSE_APK','false')=='true':
 manifest=json.loads(unique('precheck-manifest.json').read_text());apk=unique('Room-Engine-9.1-TEST-12.apk');wrapper=Path('engine91/apk/MainActivity.java');assert manifest['sourceSha256']==exact and manifest['seedSha256']==sha(seed) and manifest['apkSha256']==sha(apk) and manifest['wrapperSha256']==sha(wrapper),'retained APK differs from current wrapper/source/seed; use seed-only rebuild'
 with zipfile.ZipFile(apk) as z:assert z.read('assets/room.html')==source.read_bytes() and z.read('assets/gi-seed91.json')==seed.read_bytes()
 shutil.copy2(apk,qa/'retained-verified.apk');print('RETAINED_APK_VERIFIED',sha(apk))
