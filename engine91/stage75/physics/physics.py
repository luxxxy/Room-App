#!/usr/bin/env python3
"""Stage74 independent physics/extra-prop candidate. No scene appearance or layout edits."""
import hashlib,sys,re,subprocess
from pathlib import Path
BASE='3088ea3a5024995482a443291a63a9bfc11d703f47833a684f316bc8453d2e1a'
def once(s,old,new):
    if s.count(old)!=1: raise RuntimeError(f"anchor count {s.count(old)}: {old[:120]}")
    return s.replace(old,new,1)
FRAGMENT=r"""
// 145: controlled gravity release of authored movable props. Vertical release
// only; no fabricated tipping/cloth solver. A legitimate real support and
// collision-free swept route are required before the hand lets go.
const drop145={body:null,last:null,serial:0};
function floorObject145(o){return o===floor129||o===carpet145;}
function surfaceOwns145(s,o){return s.key==='floor'?floorObject145(o):belongs134(o,s.g);}
function floorHeight145(h){return h.object===carpet145?.0185:0;}
function propPlayerClear145(box){
 const y0=player132.feetY,y1=y0+player132.height;
 if(box.max.y<=y0+.005||box.min.y>=y1-.005)return true;
 const x=camera.position.x,z=camera.position.z,dx=Math.max(box.min.x-x,0,x-box.max.x),dz=Math.max(box.min.z-z,0,z-box.max.z);
 return dx*dx+dz*dz>PLAYER132.radius*PLAYER132.radius;
}
function dropPlan145(p){
 const pos=p.g.position,box=propBox134(p),e=.003,center=box.getCenter(new T.Vector3()),pts=[[center.x,center.z],[Math.min(box.max.x,box.min.x+e),Math.min(box.max.z,box.min.z+e)],[Math.max(box.min.x,box.max.x-e),Math.min(box.max.z,box.min.z+e)],[Math.min(box.max.x,box.min.x+e),Math.max(box.min.z,box.max.z-e)],[Math.max(box.min.x,box.max.x-e),Math.max(box.min.z,box.max.z-e)]];
 let s=null,lo=Infinity,hi=-Infinity;
 for(const [x,z] of pts){propRay134.set(new T.Vector3(x,box.min.y+.007,z),new T.Vector3(0,-1,0));propRay134.near=.001;propRay134.far=2.75;const h=nearestPhysical134(propRay134,p.g,false),surface=h&&surfaceAncestor134(h.object);if(!surface||!h.face)return null;const n=h.face.normal.clone().applyNormalMatrix(propNormal134.getNormalMatrix(h.object.matrixWorld));if(n.y<.72)return null;
  const expected=surface.key==='floor'?floorHeight145(h):surface.y;if(Math.abs(h.point.y-expected)>.025)return null;if(s&&s.key!==surface.key)return null;s=surface;lo=Math.min(lo,h.point.y);hi=Math.max(hi,h.point.y);}
 if(!s||hi-lo>.012)return null;const to=pos.clone();to.y+=hi-box.min.y+.003;if(to.y>pos.y+.002)return null;
 const target=propBox134(p,to);if(!propClear134(p,target)||!surfaceSupport134(p,target,s,hi)||!propPlayerClear145(target))return null;
 if(!segmentProp134(p,pos,to,p.g.quaternion,p.g.scale))return null;
 return {p,pos:to,s,y:hi};
}
function dropProp145(){
 const p=interaction134.held;if(!p||interaction134.placement||interaction134.lift||drop145.body||held259)return;
 refreshPhysical134();const plan=dropPlan145(p);if(!plan){propFeedback134('Под предметом нет свободной устойчивой опоры');return;}
 const from=p.g.position.clone();drop145.body={p,plan,v:0,acc:0,from,age:0,maxSpeed:0,steps:0};drop145.serial++;
 interaction134.held=null;interaction134.lift=null;interaction134.placement=null;interaction134.propUI.hidden=true;interaction134.remoteUI.hidden=true;elapsed341=1;
}
function recoverDrop145(a,why){
 drop145.last={key:a.p.key,settled:false,why,steps:a.steps,age:a.age,maxSpeed:a.maxSpeed,distance:a.from.y-a.p.g.position.y};drop145.body=null;
 interaction134.held=a.p;interaction134.lift=null;interaction134.placement=null;interaction134.propUI.hidden=false;interaction134.remoteUI.hidden=a.p.key!=='remote';propFeedback134(why);elapsed341=1;
}
function settleDrop145(a){
 const p=a.p;refreshPhysical134();const plan=dropPlan145(p);
 if(!plan||Math.abs(plan.pos.y-p.g.position.y)>.006||!stepProp134(p,plan.pos)||!propPlayerClear145(propBox134(p))){recoverDrop145(a,'Опора сместилась. Предмет снова в руке.');return;}
 drop145.last={key:p.key,settled:true,support:plan.s.key,steps:a.steps,age:a.age,maxSpeed:a.maxSpeed,distance:a.from.y-p.g.position.y};drop145.body=null;
 endPlacement134({p,parent:plan.s.g,key:plan.s.key,home:false});r.shadowMap.needsUpdate=true;
}
function animateDrop145(dt){
 const a=drop145.body;if(!a)return;refreshPhysical134();a.acc=Math.min(.15,a.acc+Math.max(0,dt));
 const h=1/120;
 while(a.acc+1e-8>=h&&drop145.body===a){
  a.acc-=h;a.age+=h;a.v=Math.min(5,a.v+9.81*h);a.maxSpeed=Math.max(a.maxSpeed,a.v);
  const p=a.p,dy=Math.min(a.v*h,Math.max(0,p.g.position.y-a.plan.pos.y)),n=Math.max(1,Math.ceil(dy/.012));
  let blocked=false;
  for(let k=0;k<n;k++){const next=p.g.position.clone();next.y-=dy/n;const candidate=propBox134(p,next);a.steps++;
    if(!propPlayerClear145(candidate)||!stepProp134(p,next)){blocked=true;break;}}
  if(blocked){const updated=dropPlan145(p);if(updated&&Math.abs(updated.pos.y-p.g.position.y)<=.006){a.plan=updated;settleDrop145(a);}else recoverDrop145(a,'Падение остановлено препятствием. Предмет снова в руке.');break;}
  if(p.g.position.y-a.plan.pos.y<.001){settleDrop145(a);break;}
 }
}
window.roomDropPhysics145=()=>({serial:drop145.serial,falling:drop145.body?.p.key??null,velocity:drop145.body?.v??0,age:drop145.body?.age??0,last:drop145.last});
"""
def patch(s):
    s=once(s,"box(0,.006,0,4.65,.025,5.2,mat(0xffffff,.95,0,'rug2',3,3));","const carpet145=box(0,.006,0,4.65,.025,5.2,mat(0xffffff,.95,0,'rug2',3,3));carpet145.name='Room carpet physical support';")
    s=once(s,"o.name='Dresser small black wrapped item';","o.name='Dresser small black wrapped item';o.userData.pickup134='packet-'+i;")
    s=once(s,"tape112.rotation.y=.12+i*.07;tape112.castShadow=false;","tape112.rotation.y=.12+i*.07;tape112.castShadow=false;tape112.userData.pickup134='packet-'+i;")
    s=once(s,"function wardObject125(parent,name,x,y,z){const g=new T.Group();g.name='Wardrobe '+name;g.position.set(x,y,z);parent.add(g);return g;}","function wardObject125(parent,name,x,y,z){const g=new T.Group();g.name='Wardrobe '+name;g.position.set(x,y,z);parent.add(g);const pickups={'amber ribbed detergent bottle':'ward-amber','light green cap bottle':'ward-green','tall upright paper roll':'ward-roll'};if(pickups[name])g.userData.pickupGroup145=pickups[name];return g;}")
    s=once(s,"root.traverse(o=>{if(!o.isMesh||o.material.transparent||Array.isArray(o.material))return;let a=groups.get(o.material);","root.traverse(o=>{if(!o.isMesh||o.material.transparent||Array.isArray(o.material))return;for(let p=o;p&&p!==root;p=p.parent)if(p.userData.pickupGroup145)return;let a=groups.get(o.material);")
    s=once(s,"'blue':'синий предмет'};","'blue':'синий предмет','packet-0':'чёрный свёрток 1','packet-1':'чёрный свёрток 2','packet-2':'чёрный свёрток 3','ward-amber':'бутылка с янтарной жидкостью','ward-green':'флакон с зелёной крышкой','ward-roll':'бумажный рулон'};")
    s=once(s,"const surfaces134={table:{g:table,label:'столик',y:.5875},dresser:{g:dresser,label:'комод',y:.875},desk:{g:desk,label:'письменный стол',y:.787}};","const surfaces134={table:{g:table,label:'столик',y:.5875},dresser:{g:dresser,label:'комод',y:.875},desk:{g:desk,label:'письменный стол',y:.787},floor:{g:scene,label:'пол',y:0}};")
    s=once(s," window.roomPropRoots134=interaction134.props.map(p=>p.g);",""" // Keep complete authored wardrobe groups: bottle body, lid and label
 // move together, while their shelf neighbours remain in existing batches.
 scene.traverse(g=>{const key=g.userData.pickupGroup145;if(!key||!g.parent||!propLabels134[key])return;let parts=0;g.traverse(o=>{if(o.isMesh)parts++;});if(!parts)return;
  const p={key,label:propLabels134[key],g,b:boundLocal134(g),home:{parent:g.parent,position:g.position.clone(),quaternion:g.quaternion.clone(),scale:g.scale.clone()},parts};interaction134.props.push(p);registerAction134('prop-'+key,[g],()=>({label:'Взять: '+p.label,run:()=>takeProp134(p)}));});
 if(interaction134.props.length!==15)throw Error('Missing selected authored pickup objects: '+interaction134.props.length);
 window.roomPropRoots134=interaction134.props.map(p=>p.g);""")
    s=once(s,"if(interaction134.held||held259)return;refreshPhysical134();","if(interaction134.held||held259||drop145.body)return;refreshPhysical134();")
    s=once(s,"function surfaceAncestor134(o){for(const [key,s] of Object.entries(surfaces134))if(belongs134(o,s.g))return {key,...s};return null;}","function surfaceAncestor134(o){for(const [key,s] of Object.entries(surfaces134)){const v={key,...s};if(surfaceOwns145(v,o))return v;}return null;}")
    s=once(s,"if(!h||!belongs134(h.object,s.g)||Math.abs(h.point.y-y)>.013)return false;","if(!h||!surfaceOwns145(s,h.object)||Math.abs(h.point.y-y)>.013)return false;")
    s=once(s,"Math.abs(h.point.y-s.y)>.025","Math.abs(h.point.y-(s.key==='floor'?floorHeight145(h):s.y))>.025")
    s=once(s,"if(Math.abs(b.min.y-s.y)>.028||!propClear134(p,b)||!surfaceSupport134(p,b,s,b.min.y-.003))continue;","if(Math.abs(b.min.y-s.y)>.028||!propClear134(p,b)||!surfaceSupport134(p,b,{key:v.parent,...s},b.min.y-.003))continue;")
    s=once(s,"make('Повернуть',rotateProp134);make('Вернуть',returnProp134);const remote=make('Пульт',remoteProp134);","make('Повернуть',rotateProp134);make('Вернуть',returnProp134);make('Отпустить',dropProp145);const remote=make('Пульт',remoteProp134);")
    s=once(s,"function select341(){\n const seated=standAction136();","function select341(){\n if(drop145.body)return null;\n const seated=standAction136();")
    s=once(s,"animateFurniture34(dt);animate259(dt);animateProps134(dt);updateAction341(dt);","animateFurniture34(dt);animate259(dt);animateDrop145(dt);animateProps134(dt);updateAction341(dt);")
    s=once(s,"function propAction134(){",FRAGMENT+"\nfunction propAction134(){")
    return s
if __name__=="__main__":
    src=Path(sys.argv[1]).read_bytes()
    if hashlib.sha256(src).hexdigest()!=BASE and "--rebase" not in sys.argv[3:]:raise RuntimeError("unexpected source hash")
    result=patch(src.decode('utf-8')).encode('utf-8')
    js=re.search(br'<script type="module">(.*?)</script>',result,re.S).group(1)
    subprocess.run(['node','--input-type=module','--check'],input=js,check=True)
    print("SOURCE_SHA",hashlib.sha256(result).hexdigest(),"SIZE",len(result))
    if len(sys.argv)>2 and sys.argv[2]!="--check-only":Path(sys.argv[2]).write_bytes(result)
