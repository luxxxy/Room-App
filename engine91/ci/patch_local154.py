#!/usr/bin/env python3
"""Independent exact combined source sparse receiver-local irradiance prototype."""
from pathlib import Path
import argparse,hashlib
P=argparse.ArgumentParser();P.add_argument('source');P.add_argument('output');P.add_argument('--kernel',default=str(Path(__file__).with_name('local_transport154.js')));a=P.parse_args()
raw=Path(a.source).read_bytes();sha=hashlib.sha256(raw).hexdigest();assert sha in ('64f3cb62890e6d02a20dd2047807544623e0b385a3950c46354bfedad8f1f409','aee2cce2b08fd927b98bb5c9aafee2867e10349fb67e75d601021699201598c8'),sha
out=Path(a.output);assert not out.exists();kernel=Path(a.kernel).read_bytes();assert hashlib.sha256(kernel).hexdigest()=='754922b2f414077571710e7024f95c883475158602bcc8bde9ca14b73900581b';s=raw.decode()
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a,s.count(a),n)
 s=s.replace(a,b)
rep('const solarX121=nx313,lampX121=solarX121+8,tvX121=lampX121+lx611,dirWidth121=tvX121+lx611,dirRows346=Math.max(ny313*nz313,50,ly611*lz611);',r'''const solarX121=nx313,lampX121=solarX121+8,tvX121=lampX121+lx611,dirRows346=Math.max(ny313*nz313,50,ly611*lz611);
const localCount154=51*361,localFields154=6,localBaseX154=tvX121+lx611,localCols154=Math.ceil(localCount154*localFields154/dirRows346),dirWidth121=localBaseX154+localCols154;
const localData154=new Uint16Array(localCount154*localFields154*4),localReady154={value:0},localSolarReady154={value:0},localClockReady154={value:0};
let localState154=null;const localSunScratch154=new T.Vector3(),localClockScratch154=new T.Vector3();
function uploadLocal154(){const width=dirWidth121*4;for(let row=0;row<dirRows346;row++){const a=row*localCols154*4,b=Math.min(localData154.length,a+localCols154*4);if(a<b)dirPacked346.set(localData154.subarray(a,b),row*width+localBaseX154*4);}dirTex346.needsUpdate=true;}
function localMatches154(geo=state348()){return !!localState154&&localState154.epoch===context92&&localState154.geometry===geo&&localState154.day===daylightState832(geo)&&localState154.art===giState611(geo)&&contactKey108===contactState108(geo);}
function syncLocal154(t=performance.now(),geo=null){
 if(!localState154||!localMatches154(geo??state348())){localReady154.value=localSolarReady154.value=localClockReady154.value=0;return;}
 const ready=T.MathUtils.clamp((t-localState154.start)/650,0,1);localReady154.value=ready;
 localSunScratch154.subVectors(day.position,day.target.position).normalize();const a=localState154.sun;
 localSolarReady154.value=localSunScratch154.x*a[0]+localSunScratch154.y*a[1]+localSunScratch154.z*a[2]>.999999?ready:0;
 clockLight324.getWorldPosition(localClockScratch154);const c=localState154.clock;
 localClockReady154.value=Math.hypot(localClockScratch154.x-c[0],localClockScratch154.y-c[1],localClockScratch154.z-c[2])<.001?ready:0;
}
function commitLocal154(p){if(!p||p.geometry!==state348()||p.day!==daylightState832()||p.art!==giState611())return false;
 localData154.set(p.data);localState154={epoch:context92,geometry:p.geometry,day:p.day,art:p.art,sun:p.sun,clock:p.clock,start:performance.now(),stats:p.stats,points:p.points};uploadLocal154();syncLocal154(localState154.start,p.geometry);return true;}
window.roomLocalIrradiance154=()=>({valid:localMatches154(),ready:localReady154.value,solarReady:localSolarReady154.value,clockReady:localClockReady154.value,bytes:localData154.byteLength,points:localState154?.points??[],stats:localState154?.stats??null,geometry:localState154?.geometry??null,day:localState154?.day??null,art:localState154?.art??null,lastError:window.roomLocal154Error??null});''')
rep('uniform sampler2D contactTex108;','uniform sampler2D contactTex108;\nuniform sampler2D dirTex346;\nuniform float localReady154;uniform float localSolarReady154;uniform float localClockReady154;')
rep('uniform sampler2D dirTex346;\\nuniform sampler2D dynamic334;','uniform sampler2D dynamic334;')
rep('float boundaryClearance123(vec2 uv,vec3 p){',r'''// Boundary-local samples are flattened into appended columns of the
// existing packed radiance texture. Missing cells contribute zero weight.
vec4 localTexel154(float id,float source){
 float a=id+source*${localCount154.toFixed(1)},row=floor(a/${localCols154.toFixed(1)}),x=a-row*${localCols154.toFixed(1)};
 return texture2D(dirTex346,vec2((${localBaseX154.toFixed(1)}+x+.5)/${dirWidth121.toFixed(1)},(row+.5)/${dirRows346.toFixed(1)}));
}
vec4 localWeights154(vec2 uv,float clear,out vec4 ids){
 ids=vec4(0.0);if(uv.x<0.0||localReady154<=0.0||clear>=.18)return vec4(0.0);
 float x=uv.x*204.0-.5,row=uv.y*1708.0-.5;
 float base=row<61.0?0.0:row<122.0?61.0:row<183.0?122.0:row<211.0?183.0:row<239.0?211.0:row<300.0?239.0:300.0;
 float w=base==61.0||base==122.0?27.0:50.0,h=base==183.0||base==211.0?27.0:60.0;
 float y=clamp(row-base,0.0,h);x=clamp(x,0.0,w);
 float x0=floor(x*.5)*2.0,x1=min(w,x0+2.0),y0=floor(y*.5)*2.0,y1=min(h,y0+2.0);
 float fx=(x-x0)/max(1.0,x1-x0),fy=(y-y0)/max(1.0,y1-y0);
 ids=vec4(x0+51.0*(base+y0),x1+51.0*(base+y0),x0+51.0*(base+y1),x1+51.0*(base+y1));
 vec4 ws=vec4((1.0-fx)*(1.0-fy),fx*(1.0-fy),(1.0-fx)*fy,fx*fy);
 float risk=1.0-smoothstep(.12,.18,clear);
 for(int j=0;j<4;j++){if(ws[j]<=0.0)continue;vec4 meta=localTexel154(ids[j],5.0);ws[j]*=step(.5,meta.a)*(1.0-smoothstep(.02,.07,abs(meta.r-clear)))*risk;}
 return ws;
}
vec4 localSource154(vec4 ids,vec4 ws,float source,float ready){
 if(ready<=0.0)return vec4(0.0);vec4 a=vec4(0.0);
 for(int j=0;j<4;j++){if(ws[j]<=0.0)continue;vec4 v=localTexel154(ids[j],source);float w=ws[j]*clamp(v.a,0.0,1.0)*ready;a+=vec4(max(vec3(0.0),v.rgb)*w,w);}
 return a;
}
float boundaryClearance123(vec2 uv,vec3 p){''')
rep('float clear123=boundaryClearance123(receiver123,roomPos281);','float clear123=boundaryClearance123(receiver123,roomPos281);\nvec4 localIds154;vec4 localWs154=localWeights154(receiver123,clear123,localIds154);vec3 localGI154=vec3(0.0);')
rep('reflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*solarFlux118*min(vec3(0.31831),sunBounce118.rgb*facing118)*contact312*escape111;',r'''vec4 localSun154=localSource154(localIds154,localWs154,3.0,localSolarReady154);
reflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*solarFlux118*min(vec3(0.31831),sunBounce118.rgb*facing118)*contact312*escape111*(1.0-localSun154.a);
localGI154+=material.diffuseColor*roomGIGain701*solarFlux118*localSun154.rgb;''')
rep('reflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*roomSky361*roomDay281*contact312*(vec3(min(irradiance312*0.30,0.60))+directional316*1.20+vec3(1.0)*(bounce312*roomIngress136*escape111*mix(0.65,min(0.65,0.18*(1.0-smoothstep(0.015,0.12,lum329))+0.24*(1.0-probeSupport91)*smoothstep(0.04,0.25,vis313)),daylightReady832)));',r'''vec4 localSky154=localSource154(localIds154,localWs154,0.0,localReady154*daylightReady832);
reflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*roomSky361*roomDay281*contact312*(vec3(min(irradiance312*0.30,0.60))+(1.0-localSky154.a)*(directional316*1.20+vec3(1.0)*(bounce312*roomIngress136*escape111*mix(0.65,min(0.65,0.18*(1.0-smoothstep(0.015,0.12,lum329))+0.24*(1.0-probeSupport91)*smoothstep(0.04,0.25,vis313)),daylightReady832))));
localGI154+=material.diffuseColor*roomGIGain701*roomSky361*roomDay281*localSky154.rgb*1.20;''')
rep('reflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*(lampTint140*lampGI374*roomLamp281+tvTint140*mix(vec3((tvBounce330+tvRef333)*escape111),tvGI376*tvConfidence820,tvReady840)*roomTV330);',r'''vec4 localLamp154=lampActive119?localSource154(localIds154,localWs154,1.0,localReady154*lampReady374):vec4(0.0);
vec4 localTv154=tvActive119?localSource154(localIds154,localWs154,2.0,localReady154*tvReady840):vec4(0.0);
reflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*(lampTint140*lampGI374*roomLamp281*(1.0-localLamp154.a)+tvTint140*mix(vec3((tvBounce330+tvRef333)*escape111),tvGI376*tvConfidence820,tvReady840)*roomTV330*(1.0-localTv154.a));
localGI154+=material.diffuseColor*roomGIGain701*(lampTint140*localLamp154.rgb*roomLamp281+tvTint140*localTv154.rgb*roomTV330);''')
rep('reflectedLight.indirectDiffuse*=worldContact108(roomPos281,wn312,receiver123);\n`);','reflectedLight.indirectDiffuse*=worldContact108(roomPos281,wn312,receiver123);\nreflectedLight.indirectDiffuse+=localGI154;\n`);')
rep("s.fragmentShader='uniform vec3 clockFlux91; varying vec3 vClock91;\\n'+s.fragmentShader.replace(anchor,'reflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*clockFlux91*vClock91;\\n'+anchor);","s.fragmentShader='uniform vec3 clockFlux91; varying vec3 vClock91;\\n'+s.fragmentShader.replace(anchor,'vec4 localClock154=localSource154(localIds154,localWs154,4.0,localClockReady154);\\nreflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*clockFlux91*vClock91*(1.0-localClock154.a);\\nlocalGI154+=material.diffuseColor*roomGIGain701*clockFlux91*localClock154.rgb;\\n'+anchor);")
rep('shader.uniforms.contactTex108={value:contactTex108};','shader.uniforms.localReady154=localReady154;shader.uniforms.localSolarReady154=localSolarReady154;shader.uniforms.localClockReady154=localClockReady154;shader.uniforms.contactTex108={value:contactTex108};')
rep('packedSources121-boundaryReceiver124-retained125-floor126-energy140-emitter141','packedSources121-boundaryReceiver124-retained125-floor126-energy140-emitter141-local154')
a=' return transportPacket91;\n}\n'
rep(a,a+kernel.decode()+r'''
async function bakeLocal154(){
 const owner=tx92,geometry=state348(),dayKey=daylightState832(geometry),artKey=giState611(geometry);
 if(localMatches154(geometry))return;
 if(typeof Worker==='undefined'||(navigator.deviceMemory||4)<3){window.roomLocal154Error='local worker unavailable or low memory';return;}
 try{
 const packet=await getTransportPacket91(),ray=makePackedRay91(packet,null),cameraP=camera.position.toArray();
 const faces=[
  {row:0,w:51,h:61,n:[0,-1,0],point:(u,v)=>[-2.44+4.88*u,2.6495,-2.79+5.58*v]},
  {row:61,w:28,h:61,n:[-1,0,0],point:(u,v)=>[2.4495,.008+2.634*u,-2.79+5.58*v]},
  {row:122,w:28,h:61,n:[1,0,0],point:(u,v)=>[-2.4495,.008+2.634*u,-2.79+5.58*v]},
  {row:183,w:51,h:28,n:[0,0,-1],point:(u,v)=>[-2.44+4.88*u,.008+2.634*v,2.7995]},
  {row:211,w:51,h:28,n:[0,0,1],point:(u,v)=>[-2.44+4.88*u,.008+2.634*v,-2.7995]},
  {row:239,w:51,h:61,n:[0,1,0],point:(u,v)=>[-2.44+4.88*u,.0005,-2.79+5.58*v]},
  {row:300,w:51,h:61,n:[0,1,0],point:(u,v)=>[-2.325+4.65*u,.019,-2.60+5.20*v]}
 ];
 const groups=[],maxPoints=192;let eligible=0;
 const anchors=n=>Array.from({length:Math.ceil((n-1)/2)+1},(_,i)=>Math.min(n-1,i*2));
 for(let f=0;f<faces.length;f++){const face=faces[f],tiles=new Map();
  for(const j of anchors(face.h))for(const i of anchors(face.w)){
   const id=i+51*(face.row+j),k=4*(i+204*(face.row+j))+3;
   // Old exact plane distance limits the sparse query to narrow candidates.
   if(contactData108[k+51*8]>.18/.65*255)continue;
   const p=face.point(i/(face.w-1),j/(face.h-1)),n=face.n;
   const back=ray(p,n.map(v=>-v),.006,2,.0002),hit=ray(p,n,.65,2,.0002),clear=Number.isFinite(hit)?hit+.0005:.65;
   if(!Number.isFinite(back)||clear<=.004||clear>=.14)continue;
   if(f===5&&Math.abs(p[0])<2.325&&Math.abs(p[2])<2.60)continue;
   const tile=Math.floor(i/8)+':'+Math.floor(j/8);let t=tiles.get(tile);if(!t){t={points:[],distance:0};tiles.set(tile,t);}const distance=Math.hypot(...p.map((v,k)=>v-cameraP[k]));t.points.push({id,p,n,clear,face:f,i,j});t.distance+=distance;eligible++;
  }
  const queue=Array.from(tiles.values());queue.sort((a,b)=>a.distance/a.points.length-b.distance/b.points.length);groups.push(queue);
  const pause=yield323();if(pause)await pause;
 }
 // Round-robin contiguous patches across actual receiver planes. No
 // isolated arbitrary black dots or whole-wall extrapolation.
 const points=[];for(let more=true;more&&points.length<maxPoints;){more=false;for(const queue of groups){if(!queue.length)continue;more=true;const tile=queue.shift();if(points.length+tile.points.length<=maxPoints)points.push(...tile.points);}}
 const sun=new T.Vector3().subVectors(day.position,day.target.position).normalize().toArray(),clock=clockLight324.getWorldPosition(new T.Vector3()).toArray(),data=new Uint16Array(localCount154*localFields154*4);
 const started=performance.now(),options={giTexSize611,bounces:Math.max(1,Math.min(5,gfx610.giBounces)),paths:128,sun,clockP:clock,clockRange:clockLight324.distance||4,sourceEmitters141};
 if(points.length){
  const source=`self.onmessage=e=>{try{const {packet,points,options,veil350,veilZ350,cloth,curtain,glassPlanes140}=e.data;${makePackedRay91.toString()} ${boundReflectance831.toString()} ${windowSample95.toString()} ${windowContains95.toString()} ${fabricTransmission831.toString()} ${glassSegment140.toString()} ${transmission350.toString()} ${sourceReturn141.toString()} ${computeLocalTransport154.toString()} const result=computeLocalTransport154(points,packet,options,n=>self.postMessage({done:n}));self.postMessage({result},[result.out.buffer]);}catch(e){self.postMessage({error:String(e)});}}`;
  const url=URL.createObjectURL(new Blob([source],{type:'text/javascript'})),worker=new Worker(url);let timer,result;
  try{
   window.roomLightingProgress800.stage='local-receiver';window.roomLightingProgress800.done=0;window.roomLightingProgress800.total=points.length;
   result=await watchStale113(new Promise((resolve,reject)=>{
    const heartbeat=()=>{clearTimeout(timer);timer=deadline92(()=>reject(Error('Local receiver worker stalled')),120000);};heartbeat();
    worker.onerror=e=>reject(Error(e.message||'Local receiver worker error'));worker.onmessageerror=()=>reject(Error('Local receiver worker decode'));
    worker.onmessage=e=>{if(owner!==tx92)return;heartbeat();if(e.data.error)reject(Error(e.data.error));else if(e.data.result)resolve(e.data.result);else window.roomLightingProgress800.done=e.data.done;};
    worker.postMessage({packet,points,options,veil350:{min:{x:veil350.min.x,y:veil350.min.y},max:{x:veil350.max.x,y:veil350.max.y}},veilZ350,cloth:{scale:{x:cloth.scale.x},position:{x:cloth.position.x}},curtain:{opacity:curtain.opacity},glassPlanes140},[packet.bounds.buffer,packet.links.buffer,packet.geom.buffer,packet.uvs.buffer,packet.refs.buffer]);transportPacket91=null;
   }));
  }finally{clearTimeout(timer);worker.onmessage=worker.onerror=worker.onmessageerror=null;worker.terminate();URL.revokeObjectURL(url);}
  if(!(result.out instanceof Float32Array)||result.out.length!==points.length*5*4||!result.out.every(v=>Number.isFinite(v)&&v>=0))throw Error('Local receiver invalid data');
  for(let i=0;i<points.length;i++){const p=points[i];for(let source=0;source<5;source++){const a=4*(i*5+source),b=4*(p.id+source*localCount154);for(let k=0;k<4;k++)data[b+k]=T.DataUtils.toHalfFloat(result.out[a+k]);}const m=4*(p.id+5*localCount154);data[m]=T.DataUtils.toHalfFloat(p.clear);data[m+3]=T.DataUtils.toHalfFloat(1);}
  owner.localPending154={data,geometry,day:dayKey,art:artKey,sun,clock,points,stats:{eligible,selected:points.length,pathsPerPoint:options.paths,...result.stats,elapsedMs:Math.round(performance.now()-started)}};
 }else owner.localPending154={data,geometry,day:dayKey,art:artKey,sun,clock,points,stats:{eligible,selected:0,paths:0,elapsedMs:0}};
 checkStale113(true);window.roomLocal154Error=null;
 }catch(e){if(e.roomGIStale113)throw e;window.roomLocal154Error=String(e);console.warn('Local receiver refinement unavailable',e);}
}
''')
rep("if(typeof Worker==='undefined'||(navigator.deviceMemory||4)<=2||(solar118.worker&&solar118.key===solarKey118))return;","if((localMatches154()||typeof Worker==='undefined'||(navigator.deviceMemory||4)<3)&&(typeof Worker==='undefined'||(navigator.deviceMemory||4)<=2||(solar118.worker&&solar118.key===solarKey118)))return;")
rep('if(solarRestore118){window.roomLightingProgress800=solarRestore118;return;}','if(solarRestore118){await bakeLocal154();window.roomLightingProgress800=solarRestore118;return;}')
rep(' window.roomLightingProgress800.stage="ready";return;\n}',' await bakeLocal154();window.roomLightingProgress800.stage="ready";return;\n}')
rep('dyn334.set(next348);dynamic334.needsUpdate=true;window.roomLightingProgress800.stage="ready";','dyn334.set(next348);dynamic334.needsUpdate=true;await bakeLocal154();window.roomLightingProgress800.stage="ready";')
rep("window.roomGI870={daylightValid:daylightState832()===fullState357,artificialValid:giState611()===baked348};}}catch(e){restoreGI36(backup36);","window.roomGI870={daylightValid:daylightState832()===fullState357,artificialValid:giState611()===baked348};}else if(tx92.localPending154&&daylightState832()===daylightSnapshot832)commitLocal154(tx92.localPending154);}catch(e){restoreGI36(backup36);")
rep('tickSolar118(t);blendGI360(t);','tickSolar118(t);syncLocal154(t);blendGI360(t);')
rep("'artificial-filter':'GI: фильтрация локального света',","'artificial-filter':'GI: фильтрация локального света','local-receiver':'GI: уточнение света у поверхностей',")
old='grouped-geometry93-stage78-solid151-experiment' if sha.startswith('64f3') else 'grouped-geometry93-post78-solid151-energy140-emitter141'
rep(old,'grouped-geometry93-post78-solid151-energy140-emitter141-local154')
out.write_text(s);print(hashlib.sha256(out.read_bytes()).hexdigest())
