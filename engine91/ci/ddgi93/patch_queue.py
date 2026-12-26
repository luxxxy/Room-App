import sys,hashlib,pathlib
p=pathlib.Path(sys.argv[1]);s=p.read_text(); assert hashlib.sha256(p.read_bytes()).hexdigest()=='388ad62e10602f3a628639574e6a83d4d03f676815a0b27a56aa6e27d0437220'
def edit(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b)
edit('const step=Math.max(1,Math.floor(gz317/(count*3))),jobs=[];', '''// Exact bounded work units: per-cell deterministic tracer, material, ray
 // count and bounces unchanged. A whole z slice is the checkpoint unit.
 const step=1,jobs=[];''')
edit('jobs.sort((a,b)=>Math.abs(-3.04+5.9*(a.zStart+a.zEnd)/(2*gz317)-focus115[2])-Math.abs(-3.04+5.9*(b.zStart+b.zEnd)/(2*gz317)-focus115[2]));', '''function takePriority93(jobs,front,focus,dirty){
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
 }''')
edit('job=jobs[cursor++];if(!job){settled=true;stop();resolve();return;}heartbeat();try{worker.postMessage(job);}', '''job=takePriority93(jobs,cursor,camera.position.z,region114);if(!job){settled=true;stop();resolve();return;}cursor++;
 const queue93=window.roomDDGIQueue93??=( {dispatched:0,completed:0,last:[],grids:0} );
 queue93.dispatched++;queue93.grids=gz317;queue93.last.push([job.zStart,camera.position.z,performance.now()]);if(queue93.last.length>64)queue93.last.shift();
 heartbeat();try{worker.postMessage(job);}''')
edit('results.push(part886);publishLiveDay115(part886);if(checkpoint886)', '''results.push(part886);if(window.roomDDGIQueue93)window.roomDDGIQueue93.completed++;publishLiveDay115(part886);if(checkpoint886)''')
# Fix duplicate/invalid artificial preview tuple separately; no sampled data change.
edit('if(ddgiValid115()&&(lampReady374.value>.4||tvReady840.value>.4)&&lp?.length===lx611*ly611*4&&tp?.length===lp.length)', '''if(ddgiValid115()&&(lampReady374.value>.4||tvReady840.value>.4)&&Number.isInteger(z)&&z>=0&&z<lz611&&lp instanceof Float32Array&&tp instanceof Float32Array&&lp.length===lx611*ly611*4&&tp.length===lp.length&&lp.every(Number.isFinite)&&tp.every(Number.isFinite))''')
pathlib.Path(sys.argv[2]).write_text(s)
