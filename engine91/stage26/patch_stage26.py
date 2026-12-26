"""Stage26: remove observed legacy seam interference, refine furniture silhouettes."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='d567b39804f2358be6b0e5220abab3a78793322e55d28b6b5b34771a246cff68'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:25','version:"9.1-dev",stage:26')
rep('grouped-geometry91-stage25-photo-furniture|','grouped-geometry91-stage26-photo-furniture|')
# Visual before/after geometry renders revealed old fixed three-drawer seams
# crossing the new four fronts and plinth. The solid beveled fronts already
# provide genuine gaps; remove the obsolete decorative planes/rails.
rep(''' // Drawer shadow gaps and edge banding, on the exposed front only.
 for(let i=0;i<3;i++){
  const y=.16+i*.25;
  for(const q of [-1,1])rounded(0,y+q*.108,.268,1.015,.003,.002,seam47,dresser,.0008);
  for(const q of [-1,1])rounded(q*.513,y,.268,.003,.208,.002,edge47,dresser,.0008);
 }''',''' // The four physical drawer fronts and their real gaps supersede
 // the old stationary three-drawer trim; no coplanar decorative rails.''')
# Preserve complete outside footprint; redistribute the corner joints to
# get a less pinched center diagonal as in the actual photo.
rep('const fronts=[[1.76,1.22,1.76,1.94],[1.76,1.94,1.48,2.20],[1.48,2.20,.98,2.20]];','const fronts=[[1.76,1.22,1.76,1.85],[1.76,1.85,1.45,2.20],[1.45,2.20,.98,2.20]];')
rep('Math.hypot(.28,.26)','Math.hypot(.31,.35)')
# One recessed wooden lid per section, not overlapping three coincident
# tiers of the connected decorative crown. Match existing case envelope.
rep('for(const [yy,hh] of [[2.435,.025],[2.455,.018],[2.475,.022]])rounded(0,yy,-dep/2,w-.006,hh,dep-.006,wm,g,.003);g.userData.referenceFurniture105="wardrobe";','const lid105=rounded(0,2.429,-dep/2-.012,w-.008,.018,dep-.038,wm,g,.002);lid105.name="Wardrobe recessed lid";g.userData.referenceFurniture105="wardrobe";')
# Photo shows broad compression, not the previous high-frequency
# checkerboard-like pillow corrugation on the neutral geometry render.
rep('const fold=(.009*Math.sin(u*19+v*7)+.008*Math.sin(u*9-v*13)+.005*Math.sin(u*33+v*19))*fullness-.009*gather*Math.pow(.5+.5*Math.sin(v*29+u*8),4);','const fold=(.005*Math.sin(u*10+v*5)+.004*Math.sin(u*7-v*8)+.0015*Math.sin(u*23+v*17))*fullness-.007*gather*Math.pow(.5+.5*Math.sin(v*18+u*5),4)-.010*Math.exp(-((u+.3-.15*Math.sin(v*4))**2)/.08)*fullness;')
# Vary the actual sewn foot hem in x/y, not a flat rectangular sheet edge.
rep('const x=-.40+span*1.265+.098*Math.sin(foot*Math.PI/2)+.017*foot;','const x=-.40+span*1.265+.098*Math.sin(foot*Math.PI/2)+.017*foot+foot*foot*(.018*Math.sin(vside*6.2+1.1)+.012*vside);')
rep('const y=Math.max(.052,.605+rumple*(1-foot*.75)+transverse*(1-foot)-drape+.012*Math.sin(vside*17+foot*6)*foot);','const y=Math.max(.052,.605+rumple*(1-foot*.75)+transverse*(1-foot)-drape+.012*Math.sin(vside*17+foot*6)*foot+.025*Math.sin(vside*7.5+.8)*foot*foot);')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
