package tr.neyasistani.ders;
import android.app.Activity;
import android.media.*;
import android.util.Base64;
import android.os.Bundle;
import android.webkit.*;
import android.view.*;
import android.widget.Toast;
import android.content.pm.PackageManager;
import java.io.*;
public class MainActivity extends Activity {
 private static final String ORIGIN="https://appassets.androidplatform.net/";
 private static final String MIC="android.permission.RECORD_AUDIO";
 private WebView web;
 private final Mic mic=new Mic();
 private volatile boolean foreground;
 public class Mic {
  private volatile int generation;
  private volatile String status="STOP";
  private volatile String frame="";
  private boolean asking;
  @JavascriptInterface public void begin(){
   runOnUiThread(()->{
    if(!foreground||asking)return;
    if(checkSelfPermission(MIC)!=PackageManager.PERMISSION_GRANTED){
     asking=true;status="WAIT";requestPermissions(new String[]{MIC},7);
    }else launch();
   });
  }
  @JavascriptInterface public String state(){return status;}
  @JavascriptInterface public String read(){return frame;}
  @JavascriptInterface public synchronized void end(){generation++;frame="";status="STOP";}
  synchronized void launch(){
   if(!foreground)return;
   int id=++generation;status="WAIT";frame="";
   new Thread(()->capture(id),"NeyInput").start();
  }
  synchronized void publish(int id,String code,String data){
   if(generation==id){status=code;frame=data;}
  }
  private final Object lock=new Object();
  void capture(int id){
   synchronized(lock){
    String error="OPEN";
    for(int hz:new int[]{48000,44100,16000})for(int source:new int[]{MediaRecorder.AudioSource.VOICE_RECOGNITION,MediaRecorder.AudioSource.MIC}){
     if(id!=generation||!foreground)return;
     AudioRecord rec=null;
     try{
      int min=AudioRecord.getMinBufferSize(hz,16,2);
      if(min<=0)continue;
      rec=new AudioRecord(source,hz,AudioFormat.CHANNEL_IN_MONO,AudioFormat.ENCODING_PCM_16BIT,Math.max(min*2,hz/4));
      if(rec.getState()!=AudioRecord.STATE_INITIALIZED)continue;
      rec.startRecording();
      if(rec.getRecordingState()!=AudioRecord.RECORDSTATE_RECORDING)continue;
      short[] chunk=new short[hz*3/100];
      byte[] window=new byte[8192];
      int seq=0;
      while(id==generation&&foreground){
       int count=rec.read(chunk,0,chunk.length);
       if(count<=0){error="READ"+count;break;}
       int n=Math.round(count*48000f/hz);
       System.arraycopy(window,2*n,window,0,window.length-2*n);
       for(int i=0;i<n;i++){
        double t=i*hz/48000.0;
        int j=Math.min((int)t,count-1);
        int v=(int)(chunk[j]+(chunk[Math.min(j+1,count-1)]-chunk[j])*(t-j));
        int k=window.length-2*n+2*i;
        window[k]=(byte)v;window[k+1]=(byte)(v>>8);
       }
       publish(id,"OK"+hz,(++seq)+":"+Base64.encodeToString(window,Base64.NO_WRAP));
      }
     }catch(SecurityException e){publish(id,"DENIED","");return;}
      catch(RuntimeException e){error=e.getClass().getSimpleName();}
     finally{if(rec!=null)rec.release();}
    }
    publish(id,error,"");
   }
  }
 }
 private ValueCallback<android.net.Uri[]> picker;
 public void onCreate(Bundle state){
  super.onCreate(state);
  web=new WebView(this);
  web.setOnApplyWindowInsetsListener((v,insets)->{
   v.setPadding(insets.getSystemWindowInsetLeft(),insets.getSystemWindowInsetTop(),insets.getSystemWindowInsetRight(),insets.getSystemWindowInsetBottom());
   return insets;
  });
  setContentView(web);
  web.getSettings().setJavaScriptEnabled(true);
  web.getSettings().setAllowFileAccess(false);
  web.getSettings().setAllowContentAccess(false);
  web.setWebViewClient(new WebViewClient(){
   public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest req){return true;}
   public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest req){
    if(req.getUrl().toString().equals(ORIGIN+"ney.html")){
     try{return new WebResourceResponse("text/html","UTF-8",getAssets().open("ney.html"));}catch(IOException ignored){}
    }
    return new WebResourceResponse("text/plain","UTF-8",new ByteArrayInputStream(new byte[0]));
   }
  });
  web.setWebChromeClient(new WebChromeClient(){
   public boolean onShowFileChooser(WebView v,ValueCallback<android.net.Uri[]> cb,FileChooserParams params){
    if(picker!=null)picker.onReceiveValue(null);
    picker=cb;
    try{startActivityForResult(params.createIntent(),8);return true;}
    catch(Exception e){picker=null;return false;}
   }
  });
  web.addJavascriptInterface(mic,"NeyMic");
  web.loadUrl(ORIGIN+"ney.html");
 }
 public void onRequestPermissionsResult(int code,String[] permissions,int[] results){
  super.onRequestPermissionsResult(code,permissions,results);
  if(code==7){
   mic.asking=false;
   if(checkSelfPermission(MIC)!=PackageManager.PERMISSION_GRANTED)mic.status="DENIED";
   else if(foreground)mic.launch();
   else mic.status="STOP";
  }
 }
 protected void onStart(){super.onStart();foreground=true;}
 protected void onActivityResult(int req,int res,android.content.Intent data){
  super.onActivityResult(req,res,data);
  if(req==8&&picker!=null){picker.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(res,data));picker=null;}
 }
 protected void onStop(){foreground=false;mic.end();web.evaluateJavascript("if(typeof stream!=='undefined' && stream)stop()",null);super.onStop();}
 protected void onDestroy(){web.destroy();super.onDestroy();}
}

