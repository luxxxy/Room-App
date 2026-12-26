// Stage77 GI transaction guard. Only race optional I/O; never abandon a running bake.
let tx92=null,context92=0;
const io92={timeouts:0,last:null};
function begin92(backup){
 tx92={backup,epoch:context92,contact:null,visibility:null};
}
function rememberContact92(){
 if(!tx92||tx92.contact)return;
 tx92.contact={data:contactData108.slice(),key:contactKey108,bounds:contactBounds114};
 window.roomGIBackupBytes38+=contactData108.byteLength;
}
function rememberVisibility92(){
 if(!tx92||tx92.visibility)return;
 tx92.visibility={data:dyn334.slice(),key:appliedVisibility884};
 window.roomGIBackupBytes38+=dyn334.byteLength;
}
function undo92(b){
 if(tx92?.backup!==b)return;
 const {contact,visibility,epoch}=tx92;
 if(visibility){
  dyn334.set(visibility.data);dynamic334.needsUpdate=true;appliedVisibility884=visibility.key;
 }
 if(contact){
  contactData108.set(contact.data);contactTex108.needsUpdate=true;
  contactKey108=contact.key;contactBounds114=contact.bounds;
  contactDirtyKey114=null;contactRegion114=null;updateContact108();
 }
 if(epoch!==context92){fullState357=baked348=appliedVisibility884=null;}
}
function current92(){
 const g=state348();
 return daylightState832(g)===fullState357&&giState611(g)===baked348;
}
function display92(p){
 if(!p)return p;
 const valid=current92();
 if(!busy348&&valid&&(p.stage==='stale'||p.stage==='error'||p.stage==='ready')){
  if(blendTarget360||lampBlend375||tvBlend813)return {stage:'applying92'};
  return p.stage==='ready'?p:{stage:'reused92'};
 }
 if(p.stage==='ready')return {stage:busy348?'finishing92':'dirty92'};
 return p;
}
window.roomGIDisplay92=display92;
window.roomGIStatus92=()=>({busy:busy348,valid:current92(),stage:display92(window.roomLightingProgress800)?.stage,
 runs:window.roomBakeRuns870||0,io:{...io92},level:lampLevel278,direct:light.intensity,
 lampWeight:spatial281.lampGI.value,tvWeight:spatial281.tvGI.value,ready:lampReady374.value});
function optional92(p,label,limit=12000){
 const owner=tx92,start=window.roomGIElapsed113().foregroundMs;
 let id;
 const timeout=new Promise(resolve=>{
  id=setInterval(()=>{
   if(owner!==tx92){resolve(null);return;}
   if(document.hidden)return;
   if(window.roomGIElapsed113().foregroundMs-start>=limit){
    io92.timeouts++;io92.last=label;resolve(null);
   }
  },250);
 });
 return Promise.race([p,timeout]).finally(()=>clearInterval(id));
}
function validPart92(data,job,stride){
 const n=(job.zEnd-job.zStart)*stride;
 return data.zStart===job.zStart&&data.zEnd===job.zEnd&&
  [data.rgb,data.mom].every(v=>v instanceof Float32Array&&v.length===n&&v.every(Number.isFinite));
}
// The HTML timer ID pool is shared by clearTimeout and clearInterval.
// Skip time while WebView is hidden; preserve original per-worker budgets.
function deadline92(f,ms){
 const owner=tx92,start=window.roomGIElapsed113().foregroundMs;
 const id=setInterval(()=>{
  if(owner!==tx92){clearInterval(id);return;}
  if(document.hidden||window.roomGIElapsed113().foregroundMs-start<ms)return;
  clearInterval(id);f();
 },1000);
 return id;
}
