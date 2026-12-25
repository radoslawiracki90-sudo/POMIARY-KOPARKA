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
 html=Path('assets/index.html').read_bytes()
 p.route('https://tb216.invalid/**',lambda r:r.fulfill(body=html,content_type='text/html;charset=utf-8'))
 p.goto('https://tb216.invalid/')
 p.tap('#connect');p.tap('#deviceList button');p.wait_for_timeout(1600);print(errors[:2],p.evaluate('[window.batt,bleBadge.textContent,document.getElementById("log").textContent]'))
 p.tap('#foldDeck')
 p.wait_for_timeout(300)
 print('BLE',p.inner_text('#bleBadge'),errors)
 box=p.locator('#pit').bounding_box()
 x=int(box['x']+box['width']/2);y=int(box['y']+box['height']/2)
 c=p.context.new_cdp_session(p)
 def touch(kind,*pts):
  c.send('Input.dispatchTouchEvent',dict(type='touch'+kind,touchPoints=[dict(id=i,x=x+u,y=y+v) for i,(u,v) in enumerate(pts)]))
 def snap():
  p.wait_for_timeout(220)
  return p.locator('#pit').screenshot()
 before=p.eval_on_selector_all('#sliders input','els=>els.map(e=>e.value)')
 a=snap()
 touch('Start',(0,0));touch('Move',(60,10));touch('End')
 d=snap()
 touch('Start',(-40,0),(40,0));touch('Move',(-80,0),(80,0));e=snap()
 touch('Move',(-50,30),(110,30));touch('End');f=snap()
 print('rotate zoom pan',a!=d,d!=e,e!=f,errors)
 assert a!=d and d!=e and e!=f and not errors
 assert before==p.eval_on_selector_all('#sliders input','els=>els.map(e=>e.value)')
 p.tap('#home');p.tap('#connect');p.tap('#connect');p.wait_for_selector('#deviceList button')
 print("reconnect OK",errors)
