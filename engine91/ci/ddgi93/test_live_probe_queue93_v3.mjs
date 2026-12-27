import assert from 'node:assert/strict';import {liveProbeQueue93v3 as liveProbeQueue93} from './live_probe_queue93_v3.mjs';
let time=0;const spec={day:{count:11,stride:3,positions:Array.from({length:33},(_,i)=>i/9)},art:{count:9,stride:4,positions:Array.from({length:27},(_,i)=>i/9)}};
const valid={day:new Uint8Array(11).fill(1),art:new Uint8Array(9).fill(1)};
const queue=liveProbeQueue93(spec,{words:1,historyCap:4,budgets:{day:4,art:3},clock:()=>++time});
queue.change(1,{valid,force:true});
function produce(job,rev=job.revision){const stride=spec[job.kind].stride;return {id:job.id,kind:job.kind,revision:rev,indices:job.indices,valid:Uint8Array.from(job.indices,j=>valid[job.kind][j]),deps:Uint32Array.from(job.indices,j=>1<<j),a:Float32Array.from({length:job.indices.length*stride},(_,i)=>job.indices[Math.floor(i/stride)]+.25),b:Float32Array.from({length:job.indices.length*stride},(_,i)=>job.indices[Math.floor(i/stride)]+.5)};}
let total=0;for(let j;(j=queue.next([0,0,0]));){assert.equal(queue.next([0,0,0]),null);const r=queue.result(produce(j));assert.equal(r.rejected.length,0);total+=r.accepted.length;}assert.equal(total,20);
assert.equal(queue.snapshot().grids.day.ready,11);const before=queue.grid('day').a.slice();
queue.change(2,{valid,mask:Uint32Array.of(1<<2)});assert.equal(queue.snapshot().grids.day.dirty,1);assert.deepEqual(queue.grid('day').a,before);
let j=queue.next([0,0,0],'day');assert.deepEqual(j.indices,[2]);queue.change(3,{valid,mask:Uint32Array.of(1<<8)});assert.deepEqual(queue.result(produce(j)).accepted,[2]);assert.equal(queue.grid('day').sampleRevision[2],3);
j=queue.next([0,0,0],'day');assert.deepEqual(j.indices,[8]);queue.change(4,{valid,mask:Uint32Array.of(1<<8)});assert.deepEqual(queue.result(produce(j)).rejected,[8]);assert.equal(queue.grid('day').dirty[8],1);
j=queue.next([0,0,0],'day');valid.day[8]=0;queue.change(5,{valid,mask:Uint32Array.of(1<<2)});const old=produce(j);old.valid[0]=1;assert.deepEqual(queue.result(old).rejected,[8]);
j=queue.next([0,0,0],'day');queue.change(6,{valid,force:true});assert.equal(queue.result(produce(j)).accepted.length,0);
while(j=queue.next([0,0,0]))queue.result(produce(j));
queue.change(7,{valid,mask:Uint32Array.of(1<<2)});j=queue.next([0,0,0],'day');for(let r=8;r<=12;r++)queue.change(r,{valid,mask:Uint32Array.of(1<<9)});assert.equal(queue.result(produce(j)).accepted.length,0);
j=queue.next([0,0,0]);assert.equal(queue.result({...produce(j),id:j.id+1}).ignored,true);assert.equal(queue.cancel(j.id),true);assert.ok(queue.next([0,0,0]));
console.log('LIVE_QUEUE93_PASS',JSON.stringify({initialCoverage:20,dirtyRetained:true,staleDisjointAccepted:true,staleIntersectRejected:true,occupancyRejected:true,unknownRejected:true,lostHistoryRejected:true,invalidIdIgnored:true}));
