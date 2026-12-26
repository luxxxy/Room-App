"""Narrow photo-reference correction on exact TEST12 stage74.
No private image bytes, new samplers, leather, material IDs, layout changes.
Only pillow photo UV + neutralization, sofa front procedural print and upper
artificial piping which crosses visible print. Existing left woven end remains.
"""
from pathlib import Path
import hashlib,sys,re
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes()
expected='3088ea3a5024995482a443291a63a9bfc11d703f47833a684f316bc8453d2e1a'
if '--rebase' not in sys.argv[3:]: assert hashlib.sha256(raw).hexdigest()==expected
s=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:150],s.count(a))
 s=s.replace(a,b)
# Reference shows actual botanical printed foliage with real folds. Preserve
# original RGB pigment and existing physical slumped mesh; attenuate only
# large low-chroma capture shading, which was otherwise double lit.
rep('target=200+(.33+.25*pigment)*wide+(.44+.15*pigment)*(l-local)-.09*chroma+grain*.36;\n    retain=.78;',
'''target=202+(.16+.27*pigment)*wide+(.28+.26*pigment)*rel-.07*chroma+grain*.24;
    retain=.82;''')
# Keep original source crop unmodified; source canvas ratio 3.19, rendered
# mesh face ratio 1.97. A .62-width centered crop restores print proportions.
rep('pm.map.repeat.set(.79,1);pm.map.offset.set(.105,0);','pm.map.repeat.set(.62,1);pm.map.offset.set(.19,0);')
# Physical aspect and irregular fine scale. Keep established dark tapestry
# vs grey end wrap distinction and current material/shader identities.
rep('const W=patterned?1024:384,H=patterned?256:256,canvas=document.createElement(\'canvas\');','const W=patterned?1536:384,H=patterned?272:256,canvas=document.createElement(\'canvas\');')
rep("ctx.fillStyle=patterned?'#b49d83':'#8d8276';","ctx.fillStyle=patterned?'#a18a70':'#8d8276';")
rep('const w=20+rand()*65,y=-10+rand()*136,h=85+rand()*170;','const w=20+rand()*65,y=-18+rand()*148,h=70+rand()*206;')
rep("const palette=layer===0?['#9b8068','#c0a88b','#ac8c70','#8d725f']:layer===1?['#7c5e49','#ad9375','#624536','#9b7860']:['#4b342b','#604537','#382a26','#795947'];","const palette=layer===0?['#846a54','#b5a084','#91745b','#735b49']:layer===1?['#69503e','#9b8165','#503b30','#82644e']:['#382723','#4b352a','#2e2422','#674a39'];")
rep('ctx.globalAlpha=layer===0?.34:layer===1?.63:.80;ctx.fill();','ctx.globalAlpha=layer===0?.26:layer===1?.46:.68;ctx.fill();')
rep('for(let i=0;i<15+Math.floor(w*.5);i++){','for(let i=0;i<24+Math.floor(w*.7);i++){')
rep("const px=x+rand()*w,py=y+rand()*h,len=5+rand()*36;","const px=x+rand()*w,py=y+rand()*h,len=7+rand()*48;")
rep("ctx.globalAlpha=.30+rand()*.45;ctx.strokeStyle=rand()<.52?'#493228':rand()<.45?'#d1b99b':'#94745a';ctx.lineWidth=.9+rand()*3.5;","ctx.globalAlpha=.24+rand()*.48;ctx.strokeStyle=rand()<.52?'#3c2c26':rand()<.45?'#c3a78a':'#86684f';ctx.lineWidth=.65+rand()*2.2;")
rep('if(rand()<.68)ctx.lineTo(px+(rand()-.5)*8,py+len);else ctx.lineTo(px+len,py+(rand()-.5)*7);','if(rand()<.83)ctx.lineTo(px+(rand()-.5)*5,py+len);else ctx.lineTo(px+len*.55,py+(rand()-.5)*5);')
rep("ctx.fillRect(px,py,2+rand()*7,4+rand()*13);","ctx.fillRect(px,py,1+rand()*3,3+rand()*9);")
# Reference top of patterned front is draped rather than divided into a
# uniformly black piped stripe. Retain the lower construction seam only.
rep('const sofaSeam378=mat(0x51463e,.94); for(const yy of [.11,.43])','const sofaSeam378=mat(0x51463e,.94); for(const yy of [.11])')
# Exact existing map/shader leather profile and mesh source stays intact.
assert 'bedLeather:{r:.53,env:.31,amp:.13,rou:.052,alb:.028,style:1,u:690,v:690}' in s
dst.write_text(s)
print(hashlib.sha256(dst.read_bytes()).hexdigest())
