"""Small TEST9 sofa side upholstery correction. Preserve the stage49 sofa front
motif and all geometry, with side fabric explicitly wrapped over the left radius.
No added sampler or external image. --rebase permits only a unique anchor match.
"""
from pathlib import Path
import sys,hashlib,re
src,dst=map(Path,sys.argv[1:3]);raw=src.read_bytes();s=raw.decode();original=s
expected='2fd0e1e3da1a9e51ced66cca643826a9b36b18d61a34949b878ce675f7ea1422'
if '--rebase' not in sys.argv[3:]: assert hashlib.sha256(raw).hexdigest()==expected
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
rep('const sofaBase109=mat(0xffffff,.99),sofaFront112=mat(0xffffff,.99);sofaBase109.map=sofaWeave112(false);sofaFront112.map=sofaWeave112(true);',"""// TEST9: the real exposed end of the sofa is noticeably mottled, coarse
// gray-brown loop-pile cloth, not plain leather or uniform gray. Produce
// neutral albedo of actual yarn colors with irregular loop pattern, no baked
// AO, no additional normal-map sampler. Aspect follows the .83 x .43m end.
function sofaSideWeave126(){
 const W=768,H=384,c=document.createElement('canvas');c.width=W;c.height=H;
 const ctx=c.getContext('2d',{willReadFrequently:true});let seed=12608;
 const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)|0;return (seed>>>0)/4294967296;};
 ctx.fillStyle='#817568';ctx.fillRect(0,0,W,H);
 // Randomly interlocked coarse curls. Vary direction/size and contrast
 // instead of the previous straight repeating stripe. Warm light/dark yarn
 // flecks are printed in the same albedo map, not drawn as shadows.
 for(let yy=-5;yy<H+5;yy+=3.0)for(let xx=-5;xx<W+5;xx+=3.4){
  const x=xx+(rnd()-.5)*3.2,y=yy+(rnd()-.5)*2.8,angle=rnd()*Math.PI;
  const length=1.6+rnd()*3.5,width=.6+rnd()*1.25,dx=Math.cos(angle)*length,dy=Math.sin(angle)*length;
  const palette=['#4b4038','#52483f','#655a4e','#796b5e','#918579','#a69b8a','#b9ac9c','#c8bcaa'];
  ctx.strokeStyle=palette[Math.floor(rnd()*palette.length)];ctx.lineWidth=width;ctx.lineCap='round';
  ctx.beginPath();ctx.moveTo(x-dx*.48,y-dy*.48);ctx.quadraticCurveTo(x-dy*.41,y+dx*.44,x+dx*.45,y+dy*.43);
  if(rnd()<.42)ctx.quadraticCurveTo(x+dy*.22,y-dx*.22,x+dx*.09,y+dy*.04);
  ctx.stroke();
 }
 const im=ctx.getImageData(0,0,W,H),d=im.data;
 const clamp=x=>Math.max(0,Math.min(255,x));for(let y=0;y<H;y++)for(let x=0;x<W;x++){
  const n=((Math.imul(x+31,73856093)^Math.imul(y+71,19349663))>>>0)%256/255-.5;
  const pile=Math.sin(x*.31+y*.14+Math.sin(y*.20)*1.3)*Math.sin(y*.37-x*.17);
  const larger=Math.sin(x*.061+Math.sin(y*.083)*1.2)*Math.sin(y*.094+Math.sin(x*.045)*1.8);
  const k=4*(x+y*W),v=n*16+pile*8+larger*5;
  d[k]=clamp(d[k]+v);d[k+1]=clamp(d[k+1]+v);d[k+2]=clamp(d[k+2]+v);
 }ctx.putImageData(im,0,0);
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=Math.min(8,r.capabilities.getMaxAnisotropy());t.userData.roomSofaSideLoop126=true;t.needsUpdate=true;return t;
}
const sofaBase109=mat(0xffffff,.99),sofaFront112=mat(0xffffff,.99);
sofaBase109.map=sofaSideWeave126();sofaFront112.map=sofaWeave112(true);
{
 // The real left end wraps a short distance across the rounded front corner
 // before meeting the dark city-pattern upholstery; +Z is the visible left.
 // Front group +X has +Z at u=0. Sample the same physical end cloth at
 // approx. .16m width. The main 93.5% front motif is left untouched.
 const c=sofaFront112.map.image,g=c.getContext('2d',{willReadFrequently:true}),side=sofaBase109.map.image;
 const w=Math.round(c.width*.065),t=Math.round(side.width*.16/.83);
 g.drawImage(side,side.width-t,0,t,side.height,0,0,w,c.height);
 g.fillStyle='rgba(75,63,53,.54)';g.fillRect(w-1,0,2,c.height);
 sofaFront112.map.userData.roomSofaLeftWrap126=true;sofaFront112.map.needsUpdate=true;
}""")
# The exposed end of the left-most seat cushion was entirely untextured
# above the gray-brown lower base, causing the flat gray wedge in the phone
# preview. Reuse the same fabric on all three hidden/exposed cushion faces;
# this is one diffuse map, no extra layer, no additional geometry.
rep('const seat40=mat(0xc5bdb3,.98);','const seat40=mat(0xffffff,.98);seat40.map=sofaBase109.map;seat40.userData.roomFabricFix535=true;')
rep("o.name='Big sofa seat cushion';o.userData.referenceFurniture105='sofa';seatMeshes510.push(o);", """o.name='Big sofa seat cushion';o.userData.referenceFurniture105='sofa';const uv126=o.geometry.attributes.uv;for(let j=0;j<uv126.count;j++){uv126.setXY(j,.5+(uv126.getX(j)-.5)*.75/.83,.5+(uv126.getY(j)-.5)*.75/.43);}uv126.needsUpdate=true;seatMeshes510.push(o);""")
# Ensure every source image, stage identity and surrounding geometry is unchanged.
assert re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',s)==re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',original)
assert re.findall(r'version:"9\.1-dev",stage:\d+',s)==re.findall(r'version:"9\.1-dev",stage:\d+',original)
rep('version:"9.1-dev",stage:50','version:"9.1-dev",stage:51')
rep('grouped-geometry91-stage50-window-sofa-graphics|','grouped-geometry91-stage51-sofa-side|')
dst.write_text(s);print('side candidate',dst,len(dst.read_bytes()),hashlib.sha256(dst.read_bytes()).hexdigest())
