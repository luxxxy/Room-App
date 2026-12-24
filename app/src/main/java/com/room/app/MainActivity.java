package com.room.app;
import android.app.Activity;
import android.os.Bundle;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.view.View;
public class MainActivity extends Activity {
 private WebView web;
 @Override public void onCreate(Bundle state) {
 super.onCreate(state);
 getWindow().getDecorView().setSystemUiVisibility(5894);
 web=new WebView(this);
 web.getSettings().setJavaScriptEnabled(true);
 web.getSettings().setDomStorageEnabled(true);
 web.getSettings().setAllowFileAccess(false);
 web.getSettings().setAllowContentAccess(false);
 web.setWebViewClient(new WebViewClient());
 setContentView(web);
 web.loadUrl("file:///android_asset/room.html");
 }
 @Override protected void onPause(){super.onPause();web.onPause();}
 @Override protected void onResume(){super.onResume();web.onResume();}
}
