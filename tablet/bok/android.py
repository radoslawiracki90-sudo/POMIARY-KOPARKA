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
s=s.replace('endScan();selected=', '''startForegroundService(Intent(this@MainActivity,Measurement::class.java))
    endScan();selected=''')
s=s.replace('override fun onCharacteristicChanged(g:BluetoothGatt,c:BluetoothGattCharacteristic,value:ByteArray)=dispatch(g){','''override fun onCharacteristicChanged(g:BluetoothGatt,c:BluetoothGattCharacteristic,value:ByteArray){
   val received=SystemClock.elapsedRealtime()
   dispatch(g){
    if(SystemClock.elapsedRealtime()-received>500)return@dispatch''')
s=s.replace('emit("raw",Base64.encodeToString(value,Base64.NO_WRAP))','''val bytes=Base64.encodeToString(value,Base64.NO_WRAP)
    web.evaluateJavascript("window.bleEvent && window.bleEvent($session,{raw:'$bytes',stamp:$received})",null)
    }''')
s=s.replace('@JavascriptInterface fun full()', '''@JavascriptInterface fun elapsed():Long=SystemClock.elapsedRealtime()
  @JavascriptInterface fun full()''')
(out/'MainActivity.kt').write_text(s)
