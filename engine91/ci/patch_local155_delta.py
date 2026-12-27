#!/usr/bin/env python3
"""Independent QA follow-up delta ONLY, not yet integrated or validated."""
from pathlib import Path
import argparse,hashlib
P=argparse.ArgumentParser();P.add_argument('source');P.add_argument('output');a=P.parse_args()
raw=Path(a.source).read_bytes();assert hashlib.sha256(raw).hexdigest()=='9a154ea214af0e934e99ac8130248b85f4c52d0d912ac5984c45e80ccde1fb57';out=Path(a.output);assert not out.exists();s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a,s.count(a),n)
 s=s.replace(a,b)
# Store actual lateral connectivity on the same sparse boundary grid.
rep('const sun=new T.Vector3().subVectors(day.position,day.target.position).normalize().toArray(),clock=clockLight324.getWorldPosition(new T.Vector3()).toArray(),data=new Uint16Array(localCount154*localFields154*4);',r'''const byId154=new Map(points.map(p=>[p.id,p]));
 let edgeRays155=0,connected155=0;
 for(const p of points){p.links155=0;}
 for(const p of points){const face=faces[p.face],ii=anchors(face.w),jj=anchors(face.h),u=ii.indexOf(p.i),v=jj.indexOf(p.j);
  for(const [x,y,bit,op] of [[ii[u+1],p.j,2,1],[p.i,jj[v+1],8,4]]){
   if(x===undefined||y===undefined)continue;const q=byId154.get(x+51*(face.row+y));if(!q)continue;
   const d=q.p.map((a,k)=>a-p.p[k]),len=Math.hypot(...d);if(len<.002)continue;edgeRays155++;
   if(!ray(p.p,d.map(v=>v/len),len-.0005,false,.0002)){p.links155|=bit;q.links155|=op;connected155++;}
  }
 }
 const sun=new T.Vector3().subVectors(day.position,day.target.position).normalize().toArray(),clock=clockLight324.getWorldPosition(new T.Vector3()).toArray(),data=new Uint16Array(localCount154*localFields154*4);''')
rep('data[m]=T.DataUtils.toHalfFloat(p.clear);data[m+3]=T.DataUtils.toHalfFloat(1);','data[m]=T.DataUtils.toHalfFloat(p.clear);data[m+1]=T.DataUtils.toHalfFloat(p.links155);data[m+3]=T.DataUtils.toHalfFloat(1);')
rep('stats:{eligible,selected:points.length,pathsPerPoint:options.paths,...result.stats,elapsedMs:Math.round(performance.now()-started)}','stats:{eligible,selected:points.length,pathsPerPoint:options.paths,edgeRays155,connected155,...result.stats,elapsedMs:Math.round(performance.now()-started),totalMs:Math.round(performance.now()-totalStart155)}')
rep('async function bakeLocal154(){\n const owner=tx92','async function bakeLocal154(){\n const totalStart155=performance.now(),owner=tx92')
# Actual source model high-quality bounces are preserved rather than silently
# truncating to 5; default 5-path depth unchanged.
rep('Math.max(1,Math.min(5,gfx610.giBounces))','Math.max(1,Math.min(8,gfx610.giBounces))')
rep('vec4 localWeights154(vec2 uv,float clear,out vec4 ids){',r'''bool localBit155(float mask,float bit){return mod(floor(mask/bit),2.0)>.5;}
vec4 localWeights154(vec2 uv,float clear,out vec4 ids){''')
rep('for(int j=0;j<4;j++){if(ws[j]<=0.0)continue;vec4 meta=localTexel154(ids[j],5.0);ws[j]*=step(.5,meta.a)*(1.0-smoothstep(.02,.07,abs(meta.r-clear)))*risk;}\n return ws;',r'''vec4 links=vec4(0.0);
 for(int j=0;j<4;j++){if(ws[j]<=0.0)continue;vec4 meta=localTexel154(ids[j],5.0);links[j]=meta.g;ws[j]*=step(.5,meta.a)*(1.0-smoothstep(.02,.07,abs(meta.r-clear)))*risk;}
 // Only connect anchors joined by real, reciprocal nonintersecting
 // lateral segments. Diagonal weights require a two-edge path.
 bool e01=ws[0]>0.0&&ws[1]>0.0&&localBit155(links[0],2.0)&&localBit155(links[1],1.0);
 bool e02=ws[0]>0.0&&ws[2]>0.0&&localBit155(links[0],8.0)&&localBit155(links[2],4.0);
 bool e13=ws[1]>0.0&&ws[3]>0.0&&localBit155(links[1],8.0)&&localBit155(links[3],4.0);
 bool e23=ws[2]>0.0&&ws[3]>0.0&&localBit155(links[2],2.0)&&localBit155(links[3],1.0);
 int best=0;for(int j=1;j<4;j++)if(ws[j]>ws[best])best=j;
 if(best==0){if(!e01)ws[1]=0.0;if(!e02)ws[2]=0.0;if(!(e01&&e13||e02&&e23))ws[3]=0.0;}
 else if(best==1){if(!e01)ws[0]=0.0;if(!e13)ws[3]=0.0;if(!(e01&&e02||e13&&e23))ws[2]=0.0;}
 else if(best==2){if(!e02)ws[0]=0.0;if(!e23)ws[3]=0.0;if(!(e02&&e01||e23&&e13))ws[1]=0.0;}
 else {if(!e13)ws[1]=0.0;if(!e23)ws[2]=0.0;if(!(e13&&e01||e23&&e02))ws[0]=0.0;}
 return ws;''')
# Clock local return applies to any valid boundary receiver. Existing
# vertex clock patches are complementary, not duplicated.
rep('uniform float localClockReady154;','uniform float localClockReady154;uniform vec3 clockFlux91;')
rep('shader.uniforms.localClockReady154=localClockReady154;','shader.uniforms.localClockReady154=localClockReady154;shader.uniforms.clockFlux91=clockFlux91;')
rep('reflectedLight.indirectDiffuse*=worldContact108(roomPos281,wn312,receiver123);\nreflectedLight.indirectDiffuse+=localGI154;',r'''vec4 localClock154=localSource154(localIds154,localWs154,4.0,localClockReady154);
localGI154+=material.diffuseColor*roomGIGain701*clockFlux91*localClock154.rgb;
reflectedLight.indirectDiffuse*=worldContact108(roomPos281,wn312,receiver123);
reflectedLight.indirectDiffuse+=localGI154;''')
rep("s.fragmentShader='uniform vec3 clockFlux91; varying vec3 vClock91;\\n'+s.fragmentShader.replace(anchor,'vec4 localClock154=localSource154(localIds154,localWs154,4.0,localClockReady154);\\nreflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*clockFlux91*vClock91*(1.0-localClock154.a);\\nlocalGI154+=material.diffuseColor*roomGIGain701*clockFlux91*localClock154.rgb;\\n'+anchor);","s.fragmentShader='varying vec3 vClock91;\\n'+s.fragmentShader.replace(anchor,'reflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*clockFlux91*vClock91*(1.0-localClock154.a);\\n'+anchor);")
rep('emitter141-local154','emitter141-local155',2)
out.write_text(s);print(hashlib.sha256(out.read_bytes()).hexdigest())
