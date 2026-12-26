package com.room.app;

import android.app.Activity;
import android.app.AlertDialog;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.util.Log;
import android.view.WindowInsets;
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
        Log.i(TAG,"ROOM91_ACTIVITY_CREATED reduced="+reducedSmoke+" mixed="+mixedSmoke);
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
    private void launch(){firstReady=false;giReady=false;dynamicReady=false;mixedStarted=false;mixedReady=false;mixedFrame=0;checks=0;postGI=0;launchedAt=SystemClock.elapsedRealtime();handler.removeCallbacks(poll);web.loadUrl(LOCAL);handler.postDelayed(poll,1000);}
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
                        if(firstReady&&data.optBoolean("gi")&&data.optBoolean("contact")&&data.optBoolean("shelter")&&!giReady){giReady=true;Log.i(TAG,"ROOM91_GI_READY elapsedMs="+(SystemClock.elapsedRealtime()-launchedAt)+" bakeMs="+data.optLong("giMs")+" fullCache="+data.optBoolean("cache")+" shippedSeed="+data.optBoolean("seed")+" worldContact="+data.optBoolean("contact")+" shelter="+data.optBoolean("shelter"));}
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
    @Override public void onBackPressed(){new AlertDialog.Builder(this).setItems(new String[]{"Перезапустить сцену","Выйти"},(d,w)->{if(w==0)launch();else finish();}).show();}
    @Override protected void onPause(){super.onPause();if(web!=null)web.onPause();}
    @Override protected void onResume(){super.onResume();if(web!=null)web.onResume();}
    @Override protected void onDestroy(){destroyed=true;handler.removeCallbacksAndMessages(null);if(web!=null)web.destroy();super.onDestroy();}
}
