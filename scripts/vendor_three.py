from pathlib import Path
import re
import urllib.request
root = Path("app/src/main/assets")
base = "https://cdn.jsdelivr.net/npm/three@0.160.0/"
scene = root / "room.html"
queue = [scene]
seen = set()
while queue:
    p = queue.pop()
    if p in seen:
        continue
    seen.add(p)
    s = p.read_text(encoding="utf-8")
    def replace(m):
        url = m.group(0)
        rel = url[len(base):]
        dest = root / "three" / rel
        if not dest.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            with urllib.request.urlopen(url, timeout=60) as response:
                dest.write_bytes(response.read())
        queue.append(dest)
        import os
        return "./" + os.path.relpath(dest, p.parent)
    s = re.sub(re.escape(base) + r"[A-Za-z0-9_./-]+\.js", replace, s)
    p.write_text(s, encoding="utf-8")


# Room 5.24: one planar render per coplanar group, with correct projection.
s = scene.read_text(encoding="utf-8")
s = s.replace("Room 5.21","Room 5.24").replace("ROOM 5.21","ROOM 5.24")
s = s.replace("textureWidth:1024,textureHeight:1024,clipBias:.001","textureWidth:1024,textureHeight:1024,clipBias:.001")
anchor = "// 5.14: reduce transparent overdraw"
assert anchor in s
s = s.replace(anchor, """
scene.updateMatrixWorld(true);
const groups523=[];
for(const ref of displayMirrors516){
 const normal=new T.Vector3(0,0,1).transformDirection(ref.matrixWorld);
 const pos=new T.Vector3().setFromMatrixPosition(ref.matrixWorld);
 let g=groups523.find(q=>q.normal.dot(normal)>.99999&&Math.abs(q.distance-normal.dot(pos))<.002);
 if(!g){g={normal,distance:normal.dot(pos),source:null,frame:-1};groups523.push(g);}
 const original=ref.onBeforeRender;
 const ownTexture=ref.material.uniforms.tDiffuse.value;
 const inv=new T.Matrix4();
 ref.onBeforeRender=function(renderer,scene,camera,...rest){
 const frame=renderer.info.render.frame;
 if(!g.source||g.frame!==frame){
 this.material.uniforms.tDiffuse.value=ownTexture;
 const others=[mirror284,tvReflect292,...displayMirrors516];
 const states=others.map(o=>o.visible);
 others.forEach(o=>{if(o!==this)o.visible=false;});
 try{original.call(this,renderer,scene,camera,...rest);}
 finally{others.forEach((o,i)=>o.visible=states[i]);}
 g.source=this;g.frame=renderer.info.render.frame;
 }else if(g.source!==this){
 this.material.uniforms.tDiffuse.value=g.source.material.uniforms.tDiffuse.value;
 this.material.uniforms.textureMatrix.value.copy(g.source.material.uniforms.textureMatrix.value).multiply(inv.copy(g.source.matrixWorld).invert()).multiply(this.matrixWorld);
 }
 };
}
""" + anchor)
scene.write_text(s,encoding="utf-8")

# Remove detached duplicate desk edge; the extruded tabletop already has a bevel.
s=scene.read_text(encoding="utf-8")
s=s.replace("mesh(new T.TubeGeometry(edgeCurve,256,.0018,6,true),deskEdge,0,0,0,desk);","// duplicate edge removed")
s=s.replace("textureWidth:1024,textureHeight:1024,clipBias:.001","textureWidth:768,textureHeight:768,clipBias:.001")
s=s.replace("const frame=renderer.info.render.frame;","const frame=Math.floor(performance.now()/50);")
s=s.replace("g.frame=renderer.info.render.frame;","g.frame=frame;")
s=s.replace("if(!g.source||g.frame!==frame){","if(!g.source||g.frame!==frame){")
s=s.replace("}else if(g.source!==this){","}else if(g.source!==this){")
s=s.replace("initLOD389();","deskLam.roughness=.84;deskEdge.roughness=.8;initLOD389();")
scene.write_text(s,encoding="utf-8")
