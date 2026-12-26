import fs from 'node:fs/promises';import path from 'node:path';import http from 'node:http';import {createHash} from 'node:crypto';import {createRequire} from 'node:module';
const qa=path.resolve('.room91qa'),root=path.join(qa,'candidate'),require=createRequire(path.join(qa,'package.json')),{chromium}=require('playwright');
const sha=x=>createHash('sha256').update(x).digest('hex'),raw=await fs.readFile(path.join(root,'room.html')),seedBytes=await fs.readFile(path.join(qa,'retained77','gi-seed91.json'));
if(sha(raw)!=='a7a4882354711ac02c6c8ba0e6778241eb13fdf8342bcafe5eaee3ed83ca9dba'||sha(seedBytes)!=='ce95a497325eb1a8fb5e10f1f121e7fd8dd81c7f480c1ae9122505415cd75439'||seedBytes.length!==2001097)throw Error('wrong exact source/seed');
const seed=JSON.parse(seedBytes),report={sha:sha(raw),seed:sha(seedBytes),states:{},errors:[],scope:'Exact stage77, retained exact default transport seed, actual UI lamp/TV/time, linear float actual gap and exposed wall receivers. Lower raster/reflective output settings only; no GI transport settings changed. No screenshots.'};
const save=()=>fs.writeFile(path.join(qa,'lamp-gap-report.json'),JSON.stringify(report,null,2));
function install(){
 window.qaGapCaptureHistory=[];
 const old=T.CubeCamera.prototype.update;T.CubeCamera.prototype.update=function(...args){
  window.qaGapCaptureHistory.push({at:performance.now(),on,level:lampLevel278,tv:tvOn292,tvLevel:spatial281.tv.value,day:spatial281.day.value});
  return old.apply(this,args);
 };
 const H=window.qaGapHistory=[];
 function hash(a){let h=2166136261;for(let i=0;i<a.length;i++){h^=a[i];h=Math.imul(h,16777619);}return h>>>0;}
 function state(){
  const p=window.roomLightingProgress800||{},c=window.roomContact108(),m=window.roomMotion118||{};
  return {build:window.roomEngineBuild,seed:window.roomGISeed104,progress:{stage:p.stage,done:p.done,total:p.total,elapsed:p.elapsedMs,stale:p.stale,error:p.error},cache:window.roomGICacheAudit64(),contact:{valid:c.valid,strength:c.strength,ready:c.shelterReady,dirty:c.dirtyRegion,retained:c.retained},ready:[daylightReady832.value,lampReady374.value,tvReady840.value],weights:{on,lamp:lampLevel278,light:light.intensity,day:spatial281.day.value,tv:spatial281.tv.value,tvOn:tvOn292,solar:solarFlux118.value.toArray(),env:envLevel278,clock:clockLight324.intensity,hour:hour361},probe:{enabled:gfx610.probe,active:probeActive355.value,blend:probeBlend356.value,key:!!key350,pending:!!pending356,captures:window.qaGapCaptureHistory.length,latest:window.qaGapCaptureHistory.slice(-3)},arrays:[hash(atlas313),hash(dirData346),hash(lampData374),hash(tvData376),hash(contactData108)],geometry:state348(),gpu:window.roomGPUHealth42(),dynamic:{ready:m.ready,error:m.error,revision:m.revision,passes:m.passes,local:m.local,motionSupported:window.roomDynamicSources44().motionSupported,solarError:window.roomDynamicSources44().solarError},audit:window.roomGIAudit34()};
 }
 function tune(){
  auto361=false;const e=document.getElementById('hour361');e.value='720';e.dispatchEvent(new Event('input',{bubbles:true}));
  // Disable auto exposure changes from time of day by fixed time and weather.
  // Lamp and TV values still update through actual production controls/loop.
  window.qaGapManualRender=true;
 }
 function switchMode(hour,lamp,tv){auto361=false;const e=document.getElementById('hour361');e.value=String(hour*60);e.dispatchEvent(new Event('input',{bubbles:true}));if(on!==lamp)document.querySelector('#light').click();if(tvOn292!==tv)document.querySelector('#tv').click();return state();}
 function rapid(){const initial=on;for(let i=0;i<5;i++)document.querySelector('#light').click();return {initial,end:on,state:state()};}
 function ray(p,d,max){const hit=window.qaGapRay(p,d,max,true);return hit?{t:hit.t,mat:hit.mat,n:hit.n}:null;}
 function geom(p){
  const q=p.p.map((x,k)=>x+.008*p.n[k]),escape=[];
  for(let i=0;i<48;i++){const u=(i+.5)/48,a=6.283185307*((i*.618033988749895)%1),t=Math.sqrt(u),d=p.n.map((n,k)=>n*Math.sqrt(1-u)+t*((k===p.vary?Math.cos(a):0)+(k===1?Math.sin(a):0)));escape.push(ray(q,d,.65));}
  const lp=light.getWorldPosition(new T.Vector3()).toArray(),v=lp.map((x,k)=>x-q[k]),dist=Math.hypot(...v),d=v.map(x=>x/dist);
  return {...p,escape:escape.filter(x=>!x).length/48,normalHit:ray(q,p.n,1.5),lampRay:{dist,cos:p.n.reduce((v,n,k)=>v+n*d[k],0),hit:ray(q,d,dist-.02)}};
 }
 function select(){
  if(!window.qaGapRay)throw Error('actual transport ray unavailable');
  const sets=[{axis:0,coord:2.449,n:[-1,0,0],vary:2,gap:[1.25,1.42,1.6,1.78,1.96,2.14,2.32,2.5,2.65],open:[-.95,-.65,-.35,0,.35,.65,.95]},{axis:2,coord:2.799,n:[0,0,-1],vary:0,gap:[1.02,1.12,1.22,1.32,1.42,1.52,1.67,1.83,2,2.18,2.4],open:[-.8,-.4,0,.4,.7]}];
  const rows=[];
  for(const s of sets){const group=[];for(const [kind,list] of [['gap',s.gap],['open',s.open]])for(const v of list){const p=[0,1.43,0];p[s.axis]=s.coord;p[s.vary]=v;const q=p.map((x,k)=>x+.008*s.n[k]);const hit=ray(q,s.n,1.5),clearance=hit?.t??1.5;if(kind==='gap'?(clearance>.035&&clearance<.30):clearance>.55)group.push(geom({axis:s.axis,vary:s.vary,kind,p,n:s.n,clearance}));}
   const gap=group.filter(p=>p.kind==='gap').sort((a,b)=>a.escape-b.escape||a.clearance-b.clearance)[0],open=group.filter(p=>p.kind==='open').sort((a,b)=>b.escape-a.escape)[0];if(gap&&open)rows.push(gap,open);}
  if(rows.length!==4)throw Error('missing physically matched gap/open receiver');return rows;
 }
 function tri(a,d,p){const g=p.map((x,k)=>Math.max(0,Math.min(1,(x-[-2.5,0,-3.04][k])/[5,2.65,5.9][k]))*(d[k]-1)),b=g.map(Math.floor),f=g.map((x,k)=>x-b[k]),v=[0,0,0,0],nodes=[];
 for(let z=0;z<2;z++)for(let y=0;y<2;y++)for(let x=0;x<2;x++){const q=[Math.min(d[0]-1,b[0]+x),Math.min(d[1]-1,b[1]+y),Math.min(d[2]-1,b[2]+z)],i=4*(q[0]+d[0]*(q[1]+d[1]*q[2])),w=(x?f[0]:1-f[0])*(y?f[1]:1-f[1])*(z?f[2]:1-f[2]),n=Array.from(a.slice(i,i+4),T.DataUtils.fromHalfFloat);n.forEach((v0,k)=>v[k]+=v0*w);nodes.push({q,w,n});}return {v,nodes};}
 function field(p){const [x,y,z]=p.p,cl=(v,a,b)=>Math.max(0,Math.min(1,(v-a)/(b-a))),i=p.axis===0?cl(y,.008,2.642)*27:cl(x,-2.44,2.44)*50,j=p.axis===0?61+cl(z,-2.79,2.79)*60:183+cl(y,.008,2.642)*27;
  const sample=panel=>{const ix=Math.floor(i),iy=Math.floor(j),fx=i-ix,fy=j-iy;let v=0;for(let dx=0;dx<2;dx++)for(let dy=0;dy<2;dy++)v+=contactData108[4*(ix+dx+51*panel+204*(iy+dy))+3]/255*(dx?fx:1-fx)*(dy?fy:1-fy);return v;};
  const clearance=.65*sample(2),dp=p.p.map((x,k)=>x+p.n[k]*Math.min(.16,Math.max(.008,clearance*.45))),lp=p.p.map((x,k)=>x+p.n[k]*Math.min(.075,Math.max(.008,clearance*.45)));
  return {ao:sample(0),escape:sample(1),clearance,return:sample(3),day:tri(atlas313,[nx313,ny313,nz313],dp),direction:tri(dirData346,[nx313,ny313,nz313],dp),lamp:tri(lampData374,[lx611,ly611,lz611],lp),tv:tri(tvData376,[lx611,ly611,lz611],lp)};
 }
 function capture(points,all){
  if(!r.extensions.has('EXT_color_buffer_float'))throw Error('required float receiver unavailable');const target=new T.WebGLRenderTarget(24,24,{type:T.FloatType,minFilter:T.NearestFilter,magFilter:T.NearestFilter,depthBuffer:true});target.texture.colorSpace=T.LinearSRGBColorSpace;
  const old={target:r.getRenderTarget(),view:lightView840.value,shadow:r.shadowMap.autoUpdate,needs:r.shadowMap.needsUpdate,bg:scene.background};
  const hidden=[],lights=[];scene.traverse(o=>{if(o.isLight&&o.shadow)lights.push([o,o.shadow.autoUpdate,o.shadow.needsUpdate]);if(o.isReflector||o===volume365||o===dust365){hidden.push([o,o.visible]);o.visible=false;}});
  const rows=[];try{scene.background=new T.Color(0);
   let first=true;for(const p of points){const cam=new T.OrthographicCamera(-.018,.018,.018,-.018,.002,.35),q=new T.Vector3(...p.p),n=new T.Vector3(...p.n);cam.position.copy(q).addScaledVector(n,Math.min(.15,p.clearance*.42));cam.lookAt(q);cam.updateMatrixWorld(true);
    const trace=new T.Raycaster(cam.position,new T.Vector3(...p.n).negate(),.002,.35),hits=trace.intersectObjects(scene.children,true).filter(h=>{let o=h.object;while(o){if(!o.visible)return false;o=o.parent;}return h.object.isMesh;});const mr=hits[0],mat=mr&&(Array.isArray(mr.object.material)?mr.object.material[mr.face.materialIndex]:mr.object.material);
    const row={...p,field:field(p),receiver:{name:mr?.object.name||'',distance:mr?.distance??null,diagnostic:!!mat&&lightAuditMaterials840.has(mat),gi:!!mat&&interior281.has(mat),shaderKey:mat?.customProgramCacheKey()}};
    for(const mode of all?[5,1,2,3,0]:[1,2,0]){lightView840.value=mode;r.setRenderTarget(target);r.shadowMap.autoUpdate=first;r.shadowMap.needsUpdate=first;for(const [l] of lights){l.shadow.autoUpdate=first;if(l.castShadow)l.shadow.needsUpdate=first;}r.clear();r.render(scene,cam);const a=new Float32Array(24*24*4);r.readRenderTargetPixels(target,0,0,24,24,a);let sum=0,min=Infinity,max=-Infinity;for(let y=6;y<18;y++)for(let x=6;x<18;x++){const i=4*(x+y*24),v=.2126*a[i]+.7152*a[i+1]+.0722*a[i+2];if(!Number.isFinite(v))throw Error('nonfinite actual receiver');sum+=v;min=Math.min(min,v);max=Math.max(max,v);}row[['normal','direct','indirect','specular','emissive','albedo'][mode]]={mean:sum/144,min,max};first=false;}
    rows.push(row);}
   return rows;
  }finally{for(const [o,v] of hidden)o.visible=v;lightView840.value=old.view;scene.background=old.bg;r.setRenderTarget(old.target);r.shadowMap.autoUpdate=old.shadow;r.shadowMap.needsUpdate=true;for(const [l,a,p] of lights){l.shadow.autoUpdate=a;l.shadow.needsUpdate=l.castShadow||p;}target.dispose();}
 }
 window.qaGap={state,tune,switchMode,rapid,select,capture};
}
let s=raw.toString('utf8');function inject(a,b){if(s.split(a).length!==2)throw Error('missing unique QA anchor '+a);s=s.replace(a,b);}
inject('const bvh320=await workerBVH850(validTris850);','const bvh320=await workerBVH850(validTris850);window.qaGapRay=ray320;');
inject('start277().catch(e=>','('+install.toString()+')();\nstart277().catch(e=>');
inject('reflections350(t);render368();','reflections350(t);if(!window.qaGapManualRender)render368();');
inject('weatherClock363+=Math.min(dt,.1)*wind363;','if(!window.qaGapManualRender)weatherClock363+=Math.min(dt,.1)*wind363;');
await fs.writeFile(path.join(root,'lamp-gap-qa.html'),s);
const server=http.createServer(async(req,res)=>{try{const p=path.resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));if(!p.startsWith(root+path.sep)||!['.html','.js'].includes(path.extname(p)))throw Error('path');res.writeHead(200,{'Content-Type':p.endsWith('.html')?'text/html; charset=utf-8':'text/javascript; charset=utf-8','Cache-Control':'no-store'});res.end(await fs.readFile(p));}catch{res.writeHead(404);res.end('not found');}});await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--use-angle=swiftshader']});
try{
 const ctx=await browser.newContext({viewport:{width:720,height:405},deviceScaleFactor:1}),page=await ctx.newPage();
 page.on('pageerror',e=>report.errors.push(String(e.message).slice(0,500)));page.on('console',m=>{if(m.type()==='error')report.errors.push(m.text().replace(/data:[^\s]+/g,'[data omitted]').slice(0,500));});
 await page.addInitScript(seed=>{window.roomGITestSeed104=seed;localStorage.setItem('room.graphics610',JSON.stringify({scale:50,sun:512,lamp:256,tvShadow:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probeSize:32,probeRefresh:1,probePairDelay:250,fpsLimit:30,adaptive:false}));},seed);
 await page.route('**/*',r=>r.request().url().startsWith(base)||r.request().url().startsWith('data:')||r.request().url().startsWith('blob:')?r.continue():r.abort());
 await page.goto(base+'/lamp-gap-qa.html',{waitUntil:'domcontentloaded',timeout:120000});
 await page.waitForFunction(()=>window.qaGap&&window.roomGISeed104?.hit&&window.roomGI870?.daylightValid&&window.roomGI870?.artificialValid&&window.roomContact108?.().valid&&window.roomContact108?.().strength>0,null,{timeout:240000,polling:1000});
 await page.evaluate(()=>qaGap.tune());
 await page.waitForFunction(()=>window.qaGapRay&&qaGap.state().ready.every(v=>v>=.999),null,{timeout:240000,polling:1000});
 report.initial=await page.evaluate(()=>qaGap.state());report.points=await page.evaluate(()=>qaGap.select());await save();console.log('READY',JSON.stringify({seed:report.initial.seed,cache:report.initial.cache,contact:report.initial.contact,points:report.points}));
 async function state(name,h,l,t,all=true){const begin=Date.now();const action=await page.evaluate(([h,l,t])=>qaGap.switchMode(h,l,t),[h,l,t]);
  await page.waitForFunction(([h,l,t])=>{const a=qaGap.state();return a.weights.on===l&&a.weights.lamp===(l?1:0)&&a.weights.tvOn===t&&(t?a.weights.tv>.001:a.weights.tv===0)&&a.weights.hour===h&&a.ready.every(v=>v>=.999)&&a.cache.dayValid&&a.cache.artificialValid&&a.contact.valid&&(h===12?a.weights.day>.05:a.weights.day<.01)&&(!a.probe.enabled||a.probe.active===1&&a.probe.key&&!a.probe.pending);},[h,l,t],{timeout:180000,polling:1000});
  const settled=await page.evaluate(()=>qaGap.state()),rows=await page.evaluate(([points,all])=>qaGap.capture(points,all),[report.points,all]);report.states[name]={action,settled,rows,elapsed:Date.now()-begin};await save();
  console.log('STATE',name,JSON.stringify({weights:settled.weights,cache:settled.cache,probe:settled.probe,rows:rows.map(r=>({axis:r.axis,kind:r.kind,field:{ao:r.field.ao,escape:r.field.escape,clearance:r.field.clearance,return:r.field.return,day:r.field.day.v,lamp:r.field.lamp.v},normal:r.normal.mean,direct:r.direct.mean,indirect:r.indirect.mean,albedo:r.albedo?.mean,specular:r.specular?.mean,receiver:r.receiver}))}));}
 await state('dayOff',12,false,false);
 await state('dayLamp',12,true,false);
 await state('dayOffAgain',12,false,false);
 await state('nightOff',0,false,false);
 await state('nightLamp',0,true,false);
 await state('nightOffAgain',0,false,false);
 await state('nightTV',0,false,true,false);
 report.rapid=await page.evaluate(()=>qaGap.rapid());await state('nightTVLampRapid',0,true,true,false);
 report.rapidOff=await page.evaluate(()=>qaGap.rapid());await state('nightTVRestored',0,false,true,false);
 const R=report.states,lum=(r,k)=>r[k].mean,delta=(a,b,k)=>R[a].rows.map((r,i)=>lum(r,k)-lum(R[b].rows[i],k));
 report.comparisons={dayLampIndirect:delta('dayLamp','dayOff','indirect'),dayOffRestored:delta('dayOffAgain','dayOff','indirect'),nightLampIndirect:delta('nightLamp','nightOff','indirect'),nightOffRestored:delta('nightOffAgain','nightOff','indirect'),tvPreserved:delta('nightTVRestored','nightTV','indirect'),nightLampDirect:delta('nightLamp','nightOff','direct'),dayLampDirect:delta('dayLamp','dayOff','direct')};
 const valid=Object.values(R).every(x=>x.settled.cache.dayValid&&x.settled.cache.artificialValid&&x.settled.contact.valid&&x.settled.contact.strength>0&&x.settled.ready.every(v=>v>=.999)&&x.settled.cache.runs===report.initial.cache.runs&&x.settled.gpu.shaderErrors===0&&!x.settled.gpu.contextLost&&x.rows.every(r=>r.receiver.diagnostic&&r.receiver.gi));
 const exact=Object.values(R).every(x=>x.settled.weights.lamp===(x.settled.weights.on?1:0)&&x.settled.weights.light===(x.settled.weights.on?10:0));
 const noBadCapture=Object.values(R).every(x=>x.settled.probe.latest.every(y=>y.level===(y.on?1:0)));
 report.checks={valid,exact,noBadCapture,dayOpenLamp:report.comparisons.dayLampIndirect.some((v,i)=>report.points[i].kind==='open'&&v>.001),nightOpenLamp:report.comparisons.nightLampIndirect.some((v,i)=>report.points[i].kind==='open'&&v>.001),nightOffRestored:report.comparisons.nightOffRestored.every(v=>Math.abs(v)<.005),dayRestored:report.comparisons.dayOffRestored.every(v=>Math.abs(v)<.007),tvPreserved:report.comparisons.tvPreserved.every(v=>Math.abs(v)<.005)};
 report.ok=Object.values(report.checks).every(Boolean)&&!report.errors.length;await save();console.log('FINAL',JSON.stringify({ok:report.ok,checks:report.checks,comparisons:report.comparisons,errors:report.errors}));if(!report.ok)process.exitCode=1;await ctx.close();
}catch(e){report.failure=String(e.stack||e);console.error(report.failure);process.exitCode=1;await save();}finally{await browser.close();await new Promise(r=>server.close(r));}
