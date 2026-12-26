#!/usr/bin/env python3
"""Stage47 graphics controls: full-feature default, explicit quality, no dead controls.
Preserves renderer/shaders and patches only startup preferences, menu, cache identity
and selective application of actual graphics controls.
"""
from pathlib import Path
import hashlib,sys,re
src,dst=map(Path,sys.argv[1:3])
raw=src.read_bytes()
expected='42d25703142470e5c28e3498e471dbdf9ef6c656ba8049baf8b42a2b25dd3e34'
if '--rebase' not in sys.argv[3:]:
    assert hashlib.sha256(raw).hexdigest()==expected
s=raw.decode()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:120],s.count(a),n)
    s=s.replace(a,b,n)
def between(a,b,replacement):
    global s
    assert s.count(a)==1,(a,s.count(a))
    i=s.index(a);j=s.index(b,i)
    s=s[:i]+replacement+s[j:]
# Startup-only configuration must be fixed for the lifetime of the scene.
rep("function startupQuality611(key,allowed,fallback){try{const n=JSON.parse(localStorage.getItem('room.graphics610')||'{}')[key];return allowed.includes(n)?n:fallback;}catch{return fallback;}}",'''const startupGraphics611=(()=>{try{const saved=JSON.parse(localStorage.getItem('room.graphics610')||'{}');return saved&&typeof saved==='object'?saved:{};}catch{return {};}})();
function startupQuality611(key,allowed,fallback){const n=startupGraphics611[key];return allowed.includes(n)?n:fallback;}''')
# Preserve a manually chosen vertical FOV when Android rotates or viewport resizes.
rep("camera.fov=w<h?49:62;camera.updateProjectionMatrix();","camera.fov=window.roomAppliedFov124??(w<h?49:62);camera.updateProjectionMatrix();")
# The recovery meter is called by the actual render loop (not every RAF callback).
# The old hidden quality button and a second independent adaptive controller
# could silently override persisted settings.
between(" const q=document.createElement('button');document.querySelector('#top').append(q);let mode=1,low260=0,high260=0;",
        "\n}\n\n// 2.32:",''' window.roomShadowQuality293=1; // Stable PBR material setup; no hidden preset button.
 setSceneScale97(scale260);
 fps=document.createElement('div');fps.style.cssText='position:fixed;left:8px;top:8px;color:white;background:#0008;padding:4px 7px;border-radius:5px;font:11px monospace;pointer-events:none;z-index:25';fps.id='fps335';document.body.append(fps);
 let frames=0,start=performance.now(),low260=0,high260=0;
 function resetAdaptive260(){low260=high260=0;frames=0;start=performance.now();}
 function adaptiveStep260(rate){
  if(!gfx610.adaptive||!menu335.hidden){low260=high260=0;return;}
  const base=gfx610.scale/100,floor=Math.min(gfx610.adaptiveMin/100,base);
  const target=Math.min(gfx610.adaptiveTarget,gfx610.fpsLimit||Infinity);
  low260=rate<target*.82?low260+1:0;high260=rate>=target*.93?high260+1:0;
  let next=T.MathUtils.clamp(sceneRatio97,floor,base);
  if(low260>=2){next=Math.max(floor,next-.05);low260=high260=0;}
  else if(high260>=5){next=Math.min(base,next+.05);low260=high260=0;}
  if(Math.abs(next-sceneRatio97)>.001){scale260=next;setSceneScale97(next);}
 }
 function meter(t){
  if(t<start||document.hidden){resetAdaptive260();return;}
  frames++;const elapsed=t-start;
  if(elapsed>=1000){const rate=frames*1000/elapsed;
   fps.textContent=Math.round(rate)+' FPS'+(gfx610.stats?' | '+(1000/Math.max(.001,rate)).toFixed(1)+' ms | '+r.info.render.calls+' draws | '+r.info.render.triangles.toLocaleString()+' tris':'');
   adaptiveStep260(rate);
   const status=document.getElementById('gfxStatus702');if(status)status.textContent='Разрешение: '+Math.round(sceneRatio97*100)+'% · '+Math.round(rate)+' FPS (фактические кадры)'+(gfx610.adaptive?' · адаптивное':' · фиксированное');
   frames=0;start=t;
  }
 }
 window.roomMeter247=meter;window.roomAdaptiveReset260=resetAdaptive260;
 document.addEventListener('visibilitychange',resetAdaptive260);''')
# Remove nonexistent runtime knobs; normalize persisted settings to one controller.
def defaultchanges(line):
    replacements={
        'volumeDynamicBoxes:false':'volumeDynamicBoxes:true',
        'giAdaptiveSampling:true':'giAdaptiveSampling:false',
        'giFullRefresh:30,':'',
        'giIdle:true':'giIdle:false',
        'probeIdle:true':'probeIdle:false',
        'fastTransparency:true':'fastTransparency:false',
        'reflectionShadows:false,':'',
        'adaptive:true':'adaptive:false,adaptiveMin:75,adaptiveTarget:30',
        'giRefresh:12,':'',
    }
    for a,b in replacements.items():
        assert line.count(a)==1,(a,line.count(a))
        line=line.replace(a,b)
    return line
m=re.search(r'const gfxDefaults610=\{[^\n]+?\};',s);assert m
old=m.group();rep(old,defaultchanges(old))
rep("catch{}\nconst gfxInputs610={};","""catch{}
// Preserve the previous effective adaptive switch if the user used either old control.
try{if(localStorage.getItem('room.adaptive702')==='1')gfx610.adaptive=true;localStorage.removeItem('room.adaptive702');}catch{}
const gfxInputs610={};
const gfxChoices610={};
const gfxActiveStartup610={textureDetail:textureDetail611(),geometryDetail:geometryDetail611(),giAtlas:Math.round(atlasScale611*100),lampAtlas:Math.round(lampScale611*100)};
const gfxPending610=document.createElement('div');gfxPending610.setAttribute('role','status');gfxPending610.style.cssText='font-size:12px;color:#ffe4a0;margin:6px 0;line-height:1.4';
graphics610.append(gfxPending610);
function gfxPendingUpdate610(){const pending=Object.keys(gfxActiveStartup610).filter(k=>gfx610[k]!==gfxActiveStartup610[k]);gfxPending610.hidden=!pending.length;gfxPending610.textContent=pending.length?'Перезапустите приложение, чтобы применить отмеченные параметры. Текущие ресурсы не меняются до перезапуска.':'';for(const k of Object.keys(gfxActiveStartup610)){const row=gfxInputs610[k]?.parentElement;if(row){const name=row.querySelector('span');name.textContent=row.dataset.baseLabel+(pending.includes(k)?' · сейчас '+gfxActiveStartup610[k]+', после перезапуска '+gfx610[k]:'');}}}
""")
# GI cache identity reflects active allocations, not future restart-only prefs,
# and includes geometry/texture detail so caches cannot leak across scene detail levels.
def daysig(match):
    line=match.group()
    assert line.count('gfx610.giAtlas')==1
    return line.replace('gfx610.giAtlas','Math.round(atlasScale611*100),textureDetail611(),geometryDetail611()')
s,n=re.subn(r'function daylightState832\(geometry=state348\(\)\)\{[^\n]*',daysig,s);assert n==1
rep("function giState611(geometry=state348()){return daylightState832(geometry)+'|'+[gfx610.lampAtlas].join(',');}","function giState611(geometry=state348()){return daylightState832(geometry)+'|'+[Math.round(lampScale611*100)].join(',');}")
# Actual controls are applied individually. Changing HUD/FPS/GI settings must
# not throw away reflections or reset a deliberately adaptive resolution.
between('function gfxApply610(){','\nfunction gfxControl610(','''let gfxApplied610=null;
function gfxApply610(){
 const changed=(...keys)=>!gfxApplied610||keys.some(k=>gfxApplied610[k]!==gfx610[k]);
 if(changed('probe','probeSize','probePairDelay','probeIdle','probeRefresh','mirrorSize','mirrorMSAA','mirrorRate','ceilingMirror','tvMirror','fov','limitMaterialEnv','fastTransparency','clockEnergy','lampEnergy','tvEnergy','indirectEnergy','softShadow','sun','lamp','moonShadowSize','tvShadow','sunShadows','lampShadows','moonShadows','relief','aniso','textureFilter')){reflectionRevision91++;envLevel278=-1;key350='';pending356=null;}
 if(changed('probeSize')&&cube350){const n=Math.min(gfx610.probeSize,r.capabilities.maxCubemapSize);if(cube350.width!==n){cube350.setSize(n,n);key350='';pending356=null;}}
 if(changed('fastTransparency')){curtain.forceSinglePass=!!gfx610.fastTransparency;curtain.receiveShadow=!gfx610.fastTransparency;cloth.receiveShadow=!gfx610.fastTransparency;windowPane265.forceSinglePass=!!gfx610.fastTransparency;curtain.bumpMap=gfx610.fastTransparency?null:curtainRelief611;curtain.bumpScale=curtainScale611;curtain.needsUpdate=true;windowPane265.needsUpdate=true;r.shadowMap.needsUpdate=true;}
 if(changed('scale','adaptive')){scale260=gfx610.scale/100;setSceneScale97(scale260);window.roomAdaptiveReset260?.();}
 else if(changed('adaptiveMin','adaptiveTarget','fpsLimit')){const base=gfx610.scale/100;if(gfx610.adaptive){scale260=T.MathUtils.clamp(sceneRatio97,Math.min(base,gfx610.adaptiveMin/100),base);setSceneScale97(scale260);}window.roomAdaptiveReset260?.();}
 if(changed('fov')){window.roomAppliedFov124=gfx610.fov;camera.fov=gfx610.fov;camera.updateProjectionMatrix();}
 if(changed('moonShadowSize'))gfxShadow610(moonLight371,gfx610.moonShadowSize);
 if(changed('sun')){gfxShadow610(day,gfx610.sun);for(const w of windowDiffuse309)gfxShadow610(w,Math.min(1024,gfx610.sun));}
 if(changed('lamp'))gfxShadow610(light,gfx610.lamp);
 if(changed('tvShadow'))for(const l of tvLights292)gfxShadow610(l,Math.max(256,gfx610.tvShadow));
 if(changed('relief','fastTransparency','aniso','textureFilter'))gfxTextures610();
 if(changed('mirrorSize','mirrorMSAA'))for(const ref of [mirror284,tvReflect292,...displayMirrors516]){
  if(displayMirrors516.includes(ref)){ref.visible=gfx610.mirrorSize>0;if(ref.userData.fallbackMirror611)ref.userData.fallbackMirror611.visible=!ref.visible;}
  const target=ref.getRenderTarget();const samples=Math.min(gfx610.mirrorMSAA,r.capabilities.maxSamples||0,ref===mirror284?0:ref===tvReflect292?2:Infinity);
  if(target.samples!==samples){target.samples=samples;target.dispose();}
  const requested91=gfx610.mirrorSize;
  const n=Math.max(128,Math.min(ref===mirror284?Math.min(512,Math.round(requested91*.5)):ref===tvReflect292?Math.min(768,Math.round(requested91*.75)):requested91,r.capabilities.maxTextureSize));
  const h=ref===tvReflect292?Math.max(128,Math.round(n*.58)):n;if(target.width!==n||target.height!==h)target.setSize(n,h);
 }
 fps.style.display=gfx610.hud?'':'none';
 gfxApplied610={...gfx610};gfxPendingUpdate610();gfxSave610();
}
''')
rep("name.textContent=label;row.append(name,el);graphics610.append(row);gfxInputs610[key]=el;if(values)","name.textContent=label;row.dataset.baseLabel=label;row.dataset.gfxKey=key;el.setAttribute('aria-label',label);row.append(name,el);graphics610.append(row);gfxInputs610[key]=el;gfxChoices610[key]=values||null;if(values)")
# Individual rows and labels. Keep names used by current CI ('Графика' etc).
rep("#settings335 details label{display:flex;","#settings335 details label[hidden]{display:none!important}#settings335 details label{display:flex;")
for a in [
 "gfxControl610('reflectionShadows','Обновлять тени в отражениях');",
 "gfxControl610('giRefresh','Интервал частичного обновления GI (сек.)',[1,2,5,12,20,30,60]);",
 "gfxControl610('giFullRefresh','Интервал полного обновления GI (сек.)',[5,10,15,30,60,120]);",
]:
    rep(a,'')
rep("gfxControl610('fov','Поле зрения',[50,55,60,65,70,75,80,85,90,100]);","gfxControl610('fov','Вертикальное поле зрения (°)',[49,50,55,60,62,65,70,75,80,85,90,100]);")
rep("gfxControl610('adaptive','Динамическое разрешение');","gfxControl610('adaptive','Адаптивное разрешение (включать вручную)');gfxControl610('adaptiveMin','Минимальное адаптивное разрешение (%)',[50,60,65,75,80,90]);gfxControl610('adaptiveTarget','Цель адаптивного разрешения (FPS)',[30,45,60]);")
for a,b in {
    'Упрощённая прозрачность':'Быстрая прозрачность (без рельефа и теней на тюле)',
    'Ограничивать отражения стекла и металла':'Ограничивать фоновое освещение стекла и металла',
    'Сглаживание зеркал MSAA':'MSAA зеркал (ограничено возможностями GPU)',
    'Расширенная статистика':'Статистика в счётчике FPS',
    'Разрешение рендера (%)':'Разрешение рендера (%, максимум при адаптации)',
    'Локальные отражения (0/1)':'Локальные кубические отражения (0/1)',
    'Задержка второго отражения (мс)':'Задержка второй кубической пробы (мс)',
    'Обновлять отражения только в покое':'Обновлять кубические пробы только в покое',
    'Адаптивное сокращение лучей GI':'Досрочная остановка выборок GI',
    'Количество лучей GI (множитель)':'Число выборок GI (множитель)',
    'Геометрическое контактное затенение (GI)':'Дополнительное геометрическое контактное затенение',
    'Качество геометрического затенения':'Качество геометрических проб затенения (GI)',
    'Ожидать стабилизации сцены для GI':'Ожидать покоя сцены перед уточнением GI',
    'Интервал обновления отражений (сек.)':'Интервал обновления кубических проб (сек.)',
    'Частота отражений (0 — каждый кадр)':'Частота зеркальных обновлений (Гц, 0 — без ограничения)',
    'Зеркала шкафа (0 — выкл.)':'Разрешение зеркал шкафа (0 — выкл.)',
}.items():rep(a,b)
# Existing low-quality QA settings were normalized to 1 without warning. Expose
# .25/.5 explicitly as very coarse optional sample counts, not startup defaults.
rep("gfxControl610('giSamples','Число выборок GI (множитель)',[1,2,4]);","gfxControl610('giSamples','Число выборок GI (множитель)',[0.25,0.5,1,2,4]);")
# Lower presets explicitly request savings; default full profile remains stable.
rep("['Минимум',{textureFilter:0", "['Минимум',{adaptive:true,adaptiveMin:50,adaptiveTarget:30,continuousShadows:false,volumeDynamicBoxes:false,fastTransparency:true,limitMaterialEnv:true,giAdaptiveSampling:true,giIdle:true,probeIdle:true,horizonSteps:2,giSamples:.5,textureFilter:0")
rep("['Низкие',{scale:65", "['Низкие',{adaptive:true,adaptiveMin:50,adaptiveTarget:30,continuousShadows:false,volumeDynamicBoxes:false,fastTransparency:true,limitMaterialEnv:true,giAdaptiveSampling:true,giIdle:true,probeIdle:true,horizonSteps:2,scale:65")
rep("['Средние',{}]", "['Полное освещение (по умолчанию)',{}]")
# Strip obsolete controls from ultra preset. Keep manual physical guard switches.
rep("giFullRefresh:5,giRefresh:1,","")
rep("reflectionShadows:true,","")
rep("function gfxSync610(){for(const [k,e] of Object.entries(gfxInputs610)){if(e.type==='checkbox')e.checked=gfx610[k];else e.value=String(gfx610[k]);}}",
'''const gfxUiOnly610=new Set(['fov','hud','stats','diagnostics']);
function gfxPresetSync610(){const index=gfxPresets610.findIndex(([,patch])=>Object.keys(gfxDefaults610).every(k=>gfxUiOnly610.has(k)||gfx610[k]===(patch[k]??gfxDefaults610[k])));gfxPreset610.selectedIndex=index>=0?index:gfxPresets610.length;}
function gfxSync610(){for(const [k,e] of Object.entries(gfxInputs610)){if(e.type==='checkbox')e.checked=gfx610[k];else e.value=String(gfx610[k]);}gfxPresetSync610();}
''')
rep("gfx610={...gfxDefaults610,...p[1],fov:gfx610.fov,hud:gfx610.hud,stats:gfx610.stats};gfxSync610();gfxApply610();","gfx610={...gfxDefaults610,...p[1],...Object.fromEntries([...gfxUiOnly610].map(k=>[k,gfx610[k]]))};gfxSync610();gfxApply610();")
rep("for(const el of Object.values(gfxInputs610))el.addEventListener('change',()=>{gfxPreset610.selectedIndex=5;});","for(const el of Object.values(gfxInputs610))el.addEventListener('change',gfxPresetSync610);gfxPresetSync610();")
rep("gfxReset610.onclick=()=>{gfx610={...gfxDefaults610};for(const [k,e] of Object.entries(gfxInputs610)){if(e.type==='checkbox')e.checked=gfx610[k];else e.value=String(gfx610[k]);}gfxApply610();};","gfxReset610.onclick=()=>{gfx610={...gfxDefaults610};gfxSync610();gfxApply610();window.roomResetExtraGraphics610?.();window.roomLightView840?.(0);};")
# Label diagnostic light decomposition distinctly from a lighting quality setting.
rep("graphics610.append(lightSelect840);","const lightViewRow124=document.createElement('label');lightViewRow124.append(document.createTextNode('Диагностический просмотр вкладов света'),lightSelect840);lightSelect840.setAttribute('aria-label','Диагностический просмотр вкладов света');graphics610.append(lightViewRow124);")
# Remove old duplicate adaptive controller but retain mobile search and real status.
between(" const adaptive=document.createElement('label'),check=document.createElement('input');check.type='checkbox';adaptive.append(document.createTextNode('Адаптивное разрешение'),check);",
        "\n}\n// 7.10:",''' status.textContent='Разрешение: '+Math.round(sceneRatio97*100)+'% · ожидание фактических кадров';''')
# Old optional procedural relief experiments only add missing bump maps;
# expose meaning, hide dead rows with zero eligible materials, and reset them.
rep("document.createTextNode('Микрорельеф ткани')","document.createTextNode('Дополнительный рельеф ткани без карт (эксперимент)')")
rep("if(!['textile','upholstery','linen','pillow'].includes(kind)||m.normalMap||m.bumpMap)continue;","if(!['textile','upholstery','linen','pillow'].includes(kind)||m.normalMap||m.bumpMap||m.userData.roomFabricFix535||m.userData.roomFloralUpholstery)continue;")
rep("m.bumpMap=toggle710.checked?weave:map;m.bumpScale=toggle710.checked?.00032:scale;","m.bumpMap=toggle710.checked?weave:map;gfxReliefBase610.set(m,toggle710.checked?.00032:scale);m.bumpScale=(toggle710.checked?.00032:scale)*gfx610.relief/100;")
rep("toggle710.onchange=apply710;apply710();","toggle710.onchange=apply710;if(!surfaces.length){detail710.remove();toggle710.checked=false;}apply710();window.roomResetExtraGraphics610=()=>{toggle710.checked=false;apply710();};")
rep("document.createTextNode('Микрорельеф дерева')","document.createTextNode('Дополнительный рельеф дерева без карт (эксперимент)')")
rep("m.bumpMap=check.checked?grain:null;m.bumpScale=check.checked?.00045:scale;","m.bumpMap=check.checked?grain:null;gfxReliefBase610.set(m,check.checked?.00045:scale);m.bumpScale=(check.checked?.00045:scale)*gfx610.relief/100;")
rep("check.onchange=apply;apply();\n window.roomAudit711=","check.onchange=apply;if(!targets.length){label.remove();check.checked=false;}apply();const resetExtra711=window.roomResetExtraGraphics610;window.roomResetExtraGraphics610=()=>{resetExtra711?.();check.checked=false;apply();};\n window.roomAudit711=")
rep("document.createTextNode('Преломление хрусталя (эксперимент)')","document.createTextNode('Преломление хрусталя (эксперимент, высокая нагрузка)')")
rep(" check.onchange=apply;\n}\n// 8.9 package 22:", " check.onchange=apply;const resetExtra719=window.roomResetExtraGraphics610;window.roomResetExtraGraphics610=()=>{resetExtra719?.();check.checked=false;apply();};\n}\n// 8.9 package 22:")
# Expose read-only actual state for developer diagnostic and future regression.
rep("start277().catch",'''window.roomGraphicsAudit124=()=>({requested:{...gfx610},activeStartup:{...gfxActiveStartup610},effectiveScale:sceneRatio97,activeContact:contactStrength108.value,visiblePreset:gfxPreset610.options[gfxPreset610.selectedIndex]?.textContent,reflectionRevision:reflectionRevision91,restartPending:Object.keys(gfxActiveStartup610).filter(k=>gfx610[k]!==gfxActiveStartup610[k]),defaults:{...gfxDefaults610},controls:Object.keys(gfxInputs610)});
start277().catch''')
rep('version:"9.1-dev",stage:49','version:"9.1-dev",stage:50')
rep('grouped-geometry91-stage49-window-sofa-reference|','grouped-geometry91-stage50-window-sofa-graphics|')
dst.write_text(s)
print('graphics candidate',dst,len(dst.read_bytes()),hashlib.sha256(dst.read_bytes()).hexdigest())
