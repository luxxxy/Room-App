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
