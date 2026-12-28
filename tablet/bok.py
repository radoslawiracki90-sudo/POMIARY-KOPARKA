"""Generate the side mount APK from the reference 4.9.16 asset."""
from pathlib import Path
import sys
s=Path('assets/index.html').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('4.9.16 • Bluetooth','4.9.27 • Bluetooth')
sub('function hxReset()',Path('bok.js').read_text()+'\nfunction hxReset()')
sub('a=[14,16,18].map(i=>f.getInt16(i,true)*180/32768);',
    'sensorAngles=[14,16,18].map(i=>f.getInt16(i,true)*180/32768);a=mappedAngles();')
sub("$('mount').onchange=()=>{stopDrive();","$('mount').onchange=()=>{if(a&&sensorAngles)a=mappedAngles();stopDrive();")
sub("const i=$('axis489').selectedIndex","const i=0")
sub('body.hxm #app{','body.desk #axis489,body.hxm #clear489{display:none!important}body.hxm #app{')
s=s.replace('Ustaw zero na płasko','Ustaw zero na boku')
sub("if(!a||!offset||zeroing)$('rangeWarn').hidden=true","if(desk()||!a||!offset||zeroing)$('rangeWarn').hidden=true")
sub("$('flat489').disabled=!fresh||!ok||!!zeroing", """$('flat489').disabled=!fresh||!ok||!!zeroing
 $('flat489').textContent=zeroing?'Zerowanie…':offset?'✓ Zero ustawione · ponów':'Ustaw zero na boku'""")
sub("if(useGyro&&(spin===null", "if(((desk()||hx())&&Math.abs(a[1])>20)||useGyro&&(spin===null")
sub('<option value="desk" selected>Biurko</option><option value="hx">','<option value="desk">Biurko</option><option value="hx" selected>')
sub('id="hxH" inputmode','id="hxH" value="56.5" inputmode')
sub('id="hxX" inputmode','id="hxX" value="121" inputmode')
sub("const i=$('swapXY').checked?1:0,sg=$('signX').checked?-1:1","const i=0,sg=-1")
sub("if(!hx())return\n const H=", "if(!hx()){liveHX(null);return}\n const H=")
sub("const ready=!!(fresh&&ok&&offset&&!zeroing)", """const moving=Math.hypot(...rawGyro)>2||spin===null
 const invalid=Math.abs(a?.[1]||0)>20||Math.abs(Math.hypot(...rawAcc)-1)>.38
 const ready=!!(fresh&&ok&&offset&&!zeroing&&!invalid)
 $('hxFig').style.opacity=ready?'1':'.18'""")
sub("const d=ready?sg*wrap(a[i]-offset[i]):0,t=", "const d=liveHX(ready?(restAngleHX??sg*wrap(a[i]-offset[i])):null),t=")
sub("!ok?'Wpisz dodatnie H i X w centymetrach.':zeroing?", "!ok?'Wpisz dodatnie H i X w centymetrach.':invalid?'Sprawdź montaż boczny lub drgania.':zeroing?")
sub("'Pomiar aktywny · odczytaj po zatrzymaniu'", "moving?'Ruch · podgląd wysokości':'Pomiar aktywny · sprawdź po zatrzymaniu'")
sub("$('hxStart').disabled=!fresh", "$('hxStart').disabled=moving||invalid||!fresh")
sub(next(line for line in s.splitlines() if "$('hxAxis').textContent=" in line),
    " $('hxAxis').textContent='Bok · USB w prawo · podnoszenie na plus. Przed próbą sprawdź H i X.'")
s=s.replace('połóż płasko','wróć do poziomu').replace('przytrzymaj płasko','przytrzymaj poziomo')
sub("v=id=>+$(id).value","v=id=>window.hxPose?.[id]??+$(id).value")
sub("let i=r=>+On(r).value*Kl","let i=r=>(window.hxPose?.[r]??+On(r).value)*Kl")
sub("if(a&&sensorAngles)a=mappedAngles();", "leaveHX();if(a&&sensorAngles)a=mappedAngles();")
sub("const cm=n=>ready", "reportHX(ready);poseHX(H,X,G,d,ready,correction)\n const cm=n=>ready")
sub("show('depth',depth)", "show('depth',window.hxPose?-depth:depth)")
sub("$('imuStatus').textContent=live?", "$('sim490').textContent=hx()?'Wysokość · cm':desk()?'Model · SIM':'Głębokość · SIM';$('imuStatus').textContent=hx()?'1 IMU':live?")
sub(".hxm #app>main,", "")
sub('<div id="hx485">', '''<style>
body.hxm #app{display:grid;grid-template-rows:auto auto minmax(390px,1fr);height:100dvh;min-height:570px}
body.hxm #hx485{margin:0;max-width:none;grid-template-columns:1fr 1.15fr;gap:8px}
#hx485 article{display:grid;align-items:center;padding:9px 14px;gap:3px 14px;grid-template-columns:1fr 1.15fr}
#hx485 svg,#hx485 article p,#hx485 article:nth-child(2) h3,#hx485 article:first-child .hgrid:last-child{display:none}
#hx485 h3{margin:0;font: bold 13px Arial;color:#afcedb}
#hx485 strong{font-size:clamp(34px,4vw,60px);grid-column:1;white-space:nowrap}
#hx485 article:first-child .hgrid{grid-row:1/3;grid-column:2}
#hx485 article:nth-child(2){grid-template-columns:2fr 1fr 1.5fr;gap:3px 10px}
#hx485 .hgrid{gap:9px}
#hx485 label,#hx485 .hgrid>div{font:12px Arial}
#hx485 input{margin:3px 0;padding:5px;font-size:17px}
#hx485 button{height:45px;font-size:14px}
#hx485 #hxNote{grid-column:1/-1;margin:0;font-size:13px}
.hxm.hxWait .gauge,.hxm.hxWait #fine{visibility:hidden}
.hxm.hxWait #pit{opacity:.55}
@media (orientation:landscape) and (min-width:761px){body.hxm main{grid-template-columns:48fr 31fr 21fr}}
@media (orientation:portrait),(max-width:760px){body.hxm #app{height:auto;grid-template-rows:auto auto auto}body.hxm #hx485{grid-template-columns:1fr}}
</style><div id="hx485">''')
sub('Docelowa głębokość [cm]','Cel [cm]')
sub('Zasięg od sworznia A','Zasięg [cm]')
sub("'Oprzyj ostrze o ziemię i ustaw zero.'","'Sprawdź H i X. Oprzyj ostrze o ziemię i ustaw zero.'")
sub("'Pomiar aktywny · sprawdź po zatrzymaniu'", "'Tylko wysięgnik · pomiar testowy'")
sub("const loc=50-M.tip.y/5,goalLoc=50+(v('goal')+zero)/5", "const loc=50+(window.hxPose?depth:-M.tip.y)/5,goalLoc=50+(v('goal')+(window.hxPose?0:zero))/5")
sub("const n=i*50-250-zero","const n=window.hxPose?250-i*50:i*50-250-zero")
sub("function invalidate(){buf=[];", "function invalidate(){clearHX();sensorAngles=null;buf=[];")
sub("leaveHX();if(a&&sensorAngles)", "leaveHX();clearHX();if(a&&sensorAngles)")
sub("function hxReset(){if(hx()){offset=zeroing=null;", "function hxReset(){if(hx()){clearHX();")
sub("$('hxStart').onclick=()=>{if(a&&performance.now()-last<750)$('tare').click()}", """$('hxStart').onclick=()=>{
 if(!hx()||!a||performance.now()-last>=750||$('hxStart').disabled)return
 clearHX();zeroing={start:performance.now(),values:[]};controls()
}""")
sub("$('tare').onclick=()=>{if(a){","$('tare').onclick=()=>{if(hx())return;if(a){")
sub("if(zeroing&&zeroing.last!==count){","if(hx()){controls();return}\n if(zeroing&&zeroing.last!==count){")
sub("count++;receive();","count++;if(hx())trackHX();receive();")
sub("if((desk()||hx())&&a&&performance.now()-last>1000)offset=zeroing=null;", "if(hx()&&a&&performance.now()-last>=1000)clearHX();else if(desk()&&a&&performance.now()-last>1000)offset=zeroing=null;")
sub("if(hx()&&a&&performance.now()-last>=1000){offset=zeroing=null;hxPaint()}","if(hx()&&a&&performance.now()-last>=1000){clearHX();hxPaint()}")
sub('if(id!==ticket||!socket)return',"""if(id!==ticket||!socket)return
 if(event.raw&&event.stamp!=null&&hx()){
  if(Tablet.elapsed()-event.stamp>500)return
  if(nativeStamp!==null&&event.stamp-nativeStamp>=1000){invalidate();controls()}
  nativeStamp=event.stamp
 }""")
sub('function openBridge(){',"""let nativeStamp=null
document.addEventListener('visibilitychange',()=>{
 if(!hx())return
 if(document.hidden){zeroing=null;return}
 if(nativeStamp!==null&&Tablet.elapsed()-nativeStamp>=1000){invalidate();controls()}
 hxPaint()
})
function openBridge(){nativeStamp=null;""")
sub('<div id="hxNote" role="status"></div>', """<div id="hxNote" role="status"></div>
<div style="grid-column:1/-1;display:flex;align-items:center;justify-content:space-between"><span id="hxDiag" style="font-size:13px"></span><button type="button" style="padding:5px 12px;font-size:15px" id="hxPhoto">Powrót do zera</button></div>""")
sub('<body>',"""<body><dialog id="hxSheet" style="width:91vw;max-width:1060px;background:#0b1c38;color:white;border:2px solid #4388b6;border-radius:16px;padding:2vw;font: bold clamp(16px,2.4vw,30px) Arial">
<button type="button" style="float:right;padding:10px 24px" id="hxClose">Zamknij</button>TB216 · Powrót do zera
<div id="hxInfo" style="color:#67efe1;font-size:.73em;margin:12px 0"></div>
<table style="width:100%;text-align:right;font:inherit;font-variant-numeric:tabular-nums"><thead style="color:#b4d4ff;font-size:.7em"><tr><th>Od 5 cm</th><th>IMU °</th><th>IMU cm</th><th>Wynik cm</th><th>g 3D °</th><th>Żyro °/s</th><th>Próbki</th></tr></thead><tbody id="hxTable"></tbody></table>
<div style="font-size:.62em;color:#aecbea;margin-top:12px">Średnie z 1 s · g 3D bez znaku · żyroskop RMS · czas od zejścia poniżej 5 cm według IMU</div></dialog>""")
sub("'Zerowanie… Nie ruszaj wysięgnikiem.'", "'Ustalanie zera · trzymaj nieruchomo przez 3 s'")
sub("!offset?'Sprawdź H i X. Oprzyj ostrze o ziemię i ustaw zero.'","!offset?(hxMessage||'Sprawdź H i X. Oprzyj ostrze o ziemię i ustaw zero.')")
sub('<div id="yawBox"', '''<button type="button" id="saveHX" disabled>Zapisz CSV H/X</button><small id="saveHXInfo">Po próbie · zapis może rozłączyć BLE. Plik TB216-obrot-Z.csv</small><div id="yawBox"''')
sub('body.hxm #app{display:block', 'body:not(.hxm) #saveHX,body:not(.hxm) #saveHXInfo{display:none}body.hxm #app{display:block')
sub("if(hx())trackHX();","if(hx()){trackHX();logHX()}")
sub("function openBridge(){","function openBridge(){hxSession++;")
sub(" const list=$('deviceList')", """ let found=[],all=false,finished=false,previous=''
 const list=$('deviceList')""")
i=s.index('  if(msg.devices){')
j=s.index('  if(msg.connected){dev=',i)
s=s[:i]+Path('bok/picker.js').read_text()+s[j:]
sub("if(msg.connected){dev=", "if(msg.connected){phase='live';if($('pickBle').open)$('pickBle').close();dev=")
sub('count++;if(hx()){trackHX();logHX()}', 'count++;if(count===1&&socket)Tablet.remember?.(ticket);if(hx()){trackHX();logHX()}')
# The picker is parsed after the reference page registers its general close handlers.
sub("$('pickBle').onclose=", """$('pickBle').querySelector('.close').onclick=()=>$('pickBle').close()
$('pickBle').onclose=""")
sub('<body>', '<body>'+Path('bok/report.html').read_text())
sub('id="hxPhoto">Powrót do zera</button>', 'id="hxPhoto">Powrót do zera</button><button id="hxReport" type="button">Raport z testu</button>')
sub('function hxReset()',Path('bok/report.js').read_text()+'\nfunction hxReset()')
sub('function clearHX(){',"function clearHX(){fieldTestHX.reset();$('hxReport').textContent='Raport z testu'")
sub("note('Zero H/X zapisane.')","fieldTestHX.start();note('Zero H/X zapisane.')")
sub('trackHX();logHX()', 'trackHX();logHX();fieldTestHX.capture()')
sub("const h=ready?X*Math.sin(t)+H*(1-Math.cos(t)):0,r=", """const correction=ready?fieldTestHX.adjustment():0
 const h=ready?X*Math.sin(t)+H*(1-Math.cos(t))+correction:0,r=""")
Path(sys.argv[1]).write_text(s)
