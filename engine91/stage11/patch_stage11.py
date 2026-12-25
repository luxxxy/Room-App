"""Room 9.1 stage11: stable curtain transport plane and complete-cache validity/reporting."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='3e827474c738006c5075c437bfa2720586ee1cd5e66e0bdb1522e620ef93106c'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('cg.computeVertexNormals();let cloth=mesh(cg,curtain,0,1.35,-2.49);cloth.castShadow=false;',
    '''cg.computeVertexNormals();let cloth=mesh(cg,curtain,0,1.35,-2.49);
 // The curtain's visible elastic flutter is not a new structural aperture.
 // Save authored local bounds before the per-frame vertex animation starts.
 const restVeilBounds91=new T.Box3().setFromBufferAttribute(cg.attributes.position);
 function veilTransportBounds91(cloth,bounds=restVeilBounds91){return bounds.clone().applyMatrix4(cloth.matrixWorld);}
 cloth.castShadow=false;''')
rep('const veil350=new T.Box3().setFromObject(cloth), veilZ350=(veil350.min.z+veil350.max.z)*.5;',
    'const veil350=veilTransportBounds91(cloth), veilZ350=(veil350.min.z+veil350.max.z)*.5;')
rep('const visibilityKey91=JSON.stringify([nx313,ny313,nz313,patches334,veil350.min.x,veil350.min.y,veil350.max.x,veil350.max.y,veilZ350,cloth.scale.x,cloth.position.x,curtain.opacity]);',
    '''// 0.1 mm matches the existing geometry state grid. Keep the actual
 // unrounded authored bounds in all physical transport calculations.
 const visibilityKey91=JSON.stringify([nx313,ny313,nz313,patches334,...[veil350.min.x,veil350.min.y,veil350.max.x,veil350.max.y,veilZ350,cloth.scale.x,cloth.position.x,curtain.opacity].map(v=>Math.round(v*10000))]);''')
rep('grouped-geometry91-stage04-indirect-confidence|','grouped-geometry91-stage11-rest-veil|')
rep('if(!entry||!giValid885(completeGIKey91,entry,signature)){window.roomGIFast91={hit:false};return false;}',
    "if(!entry||!giValid885(completeGIKey91,entry,signature)){window.roomGIFast91={hit:false,reason:entry?'validation rejected':'no exact entry',fingerprint:giChecksum885({signature})};return false;}")
rep('window.roomGIFast91={hit:true,geometrySkipped:true,elapsedMs:Math.round(now-started)};',
    'window.roomGIFast91={hit:true,geometrySkipped:true,elapsedMs:Math.round(now-started),fingerprint:giChecksum885({signature})};')
rep('const started=performance.now();\n window.roomGICompletePersist91={ok:false,pending:true};',
    '''const fingerprint=giChecksum885({signature});
 if(!giValid885(completeGIKey91,{...entry,checksum:giChecksum885(entry)},signature))return fail('invalid encoded complete cache');
 const started=performance.now();
 window.roomGICompletePersist91={ok:false,pending:true,fingerprint};''')
rep('window.roomGICompletePersist91={...saved,elapsedMs:Math.round(performance.now()-started),bytes:giEntryBytes89(entry)};',
    'window.roomGICompletePersist91={...saved,fingerprint,elapsedMs:Math.round(performance.now()-started),bytes:giEntryBytes89(entry)};')
rep('version:"9.1-dev",stage:10','version:"9.1-dev",stage:11')
out=Path(sys.argv[2]);out.write_text(s)
print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
