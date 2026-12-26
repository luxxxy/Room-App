import assert from 'node:assert/strict';import {ExactRevisionQueue93 as Q} from './live_queue93.mjs';
const b=(...i)=>{const a=new Uint32Array(2);for(const j of i)a[j>>5]|=1<<(j&31);return a;};const data=new Float32Array([.2,.3,.4]),occ=new Uint8Array(64).fill(1),q=new Q(64,2,4);q.reset('base',occ);
for(const t of q.take(64,i=>i)){assert(q.finish(t,data,b(t.index)));}
assert(q.status().ready);const prev=q.status().revision;q.weightsChanged([0,1,1]);assert.equal(q.status().revision,prev);assert(q.status().ready);
q.revise(b(7,11,45),occ);assert.equal(q.status().dirty,3);let jobs=q.take(3,i=>i);assert.deepEqual(jobs.map(x=>x.index),[7,11,45]);q.revise(b(7),occ);assert(!q.finish(jobs[0],data,b(7)));assert(q.finish(jobs[1],data,b(11)));assert(q.finish(jobs[2],data,b(45)));assert.equal(q.status().dirty,1);const t=q.take(1,i=>i)[0];assert(q.finish(t,data,b(7)));assert(q.status().ready);
const o=occ.slice();o[22]=0;q.revise(b(),o);assert.equal(q.status().dirty,1);const t2=q.take(1,i=>i)[0];o[22]=1;q.revise(b(),o);assert(!q.finish(t2,data,b(22)));const t3=q.take(1,i=>i)[0];for(let i=0;i<5;i++)q.revise(b(63),o);assert(!q.finish(t3,data,b(22))); // missing bounded history
q.reset('changed material',o);const pending=q.take(64,i=>i);q.reset('changed material2',o);assert(!q.finish(pending[0],data,b()));assert.equal(q.status().dirty,64);assert.equal(q.status().inflight,0);
let seed=123456;const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296);
let staleRejected=0,accepted=0,rounds=0;
for(let run=0;run<30;run++){
 const x=new Q(64,2,5);x.reset('k',occ);for(const t of x.take(64,i=>i))assert(x.finish(t,data,b(t.index)));
 for(let r=0;r<100;r++){const changed=Array.from({length:1+Math.floor(rnd()*8)},()=>Math.floor(rnd()*64));x.revise(b(...changed),occ);const jobs=x.take(6,i=>Math.abs(i-Math.floor(rnd()*64)));const next=Array.from({length:1+Math.floor(rnd()*8)},()=>Math.floor(rnd()*64));x.revise(b(...next),occ);for(const t of jobs){const ok=x.finish(t,data,b(t.index));assert.equal(ok,!next.includes(t.index));if(ok)accepted++;else staleRejected++;}assert.equal(x.status().ready,x.status().dirty===0);for(let i=0;i<64;i++)if(x.valid[i])assert.equal(x.value[i].revision,x.revision);rounds++;}
 for(const t of x.take(64,i=>i))assert(x.finish(t,data,b(t.index)));assert(x.status().ready);
}
console.log(JSON.stringify({passed:true,rounds,accepted,staleRejected,allCoverageAfterQuiescent:true,sourceWeightUnaffected:true,occupancyAndHistoryGuards:true}));
