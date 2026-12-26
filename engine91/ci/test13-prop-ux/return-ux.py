#!/usr/bin/env python3
"""Independent integrated TEST13 contextual physical return and explicit clear-home recovery."""
import hashlib,sys,re,subprocess
from pathlib import Path
BASE='259e866eccebf7bb3a13f80f77a565a3b6e97dccfc1c6e86710cb89f4c0ff5e7'
def once(s,old,new):
    if s.count(old)!=1: raise RuntimeError(f"anchor count {s.count(old)}: {old[:120]}")
    return s.replace(old,new,1)
def block(s,start,end,new):
    if s.count(start)!=1 or s.count(end)!=1: raise RuntimeError("block anchor count")
    a=s.index(start); b=s.index(end,a);return s[:a]+new+s[b:]
FRAGMENT=r"""
// 146: contextual recovery and bounded collision-checked routes for actual held props.
// Physical return is always attempted first. The explicitly confirmed reset is
// a separate game-state restoration, never represented as a physical path.
const propUX146={reset:null,preview:null,last:null};
function clearReset146(){propUX146.reset=null;}
function showPropUI146(p){interaction134.propUI.hidden=false;interaction134.remoteUI.hidden=p.key!=='remote';}
function homePose146(p){
 const h=p.home;if(!h?.parent||!belongs134(h.parent,scene)||!visible134(h.parent))return null;
 h.parent.updateWorldMatrix(true,false);const m=new T.Matrix4().multiplyMatrices(h.parent.matrixWorld,new T.Matrix4().compose(h.position,h.quaternion,h.scale));
 const pos=new T.Vector3(),q=new T.Quaternion(),sc=new T.Vector3();m.decompose(pos,q,sc);const box=propBox134(p,pos,q,sc);return{pos,q,sc,allow:{box,center:box.getCenter(new T.Vector3())},parentMatrix:h.parent.matrixWorld.clone()};
}
function homeClear146(p,h){return !!h&&propClear134(p,h.allow.box,null,null,h.allow)&&propPlayerClear145(h.allow.box);}
function orientationSafe146(p,pos,from,to,scale,allow=null){
 const angle=from.angleTo(to),n=Math.max(1,Math.ceil(angle/.10));let old=propBox134(p,pos,from,scale);
 for(let i=1;i<=n;i++){const q=from.clone().slerp(to,i/n),b=propBox134(p,pos,q,scale);if(!propClear134(p,b,old,null,allow)||!propPlayerClear145(b))return false;old=b;}return true;
}
function segmentReturn146(p,from,to,q,scale,home){
 const n=Math.max(1,Math.ceil(from.distanceTo(to)/.025)),v=new T.Vector3();let old=propBox134(p,from,q,scale);
 for(let i=1;i<=n;i++){v.lerpVectors(from,to,i/n);const b=propBox134(p,v,q,scale);if(!propClear134(p,b,old,null,home)||!propPlayerClear145(b))return false;old=b;}return true;
}
function validReturnPath146(p,from,path,q,scale,home){
 let a=from;for(const b of path){if(!segmentReturn146(p,a,b,q,scale,home))return false;a=b;}return true;
}
function directReturn146(p,from,to,q,scale,home){
 if(segmentReturn146(p,from,to,q,scale,home))return[to.clone()];
 const h=Math.max(from.y,to.y)+.08,a=new T.Vector3(from.x,h,from.z),b=new T.Vector3(to.x,h,to.z),path=[a,b,to.clone()];
 return validReturnPath146(p,from,path,q,scale,home)?path:null;
}
function planeRoute146(p,start,end,q,scale,deadline){
 const floorBox=propBox134(p,new T.Vector3(0,start.y,0),q,scale),eligible=interaction134.records.filter(a=>visible134(a.o)&&!belongs134(a.o,p.g)&&a.box.max.y>floorBox.min.y+.002&&a.box.min.y<floorBox.max.y-.002);
 function clear(v){const b=propBox134(p,v,q,scale);if(b.min.x< -3.48||b.max.x>2.46||b.min.z< -2.80||b.max.z>2.80||b.min.y<-.01||b.max.y>2.65||!propPlayerClear145(b))return false;
  for(const a of eligible){if(boxDepth134(b,a.box)<=.002)continue;if(a.parts145){if(a.parts145.some(part=>boxDepth134(b,part.box)>.002))return false;}else return false;}return true;}
 function edge(a,b){const n=Math.max(1,Math.ceil(a.distanceTo(b)/.025)),v=new T.Vector3();for(let i=0;i<=n;i++)if(!clear(v.lerpVectors(a,b,i/n)))return false;return true;}
 if(edge(start,end))return[end.clone()];
 const step=.24,x0=-2.28,z0=-2.64,nx=20,nz=23,N=nx*nz,memo=new Int8Array(N),pts=[];
 for(let z=0;z<nz;z++)for(let x=0;x<nx;x++)pts.push(new T.Vector3(x0+x*step,start.y,z0+z*step));
 function ok(i){if(memo[i]===0)memo[i]=clear(pts[i])?1:-1;return memo[i]===1;}
 function snap(v){const arr=pts.map((p,i)=>[i,p.distanceToSquared(v)]).filter(x=>x[1]<.29).sort((a,b)=>a[1]-b[1]);for(const[i]of arr.slice(0,12))if(ok(i)&&edge(v,pts[i]))return i;return -1;}
 const first=snap(start),last=snap(end);if(first<0||last<0)return null;
 const prev=new Int16Array(N),g=new Float32Array(N),visited=new Uint8Array(N);prev.fill(-1);g.fill(Infinity);g[first]=0;const open=[first];let expanded=0;
 while(open.length&&expanded<290&&performance.now()<deadline){
  let k=0,best=Infinity;for(let i=0;i<open.length;i++){const j=open[i],d=g[j]+pts[j].distanceTo(pts[last]);if(d<best){best=d;k=i;}}
  const curr=open.splice(k,1)[0];if(visited[curr])continue;visited[curr]=1;expanded++;if(curr===last){const path=[];for(let i=last;i>=0;i=prev[i])path.push(pts[i].clone());path.reverse();path.push(end.clone());const smooth=[];let a=start,j=0;while(j<path.length){let k=path.length-1;while(k>j&&!edge(a,path[k]))k--;smooth.push(path[k]);a=path[k];j=k+1;}return smooth;}
  const x=curr%nx,z=Math.floor(curr/nx);for(const [dx,dz] of [[1,0],[-1,0],[0,1],[0,-1]]){const xx=x+dx,zz=z+dz,j=zz*nx+xx;if(xx<0||xx>=nx||zz<0||zz>=nz||visited[j]||!ok(j))continue;const d=g[curr]+step;if(d>=g[j]||!edge(pts[curr],pts[j]))continue;g[j]=d;prev[j]=curr;open.push(j);}
 }return null;
}
function waypointReturn146(p,from,to,q,scale,home){
 const deadline=performance.now()+380;
 const direct=directReturn146(p,from,to,q,scale,home);if(direct)return direct;
 const approaches=[to.clone()],direction=new T.Vector3(0,0,1).transformDirection(p.home.parent.matrixWorld);direction.y=0;direction.normalize();
 for(const d of [.18,.34,.50])for(const dy of [0,.08])approaches.push(to.clone().addScaledVector(direction,d).add(new T.Vector3(0,dy,0)));
 for(let i=0;i<8;i++){const a=i*Math.PI/4;approaches.push(to.clone().add(new T.Vector3(Math.cos(a)*.26,.06,Math.sin(a)*.26)));}
 const ends=[];for(const p0 of approaches){if(performance.now()>deadline)break;if(segmentReturn146(p,p0,to,q,scale,home))ends.push(p0);if(ends.length>=5)break;}
 if(!ends.length)return null;
 const startOffsets=[from.clone()];for(let i=0;i<4;i++){const a=i*Math.PI/2;startOffsets.push(from.clone().add(new T.Vector3(Math.cos(a)*.16,0,Math.sin(a)*.16)));}
 const starts=startOffsets.filter(v=>segmentReturn146(p,from,v,q,scale,home));
 const heights=[Math.max(from.y,to.y)+.10,1.25,1.55,1.85,2.12].filter((h,i,a)=>h>.12&&h<2.5&&a.findIndex(v=>Math.abs(v-h)<.06)===i);
 for(const y of heights){if(performance.now()>deadline)break;
  const ss=[],ee=[];for(const a of starts){const plane=a.clone().setY(y);if(segmentReturn146(p,a,plane,q,scale,home))ss.push({a,plane});}
  for(const b of ends){const plane=b.clone().setY(y);if(segmentReturn146(p,plane,b,q,scale,home))ee.push({b,plane});}
  if(!ss.length||!ee.length)continue;
  // Try short deterministic unobstructed paths first.
  for(const a of ss)for(const b of ee){if(performance.now()>deadline)break;const path=[a.a,a.plane,b.plane,b.b,to.clone()];if(validReturnPath146(p,from,path,q,scale,home))return path;}
  if(performance.now()<deadline){const a=ss[0],b=ee[0],middle=planeRoute146(p,a.plane,b.plane,q,scale,deadline);if(middle){const path=[a.a,a.plane,...middle,b.b,to.clone()];if(validReturnPath146(p,from,path,q,scale,home))return path;}}
 }return null;
}
function offerReset146(p,h){
 propUX146.reset={key:p.key,matrix:h.parentMatrix.clone(),armed:false,until:0};
 propFeedback134('Физический путь перекрыт. Можно положить предмет или выбрать явный сброс положения.');
}
function resetAction146(p){const a=propUX146.reset;if(!a||a.key!==p.key)return null;const armed=a.armed&&performance.now()<a.until;return {key:'prop-reset-'+p.key+'-'+(armed?'confirm':'offer'),label:armed?'Подтвердить сброс':'Сбросить положение',run:()=>resetProp146(p,armed)};}
function resetProp146(p,confirmed){
 if(interaction134.held!==p||interaction134.placement)return;
 const a=propUX146.reset;if(!a||a.key!==p.key)return;refreshPhysical134();const h=homePose146(p);
 if(!homeClear146(p,h)){clearReset146();propFeedback134('Исходное место занято или перекрыто игроком. Сброс отменён.');return;}
 if(!h.parentMatrix.elements.every((v,i)=>Math.abs(v-a.matrix.elements[i])<1e-6)){clearReset146();propFeedback134('Исходная поверхность сместилась. Попробуйте вернуть заново.');return;}
 if(!confirmed||!a.armed||performance.now()>=a.until){a.armed=true;a.until=performance.now()+5500;propFeedback134('Сброс мгновенный, без физического переноса. Нажмите «Подтвердить сброс».');return;}
 // Explicit user-confirmed state recovery, not an animated path. The exact
 // authored target is checked against current live geometry/player once more.
 clearReset146();propUX146.last={mode:'reset',key:p.key};endPlacement134({p,parent:p.home.parent,key:null,q:h.q,home:true});r.shadowMap.needsUpdate=true;
}
function cancelPropReturn146(){const p=interaction134.held;if(!p)return;interaction134.placement=null;interaction134.lift=null;showPropUI146(p);propFeedback134('Перемещение остановлено. Предмет в руке.');}
function returnTurn146(p,a,key,dt){
 const q=a[key],angle=p.g.quaternion.angleTo(q);if(angle<.001){a[key]=null;return true;}
 const next=p.g.quaternion.clone().slerp(q,Math.min(1,Math.max(.001,Math.min(.10,dt*4))/angle));
 if(!propPlayerClear145(propBox134(p,p.g.position,next))||!stepProp134(p,p.g.position.clone(),next,a.allow)){cancelPropReturn146();propFeedback134('Поворот перекрыт препятствием');return false;}
 if(p.g.quaternion.angleTo(q)<.001)a[key]=null;return true;
}
function finishReturn146(a){
 const p=a.p,h=homePose146(p);refreshPhysical134();
 if(!homeClear146(p,h)||!h.parentMatrix.elements.every((v,i)=>Math.abs(v-a.homeMatrix146.elements[i])<1e-6)||p.g.position.distanceTo(h.pos)>.005||!stepProp134(p,h.pos,h.q,h.allow)){cancelPropReturn146();propFeedback134('Исходное место изменилось или занято');return false;}
 propUX146.last={mode:'physical',key:p.key,pathLength:a.pathLength146};clearReset146();endPlacement134(a);return true;
}
function previewProp146(p,dst){
 const line=propUX146.preview;if(!line)return;line.visible=!!dst;if(!dst)return;
 const b=propBox134(p,dst.pos),y=dst.point.y+.006,a=line.geometry.attributes.position;
 a.setXYZ(0,b.min.x,y,b.min.z);a.setXYZ(1,b.max.x,y,b.min.z);a.setXYZ(2,b.max.x,y,b.max.z);a.setXYZ(3,b.min.x,y,b.max.z);a.needsUpdate=true;
}
function hidePreview146(){if(propUX146.preview)propUX146.preview.visible=false;}
function altSignature146(a){return a?.alt?a.key+'|'+(a.alt.key||a.alt.label):'none';}
window.roomPropUX146=()=>({resetOffered:!!propUX146.reset,resetArmed:!!propUX146.reset?.armed,preview:!!propUX146.preview?.visible,last:propUX146.last});
"""
RETURN=r"""
function returnProp134(){
 const p=interaction134.held;if(!p||interaction134.placement)return;clearReset146();refreshPhysical134();
 const h=homePose146(p);if(!homeClear146(p,h)){propFeedback134('Исходное место занято или перекрыто. Освободите его.');return;}
 const from=p.g.position.clone(),currentQ=p.g.quaternion.clone(),sc=p.g.scale.clone();let motionQ=currentQ,turnBefore=null,turnAfter=null;
 if(currentQ.angleTo(h.q)>.015&&orientationSafe146(p,from,currentQ,h.q,sc,null)){motionQ=h.q;turnBefore=h.q.clone();}
 else if(currentQ.angleTo(h.q)>.015){if(!orientationSafe146(p,h.pos,currentQ,h.q,sc,h.allow)){offerReset146(p,h);return;}turnAfter=h.q.clone();}
 let route=directReturn146(p,from,h.pos,motionQ,sc,h.allow);
 if(!route&&!turnBefore){route=reverseWardRoute145(p,h.pos,h.q,h.allow);if(route&&!validReturnPath146(p,from,route,motionQ,sc,h.allow))route=null;}
 if(!route)route=waypointReturn146(p,from,h.pos,motionQ,sc,h.allow);
 if(!route){offerReset146(p,h);return;}
 const length=route.reduce((n,v,i)=>n+v.distanceTo(i?route[i-1]:from),0);
 interaction134.placement={p,route,parent:p.home.parent,key:null,q:h.q,home:true,allow:h.allow,auto146:true,homeMatrix146:h.parentMatrix,turnBefore146:turnBefore,turnAfter146:turnAfter,pathLength146:length};interaction134.lift=null;interaction134.propUI.hidden=true;hidePreview146();propFeedback134('Возвращаю по свободному пути');
}
"""
ACTION=r"""
function propAction134(){
 const p=interaction134.held;if(!p){hidePreview146();return null;}
 if(interaction134.placement){hidePreview146();return {key:'prop-cancel-'+p.key,label:'Остановить перемещение',run:cancelPropReturn146};}
 const dst=placementCandidate134(p);previewProp146(p,dst);
 const back={key:'prop-return-'+p.key,label:'Вернуть на место',run:returnProp134},reset=resetAction146(p);
 return dst?{key:'prop-place-'+p.key,label:'Положить: '+p.label+' · '+dst.s.label,run:placeProp134,alt:reset||back}:{...back,alt:reset||null};
}
"""
def patch(s):
    s=once(s,"function returnProp134(){",FRAGMENT+"\nfunction returnProp134(){")
    s=block(s,"function returnProp134(){","function rotateProp134(){",RETURN)
    s=block(s,"function propAction134(){","// TEST12 physical device controls",ACTION+"\n")
    s=once(s,"make('Повернуть',rotateProp134);make('Вернуть',returnProp134);make('Отпустить',dropProp145);","make('Повернуть',rotateProp134);make('Отпустить',dropProp145);")
    s=once(s,"interaction134.propUI=row;interaction134.remoteUI=remote;","interaction134.propUI=row;interaction134.remoteUI=remote;const pg=new T.BufferGeometry();pg.setAttribute('position',new T.Float32BufferAttribute(new Float32Array(12),3));const line=new T.LineLoop(pg,new T.LineBasicMaterial({color:0x50e5a1,transparent:true,opacity:.9,depthWrite:false}));line.name='Placement footprint preview';line.frustumCulled=false;line.visible=false;line.renderOrder=10;scene.add(line);propUX146.preview=line;")
    s=once(s,"if(interaction134.held||held259||drop145.body)return;refreshPhysical134();","if(interaction134.held||held259||drop145.body)return;clearReset146();refreshPhysical134();")
    s=once(s,"const route=routeProp134(p,dst.pos);\n if(!route){propFeedback134('На пути препятствие');return;}","const route=routeProp134(p,dst.pos);\n if(!route){propFeedback134('На пути препятствие');return;}clearReset146();hidePreview146();")
    s=once(s,"const from=p.g.position.clone();drop145.body=","clearReset146();hidePreview146();const from=p.g.position.clone();drop145.body=")
    s=once(s,"interaction134.held=null;interaction134.placement=null;interaction134.lift=null;interaction134.propUI.hidden=true;interaction134.remoteUI.hidden=true;saveProps134();","interaction134.held=null;interaction134.placement=null;interaction134.lift=null;interaction134.propUI.hidden=true;interaction134.remoteUI.hidden=true;clearReset146();hidePreview146();saveProps134();")
    s=once(s,"refreshPhysical134();const a=interaction134.placement;\n if(a&&!a.route.length){endPlacement134(a);return;}","refreshPhysical134();const a=interaction134.placement;\n if(a?.turnBefore146){returnTurn146(p,a,'turnBefore146',dt);return;}\n if(a&&!a.route.length){if(a.turnAfter146){returnTurn146(p,a,'turnAfter146',dt);return;}if(a.auto146)finishReturn146(a);else endPlacement134(a);return;}")
    s=once(s,"if(!stepProp134(p,next,p.g.quaternion,a?.allow||null)){\n   if(a){interaction134.placement=null;propFeedback134('Перемещение остановлено препятствием');break;}","if(a?.auto146&&!propPlayerClear145(propBox134(p,next))||!stepProp134(p,next,p.g.quaternion,a?.allow||null)){\n   if(a){if(a.auto146)cancelPropReturn146();else interaction134.placement=null;propFeedback134('Перемещение остановлено препятствием');break;}")
    s=once(s,"if(a){a.route.shift();if(!a.route.length){if(stepProp134(p,p.g.position.clone(),a.q,a.allow||null))endPlacement134(a);else{interaction134.placement=null;propFeedback134('Нет места для выбранного поворота');}}}","if(a){a.route.shift();if(!a.route.length){if(a.auto146){if(!a.turnAfter146)finishReturn146(a);}else if(stepProp134(p,p.g.position.clone(),a.q,a.allow||null))endPlacement134(a);else{interaction134.placement=null;propFeedback134('Нет места для выбранного поворота');}}}")
    s=once(s,"prompt341.textContent=current341?.label||(interaction134.held?(performance.now()<(interaction134.feedbackUntil||0)?interaction134.feedback:'Наведите на свободную поверхность'):'');","if(!interaction134.held)hidePreview146();action341.textContent=interaction134.held?(current341?.key.startsWith('prop-place-')?'Положить':current341?.key.startsWith('prop-return-')?'Вернуть':current341?.key.startsWith('prop-cancel-')?'Стоп':'Действие'):'Действие';prompt341.textContent=interaction134.held&&performance.now()<(interaction134.feedbackUntil||0)?interaction134.feedback:(current341?.label||'');")
    s=once(s,"devices135.altKey=select341()?.key??'none';","devices135.altKey=altSignature146(select341());")
    s=once(s,"function updateAlt135(a){const b=devices135.altUI;if(!b)return;b.hidden=!a?.alt||!!interaction134.held||!!held259;b.textContent=a?.alt?.label||'';}","function updateAlt135(a){const b=devices135.altUI;if(!b)return;const row=interaction134.propUI,holding=!!interaction134.held;if(holding&&row&&b.parentNode!==row)row.append(b);else if(!holding&&b.parentNode!==document.body)document.body.append(b);b.hidden=!a?.alt||!!held259;b.textContent=a?.alt?.label||'';}")
    s=once(s,"if(a?.alt&&(!expected||expected===a.key)){a.alt.run();","if(a?.alt&&(!expected||expected===altSignature146(a))){a.alt.run();")
    s=once(s,"#deviceAlt135[hidden],body.clean335 #deviceAlt135"," #propControls134 #deviceAlt135{position:static;transform:none;min-height:37px;font-size:12px;padding:4px 9px}#deviceAlt135[hidden],body.clean335 #deviceAlt135")
    return s
if __name__=="__main__":
    src=Path(sys.argv[1]).read_bytes()
    if hashlib.sha256(src).hexdigest()!=BASE and "--rebase" not in sys.argv[3:]:raise RuntimeError("unexpected source hash")
    result=patch(src.decode('utf-8')).encode('utf-8')
    js=re.search(br'<script type="module">(.*?)</script>',result,re.S).group(1)
    subprocess.run(['node','--input-type=module','--check'],input=js,check=True)
    print("SOURCE_SHA",hashlib.sha256(result).hexdigest(),"SIZE",len(result))
    if len(sys.argv)>2 and sys.argv[2]!="--check-only":Path(sys.argv[2]).write_bytes(result)
