"""Room 9.1 stage10: avoid per-triangle closures/temporary allocations in GI collection."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='e746fbd78b9d40e0518e05b3ebbbe0f2fc178745832b260c681306b93dab4fac'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('''    const p=pts[idx?idx.getX(i):i],q=pts[idx?idx.getX(i+1):i+1],r=pts[idx?idx.getX(i+2):i+2];
    if(!p||!q||!r)continue;
    const mn=p.map((v,k)=>Math.min(v,q[k],r[k])),mx=p.map((v,k)=>Math.max(v,q[k],r[k]));
    if(mn[0]<-2.7||mx[0]>2.7||mn[1]<-.1||mx[1]>2.8||mn[2]<-3.2||mx[2]>3.1)continue;
    const e=q.map((v,k)=>v-p[k]),f=r.map((v,k)=>v-p[k]),nn=[e[1]*f[2]-e[2]*f[1],e[2]*f[0]-e[0]*f[2],e[0]*f[1]-e[1]*f[0]],l=Math.hypot(...nn);
    if(!Number.isFinite(l)||l<1e-8)continue;
    const uv=span.data&&g.attributes.uv?[0,1,2].flatMap(j=>{const k=idx?idx.getX(i+j):i+j;return [g.attributes.uv.getX(k),g.attributes.uv.getY(k)];}):null;
    tris320.push({p,e,f,n:nn.map(v=>v/l),mn,mx,mat:span.mat,uv,tex:span.tex,data:span.data,base:span.base});audit.triangles++;''','''    // Compute each index once. Preserve all IEEE-754 operations, triangle
    // order, winding, albedo/UVs and world positions of the original collector.
    const ia=idx?idx.getX(i):i,ib=idx?idx.getX(i+1):i+1,ic=idx?idx.getX(i+2):i+2;
    const p=pts[ia],q=pts[ib],r=pts[ic];if(!p||!q||!r)continue;
    const xmin=Math.min(p[0],q[0],r[0]),xmax=Math.max(p[0],q[0],r[0]),
      ymin=Math.min(p[1],q[1],r[1]),ymax=Math.max(p[1],q[1],r[1]),
      zmin=Math.min(p[2],q[2],r[2]),zmax=Math.max(p[2],q[2],r[2]);
    if(xmin<-2.7||xmax>2.7||ymin<-.1||ymax>2.8||zmin<-3.2||zmax>3.1)continue;
    const ex=q[0]-p[0],ey=q[1]-p[1],ez=q[2]-p[2],fx=r[0]-p[0],fy=r[1]-p[1],fz=r[2]-p[2];
    const nx=ey*fz-ez*fy,ny=ez*fx-ex*fz,nz=ex*fy-ey*fx,l=Math.hypot(nx,ny,nz);
    if(!Number.isFinite(l)||l<1e-8)continue;
    const u=g.attributes.uv,uv=span.data&&u?[u.getX(ia),u.getY(ia),u.getX(ib),u.getY(ib),u.getX(ic),u.getY(ic)]:null;
    tris320.push({p,e:[ex,ey,ez],f:[fx,fy,fz],n:[nx/l,ny/l,nz/l],mn:[xmin,ymin,zmin],mx:[xmax,ymax,zmax],mat:span.mat,uv,tex:span.tex,data:span.data,base:span.base});audit.triangles++;''')
# Same two-sided interval proven in stage01, now for artificial smoothing.
rep('vis14=(ray320(p,d,steps375[k]-.008)||ray320(p.map((v,a)=>v+d[a]*steps375[k]),d.map(v=>-v),steps375[k]-.008))?2:1;',
    'const opposite=p.slice();opposite[k]+=sign*steps375[k];vis14=blockedSegment91(p,opposite,d,steps375[k],.008)?2:1;')
rep('version:"9.1-dev",stage:9','version:"9.1-dev",stage:10')
out=Path(sys.argv[2]);out.write_text(s)
print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
