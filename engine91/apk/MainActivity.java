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
import java.nio.charset.StandardCharsets;
import org.json.JSONObject;
import org.json.JSONTokener;

/** Isolated TEST wrapper. No release updater or external navigations. */
public class MainActivity extends Activity {
    private static final String TAG = "Room91Smoke";
    private static final String LOCAL = "https://room.local/room.html";
    private WebView web;
    private final Handler handler = new Handler(Looper.getMainLooper());
    private boolean firstReady, giReady, destroyed;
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
                boolean local="https".equals(u.getScheme())&&"room.local".equals(u.getHost())&&p!=null&&!p.contains("..");
                if(local&&("/room.html".equals(p)||p.startsWith("/three/"))) {
                    try {
                        return new WebResourceResponse(p.endsWith(".js")?"text/javascript":"text/html","UTF-8",getAssets().open(p.substring(1)));
                    } catch(Exception e) { Log.e(TAG,"ASSET_ERROR "+p); }
                }
                WebResourceResponse blocked=new WebResourceResponse("text/plain","UTF-8",new ByteArrayInputStream("Unavailable".getBytes(StandardCharsets.UTF_8)));
                blocked.setStatusCodeAndReasonPhrase(403,"Blocked"); return blocked;
            }
            @Override public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest req) {
                return !LOCAL.equals(req.getUrl().toString());
            }
            @Override public void onPageFinished(WebView v,String url) {
                if(LOCAL.equals(url)) { checks=0;handler.removeCallbacks(poll);handler.postDelayed(poll,1000); }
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
    private void launch(){firstReady=false;giReady=false;checks=0;postGI=0;launchedAt=SystemClock.elapsedRealtime();web.loadUrl(LOCAL);}
    private final Runnable poll=new Runnable() {
        @Override public void run(){
            if(destroyed||web==null||checks++>850)return;
            web.evaluateJavascript("(function(){var h=window.roomGPUHealth42?window.roomGPUHealth42():null;var p=window.roomRenderPasses894;var g=window.roomGI870;var e=document.querySelector('#err');var l=window.roomLightingProgress800||{};var f=window.roomPerformance31||{};var c=window.roomGIFast91||{};return JSON.stringify({stage:l.stage||'',giMs:l.elapsedMs||0,fps:f.fps||0,p95:f.frameP95||0,calls:p?p.totalCalls:0,cache:!!c.hit,ready:!!(h&&p&&p.totalCalls>0&&Array.from(document.querySelectorAll('canvas')).some(c=>c.style.visibility==='visible')),shaderErrors:h?h.shaderErrors:0,contextLost:h?h.contextLost:false,gi:!!(g&&g.daylightValid&&g.artificialValid),err:e?e.textContent:''});})()", value -> {
                try{
                    Object parsed=new JSONTokener(value).nextValue();
                    if(parsed instanceof String){
                        JSONObject data=new JSONObject((String)parsed);
                        if(data.optInt("shaderErrors")>0||data.optBoolean("contextLost")||!data.optString("err").isEmpty())Log.e(TAG,"ROOM91_SMOKE_ERROR");
                        if(data.optBoolean("ready")&&!data.optBoolean("contextLost")&&data.optInt("shaderErrors")==0&&data.optString("err").isEmpty()&&!firstReady){firstReady=true;Log.i(TAG,"ROOM91_SMOKE_READY elapsedMs="+(SystemClock.elapsedRealtime()-launchedAt));}
                        if("error".equals(data.optString("stage")))Log.e(TAG,"ROOM91_GI_ERROR");
                        if(firstReady&&data.optBoolean("gi")&&!giReady){giReady=true;Log.i(TAG,"ROOM91_GI_READY elapsedMs="+(SystemClock.elapsedRealtime()-launchedAt)+" bakeMs="+data.optLong("giMs")+" fullCache="+data.optBoolean("cache"));}
                        if(firstReady&&(checks%5==0||giReady)){
                            Log.i(TAG,"ROOM91_PERF stage="+data.optString("stage")+" fps="+data.optDouble("fps")+" p95Ms="+data.optDouble("p95")+" calls="+data.optInt("calls")+" gpuErrors="+data.optInt("shaderErrors"));
                        }
                        if(giReady)postGI++;
                    }
                }catch(Exception e){Log.w(TAG,"Telemetry parse failed");}
                if(!destroyed&&(!giReady||postGI<5))handler.postDelayed(this,1000);
            });
        }
    };
    @Override public void onBackPressed(){new AlertDialog.Builder(this).setItems(new String[]{"Перезапустить сцену","Выйти"},(d,w)->{if(w==0)launch();else finish();}).show();}
    @Override protected void onPause(){super.onPause();if(web!=null)web.onPause();}
    @Override protected void onResume(){super.onResume();if(web!=null)web.onResume();}
    @Override protected void onDestroy(){destroyed=true;handler.removeCallbacksAndMessages(null);if(web!=null)web.destroy();super.onDestroy();}
}
