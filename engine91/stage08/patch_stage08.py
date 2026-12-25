"""Room 9.1 stage 08: make full cache durability observable and awaited."""
from pathlib import Path
import hashlib,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='ad4c9ed486c7ff7a28960ea3bf6a2a74d1e20196ab310b9d60c20a71fc2e1052'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep("const id=key+'|'+entry.signature;void (async()=>{try{","const id=key+'|'+entry.signature;return (async()=>{try{")
rep("}};});}catch(e){try{localStorage.setItem(key,JSON.stringify(entry));}catch(e){console.warn('GI persistent cache write',e);}}})();}",
    """}};});return {ok:true,storage:'indexeddb'};}catch(e){try{localStorage.setItem(key,JSON.stringify(entry));return {ok:true,storage:'localStorage'};}catch(fallback){console.warn('GI persistent cache write',fallback);return {ok:false,reason:String(fallback)};}}})();}""")
rep('function persistCompleteGI91(signature,daySnapshot,artificialSnapshot,lamp,tv,closed,open,dynamic){','async function persistCompleteGI91(signature,daySnapshot,artificialSnapshot,lamp,tv,closed,open,dynamic){')
rep('if(!signature||daylightState832()!==daySnapshot||giState611()!==artificialSnapshot||!validVisibility91(closed)||!validVisibility91(open))return false;',
    '''const fail=reason=>{window.roomGICompletePersist91={ok:false,reason};return false;};
 if(!signature)return fail('not a complete-state bake');
 if(daylightState832()!==daySnapshot||giState611()!==artificialSnapshot)return fail('state changed during bake');
 if(!validVisibility91(closed)||!validVisibility91(open))return fail('invalid visibility');''')
rep('if(!giGuard35(atlas,atlas313.length)||!giGuard35(dir,dirData346.length)||!giGuard35(lamp,lampData374.length)||!giGuard35(tv,tvData376.length)||dynamic.length!==dyn334.length)return false;',
    'if(!giGuard35(atlas,atlas313.length)||!giGuard35(dir,dirData346.length)||!giGuard35(lamp,lampData374.length)||!giGuard35(tv,tvData376.length)||dynamic.length!==dyn334.length)return fail("invalid transport buffers");')
rep('for(let i=3;i<dir.length;i+=4)if(dir[i]>0x3c00)return false;',
    'for(let i=3;i<dir.length;i+=4)if(dir[i]>0x3c00)return fail("invalid confidence");')
rep("giWrite883(completeGIKey91,{signature,atlas:giEncode91(atlas),dir:giEncode91(dir),lamp:giEncode91(lamp),tv:giEncode91(tv),dynamic:giEncode91(dynamic),closed:giEncode91(closed),open:giEncode91(open)});\n return true;",
    """const entry={signature,atlas:giEncode91(atlas),dir:giEncode91(dir),lamp:giEncode91(lamp),tv:giEncode91(tv),dynamic:giEncode91(dynamic),closed:giEncode91(closed),open:giEncode91(open)};
 const started=performance.now();
 window.roomGICompletePersist91={ok:false,pending:true};
 const saved=await giWrite883(completeGIKey91,entry);
 window.roomGICompletePersist91={...saved,elapsedMs:Math.round(performance.now()-started),bytes:giEntryBytes89(entry)};
 return !!saved?.ok;""")
rep('if(curtainCache551)persistCompleteGI91(', 'if(curtainCache551)await persistCompleteGI91(')
rep(' persistCompleteGI91(fullSignature91,daySnapshot870,artificialSnapshot870,smooth375,tvSmooth376,day349,open349,next348);',
    ' await persistCompleteGI91(fullSignature91,daySnapshot870,artificialSnapshot870,smooth375,tvSmooth376,day349,open349,next348);')
rep('version:"9.1-dev",stage:7','version:"9.1-dev",stage:8')
out.write_text(s)
print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
