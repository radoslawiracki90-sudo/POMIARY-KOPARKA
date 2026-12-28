"""Generate an independent Android variant from the unchanged 4.9.16 asset."""
from pathlib import Path
import sys
s=Path('assets/index.html').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('4.9.16 • Bluetooth','4.9.17 • Bluetooth')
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
   offset=[sideAngle,0,0];zeroing=null;controls()
  }
  return
 }
 if(a){""")
sub("a=[14,16,18].map", "if(sideHX())sampleSide(performance.now(),acc,rawGyro);a=[14,16,18].map")
sub("$('mount').onchange=()=>{stopDrive();","$('mount').onchange=()=>{edgeSamples=[];sideAngle=null;stopDrive();")
sub('function invalidate(){','function invalidate(){edgeSamples=[];sideAngle=null;')
sub('body.hxm #app{','body.hxm #clear489{display:none!important}body.hxm #app{')
sub("const i=$('axis489').selectedIndex\n const d=offset&&fresh?wrap(a[i]-offset[i])","const d=offset&&fresh&&sideAngle!==null?wrap(sideAngle-offset[0])")
sub('const ready=!!(fresh&&ok&&offset&&!zeroing&&Math.abs(d)','const ready=!!(sideAngle!==null&&fresh&&ok&&offset&&!zeroing&&Math.abs(d)')
sub("$('flat489').disabled=!fresh","$('flat489').disabled=sideAngle===null||!fresh")
sub("!fresh?'Połącz czujnik':zeroing?", "!fresh?'Połącz czujnik':sideAngle===null?reason:zeroing?")
s=s.replace('Ustaw zero na płasko','Ustaw zero na boku')
sub('const z=fresh&&offset&&!zeroing?readYaw()*($(\'signZ\').checked?1:-1):0','const z=0')
sub("const side=fresh&&offset&&!zeroing?wrap(a[1-i]-offset[1-i])*($('signY').checked?-1:1):0","const side=0")
sub('body.hxm #app{','body.desk #axis489,body.desk #quickZ,body.desk #yawBox{display:none!important}body.hxm #app{')
sub('class="explain"><button id="quickZ"','class="explain"><span>Niebieski do Ciebie<br>USB w prawo →</span><button id="quickZ"')
sub('<div><b id="wallZ"', '<div hidden><b id="wallZ"')
sub(" $('imuStatus').textContent=live?", " $('imuStatus').textContent=desk()?'IMU · BOK':live?")
sub("if(sideHX()){controls();return}","if(sideHX()){controls();return}")
sub("sideAngle!==null&&num('hxH')>0&&num('hxX')>0","sideAngle!==null&&(desk()||(num('hxH')>0&&num('hxX')>0))")
sub("const stale=(mode()==='mix'||desk())&&anchor?(!live?", "const stale=(mode()==='mix'||desk())&&anchor?(live&&desk()&&sideAngle===null?reason:!live?")
sub("const t=ready?Math.max(-1,Math.min(1,h/L)):0","if(offset&&!ready)return\n const t=ready?Math.max(-1,Math.min(1,h/L)):0")
Path(sys.argv[1]).write_text(s)
