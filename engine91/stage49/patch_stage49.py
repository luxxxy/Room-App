"""TEST9 targeted sofa albedo and cloth tailoring, with exact source guard.
No private image bytes are included; use previously approved embedded floral crop.
"""
from pathlib import Path
import sys,hashlib,re
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes()
expected='2ab07d89f9752704c26743c279e49fe7bc63994d25c4d566f38c0b9fb31d4016'
if '--rebase' not in sys.argv[3:]: assert hashlib.sha256(raw).hexdigest()==expected
s=raw.decode();original=s
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a),n)
 s=s.replace(a,b,n)
def between(a,b,replacement):
 global s
 assert s.count(a)==1,(a,s.count(a))
 assert s.count(b)==1,(b,s.count(b))
 start=s.index(a);end=s.index(b,start+len(a))
 s=s[:start]+replacement+s[end:]
rep('flowers.userData.roomFloralUpholstery=true;',"""// TEST9: recover the photographed botanical print on both cloth surfaces,
// rather than assign fine paisley bedding to the entire sofa seat. De-light
// the pre-existing sofa crop: nearby neutral cloth radiance estimates exposure,
// while pigment colour and detail remain. The mesh supplies actual folds/shadows.
function sofaFloralAlbedo125(source){
 const c=document.createElement('canvas');c.width=c.height=2;
 const g=c.getContext('2d',{willReadFrequently:true});g.fillStyle='#dedbd4';g.fillRect(0,0,2,2);
 const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;
 map.wrapS=map.wrapT=T.MirroredRepeatWrapping;map.anisotropy=Math.min(8,r.capabilities.getMaxAnisotropy());
 map.flipY=false;map.userData.roomSofaNeutralPrint125=true;
 const build=()=>{
  const im=source.image;if(!im||!(im.width&&im.height))return;
  const w=Math.min(im.width,512),h=Math.min(im.height,512);c.width=w;c.height=h;g.drawImage(im,0,0,w,h);
  const a=g.getImageData(0,0,w,h),d=a.data,S=w+1,lum=new Float32Array(w*h),bg=new Float32Array(S*(h+1)),weights=new Float32Array(S*(h+1));
  let sum=0,count=0;
  for(let y=0;y<h;y++){let br=0,wr=0;for(let x=0;x<w;x++){
   const k=x+y*w,i=4*k,l=.2126*d[i]+.7152*d[i+1]+.0722*d[i+2];lum[k]=l;
   const sat=Math.max(d[i],d[i+1],d[i+2])-Math.min(d[i],d[i+1],d[i+2]);
   const weight=Math.max(0,1-sat/29)*Math.min(1,Math.max(0,(l-72)/55));
   br+=weight*l;wr+=weight;sum+=weight*l;count+=weight;
   bg[x+1+(y+1)*S]=br+bg[x+1+y*S];weights[x+1+(y+1)*S]=wr+weights[x+1+y*S];
  }}
  const mid=sum/Math.max(1,count),rad=Math.max(18,Math.round(h*.16));
  const rect=(arr,x0,y0,x1,y1)=>arr[x1+y1*S]-arr[x0+y1*S]-arr[x1+y0*S]+arr[x0+y0*S];
  for(let y=0;y<h;y++)for(let x=0;x<w;x++){
   const k=x+y*w,i=4*k,l=lum[k],x0=Math.max(0,x-rad),y0=Math.max(0,y-rad),x1=Math.min(w,x+rad+1),y1=Math.min(h,y+rad+1);
   const ws=rect(weights,x0,y0,x1,y1),base=T.MathUtils.clamp((rect(bg,x0,y0,x1,y1)+mid*40)/(ws+40),mid*.80,mid*1.23);
   const chroma=Math.max(d[i],d[i+1],d[i+2])-Math.min(d[i],d[i+1],d[i+2]),rel=l/base;
   const textileFlat=T.MathUtils.smoothstep(rel,.70,.97)*(1-T.MathUtils.smoothstep(chroma,10,27));
   const print=229*Math.pow(T.MathUtils.clamp(rel,0,1.10),1.2);
   const target=T.MathUtils.lerp(print,226+T.MathUtils.clamp((l-base)*.23,-11,11),textileFlat*.92);
   for(let j=0;j<3;j++){
    // Preserve purple clusters and green stems even when cloth is normalized.
    const pigment=(d[i+j]-l)*T.MathUtils.clamp(218/base,1.1,1.75)*(1-.60*textileFlat);
    const weave=.75*Math.sin(x*2.7)+.6*Math.sin(y*2.5);
    d[i+j]=Math.round(T.MathUtils.clamp(target+pigment+[2,0,-2][j]+weave,0,255));
   }
  }
  g.putImageData(a,0,0);map.needsUpdate=true;
 };
 textureReady277.then(build);if(source.image?.complete&&source.image.width)build();
 return map;
}
flowers.map=sofaFloralAlbedo125(flowers.map);
flowers.userData.roomFloralUpholstery=true;""")
between('function sofaWeave112(patterned){','const sofaBase109=mat',"""function sofaWeave112(patterned){
 const W=patterned?1024:384,H=patterned?256:256,canvas=document.createElement('canvas');canvas.width=W;canvas.height=H;
 const ctx=canvas.getContext('2d',{willReadFrequently:true});
 let seed=patterned?125609:18391;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)|0;return (seed>>>0)/4294967296;};
 ctx.fillStyle=patterned?'#b49d83':'#8d8276';ctx.fillRect(0,0,W,H);
 if(patterned){
  // Dark sepia, irregularly layered vintage city/tapestry motifs. Variable
  // width, height, shape, roofline and spacing; deliberately no regular plaid.
  // Distressed strokes approximate jacquard woven print rather than literal
  // crisp windows or outlined rectangles.
  for(let layer=0;layer<3;layer++){
   let x=-30;while(x<W+20){
    const w=20+rand()*65,y=-10+rand()*136,h=85+rand()*170;
    const palette=layer===0?['#9b8068','#c0a88b','#ac8c70','#8d725f']:layer===1?['#7c5e49','#ad9375','#624536','#9b7860']:['#4b342b','#604537','#382a26','#795947'];
    const color=palette[Math.floor(rand()*palette.length)];const yy=y+rand()*22;
    ctx.fillStyle=color;ctx.beginPath();
    ctx.moveTo(x,Math.min(H,y+h));ctx.lineTo(x+2,yy+rand()*12);
    ctx.lineTo(x+w*.16,yy+rand()*10-8);ctx.lineTo(x+w*.28,yy-5-rand()*14);
    ctx.lineTo(x+w*.51,yy+4-rand()*12);ctx.lineTo(x+w*.66,yy+rand()*16);
    ctx.lineTo(x+w*.90,yy-3+rand()*20);ctx.lineTo(x+w*.94,y+h);ctx.closePath();
    ctx.globalAlpha=layer===0?.34:layer===1?.63:.80;ctx.fill();
    // Interrupted vertical and horizontal architectural engraving marks at
    // different scales, soft ragged contours and dark irregular filaments.
    for(let i=0;i<15+Math.floor(w*.5);i++){
     const px=x+rand()*w,py=y+rand()*h,len=5+rand()*36;
     ctx.globalAlpha=.30+rand()*.45;ctx.strokeStyle=rand()<.52?'#493228':rand()<.45?'#d1b99b':'#94745a';ctx.lineWidth=.9+rand()*3.5;
     ctx.beginPath();ctx.moveTo(px,py);if(rand()<.68)ctx.lineTo(px+(rand()-.5)*8,py+len);else ctx.lineTo(px+len,py+(rand()-.5)*7);ctx.stroke();
    }
    for(let j=0;j<4+Math.floor(rand()*8);j++){
     const px=x+w*(.15+.65*rand()),py=y+12+rand()*(h-15);
     ctx.fillStyle=rand()<.54?'#d6b99b':'#3e2d25';ctx.globalAlpha=.38+rand()*.32;
     ctx.fillRect(px,py,2+rand()*7,4+rand()*13);
    }
    x+=w*(.56+.60*rand())+(2+rand()*19);
   }
  }
  ctx.globalAlpha=1;
 }
 const im=ctx.getImageData(0,0,W,H),d=im.data;
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){
  const n=((Math.imul(x+29,73856093)^Math.imul(y+17,19349663))>>>0)%256/255-.5;
  const macro=Math.sin(x*.066+Math.sin(y*.073)*2.1)*Math.sin(y*.096+Math.sin(x*.043)*1.5);
  const mottled=Math.sin(x*.75+y*.49+Math.sin(x*.13)*2)*Math.sin(y*.62-x*.17);
  const thread=(patterned?7:13)*Math.sin(x*2.7)+(patterned?5:10)*Math.sin(y*2.5)+(patterned?15:25)*n+(patterned?4:12)*macro+(patterned?6:11)*mottled;
  const k=4*(x+y*W);
  for(let c=0;c<3;c++)d[k+c]=T.MathUtils.clamp(d[k+c]+thread,0,255);
 }ctx.putImageData(im,0,0);
 const t=new T.CanvasTexture(canvas);t.colorSpace=T.SRGBColorSpace;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=Math.min(8,r.capabilities.getMaxAnisotropy());t.needsUpdate=true;return t;
}
""")
rep('sofaBase109.bumpMap=sofaBase109.map;sofaBase109.bumpScale=.0007;sofaFront112.bumpMap=sofaFront112.map;sofaFront112.bumpScale=.0006;', 'sofaBase109.bumpMap=sofaBase109.map;sofaBase109.bumpScale=.00035;sofaFront112.bumpMap=null;sofaFront112.bumpScale=0;sofaBase109.userData.roomFabricFix535=true;sofaFront112.userData.roomFabricFix535=true;')
rep('function floralCover110(rx,ry){const m=floral.clone();m.map=floral.map.clone();m.map.wrapS=m.map.wrapT=T.MirroredRepeatWrapping;m.map.repeat.set(rx,ry);m.map.needsUpdate=true;return m;}','function floralCover110(rx,ry){const m=flowers.clone();m.color.setHex(0xffffff);m.map=flowers.map.clone();m.map.wrapS=m.map.wrapT=T.MirroredRepeatWrapping;m.map.repeat.set(rx,ry);m.map.needsUpdate=true;return m;}')
rep('const seatCover112=sheets.clone();seatCover112.color.setHex(0xece7df);seatCover112.map=neutralFabric114(sheets.map,"linen");seatCover112.map.wrapS=seatCover112.map.wrapT=T.MirroredRepeatWrapping;seatCover112.map.repeat.set(2.5,1.10);seatCover112.map.needsUpdate=true;', 'const seatCover112=floralCover110(3.35,1.70);seatCover112.map.offset.set(.19,.12);seatCover112.map.needsUpdate=true;')
rep('const fold=.004*(.5+.5*Math.sin(u*29-v*13))+.014*Math.pow(Math.sin(u*13+v*8),4)*(.55+.45*Math.sin(v*Math.PI));','const fold=.006*(.5+.5*Math.sin(u*39-v*11))+.021*Math.pow(Math.sin(u*15+v*8+.6*Math.sin(u*18)),4)*(.55+.45*Math.sin(v*Math.PI));')
rep('const hang=.19+.060*Math.sin(u*11)+.025*Math.sin(u*27)+.013*Math.sin(u*39);','const hang=.205+.065*Math.sin(u*10.4+1.4)+.034*Math.sin(u*24.3)+.014*Math.sin(u*42.1);')
rep('backCover112.color.setHex(0xeee9e1);','backCover112.color.setHex(0xffffff);')
rep('backCover112.map.repeat.set(2.75,.85);','backCover112.map.repeat.set(3.35,1.23);')
# Physical wrinkles from actual mesh instead of the dark stripes in photo or a flat spread.
rep('const folds=.016+.028*Math.pow(.5+.5*Math.sin(u*28+v*5),4)*Math.sin(Math.PI*v)+.016*Math.pow(Math.sin(u*11-v*6),2)*(.3+.7*v);','const folds=.015+.034*Math.pow(.5+.5*Math.sin(u*33+v*6+.8*Math.sin(u*17)),4)*Math.sin(Math.PI*v)+.018*Math.pow(Math.sin(u*11-v*6),2)*(.3+.7*v);')
rep('const throwMat110=sheets.clone();throwMat110.color.setHex(0xe9e4dc);throwMat110.map=neutralFabric114(sheets.map,"linen");throwMat110.map.wrapS=throwMat110.map.wrapT=T.MirroredRepeatWrapping;throwMat110.map.repeat.set(1.35,1.35*(.44/1.53)*(426/184));throwMat110.map.needsUpdate=true;',"""// The white blanket itself is nearly plain. Avoid an imported photograph
// of wrinkled fabric giving duplicated long directional dark shading lines.
// A softly woven, warm gray-white field retains fine cloth detail.
const throwMat110=mat(0xe7e4dc,.98);const throwCanvas125=document.createElement('canvas');throwCanvas125.width=throwCanvas125.height=128;
{
 const cc=throwCanvas125.getContext('2d'),im=cc.createImageData(128,128),data=im.data;
 for(let y=0;y<128;y++)for(let x=0;x<128;x++){let k=(x+128*y)*4;
  const jitter=(((Math.imul(x+13,73856093)^Math.imul(y+21,19349663))>>>0)%97/97-.5);
  const thread=1.6*Math.sin(x*2.7)+1.4*Math.sin(y*2.5)+3.0*jitter+.7*Math.sin(x*.2+y*.13);
  data[k]=241+thread;data[k+1]=239+thread;data[k+2]=235+thread;data[k+3]=255;
 }
 cc.putImageData(im,0,0);
}
throwMat110.map=new T.CanvasTexture(throwCanvas125);throwMat110.map.colorSpace=T.SRGBColorSpace;throwMat110.map.wrapS=throwMat110.map.wrapT=T.RepeatWrapping;throwMat110.map.repeat.set(7.5,2.2);throwMat110.map.needsUpdate=true;
""")
rep('const z=-.43+1.39*u+.058*Math.sin(v*5.2+u*7),bunch=.5+.5*Math.sin(u*10+1.2),x=-2.09+.42*v+.045*Math.sin(v*11+u*12)*Math.sin(Math.PI*v)+.041*Math.sin(u*13+v*4);','const z=-.48+1.49*u+.061*Math.sin(v*5.2+u*7),bunch=.5+.5*Math.sin(u*10+1.2),x=-2.105+.40*v+.057*Math.sin(v*11+u*12)*Math.sin(Math.PI*v)+.045*Math.sin(u*13+v*4);')
rep('const bunch1=Math.exp(-((u-.28)**2)/.055),bunch2=Math.exp(-((u-.65)**2)/.036);const ridge=(.065+.065*bunch1)*Math.exp(-((v-.35-.17*Math.sin(u*12))**2)/.023)+.115*bunch2*Math.exp(-((v-.65-.12*Math.sin(u*8))**2)/.035)+.055*Math.pow(.5+.5*Math.sin(u*27-v*14),3)*(.3+.7*bunch);','const bunch1=Math.exp(-((u-.28)**2)/.055),bunch2=Math.exp(-((u-.65)**2)/.036);const ridge=(.085+.075*bunch1)*Math.exp(-((v-.35-.17*Math.sin(u*12))**2)/.015)+.125*bunch2*Math.exp(-((v-.65-.12*Math.sin(u*8))**2)/.026)+.042*Math.pow(.5+.5*Math.sin(u*29-v*19+.7*Math.sin(u*19)),3)*(.3+.7*bunch);')
# Floral reverse at the small turned end only; the blanket is white in the middle.
rep('const edge=(u>.70+.045*Math.sin(v*9)&&v>.36+.06*Math.sin(u*11))||(v>.83+.045*Math.sin(u*10)&&u>.28);','const edge=(u>.85+.025*Math.sin(v*9)&&v>.60+.06*Math.sin(u*11))||(u<.12+.03*Math.sin(v*7)&&v<.35);')
rep('const edgeMat114=floralCover110(1.3,.48);','const edgeMat114=floralCover110(2.16,.65);')
rep('const folded110=cloth250(floralCover110(.62,.85),','const folded110=cloth250(floralCover110(.72,.93),')
assert re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',s)==re.findall(r'data:image/[a-zA-Z0-9+.-]+;base64,[A-Za-z0-9+/=]+',original)
assert re.findall(r'version:"9\.1-dev",stage:\d+',s)==re.findall(r'version:"9\.1-dev",stage:\d+',original)
rep('version:"9.1-dev",stage:48','version:"9.1-dev",stage:49')
rep('grouped-geometry91-stage48-window-reference|','grouped-geometry91-stage49-window-sofa-reference|')
dst.write_text(s)
print('sofa candidate',dst,len(dst.read_bytes()),hashlib.sha256(dst.read_bytes()).hexdigest())
