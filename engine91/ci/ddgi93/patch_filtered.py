import sys,hashlib,pathlib
p=pathlib.Path(sys.argv[1]);s=p.read_text(); assert hashlib.sha256(p.read_bytes()).hexdigest()=='96433677219707706fc90ceac81b9f242baafbfaa4993200ddfa17804ff826cc'
def edit(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b)
edit('const focus115=region114?region114.lo.map((v,k)=>(v+region114.hi[k])*.5):camera.position.toArray();', '''const focus115=region114?region114.lo.map((v,k)=>(v+region114.hi[k])*.5):camera.position.toArray();
const liveFiltered93=new Float32Array(probes317.length),liveMom93=new Float32Array(probes317.length),liveFilterDone93=new Uint8Array(liveKnown115.length),liveEdge93=new Uint8Array(liveKnown115.length*3);
// Exact same bilateral filter as the final atlas path; no low-sample preview
// or use of untraced neighbors. Each completed fine probe is memoized.
function filterLive93(j){
 if(liveFilterDone93[j])return true;if(!liveKnown115[j])return false;
 const xyz=[j%gx317,Math.floor(j/gx317)%gy317,Math.floor(j/(gx317*gy317))],shape=[gx317,gy317,gz317],stride=[1,gx317,gx317*gy317],step=[5/gx317,2.65/gy317,5.9/gz317];
 const i=j*3,p=livePos115(...xyz),l=probes317[i]*.2126+probes317[i+1]*.7152+probes317[i+2]*.0722;
 // Check all required neighbors before writing; invalid probes don't contribute.
 for(let k=0;k<3;k++)for(const sign of [-1,1]){const c=xyz[k]+sign;if(c<0||c>=shape[k])continue;const q=j+sign*stride[k];if(liveValid115[q]&&!liveKnown115[q])return false;}
 // Float32 accumulation matters: match the original typed-array arithmetic.
 liveFiltered93.set(probes317.subarray(i,i+3),i);liveMom93.set(moments346.subarray(i,i+3),i);let sum=2;
 for(let k=0;k<3;k++)for(const sign of [-1,1]){
  const c=xyz[k]+sign;if(c<0||c>=shape[k])continue;const q=j+sign*stride[k],a=q*3;if(!liveValid115[q])continue;
  const edge=(sign>0?j:q)*3+k;let vis=liveEdge93[edge];if(!vis){const d=[0,0,0];d[k]=1;const a0=sign>0?p:livePos115(xyz[0]-(k===0?1:0),xyz[1]-(k===1?1:0),xyz[2]-(k===2?1:0));vis=blockedSegment91(a0,a0.map((v,a)=>v+d[a]*step[k]),d,step[k],.008)?2:1;liveEdge93[edge]=vis;}if(vis===2)continue;
  const ll=probes317[a]*.2126+probes317[a+1]*.7152+probes317[a+2]*.0722;
  const w=Math.exp(-Math.abs(l-ll)/(.008+.30*Math.max(l,ll)))*chromaWeight831(probes317[i],probes317[i+1],probes317[i+2],probes317[a],probes317[a+1],probes317[a+2]);sum+=w;
  for(let b=0;b<3;b++){liveFiltered93[i+b]+=w*probes317[a+b];liveMom93[i+b]+=w*moments346[a+b];}
 }
 for(let b=0;b<3;b++){liveFiltered93[i+b]=(liveFiltered93[i+b]+probes317[i+b])/sum;liveMom93[i+b]=(liveMom93[i+b]+moments346[i+b])/sum;}
 liveFilterDone93[j]=1;return true;
}''')
edit('const zmin=Math.max(0,Math.floor((part.zStart-.5)/gz317*(nz313-1))),zmax=Math.min(nz313-1,Math.ceil((part.zEnd+.5)/gz317*(nz313-1)));', '''const zmin=Math.max(0,Math.floor((part.zStart-2.5)/gz317*(nz313-1))),zmax=Math.min(nz313-1,Math.ceil((part.zEnd+2.5)/gz317*(nz313-1)));
 const liveFocus93=camera.position.toArray();''')
edit('rank:p.reduce((a,v,k)=>a+(v-focus115[k])**2,0)', 'rank:p.reduce((a,v,k)=>a+(v-liveFocus93[k])**2,0)')
edit('if(!liveKnown115[k]){unknown=true;continue;}const src=livePos115(x,y,z)', 'if(!filterLive93(k)){unknown=true;continue;}const src=livePos115(x,y,z)')
edit('rgb[a]+=w*probes317[k*3+a];mom[a]+=w*moments346[k*3+a];', 'rgb[a]+=w*liveFiltered93[k*3+a];mom[a]+=w*liveMom93[k*3+a];')
# Local path is not production and lacks neighboring exact incremental data; preserve prior final path.
edit('if(!ddgiValid115())return;\n const stride=gx317*gy317*3', 'if(!ddgiValid115()||local358)return;\n const stride=gx317*gy317*3')
pathlib.Path(sys.argv[2]).write_text(s)
