import fs from 'node:fs/promises';import path from 'node:path';import http from 'node:http';import {createRequire} from 'node:module';import crypto from 'node:crypto';import {performance} from 'node:perf_hooks';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json')),{chromium}=require('playwright');
const mode='occupancy',dir='occupancy-candidate',sha='0bba1901927b99dbc3420b1d756748170d70537aa22d7e2643ead677c90c091c';
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:1,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const survey=`
window.roomReceiverSurvey150=async function(){
 const low=JSON.parse(JSON.stringify(window.roomProbeOccupancy129));
 const day=await probeValidity129([16,10,18],(x,y,z)=>[-2.5+5*(x+.5)/16,2.65*(y+.5)/10,-3.04+5.9*(z+.5)/18],'day100');
 const artificial=await probeValidity129([16,9,18],(x,y,z)=>[-2.5+5*x/15,2.65*y/8,-3.04+5.9*z/17],'artificial100');
 const count=a=>a.reduce((x,v)=>x+v,0);
 return {low,high:{day:window.roomProbeOccupancy129.day100,artificial:window.roomProbeOccupancy129.artificial100},maskCounts:[count(day),count(artificial)]};
};
`;
const hook=`
window.roomOccupancyAudit151=true;
window.roomReceiverView150=function(){
 const old=camera.position.clone(),q=camera.quaternion.clone(),out=[];
 for(const [name,p,t] of [['wardrobe',[.2,1.55,1.55],[1.8,1.18,2.1]],['bed',[-.7,1.55,-.7],[.1,.5,-1.7]],['open-room',[.3,1.55,1.2],[-.2,1.25,-2.6]]]){
  camera.position.set(...p);camera.lookAt(...t);camera.updateMatrixWorld(true);r.shadowMap.needsUpdate=true;render368();
  const c=document.createElement('canvas');c.width=128;c.height=76;const ctx=c.getContext('2d',{willReadFrequently:true});ctx.drawImage(r.domElement,0,0,c.width,c.height);const data=ctx.getImageData(0,0,c.width,c.height).data;
  let mean=0,sq=0,n=0;for(let y=8;y<68;y++)for(let x=28;x<100;x++){const i=4*(x+y*c.width),v=(.2126*data[i]+.7152*data[i+1]+.0722*data[i+2])/255;mean+=v;sq+=v*v;n++;}
  const gl=r.getContext(),types=new Set([gl.SAMPLER_2D,gl.SAMPLER_CUBE,gl.SAMPLER_3D,gl.SAMPLER_2D_SHADOW,gl.SAMPLER_CUBE_SHADOW,gl.SAMPLER_2D_ARRAY,gl.SAMPLER_2D_ARRAY_SHADOW,gl.INT_SAMPLER_2D,gl.INT_SAMPLER_3D,gl.INT_SAMPLER_CUBE,gl.INT_SAMPLER_2D_ARRAY,gl.UNSIGNED_INT_SAMPLER_2D,gl.UNSIGNED_INT_SAMPLER_3D,gl.UNSIGNED_INT_SAMPLER_CUBE,gl.UNSIGNED_INT_SAMPLER_2D_ARRAY]);let maxSamplers=0,failed=0;for(const p of r.info.programs||[]){const pr=p.program,k=gl.getProgramParameter(pr,gl.ACTIVE_UNIFORMS);let count=0;for(let j=0;j<k;j++){const u=gl.getActiveUniform(pr,j);if(u&&types.has(u.type))count+=u.size;}maxSamplers=Math.max(maxSamplers,count);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))failed++;}
  out.push({name,mean:mean/n,variance:sq/n-(mean/n)**2,maxSamplers,failed,gpu:window.roomGPUHealth42(),draws:r.info.render.calls});
 }
 camera.position.copy(old);camera.quaternion.copy(q);camera.updateMatrixWorld(true);return out;
};
`;
const src=await fs.readFile(path.join(root,dir,'room.html'),'utf8');
if(crypto.createHash('sha256').update(src).digest('hex')!==sha)throw Error('wrong exact source');
const marker='return transportPacket91;\n}\n',entry='start277().catch(e=>';if(src.split(marker).length!==2||src.split(entry).length!==2)throw Error('QA anchors');let test=src.replace(marker,marker+survey).replace(entry,hook+entry);
await fs.writeFile(path.join(root,dir,'receiver-qa.html'),test);
const server=http.createServer(async(req,res)=>{try{const file=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));if(!file.startsWith(root+path.sep))throw Error('outside QA root');const ext=path.extname(file);if(!['.html','.js','.json'].includes(ext))throw Error('unsupported path');res.writeHead(200,{'Content-Type':ext==='.html'?'text/html; charset=utf-8':ext==='.json'?'application/json':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(await fs.readFile(file));}catch{res.writeHead(404);res.end('not found');}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
const page=await browser.newPage({viewport:{width:840,height:500},deviceScaleFactor:1,isMobile:true,hasTouch:true}),report={mode,sha,errors:[]};
page.on('pageerror',e=>report.errors.push(String(e.message).replace(/data:[^\s]+/g,'[omitted]').slice(0,500)));
await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);
await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
try{
 const started=performance.now();await page.goto(base+'/'+dir+'/receiver-qa.html',{waitUntil:'domcontentloaded',timeout:60000});
 await page.waitForFunction(()=>window.roomReceiverView150&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:210000});
 report.startupMs=Math.round(performance.now()-started);
 await page.waitForFunction(()=>window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid&&window.roomContact108?.().valid&&window.roomContact108?.().strength>0,null,{timeout:420000});
 report.valid=await page.evaluate(()=>({status:window.roomGI870,contact:window.roomContact108(),gpu:window.roomGPUHealth42()}));report.survey=await page.evaluate(()=>window.roomReceiverSurvey150());report.views=await page.evaluate(()=>window.roomReceiverView150());
 report.ok=!report.errors.length&&[...Object.values(report.survey.low),...Object.values(report.survey.high)].every(q=>q.baselineExact&&q.fallback.length===0&&q.oldValid+q.reopened-q.newSolid===q.actualValid)&&report.views.every(x=>x.maxSamplers<=16&&!x.failed&&!x.gpu.shaderErrors&&!x.gpu.contextLost);
}catch(e){report.ok=false;report.failure=String(e.message).slice(0,500);}
await browser.close();await new Promise(r=>server.close(r));await fs.writeFile(path.join(root,'receiver-report-'+mode+'.json'),JSON.stringify(report,null,2));console.log(JSON.stringify({ok:report.ok,failure:report.failure,mode,errors:report.errors,checked:report.survey?.checked}));if(!report.ok)process.exitCode=1;
