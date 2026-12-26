"""Stage27: owner's correction — exactly one folded pillow."""
from pathlib import Path
import hashlib,sys
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=='7685c35562af877d907966968a1cf12f7e148fe788c9931043e2657a031b5225'
s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('version:"9.1-dev",stage:26','version:"9.1-dev",stage:27')
rep('grouped-geometry91-stage26-photo-furniture|','grouped-geometry91-stage27-photo-furniture|')
rep('// Two independently slumped floral pillows, each a closed thin shell.','// One asymmetrically folded floral pillow: a single connected closed fabric shell.')
rep(''' const dent=.032*Math.exp(-Math.pow((u+.08)/.25,2))*Math.pow((v+1)/2,2);
 const height=.18*v-dent+.035*u*v+.018*Math.sin(u*8+v*3)*fullness;''',''' // The apparent second cushion in the photograph is a fold in the same pillow.
 const foldTop105=Math.exp(-((u+.38)**2)/.26)*T.MathUtils.smoothstep(v,.05,1);
 const dent=.034*Math.exp(-Math.pow((u+.06)/.28,2))*Math.pow((v+1)/2,2);
 const height=.195*v-dent-.064*foldTop105+.025*u*v+.010*Math.sin(u*5+v*3)*fullness;''')
rep(''' pv.push(-.90-.085*v+side*Math.max(.003,.004+.080*fullness+fold),.779+height,-1.43+.235*u*(.91+.09*Math.abs(v)));''',''' // Broad top fold turns toward the mattress without a disconnected duplicate.
 const frontFold105=.068*foldTop105+.013*Math.sin(v*9+u*5)*fullness;
 pv.push(-.90-.085*v+frontFold105+side*Math.max(.003,.004+.086*fullness+fold),.779+height,-1.57+.352*u*(.91+.09*Math.abs(v))+.018*foldTop105);''')
rep('firstPillow105.name="Bed pillow right";','firstPillow105.name="Bed pillow single slumped";')
a=s.index('const secondPillowG105=pillowG.clone()')
b=s.index('// Floral upper sheet beneath the pillows',a)
s=s[:a]+s[b:].replace('// Floral upper sheet beneath the pillows','// Floral upper sheet beneath the single folded pillow',1)
# The actual sweep audit found intersecting closed angled leaves and a
# ~42 mm overlap at full central-door swing. Shift hinge axis to the
# concealed hardware line and provide clearance without moving closed leaves.
rep('hinge.position.set(i===2?w/2:-w/2,0,0);const parts=g.children.filter(o=>o.position.z>=0&&o.position.y<2.4);g.add(hinge);for(const o of parts){hinge.add(o);o.position.x-=hinge.position.x;}','hinge.position.set((i===2?1:-1)*(w/2-.030),0,.020);hinge.userData.wardrobeWidth105=w;const parts=g.children.filter(o=>o.position.z>=0&&o.position.y<2.4);g.add(hinge);for(const o of parts){hinge.add(o);o.position.x-=hinge.position.x;o.position.z-=hinge.position.z;}')
rep('w=Math.abs(g.position.x)*2, d=','w=g.userData.wardrobeWidth105??Math.abs(g.position.x)*2, d=')
rep('const w=Math.abs(f.g.position.x)*2;const door=f.parts.find(o=>o.isMesh&&o.material===wm&&Math.abs(o.position.y-1.21)<.001&&Math.abs(o.position.z-.015)<.002);','const w=f.g.userData.wardrobeWidth105??Math.abs(f.g.position.x)*2;const door=f.parts.find(o=>o.isMesh&&o.material===wm&&Math.abs(o.position.y-1.21)<.001&&Math.abs(o.position.z+f.g.position.z-.015)<.002);')
rep('door.geometry=profile420(w-.012,2.34,.045,','door.geometry=profile420(w-.038,2.34,.045,')
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
