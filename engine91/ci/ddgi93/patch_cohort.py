import sys,hashlib,pathlib
p=pathlib.Path(sys.argv[1]);s=p.read_text();assert hashlib.sha256(p.read_bytes()).hexdigest()=='812ce4fd6b55867ab025fc728d93a5d94b5c9c15a64964d196a16c9550e1c0b6'
a='''function takePriority93(jobs,front,focus,dirty){
  // Prioritize actual swept geometry, then current camera. Every fifth
  // dispatch selects oldest outstanding slice (all slices still traced).
  if(front>=jobs.length)return null;
  const at=j=>-3.04+5.9*(j.zStart+j.zEnd)/(2*gz317);
  const rank=j=>{const z=at(j),d=Math.abs(z-focus);if(!dirty)return d;
   const gap=Math.max(0,dirty.lo[2]-z,z-dirty.hi[2]);return gap*2+.35*d;};
  let best=front;
  for(let k=front+1;k<jobs.length;k++){
   if(front%5===4?jobs[k].zStart<jobs[best].zStart:rank(jobs[k])<rank(jobs[best]))best=k;
  }
  [jobs[front],jobs[best]]=[jobs[best],jobs[front]];
  return jobs[front];
 }'''
b='''let cohortCenter93=null;
 function takePriority93(jobs,front,focus,dirty){
  // A filtered fine cell requires its two adjacent z planes; trilinear
  // interpolation can need a fourth. Complete a bounded 4-slice cohort
  // before reprioritizing camera motion, followed by one fairness slice.
  if(front>=jobs.length)return null;
  const at=j=>-3.04+5.9*(j.zStart+j.zEnd)/(2*gz317);
  const mode=front%5;
  const rank=j=>{const z=at(j);if(mode!==0&&mode!==4&&cohortCenter93!==null)return Math.abs(z-cohortCenter93);
   const d=Math.abs(z-focus);if(!dirty)return d;const gap=Math.max(0,dirty.lo[2]-z,z-dirty.hi[2]);return gap*2+.35*d;};
  let best=front;
  for(let k=front+1;k<jobs.length;k++){
   if(mode===4?jobs[k].zStart<jobs[best].zStart:rank(jobs[k])<rank(jobs[best]))best=k;
  }
  [jobs[front],jobs[best]]=[jobs[best],jobs[front]];
  if(mode===0)cohortCenter93=at(jobs[front]);
  return jobs[front];
 }'''
assert s.count(a)==1;s=s.replace(a,b);pathlib.Path(sys.argv[2]).write_text(s)
