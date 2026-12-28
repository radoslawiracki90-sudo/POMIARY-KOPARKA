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
function poseHX(H,X,G,d,ready){
 if(oldZeroHX===null)oldZeroHX=zero
 const length=Math.hypot(H,X),l=178.5
 const bend=rad(35),u=113.5+48*Math.cos(bend),w=48*Math.sin(bend)
 const lower=Math.hypot(u,w)
 const validPose=length>l-lower&&length<=l+lower
 const key=[H,X,G,d,ready].join('|')
 if(key===poseKey)return
 poseKey=key
 const alpha=validPose?Math.atan2(-H,X)+Math.acos(Math.min(1,(length*length+l*l-lower*lower)/(2*length*l))):rad(30)
 const beta=validPose?Math.atan2(-H-l*Math.sin(alpha),X-l*Math.cos(alpha))+Math.atan2(w,u):rad(-72)
 window.hxPose={boom:deg(alpha)+d,arm:deg(beta)+d,curl:deg(beta-bend)+d,
  roll:0,pitch:0,yaw:0,slew:0,tracks:0,offset:0,goal:Number.isFinite(G)?G:0}
 zero=validPose?H-68:0
 document.body.classList.toggle('hxWait',!ready||!validPose)
 $('profile489').textContent=validPose?'TB216 · model poglądowy':'Poza zasięgiem modelu'
 if(!frameId)frameId=requestAnimationFrame(()=>{frameId=0;paintPanel()})
}
function leaveHX(){
 if(oldZeroHX!==null)zero=oldZeroHX
 oldZeroHX=null;poseKey='';window.hxPose=null;liveHX(null)
 document.body.classList.remove('hxWait')
}

// Compare WIT orientation against the gravity vector in the same sensor plane.
// Diagnostic only. No feedback from acceleration into the working height.
let gravityRef=null, restHX=[], hxMessage=''
function clearHX(){
 gravityRef=null;restHX=[];hxMessage=''
 if(hx()){offset=zeroing=null;liveHX(null)}
}
function trackHX(){
 const [x,y]=rawAcc
 const stationary=Math.hypot(...rawGyro)<=2&&Math.abs(Math.hypot(...rawAcc)-1)<.09&&Math.abs(a[1])<=20
 if(!stationary||last-(restHX[restHX.length-1]?.time??last)>450)restHX=[]
 if(stationary)restHX.push({time:last,g:deg(Math.atan2(x,y))})
 while(restHX.length&&last-restHX[0].time>900)restHX.shift()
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
 gravityRef=mean('g');offset=[mean('angle'),mean('lean'),0];zeroing=null
 note('Zero H/X zapisane.')
}
function reportHX(ready){
 const out=$('hxDiag')
 if(!ready){out.textContent='';return}
 const angle=-wrap(a[0]-offset[0])
 const ok=restHX.length>=4&&last-restHX[0].time>=600&&gravityRef!==null
 const grav=ok?-restHX.reduce((s,r)=>s+wrap(r.g-gravityRef),0)/restHX.length:null
 out.textContent='IMU Δ '+fmt(angle,2)+'° · g Δ '+(ok?fmt(grav,2)+'°':'—')
 out.style.color=ok&&Math.abs(wrap(grav-angle))>.35?'#ff9b72':'#afd0db'
}
