"""Apply to original stage74 only. No rebase or in-place writes."""
from pathlib import Path
import hashlib,sys,json,subprocess,re
root=Path(__file__).resolve().parent
def sha(data): return hashlib.sha256(data).hexdigest()
def helper(name,digest):
    data=(root/name).read_bytes()
    if sha(data)!=digest:raise ValueError('helper digest mismatch')
    return data.decode()
def swap(s,a,b):
    if s.count(a)!=1: raise ValueError(f'expected unique anchor: {a[:80]}')
    return s.replace(a,b)
def verify74(s):
    # Reverse the ONLY two edits after stage74's authenticated closure helper.
    raw=swap(s,'stage:74','stage:73')
    raw=swap(raw,'grouped-geometry91-stage74-center-closure|','grouped-geometry91-stage73-contextual-interactions|')
    if sha(raw.encode())!='c6c40d57dcf5fafaa38cb2d5db789cee8724d83ebac099bf15b0b426d7ea0b9a':
        raise ValueError('not c596317 stage74')
def stage77(s):
    anchor='function loop(t){'
    s=swap(s,anchor,helper('stage77.js','c473388e6dbe118459bc5372019b05e6ffbf6baf3afa8263c09cf3741035ca92')+anchor)
    return swap(s,'loop.lastFanShadow=t;r.shadowMap.needsUpdate=true;', 'loop.lastFanShadow=t;fanShadow77();')
def stage78(s):
    old="""if(changed('probe','probeSize','probePairDelay','probeIdle','probeRefresh','mirrorSize','mirrorMSAA','mirrorRate','ceilingMirror','tvMirror','fov','limitMaterialEnv','fastTransparency','clockEnergy','lampEnergy','tvEnergy','indirectEnergy','softShadow','sun','lamp','moonShadowSize','tvShadow','sunShadows','lampShadows','moonShadows','relief','aniso','textureFilter')){reflectionRevision91++;envLevel278=-1;key350='';pending356=null;}"""
    s=swap(s,old,'invalidate78(changed);')
    s=swap(s,'let reflectionRevision91=0;', 'let reflectionRevision91=0;\n'+helper('stage78.js','0d9d4a320616aeb8136ce56ad72821ce3720e38390eabd6ebca8f5735226980c'))
    for anchor in ['state91.revision!==reflectionRevision91','key,reflectionRevision91))','state91.revision=reflectionRevision91;']:
        s=swap(s,anchor,anchor.replace('reflectionRevision91','revision78(kind93)'))
    # A moving prop can change after tick348's 400ms poll, between cube captures.
    # Never combine two captures based on the stale polled signature.
    return swap(s,"const key=signature348+'|'","const key=probeGeometry78()+'|'")
def main():
    src,dest=map(Path,sys.argv[1:])
    raw=src.read_bytes()
    s=raw.decode()
    verify74(s)
    outputs={}
    records={}
    for n,fn in [(77,stage77),(78,stage78)]:
        before=s
        s=swap(fn(s),f'stage:{74 if n==77 else 77}',f'stage:{n}')
        modules=re.findall(r'<script\b[^>]*type=["\x27]module["\x27][^>]*>(.*?)</script>',s,re.S)
        if not modules: raise ValueError('missing JS module')
        for module in modules:
            subprocess.run(['node','--input-type=module','--check'],input=module.encode(),check=True,stderr=subprocess.DEVNULL)
        outputs[n]=s.encode()
        records[n]={'input':sha(before.encode()),'output':sha(outputs[n])}
    dest.mkdir(parents=True,exist_ok=False)
    for n,data in outputs.items():
        d=dest/f'stage{n}'
        d.mkdir()
        (d/'room.html').write_bytes(data)
        if sha((d/'room.html').read_bytes())!=records[n]['output']:raise IOError('write mismatch')
    report=json.dumps(records,indent=2)
    (dest/'sha256.json').write_text(report)
    print(report)
if __name__=='__main__':main()
