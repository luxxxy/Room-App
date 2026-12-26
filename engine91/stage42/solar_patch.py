import sys,pathlib
P=pathlib.Path
src,dst=map(P,sys.argv[1:])
assert src.resolve()!=dst.resolve()
s=src.read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
a='const daylightReady832={value:0};'
sub(a,a+'\n'+P(__file__).with_name('solar.js').read_text())
a='if(fullSignature91&&await restoreCompleteGI91(fullSignature91,daySnapshot870,artificialSnapshot870,appliedKey91))return;'
sub(a,'''const solarKey118=state348()+'|'+curtain.opacity;
 const solarRestore118=fullSignature91&&await restoreCompleteGI91(fullSignature91,daySnapshot870,artificialSnapshot870,appliedKey91)?window.roomLightingProgress800:null;
 if(solarRestore118){
  if(typeof Worker==='undefined'||(solar118.worker&&solar118.key===solarKey118))return;
  window.roomGIFast91.geometrySkipped=false;
 }''')
a='const region114=contactMotionRegion114(state348()),contactKey114=contactState108();'
sub(a,'''if(typeof Worker!=='undefined'&&(!solar118.worker||solar118.key!==solarKey118)){
 try{
  const packet=await getTransportPacket91();
  checkStale113(true);
  const source=`let scene;
  self.onmessage=({data})=>{
   if(data.scene118){scene=data.scene118;return;}
   const {packet,surfaces317,veil350,veilZ350,cloth,curtain}=scene;
   ${makePackedRay91} ${trace317} ${windowSample95} ${fabricTransmission831} ${solarField118}
   const ray320=makePackedRay91(packet,t=>t.mat);
   const result=solarField118(data.dir,trace317,ray320,windowSample95,fabricTransmission831);
   self.postMessage({...result,dir:data.dir},[result.data.buffer]);
  };`;
  installSolar118(solarKey118,source,{packet:{...packet,materials:packet.materials.map(m=>({mat:m.mat})),uvs:new Float64Array(0)},surfaces317,veil350,veilZ350,cloth:{scale:{x:cloth.scale.x},position:{x:cloth.position.x}},curtain:{opacity:curtain.opacity}});
 }catch(e){if(e.roomGIStale113)throw e;window.roomSolar118={error:String(e)};}
}
if(solarRestore118){window.roomLightingProgress800=solarRestore118;return;}
'''+a)
a='shader.uniforms.visibility313={value:visibility313};'
sub(a,'shader.uniforms.solarTex118={value:solarTex118};shader.uniforms.solarFlux118=solarFlux118;'+a)
a='uniform sampler2D visibility313;'
sub(a,'uniform sampler2D solarTex118; uniform vec3 solarFlux118; '+a)
a='reflectedLight.indirectDiffuse*=mix(occlusion281,0.82*contact312,roomDay281);'
sub(a,a+'''
vec3 sunGrid118=clamp((probe313-vec3(-2.5,0.0,-3.04))/vec3(5.0,2.65,5.9)*vec3(8.0,5.0,10.0)-0.5,vec3(0.0),vec3(7.0,4.0,9.0));
float sunSlice118=floor(sunGrid118.z);vec2 sunUV118=vec2((sunGrid118.x+0.5)/8.0,(sunGrid118.y+0.5+5.0*sunSlice118)/50.0);
vec4 sunBounce118=mix(texture2D(solarTex118,sunUV118),texture2D(solarTex118,vec2(sunUV118.x,(sunGrid118.y+0.5+5.0*min(9.0,sunSlice118+1.0))/50.0)),fract(sunGrid118.z));
float facing118=clamp(1.0+1.5*wn312.y*sunBounce118.a/max(0.00001,dot(sunBounce118.rgb,vec3(1.0/3.0))),0.0,2.5);
reflectedLight.indirectDiffuse+=material.diffuseColor*roomGIGain701*solarFlux118*min(vec3(0.31831),sunBounce118.rgb*facing118)*contact312*escape111;''')
sub('tick348(t);blendGI360(t);','tick348(t);tickSolar118(t);blendGI360(t);')
dst.write_text(s)
