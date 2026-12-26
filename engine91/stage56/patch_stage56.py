"""TEST10 fixed wardrobe interiors. Private photo bytes not used. Exact guarded anchors."""
from pathlib import Path
import sys,hashlib,re
src,dst=map(Path,sys.argv[1:3]);raw=src.read_bytes();s=raw.decode();original=s
assert hashlib.sha256(raw).hexdigest()=='8dc0386bde9f58bc7b38037b1673f446aae729a4838df7d3ac4afafbc0897d93'
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b)
# Remove only original wardrobe placeholder shelf joinery and hanging rails; untouched door and drawer profile.
rep('for(const y of [.42,1.78])rounded(0,y,-.021,w-.057,.033,.026,wm,body,.003);','/* TEST10 shelf joinery provided by wardrobe interior builder */')
rep('for(const y of [.42,1.78])rounded(0,y,-.012,w-.065,.023,.022,edge42,parent,.003);\n   const a=-(w-.09)/2,b=(w-.09)/2;\n   rod([a,1.65,-depth],[b,1.65,-depth],.011,steel42,parent);\n   for(const q of [-1,1]){const cap=mesh(new T.CylinderGeometry(.019,.019,.012,24),steel42,q*(w-.075)/2,1.65,-depth,parent);cap.rotation.z=Math.PI/2;}','/* TEST10 center rail and shelf nosings provided by interior builder */')
a='for(const f of furniture34){const g=f.g.parent;\nif(f.label===\'Шкаф\'){';b="}else if(f.label.includes('Нижняя')){";assert s.count(a)==1
start=s.index(a);end=s.index(b,start)
new=Path(__file__).with_name('interior125.js').read_text()+'\n'+a+"\n const idx=fronts.findIndex(([a,b,c,d])=>Math.abs(g.position.x-(a+c)/2)<.0001&&Math.abs(g.position.z-(b+d)/2)<.0001);if(idx<0)continue;const [a,b,c,d]=fronts[idx],w=Math.hypot(c-a,d-b),dep=idx===1?.40:.53;\n for(const o of [...g.children])if(o.isMesh&&[.42,1.78].some(y=>Math.abs(o.position.y-y)<.001))g.remove(o);\n buildWardrobe125(g,idx,w,dep);\n"
s=s[:start]+new+s[end:]
assert re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',s)==re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',original)
assert re.findall(r'version:"9\.1-dev",stage:\d+',s)==re.findall(r'version:"9\.1-dev",stage:\d+',original)
rep('version:"9.1-dev",stage:55','version:"9.1-dev",stage:56')
rep('grouped-geometry91-stage55-floor126|','grouped-geometry91-stage56-floor126-wardrobe125|')
dst.write_text(s);print(dst,len(s),hashlib.sha256(dst.read_bytes()).hexdigest())
