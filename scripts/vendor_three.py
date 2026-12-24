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

# Room 5.22: share coplanar reflection projection, throttle expensive passes.
s = scene.read_text(encoding="utf-8")
s = s.replace("Room 5.21", "Room 5.22").replace("ROOM 5.21", "ROOM 5.22")
s = s.replace("textureWidth:1024,textureHeight:1024,clipBias:.001", "textureWidth:512,textureHeight:512,clipBias:.001")
anchor = "// 5.14: reduce transparent overdraw"
assert anchor in s
s = s.replace(anchor, """
// 5.22: cache reflection passes, sharing textures only for coplanar panels.
const mirrorGroups522=[];
scene.updateMatrixWorld(true);
for(const ref of displayMirrors516){
 const normal=new T.Vector3(0,0,1).transformDirection(ref.matrixWorld);
 const pos=new T.Vector3().setFromMatrixPosition(ref.matrixWorld);
 let group=mirrorGroups522.find(g=>g.normal.dot(normal)>.99999&&Math.abs(g.normal.dot(pos)-g.distance)<.0001);
 if(!group){group={normal,distance:normal.dot(pos),last:-Infinity,source:null};mirrorGroups522.push(group);}
 const original=ref.onBeforeRender;
 const inv=new T.Matrix4();
 ref.onBeforeRender=function(renderer,scene,camera,...rest){
 const now=performance.now();
 if(!group.source||now-group.last>100){
 original.call(this,renderer,scene,camera,...rest);
 group.source=this;group.last=now;
 }else if(group.source!==this){
 const source=group.source;
 this.material.uniforms.tDiffuse.value=source.material.uniforms.tDiffuse.value;
 this.material.uniforms.textureMatrix.value.copy(source.material.uniforms.textureMatrix.value).multiply(inv.copy(source.matrixWorld).invert()).multiply(this.matrixWorld);
 }
 };
}
scene.traverse(o=>{if(o.isMesh){for(const m of Array.isArray(o.material)?o.material:[o.material]){if(m?.userData.displayCrystal)m.forceSinglePass=true;}}});
""" + anchor)
scene.write_text(s,encoding="utf-8")
