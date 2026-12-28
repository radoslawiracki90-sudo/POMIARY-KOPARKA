// Fixed sensor back against vertical boom face. Stationary reference and H/X, live bench preview.
// In-plane rotation = change in direction of apparent up, independent of USB.
const sideHX=()=>desk()||hx()
let preview=null, previewTime=0
let edgeSamples=[],sideAngle=null,reason='Czekam na pomiar'
function sampleSide(now,acc,gyro){
 const [x,y,z]=acc
 const g=Math.hypot(...acc)
 const bad=Math.abs(g-1)>.09||Math.hypot(...gyro)>2
 const tilt=Math.abs(z)>.26*g
 if(!edgeSamples.length||now-edgeSamples[edgeSamples.length-1].time>400||bad||tilt)edgeSamples=[]
 sideAngle=null
 reason=bad?'Ruch lub drgania · zatrzymaj wysięgnik':tilt?'Ustaw płaski tył na pionowym boku wysięgnika':'Czekam na stabilny odczyt…'
 // Live gravity estimate is for the desktop demonstration only.
 if(tilt||Math.abs(g-1)>.15)preview=null
 else{
  const current=Math.atan2(x,y)*180/Math.PI
  const dt=now-previewTime
  preview=preview===null||dt>400?current:wrap(preview+(1-Math.exp(-dt/85))*wrap(current-preview))
 }
 previewTime=now
 if(bad||tilt)return
 edgeSamples.push({time:now,x,y})
 while(edgeSamples.length>1&&now-edgeSamples[1].time>=450)edgeSamples.shift()
 if(edgeSamples.length<4||now-edgeSamples[0].time<450)return
 const angle=(a,b)=>Math.atan2(a,b)*180/Math.PI
 const avg=angle(edgeSamples.reduce((v,s)=>v+s.x,0),edgeSamples.reduce((v,s)=>v+s.y,0))
 if(edgeSamples.some(s=>Math.abs(wrap(angle(s.x,s.y)-avg))>.7))return
 sideAngle=preview=avg
}
