 private val savedSensor by lazy {getSharedPreferences("sensor",MODE_PRIVATE)}
 private var fast=false
 private var remembered=false
 private fun connectSensor(device:BluetoothDevice,label:String){
  endScan()
  selected=label
  remembered=false
  startForegroundService(Intent(this,Measurement::class.java))
  gatt=device.connectGatt(this,false,callback,BluetoothDevice.TRANSPORT_LE)
  if(gatt==null)fail("Nie można połączyć BLE")
  else handler.postDelayed(timeout,if(fast)5500L else 18000L)
 }
 private fun searchSensor(){
  val bt=adapter
  if(bt==null||!bt.isEnabled)return fail("Włącz Bluetooth na tablecie.")
  val address=savedSensor.getString("address",null)
  if(address==null||!BluetoothAdapter.checkBluetoothAddress(address))return startScan()
  val label=savedSensor.getString("label",null)?:"WT · $address"
  fast=true
  emit("reconnecting",label)
  connectSensor(bt.getRemoteDevice(address),label)
 }
 private fun fallback(){
  fast=false
  handler.removeCallbacks(timeout)
  val old=gatt
  gatt=null;input=null;writer=null
  runCatching{old?.disconnect()};runCatching{old?.close()}
  stopService(Intent(this,Measurement::class.java))
  emit("scanning",true)
  safe{startScan()}
 }
