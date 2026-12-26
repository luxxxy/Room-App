#!/usr/bin/env python3
from pathlib import Path
import hashlib,sys
args=sys.argv[1:];rebase='--rebase' in args;args=[x for x in args if x!='--rebase'];assert len(args)==2,'usage: patch_player132.py IN OUT [--rebase]'
src=Path(args[0]).read_bytes();assert rebase or hashlib.sha256(src).hexdigest()=='f1243f5a4049ff1d887763c21cdfbdae00bec9a29e094279677c978bc79113ec','expected exact stage65'
s=src.decode();here=Path(__file__).parent
p=(here/'player132.js').read_text()+(here/'adapter132.js').read_text()
def replace(a,b):
 global s
 assert s.count(a)==1, f'expected unique anchor: {a[:90]}'
 s=s.replace(a,b)
replace('camera.position.set(-.45,1.55,1.85);function orient()', 'camera.position.set(-.45,1.55,1.85);\n'+p+'\nfunction orient()')
replace("onkeydown=e=>{if(e.target.matches('input,button')", "onkeydown=e=>{if(playerKey132(e,true))return;if(e.target.matches('input,button')")
replace('keys[a[k]||k]=true;if(a[k])e.preventDefault();', 'keys[a[k]||k]=true;if(a[k]||["w","a","s","d"].includes(k))e.preventDefault();')
replace('function hit247(c,x,z){c.f.g.updateWorldMatrix(true,false);c.inv.copy(c.f.g.matrixWorld).invert();', 'function hit247(c,x,z){if(!playerCacheActive132||!playerCacheReady132.has(c)){c.f.g.updateWorldMatrix(true,false);c.inv.copy(c.f.g.matrixWorld).invert();if(playerCacheActive132)playerCacheReady132.add(c);}')
replace('onkeyup=e=>{const k=e.key.toLowerCase()', 'onkeyup=e=>{if(playerKey132(e,false))return;const k=e.key.toLowerCase()')
replace('function stop335(){keys={};touch=null;joyStop335();velX340=velZ340=0;}', 'function stop335(){keys={};touch=null;joyStop335();velX340=velZ340=0;clearPlayerInputs132();}')
replace('function resetInput547(){velX340=velZ340=0;for(const k of Object.keys(keys))keys[k]=false;touch=null;joyStop335();}', 'function resetInput547(){stop335();}')
replace('const clearInput710=()=>{for(const k of Object.keys(keys))keys[k]=false;joy335[0]=joy335[1]=0;velX340=velZ340=0;};', 'const clearInput710=()=>stop335();')
replace('button.onclick=()=>{for(const k of Object.keys(keys))keys[k]=false;joy335[0]=joy335[1]=0;velX340=velZ340=0;};', 'button.onclick=()=>stop335();')
replace('action341.disabled=true;act335.append(action341);', 'action341.disabled=true;act335.append(action341);installPlayerControls132();')
replace('velX340=velZ340=0;requestAnimationFrame(loop);return;}if(!acceptRender91', 'stop335();requestAnimationFrame(loop);return;}if(!acceptRender91')
a='adaptGI840(dt);let f=(keys.w?1:0)';b='animateRoom(dt);update364(dt);'
assert s.count(a)==1 and s.count(b)==1
lo=s.index(a);hi=s.index(b,lo);old=s[lo:hi]
assert 'movingFree247' in old and 'steps339' in old and 'camera.position.x+=dx' in old
s=s[:lo]+'adaptGI840(dt);playerFrame132(dt);'+s[hi:]
Path(args[1]).write_text(s);print(hashlib.sha256(s.encode()).hexdigest())
