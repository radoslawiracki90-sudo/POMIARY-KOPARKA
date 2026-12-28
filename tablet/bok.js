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
