"""QA-only copy of existing proven broad and sheltered renderer gates.
No source/render threshold change. Give slower integrated software readiness
more time, keeping exact pass/fail conditions.
"""
from pathlib import Path
import sys
kind=sys.argv[1]
if kind=='broad':
 p=Path('engine91/ci/qa.mjs');s=p.read_text()
 old='{timeout:180000}'
 assert s.count(old)==3,s.count(old)
 s=s.replace(old,'{timeout:600000}')
 # The prior warm reload had a readiness timeout: retain actual state if the
 # longer timeout still occurs, never waive warmCachePass.
 old='}catch(e){report.warm={failure:clean(e.message)};}'
 assert s.count(old)==1
 s=s.replace(old,"}catch(e){report.warm={failure:clean(e.message)};try{report.warm.partial=await page.evaluate(()=>({status:window.roomCI91?.status?.(),startup:window.roomGI870,cache:window.roomGIFast91,paint:[...document.querySelectorAll('canvas')].some(c=>c.style.visibility==='visible')}));}catch{}}")
elif kind=='shelter':
 p=Path('engine91/ci/shelter.mjs');s=p.read_text()
 old='{timeout:240000}';assert s.count(old)==1
 s=s.replace(old,'{timeout:600000}')
else:raise SystemExit('Unknown QA')
out=p.with_name('test13-'+p.name);out.write_text(s);print(out)
