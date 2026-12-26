#!/usr/bin/env python3
"""Honest blocked shelf return feedback; no collision or reset bypass."""
import hashlib,sys,re,subprocess
from pathlib import Path
BASE='5a491e2a7c627518c6daa7095f5924061b2783bbfc77c95a39b151382355ef54'
def patch(s):
    old="if(!route){propFeedback134('Исходное место закрыто или занято');return;}"
    new="if(!route){propFeedback134(p.key.startsWith('ward-')?'Безопасный путь на полку перекрыт. Положите предмет на свободную поверхность.':'Исходное место закрыто или занято');return;}"
    if s.count(old)!=1:raise RuntimeError('shelf feedback anchor count')
    return s.replace(old,new,1)
if __name__=="__main__":
    src=Path(sys.argv[1]).read_bytes()
    if hashlib.sha256(src).hexdigest()!=BASE and "--rebase" not in sys.argv[3:]:raise RuntimeError("unexpected source hash")
    result=patch(src.decode('utf-8')).encode('utf-8')
    js=re.search(br'<script type="module">(.*?)</script>',result,re.S).group(1)
    subprocess.run(['node','--input-type=module','--check'],input=js,check=True)
    print("SOURCE_SHA",hashlib.sha256(result).hexdigest(),"SIZE",len(result))
    if len(sys.argv)>2 and sys.argv[2]!="--check-only":Path(sys.argv[2]).write_bytes(result)
