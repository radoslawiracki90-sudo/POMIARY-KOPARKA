"""Generate the side mount APK from the reference 4.9.16 asset."""
from pathlib import Path
import sys
s=Path('assets/index.html').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
sub('4.9.16 • Bluetooth','4.9.19 • Bluetooth')
sub('function hxReset()',Path('bok.js').read_text()+'\nfunction hxReset()')
sub('a=[14,16,18].map(i=>f.getInt16(i,true)*180/32768);',
    'sensorAngles=[14,16,18].map(i=>f.getInt16(i,true)*180/32768);a=mappedAngles();')
sub("$('mount').onchange=()=>{stopDrive();","$('mount').onchange=()=>{if(a&&sensorAngles)a=mappedAngles();stopDrive();")
sub("const i=$('axis489').selectedIndex","const i=0")
sub("const i=$('swapXY').checked?1:0,sg=", "const i=0,sg=")
sub('body.hxm #app{','body.desk #axis489,body.hxm #clear489{display:none!important}body.hxm #app{')
sub("$('hxAxis').textContent='Oś '", "$('hxAxis').textContent='Bok · USB w prawo. '+ 'Oś '")
s=s.replace('Ustaw zero na płasko','Ustaw zero na boku')
sub("if(!a||!offset||zeroing)$('rangeWarn').hidden=true","if(desk()||!a||!offset||zeroing)$('rangeWarn').hidden=true")
sub("$('flat489').disabled=!fresh||!ok||!!zeroing", """$('flat489').disabled=!fresh||!ok||!!zeroing
 $('flat489').textContent=zeroing?'Zerowanie…':offset?'✓ Zero ustawione · ponów':'Ustaw zero na boku'""")
sub("if(useGyro&&(spin===null", "if(((desk()||hx())&&Math.abs(a[1])>20)||useGyro&&(spin===null")
sub("const ready=!!(fresh&&ok&&offset&&!zeroing)", """const moving=Math.hypot(...rawGyro)>2||spin===null||Math.abs(a?.[1]||0)>20
 const ready=!!(fresh&&ok&&offset&&!zeroing&&!moving)
 $('hxFig').style.opacity=ready?'1':'.18'""")
sub("!ok?'Wpisz dodatnie H i X w centymetrach.':zeroing?", "!ok?'Wpisz dodatnie H i X w centymetrach.':moving?'Zatrzymaj wysięgnik i sprawdź montaż boczny.':zeroing?")
sub("$('hxStart').disabled=!fresh", "$('hxStart').disabled=moving||!fresh")
sub("if(zeroing&&zeroing.last!==count){","if(hx()&&zeroing&&(spin===null||Math.hypot(...rawGyro)>2)){zeroing.values=[];zeroing.start=last;controls();return}\n if(zeroing&&zeroing.last!==count){")
s=s.replace('połóż płasko','wróć do poziomu').replace('przytrzymaj płasko','przytrzymaj poziomo')
Path(sys.argv[1]).write_text(s)
