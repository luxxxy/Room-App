package com.room.app;
import android.app.*;
import android.os.Bundle;
import android.webkit.*;
import android.view.*;
import android.widget.*;
import java.io.*;
import java.net.*;
import java.security.*;
import org.json.*;
public class MainActivity extends Activity {
 private WebView web;
 private File current, previous;
 private static final String BASE="https://github.com/luxxxy/Room-App/releases/latest/download/";
 @Override public void onCreate(Bundle state) {
 super.onCreate(state);
 getWindow().getDecorView().setSystemUiVisibility(5894);
 current=new File(getFilesDir(),"room.html"); previous=new File(getFilesDir(),"previous.html");
 web=new WebView(this);
 web.getSettings().setJavaScriptEnabled(true);
 web.getSettings().setDomStorageEnabled(true);
 web.getSettings().setAllowFileAccess(false);
 web.getSettings().setAllowContentAccess(false);
 web.setWebViewClient(new WebViewClient(){
 @Override public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest r){
 android.net.Uri u=r.getUrl();
 if(!"https".equals(u.getScheme())||!"room.local".equals(u.getHost())) return null;
 String p=u.getPath();
 try {
 if("/room.html".equals(p)&&current.exists())return new WebResourceResponse("text/html","UTF-8",new FileInputStream(current));
 if(p==null||p.contains(".."))return null;
 return new WebResourceResponse(p.endsWith(".js")?"text/javascript":"text/html","UTF-8",getAssets().open(p.substring(1)));
 }catch(Exception e){return null;}
 }
 });
 setContentView(web); launch();
 new Thread(this::checkUpdate).start();
 }
 private void launch(){web.loadUrl("https://room.local/room.html");}
 private byte[] download(String url,int limit)throws Exception{
 URL u=new URL(url);
 for(int i=0;i<8;i++){
 if(!"https".equals(u.getProtocol()))throw new IOException("HTTPS required");
 HttpURLConnection c=(HttpURLConnection)u.openConnection();
 c.setInstanceFollowRedirects(false);c.setConnectTimeout(15000);c.setReadTimeout(30000);
 try{
 int status=c.getResponseCode();
 if(status>=300&&status<400){u=new URL(u,c.getHeaderField("Location"));continue;}
 if(status!=200)throw new IOException("HTTP "+status);
 try(InputStream in=c.getInputStream();ByteArrayOutputStream out=new ByteArrayOutputStream()){
 byte[] b=new byte[8192];int n;while((n=in.read(b))!=-1){if(out.size()+n>limit)throw new IOException("Too large");out.write(b,0,n);}return out.toByteArray();}
 }finally{c.disconnect();}
 }throw new IOException("Redirect limit");
 }
 private void checkUpdate(){
 try{
 JSONObject m=new JSONObject(new String(download(BASE+"manifest.json",65536),java.nio.charset.StandardCharsets.UTF_8));
 int version=m.getInt("version");
 if(version<=getPreferences(0).getInt("sceneVersion",521))return;
 byte[] data=download(BASE+"room.html",32*1024*1024);
 StringBuilder hash=new StringBuilder();for(byte b:MessageDigest.getInstance("SHA-256").digest(data))hash.append(String.format("%02x",b&255));
 if(!hash.toString().equalsIgnoreCase(m.getString("sha256")))throw new IOException("Hash mismatch");
 File tmp=new File(getFilesDir(),"pending.html");
 try(FileOutputStream out=new FileOutputStream(tmp)){out.write(data);out.getFD().sync();}
 runOnUiThread(()->new AlertDialog.Builder(this).setTitle("Room: update "+version).setMessage("Install verified scene update?").setNegativeButton("Later",null).setPositiveButton("Install",(d,w)->{
 try{
 if(current.exists())java.nio.file.Files.copy(current.toPath(),previous.toPath(),java.nio.file.StandardCopyOption.REPLACE_EXISTING);
 else previous.delete();
 java.nio.file.Files.move(tmp.toPath(),current.toPath(),java.nio.file.StandardCopyOption.REPLACE_EXISTING);
 getPreferences(0).edit().putInt("previousVersion",getPreferences(0).getInt("sceneVersion",521)).putInt("sceneVersion",version).apply();launch();
 }catch(Exception e){Toast.makeText(this,"Update failed",Toast.LENGTH_LONG).show();}
 }).show());
 }catch(Exception ignored){}
 }
 @Override public boolean onKeyLongPress(int key,KeyEvent e){
 if(key==KeyEvent.KEYCODE_BACK){rollback();return true;}return super.onKeyLongPress(key,e);}
 @Override public void onBackPressed(){new AlertDialog.Builder(this).setItems(new String[]{"Check updates","Rollback scene","Exit"},(d,w)->{if(w==0)new Thread(this::checkUpdate).start();else if(w==1)rollback();else finish();}).show();}
 private void rollback(){try{if(previous.exists())java.nio.file.Files.move(previous.toPath(),current.toPath(),java.nio.file.StandardCopyOption.REPLACE_EXISTING);else current.delete();getPreferences(0).edit().putInt("sceneVersion",getPreferences(0).getInt("previousVersion",521)).apply();launch();}catch(Exception e){Toast.makeText(this,"Rollback failed",Toast.LENGTH_LONG).show();}}
 @Override protected void onPause(){super.onPause();web.onPause();}
 @Override protected void onResume(){super.onResume();web.onResume();}
}
