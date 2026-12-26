from pathlib import Path
import hashlib,sys
src,dst=map(Path,sys.argv[1:])
assert hashlib.sha256(src.read_bytes()).hexdigest()=='5839c846d8b62caa8da850d169b77a483a1e3e55a1c3245a205900a3cd7697ce'
s=src.read_text()
def unique(t,a):
 if t.count(a)!=1:raise ValueError(a)
 return t.index(a)
def swap(t,a,b):
 unique(t,a)
 return t.replace(a,b)
def cut(t,a,b):return t[unique(t,a):unique(t,b)]
body=cut(s,'function motion118(t){','function tick348(t){')
art=cut(body,'if(!previewArt118.has(a))','s.artificial++;')
day=cut(body,'if(!preview118.has(a))','if(performance.now()-start>=2)break;\n')
transport=cut(body,'function fabricTransmission831(','  visibility313.needsUpdate=dirTex346.needsUpdate=true;')
transport=swap(transport,'(frameAvg840>33?1:2)','q.count')
transport=swap(transport,art+'s.artificial++;if(performance.now()-start>=2)break;','out.push({art,a,hit,gain,gainTV});')
transport=swap(transport,day+'if(performance.now()-start>=2)break;','out.push({art,a,hit,g,d});')
read=lambda f:Path(__file__).with_name(f).read_text()
worker=swap(read('worker.js'),'/*TRANSPORT*/',transport)
main=swap(swap(read('main.js'),'/*ART*/',art),'/*DAY*/',day)
fallback=body.replace('function motion118(t){','function motionFallback119(t){',1).replace('const m=motion118,s=stats118;','const m=motionFallback119,s=stats118;',1)
s=swap(s,body,worker+'\n'+main+'\n'+fallback+'\n')
s=swap(s,'function clearMotion118(){','function clearMotion118(){\n epoch119++;')

s=swap(s,'requestAnimationFrame(loop)}async function start277','nextFrame119()}async function start277')
dst.open('x').write(s)
