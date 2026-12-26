import sys,hashlib,pathlib
p=pathlib.Path(sys.argv[1]);s=p.read_text();assert hashlib.sha256(p.read_bytes()).hexdigest()=='107461c785b2fc5b383db672e86c729e4822fbce0de680ab345bb883a85473e7'
def edit(a,b):
 global s
 assert s.count(a)==1,s.count(a);s=s.replace(a,b)
edit(''' // Check all required neighbors before writing; invalid probes don't contribute.
 for(let k=0;k<3;k++)for(const sign of [-1,1]){const c=xyz[k]+sign;if(c<0||c>=shape[k])continue;const q=j+sign*stride[k];if(liveValid115[q]&&!liveKnown115[q])return false;}''',''' // Check only actual visible neighbors before writing. A physically
 // occluded neighbor is not a dependency, regardless of tracing order.
 function edgeVisible93(k,sign,q){const edge=(sign>0?j:q)*3+k;let vis=liveEdge93[edge];if(!vis){const d=[0,0,0];d[k]=1;const a0=sign>0?p:livePos115(xyz[0]-(k===0?1:0),xyz[1]-(k===1?1:0),xyz[2]-(k===2?1:0));vis=blockedSegment91(a0,a0.map((v,a)=>v+d[a]*step[k]),d,step[k],.008)?2:1;liveEdge93[edge]=vis;}return vis!==2;}
 for(let k=0;k<3;k++)for(const sign of [-1,1]){const c=xyz[k]+sign;if(c<0||c>=shape[k])continue;const q=j+sign*stride[k];if(liveValid115[q]&&!liveKnown115[q]&&edgeVisible93(k,sign,q))return false;}''')
edit('''  const edge=(sign>0?j:q)*3+k;let vis=liveEdge93[edge];if(!vis){const d=[0,0,0];d[k]=1;const a0=sign>0?p:livePos115(xyz[0]-(k===0?1:0),xyz[1]-(k===1?1:0),xyz[2]-(k===2?1:0));vis=blockedSegment91(a0,a0.map((v,a)=>v+d[a]*step[k]),d,step[k],.008)?2:1;liveEdge93[edge]=vis;}if(vis===2)continue;''','''  if(!edgeVisible93(k,sign,q))continue;''')
edit('''if(!filterLive93(k)){unknown=true;continue;}const src=livePos115(x,y,z),delta=p.map((v,a)=>v-src[a]),dist=Math.hypot(...delta);if(dist>.025&&blockedSegment91(src,p,delta.map(v=>v/dist),dist,.012))continue;''','''const src=livePos115(x,y,z),delta=p.map((v,a)=>v-src[a]),dist=Math.hypot(...delta);if(dist>.025&&blockedSegment91(src,p,delta.map(v=>v/dist),dist,.012))continue;if(!filterLive93(k)){unknown=true;continue;}''')
pathlib.Path(sys.argv[2]).write_text(s)
