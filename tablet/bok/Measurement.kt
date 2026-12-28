package pl.tb216.tablet

import android.app.*
import android.content.Intent
import android.os.PowerManager

// Foreground lifetime matches the GATT session. Never restart without the UI.
class Measurement : Service() {
 private var cpu: PowerManager.WakeLock?=null
 override fun onBind(intent:Intent?)=null
 override fun onCreate(){
  super.onCreate()
  val channel="tb216_ble"
  getSystemService(NotificationManager::class.java).createNotificationChannel(
   NotificationChannel(channel,"Pomiar Bluetooth",NotificationManager.IMPORTANCE_LOW))
  val open=PendingIntent.getActivity(this,0,Intent(this,MainActivity::class.java)
   .addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP or Intent.FLAG_ACTIVITY_CLEAR_TOP),PendingIntent.FLAG_IMMUTABLE)
  startForeground(216,Notification.Builder(this,channel)
   .setSmallIcon(android.R.drawable.stat_notify_sync)
   .setContentTitle("TB216 · Bluetooth")
   .setContentText("Wróć do pomiaru. Przycisk Rozłącz kończy sesję.")
   .setOngoing(true).setContentIntent(open).build())
  cpu=getSystemService(PowerManager::class.java).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK,"TB216:BLE").apply{acquire()}
 }
 override fun onStartCommand(intent:Intent?,flags:Int,id:Int)=START_NOT_STICKY
 override fun onDestroy(){
  cpu?.let{if(it.isHeld)it.release()}
  super.onDestroy()
 }
}
