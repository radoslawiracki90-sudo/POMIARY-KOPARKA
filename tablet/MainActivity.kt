@file:Suppress("DEPRECATION")
package pl.tb216.tablet
import android.app.Activity
import android.bluetooth.*
import android.bluetooth.le.*
import android.content.Intent
import android.os.*
import android.view.*
import android.webkit.*
import android.widget.Toast
import android.util.Base64
import org.json.*
import java.util.UUID

class MainActivity: Activity() {
 private lateinit var web: WebView
 private val handler=Handler(Looper.getMainLooper())
 private var session=-1
 private var scan:ScanCallback?=null
 private val devices=mutableListOf<BluetoothDevice>()
 private val names=mutableListOf<String>()
 private var gatt:BluetoothGatt?=null
 private var writer:BluetoothGattCharacteristic?=null
 private var selected=""
 private var csv:String?=null
 private var immersive=true
 private val adapter get()=getSystemService(BluetoothManager::class.java)?.adapter
 private val perms get()=if(Build.VERSION.SDK_INT>=31) arrayOf("android.permission.BLUETOOTH_SCAN","android.permission.BLUETOOTH_CONNECT") else arrayOf("android.permission.ACCESS_FINE_LOCATION")
 private fun bars(){
  window.decorView.systemUiVisibility=if(immersive) 5894 else 0
 }
 override fun onCreate(state:Bundle?){
  super.onCreate(state)
  window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
  web=WebView(this)
  setContentView(web)
  web.setBackgroundColor(0xff08141b.toInt())
  web.settings.apply{
   javaScriptEnabled=true
   domStorageEnabled=true
   allowFileAccess=false
   allowContentAccess=false
   blockNetworkLoads=true
   useWideViewPort=true
  }
  web.webViewClient=object:WebViewClient(){
   override fun shouldOverrideUrlLoading(v:WebView,r:WebResourceRequest)=true
  }
  web.webChromeClient=WebChromeClient()
  web.addJavascriptInterface(Bridge(),"Tablet")
  web.loadDataWithBaseURL("https://tb216.invalid/",assets.open("index.html").bufferedReader().use{it.readText()},"text/html","UTF-8",null)
  bars()
 }
 override fun onWindowFocusChanged(f:Boolean){super.onWindowFocusChanged(f);if(f)bars()}
 private fun emit(k:String,v:Any){
  if(session>=0) web.evaluateJavascript("window.bleEvent && window.bleEvent($session,"+JSONObject().put(k,v).toString()+")",null)
 }
 private fun endScan(){
  scan?.let{runCatching{adapter?.bluetoothLeScanner?.stopScan(it)}}
  scan=null
 }
 private fun close(){
  session=-1
  handler.removeCallbacksAndMessages(null)
  endScan()
  val old=gatt;gatt=null;writer=null
  runCatching{old?.disconnect()};runCatching{old?.close()}
 }
 private fun fail(msg:String){emit("error",msg);close();Toast.makeText(this,msg,Toast.LENGTH_LONG).show()}
 private fun safe(fn:()->Unit){try{fn()}catch(e:RuntimeException){fail("Sprawdź Bluetooth i uprawnienia • "+e.javaClass.simpleName)}}
 inner class Bridge{
  @JavascriptInterface fun full(){runOnUiThread{immersive=!immersive;bars()}}
  @JavascriptInterface fun search(id:Int){runOnUiThread{
   close();session=id
   safe{if(perms.any{checkSelfPermission(it)!=0})requestPermissions(perms,91) else startScan()}
  }}
  @JavascriptInterface fun choose(id:Int,index:Int){runOnUiThread{
   if(id==session&&gatt==null&&index in devices.indices)safe{
    endScan();selected=names[index]
    gatt=devices[index].connectGatt(this@MainActivity,false,callback,BluetoothDevice.TRANSPORT_LE)
    handler.postDelayed(timeout,18000)
   }
  }}
  @JavascriptInterface fun stop(id:Int){runOnUiThread{if(id==session)close()}}
  @JavascriptInterface fun power(id:Int){runOnUiThread{
   if(id==session)writer?.let{c->runCatching{
    c.writeType=if(c.properties and 4!=0)BluetoothGattCharacteristic.WRITE_TYPE_NO_RESPONSE else BluetoothGattCharacteristic.WRITE_TYPE_DEFAULT
    c.value=byteArrayOf(-1,-86,39,100,0)
    gatt?.writeCharacteristic(c)
   }}
  }}
  @JavascriptInterface fun save(data:String){runOnUiThread{
   csv=data
   startActivityForResult(Intent(Intent.ACTION_CREATE_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType("text/csv").putExtra(Intent.EXTRA_TITLE,"TB216-obrot-Z.csv"),92)
  }}
 }
 override fun onActivityResult(request:Int,result:Int,intent:Intent?){
  super.onActivityResult(request,result,intent)
  val text=csv?:return
  csv=null
  if(request==92&&result==RESULT_OK)intent?.data?.let{uri->
   runCatching{requireNotNull(contentResolver.openOutputStream(uri)).bufferedWriter().use{it.write(text)}}.onFailure{Toast.makeText(this,"Nie zapisano CSV",1).show()}
  }
 }
 override fun onRequestPermissionsResult(code:Int,p:Array<out String>,results:IntArray){
  super.onRequestPermissionsResult(code,p,results)
  if(code==91&&session>=0)safe{if(perms.all{checkSelfPermission(it)==0})startScan() else fail("Zezwól na wyszukiwanie urządzeń Bluetooth w ustawieniach aplikacji.")}
 }
 private fun startScan(){
  val scanner=adapter?.bluetoothLeScanner?:return fail("Włącz Bluetooth na tablecie.")
  devices.clear();names.clear()
  val cb=object:ScanCallback(){
   override fun onScanResult(type:Int,r:ScanResult){
    if(scan!==this||devices.contains(r.device))return
    safe{
     val name=r.scanRecord?.deviceName?:r.device.name?:"BLE"
     devices.add(r.device);names.add(name+" · "+r.device.address)
     emit("devices",JSONArray(names))
    }
   }
   override fun onScanFailed(code:Int){if(scan===this)fail("Błąd skanowania BLE $code")}
  }
  scan=cb
  scanner.startScan(cb)
  handler.postDelayed({if(scan===cb){endScan();emit("devices",JSONArray(names))}},12000)
 }
 private val timeout=Runnable{fail("Brak danych. Odłącz WitMotion i połącz ponownie.")}
 private fun dispatch(g:BluetoothGatt,fn:()->Unit){handler.post{if(gatt===g)safe(fn)}}
 private var input:BluetoothGattCharacteristic?=null
 private val callback=object:BluetoothGattCallback(){
  override fun onConnectionStateChange(g:BluetoothGatt,status:Int,state:Int)=dispatch(g){
   if(status!=0||state==0)fail("Rozłączono BLE • GATT $status")
   else if(state==2&&!g.discoverServices())fail("Brak usług BLE")
  }
  override fun onServicesDiscovered(g:BluetoothGatt,status:Int)=dispatch(g){
   val rank=listOf("ffe4","fff1","ffe1")
   val candidates=g.services.filter{it.uuid.toString().matches(Regex("0000(ffe5|fff0|ffe0)-0000-1000-8000-00805f9[ab]34fb"))}.flatMap{it.characteristics}.filter{it.properties and 48!=0}
   val c=candidates.filter{it.uuid.toString().substring(4,8) in rank}.minByOrNull{rank.indexOf(it.uuid.toString().substring(4,8))}?:candidates.singleOrNull()
   val d=c?.getDescriptor(UUID.fromString("00002902-0000-1000-8000-00805f9b34fb"))
   if(status!=0||c==null||d==null)fail("Brak kanału WitMotion. Wybierz WT901BLE67.")
   else{
    input=c
    writer=c.service.characteristics.firstOrNull{it.uuid.toString().startsWith("0000ffe9")&&it.properties and 12!=0}
    d.value=if(c.properties and 16!=0)BluetoothGattDescriptor.ENABLE_NOTIFICATION_VALUE else BluetoothGattDescriptor.ENABLE_INDICATION_VALUE
    if(!g.setCharacteristicNotification(c,true)||!g.writeDescriptor(d))fail("Nie można włączyć powiadomień BLE.")
   }
  }
  override fun onDescriptorWrite(g:BluetoothGatt,d:BluetoothGattDescriptor,status:Int)=dispatch(g){
   if(status!=0)fail("Błąd subskrypcji $status")else emit("connected",selected)
  }
  override fun onCharacteristicChanged(g:BluetoothGatt,c:BluetoothGattCharacteristic){
   onCharacteristicChanged(g,c,c.value?.copyOf()?:return)
  }
  override fun onCharacteristicChanged(g:BluetoothGatt,c:BluetoothGattCharacteristic,value:ByteArray)=dispatch(g){
   if(c==input){
    handler.removeCallbacks(timeout)
    emit("raw",Base64.encodeToString(value,Base64.NO_WRAP))
   }
  }
 }
 override fun onStop(){
  if(session>=0){emit("error","Aplikacja w tle. Połącz ponownie i wyzeruj.");close()}
  super.onStop()
 }
 override fun onDestroy(){close();web.destroy();super.onDestroy()}
}
