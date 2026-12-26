// QA ONLY. Inject the exact receiverClearance150 GLSL from frozen candidate
// into an isolated numeric points draw; no pixel images are exported.
// Input samples: [{p:[x,y,z],n:[nx,ny,nz],estimate:CPU_clearance_m},...].
export function receiverParityHook(source){
 const a=source.indexOf('float receiverClearance150(vec3 p'),b=source.indexOf('float boundaryRoomReturn124',a);
 if(a<0||b<=a)throw Error('Missing exact receiver GLSL');
 const glsl=source.slice(a,b);
 return `
 window.roomReceiverGPUParity152=(samples)=>{
  const n=samples.length;if(!n||n>1024)throw Error('Bad parity sample count');
  const g=new T.BufferGeometry(),p=new Float32Array(n*3),q=new Float32Array(n*3),norm=new Float32Array(n*3);
  samples.forEach((v,i)=>{p.set([2*(i+.5)/n-1,0,0],3*i);q.set(v.p,3*i);norm.set(v.n,3*i);});
  g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('qaP',new T.BufferAttribute(q,3));g.setAttribute('qaN',new T.BufferAttribute(norm,3));
  const fragment=${JSON.stringify('uniform sampler2D contactTex108;uniform float shelterReady111;varying vec3 vP;varying vec3 vN;float boundaryClearance123(vec2 b,vec3 p){return .65;}'+glsl+'\nvoid main(){gl_FragColor=vec4(receiverClearance150(vP,normalize(vN),vec2(-1.0))/.65,0.0,0.0,1.0);}')};
  const m=new T.ShaderMaterial({uniforms:{contactTex108:{value:contactTex108},shelterReady111:{value:1}},vertexShader:'attribute vec3 qaP;attribute vec3 qaN;varying vec3 vP;varying vec3 vN;void main(){vP=qaP;vN=qaN;gl_Position=vec4(position,1.0);gl_PointSize=1.0;}',fragmentShader:fragment,depthTest:false,depthWrite:false,toneMapped:false});
  const obj=new T.Points(g,m);obj.frustumCulled=false;const sc=new T.Scene();sc.add(obj);const rt=new T.WebGLRenderTarget(n,1,{depthBuffer:false,stencilBuffer:false,type:T.UnsignedByteType});const old=r.getRenderTarget(),pixels=new Uint8Array(4*n);
  try{r.setRenderTarget(rt);r.clear();r.render(sc,new T.Camera());r.readRenderTargetPixels(rt,0,0,n,1,pixels);}
  finally{r.setRenderTarget(old);rt.dispose();g.dispose();m.dispose();}
  let maxError=0,mismatched=0;const failures=[];for(let i=0;i<n;i++){const expected=Math.round(samples[i].estimate/.65*255),actual=pixels[i*4],err=Math.abs(actual-expected);maxError=Math.max(maxError,err);if(err>1||pixels[i*4+3]<254){mismatched++;if(failures.length<8)failures.push({i,expected,actual,alpha:pixels[i*4+3]});}}
  return {n,maxError,mismatched,failures,ok:mismatched===0};
 };
 `;
}
