#!/usr/bin/env bash
set -euo pipefail
ROOT="$(pwd)"
QA="$ROOT/.room91qa"
mkdir -p "$QA/baseline"
python3 engine91/ci/rehydrate.py app/src/main/assets/room.html engine91/source/room-9.0.template.html "$QA/baseline/room.html"
previous="$QA/baseline/room.html"
latest=baseline
for patch in engine91/stage*/patch_stage*.py; do
  stage="$(basename "$(dirname "$patch")")"
  mkdir -p "$QA/$stage"
  python3 "$patch" "$previous" "$QA/$stage/room.html"
  previous="$QA/$stage/room.html"
  latest="$stage"
done
test "$latest" != baseline
mkdir -p "$QA/candidate"
cp "$previous" "$QA/candidate/room.html"
printf '%s\n' "$latest" > "$QA/candidate-stage.txt"
for d in baseline candidate; do
  mkdir -p "$QA/$d/three/build" "$QA/$d/three/examples/jsm/geometries" "$QA/$d/three/examples/jsm/objects"
  cp "$QA/node_modules/three/build/three.module.js" "$QA/$d/three/build/"
  cp "$QA/node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js" "$QA/$d/three/examples/jsm/geometries/"
  cp "$QA/node_modules/three/examples/jsm/objects/Reflector.js" "$QA/$d/three/examples/jsm/objects/"
  (cd "$QA/$d" && sha256sum -c <<'HASHES'
76dea8151bc9352aef3528b4262e249b2604f62543828328db978d060d61a495  three/build/three.module.js
d20aeaf7077c459a8d952d215738d7b44fba028440bb862d84b622a34f0c80bb  three/examples/jsm/geometries/RoundedBoxGeometry.js
012ecf98f5fc9bd262871e33d79392a25c04c2573ed68852eb3b8d2d39f9808b  three/examples/jsm/objects/Reflector.js
HASHES
  )
done
python3 - <<'PY'
from pathlib import Path
import re
for p in Path('.room91qa').glob('*/room.html'):
 s=p.read_text()
 m=re.search(r'<script type="module">(.*?)</script>',s,re.S)
 assert m,p
 p.with_suffix('.mjs').write_text(m.group(1))
PY
for f in "$QA"/*/room.mjs; do node --check "$f"; done
