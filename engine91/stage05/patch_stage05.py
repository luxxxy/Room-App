"""Room 9.1 stage 05: exact-state complete GI cache before extraction/BVH.
No approximation or cold-quality reduction. Preserve separate existing caches.
"""
from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='139d52defb66e09ad39d5105507f4887fba06d7156b88a8eb4246e6c4018c989'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep("for(const k of ['signature','atlas','dir','lamp','tv'])",
    "for(const k of (entry.dynamic!==undefined?['signature','atlas','dir','lamp','tv','dynamic','closed','open']:['signature','atlas','dir','lamp','tv']))")
rep("const day=key.startsWith('room.dayGI'), fields=day?['atlas','dir']:['lamp','tv'];\n const sizes=day?[atlas313.byteLength,dirData346.byteLength]:[lampData374.byteLength,tvData376.byteLength];",
    """const complete91=key==='room.completeGI91.v1',day=key.startsWith('room.dayGI'),fields=complete91?['atlas','dir','lamp','tv','dynamic','closed','open']:day?['atlas','dir']:['lamp','tv'];
 const sizes=complete91?[atlas313.byteLength,dirData346.byteLength,lampData374.byteLength,tvData376.byteLength,dyn334.byteLength,atlas313.byteLength/4,atlas313.byteLength/4]:day?[atlas313.byteLength,dirData346.byteLength]:[lampData374.byteLength,tvData376.byteLength];
 if(complete91&&entry.checksum===undefined)return false;""")
# atlas313 has 4 half-floats per texel, so closed/open byte count = atlas bytes /4.
anchor='let cache358=null, localPass358=0;'
helpers=r'''
// 9.1: exact-state, checksum-validated complete GI snapshot. The day and
// artificial caches remain as partial fallbacks, but a full hit avoids all
// geometry extraction, BVH construction, workers and visibility rays.
const completeGIKey91='room.completeGI91.v1';
function giEncode91(v){
 const bytes=new Uint8Array(v.buffer,v.byteOffset,v.byteLength);let raw='';
 for(let i=0;i<bytes.length;i+=8192)raw+=String.fromCharCode(...bytes.subarray(i,i+8192));
 return btoa(raw);
}
function giDecode91(entry,field,size,half=true){
 const raw=atob(entry[field]);if(raw.length!==size)throw Error('Complete GI cache length: '+field);
 const bytes=giBytes32(raw);return half?new Uint16Array(bytes.buffer):bytes;
}
function exactGIState91(daySnapshot,artificialSnapshot,visibilityKey){
 if(!daySnapshot||!artificialSnapshot)return null;
 return JSON.stringify([daySnapshot,artificialSnapshot,visibilityKey,lx611,ly611,lz611]);
}
function validVisibility91(a){return giGuard35(a,atlas313.length/4)&&a.every(v=>v<=0x3c00);}
async function restoreCompleteGI91(signature,daySnapshot,artificialSnapshot,appliedKey){
 if(!signature)return false;
 const started=performance.now();let entry;
 try{
  entry=await giRead883(completeGIKey91,signature);
  if(!entry||!giValid885(completeGIKey91,entry,signature)){window.roomGIFast91={hit:false};return false;}
  const atlas=giDecode91(entry,'atlas',atlas313.byteLength),dir=giDecode91(entry,'dir',dirData346.byteLength),
   lamp=giDecode91(entry,'lamp',lampData374.byteLength),tv=giDecode91(entry,'tv',tvData376.byteLength),
   dynamic=giDecode91(entry,'dynamic',dyn334.byteLength,false),
   closed=giDecode91(entry,'closed',atlas313.byteLength/4),open=giDecode91(entry,'open',atlas313.byteLength/4);
  if(!giGuard35(atlas,atlas313.length)||!giGuard35(dir,dirData346.length)||!giGuard35(lamp,lampData374.length)||!giGuard35(tv,tvData376.length)||!validVisibility91(closed)||!validVisibility91(open))throw Error('Invalid full GI buffers');
  for(let i=3;i<dir.length;i+=4)if(dir[i]>0x3c00)throw Error('Invalid GI support confidence');
  if(daylightState832()!==daySnapshot||giState611()!==artificialSnapshot){window.roomLightingProgress800.stage='stale';return true;}
  const now=performance.now();
  blendTarget360={atlas,dir,start:now,from:atlas313.slice(),fromDir:dirData346.slice(),readyStart89:daylightReady832.value};
  tvBlend813={from:tvData376.slice(),to:tv,start:now};
  lampBlend375={from:lampData374.slice(),to:lamp,start:now,ready:lampReady374.value};
  cache358=null;localPass358=0;
  curtainCache551={closed,open,last:-1};updateCurtain551();
  dyn334.set(dynamic);dynamic334.needsUpdate=true;
  appliedVisibility884=appliedKey;
  window.roomVisibilityCache860={hit:true,applied:true,persistent:true};
  window.roomArtificialCache870={hit:true};
  window.roomGIFast91={hit:true,geometrySkipped:true,elapsedMs:Math.round(now-started)};
  window.roomLightingProgress800={stage:'ready',done:atlas313.length/4,total:atlas313.length/4,cacheHit:true,transportFast:true};
  return true;
 }catch(e){window.roomGIFast91={hit:false,error:String(e)};console.warn('Complete GI cache read',e);return false;}
}
function persistCompleteGI91(signature,daySnapshot,artificialSnapshot,lamp,tv,closed,open,dynamic){
 if(!signature||daylightState832()!==daySnapshot||giState611()!==artificialSnapshot||!validVisibility91(closed)||!validVisibility91(open))return false;
 // Exact terminal targets, not a partially blended visible atlas.
 const atlas=blendTarget360?.atlas??atlas313,dir=blendTarget360?.dir??dirData346;
 if(!giGuard35(atlas,atlas313.length)||!giGuard35(dir,dirData346.length)||!giGuard35(lamp,lampData374.length)||!giGuard35(tv,tvData376.length)||dynamic.length!==dyn334.length)return false;
 for(let i=3;i<dir.length;i+=4)if(dir[i]>0x3c00)return false;
 giWrite883(completeGIKey91,{signature,atlas:giEncode91(atlas),dir:giEncode91(dir),lamp:giEncode91(lamp),tv:giEncode91(tv),dynamic:giEncode91(dynamic),closed:giEncode91(closed),open:giEncode91(open)});
 return true;
}
'''
rep(anchor,helpers+anchor)
anchor2='const veil350=new T.Box3().setFromObject(cloth), veilZ350=(veil350.min.z+veil350.max.z)*.5;'
rep(anchor2,anchor2+'''
 const visibilityKey91=JSON.stringify([nx313,ny313,nz313,patches334,veil350.min.x,veil350.min.y,veil350.max.x,veil350.max.y,veilZ350,cloth.scale.x,cloth.position.x,curtain.opacity]);
 const fullSignature91=!dynamicOnly348&&!regions358?.length?exactGIState91(daySnapshot870,artificialSnapshot870,visibilityKey91):null;
 const appliedKey91=(daySnapshot870?daySnapshot870.split('|')[1]:state348())+'|'+visibilityKey91;
 if(fullSignature91&&await restoreCompleteGI91(fullSignature91,daySnapshot870,artificialSnapshot870,appliedKey91))return;
''')
rep('const visibilityKey860=JSON.stringify([nx313,ny313,nz313,patches334,veil350.min.x,veil350.min.y,veil350.max.x,veil350.max.y,veilZ350,cloth.scale.x,cloth.position.x,curtain.opacity]);',
    'const visibilityKey860=visibilityKey91;')
rep('const appliedKey884=(daySnapshot870 ? daySnapshot870.split(\'|\')[1] : state348())+\'|\'+visibilityKey860;',
    'const appliedKey884=appliedKey91;')
rep('window.roomVisibilityCache860={hit:true,applied:true};\n window.roomLightingProgress800.done=window.roomLightingProgress800.total;',
    '''window.roomVisibilityCache860={hit:true,applied:true};
 if(curtainCache551)persistCompleteGI91(fullSignature91,daySnapshot870,artificialSnapshot870,smooth375,tvSmooth376,curtainCache551.closed,curtainCache551.open,dyn334);
 window.roomLightingProgress800.done=window.roomLightingProgress800.total;''')
rep('dyn334.set(next348);dynamic334.needsUpdate=true;window.roomLightingProgress800.stage="ready";',
    '''dyn334.set(next348);dynamic334.needsUpdate=true;window.roomLightingProgress800.stage="ready";
 persistCompleteGI91(fullSignature91,daySnapshot870,artificialSnapshot870,smooth375,tvSmooth376,day349,open349,next348);''')
rep('version:"9.1-dev",stage:4','version:"9.1-dev",stage:5')
out.write_text(s)
print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
