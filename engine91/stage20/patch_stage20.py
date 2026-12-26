"""Stage20: transfer final visibility-only BVH buffers instead of repacking/unpacking geometry."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='0fb5dcde6f85909db998b2b9778b8b526ccbda434964dff59bb3b09baa05d0a9'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:19','version:"9.1-dev",stage:20')
rep('transportPacket91=null;window.roomLightingProgress800.stage="visibility"','window.roomLightingProgress800.stage="visibility"')
# Preserve the exact compact Float64 BVH built for daylight/artificial.
# Visibility only needs bounds, links and triangle positions/normals; it never
# asks for shading or texture lookup. Transfer once after the other workers end.
a=s.index(' function pack(n){',s.index('async function visibilityWorker860()'))
b=s.index('let done=0;const next348=',a)
s=s[:a]+''' const packed91=await getTransportPacket91();
 const packet={bounds:packed91.bounds,links:packed91.links,geom:packed91.geom};
 const bytes100=packet.bounds.byteLength+packet.links.byteLength+packet.geom.byteLength;
 const source=`self.onmessage=e=>{try{const {packet,nx313,ny313,nz313,patches334,veil350,veilZ350,cloth,curtain}=e.data;${makePackedRay91.toString()} const ray320=makePackedRay91(packet,null);'''+s[b:]
rep('${dot320.toString()} ${ray320.toString()} ${visible321.toString()} ${fabricTransmission831.toString()} ${transmission350.toString()}','${visible321.toString()} ${fabricTransmission831.toString()} ${transmission350.toString()}')
rep('const packed=pack(bvh320);worker.postMessage({packed,nx313,ny313,nz313,patches334,veil350:', 'worker.postMessage({packet,nx313,ny313,nz313,patches334,veil350:')
rep('curtain:{opacity:curtain.opacity}},[packed.buffer]);});','curtain:{opacity:curtain.opacity}},[packet.bounds.buffer,packet.links.buffer,packet.geom.buffer]);transportPacket91=null;window.roomVisibilityTransfer100={bytes:bytes100,transferred:true,geometryRepacked:false};});')
rep('if(!hit860&&!await visibilityWorker860()){','if(!hit860&&!await visibilityWorker860()){\ntransportPacket91=null;')
# Complete cache hit and visibility cache hit still release worker packet.
rep('if(!hit860&&geometry860&&geometry860.byteLength<=32*1024*1024){','transportPacket91=null;\nif(!hit860&&geometry860&&geometry860.byteLength<=32*1024*1024){')
rep('if(appliedVisibility884===appliedKey884 && (!artificialSnapshot870 || giState611()===artificialSnapshot870)){','if(appliedVisibility884===appliedKey884 && (!artificialSnapshot870 || giState611()===artificialSnapshot870)){\n transportPacket91=null;')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
