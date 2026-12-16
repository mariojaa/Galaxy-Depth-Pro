package com.mariojaa.delphihealthbridge;
import android.app.Activity;
import android.os.Bundle;
import android.os.CancellationSignal;
import android.content.pm.PackageManager;
import android.database.Cursor;
import android.net.Uri;
import android.widget.*;
import android.view.Gravity;
import java.util.concurrent.*;
public class MainActivity extends Activity {
 private static final String AUTH="com.samsung.android.wear.shealth.healthdataprovider";
 private static final String PERM=AUTH+".permission.READ";
 private final ExecutorService worker=Executors.newSingleThreadExecutor();
 private final ScheduledExecutorService timer=Executors.newSingleThreadScheduledExecutor();
 private TextView output; private Button button;
 @Override public void onCreate(Bundle b){
 super.onCreate(b);
 ScrollView scroll=new ScrollView(this); LinearLayout layout=new LinearLayout(this);
 layout.setOrientation(1); layout.setPadding(32,38,32,38); layout.setGravity(Gravity.CENTER_HORIZONTAL);
 TextView title=new TextView(this); title.setText("Delphi Health Bridge 0.1"); title.setTextSize(18); title.setGravity(Gravity.CENTER); layout.addView(title);
 button=new Button(this); button.setText("Testar leitura"); layout.addView(button);
 output=new TextView(this); output.setTextSize(12); output.setTextIsSelectable(true); layout.addView(output);
 scroll.addView(layout); setContentView(scroll); button.setOnClickListener(v->test()); test();
 }
 private void test(){button.setEnabled(false); output.setText("Consultando..."); worker.execute(()->{
 StringBuilder report=new StringBuilder();
 report.append("Permissão READ: ").append(checkSelfPermission(PERM)==PackageManager.PERMISSION_GRANTED?"concedida":"negada").append("\n");
 report.append("Provedor: ").append(getPackageManager().resolveContentProvider(AUTH,0)!=null?"encontrado":"não visível").append("\n");
 for(String path:new String[]{"/stress",""}){
 report.append("\nURI: ").append(path.isEmpty()?"/":path).append("\n");
 CancellationSignal signal=new CancellationSignal();
 ScheduledFuture<?> deadline=timer.schedule(signal::cancel,10,TimeUnit.SECONDS);
 try(Cursor c=getContentResolver().query(Uri.parse("content://"+AUTH+path),null,null,null,null,signal)){
 if(c==null){report.append("Cursor nulo\n");continue;}
 report.append("Colunas: ").append(String.join(", ",c.getColumnNames())).append("\n");
 if(c.moveToFirst()){
 report.append("Registro disponível\n");
 if(path.equals("/stress")) for(int i=0;i<c.getColumnCount();i++){
 String name=c.getColumnName(i); String lower=name.toLowerCase(java.util.Locale.ROOT);
 if(lower.contains("stress")||lower.equals("value")||lower.equals("level")) {
 if(c.getType(i)==Cursor.FIELD_TYPE_INTEGER||c.getType(i)==Cursor.FIELD_TYPE_FLOAT)report.append(name).append(": ").append(c.getString(i)).append("\n");
 }
 }
 }else report.append("Sem registros\n");
 }catch(Exception e){report.append(e.getClass().getSimpleName()).append(": ").append(e.getMessage()).append("\n");}
 finally{deadline.cancel(false);}
 }
 runOnUiThread(()->{if(!isFinishing()){output.setText(report.toString());button.setEnabled(true);}});
 });}
 @Override protected void onDestroy(){worker.shutdownNow();timer.shutdownNow();super.onDestroy();}
}