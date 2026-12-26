import pathlib,re,subprocess,sys
p=pathlib.Path(__file__).parent
s=(p/'filtered.html').read_text(); original=pathlib.Path('room92/next-integrated/candidate.html').read_text()
def extract(text, start, end):return text[text.index(start):text.index(end,text.index(start))]
queue=extract(s,'function takePriority93','// Package 23: session checkpoint')
filter=extract(s,'function filterLive93','function publishLiveDay115')
full=extract(original,'const filtered360=probes317.slice()','window.roomLightingProgress800.stage="atlas"')
chroma=extract(original,'function chromaWeight831','function boundReflectance831')
# source has one-line chroma helper; trim at end if adjacent declarations
assert chroma.count('{')==chroma.count('}'),chroma
code='''import assert from 'node:assert/strict';
let seed=183; const rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
let queueCount=0; for(let gz317=1;gz317<=64;gz317++){
'''+queue+'''
 const jobs=Array.from({length:gz317},(_,z)=>({zStart:z,zEnd:z+1})),seen=new Set();for(let i=0;i<gz317;i++){const j=takePriority93(jobs,i,rand()*8-4,i%2?null:{lo:[0,0,-1],hi:[0,0,1]});assert(!seen.has(j.zStart));seen.add(j.zStart);if(i%5===4)assert(j.zStart===Math.min(...jobs.slice(i).map(a=>a.zStart)));}assert.equal(seen.size,gz317);assert.equal(takePriority93(jobs,gz317,0,null),null);queueCount+=seen.size;
}
'''+chroma+'''
let tested=0,publishBlocked=0;
for(let run=0;run<80;run++){
 const gx317=2+Math.floor(rand()*7),gy317=2+Math.floor(rand()*6),gz317=2+Math.floor(rand()*8),n=gx317*gy317*gz317;
 const probes317=Float32Array.from({length:n*3},()=>rand()*5),moments346=Float32Array.from({length:n*3},()=>rand()*2-1),liveValid115=Uint8Array.from({length:n},()=>rand()>.25?1:0),valid318=liveValid115.slice(),liveKnown115=new Uint8Array(n),liveFilterDone93=new Uint8Array(n),liveEdge93=new Uint8Array(n*3),liveFiltered93=new Float32Array(n*3),liveMom93=new Float32Array(n*3),livePos115=(x,y,z)=>[-2.5+5*(x+.5)/gx317,2.65*(y+.5)/gy317,-3.04+5.9*(z+.5)/gz317];
 const blockedSegment91=(p,q,d)=>Math.sin(p[0]*137+p[1]*187+p[2]*239+d[0]*13+d[1]*23+d[2]*37)>.5, yield323=()=>null,window={roomLightingProgress800:{done:0}};
'''+filter+full+'''
 const order=Array.from({length:n},(_,i)=>i).sort(()=>rand()-.5);
 for(const j of order){liveKnown115[j]=1;for(let i=0;i<n;i++)if(liveValid115[i]){if(filterLive93(i)){assert.deepEqual(liveFiltered93.slice(i*3,i*3+3),filtered360.slice(i*3,i*3+3));assert.deepEqual(liveMom93.slice(i*3,i*3+3),filteredMom360.slice(i*3,i*3+3));}else publishBlocked++;}}
 for(let j=0;j<n;j++)if(liveValid115[j]){assert.equal(liveFilterDone93[j],1);tested++;}
}
console.log(JSON.stringify({queueSlices:queueCount,filterProbes:tested,heldUntilComplete:publishBlocked,exact:true}));
'''
(p/'test_queue_filter.mjs').write_text(code);subprocess.run(['node',str(p/'test_queue_filter.mjs')],check=True)
