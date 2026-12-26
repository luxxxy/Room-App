"""Bounded BVH topology reuse. Every triangle and every current AABB is rebuilt
from actual scene data; only partition indices, never old geometry, persist.

Worker returns transferable typed arrays rather than a nested 262k-node clone.
Refit when triangle layout is unchanged; rebuild on topology quality loss.
Input is any compatible candidate with exact unique anchors.
"""
from pathlib import Path
import hashlib,sys
s=Path(sys.argv[1]).read_text()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('async function bake323(dynamicOnly348=false, regions358=null, daySnapshot870=null, artificialSnapshot870=null){','''// Cache only BVH partition topology and triangle order (no positions or materials).
// Refit always recomputes every current leaf and internal AABB.
let topologyCache117=null;
async function bake323(dynamicOnly348=false, regions358=null, daySnapshot870=null, artificialSnapshot870=null){''')
rep('const tris320=[];','const tris320=[],geometryLayout117=[];')
rep('audit.meshes++;if(Array.isArray(o.material))audit.groupedMeshes++;','audit.meshes++;if(Array.isArray(o.material))audit.groupedMeshes++;const firstTriangle117=tris320.length;')
rep('''tris320.push({p,e:[ex,ey,ez],f:[fx,fy,fz],n:[nx/l,ny/l,nz/l],mn:[xmin,ymin,zmin],mx:[xmax,ymax,zmax],mat:span.mat,uv,tex:span.tex,data:span.data,base:span.base});audit.triangles++;
   }
  }
 });''','''tris320.push({p,e:[ex,ey,ez],f:[fx,fy,fz],n:[nx/l,ny/l,nz/l],mn:[xmin,ymin,zmin],mx:[xmax,ymax,zmax],mat:span.mat,uv,tex:span.tex,data:span.data,base:span.base});audit.triangles++;
   }
  }
  // Layout guards refit locality, not correctness: current AABBs and triangles
  // are always recomputed even if positions or attributes mutate in-place.
  geometryLayout117.push([o.id,g.id,start,end,o.isInstancedMesh?o.count:1,spans.map(s=>s.lo+":"+s.hi).join(","),tris320.length-firstTriangle117].join("/"));
 });''')
rep('window.roomGIGeometry91=collectGI91(scene);','''const collectStart117=performance.now();window.roomGIGeometry91=collectGI91(scene);window.roomGIGeometry91.collectMs=Math.round(performance.now()-collectStart117);
const layoutKey117=geometryLayout117.join(";");''')
# Keep build320 (exact existing CPU fallback) and ray320 unchanged.
a=s.index('async function workerBVH850(triangles){')
b=s.index('const bvh320=await workerBVH850(validTris850);',a)
assert a>=0 and b>a
s=s[:a]+'''async function workerBVH850(triangles){
 if(typeof Worker==='undefined'||triangles.length<256)return build320(triangles.slice());
 let worker,url,timer;const began117=performance.now(),n117=triangles.length;
 try{
  const bounds=new Float64Array(n117*6);
  for(let i=0;i<n117;i++){bounds.set(triangles[i].mn,i*6);bounds.set(triangles[i].mx,i*6+3);if((i&4095)===0){const pause=yield323();if(pause)await pause;}}
  const cacheLimit117=(navigator.deviceMemory||4)<=2?0:12*1024*1024;
  const old117=cacheLimit117&&topologyCache117?.n===n117&&topologyCache117.layout===layoutKey117?topologyCache117:null;
  // Same median partitioning and near-first tree as the original worker
  // on a cold build. Preorder storage gives children after their parent.
  const source=`self.onmessage=e=>{try{
 const started=performance.now(),b=new Float64Array(e.data.bounds),n=b.length/6,prior=e.data.prior;
 let order,links,boxes,used=0,mode="build",qualityRatio=1,baselineCost=0;
 function leafBounds(out,off,lo,hi){
  let x=Infinity,y=Infinity,z=Infinity,X=-Infinity,Y=-Infinity,Z=-Infinity;
  for(let p=lo;p<hi;p++){const i=order[p]*6;x=Math.min(x,b[i]);y=Math.min(y,b[i+1]);z=Math.min(z,b[i+2]);X=Math.max(X,b[i+3]);Y=Math.max(Y,b[i+4]);Z=Math.max(Z,b[i+5]);}
  out[off]=x;out[off+1]=y;out[off+2]=z;out[off+3]=X;out[off+4]=Y;out[off+5]=Z;
 }
 function surface(out,k){const j=k*6,x=out[j+3]-out[j],y=out[j+4]-out[j+1],z=out[j+5]-out[j+2];return Math.max(0,x*y+x*z+y*z);}
 function cost(out,nodes){let sum=0;for(let i=0;i<nodes;i++){const j=i*4;sum+=surface(out,i)*(links[j+2]>=0?links[j+3]-links[j+2]:1);}return sum;}
 function refit(){
  used=prior.links.length/4;order=prior.order;links=prior.links;boxes=new Float64Array(used*6);
  if(!used||order.length!==n||!Number.isFinite(prior.baselineCost)||prior.baselineCost<=0)return false;
  for(let i=used-1;i>=0;i--){
   const j=i*4,k=i*6,left=links[j],right=links[j+1],lo=links[j+2],hi=links[j+3];
   if(lo>=0){if(hi<=lo||hi>n||hi-lo>8)return false;leafBounds(boxes,k,lo,hi);}
   else{if(left<=i||right<=i||left>=used||right>=used)return false;const l=left*6,r=right*6;for(let a=0;a<3;a++){boxes[k+a]=Math.min(boxes[l+a],boxes[r+a]);boxes[k+a+3]=Math.max(boxes[l+a+3],boxes[r+a+3]);}}
  }
  const current=cost(boxes,used);qualityRatio=current/prior.baselineCost;
  // Refit is geometrically exact even for a poor partition, but a severely
  // overlapping tree costs many unnecessary ray traversals. Rebuild then.
  if(!Number.isFinite(qualityRatio)||qualityRatio>1.22)return false;
  baselineCost=prior.baselineCost;mode="refit";return true;
 }
 function fresh(){
  order=new Uint32Array(n);for(let i=0;i<n;i++)order[i]=i;
  // Upper bound for a balanced binary partition with <=8 triangles per leaf.
  const cap=2*Math.pow(2,Math.ceil(Math.log2(Math.max(1,n/8))))-1;
  links=new Int32Array(cap*4);boxes=new Float64Array(cap*6);used=0;
  function build(lo,hi){
   const node=used++,j=node*4,k=node*6;
   if(node>=cap)throw Error("BVH node capacity");
   leafBounds(boxes,k,lo,hi);
   if(hi-lo<=8){links[j]=links[j+1]=-1;links[j+2]=lo;links[j+3]=hi;return node;}
   let axis=0;for(let a=1;a<3;a++)if(boxes[k+a+3]-boxes[k+a]>boxes[k+axis+3]-boxes[k+axis])axis=a;
   const mid=lo+((hi-lo)>>1),key=i=>b[i*6+axis]+b[i*6+3+axis];
   let l=lo,r=hi-1,budget=2*Math.ceil(Math.log2(hi-lo))+4;
   while(l<r){if(--budget<0){order.subarray(l,r+1).sort((i,j)=>key(i)-key(j)||i-j);break;}const pivot=key(order[l+((r-l)>>1)]);let i=l,j=r;while(i<=j){while(i<=r&&key(order[i])<pivot)i++;while(j>=l&&key(order[j])>pivot)j--;if(i<=j){const t=order[i];order[i++]=order[j];order[j--]=t;}}if(mid<=j)r=j;else if(mid>=i)l=i;else break;}
   links[j]=build(lo,mid);links[j+1]=build(mid,hi);links[j+2]=-1;links[j+3]=axis;return node;
  }
  build(0,n);links=links.subarray(0,used*4);boxes=boxes.subarray(0,used*6);baselineCost=cost(boxes,used);mode=prior?"rebuild-quality":"build";
 }
 if(!prior||!refit())fresh();
 self.postMessage({mode,qualityRatio,baselineCost,order,links,boxes,used,workerMs:Math.round(performance.now()-started)},[order.buffer,links.buffer,boxes.buffer]);
 }catch(e){self.postMessage({error:String(e)});}}`;
  url=URL.createObjectURL(new Blob([source],{type:'text/javascript'}));worker=new Worker(url);
  const startedWorker117=performance.now();
  const packed=await watchStale113(new Promise((resolve,reject)=>{timer=setTimeout(()=>reject(Error('BVH worker timeout')),60000);worker.onmessage=e=>{clearTimeout(timer);e.data.error?reject(Error(e.data.error)):resolve(e.data);};worker.onerror=e=>{clearTimeout(timer);reject(Error(e.message||'BVH worker error'));};worker.onmessageerror=()=>reject(Error('BVH worker message decode'));worker.postMessage({bounds:bounds.buffer,prior:old117?{order:old117.order,links:old117.links,baselineCost:old117.baselineCost}:null},[bounds.buffer]);}));
  const received117=performance.now(),{order,links,boxes,used}=packed;
  if(order?.length!==n117||links?.length!==used*4||boxes?.length!==used*6||!used)throw Error('BVH packed layout');
  // Materialize the exact current triangle records for existing ray code.
  // Children have larger preorder indices than their parent, so reverse order.
  const nodes=new Array(used);let leafCount=0;
  for(let i=used-1;i>=0;i--){
   const j=i*4,k=i*6,lo=links[j+2],hi=links[j+3],node={mn:[boxes[k],boxes[k+1],boxes[k+2]],mx:[boxes[k+3],boxes[k+4],boxes[k+5]]};
   if(lo>=0){if(hi<=lo||hi>n117||hi-lo>8)throw Error('BVH leaf range');const a=new Array(hi-lo);for(let p=lo;p<hi;p++){const t=triangles[order[p]];if(!t)throw Error('BVH triangle index');a[p-lo]=t;}node.a=a;leafCount+=a.length;}
   else{node.axis=hi;node.left=nodes[links[j]];node.right=nodes[links[j+1]];if(!node.left||!node.right)throw Error('BVH child index');}
   nodes[i]=node;if((i&2047)===0){const pause=yield323();if(pause)await pause;}
  }
  if(leafCount!==n117)throw Error('BVH triangle count');checkStale113(true);
  const topologyBytes117=order.buffer.byteLength+links.buffer.byteLength;
  topologyCache117=cacheLimit117&&topologyBytes117<=cacheLimit117?{n:n117,layout:layoutKey117,order,links,baselineCost:packed.baselineCost}:null;
  window.roomBVH850={worker:true,triangles:n117,nodes:used,mode:packed.mode,qualityRatio:packed.qualityRatio,workerMs:packed.workerMs,roundTripMs:Math.round(received117-startedWorker117),materializeMs:Math.round(performance.now()-received117),elapsedMs:Math.round(performance.now()-began117),topologyCacheBytes:topologyCache117?topologyBytes117:0,cacheLimitBytes:cacheLimit117};
  return nodes[0];
 }catch(e){if(e.roomGIStale113)throw e;console.warn('BVH worker fallback',e);window.roomBVH850={worker:false,error:String(e),elapsedMs:Math.round(performance.now()-began117)};return build320(triangles.slice());}
 finally{clearTimeout(timer);if(worker){worker.onmessage=worker.onerror=worker.onmessageerror=null;worker.terminate();}if(url)URL.revokeObjectURL(url);}
}
''' +s[b:]
out=Path(sys.argv[2]);out.write_text(s);print('candidate',out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
