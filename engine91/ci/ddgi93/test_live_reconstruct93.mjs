import fs from 'node:fs';import assert from 'node:assert/strict';import {liveDayReconstruct93} from './live_reconstruct93.mjs';import {makeDependency93} from './transport_dependencies93.mjs';
const source=fs.readFileSync('room92/source-energy140/combined-qa.html','utf8'),extract=(a,b)=>{const i=source.indexOf(a),j=source.indexOf(b,i);assert.ok(i>=0&&j>i);return source.slice(i,j);};
const filter=extract('const filtered360=probes317.slice(), filteredMom360=moments346.slice();','window.roomLightingProgress800.stage="atlas";');
const axes=extract('const axes15=[[nx313','// 8.6: bounded camera-priority raw-probe preview');
const chroma=extract('function chromaWeight831(','function boundReflectance831(');
const blocked=extract('function blockedSegment91(','function windowSample95(');
const ref=new Function('dims','atlasDims','probes317','moments346','valid318','ray320',`return (async()=>{const [gx317,gy317,gz317]=dims,[nx313,ny313,nz313]=atlasDims;const window={roomLightingProgress800:{done:0}},yield323=()=>null,local358=false,pendingPreview850=[],previewWeights866=new Map(),publishPreview850=()=>{},nextAtlas357=new Float64Array(4*nx313*ny313*nz313),nextDir357=new Float64Array(nextAtlas357.length);
 const T={DataUtils:{toHalfFloat:x=>x},MathUtils:{clamp:(v,a,b)=>Math.max(a,Math.min(b,v)),smoothstep:(x,min,max)=>{if(x<=min)return 0;if(x>=max)return 1;x=(x-min)/(max-min);return x*x*(3-2*x);}}};
 ${chroma}${blocked}${axes}${filter}
 for(let z=0;z<nz313;z++)for(let y=0;y<ny313;y++)for(let x=0;x<nx313;x++)reconstruct866(x,y,z,filtered360,filteredMom360);return {nextAtlas357,nextDir357};})();`);
const dims=[11,7,13],atlasDims=[16,9,18],n=dims.reduce((a,b)=>a*b),N=atlasDims.reduce((a,b)=>a*b);
const a=Float32Array.from({length:3*n},(_,i)=>(i*.321234567%1)*.5),b=Float32Array.from({length:3*n},(_,i)=>Math.sin(i*.85142)*.16),valid=Uint8Array.from({length:n},(_,i)=>i%17!==0?1:0),current=new Uint8Array(n).fill(1),dep=makeDependency93();
const ray=(p,d,t)=>Math.sin(p[0]*12.7+p[1]*9.7+p[2]*8.3+d[0]*3.1+d[1]*2.7+d[2]*4.3+t*12.3)>.85?true:null;
const reference=await ref(dims,atlasDims,a,b,valid,ray);let compared=0,withDeps=0;
for(let start=0;start<N;start+=128){const indices=Array.from({length:Math.min(128,N-start)},(_,i)=>start+i),q=liveDayReconstruct93({dims,atlasDims,a,b,valid,current,indices,ray,dep,revision:7});assert.equal(q.missing,0);for(const v of q.outputs){const j=v.index*4;assert.deepEqual(v.rgb,Array.from(reference.nextAtlas357.slice(j+1,j+4)));assert.deepEqual(v.direction,Array.from(reference.nextDir357.slice(j,j+4)));if(v.deps.some(x=>x))withDeps++;compared++;}}
assert.equal(compared,N);current.fill(0);const dirty=liveDayReconstruct93({dims,atlasDims,a,b,valid,current,indices:[1000,1001,1002,1003],ray,dep,revision:8});assert.ok(dirty.missing>0);
console.log('LIVE_RECONSTRUCT93_PASS',JSON.stringify({atlasCells:compared,exactLinearComponents:7*compared,withVisibilityDeps:withDeps,dirtyMissing:dirty.missing}));
