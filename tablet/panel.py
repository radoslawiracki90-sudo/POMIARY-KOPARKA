from pathlib import Path
s=Path('../panel/TB216-BLE-4.9.16.html').read_text()
def sub(start,end,repl):
 global s
 i=s.index(start);j=s.index(end,i);s=s[:i]+repl+s[j:]
sub("$('full').onclick=", "\n","$('full').onclick=()=>Tablet.full()")
sub(" const link=document.createElement('a')\n link.href=URL.createObjectURL", "\n}", " Tablet.save('\\ufeff'+csv)")
sub("const bridgeURL=location.hostname","let socket=null","""const bridgeURL=true
window.bleEvent=(id,event)=>{
 if(id!==ticket||!socket)return
 const data=event.raw?Uint8Array.from(atob(event.raw),c=>c.charCodeAt(0)).buffer:JSON.stringify(event)
 socket.onmessage({data})
}
""")
s=s.replace('const ws=socket=new WebSocket(bridgeURL)','const ws=socket={send:index=>Tablet.choose(id,+index),close:()=>Tablet.stop(id)};Tablet.search(id)').replace("msg.devices.forEach", "if(!msg.devices.length)list.textContent='Nie znaleziono czujnika. Włącz Bluetooth i odłącz WitMotion. Na Androidzie 8–11 włącz też lokalizację.';msg.devices.forEach")
s=s.replace("if(msg.connected){phase='live';","if(msg.connected){dev=Object.assign(new EventTarget(),{name:msg.connected});phase='live';battery();pollBat(id,{properties:{},writeValue:()=>Tablet.power(id)},null);")
sub(" if(bridgeURL){openBridge();return}if(!supported)", "setInterval(()=>{if(!demo&&a&&performance.now()", " openBridge()\n};\n")
s=s.replace('Wybierz czujnik • Windows','Wybierz czujnik • Android').replace('odłącz telefon','zamknij WitMotion')
Path('assets/index.html').write_text(s)
s=s.replace('de.onpointerdown=i=>{','de.onpointerdown=i=>{if(ei.size>=2)return;')
s=s.replace('if(ei.set(i.pointerId,i),kr===i.pointerId){let n=(rn.right-rn.left)/de.clientWidth;', '''ei.set(i.pointerId,i);
if(ei.size===2||kr===i.pointerId){
 let n=(rn.right-rn.left)/de.clientWidth;
 if(ei.size===2){n*=.5;if(e>8&&$l()>8)ah($l()/e)}
''')
s=s.replace('de.onlostpointercapture=',"window.addEventListener('blur',()=>{ei.clear();kr=null});de.onlostpointercapture=")
s=s.replace('Utracono połączenie z programem Windows.','Utracono połączenie Bluetooth.')
Path('assets/index.html').write_text(s)
