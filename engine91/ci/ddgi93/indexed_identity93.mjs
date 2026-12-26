/** Compact local indexed worker identity, excluding rigid pose and source
 * energy coefficients. Changes to accepted triangles, vertex/UV/index bytes,
 * reflectance/texture bytes or sampling texture schema invalidate persistence.
 */
export async function indexedIdentity93(input,reflectSchema,pause=()=>null){
 if(!globalThis.crypto?.subtle)return null;
 const hash=async a=>a==null?null:Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',a)),x=>x.toString(16).padStart(2,'0')).join('');
 const gs=[],os=[],ms=[],seen=new Map();let physicalBytes=0;
 for(const g of input.geometries){gs.push([g.id,await hash(g.p),await hash(g.index),await hash(g.uv)]);physicalBytes+=g.p.byteLength+(g.index?.byteLength||0)+(g.uv?.byteLength||0);const wait=pause();if(wait)await wait;}
 for(const o of input.objects){os.push([o.id,o.gid,!!o.movable,await hash(o.active)]);physicalBytes+=o.active.byteLength;const wait=pause();if(wait)await wait;}
 for(const m of input.materials){let d=null;if(m.data){if(!seen.has(m.data)){seen.set(m.data,await hash(m.data));physicalBytes+=m.data.byteLength;}d=seen.get(m.data);}ms.push([m.mat,m.base,m.tex,d]);}
 const serial=new TextEncoder().encode(JSON.stringify([reflectSchema,gs,os,ms])),identity=await hash(serial);
 return {identity,physicalBytes,metadataBytes:serial.byteLength,objects:input.objects.length,geometries:input.geometries.length};
}
export function indexedMatrixDelta93(oldObjects,newObjects){
 if(oldObjects.length!==newObjects.length)return null;const old=new Map(oldObjects.map(o=>[o.id,o]));if(old.size!==oldObjects.length)return null;const changes=[];
 for(const o of newObjects){const p=old.get(o.id);if(!p||p.gid!==o.gid||p.movable!==o.movable)return null;old.delete(o.id);if(!p.matrix.every((v,i)=>Object.is(v,o.matrix[i]))||!p.inv.every((v,i)=>Object.is(v,o.inv[i]))){if(!o.movable)return null;changes.push({id:o.id,matrix:Array.from(o.matrix),inv:Array.from(o.inv)});}}
 return old.size?null:changes;
}
export function indexedMatrices93(objects){return objects.map(o=>({id:o.id,gid:o.gid,movable:o.movable,matrix:Array.from(o.matrix),inv:Array.from(o.inv)}));}
