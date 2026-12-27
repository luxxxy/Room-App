/** Exact half-float publication into existing renderer arrays. No sampler,
 * alpha/contact/solar/visibility mutation; caller decides transaction owner,
 * whether a current/lagged field may be displayed, and when renderer is ready.
 */
export function liveAtlasBridge93({atlas,dir,lamp,tv,upload,now=()=>performance.now(),minimumInterval=80}){
 if(![atlas,dir,lamp,tv].every(a=>a instanceof Uint16Array&&a.length%4===0)||atlas.length!==dir.length||lamp.length!==tv.length||typeof upload!=='function')throw Error('atlas bridge schema');
 const field={day:{arrays:[atlas,dir],currentSeq:new Float64Array(atlas.length/4).fill(-1),displaySeq:new Float64Array(atlas.length/4).fill(-1),pending:new Map()},art:{arrays:[lamp,tv],currentSeq:new Float64Array(lamp.length/4).fill(-1),displaySeq:new Float64Array(lamp.length/4).fill(-1),pending:new Map()}};
 let closed=false,last=-Infinity,accepted=0,preview=0,expired=0,flushed=0,flushedPreview=0,flushedCurrent=0,rejected=0;
 function valid(kind,q,n){return Number.isInteger(q.index)&&q.index>=0&&q.index<n&&(kind==='day'?q.rgb instanceof Uint16Array&&q.rgb.length===3&&q.direction instanceof Uint16Array&&q.direction.length===4:q.lamp instanceof Uint16Array&&q.lamp.length===4&&q.tv instanceof Uint16Array&&q.tv.length===4);}
 function enqueue(event){if(closed)return 0;const q=field[event.kind];if(!q||!Number.isInteger(event.sceneSeq)||!Number.isInteger(event.revision)||!Array.isArray(event.outputs))throw Error('atlas event schema');if(event.outputs.some(x=>!valid(event.kind,x,q.currentSeq.length)))throw Error('atlas tuple invalid');
  const stale=event.stale===true;if(stale&&(!Number.isFinite(event.expiresAt)||now()>event.expiresAt)){expired+=event.outputs.length;return 0;}
  let n=0;for(const x of event.outputs){const j=x.index,old=q.pending.get(j);if(stale&&(event.sceneSeq<=q.currentSeq[j]||event.sceneSeq<q.displaySeq[j]||old&&event.sceneSeq<=old.sceneSeq&&!old.stale)){rejected++;continue;}if(!stale&&event.sceneSeq<q.currentSeq[j]){rejected++;continue;}
   if(!stale)q.currentSeq[j]=event.sceneSeq;if(old&&old.sceneSeq>event.sceneSeq){rejected++;continue;}
   q.pending.set(j,{...x,sceneSeq:event.sceneSeq,revision:event.revision,stale,expiresAt:event.expiresAt});n++;
  }if(stale)preview+=n;else accepted+=n;return n;
 }
 function flush(allowed=true,force=false){if(closed||!allowed||(!force&&now()-last<minimumInterval))return 0;last=now();let day=false,art=false,n=0;for(const [kind,q] of Object.entries(field)){for(const [j,v] of q.pending){q.pending.delete(j);if(v.stale&&now()>v.expiresAt){expired++;continue;}if(v.sceneSeq<q.displaySeq[j]||v.stale&&v.sceneSeq<=q.currentSeq[j]){rejected++;continue;}const i=j*4;if(kind==='day'){q.arrays[0].set(v.rgb,i+1);q.arrays[1].set(v.direction,i);day=true;}else{q.arrays[0].set(v.lamp,i);q.arrays[1].set(v.tv,i);art=true;}q.displaySeq[j]=v.sceneSeq;n++;if(v.stale)flushedPreview++;else flushedCurrent++;}}
  if(day||art)upload({day,art});flushed+=n;return n;
 }
 function clear(){for(const q of Object.values(field))q.pending.clear();closed=true;}
 function status(){return {accepted,preview,expired,rejected,flushed,flushedPreview,flushedCurrent,pending:Object.values(field).reduce((a,q)=>a+q.pending.size,0),closed};}
 return {enqueue,flush,clear,status};
}
