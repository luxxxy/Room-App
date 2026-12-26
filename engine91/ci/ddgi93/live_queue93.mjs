/** Exact-source revision queue foundation (prototype, not wired to renderer).
 * Geometry movement is conservative: footprints are bitsets of all traversed
 * path cells. This module never claims a dirty probe is current, never drops
 * dependent work, and never alters the tracer's sample count or radiance.
 * Callers must supply a conservative per-source dependency mask, current
 * occupancy, and a distinct signature for topology/material/quality changes.
 */
export class ExactRevisionQueue93 {
 constructor(count,words,historyLimit=32){
  if(!Number.isInteger(count)||count<=0||!Number.isInteger(words)||words<=0||!Number.isInteger(historyLimit)||historyLimit<1)throw Error('queue dimensions');
  this.count=count;this.words=words;this.limit=historyLimit;this.revision=0;this.epoch=0;this.sequence=0;this.dispatches=0;this.history=[];this.pending=new Map();this.inflight=new Map();this.value=new Array(count).fill(null);this.mask=new Uint8Array(count);this.valid=new Uint8Array(count);this.age=new Float64Array(count);this.signature=null;
  for(let i=0;i<count;i++)this.pending.set(i,++this.sequence);
 }
 _bits(a){return a instanceof Uint32Array&&a.length===this.words;}
 _intersects(a,b){for(let j=0;j<this.words;j++)if((a[j]&b[j])!==0)return true;return false;}
 _occupancy(a){return a instanceof Uint8Array&&a.length===this.count&&a.every(v=>v===0||v===1);}
 _dirty(i){this.valid[i]=0;if(!this.pending.has(i))this.pending.set(i,++this.sequence);}
 /** A material/topology/quality epoch has global dependency! Never reuse. */
 reset(signature,occupancy){if(!this._occupancy(occupancy))throw Error('occupancy');this.signature=signature;this.mask.set(occupancy);this.epoch++;this.revision++;this.history.length=0;this.pending.clear();this.inflight.clear();for(let i=0;i<this.count;i++)this._dirty(i);}
 /** Swept conservative mask covers every changed primitive throughout interval.
  * Occupancy is independently recomputed; a validity transition always dirties.
  */
 revise(delta,occupancy,signature=this.signature){
  if(!this._occupancy(occupancy)||!this._bits(delta))throw Error('revision input');
  if(signature!==this.signature){this.reset(signature,occupancy);return;}
  this.revision++;this.history.push({revision:this.revision,delta:delta.slice()});if(this.history.length>this.limit)this.history.shift();
  for(let i=0;i<this.count;i++){
   const v=this.value[i],occChanged=this.mask[i]!==occupancy[i];
   if(occChanged||!v||!this.valid[i]||v.epoch!==this.epoch||this._intersects(v.deps,delta))this._dirty(i);
   else v.revision=this.revision;
  }
  this.mask.set(occupancy);
 }
 /** Energy-only source changes MUST NOT revise normalized transport. */
 weightsChanged(weights){if(!Array.isArray(weights)||!weights.every(v=>Number.isFinite(v)&&v>=0))throw Error('weights');this.weights=weights.slice();}
 /** One dispatch per index; age fairness every fifth job prevents starvation. */
 take(limit,priority){
  if(!Number.isInteger(limit)||limit<=0||typeof priority!=='function')throw Error('dispatch');const out=[];
  while(out.length<limit){let pick=-1,score=Infinity,old=Infinity;const fairness=this.dispatches%5===4;
   for(const [i,age] of this.pending){if(this.inflight.has(i))continue;const p=priority(i);if(!Number.isFinite(p))throw Error('priority');if(fairness?age<old:p<score||(p===score&&age<old)){pick=i;score=p;old=age;}}
   if(pick<0)break;
   const token=Object.freeze({id:++this.sequence,index:pick,epoch:this.epoch,revision:this.revision,occupancy:this.mask[pick],signature:this.signature});this.inflight.set(pick,token);this.dispatches++;out.push(token);
  }
  return out;
 }
 /** A completed exact result can cross geometry revisions only if every
  * intervening swept change is proven disjoint and the current occupancy agrees.
  * A lost/old history entry means reject, never approximate validity.
  */
 finish(token,data,deps){
  const i=token?.index;if(!Number.isInteger(i)||i<0||i>=this.count||this.inflight.get(i)!==token)return false;
  this.inflight.delete(i);
  if(token.epoch!==this.epoch||token.signature!==this.signature||token.occupancy!==this.mask[i]||!this._bits(deps)||!(data instanceof Float32Array)||!data.length||!data.every(Number.isFinite)){this._dirty(i);return false;}
  if(token.revision<this.revision){
   const ds=this.history.filter(q=>q.revision>token.revision);if(ds.length!==this.revision-token.revision||ds.some(q=>this._intersects(deps,q.delta))){this._dirty(i);return false;}
  }
  this.value[i]={data:data.slice(),deps:deps.slice(),revision:this.revision,epoch:this.epoch};this.valid[i]=1;this.age[i]=this.sequence;this.pending.delete(i);return true;
 }
 fail(token){const i=token?.index;if(this.inflight.get(i)!==token)return false;this.inflight.delete(i);this._dirty(i);return true;}
 status(){let current=0;for(let i=0;i<this.count;i++)if(this.valid[i]&&this.value[i]?.revision===this.revision)current++;return {revision:this.revision,epoch:this.epoch,current,total:this.count,dirty:this.count-current,inflight:this.inflight.size,ready:current===this.count};}
}
