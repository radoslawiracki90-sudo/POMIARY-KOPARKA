"""Generate Bok-only native changes without touching the 4.9.16 build."""
from pathlib import Path
import sys
out=Path(sys.argv[1])
m=out/'AndroidManifest.xml'
s=m.read_text().replace('<application ','''<uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_CONNECTED_DEVICE"/>
    <uses-permission android:name="android.permission.WAKE_LOCK"/>
    <application ''').replace('<activity ','''<service android:name="pl.tb216.tablet.Measurement" android:exported="false" android:stopWithTask="true" android:foregroundServiceType="connectedDevice"/>
        <activity ''')
m.write_text(s)
s=Path('MainActivity.kt').read_text()
s=s[:s.index(' override fun onStop()')]+s[s.index(' override fun onDestroy()'):]
s=s.replace('session=-1\n  handler','session=-1\n  stopService(Intent(this,Measurement::class.java))\n  handler')
s=s.replace('override fun onCharacteristicChanged(g:BluetoothGatt,c:BluetoothGattCharacteristic,value:ByteArray)=dispatch(g){','''override fun onCharacteristicChanged(g:BluetoothGatt,c:BluetoothGattCharacteristic,value:ByteArray){
   val received=SystemClock.elapsedRealtime()
   dispatch(g){
    if(SystemClock.elapsedRealtime()-received>500)return@dispatch''')
s=s.replace('emit("raw",Base64.encodeToString(value,Base64.NO_WRAP))','''val bytes=Base64.encodeToString(value,Base64.NO_WRAP)
    web.evaluateJavascript("window.bleEvent && window.bleEvent($session,{raw:'$bytes',stamp:$received})",null)
    }''')
s=s.replace('@JavascriptInterface fun full()', '''@JavascriptInterface fun elapsed():Long=SystemClock.elapsedRealtime()
  @JavascriptInterface fun full()''')
def replace(old,new):
 global s
 assert s.count(old)==1,old
 s=s.replace(old,new)
i=s.index('    endScan();selected=')
j=s.index('   }',i)
s=s[:i]+'''    connectSensor(devices[index],names[index])
'''+s[j:]
replace(' private fun bars()',Path('bok/reconnect.kt.inc').read_text()+' private fun bars()')
replace('session=-1\n  stopService','session=-1;fast=false;input=null\n  stopService')
replace('fail(msg:String){emit','fail(msg:String){if(fast)return fallback();emit')
replace('91) else startScan()', '91) else searchSensor()')
replace('==0})startScan()', '==0})searchSensor()')
replace('  @JavascriptInterface fun search', '''  @JavascriptInterface fun scanInstead(id:Int){runOnUiThread{if(id==session&&fast)fallback()}}
  @JavascriptInterface fun remember(id:Int){runOnUiThread{
   if(session==id&&!remembered)gatt?.let{g->safe{
    savedSensor.edit().putString("address",g.device.address).putString("label",selected).apply()
    remembered=true
   }}
  }}
  @JavascriptInterface fun search''')
replace('if(scan!==this||devices.contains(r.device))return','if(scan!==this)return')
replace('     devices.add(r.device);names.add(name+" · "+r.device.address)', '''     val label=name+" · "+r.device.address
     val i=devices.indexOf(r.device)
     if(i<0){devices.add(r.device);names.add(label)}
     else{
      if(r.scanRecord?.deviceName==null||names[i]==label)return@safe
      names[i]=label
     }''')
replace('scanner.startScan(cb)','scanner.startScan(null,ScanSettings.Builder().setScanMode(ScanSettings.SCAN_MODE_LOW_LATENCY).build(),cb)')
replace('endScan();emit("devices",JSONArray(names))','endScan();emit("devices",JSONArray(names));emit("finished",true)')
replace('else emit("connected",selected)','else {fast=false;handler.removeCallbacks(timeout);handler.postDelayed(timeout,8000);emit("connected",selected)}')
(out/'MainActivity.kt').write_text(s)
