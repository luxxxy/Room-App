"""Exact stage77 only. Run outside the repository. Never overwrite input/output."""
import hashlib,sys,re,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
REDACTED='406d9ed2db3b880ba3e75a3893c0079b42ebb904bc8770940ac9637b910d0dba'
ORIGINAL='a7a4882354711ac02c6c8ba0e6778241eb13fdf8342bcafe5eaee3ed83ca9dba'
OUTPUT='5168bcdf715fe41374e63377aea865c6b3f3bcf28bd0f09804d27d66d1aa74a1'
HELPER='b37debaeba6ae9d44fa1c1cc68b45e586a0cc92001a4847f91ef363178091949'
def sha(b):return hashlib.sha256(b).hexdigest()
def patch(raw):
    digest=sha(raw)
    if digest not in (REDACTED,ORIGINAL): raise ValueError('stage77 input SHA mismatch')
    helper=(ROOT/'helper.js').read_bytes()
    if sha(helper)!=HELPER:raise ValueError('helper SHA mismatch')
    s=raw.decode()
    def rep(a,b,n=1):
        nonlocal s
        if s.count(a)!=n: raise ValueError((a[:80],s.count(a),n))
        s=s.replace(a,b)
    def before(a,b,n=1):rep(a,b+a,n)
    before('function snapshotGI36(full)',helper.decode()+'\n')
    rep('busy348=true;window.roomBakeRuns870','busy348=true;begin92(backup36);window.roomBakeRuns870')
    before('contactData108.set(next);','rememberContact92();')
    before('appliedVisibility884=appliedKey884;','rememberVisibility92();')
    before('dyn334.set(dynamic);','rememberVisibility92();')
    before('window.roomGIRollbacks36=', 'undo92(b);')
    before('window.roomGIBackupBytes38=0;busy348=false;', 'tx92=null;')
    before('e.preventDefault();resetInput547();','context92++;')
    before('if((daySnapshot870&&daylightState832(geo)',"if(tx92&&tx92.epoch!==context92)throw Object.assign(Error('context lost'),{roomGIStale113:true});")
    before('if(window.roomLightingProgress800.stage==="stale")','if(tx92.epoch!==context92)throw Object.assign(Error("context lost"),{roomGIStale113:true});')
    # Never race a function which publishes atlases. Only isolate optional storage waits.
    for expr,label in [
        ('giRead883(completeGIKey91,signature)','complete'),
        ('readShippedGI104(signature)','seed'),
        ('giRead883(cacheKey850,signature850)','day'),
        ('giRead883(artificialKey870,artificialSignature870)','artificial'),
        ('giWrite883(completeGIKey91,entry)','persist')]:
        rep('await '+expr,"await optional92("+expr+",'"+label+"')")
    rep('await checkpointLoad887(checkpoint886);',"""const isolated92={key:checkpointKey886,parts:new Map()};
 if(await optional92(checkpointLoad887(isolated92).then(()=>true),'checkpoint')){
  for(const [z,part] of isolated92.parts)if(!checkpoint886.parts.has(z))checkpoint886.parts.set(z,part);
 }
 checkStale113(true);""")
    rep('window.roomGICompletePersist91={...saved,fingerprint','window.roomGICompletePersist91={...(saved??{ok:false,reason:"storage timeout"}),fingerprint')
    # Each worker instance owns its messages. The day pool additionally reuses
    # a worker for multiple jobs of identical length, so echo exact slice IDs.
    rep('self.postMessage({rgb,mom},[rgb.buffer,mom.buffer])','self.postMessage({zStart,zEnd,rgb,mom},[rgb.buffer,mom.buffer])')
    rep("if(e.data.rgb?.length!==(zEnd-zStart)*stride||e.data.mom?.length!==(zEnd-zStart)*stride)throw Error('GI worker size');const part886={zStart,zEnd,...e.data};","if(!validPart92(e.data,job,stride))throw Error('GI worker tuple');const part886={zStart,zEnd,rgb:e.data.rgb,mom:e.data.mom};")
    rep("if(r&&r.zEnd===job.zEnd&&r.rgb.length===(job.zEnd-job.zStart)*stride&&r.mom.length===r.rgb.length)","if(r&&validPart92(r,job,stride))")
    rep('let poolFailed888=false;', 'let poolFailed888=false;const owner92=tx92;')
    rep('if(settled||poolFailed888||worker!==current)return;', 'if(settled||poolFailed888||worker!==current||tx92!==owner92)return;')
    rep('const next=()=>{clearTimeout(timer);progress[j]=0;', 'const next=()=>{if(settled||tx92!==owner92)return;clearTimeout(timer);progress[j]=0;')
    rep('heartbeat();worker.postMessage(job);};','heartbeat();try{worker.postMessage(job);}catch(e){fail(e);}};')
    for kind in ['Artificial GI','visibility']:
        # A terminated worker must not be able to publish even a queued progress/preview.
        marker="const result=await watchStale113(new Promise((resolve,reject)=>{const heartbeat=()=>{clearTimeout(timer);timer=setTimeout(()=>reject("+("Error('Artificial GI stalled')" if kind.startswith('A') else "new Error('visibility stalled')")
        before(marker,'const owner92=tx92;')
    for a in ['if(e.data.zPreview115!==undefined)','if(e.data.error)reject(new Error(e.data.error));else if(e.data.next348)']:
        rep('worker.onmessage=e=>{'+a,'worker.onmessage=e=>{if(owner92!==tx92||!worker||worker.onmessage==null)return;'+a)
    for term in ['if(worker)worker.terminate();','worker?.terminate();']:
        rep('finally{clearTimeout(timer);'+term+'if(url)URL.revokeObjectURL(url);}', 'finally{clearTimeout(timer);if(worker){worker.onmessage=worker.onerror=worker.onmessageerror=null;worker.terminate();}if(url)URL.revokeObjectURL(url);}')
    # Worker budget
    for action in ["reject(Error('BVH worker timeout'))","fail(Error('GI worker stalled'))","reject(Error('Artificial GI stalled'))","reject(new Error('visibility stalled'))"]:
        rep("timer=setTimeout(()=>"+action+",","timer=deadline92(()=>"+action+",")
    # Disarm callbacks before entering fallback, including captured references.
    rep('const workers=[],timers=[];let url;', 'const workers=[],timers=[];let url,poolFailed888=false;')
    rep('let poolFailed888=false;const owner92=tx92;', 'const owner92=tx92;')
    before('for(const timer of timers)clearTimeout(timer);','poolFailed888=true;')
    rep('if(settled||poolFailed888)return;stop();', 'if(settled||poolFailed888||owner92!==tx92)return;stop();')
    rep('const current=worker;\n worker.onerror','const current=worker;let initialized92=false;\n worker.onerror')
    rep('if(e.data.ready){if(job)',"if(e.data.ready){if(initialized92)throw Error('duplicate ready');initialized92=true;if(job)")
    rep('if(!job)throw Error(\'GI worker unexpected result\')',"if(!job||!initialized92)throw Error('GI worker unexpected result')")
    before('if(result.lampNext374?.length',"""if(![result.lampNext374,result.tvNext376].every(v=>v instanceof Float32Array&&v.every(Number.isFinite)))throw Error('Nonfinite artificial GI');
 """)
    # Keep progress reporting independent from the transaction's internal stage.
    rep("const p=window.roomLightingProgress800,e=document.getElementById('lightProgress800');","const p=window.roomGIDisplay92?.(window.roomLightingProgress800)??window.roomLightingProgress800,e=document.getElementById('lightProgress800');")
    before('const labels={geometry:',"""const status92={dirty92:'Изменена сцена, ожидается пересчёт',finishing92:'Завершение расчёта',applying92:'Применение карт',reused92:'Восстановлены актуальные карты',stale:'Устаревший расчёт отменён',error:'Ошибка расчёта, повтор с задержкой'};
 if(status92[p.stage]){window.roomBakePercent881=p.stage==='reused92'?100:0;e.textContent='GI: '+status92[p.stage];return;}
 """)
    before("if(p.stage==='ready')window.roomBakePercent881=100;", "if(p.stage!=='ready')window.roomBakePercent881=Math.min(99,window.roomBakePercent881||0);")
    data=s.encode()
    if digest==REDACTED and sha(data)!=OUTPUT:raise ValueError('output SHA mismatch')
    modules=re.findall('<script type="module">(.*?)</script>',s,re.S)
    if len(modules)!=1:raise ValueError('module count')
    subprocess.run(['node','--input-type=module','--check'],input=modules[0].encode(),stderr=subprocess.DEVNULL,check=True)
    return data
if __name__=='__main__':
    a,b=map(Path,sys.argv[1:])
    raw=a.read_bytes();data=patch(raw)
    with b.open('xb') as f:f.write(data)
    if sha(b.read_bytes())!=sha(data):raise IOError('write mismatch')
    print(sha(raw),'->',sha(data))
