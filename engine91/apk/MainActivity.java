package com.room.app;

import android.app.Activity;
import android.app.AlertDialog;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.util.Log;
import android.view.WindowInsets;
import android.view.MotionEvent;
import android.view.InputDevice;
import android.view.WindowInsetsController;
import android.webkit.*;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import android.graphics.Bitmap;
import android.content.pm.ApplicationInfo;
import java.nio.charset.StandardCharsets;
import org.json.JSONObject;
import org.json.JSONTokener;

/** Isolated TEST wrapper. No release updater or external navigations. */
public class MainActivity extends Activity {
    private static final String TAG = "Room91Smoke";
    private static final String LOCAL = "https://room.local/room.html";
    private WebView web;
    private final Handler handler = new Handler(Looper.getMainLooper());
    private boolean firstReady, giReady, dynamicReady, destroyed, reducedSmoke, mixedSmoke, mixedStarted, mixedReady;
    private long mixedFrame;
    private int checks, postGI;
    private long launchedAt;
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().getDecorView().setSystemUiVisibility(5894);
        if (android.os.Build.VERSION.SDK_INT >= 30) {
            WindowInsetsController c = getWindow().getInsetsController();
            if (c != null) {
                c.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
                c.hide(WindowInsets.Type.systemBars());
            }
        }
        reducedSmoke=(getApplicationInfo().flags & ApplicationInfo.FLAG_DEBUGGABLE)!=0 && getIntent().getBooleanExtra("room91ReducedSmoke",false);
        mixedSmoke=(getApplicationInfo().flags & ApplicationInfo.FLAG_DEBUGGABLE)!=0 && getIntent().getBooleanExtra("room91MixedSmoke",false);
        playerSmoke=(getApplicationInfo().flags & ApplicationInfo.FLAG_DEBUGGABLE)!=0 && getIntent().getBooleanExtra("room91PlayerSmoke",false);
        Log.i(TAG,"ROOM91_ACTIVITY_CREATED reduced="+reducedSmoke+" mixed="+mixedSmoke+" player="+playerSmoke);
        web = new WebView(this);
        WebSettings settings = web.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        web.setWebChromeClient(new WebChromeClient() {
            @Override public boolean onConsoleMessage(ConsoleMessage m) {
                if(m.messageLevel()==ConsoleMessage.MessageLevel.ERROR) {
                    String msg=m.message().replaceAll("data:[^\\s]+","[data omitted]");
                    Log.e(TAG,"JS_ERROR "+msg.substring(0,Math.min(600,msg.length())));
                }
                return true;
            }
        });
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest req) {
                android.net.Uri u=req.getUrl(); String p=u.getPath();
                String scheme=u.getScheme();
                // The scene embeds photographs as data: URLs and GI workers as
                // local blob: URLs. These schemes never require network access.
                if("data".equals(scheme)||"blob".equals(scheme)||"about".equals(scheme))return null;
                boolean local="https".equals(u.getScheme())&&"room.local".equals(u.getHost())&&p!=null&&!p.contains("..");
                if(local&&("/room.html".equals(p)||"/gi-seed91.json".equals(p)||p.startsWith("/three/"))) {
                    try {
                        InputStream input=getAssets().open(p.substring(1));
                        if(reducedSmoke&&"/room.html".equals(p)){
                            // Explicit debug intent used only for the CI emulator;
                            // the signed packaged HTML stays byte-identical.
                            ByteArrayOutputStream bytes=new ByteArrayOutputStream();
                            try(InputStream in=input){byte[] b=new byte[8192];int n;while((n=in.read(b))!=-1)bytes.write(b,0,n);}
                            String html=bytes.toString("UTF-8");
                            String settings="<script>localStorage.setItem('room.graphics610',JSON.stringify({scale:50,sun:512,lamp:256,mirrorSize:128,mirrorMSAA:0,volume:0,wet:0,probe:0,geometryDetail:1,textureDetail:1,giAtlas:50,giGrid:50,giSamples:.25,giBounces:2,lampAtlas:50,diagnostics:true,fpsLimit:30,adaptive:false,horizonAO:false,volumeDepth:false,giIdle:false}));</script>";
                            html=html.replaceFirst("<html lang=\"ru\">","<html lang=\"ru\">"+settings);
                            input=new ByteArrayInputStream(html.getBytes(StandardCharsets.UTF_8));
                        }
                        return new WebResourceResponse(p.endsWith(".js")?"text/javascript":p.endsWith(".json")?"application/json":"text/html","UTF-8",input);
                    } catch(Exception e) { Log.e(TAG,"ASSET_ERROR "+p); }
                }
                WebResourceResponse blocked=new WebResourceResponse("text/plain","UTF-8",new ByteArrayInputStream("Unavailable".getBytes(StandardCharsets.UTF_8)));
                blocked.setStatusCodeAndReasonPhrase(403,"Blocked"); return blocked;
            }
            @Override public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest req) {
                return !LOCAL.equals(req.getUrl().toString());
            }
            @Override public void onPageStarted(WebView v,String url,Bitmap favicon) {
                if(LOCAL.equals(url))Log.i(TAG,"ROOM91_PAGE_STARTED");
            }
            @Override public void onPageCommitVisible(WebView v,String url) {
                if(LOCAL.equals(url))Log.i(TAG,"ROOM91_PAGE_COMMIT_VISIBLE");
            }
            @Override public void onPageFinished(WebView v,String url) {
                if(LOCAL.equals(url))Log.i(TAG,"ROOM91_PAGE_FINISHED");
            }
            @Override public void onReceivedHttpError(WebView v,WebResourceRequest req,WebResourceResponse res){
                android.net.Uri u=req.getUrl();String path=u.getPath();
                if("room.local".equals(u.getHost())&&path!=null&&("/room.html".equals(path)||"/gi-seed91.json".equals(path)||path.startsWith("/three/")))Log.e(TAG,"ASSET_ERROR status="+res.getStatusCode()+" path="+path);
            }
            @Override public void onReceivedError(WebView v,WebResourceRequest req,WebResourceError error) {
                if(req.isForMainFrame())Log.e(TAG,"MAIN_ERROR "+error.getErrorCode());
            }
            @Override public boolean onRenderProcessGone(WebView v,RenderProcessGoneDetail detail) {
                Log.e(TAG,"RENDERER_GONE "+detail.didCrash());return false;
            }
        });
        setContentView(web); launch();
    }
    private void launch(){playerCancel();playerGeneration++;handler.removeCallbacks(playerPoll);playerStartedAt=0;playerDone=false;playerPhase=0;firstReady=false;giReady=false;dynamicReady=false;mixedStarted=false;mixedReady=false;mixedFrame=0;checks=0;postGI=0;launchedAt=SystemClock.elapsedRealtime();handler.removeCallbacks(poll);web.loadUrl(LOCAL);handler.postDelayed(poll,1000);}
    private final Runnable poll=new Runnable() {
        @Override public void run(){
            if(destroyed||web==null||checks++>850)return;
            web.evaluateJavascript("(function(){var h=window.roomGPUHealth42?window.roomGPUHealth42():null;var p=window.roomRenderPasses894;var g=window.roomGI870;var passes=p&&p.passes||{};var dp=window.roomDepthPass89||{};var e=document.querySelector('#err');var l=window.roomLightingProgress800||{};var f=window.roomPerformance31||{};var c=window.roomGIFast91||{};var seed=window.roomGISeed104||{};var contact=window.roomContact108?window.roomContact108():{};var sources=window.roomDynamicSources44?window.roomDynamicSources44():{};return JSON.stringify({documentReady:document.readyState,canvasCount:document.querySelectorAll('canvas').length,hasGpu:!!h,stage:l.stage||'',giMs:l.elapsedMs||0,fps:f.fps||0,p95:f.frameP95||0,calls:p?p.totalCalls:0,mainCalls:passes.scene?passes.scene.calls:0,reflectionCalls:passes.planarReflection?passes.planarReflection.calls:0,depthCalls:passes.depth?passes.depth.calls:0,triangles:p?p.totalTriangles:0,sceneRatio:p?p.ratio:0,outputRatio:p?p.outputRatio:0,depthCache:!!dp.cached,cache:!!c.hit,seed:!!seed.hit,contact:!!contact.valid&&contact.strength>0,shelter:contact.shelterReady===1,solarSupported:!!sources.solarSupported,solarWorker:!!sources.solarWorker,solarBytes:sources.solarBytes||0,solarError:sources.solarError||'',clockBounce:!!(sources.clock&&sources.clock.patches>0&&sources.clock.receivers.some(v=>v.nonzero>0)),ddgi:!!sources.ddgi,motion:!!sources.motion,motionSupported:!!sources.motionSupported,motionWorker:!!sources.motionWorker,motionError:sources.motionError||'',motionBytes:sources.motionGeometryBytes||0,lampOn:!!sources.lampOn,tvOn:!!sources.tvOn,dayStrength:sources.dayStrength||0,sceneFrame:sources.frame||0,ready:!!(h&&p&&p.totalCalls>0&&Array.from(document.querySelectorAll('canvas')).some(c=>c.style.visibility==='visible')),shaderErrors:h?h.shaderErrors:0,contextLost:h?h.contextLost:false,gi:!!(g&&g.daylightValid&&g.artificialValid),err:e?e.textContent:''});})()", value -> {
                try{
                    Object parsed=new JSONTokener(value).nextValue();
                    if(parsed instanceof String){
                        JSONObject data=new JSONObject((String)parsed);
                        if(checks%5==1&&!firstReady)Log.i(TAG,"ROOM91_LOADING state="+data.optString("documentReady")+" canvases="+data.optInt("canvasCount")+" gpu="+data.optBoolean("hasGpu")+" stage="+data.optString("stage")+" calls="+data.optInt("calls"));
                        if(data.optInt("shaderErrors")>0||data.optBoolean("contextLost")||!data.optString("err").isEmpty())Log.e(TAG,"ROOM91_SMOKE_ERROR");
                        if(data.optBoolean("ready")&&!data.optBoolean("contextLost")&&data.optInt("shaderErrors")==0&&data.optString("err").isEmpty()&&!firstReady){firstReady=true;Log.i(TAG,"ROOM91_SMOKE_READY elapsedMs="+(SystemClock.elapsedRealtime()-launchedAt)+" reduced="+reducedSmoke);}
                        if("error".equals(data.optString("stage")))Log.e(TAG,"ROOM91_GI_ERROR");
                        if(firstReady&&data.optBoolean("gi")&&data.optBoolean("contact")&&data.optBoolean("shelter")&&!giReady){giReady=true;startPlayerSmoke();Log.i(TAG,"ROOM91_GI_READY elapsedMs="+(SystemClock.elapsedRealtime()-launchedAt)+" bakeMs="+data.optLong("giMs")+" fullCache="+data.optBoolean("cache")+" shippedSeed="+data.optBoolean("seed")+" worldContact="+data.optBoolean("contact")+" shelter="+data.optBoolean("shelter"));}
                        if(!data.optString("solarError").isEmpty()||!data.optString("motionError").isEmpty())Log.e(TAG,"ROOM91_DYNAMIC_ERROR solar="+data.optString("solarError")+" motion="+data.optString("motionError"));
                        if(giReady&&data.optBoolean("clockBounce")&&data.optBoolean("ddgi")&&data.optBoolean("motion")&&(!data.optBoolean("motionSupported")||data.optBoolean("motionWorker"))&&(!data.optBoolean("solarSupported")||data.optBoolean("solarWorker"))&&!dynamicReady){dynamicReady=true;Log.i(TAG,"ROOM91_DYNAMIC_READY clock=true ddgi=true motion=true solarSupported="+data.optBoolean("solarSupported")+" solarWorker="+data.optBoolean("solarWorker")+" solarBytes="+data.optLong("solarBytes")+" motionSupported="+data.optBoolean("motionSupported")+" motionWorker="+data.optBoolean("motionWorker")+" motionBytes="+data.optLong("motionBytes"));}
                        if(mixedSmoke&&dynamicReady&&!mixedStarted){
                            mixedStarted=true;mixedFrame=data.optLong("sceneFrame");
                            web.evaluateJavascript("(function(){var s=window.roomDynamicSources44();window.roomSmokePrior47={lamp:s.lampOn,tv:s.tvOn};if(!s.lampOn)document.querySelector('#light').click();if(!s.tvOn)document.querySelector('#tv').click();return 'mixed';})()",null);
                        }
                        if(mixedSmoke&&mixedStarted&&!mixedReady&&data.optBoolean("lampOn")&&data.optBoolean("tvOn")&&data.optDouble("dayStrength")>.008&&data.optLong("sceneFrame")>mixedFrame+3&&data.optBoolean("ready")&&!data.optBoolean("contextLost")&&data.optInt("shaderErrors")==0&&data.optString("err").isEmpty()){
                            mixedReady=true;Log.i(TAG,"ROOM91_MIXED_READY day=true lamp=true tv=true shaderErrors=0");
                            web.evaluateJavascript("(function(){var s=window.roomDynamicSources44(),p=window.roomSmokePrior47;if(p&&p.lamp!==s.lampOn)document.querySelector('#light').click();if(p&&p.tv!==s.tvOn)document.querySelector('#tv').click();})()",null);
                        }
                        if(firstReady&&(checks%5==0||giReady)){
                            Log.i(TAG,"ROOM91_PERF stage="+data.optString("stage")+" fps="+data.optDouble("fps")+" p95Ms="+data.optDouble("p95")+" calls="+data.optInt("calls")+" mainCalls="+data.optInt("mainCalls")+" reflectionCalls="+data.optInt("reflectionCalls")+" depthCalls="+data.optInt("depthCalls")+" triangles="+data.optLong("triangles")+" sceneRatio="+data.optDouble("sceneRatio")+" outputRatio="+data.optDouble("outputRatio")+" depthCached="+data.optBoolean("depthCache")+" gpuErrors="+data.optInt("shaderErrors"));
                        }
                        if(giReady&&dynamicReady&&(!mixedSmoke||mixedReady))postGI++;
                    }
                }catch(Exception e){Log.w(TAG,"Telemetry parse failed");}
                if(!destroyed&&(!giReady||!dynamicReady||(mixedSmoke&&!mixedReady)||postGI<5))handler.postDelayed(this,1000);
            });
        }
    };
    private static final String PLAYER_OBSERVER = "(function(){\n var p=window.roomPlayer132&&window.roomPlayer132(),audit=window.roomGICacheAudit64&&window.roomGICacheAudit64(),sources=window.roomDynamicSources44&&window.roomDynamicSources44(),g=window.roomGI870;\n if(!p||!audit||!sources)return JSON.stringify({ready:false});\n var buttons=Array.from(document.querySelectorAll('#playerControls132 button')),pad=document.querySelector('#pad'),W=innerWidth,H=innerHeight;\n function rect(o){if(!o||W<=0||H<=0)return null;var r=o.getBoundingClientRect(),x=r.left+r.width*.5,y=r.top+r.height*.5;return {x:x/W,y:y/H,moveY:(y-r.height*.30)/H,moveX:(x+r.width*.30)/W,valid:r.width>0&&r.height>0&&x>0&&x<W&&y>0&&y<H&&getComputedStyle(o).visibility!=='hidden'&&o.contains(document.elementFromPoint(x,y))};}\n var layout=buttons.map(rect),j=rect(pad),visible=buttons.length===3&&layout.every(function(q){return q&&q.valid;})&&j&&j.valid;\n if(visible&&!window.roomAndroidPlayerSmoke132){\n  var st=window.roomAndroidPlayerSmoke132={jumpDown:0,jumpEnd:0,crouchDown:0,crouchEnd:0,crouchCancel:0,crouchMinHeight:1.70,sprintDown:0,joyDown:0,joyMove:0,joyMaxDelta:0,sprintCancel:0,joyCancel:0,sprintFlag:false,sprintMaxSpeed:0,jumpAir:false,jumpLanded:false,crouchLow:false,crouchStand:false,sprintSeen:false,sprintStopped:false,sprintDistance:0,jumpMax:0,frames:0,lastFrame:-1,initialRuns:audit.runs,giInvalid:false,giRunsChanged:false};\n  document.addEventListener('pointerdown',function(e){if(!e.isTrusted||e.pointerType!=='touch')return;var b=e.target.closest&&e.target.closest('#playerControls132 button'),i=buttons.indexOf(b);if(i===0){st.sprintDown++;st.sprintPointer=e.pointerId;var q=window.roomPlayer132();st.sprintStartX=q.x;st.sprintStartZ=q.z;}else if(i===1){st.jumpDown++;st.jumpPointer=e.pointerId;st.jumpEvent={button:e.button,buttons:e.buttons,primary:e.isPrimary,id:e.pointerId};}else if(i===2){st.crouchDown++;st.crouchPointer=e.pointerId;st.crouchEvent={button:e.button,buttons:e.buttons,primary:e.isPrimary,id:e.pointerId};}else if(e.target.closest&&e.target.closest('#pad')){st.joyDown++;st.joyPointer=e.pointerId;st.joyStartX=e.clientX;st.joyStartY=e.clientY;}},true);\n  document.addEventListener('pointermove',function(e){if(!e.isTrusted||e.pointerType!=='touch'||e.pointerId!==st.joyPointer)return;st.joyMove++;st.joyMaxDelta=Math.max(st.joyMaxDelta,Math.hypot(e.clientX-st.joyStartX,e.clientY-st.joyStartY));st.joyLastX=e.clientX;st.joyLastY=e.clientY;},true);\n  function end(e){if(!e.isTrusted)return;var b=e.target.closest&&e.target.closest('#playerControls132 button'),i=buttons.indexOf(b);if(e.pointerId===st.jumpPointer)st.jumpEnd++;if(e.pointerId===st.crouchPointer){st.crouchEnd++;if(e.type==='pointercancel')st.crouchCancel++;}if(e.type==='pointercancel'){if(e.pointerId===st.sprintPointer)st.sprintCancel++;if(e.pointerId===st.joyPointer)st.joyCancel++;}}['pointerup','pointercancel','lostpointercapture'].forEach(function(type){document.addEventListener(type,end,true);});\n  function sample(){var q=window.roomPlayer132(),z=window.roomDynamicSources44();if(!q||!z)return;var f=z.frame||0;if(f!==st.lastFrame){st.lastFrame=f;st.frames++;var a=window.roomGICacheAudit64(),gi=window.roomGI870;st.giInvalid=st.giInvalid||!(gi&&gi.daylightValid&&gi.artificialValid);st.giRunsChanged=st.giRunsChanged||a.runs!==st.initialRuns;if(st.jumpDown){if(!q.grounded){st.jumpAir=true;st.jumpMax=Math.max(st.jumpMax,q.feetY);}if(st.jumpAir&&q.grounded)st.jumpLanded=true;}if(st.crouchDown){st.crouchMinHeight=Math.min(st.crouchMinHeight,q.height);if(q.stance==='crouch'&&q.height<1.12)st.crouchLow=true;if(st.crouchLow&&q.stance==='stand')st.crouchStand=true;}if(st.sprintDown&&st.joyDown){if(q.sprint){st.sprintFlag=true;st.sprintMaxSpeed=Math.max(st.sprintMaxSpeed,q.speed);if(q.speed>.05)st.sprintSeen=true;}st.sprintDistance=Math.max(st.sprintDistance,Math.hypot(q.x-st.sprintStartX,q.z-st.sprintStartZ));if(st.sprintSeen&&!q.sprint&&q.speed<.15)st.sprintStopped=true;}}requestAnimationFrame(sample);}\n  requestAnimationFrame(sample);\n }\n return JSON.stringify({ready:!!visible,player:p,layout:layout,pad:j,observed:window.roomAndroidPlayerSmoke132||{},frame:sources.frame||0,runs:audit.runs,giValid:!!(g&&g.daylightValid&&g.artificialValid)});\n})()\n";
    // Explicit debug-intent-only real Android input smoke. Separate observer
    // overlaps existing dynamic/mixed shader validation; no extra APK/run.
    private boolean playerSmoke, playerDone, playerJumpUp, playerSprintAlternate, playerCrouchRetried, playerSprintRetried;
    private int playerPhase, playerGeneration, playerRuns;
    private long playerStartedAt, playerPhaseAt, playerPhaseFrame, playerDownTime, playerLastMoveTime;
    private float playerSprintX,playerSprintY,playerJumpX,playerJumpY,playerCrouchX,playerCrouchY,playerJoyX,playerJoyY,playerJoyMoveY,playerJoyMoveX,playerJoyCurrentX,playerJoyCurrentY;
    private int playerActiveTouches;
    private void playerTouch(int action,int count,float x0,float y0,float x1,float y1){
        MotionEvent.PointerProperties[] props=new MotionEvent.PointerProperties[count];MotionEvent.PointerCoords[] coords=new MotionEvent.PointerCoords[count];
        for(int i=0;i<count;i++){props[i]=new MotionEvent.PointerProperties();props[i].id=i;props[i].toolType=MotionEvent.TOOL_TYPE_FINGER;coords[i]=new MotionEvent.PointerCoords();coords[i].x=i==0?x0:x1;coords[i].y=i==0?y0:y1;coords[i].pressure=1f;coords[i].size=.12f;}
        MotionEvent event=MotionEvent.obtain(playerDownTime,SystemClock.uptimeMillis(),action,count,props,coords,0,0,1f,1f,0,0,InputDevice.SOURCE_TOUCHSCREEN,0);
        try{web.dispatchTouchEvent(event);}finally{event.recycle();}
    }
    private void playerDown(float x,float y){playerDownTime=SystemClock.uptimeMillis();playerActiveTouches=1;playerTouch(MotionEvent.ACTION_DOWN,1,x,y,0,0);}
    private void playerUp(float x,float y){if(playerActiveTouches==1){playerTouch(MotionEvent.ACTION_UP,1,x,y,0,0);playerActiveTouches=0;}}
    private void playerSprintDown(){
        final int generation=playerGeneration;playerSprintAlternate=false;playerLastMoveTime=0;playerJoyCurrentX=playerJoyX;playerJoyCurrentY=playerJoyY;
        playerDown(playerSprintX,playerSprintY);
        // Distinct Android UI callbacks produce distinct eventTime values.
        // Sending down/down/move in one callback can coalesce the only movement
        // while a very slow WebView handles the two trusted pointer-down events.
        handler.postDelayed(()->{if(destroyed||generation!=playerGeneration||playerDone||playerPhase!=4)return;
            playerTouch(MotionEvent.ACTION_POINTER_DOWN|(1<<MotionEvent.ACTION_POINTER_INDEX_SHIFT),2,playerSprintX,playerSprintY,playerJoyX,playerJoyY);playerActiveTouches=2;
            handler.postDelayed(()->{if(!destroyed&&generation==playerGeneration&&!playerDone&&playerPhase==4)playerSprintMove();},150);
        },150);
    }
    private void playerSprintMove(){
        if(playerActiveTouches!=2||SystemClock.uptimeMillis()-playerLastMoveTime<120)return;
        playerLastMoveTime=SystemClock.uptimeMillis();
        // Slight real-coordinate movement ensures the hold is not a sequence of
        // identical move events. Both native pointers remain down.
        float jitter=(playerLastMoveTime%2==0?1f:-1f);
        playerJoyCurrentX=playerSprintAlternate?playerJoyMoveX:playerJoyX+jitter;
        playerJoyCurrentY=playerSprintAlternate?playerJoyY+jitter:playerJoyMoveY;
        playerTouch(MotionEvent.ACTION_MOVE,2,playerSprintX,playerSprintY,playerJoyCurrentX,playerJoyCurrentY);
    }
    private void playerSprintUp(){if(playerActiveTouches==2){playerTouch(MotionEvent.ACTION_POINTER_UP|(1<<MotionEvent.ACTION_POINTER_INDEX_SHIFT),2,playerSprintX,playerSprintY,playerJoyCurrentX,playerJoyCurrentY);playerActiveTouches=1;}playerUp(playerSprintX,playerSprintY);}
    private void playerCancel(){if(playerActiveTouches>0&&web!=null){int n=playerActiveTouches;float x=playerPhase==1?playerJumpX:playerPhase==2||playerPhase==3?playerCrouchX:playerSprintX,y=playerPhase==1?playerJumpY:playerPhase==2||playerPhase==3?playerCrouchY:playerSprintY;playerTouch(MotionEvent.ACTION_CANCEL,n,x,y,playerJoyCurrentX,playerJoyCurrentY);}playerActiveTouches=0;}
    private void playerPhase(int next,long frame){playerPhase=next;playerPhaseAt=SystemClock.elapsedRealtime();playerPhaseFrame=frame;}
    private void playerTerminal(String label,String details){playerCancel();playerDone=true;Log.i(TAG,label+" "+details);}
    private boolean playerFrameBudget(long frame){long elapsed=SystemClock.elapsedRealtime()-playerPhaseAt;return frame-playerPhaseFrame>=45||(elapsed>35000&&frame-playerPhaseFrame>=8);}
    private void playerTimeout(long frame,JSONObject obs){
        boolean observed=playerPhase==1?obs.optInt("jumpDown")>0:playerPhase==2||playerPhase==3?obs.optInt("crouchDown")>0:obs.optInt("sprintDown")>0&&obs.optInt("joyDown")>0;
        if(playerFrameBudget(frame)){
            if(observed)playerTerminal("ROOM91_PLAYER_INPUT_ERROR","phase="+playerPhase+" nativeTouch=true frames="+(frame-playerPhaseFrame)+" state_not_reached observed="+obs.toString());
            else playerTerminal("ROOM91_PLAYER_INPUT_INCONCLUSIVE","reason=native_touch_not_observed phase="+playerPhase+" frames="+(frame-playerPhaseFrame));
        }else if(SystemClock.elapsedRealtime()-playerStartedAt>180000){playerTerminal("ROOM91_PLAYER_INPUT_INCONCLUSIVE","reason=emulator_frame_budget phase="+playerPhase+" nativeTouch="+observed+" frames="+(frame-playerPhaseFrame));}
    }
    private void startPlayerSmoke(){if(!playerSmoke||playerStartedAt!=0||playerDone)return;playerStartedAt=SystemClock.elapsedRealtime();playerPhase=0;handler.post(playerPoll);}
    private final Runnable playerPoll=new Runnable(){@Override public void run(){
        if(destroyed||web==null||!playerSmoke||playerDone)return;final int generation=playerGeneration;
        web.evaluateJavascript(PLAYER_OBSERVER, value->{
            if(destroyed||generation!=playerGeneration||playerDone)return;
            try{Object parsed=new JSONTokener(value).nextValue();if(!(parsed instanceof String))throw new IllegalStateException("missing player telemetry");JSONObject q=new JSONObject((String)parsed);JSONObject p=q.optJSONObject("player"),obs=q.optJSONObject("observed");long frame=q.optLong("frame");
                if(playerPhase==0){
                    if(!q.optBoolean("ready")||p==null||obs==null||!p.optBoolean("grounded")||!"stand".equals(p.optString("stance"))||p.optInt("staticRaised")<=0||p.optInt("dynamicRoots")<=0||!q.optBoolean("giValid")){playerTerminal("ROOM91_PLAYER_INPUT_ERROR","reason=initial_layout_or_player_not_ready");return;}
                    org.json.JSONArray layout=q.getJSONArray("layout");JSONObject sprint=layout.getJSONObject(0),jump=layout.getJSONObject(1),crouch=layout.getJSONObject(2),pad=q.getJSONObject("pad");
                    int w=web.getWidth(),h=web.getHeight();if(w<=0||h<=0)throw new IllegalStateException("invalid WebView size");
                    playerSprintX=(float)(w*sprint.getDouble("x"));playerSprintY=(float)(h*sprint.getDouble("y"));playerJumpX=(float)(w*jump.getDouble("x"));playerJumpY=(float)(h*jump.getDouble("y"));playerCrouchX=(float)(w*crouch.getDouble("x"));playerCrouchY=(float)(h*crouch.getDouble("y"));playerJoyX=(float)(w*pad.getDouble("x"));playerJoyY=(float)(h*pad.getDouble("y"));playerJoyMoveY=(float)(h*pad.getDouble("moveY"));playerJoyMoveX=(float)(w*pad.getDouble("moveX"));playerRuns=q.optInt("runs",-1);
                    Log.i(TAG,"ROOM91_PLAYER_READY controls=3 grounded=true stance=stand staticRaised="+p.optInt("staticRaised")+" dynamicRoots="+p.optInt("dynamicRoots")+" bakeRuns="+playerRuns);
                    web.requestFocus();playerCrouchRetried=false;playerSprintRetried=false;playerPhase(1,frame);playerJumpUp=false;playerDown(playerJumpX,playerJumpY);handler.postDelayed(()->{if(!destroyed&&generation==playerGeneration&&!playerDone&&playerPhase==1){playerUp(playerJumpX,playerJumpY);playerJumpUp=true;}},100);
                }else if(p==null||obs==null){playerTerminal("ROOM91_PLAYER_INPUT_ERROR","reason=player_telemetry_disappeared");}
                else if(playerPhase==1&&playerJumpUp&&obs.optInt("jumpDown")>0&&obs.optInt("jumpEnd")>0&&obs.optBoolean("jumpAir")&&obs.optBoolean("jumpLanded")&&p.optBoolean("grounded")&&obs.optDouble("jumpMax")>.03){Log.i(TAG,"ROOM91_PLAYER_JUMP nativeTouch=true grounded=true apex="+obs.optDouble("jumpMax"));playerPhase(2,frame);handler.postDelayed(()->{if(!destroyed&&generation==playerGeneration&&!playerDone&&playerPhase==2)playerDown(playerCrouchX,playerCrouchY);},200);}
                else if(playerPhase==2&&obs.optInt("crouchDown")>0&&obs.optBoolean("crouchLow")&&"crouch".equals(p.optString("stance"))){Log.i(TAG,"ROOM91_PLAYER_CROUCH nativeTouch=true height="+p.optDouble("height"));playerUp(playerCrouchX,playerCrouchY);playerPhase(3,frame);}
                else if(playerPhase==3&&obs.optInt("crouchEnd")>0&&obs.optBoolean("crouchStand")&&"stand".equals(p.optString("stance"))){playerPhase(4,frame);handler.postDelayed(()->{if(!destroyed&&generation==playerGeneration&&!playerDone&&playerPhase==4)playerSprintDown();},200);}
                else if(playerPhase==4&&obs.optInt("sprintDown")>0&&obs.optInt("joyDown")>0&&obs.optInt("joyMove")>0&&obs.optDouble("joyMaxDelta")>8&&obs.optBoolean("sprintSeen")&&obs.optDouble("sprintDistance")>.02){Log.i(TAG,"ROOM91_PLAYER_SPRINT nativeMultitouch=true nativeMoves="+obs.optInt("joyMove")+" deltaCss="+obs.optDouble("joyMaxDelta")+" speed="+obs.optDouble("sprintMaxSpeed")+" distance="+obs.optDouble("sprintDistance"));playerSprintUp();playerPhase(5,frame);}
                else if(playerPhase==5&&obs.optBoolean("sprintStopped")&&!p.optBoolean("sprint")&&p.optDouble("speed")<.15){boolean unchanged=q.optBoolean("giValid")&&playerRuns>=0&&q.optInt("runs",-2)==playerRuns&&!obs.optBoolean("giInvalid")&&!obs.optBoolean("giRunsChanged");if(unchanged)playerTerminal("ROOM91_PLAYER_INPUT_READY","nativeTouch=true jump=true crouch=true sprint=true nativeMultitouch=true giUnchanged=true bakeRuns="+playerRuns);else playerTerminal("ROOM91_PLAYER_INPUT_ERROR","reason=gi_invalidated initialRuns="+playerRuns+" currentRuns="+q.optInt("runs"));}
                else if(playerPhase==2){
                    Log.i(TAG,"ROOM91_PLAYER_CROUCH_STATE down="+obs.optInt("crouchDown")+" end="+obs.optInt("crouchEnd")+" cancel="+obs.optInt("crouchCancel")+" event="+obs.optJSONObject("crouchEvent")+" height="+p.optDouble("height")+" stance="+p.optString("stance")+" minHeight="+obs.optDouble("crouchMinHeight"));
                    // Native input can get cancelled/delayed by an extremely slow
                    // emulator. Retry one actual hold, never change the player state.
                    if(!playerCrouchRetried&&frame-playerPhaseFrame>=4&&SystemClock.elapsedRealtime()-playerPhaseAt>15000&&!obs.optBoolean("crouchLow")){
                        playerCrouchRetried=true;Log.i(TAG,"ROOM91_PLAYER_CROUCH_REPEAT observedNativeEnd="+obs.optInt("crouchEnd"));playerCancel();playerPhase(2,frame);handler.postDelayed(()->{if(!destroyed&&generation==playerGeneration&&!playerDone&&playerPhase==2)playerDown(playerCrouchX,playerCrouchY);},300);
                    }else playerTimeout(frame,obs);
                }
                else if(playerPhase==4){
                    if(!playerSprintRetried&&frame-playerPhaseFrame>=4&&SystemClock.elapsedRealtime()-playerPhaseAt>15000&&(obs.optInt("sprintCancel")>0||obs.optInt("joyCancel")>0||obs.optInt("joyMove")==0)){
                        playerSprintRetried=true;Log.i(TAG,"ROOM91_PLAYER_SPRINT_REPEAT reason=cancelled_or_missing_native_move");playerCancel();playerPhase(4,frame);handler.postDelayed(()->{if(!destroyed&&generation==playerGeneration&&!playerDone&&playerPhase==4)playerSprintDown();},300);
                    }
                    // If the actual forward input reaches a physical obstruction,
                    // try one lateral steering direction, preserving real collision.
                    if(!playerSprintAlternate&&obs.optBoolean("sprintFlag")&&obs.optInt("joyMove")>0&&obs.optDouble("joyMaxDelta")>8&&frame-playerPhaseFrame>=4&&obs.optDouble("sprintDistance")<=.02){playerSprintAlternate=true;Log.i(TAG,"ROOM91_PLAYER_SPRINT_STEER reason=forward_blocked_native_move");}
                    playerSprintMove();Log.i(TAG,"ROOM91_PLAYER_SPRINT_STATE nativeMoves="+obs.optInt("joyMove")+" deltaCss="+obs.optDouble("joyMaxDelta")+" sprint="+p.optBoolean("sprint")+" speed="+p.optDouble("speed")+" distance="+obs.optDouble("sprintDistance")+" sprintCancel="+obs.optInt("sprintCancel")+" joyCancel="+obs.optInt("joyCancel"));playerTimeout(frame,obs);
                }
                else playerTimeout(frame,obs);
            }catch(Exception e){playerTerminal("ROOM91_PLAYER_INPUT_ERROR","reason=telemetry_or_native_event "+e.getClass().getSimpleName());}
            if(!destroyed&&!playerDone)handler.postDelayed(this,1000);
        });
    }};
    @Override public void onBackPressed(){new AlertDialog.Builder(this).setItems(new String[]{"Перезапустить сцену","Выйти"},(d,w)->{if(w==0)launch();else finish();}).show();}
    @Override protected void onPause(){super.onPause();if(web!=null)web.onPause();}
    @Override protected void onResume(){super.onResume();if(web!=null)web.onResume();}
    @Override protected void onDestroy(){destroyed=true;handler.removeCallbacksAndMessages(null);if(web!=null)web.destroy();super.onDestroy();}
}
