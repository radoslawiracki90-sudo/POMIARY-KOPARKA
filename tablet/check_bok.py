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
 stop(){clearInterval(window.data)},full(){},save(){}}""")
 html=zipfile.ZipFile('../wydania/TB216-Bok-4.9.18.apk').read('assets/index.html')
 p.route('https://tb216.invalid/**',lambda r:r.fulfill(body=html,content_type='text/html;charset=utf-8'))
 p.goto('https://tb216.invalid/')
 p.tap('#connect');p.tap('#deviceList button');p.wait_for_timeout(900)
 p.evaluate("""()=>{clearInterval(window.data);window.sendAngle=(d,z=0,g=0)=>{
 let a=new Uint8Array(20),v=new DataView(a.buffer);a.set([85,97])
 ;[Math.sin(d*Math.PI/180)*2048,Math.cos(d*Math.PI/180)*2048,z*2048,0,0,g*16,Math.random()*16000,25000,0].forEach((x,i)=>v.setInt16(2+i*2,Math.round(x),true))
 bleEvent(sid,{raw:btoa(String.fromCharCode(...a))})}
 window.pos=[179];window.data=setInterval(()=>sendAngle(...pos),70)}""")
 def pos(*args):
  p.evaluate('v=>window.pos=v',args);p.wait_for_timeout(880)
 def check(key,value):
  s=p.inner_text('#'+key); print(key,s,errors[:1]);assert value in s
 pos(179)
 p.tap('#flat489',timeout=3000);check('cm489','0,0')
 assert not p.is_visible('#rangeWarn')
 check('flat489','Zero ustawione')
 pos(-161,0,20);check('cm489','5,1');check('dir489','Ruch');assert p.is_disabled('#flat489')
 pos(179);check('cm489','0,0')
 pos(-151);check('cm489','7,5');assert p.input_value('#roll')=='0'
 pos(149);check('cm489','-7,5')
 p.select_option('#mount','hx')
 p.fill('#hxH','68');p.fill('#hxX','300')
 pos(-90);p.tap('#hxStart',timeout=3000);check('hxHeight','0,0')
 pos(-60);check('hxHeight','159,1')
 p.screenshot(path='/tmp/bok.png')
 pos(-60,0,20);check('hxHeight','—')
 pos(-60,1);check('hxHeight','—')
 p.evaluate('clearInterval(window.data)');p.wait_for_timeout(1500)
 check('hxHeight','—')
 assert not errors,errors[:2]
