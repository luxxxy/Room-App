#!/usr/bin/env python3
"""Narrow presentation-only follow-up on exact telemetry candidate.
Keeps scheduling and previous render368 stats; old display fields become full-frame.
"""
import argparse,hashlib,pathlib
p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('output');p.add_argument('--rebase',action='store_true');a=p.parse_args()
raw=pathlib.Path(a.source).read_bytes();sha=hashlib.sha256(raw).hexdigest();expected='3f0bf21c41b76fc2e3df6dc79541c60207813add5810ebb2b7917012f2d2e6d3'
if sha!=expected and not a.rebase:raise SystemExit('unexpected source '+sha)
s=raw.decode()
def one(old,new):
 global s
 assert s.count(old)==1,('anchor',old[:120],s.count(old))
 s=s.replace(old,new)
# roomPerformance31 is legacy stats/diagnostics output only. Existing GI worker
# scheduler reads roomRenderPasses894, which remains exactly unchanged.
one('if(!busy348)measure331(t);runtimeProfile135.end();if(gfx610.diagnostics',
'''if(!busy348)measure331(t);runtimeProfile135.end();
if(d31.last===t&&window.roomPerformance31){
 const q135=runtimeProfile135.snapshot(),p135=window.roomPerformance31;
 p135.legacyRender368Calls=p135.calls;p135.legacyRender368Triangles=p135.triangles;
 p135.calls=q135.frame.totalCalls;p135.triangles=q135.frame.totalTriangles;
 p135.preRenderCalls=q135.frame.preRenderCalls;p135.preRenderTriangles=q135.frame.preRenderTriangles;
 p135.runtimeTiming=q135.timing;p135.gpuTimerStatus=q135.gpu.status;
}
if(gfx610.diagnostics''')
# Existing detailed stats panel, updated at its existing interval. CPU wall
# time and GPU time are explicitly separate; no unsupported GPU estimate.
one('const p=window.roomPerformance31||{},c=giStats32,h=c.ram+c.db+c.legacy,n=h+c.miss;diagPanel32.textContent=',
'''const p=window.roomPerformance31||{},c=giStats32,h=c.ram+c.db+c.legacy,n=h+c.miss;
 const timing135=p.runtimeTiming;
 const format135=q=>q?.samples>0?[q.p50,q.p95,q.p99].map(v=>Number(v).toFixed(1)).join(" / ")+" мс ("+q.samples+")":"нет данных";
 const gpu135=timing135?.gpuElapsed?.samples>0?format135(timing135.gpuElapsed):p.gpuTimerStatus==="unsupported"?"таймер не поддерживается":p.gpuTimerStatus==="unavailable"?"таймер недоступен":"ожидание измерений";
 diagPanel32.textContent=''')
one('Draw Calls: ${p.calls??\'—\'} · Треугольники: ${p.triangles??\'—\'}\\nГеометрии:',
'''Draw Calls: ${p.calls??'—'} · Треугольники: ${p.triangles??'—'} · До основного рендера: ${p.preRenderCalls??'—'}\\nИнтервал кадров P50/P95/P99: ${format135(timing135?.interval)}\\nCPU — отправка кадра P50/P95/P99: ${format135(timing135?.cpuSubmit)}\\nGPU — асинхронный таймер P50/P95/P99: ${gpu135}\\nГеометрии:''')
pathlib.Path(a.output).write_text(s)
print('source',sha,'output',hashlib.sha256(s.encode()).hexdigest())
