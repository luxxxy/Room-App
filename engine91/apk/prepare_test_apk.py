"""Only in an isolated CI checkout. No release, no production ID, no updater."""
from pathlib import Path
import re,shutil,hashlib,json
root=Path.cwd()
assets=root/'app/src/main/assets'
candidate=root/'.room91qa/candidate'
assert (candidate/'room.html').is_file()
gradle=root/'app/build.gradle';s=gradle.read_text()
assert s.count("applicationId 'com.room.app'")==1
s=s.replace("applicationId 'com.room.app'","applicationId 'com.room.app.engine93radiance'",1)
s,n=re.subn(r"versionCode\s+\d+;\s*versionName\s+'[^']+'","versionCode 940; versionName '9.3-radiance-test'",s,count=1)
assert n==1
gradle.write_text(s)
manifest=root/'app/src/main/AndroidManifest.xml';m=manifest.read_text()
assert m.count('android:label="Room"')==1
manifest.write_text(m.replace('android:label="Room"','android:label="Room Engine 9.3 Radiance"',1))
# Replace the test checkout's scene assets with the exact candidate; old
# production release and branch source are unchanged.
for f in [assets/'room.html']:
 if f.exists():f.unlink()
if (assets/'three').exists():shutil.rmtree(assets/'three')
shutil.copy2(candidate/'room.html',assets/'room.html')
shutil.copytree(candidate/'three',assets/'three')
seed=root/'.room91qa/gi-seed91.json'
report=json.loads((root/'.room91qa/gi-seed-report.json').read_text())
assert report['ok'] and report['seed']['seed']['hit'] and report['seed']['cache']['geometrySkipped']
assert hashlib.sha256(seed.read_bytes()).hexdigest()==report['seed']['sha256']
assert hashlib.sha256((candidate/'room.html').read_bytes()).hexdigest()==report['sceneSha256']
shutil.copy2(seed,assets/'gi-seed91.json')

shutil.copy2(root/'engine91/apk/MainActivity.java',root/'app/src/main/java/com/room/app/MainActivity.java')
assert hashlib.sha256((assets/'room.html').read_bytes()).digest()==hashlib.sha256((candidate/'room.html').read_bytes()).digest()
assert 'releases/latest' not in (root/'app/src/main/java/com/room/app/MainActivity.java').read_text()
print('Prepared isolated offline test APK application ID, no production updater.')

