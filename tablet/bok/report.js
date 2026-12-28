// Fixed boom pivot. In sensor coordinates the vertical sweeps a small circle.
// Its plane normal is the hinge axis. Orient the normal using the WIT lift sign.
const fieldTestHX=(()=>{
 const dot=(u,v)=>u.reduce((s,x,i)=>s+x*v[i],0)
 const cross=([x,y,z],[a,b,c])=>[y*c-z*b,z*a-x*c,x*b-y*a]
 const scale=(u,k)=>u.map(x=>x*k)
 const unit=u=>scale(u,1/Math.hypot(...u))
 const sub=(u,v)=>u.map((x,i)=>x-v[i])
 const rise=(H,X,t)=>X*Math.sin(t)+H*(1-Math.cos(t))
 function fit(test){
  const u=unit(test.ref)
  const points=[{imu:0,v:u}]
  for(const r of test.rows){
   const v=unit(r.g)
   if(Math.abs(r.imu)>85||Math.abs(r.imu)<5)continue
   if(!points.some(p=>vectorDistance(p.v,v)<4))points.push({imu:r.imu,v})
  }
  points.sort((a,b)=>a.imu-b.imu)
  if(points.length<4||points.at(-1).imu-points[0].imu<30)return {msg:'Potrzeba 3 różnych postojów i zakresu min. 30°'}
  const ds=points.map(p=>sub(p.v,u))
  let normal=[0,0,0],area=0
  for(let i=0;i<ds.length;i++)for(let j=i+1;j<ds.length;j++){
   const k=cross(ds[i],ds[j]),size=Math.hypot(...k)
   area=Math.max(area,size)
   normal=sub(normal,scale(k,dot(normal,k)<0?size:-size))
  }
  const bad={msg:'Sprawdź mocowanie i powtórz serię · niespójny ruch'}
  if(area<.012||Math.hypot(...normal)<1e-8)return bad
  let axis=unit(normal)
  if(dot(axis,cross(points[0].v,points.at(-1).v))<0)axis=scale(axis,-1)
  const b=dot(axis,u),tilt=deg(Math.asin(Math.min(1,Math.abs(b))))
  const c=Math.sqrt(1-b*b)
  if(tilt>20)return bad
  function evaluate(row){
   const v=unit(row.g)
   if(Math.abs(dot(axis,v)-b)>Math.sin(rad(.22)))return null
   const t=Math.atan2(dot(axis,cross(u,v)),dot(u,v)-b*dot(v,axis))
   if(Math.abs(wrap(deg(t)-row.angle))>1.5)return null
   // X is the horizontal forward distance, H the vertical pivot height.
   const h=rise(test.H,test.X*c,t)
   return {h,t:deg(t),effect:10*(h-rise(test.H,test.X,t))}
  }
  if(test.rows.filter(r=>!evaluate(r)).length>test.rows.length*.2)return bad
  return {tilt,evaluate}
 }
 let tests=[],active=null,selected=0,page=0,detail=false,samples=[],tick=0,dirty=false
 let armed=false,depart=0,extreme=0,prev=0
 const key='tb216.hx.test.26'
 try{const saved=JSON.parse(localStorage.getItem(key));if(Array.isArray(saved))tests=saved}catch{}
 const store=()=>{try{localStorage.setItem(key,JSON.stringify(tests))}catch{dirty=true}}
 function reset(){
  active=null;samples=[];armed=false;tick=0;prev=extreme=0
 }
 function start(){
  reset()
  active={ref:gravityRef.slice(),H:num('hxH'),X:num('hxX'),date:new Date().toLocaleString('pl-PL'),rows:[]}
  depart=last
 }
 function capture(){
  if(!active||!offset||zeroing||!gravityRef)return
  const imu=-wrap(a[0]-offset[0]),angle=restAngleHX??imu
  if(!Number.isFinite(imu)||!Number.isFinite(angle))return
  const speed=Math.hypot(...rawGyro)
  if(!armed&&Math.abs(angle-prev)>.32&&Math.abs(angle-prev)<1.7&&speed<1.1&&active.rows.length){
   const delta=vectorDistance(active.rows[active.rows.length-1].g,rawAcc)
   if(delta!==null&&delta<.25)return
  }
  if(Math.abs(angle-prev)>.32||speed>2){
   if(!armed){armed=true;extreme=prev;depart=last}
   if(Math.abs(angle-prev)>Math.abs(extreme-prev))extreme=angle
  }
  if(!armed)return
  if(last-(samples.at(-1)?.time??last)>350||speed>2||Math.abs(Math.hypot(...rawAcc)-1)>.09||Math.abs(a[1])>20){
   samples=[];depart=last;return
  }
  samples.push({time:last,g:rawAcc,speed,imu,angle})
  while(samples.length&&last-samples[0].time>1400)samples.shift()
  if(last-tick<100)return
  tick=last
  if(samples.length<10||last-samples[0].time<1150)return
  const n=samples.length,k=Math.floor(n/3),mean=f=>samples.reduce((s,p)=>s+f(p),0)/n
  const g=meanVector(samples),rms=Math.sqrt(mean(p=>p.speed**2))
  const drift=vectorDistance(meanVector(samples.slice(0,k)),meanVector(samples.slice(-k)))
  const spread=Math.max(...samples.map(v=>v.angle))-Math.min(...samples.map(v=>v.angle))
  if(drift===null||drift>.18||spread>.22||rms>1.1||Math.abs(Math.hypot(...g)-1)>.04){
   return
  }
  const d=mean(p=>p.angle)
  if((Math.abs(d-prev)<.25&&Math.abs(extreme-prev)<1)||(active.rows.length&&vectorDistance(active.rows[active.rows.length-1].g,g)<.18&&Math.abs(extreme-prev)<1.7)){armed=false;return}
  if(!active.rows.length){
   tests.unshift(active);tests.length=Math.min(10,tests.length)
  }
  const delta=d-prev
  const row={g,imu:mean(p=>p.imu),angle:d,up:Math.abs(delta)>.25?delta>0:extreme<prev,
   h:rise(active.H,active.X,rad(d)),rms,spread,ms:last-depart,n,real:''}
  active.rows.push(row)
  if(active.rows.length>150)active.rows.shift()
  armed=false;prev=extreme=d;depart=last;samples=[]
  store()
  $('hxReport').textContent='Raport · '+active.rows.length
  if($('hxSurvey').open&&document.activeElement?.tagName!=='INPUT')open()
 }
 const perPage=7
 function series(){return active&&!active.rows.length?[active,...tests]:tests}
 function draw(){
  const test=series()[selected],body=$('hxSurveyRows'),title=$('hxSurveyStatus')
  body.replaceChildren()
  $('hxSurveyHead').replaceChildren()
  $('hxSurveyMode').textContent=detail?'Wyniki':'Czujnik'
  $('hxSurveyPrev').disabled=page===0
  $('hxSurveyNext').disabled=!test||(page+1)*perPage>=test.rows.length
  $('hxSurveyPage').textContent=test?(page+1)+' / '+Math.ceil(test.rows.length/perPage):'—'
  $('hxSurveySummary').textContent=''
  if(!test?.rows.length){$('hxSurveyHelp').textContent='';title.textContent=(active?'Zero zapisane.':'Wyzeruj na ziemi.')+' Ruszaj tylko wysięgnikiem i zatrzymuj na 2–3 s.';return}
  const model=fit(test)
  title.textContent='H '+fmt(test.H,1)+' · X '+fmt(test.X,1)+' cm    /    '+(model.evaluate?'Szacowany przechył płaszczyzny '+fmt(model.tilt,1)+'°':model.msg)
  const head=detail?['#','IMU °','3D °','Ax g','Ay g','Az g','RMS °/s','Rozrzut °','Czas s','Wpływ mm']:['#','Kąt °','H/X cm','3D cm','Δ mm','Miarka cm','Błąd H/X mm','Błąd 3D mm']
  for(const name of head){const th=document.createElement('th');th.textContent=name;$('hxSurveyHead').append(th)}
  const computed=test.rows.map(r=>model.evaluate?.(r))
  function summary(){
   let a=0,b=0,n=0
   test.rows.forEach((r,i)=>{
    const g=computed[i]
    if(r.real===''||!g)return
    n++;a+=Math.abs(r.h-r.real);b+=Math.abs(g.h-r.real)
   })
   $('hxSurveySummary').textContent=(dirty?'Brak zapisu lokalnego · ':'')+(n?'Średni błąd bezwzględny ('+n+')    H/X '+fmt(10*a/n,1)+' mm    ·    3D '+fmt(10*b/n,1)+' mm':'Wpisz wysokość z miarki, aby porównać błędy.')
  }
  for(let i=page*perPage;i<Math.min(test.rows.length,(page+1)*perPage);i++){
   const r=test.rows[i],m=computed[i],tr=body.insertRow()
   const cell=value=>{const td=tr.insertCell();td.textContent=value;return td}
   cell((i+1)+(r.up?' ↑':' ↓'))
   if(detail){
    cell(fmt(r.imu,2));cell(m?fmt(m.t,2):'—')
    r.g.forEach(v=>cell(fmt(v,4)))
    cell(fmt(r.rms,2));cell(fmt(r.spread,2));cell(fmt(r.ms/1000,1));cell(m?fmt(m.effect,1):'—')
    continue
   }
   cell(fmt(r.angle,2));cell(fmt(r.h,1));cell(m?fmt(m.h,1):'—');cell(m?fmt((m.h-r.h)*10,1):'—')
   const input=document.createElement('input')
   input.inputMode='decimal';input.placeholder='—';input.value=r.real===''?'':String(r.real).replace('.',',')
   input.setAttribute('aria-label','Miarka cm, pomiar '+(i+1))
   cell('').append(input)
   const left=cell(''),right=cell('')
   function errors(){
    left.textContent=r.real===''?'—':fmt(10*(r.h-r.real),1)
    right.textContent=r.real===''||!m?'—':fmt(10*(m.h-r.real),1)
   }
   input.oninput=()=>{
    const s=input.value.trim().replace(',','.')
    const valid=/^-?\d+(\.\d*)?$/.test(s)&&Math.abs(+s)<=1000
    input.setAttribute('aria-invalid',String(!!s&&!valid))
    r.real=valid?+s:''
    errors();summary();store()
   }
   errors()
  }
  summary()
  $('hxSurveyHelp').textContent=detail?'Czas od ostatniego ruchu do zapisu · wpływ samego przechyłu · XYZ przy zerze '+test.ref.map(x=>fmt(x,4)).join(' / '):'Δ = 3D − H/X · Błąd = wynik − miarka · 3D tylko do porównania · ↑ podnoszenie  ↓ opuszczanie'
 }
 function open(){
  selected=page=0;detail=false
  const picker=$('hxSurveySeries')
  picker.replaceChildren()
  series().forEach((test,i)=>picker.add(new Option((test===active?'Teraz · ':'')+test.date,i)))
  picker.hidden=!series().length
  draw();if(!$('hxSurvey').open)$('hxSurvey').showModal()
 }
 $('hxReport').onclick=open
 $('hxSurveyClose').onclick=()=>$('hxSurvey').close()
 $('hxSurveyPrev').onclick=()=>{page--;draw()}
 $('hxSurveyNext').onclick=()=>{page++;draw()}
 $('hxSurveySeries').onchange=e=>{selected=+e.target.value;page=0;draw()}
 $('hxSurveyMode').onclick=()=>{detail=!detail;draw()}
 return {start,reset,capture,fit}
})()
