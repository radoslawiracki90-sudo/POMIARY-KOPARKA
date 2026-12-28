"""Generate an independent Android variant from the unchanged 4.9.16 asset."""
from pathlib import Path
import sys
s=Path('assets/index.html').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('4.9.16 • Bluetooth','4.9.18 • Bluetooth')
sub('function hxReset()',Path('bok.js').read_text()+'\nfunction hxReset()')
sub("const ready=!!(fresh&&ok&&offset&&!zeroing)","""const side=sideHX()
 const blocked=side&&sideAngle===null
 const ready=!!(fresh&&ok&&offset&&!zeroing&&!blocked)
 $('hxFig').style.opacity=side&&!ready?'0.18':'1'""")
sub("const d=ready?sg*wrap(a[i]-offset[i]):0", "const d=ready?(side?sg*wrap(sideAngle-offset[0]):sg*wrap(a[i]-offset[i])):0")
sub("$('hxStart').disabled=!fresh", "$('hxStart').disabled=blocked||!fresh")
sub("!ok?'Wpisz dodatnie H i X w centymetrach.':zeroing?", "blocked?reason:!ok?'Wpisz dodatnie H i X w centymetrach.':zeroing?")
sub("$('hxAxis').textContent='Oś '","$('hxAxis').textContent=side?'Płaski tył do boku wysięgnika, niebieski na zewnątrz, USB w prawo. Łyżka po lewej → odwróć znak X w Opcjach. Przy podnoszeniu wysokość musi rosnąć.':'Oś '")
sub("if(zeroing&&zeroing.last!==count){","if(sideHX()){controls();return}\n if(zeroing&&zeroing.last!==count){")
sub("$('tare').onclick=()=>{if(a){","""$('tare').onclick=()=>{
 if(sideHX()){
  if(a&&performance.now()-last<750&&sideAngle!==null&&num('hxH')>0&&num('hxX')>0){
   offset=[sideAngle,0,0];zeroing=null;limit=false
   if(desk()){display489=null;zero=0;$('goal').value=0}
   controls()
  }
  return
 }
 if(a){""")
sub("a=[14,16,18].map", "if(sideHX())sampleSide(performance.now(),acc,rawGyro);a=[14,16,18].map")
sub("$('mount').onchange=()=>{stopDrive();","$('mount').onchange=()=>{edgeSamples=[];sideAngle=preview=null;stopDrive();")
sub('function invalidate(){','function invalidate(){edgeSamples=[];sideAngle=preview=null;')
sub('body.hxm #app{','body.hxm #clear489{display:none!important}body.hxm #app{')
sub("const i=$('axis489').selectedIndex\n const d=offset&&fresh?wrap(a[i]-offset[i])","const d=offset&&fresh&&preview!==null?wrap(preview-offset[0])")
sub('const ready=!!(fresh&&ok&&offset&&!zeroing&&Math.abs(d)','const ready=!!(preview!==null&&fresh&&ok&&offset&&!zeroing&&Math.abs(d)')
sub("$('flat489').disabled=!fresh","$('flat489').disabled=sideAngle===null||!fresh")
sub("!fresh?'Połącz czujnik':zeroing?", "!fresh?'Połącz czujnik':preview===null||(!offset&&sideAngle===null)?reason:zeroing?")
s=s.replace('Ustaw zero na płasko','Ustaw zero na boku')
sub('const z=fresh&&offset&&!zeroing?readYaw()*($(\'signZ\').checked?1:-1):0','const z=0')
sub("const side=fresh&&offset&&!zeroing?wrap(a[1-i]-offset[1-i])*($('signY').checked?-1:1):0","const side=0")
sub('body.hxm #app{','body.desk #axis489,body.desk #quickZ,body.desk #yawBox{display:none!important}body.hxm #app{')
sub('class="explain"><button id="quickZ"','class="explain"><span>Niebieski do Ciebie<br>USB w prawo →</span><button id="quickZ"')
sub('<div><b id="wallZ"', '<div hidden><b id="wallZ"')
sub(" $('imuStatus').textContent=live?", " $('imuStatus').textContent=desk()?'IMU · BOK':live?")

sub("sideAngle!==null&&num('hxH')>0&&num('hxX')>0","sideAngle!==null&&(desk()||(num('hxH')>0&&num('hxX')>0))")
sub("const stale=(mode()==='mix'||desk())&&anchor?(!live?", "const stale=(mode()==='mix'||desk())&&anchor?(live&&desk()&&preview===null?reason:!live?")
sub("const t=ready?Math.max(-1,Math.min(1,h/L)):0","if(offset&&!ready)return\n const t=ready?Math.max(-1,Math.min(1,h/L)):0")
sub("if(!a||!offset||zeroing)$('rangeWarn').hidden=true","if(sideHX()||!a||!offset||zeroing)$('rangeWarn').hidden=true")
sub("$('rangeWarn').textContent='Przed pomiarem ustaw Zero IMU'", "$('rangeWarn').textContent=desk()?(sideAngle===null?reason:'Ustaw zero na boku'):'Przed pomiarem ustaw Zero IMU'")
sub("!ready?'Poza zakresem':Math.abs(h)", "!ready?'Poza zakresem':sideAngle===null?'Ruch · podgląd':Math.abs(h)")
sub("const z=0\n const side=0", """$('flat489').textContent=!fresh?'Połącz czujnik':sideAngle===null?'Poczekaj…':offset?'✓ Zero ustawione · ponów':'Ustaw zero na boku'
 const z=0
 const side=0""")
sub("$('tare').disabled=!live", "$('tare').disabled=!live||(sideHX()&&sideAngle===null)")
sub("if(offset&&!ready)return", "$('rod489').ownerSVGElement.style.opacity=ready?'1':'.25';if(offset&&!ready)return")
sub("if(desk()&&a&&performance.now()-last>=1000&&offset)", "if(desk()&&a&&performance.now()-last>=1000)")
sub("a&&performance.now()-last<750&&sideAngle", "a&&performance.now()-last<1000&&sideAngle")
Path(sys.argv[1]).write_text(s)
