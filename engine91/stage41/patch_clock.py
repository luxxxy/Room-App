from pathlib import Path
import sys
if len(sys.argv)!=3: raise SystemExit("patch_clock.py INPUT.html NEW_OUTPUT.html")
src=Path(sys.argv[1]).read_text()
def change(a,b):
    global src
    if src.count(a)!=1: raise ValueError((a,src.count(a)))
    src=src.replace(a,b)
code=Path(__file__).with_name('clock.js').read_text()
a='dresser.add(clockLight324,clockLight324.target);'
change(a,a+'\n'+code)
a='if(!o.isMesh||o.isInstancedMesh||o.isSkinnedMesh||!p||Array.isArray(o.material)'
change(a,'if(clockReceivers91.has(o)||'+a[3:])
a='prepareRigidBatches103();\nconst renderBase103'
change(a,'installClockReturn91();\n'+a)
a='clockLight324.intensity=clockTarget60;'
change(a,a+'updateClockReturn91();')
with Path(sys.argv[2]).open('x') as out: out.write(src)
