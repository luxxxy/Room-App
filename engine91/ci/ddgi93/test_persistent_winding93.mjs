import fs from 'node:fs';import assert from 'node:assert/strict';import {indexedTransportPersistent93 as indexedTransportWinding93} from './indexed_transport_persistent93.mjs';
const src=fs.readFileSync('room92/source-energy140/combined-qa.html','utf8'),start=src.indexOf('function wardrobeWinding129'),end=src.indexOf('const legacyWardrobe129',start),reference=new Function('bvh320',src.slice(start,end)+';return {winding:wardrobeWinding129,solid:wardrobeSolid129};');
const v=new Float32Array([0,0,0,1,0,0,1,1,0,0,1,0,0,0,1,1,0,1,1,1,1,0,1,1]),idx=new Uint16Array([0,2,1,0,3,2,4,5,6,4,6,7,0,1,5,0,5,4,3,7,6,3,6,2,0,4,7,0,7,3,1,2,6,1,6,5]);
const g={id:1,p:v,index:idx,uv:null},mat={mat:[.5,.4,.3],base:[.5,.4,.3],tex:null,data:null};
function makeM(angle,sx,sy,sz,x,y,z){const c=Math.cos(angle),q=Math.sin(angle);return {matrix:[c*sx,0,-q*sx,0,0,sy,0,0,q*sz,0,c*sz,0,x,y,z,1],inv:[c/sx,0,q/sz,0,0,1/sy,0,0,-q/sx,0,c/sz,0,-(c*x-q*z)/sx,-y/sy,-(q*x+c*z)/sz,1]};}
const obs=[{id:'one',gid:1,active:new Int32Array(12),movable:true,family:'bed',solidId:'one',...makeM(0,.7,.8,.9,-1,.3,0)},{id:'two',gid:1,active:new Int32Array(12),movable:true,family:'wardrobe',solidId:'two',wardId:2,...makeM(0,-.8,.9,.7,1,.3,0)}];
const svc=indexedTransportWinding93({geometries:[g],objects:obs,materials:[mat]},t=>t.mat);
function world(obs){const tris=[],bounds={};for(const o of obs){const m=o.matrix,tr=j=>[0,1,2].map(k=>m[k]*v[j*3]+m[k+4]*v[j*3+1]+m[k+8]*v[j*3+2]+m[k+12]);const lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];for(let i=0;i<idx.length;i+=3){const p=tr(idx[i]),q=tr(idx[i+1]),r=tr(idx[i+2]),e=q.map((v,k)=>v-p[k]),f=r.map((v,k)=>v-p[k]),mn=p.map((v,k)=>Math.min(v,q[k],r[k])),mx=p.map((v,k)=>Math.max(v,q[k],r[k]));tris.push({p,e,f,mn,mx,solid151:o.solidId,ward129:o.wardId});for(let k=0;k<3;k++){lo[k]=Math.min(lo[k],mn[k]);hi[k]=Math.max(hi[k],mx[k]);}}bounds[o.family]={lo,hi};}return {bvh:{a:tris,mn:[-3,-1,-3],mx:[3,3,3]},bounds};}
let seed=123,rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296),tests=0,solid=0;const fallback=[[0,1.8,0,.2,.2,.2]];
for(let r=1;r<=80;r++){
 Object.assign(obs[0],makeM(rand()*6.28,.7,.8,.9,-1+.1*rand(),.3,0));Object.assign(obs[1],makeM(rand()*6.28,-.8,.9,.7,1-.1*rand(),.3,0));assert(svc.update(r,obs));const w=world(obs),ref=reference(w.bvh);
 for(const [k,b] of svc.families){assert.deepEqual(b,w.bounds[k]);}
 for(let j=0;j<500;j++){const p=[(rand()-.5)*4,.1+rand()*2,(rand()-.5)*3],a=ref.solid(p,'solid151'),b=svc.solidAt(p,'solid151',r);assert.equal(a,b);const expected=!(a||p.every((v,k)=>Math.abs(v-fallback[0][k])<fallback[0][k+3]/2));assert.equal(svc.validAt(p,fallback,['dresser'],r),Number(expected));if(a)solid++;tests++;}
}
console.log(JSON.stringify({passed:true,tests,solid,mirroredWinding:true,exactFamilyBounds:true,fallbackGuard:true}));
