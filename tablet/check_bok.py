from playwright.sync_api import sync_playwright
from pathlib import Path
import zipfile
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--enable-unsafe-swiftshader'])
 p=b.new_page(has_touch=True,viewport={'width':1280,'height':800})
 p.set_default_timeout(10000)
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.add_init_script("""window.Tablet={
 search(id){window.sid=id;setTimeout(()=>bleEvent(id,{devices:['WT901BLE67']}),50)},
 choose(id,i){setTimeout(()=>{bleEvent(id,{connected:'WT901BLE67'});window.data=setInterval(()=>bleEvent(id,{raw:btoa(String.fromCharCode(85,97,0,0,0,248,0,0,0,0,0,0,0,0,0,0,0,0,0,0))}),80)},20)},
 power(id){window.batt=true;bleEvent(id,{raw:btoa(String.fromCharCode(85,113,100,0,134,1,...Array(14).fill(0)))})},
 stop(){clearInterval(window.data)},full(){},save(data){window.csv=data}}""")
 html=zipfile.ZipFile('../wydania/TB216-Bok-4.9.27.apk').read('assets/index.html')
 p.route('https://tb216.invalid/**',lambda r:r.fulfill(body=html,content_type='text/html;charset=utf-8'))
 p.goto('https://tb216.invalid/')
 p.tap('#connect');p.tap('#deviceList button');p.wait_for_timeout(900)
 p.evaluate("""()=>{clearInterval(window.data);window.sendAngle=(d,z=0,g=0,shock=0,heading=0,lean=0,third=false)=>{
 let a=new Uint8Array(20),v=new DataView(a.buffer);a.set([85,97])
 // Euler representation changes across native pitch +/-90.
 const flip=Math.abs(d)>90
 const pitch=flip?d-Math.sign(d)*180:-d
 const yaw=flip?heading-180:heading
 ;[((third?0:Math.sin(d*Math.PI/180))+shock)*2048,Math.cos(d*Math.PI/180)*2048, (third?Math.sin(d*Math.PI/180):z)*2048,0,0,g*16,((flip?-90:90)+lean)*32768/180,pitch*32768/180,yaw*32768/180].forEach((x,i)=>v.setInt16(2+i*2,Math.round(x),true))
 bleEvent(sid,{raw:btoa(String.fromCharCode(...a))})}
 window.pos=[0];window.data=setInterval(()=>{sendAngle(...pos);sendAngle(...pos)},50)}""")
 def pos(*args):
  p.evaluate('v=>window.pos=v',args);p.wait_for_timeout(1100)
 def check(key,value):
  s=p.inner_text('#'+key); print(key,s,errors[:1]);assert value in s
 assert p.input_value('#mount')=='hx'
 assert p.input_value('#hxH')=='56.5' and p.input_value('#hxX')=='121'
 pos(0);p.tap('#hxStart');pos(.2);check('hxHeight','—')
 pos(.4);check('hxHeight','—')
 pos(0);p.wait_for_timeout(3000);check('hxHeight','0,0');check('hxDiag','IMU Δ')
 pos(1.4,0,0,-.02443);p.wait_for_timeout(1600);check('hxHeight','-2,9');check('hxDiag','g 3D (bez znaku) 0,00')
 pos(-35.49,0,0,0,0,0,True);p.wait_for_timeout(1600);check('hxDiag','nauka 3D · IMU 35,49°')
 p.evaluate("window.pos=[0];sendAngle(0)")
 p.wait_for_timeout(550);check('hxHeight','0,0')
 p.evaluate("document.dispatchEvent(new Event('visibilitychange'))")
 check('hxHeight','0,0')
 p.wait_for_timeout(1200)
 check('hxDiag','korekta g')
 p.tap('#hxPhoto');check('hxInfo','121,0');check('hxTable','0,00')
 p.screenshot(path='/tmp/photo.png')
 p.tap('#hxClose')
 # WIT angle still above ground while the measured gravity vector has returned.
 pos(-2.14,-.00052,0,.03734);p.wait_for_timeout(800)
 check('hxDiag','korekta g');check('hxHeight','0,1')
 pos(-1.07,.0082,0,.01867);p.wait_for_timeout(800);check('hxHeight','-1,0')
 pos(-1.07,-.0082,0,.01867);p.wait_for_timeout(800);check('hxHeight','1,0')
 p.evaluate("document.getElementById('saveHX').click()");assert p.evaluate("csv.includes('ref_az') && csv.trim().split('\\n').at(-1).split(';').length===22")
 p.evaluate("bleEvent(sid,{error:'Aplikacja w tle'})");check('hxHeight','—')
 p.tap('#connect');p.tap('#deviceList button');p.wait_for_timeout(1000)
 check('hxHeight','—')
 p.evaluate('clearInterval(window.data);window.pos=[0];window.data=setInterval(()=>{sendAngle(...pos);sendAngle(...pos)},50)')
 pos(0);p.tap('#hxStart');pos(0);p.wait_for_timeout(3000);check('hxHeight','0,0')
 for angle in [-5,-10,-15,-21.6,-10,0,5]:
  pos(angle,0,20)
  import math
  t=math.radians(-angle)
  check('hxHeight',f'{121*math.sin(t)+56.5*(1-math.cos(t)):.1f}'.replace('.',','))
  check('hxNote','Ruch')
  if angle==-21.6:
   p.screenshot(path='/tmp/hx20.png');print('MODEL',p.inner_text('#depth'),p.evaluate('window.hxPose'));assert '48,5' in p.inner_text('#depth')
  assert p.is_disabled('#hxStart')
 pos(0);check('hxHeight','0,0')
 p.select_option('#mount','desk')
 pos(0)
 p.tap('#flat489');pos(0);check('cm489','0,0')
 assert not p.is_visible('#rangeWarn')
 check('flat489','Zero ustawione')
 pos(0,0,0,.14);check('cm489','0,0')
 pos(0,-.17,0,0,0,10);check('cm489','0,0');assert abs(abs(float(p.input_value('#roll')))-10)<.1
 pos(0,0,10,0,1);check('cm489','0,0');assert abs(abs(float(p.input_value('#slew')))-1)<.1
 pos(0,0,10);check('cm489','0,0')
 pos(8.17,0,20);check('cm489','2,1')
 pos(-8.17);check('cm489','-2,1')
 pos(0);check('cm489','0,0')
 pos(30);check('cm489','7,5');assert abs(float(p.input_value('#roll')))<.1
 pos(-30);check('cm489','-7,5')
 pos(89);p.tap('#flat489');pos(89);check('cm489','0,0')
 pos(91);check('cm489','0,5')
 p.select_option('#mount','hx')
 p.fill('#hxH','68');p.fill('#hxX','300')
 pos(-90);p.tap('#hxStart');pos(-90);p.wait_for_timeout(3000);check('hxHeight','0,0')
 pos(-120);check('hxHeight','159,1')
 pos(-120,0,20);check('hxHeight','159,1')
 pos(-120,1);check('hxHeight','—')
 p.evaluate('clearInterval(window.data)');p.wait_for_timeout(1500)
 check('hxHeight','—')
 assert not errors,errors[:2]
