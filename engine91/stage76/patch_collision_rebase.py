import hashlib,sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
expected="259e866eccebf7bb3a13f80f77a565a3b6e97dccfc1c6e86710cb89f4c0ff5e7"
if len(sys.argv)>3:
 assert len(sys.argv)==5 and sys.argv[3]=="--rebase" and len(sys.argv[4])==64, "Use --rebase EXPECTED_INPUT_SHA256"
 expected=sys.argv[4]
raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()==expected
s=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b)
rep('function block(x,z,w,d){obstacles.push([x,z,w/2,d/2])}', 'function block(x,z,w,d,kind){obstacles.push([x,z,w/2,d/2,kind])}')
rep('block(-.12,-1.57,2.02,.83);','block(-.12,-1.57,2.02,.83,"bed-player-geometry");')
rep('gravity:9.81,jump:2.8,stand:1.70','gravity:9.81,jump:3.70,stand:1.70')
rep('  if(!p.grounded||p.vY>0){const v0=p.vY;p.vY-=S.gravity*h;let y=p.feetY+(v0+p.vY)*.5*h;\n   const maxFeet=Math.max(0,world.clearance(p.x,p.z,p.feetY)-p.height);\n   if(y>maxFeet){y=maxFeet;p.vY=Math.min(0,p.vY);}\n   if(y<=0&&p.vY<=0){p.feetY=0;p.vY=0;p.grounded=true;}else{p.feetY=Math.max(0,y);p.grounded=false;}\n  }else{p.feetY=0;p.vY=0;}','''  // Only land on a surface crossed while descending. Walking beyond its
  // footprint removes support and begins gravity, rather than snapping to floor.
  const support=world.support?world.support(p.x,p.z,p.feetY+.012):0;
  if(p.grounded&&p.vY<=0&&p.feetY>support+.012)p.grounded=false;
  if(!p.grounded||p.vY>0){const v0=p.vY;p.vY-=S.gravity*h;let y=p.feetY+(v0+p.vY)*.5*h;
   const maxFeet=Math.max(p.feetY,world.clearance(p.x,p.z,p.feetY)-p.height);
   if(y>maxFeet){y=maxFeet;p.vY=Math.min(0,p.vY);}
   if(y<=support&&p.vY<=0){p.feetY=support;p.vY=0;p.grounded=true;}else{p.feetY=Math.max(0,y);p.grounded=false;}
  }else{p.feetY=support;p.vY=0;}''')
rep('roomCeiling:2.64};','roomCeiling:2.64,bed:[]};')
rep('scratch.copy(b).applyMatrix4(o.matrixWorld);let root=o;', '''scratch.copy(b).applyMatrix4(o.matrixWorld);
  // The actual mattress and padded structure are physical collision volumes.
  // Loose linen, decorative stitches and hanging duvet are not rigid walls.
  if(o.userData.referenceFurniture105==='bed'){
   const n=o.name, mattress=n==='Bed mattress', rigid=mattress||n==='Bed sculpted leather arm'||n==='Bed flat leather headboard'||n==='Bed pillow single slumped';
   if(rigid){const v=scratch.clone();if(mattress)v.min.y=0;playerCollision132.bed.push({box:v,standable:mattress,name:n});}
   return;
  }
  let root=o;''')
rep('function playerClearance132(x,z,feet){let top=PLAYER132.ceiling;', '''function playerClearance132(x,z,feet){let top=PLAYER132.ceiling;
 // Below a raised bed component, preserve head clearance. Side intersections
 // are handled separately by the capsule volume, not as phantom ceilings.
 for(const {box:b} of playerCollision132.bed)if(b.min.y>feet+.005&&playerNearBox132(b,x,z))top=Math.min(top,b.min.y-.008);''')
rep('const playerWorld132={clearance:playerClearance132,free(x,z,feet,height){return free(x,z)&&movingFree247(x,z)&&feet+height<=playerClearance132(x,z,feet)+.0001;}};', '''function playerFloorFree132(x,z){
 const inside=x>-2.32&&x<2.32&&z>-2.67&&z<2.67,passage=x>-3.52&&x<=-2.32&&z>2.00&&z<2.67;
 if(!inside&&!passage)return false;
 // Narrow legitimate diagonal passages use a circular capsule footprint,
 // not the old square Minkowski expansion in both axes.
 return !obstacles.some(([a,b,w,d,kind])=>{
  if(kind==='bed-player-geometry')return false;
  const dx=Math.max(0,Math.abs(x-a)-w),dz=Math.max(0,Math.abs(z-b)-d);
  return dx*dx+dz*dz<PLAYER132.radius*PLAYER132.radius;
 });
}
function playerSupport132(x,z,maxY){let y=0;
 for(const {box:b,standable} of playerCollision132.bed)if(standable&&b.max.y<=maxY&&playerNearBox132(b,x,z))y=Math.max(y,b.max.y);
 return y;
}
const playerWorld132={clearance:playerClearance132,support:playerSupport132,free(x,z,feet,height){
 return playerFloorFree132(x,z)&&movingFree247(x,z)&&!playerCollision132.bed.some(({box:b})=>b.max.y>feet+.003&&b.min.y<feet+height-.003&&playerNearBox132(b,x,z))&&feet+height<=playerClearance132(x,z,feet)+.0001;
}};''')
dst.write_text(s)
