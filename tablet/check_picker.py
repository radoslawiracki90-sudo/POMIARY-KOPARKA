"""Simulate discovery and reconnect events at the Android WebView boundary."""
from playwright.sync_api import sync_playwright
import zipfile
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--enable-unsafe-swiftshader'])
 p=b.new_page(viewport={'width':1280,'height':800})
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.set_default_timeout(6000)
 p.add_init_script("""window.Tablet={
 search(id){window.sid=id},choose(id,i){window.chosen=i},stop(){},power(){},
 remember(id){window.saved=id},scanInstead(id){bleEvent(id,{scanning:true})}}""")
 html=zipfile.ZipFile('../wydania/TB216-Bok-4.9.25.apk').read('assets/index.html')
 p.route('https://tb216.invalid/**',lambda r:r.fulfill(body=html,content_type='text/html;charset=utf-8'))
 p.goto('https://tb216.invalid/')
 def event(**kwargs):p.evaluate('m=>bleEvent(sid,m)',kwargs)
 p.click('#connect')
 event(devices=['Radio','BLE','TV'])
 assert 'Radio' not in p.inner_text('#deviceList')
 event(devices=['Radio','WT901BLE67','TV'])
 p.click('text=Pokaż pozostałe urządzenia')
 assert p.locator('#deviceList button').first.inner_text()=='WT901BLE67'
 p.locator('#deviceList button').first.click()
 assert p.evaluate('chosen===1')
 event(connected='WT901BLE67')
 assert p.evaluate('window.saved===undefined')
 p.evaluate('bleEvent(sid,{raw:btoa(String.fromCharCode(85,97,...Array(18).fill(0)))})')
 assert p.evaluate('saved===sid')
 p.click('#connect');p.click('#connect')
 event(reconnecting='WT901BLE67')
 p.click('text=Wybierz inny czujnik')
 event(devices=['WIT-Motion','TV'])
 event(finished=True)
 assert 'WIT-Motion' in p.inner_text('#deviceList')
 p.click('#pickBle .close')
 p.wait_for_timeout(250)
 p.click('#connect')
 event(reconnecting='WT901BLE67')
 event(connected='WT901BLE67')
 p.wait_for_timeout(250)
 assert not p.is_visible('#pickBle') and p.inner_text('#connect')=='Anuluj'
 assert not errors,errors
 print('Picker, name change, index, first sample, fallback, reconnect OK')
