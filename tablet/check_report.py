from playwright.sync_api import sync_playwright
import zipfile
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--enable-unsafe-swiftshader'])
 p=b.new_page(viewport={'width':1280,'height':800})
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.set_default_timeout(14000)
 html=zipfile.ZipFile('../wydania/TB216-Bok-4.9.26.apk').read('assets/index.html')
 p.route('https://tb216.invalid/**',lambda r:r.fulfill(body=html,content_type='text/html;charset=utf-8'))
 p.goto('https://tb216.invalid/')
 p.click('#hxReport')
 assert 'Wyzeruj' in p.inner_text('#hxSurveyStatus')
 p.click('#hxSurveyClose')
 p.evaluate("""()=>{
 const g=d=>{const t=d*Math.PI/180,b=8*Math.PI/180;return [Math.sin(t)*Math.cos(b),Math.sin(b),Math.cos(t)*Math.cos(b)]}
 const rows=[15,32,46,25,12,4,0,35].map((imu,i)=>({imu,angle:imu,up:i<3||i===7,h:121*g(imu)[0]/Math.cos(8*Math.PI/180)+56.5*(1-Math.cos(imu*Math.PI/180)),g:g(imu),real:'',rms:.4,spread:.1,ms:1640}))
 localStorage.setItem('tb216.hx.test.26',JSON.stringify([{ref:g(0),H:56.5,X:121,date:'03.07.2026, 12:45:00',rows}]))
 }""")
 p.reload();p.click('#hxReport')
 assert '8,0°' in p.inner_text('#hxSurveyStatus')
 p.locator('#hxSurveyRows input').first.fill('33,4')
 assert '(1)' in p.inner_text('#hxSurveySummary')
 p.screenshot(path='/tmp/report26.png')
 p.click('#hxSurveyNext');assert p.locator('#hxSurveyRows tr').count()==1
 p.click('#hxSurveyPrev');p.click('#hxSurveyMode')
 assert 'Ax g' in p.inner_text('#hxSurveyHead')
 p.set_viewport_size({'width':1024,'height':600})
 p.screenshot(path='/tmp/details26.png')
 p.reload();p.click('#hxReport')
 assert p.locator('#hxSurveyRows input').first.input_value()=='33,4'
 assert not errors,errors
 print('Report OK')
