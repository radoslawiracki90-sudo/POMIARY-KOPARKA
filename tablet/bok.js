// WIT ZYX orientation. Virtual axes X,Y,Z = sensor Z,X,Y.
// Positive rotation around the outward blue face raises the right end.
// Extract angles from R * [ez ex ey], including when native pitch crosses 90°.
function sideAxes([roll,pitch,heading]){
 const r=rad(roll),p=rad(pitch)
 const x=-Math.sin(p),y=Math.sin(r)*Math.cos(p),z=Math.cos(r)*Math.cos(p)
 return [
  deg(Math.atan2(x,y)),
  deg(Math.atan2(-z,Math.hypot(x,y))),
  wrap(heading+deg(Math.atan2(-Math.sin(r),Math.cos(r)*Math.sin(p))))
 ]
}
let sensorAngles=null
function mappedAngles(){
 return desk()||hx()?sideAxes(sensorAngles):sensorAngles
}

// Smooth only the display between BLE packets, without extrapolating.
let shownHX=null, hxFrame=0, shownAt=0
function liveHX(target){
 const now=performance.now()
 if(target===null){
  cancelAnimationFrame(hxFrame)
  hxFrame=0;shownHX=null
  return 0
 }
 if(shownHX===null||now-shownAt>350||Math.abs(target-shownHX)>180)shownHX=target
 shownHX+=(target-shownHX)*(1-Math.exp(-(now-shownAt)/45))
 shownAt=now
 if(Math.abs(target-shownHX)<.005)shownHX=target
 else if(!hxFrame)hxFrame=requestAnimationFrame(()=>{hxFrame=0;hxPaint()})
 return shownHX
}

// An illustrative two-link pose. Only the rigid pivot-to-edge vector is measured.
let oldZeroHX=null, poseKey=''
function poseHX(H,X,G,d,ready,correction){
 if(oldZeroHX===null)oldZeroHX=zero
 const length=Math.hypot(H,X),l=178.5
 const bend=rad(35),u=113.5+48*Math.cos(bend),w=48*Math.sin(bend)
 const lower=Math.hypot(u,w)
 const validPose=length>l-lower&&length<=l+lower
 const key=[H,X,G,d,ready,correction].join('|')
 if(key===poseKey)return
 poseKey=key
 const alpha=validPose?Math.atan2(-H,X)+Math.acos(Math.min(1,(length*length+l*l-lower*lower)/(2*length*l))):rad(30)
 const beta=validPose?Math.atan2(-H-l*Math.sin(alpha),X-l*Math.cos(alpha))+Math.atan2(w,u):rad(-72)
 window.hxPose={boom:deg(alpha)+d,arm:deg(beta)+d,curl:deg(beta-bend)+d,
  roll:0,pitch:0,yaw:0,slew:0,tracks:0,offset:0,goal:Number.isFinite(G)?G:0}
 zero=validPose?H-68+correction:0
 document.body.classList.toggle('hxWait',!ready||!validPose)
 $('profile489').textContent=validPose?'TB216 · model poglądowy':'Poza zasięgiem modelu'
 if(!frameId)frameId=requestAnimationFrame(()=>{frameId=0;paintPanel()})
}
function leaveHX(){
 if(oldZeroHX!==null)zero=oldZeroHX
 oldZeroHX=null;poseKey='';window.hxPose=null;liveHX(null)
 document.body.classList.remove('hxWait')
}

// Compare WIT orientation against the gravity vector in three dimensions.
// Infer the signed direction of a lift in the accelerometer's own frame.
// The unsigned 3D separation alone cannot tell above from below reference.
let liftHX=null,restAngleHX=null
function correctHX(){
 restAngleHX=null
 const s=restHX,n=s.length
 if(!gravityRef||!offset||n<8||last-s[0].time<600)return
 if(s.reduce((t,v)=>t+v.speed*v.speed,0)>n*1.21)return
 const g=meanVector(s),ref=gravityRef
 const split=Math.floor(n/2)
 const drift=vectorDistance(meanVector(s.slice(0,split)),meanVector(s.slice(split)))
 const dist=vectorDistance(ref,g)
 if(dist===null||drift===null||drift>.18||Math.abs(Math.hypot(...g)-Math.hypot(...ref))>.025)return
 const angle=-wrap(a[0]-offset[0])
 const dot=(u,v)=>u.reduce((t,x,i)=>t+x*v[i],0)
 const unit=u=>u.map(x=>x/Math.hypot(...u))
 const up=unit(ref),v=unit(g),c=dot(up,v)
 const lateral=v.map((x,i)=>x-c*up[i])
 if(angle>=6&&angle<=65&&Math.abs(angle-dist)<.65&&(!liftHX||dist>liftHX.dist+2)){
  liftHX={axis:unit(lateral),dist}
 }
 if(!liftHX||Math.abs(angle)>4||dist>3)return
 const along=dot(lateral,liftHX.axis)
 const off=Math.hypot(...lateral.map((x,i)=>x-along*liftHX.axis[i]))
 const signed=deg(Math.atan2(along,c))
 if(off>Math.sin(rad(.25))||Math.abs(angle-signed)>3)return
 restAngleHX=signed
}

let gravityRef=null, restHX=[], hxMessage=''
function clearHX(){
 gravityRef=null;restHX=[];hxMessage='';liftHX=restAngleHX=null
 armedHX=false;runHX=null;if($('hxSheet').open)paintRun()
 if(hx()){offset=zeroing=null;liveHX(null)}
}
function trackHX(){
 const stationary=Math.hypot(...rawGyro)<=2&&Math.abs(Math.hypot(...rawAcc)-1)<.09&&Math.abs(a[1])<=20
 if(!stationary||last-(restHX[restHX.length-1]?.time??last)>450)restHX=[]
 if(stationary)restHX.push({time:last,g:rawAcc,speed:Math.hypot(...rawGyro)})
 while(restHX.length&&last-restHX[0].time>900)restHX.shift()
 correctHX()
 if(!zeroing)return
 const z=zeroing
 if(last-z.start>12000){
  zeroing=null;hxMessage='Brak stabilnego zera. Sprawdź mocowanie i ponów.'
  return
 }
 const prev=z.values[z.values.length-1]
 if(!stationary||(prev&&last-prev.time>450))z.values=[]
 if(!stationary)return
 const first=z.values[0]
 if(first&&(Math.abs(wrap(a[0]-first.angle))>.12||Math.abs(wrap(a[1]-first.lean))>.2))z.values=[]
 z.values.push({angle:a[0],lean:a[1],g:restHX[restHX.length-1].g,time:last})
 if(z.values.length<8||last-z.values[0].time<3000)return
 const mean=k=>{const base=z.values[0][k];return wrap(base+z.values.reduce((n,r)=>n+wrap(r[k]-base),0)/z.values.length)}
 // Reject a slowly migrating reference even when each step is small.
 const n=Math.floor(z.values.length/3)
 const change=z.values.slice(-n).reduce((s,r,i)=>s+wrap(r.angle-z.values[i].angle),0)/n
 if(Math.abs(change)>.05){z.values.shift();return}
 gravityRef=meanVector(z.values);offset=[mean('angle'),mean('lean'),0];zeroing=null
 note('Zero H/X zapisane.')
}
function reportHX(ready){
 const out=$('hxDiag')
 if(!ready){out.textContent='';return}
 const angle=-wrap(a[0]-offset[0])
 const ok=restHX.length>=4&&last-restHX[0].time>=600&&gravityRef!==null
 const grav=ok?vectorDistance(gravityRef,meanVector(restHX)):null
 out.textContent='IMU Δ '+fmt(angle,2)+'° · g 3D (bez znaku) '+(grav!==null?fmt(grav,2)+'°':'—')
 if(restAngleHX!==null){
  out.textContent+=' · korekta g'
  out.style.color='#6df5cf'
  return
 }
 if(fieldTestHX.label().startsWith("MIX")){out.textContent=fieldTestHX.label()+" · "+fmt(fieldTestHX.adjustment()*10,1)+" mm";out.style.color="#6df5cf";return}
 if(liftHX)out.textContent=fieldTestHX.label()+" · IMU "+fmt(angle,2)+"°"
 if(!liftHX)out.textContent+=' · zatrzymaj na 30 cm'
 out.style.color=grav!==null&&Math.abs(grav-Math.abs(angle))>.35?'#ff9b72':'#afd0db'
}
function meanVector(samples){
 const v=[0,0,0]
 for(const s of samples)for(let i=0;i<3;i++)v[i]+=s.g[i]/samples.length
 return v
}
function vectorDistance(a,b){
 if(Math.hypot(...a)<.85||Math.hypot(...b)<.85)return null
 const [x,y,z]=a,[u,v,w]=b
 return deg(Math.atan2(Math.hypot(y*w-z*v,z*u-x*w,x*v-y*u),x*u+y*v+z*w))
}

// Local, bounded capture of decoded BLE frames, retained across a disconnect.
const hxRows=new Array(24000)
let hxCount=0,hxSession=0
function logHX(){
 const delta=offset?-wrap(a[0]-offset[0]):null
 const H=num('hxH'),X=num('hxX')
 const t=rad(delta)
 const height=offset&&Number.isFinite(H+X)?X*Math.sin(t)+H*(1-Math.cos(t)):null
 hxRows[hxCount++%hxRows.length]=[hxSession,count,last,...rawAcc,...rawGyro,...sensorAngles,a[0],offset?.[0],delta,H,X,height,zeroing?1:0,...(gravityRef||[null,null,null])]
 captureReturn(height,delta)
 $('saveHX').disabled=false
}
$('saveHX').onclick=()=>{
 const lines=['sesja;nr;czas_ms;ax_g;ay_g;az_g;gx_dps;gy_dps;gz_dps;roll;pitch;yaw;bok_deg;zero_deg;delta_deg;H_cm;X_cm;obliczenie_cm;zerowanie;ref_ax;ref_ay;ref_az']
 for(let i=Math.max(0,hxCount-hxRows.length);i<hxCount;i++){
  lines.push(hxRows[i%hxRows.length].map(n=>Number.isFinite(n)?String(+n.toFixed(6)).replace('.',','):'').join(';'))
 }
 Tablet.save('\ufeff'+lines.join('\r\n'))
}

// Capture a return independent of the display filter. No assumption of ground contact.
let armedHX=false,runHX=null
function captureReturn(h,d){
 if(h===null||!Number.isFinite(h)||!gravityRef)return
 if(h>12)armedHX=true
 if(armedHX&&h<=5){
  armedHX=false
  runHX={start:last,ref:gravityRef,bins:[],H:num('hxH'),X:num('hxX')}
 }
 if(!runHX)return
 const sec=Math.floor((last-runHX.start)/1000)
 if(sec<0||sec>60)return
 const b=runHX.bins[sec]??={n:0,g:[0,0,0],h:0,d:0,w:0,result:0}
 const t=rad(restAngleHX??d)
 b.result+=runHX.X*Math.sin(t)+runHX.H*(1-Math.cos(t))
 b.n++;b.h+=h;b.d+=d;b.w+=Math.hypot(...rawGyro)**2
 rawAcc.forEach((v,i)=>b.g[i]+=v)
 if($('hxSheet').open&&last-(runHX.paint||0)>300)paintRun()
}
function paintRun(){
 const r=runHX
 $('hxInfo').textContent=r?'H '+fmt(r.H,1)+' · X '+fmt(r.X,1)+' · '+Math.min(60,Math.floor((last-r.start)/1000))+' / 60 s':'Po zerowaniu podnieś powyżej 12 cm i opuść poniżej 5 cm.'
 $('hxTable').innerHTML=''
 if(!r)return
 r.paint=last
 for(const sec of [1,2,5,10,20,40,60]){
  const b=r.bins[sec-1]
  const ok=b&&last-r.start>=1000*sec
  const g=ok?vectorDistance(r.ref,b.g.map(v=>v/b.n)):null
  const cells=ok?[fmt(b.d/b.n,2),fmt(b.h/b.n,2),fmt(b.result/b.n,2),g===null?'—':fmt(g,2),fmt(Math.sqrt(b.w/b.n),2),b.n]:Array(6).fill('—')
  const row=$('hxTable').insertRow()
  for(const v of [sec+' s',...cells]){
   const td=row.insertCell();td.textContent=v;td.style.padding='.18em';td.style.color=row.cells.length===4?'#6df5cf':'white'
  }
 }
}
$('hxPhoto').onclick=()=>{paintRun();$('hxSheet').showModal()}
$('hxClose').onclick=()=>$('hxSheet').close()
