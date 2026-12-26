// TEST12: fixed-step player capsule proxy. Existing footprint collision remains
// authoritative horizontally (no furniture vaulting); actual raised geometry and
// ceiling constrain the body top. Camera movement is not scene/GI geometry.
const PLAYER132=Object.freeze({step:1/120,gravity:9.81,jump:2.8,stand:1.70,crouch:1.08,eyeOffset:.15,radius:.13,ceiling:2.64,maxSprint:3.0});
function makePlayer132(x,z){return {x,z,feetY:0,vY:0,vx:0,vz:0,height:PLAYER132.stand,stance:'stand',grounded:true,sprint:false,carry:0,jumpQueued:false,seat:null};}
function advancePlayer132(p,dt,command,world){
 // A future seat interaction may own a validated pose via p.seat. It must not
 // be interpreted as standing/jumping; no seating or teleport action here.
 if(p.seat){p.vx=p.vz=p.vY=0;p.jumpQueued=false;p.carry=0;p.sprint=false;p.stance='seated';return;}
 const S=PLAYER132,h=S.step;let elapsed=Math.max(0,Math.min(.15,Number.isFinite(dt)?dt:0));p.carry=Math.min(.15,p.carry+elapsed);
 let f=command.f||0,s=command.s||0,norm=Math.max(1,Math.hypot(f,s));f/=norm;s/=norm;
 let count=0;
 while(p.carry+1e-10>=h&&count++<19){p.carry=Math.max(0,p.carry-h);
  const target=command.crouch?S.crouch:S.stand,limit=world.clearance(p.x,p.z,p.feetY),maxH=Math.max(S.crouch,limit-p.feetY);
  const desired=Math.min(target,maxH),change=Math.min(Math.abs(desired-p.height),3.2*h);
  if(desired<p.height)p.height-=change;else if(desired>p.height)p.height+=change;
  p.height=Math.min(p.height,maxH);p.stance=p.height<S.stand-.002?'crouch':'stand';
  p.sprint=!!(command.sprint&&!command.crouch&&p.stance==='stand'&&Math.hypot(f,s)>.01);
  const base=Math.max(.5,Math.min(2,Number(command.speed)||1.25)),speed=p.stance==='crouch'?Math.min(.95,base*.55):p.sprint?Math.min(S.maxSprint,base*1.72):base;
  const moving=Math.hypot(f,s)>.01,blend=1-Math.exp(-h*(p.grounded?(moving?18:30):(moving?5:1.5)));
  const tx=(-Math.sin(command.yaw)*f+Math.cos(command.yaw)*s)*speed,tz=(-Math.cos(command.yaw)*f-Math.sin(command.yaw)*s)*speed;
  p.vx+=(tx-p.vx)*blend;p.vz+=(tz-p.vz)*blend;
  if(p.jumpQueued){p.jumpQueued=false;if(p.grounded&&p.stance==='stand'&&!command.crouch&&limit-p.height-p.feetY>.025){p.vY=S.jump;p.grounded=false;}}
  // Axis-separated collision preserves wall sliding. Each maximum horizontal
  // step <= 3m/s /120 = 2.5cm, below the original 3.5cm bound.
  const dx=p.vx*h,dz=p.vz*h;
  if(dx&&world.free(p.x+dx,p.z,p.feetY,p.height))p.x+=dx;else if(dx)p.vx=0;
  if(dz&&world.free(p.x,p.z+dz,p.feetY,p.height))p.z+=dz;else if(dz)p.vz=0;
  if(!p.grounded||p.vY>0){const v0=p.vY;p.vY-=S.gravity*h;let y=p.feetY+(v0+p.vY)*.5*h;
   const maxFeet=Math.max(0,world.clearance(p.x,p.z,p.feetY)-p.height);
   if(y>maxFeet){y=maxFeet;p.vY=Math.min(0,p.vY);}
   if(y<=0&&p.vY<=0){p.feetY=0;p.vY=0;p.grounded=true;}else{p.feetY=Math.max(0,y);p.grounded=false;}
  }else{p.feetY=0;p.vY=0;}
 }
}
