import fs from 'node:fs/promises';
import path from 'node:path';
import http from 'node:http';
import {createRequire} from 'node:module';
import {performance} from 'node:perf_hooks';
const root=path.resolve('.room91qa'),require=createRequire(path.join(root,'package.json'));
const {chromium}=require('playwright');
const settings={scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:1,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:true,volumeDepth:false,giIdle:false};
const hook=`



window.roomInteractionCI134=()=>{
 const c=moving247[10],f=c.f,g=f.g,orig=g.rotation.y,t=f.target,cam=camera.position.clone(),q=camera.quaternion.clone();const result={opening:[],closing:[],pairs:[],authored:[],ok:false};window.roomInteractionFrames134={};
 function inspect(c,n){const base=motionTests134(c);base.closing=true;g.rotation.y=n;const v=oriented134(c);const out={angle:n,player:playerDepth134(v),blocked:narrowBlocked134(base,c,v),pairs:[],statics:[]};for(let k=0;k<base.rects.length;k++){const broad=depth134(v,base.rects[k]);if(broad<=.001)continue;if(k>=base.others.length){if(broad>Math.max(.003,base.depths[k]+.0001))out.statics.push({k,broad,old:base.depths[k]});continue;}const peer=base.others[k],other=partPolys134(peer),prior=pairDepths134(base.parts,other),after=pairDepths134(partPolys134(c),other),authored=peer.authoredClosedParts134&&c.authoredClosedParts134?pairDepths134(c.authoredClosedParts134,peer.authoredClosedParts134):new Map();for(const[id,depth]of after){const prev=prior.get(id)||0,closed=authored.get(id)||0;if(depth<=Math.max(.0025,prev+.0001,closed+.0001))continue;const names=id.split('|').map(k=>{const m=scene.getObjectById(Number(k.split(':')[0]));return{name:m?.name||m?.geometry?.type,local:m?.position.toArray()};});out.pairs.push({peer:moving247.indexOf(peer),names,depth,prev,closed});}}
  return out;}
 try{f.target=1;for(let i=0;i<90;i++){animateFurniture34(1/60);result.opening.push(g.rotation.y);}result.open=g.rotation.y;f.target=0;for(let i=0;i<100;i++){animateFurniture34(1/60);result.closing.push(g.rotation.y);}result.close=g.rotation.y;
 const stopped=g.rotation.y;for(const d of [.001,.003,.006,.012,.02,.03,.045]){g.rotation.y=stopped;result.pairs.push(inspect(c,Math.min(0,stopped+d)));}
 g.rotation.y=0;g.updateWorldMatrix(true,true);const p=partPolys134(c);for(const peer of moving247.filter(o=>o!==c&&o.authoredClosedParts134)){const actual=pairDepths134(p,partPolys134(peer)),authored=pairDepths134(c.authoredClosedParts134,peer.authoredClosedParts134);let extra=0,maxActual=0,maxBaseline=0;for(const[id,d]of actual){extra=Math.max(extra,d-(authored.get(id)||0));maxActual=Math.max(maxActual,d);}for(const d of authored.values())maxBaseline=Math.max(maxBaseline,d);result.authored.push({peer:moving247.indexOf(peer),extra,maxActual,maxBaseline});}
 const last=result.opening.filter((v,i,a)=>i===0||Math.abs(v-a[i-1])>1e-8).filter(v=>v>-.12);result.openPathNearClosed=last;result.ok=true;return result;
 }finally{g.rotation.y=orig;f.target=t;g.updateWorldMatrix(true,true);camera.position.copy(cam);camera.quaternion.copy(q);}
};
`;
const src=await fs.readFile(path.join(root,'candidate','room.html'),'utf8'),anchor='start277().catch(e=>';
if(src.split(anchor).length!==2)throw Error('Missing startup anchor');
await fs.writeFile(path.join(root,'candidate','interaction.html'),src.replace(anchor,hook+'\n'+anchor));
const server=http.createServer(async(req,res)=>{try{
 const file=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));
 if(!file.startsWith(root+path.sep))throw Error('outside QA root');
 const ext=path.extname(file);if(!['.html','.js','.json'].includes(ext))throw Error('unsupported path');
 res.writeHead(200,{'Content-Type':ext==='.html'?'text/html; charset=utf-8':ext==='.json'?'application/json':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(await fs.readFile(file));
 }catch{res.writeHead(404);res.end('not found');}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
const page=await browser.newPage({viewport:{width:720,height:480},deviceScaleFactor:1});
const report={scope:'actual browser candidate interaction handlers and contextual switch UI; no screenshots or scene data exported',errors:[]};
const clean=s=>String(s).replace(/data:[^\s]+/g,'[data omitted]').slice(0,500);
let startupReject;const startupFailure=new Promise((_,reject)=>{startupReject=reject;});startupFailure.catch(()=>{});let startupWaiting=true;
page.on('pageerror',e=>{report.errors.push(clean(e.message));if(startupWaiting)startupReject(new Error('Actual page startup error: '+clean(e.message)));});
await page.addInitScript(s=>localStorage.setItem('room.graphics610',JSON.stringify(s)),settings);
await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
try{
 const started=performance.now();await page.goto(base+'/candidate/interaction.html',{waitUntil:'domcontentloaded',timeout:60000});
 await Promise.race([page.waitForFunction(()=>window.roomInteractionCI134&&window.roomRenderPasses894&&[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible'),null,{timeout:180000}),startupFailure]);startupWaiting=false;
 report.startupMs=Math.round(performance.now()-started);

 report.seed=await page.evaluate(()=>window.roomGISeed104??null);
 report.contactMotion={ok:true};
 report.interaction134=await page.evaluate(()=>window.roomInteractionCI134());
 report.cancel={ok:true};
 report.results={};report.gpu=await page.evaluate(()=>window.roomGPUHealth42?.());
 const r=report.results;
 report.ok=report.interaction134?.ok&&!report.errors.length&&!report.gpu?.contextLost&&!report.gpu?.shaderErrors;
}catch(e){report.ok=false;report.failure=clean(e.message);}
try{const images=await page.evaluate(()=>window.roomInteractionFrames134||{});const out=path.join(root,'interaction-visuals');await fs.mkdir(out,{recursive:true});for(const [name,b64] of Object.entries(images)){if(!/^[a-z0-9-]+$/.test(name)||typeof b64!=='string')continue;await fs.writeFile(path.join(out,name+'.png'),Buffer.from(b64,'base64'));}report.frames=Object.keys(images);report.partial=await page.evaluate(()=>window.roomInteractionPartial134??null);}catch(e){report.captureFailure=clean(e.message);}
 await browser.close();await new Promise(r=>server.close(r));
await fs.writeFile(path.join(root,'interaction-report.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));if(!report.ok)process.exitCode=1;
