// Sweep slowly to several endpoints using the actual mapping and render filter.
const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert')
let time=0
const rad=x=>x*Math.PI/180,deg=x=>x*180/Math.PI
const ctx={rad,deg,wrap:x=>(x+540)%360-180,$:()=>({}),performance:{now:()=>time},requestAnimationFrame:()=>1,cancelAnimationFrame:()=>{}}
vm.runInNewContext(fs.readFileSync('bok.js','utf8'),ctx)
function read(d){
 time+=10
 const angle=ctx.liveHX(-ctx.sideAxes([90,d,0])[0])
 return 121*Math.sin(rad(angle))+56.5*(1-Math.cos(rad(angle)))
}
for(const end of [20,10,0,-1,.91]){
 ctx.liveHX(null)
 for(let i=500;i>=0;i--)read(end+i/100)
 const h=Array.from({length:6000},()=>read(end))
 console.log(end,h[0],h[49],h[5999])
 assert(Math.abs(h[49]-h[5999])<.001)
 if(!end)assert(Math.abs(h[49])<.001)
}
// Fixed acceleration and decaying WIT angle must be distinguishable in the photo.
const els={}
ctx.$=id=>els[id]??={rows:[],insertRow(){const row={cells:[],insertCell(){const cell={style:{}};this.cells.push(cell);return cell}};this.rows.push(row);return row}}
Object.assign(ctx,{rawGyro:[0,0,0],rawAcc:[1,0,0],num:id=>id==='hxH'?56.5:121,fmt:(x,n)=>x.toFixed(n),last:0})
vm.runInNewContext('gravityRef=[1,0,0]',ctx)
ctx.captureReturn(70,31)
for(let i=0;i<=6000;i++){
 ctx.last=i*10
 const d=.91*Math.exp(-i/2300)
 ctx.captureReturn(121*Math.sin(rad(d))+56.5*(1-Math.cos(rad(d))),d)
}
ctx.paintRun()
const rows=els.hxTable.rows.map(r=>r.cells.map(c=>c.textContent))
console.log(rows)
assert.equal(rows.length,7)
assert.equal(rows[0][2],'1.89')
assert.equal(rows[6][2],'0.14')
assert(rows.every(r=>r[4]==='0.00'&&r[6]===100))

// Simulated signed gravity vectors consistent with the unsigned photo readings.
// The photo does not contain raw accelerations or the actual motion trace.
const get=code=>vm.runInNewContext(code,ctx)
Object.assign(ctx,{zeroing:null,offset:[0,0,0],a:[0,0,0],rawGyro:[.41,0,0]})
function hold(d,g,speed=.41,cross=0,n=120){
 ctx.a=[-d,0,0]
 ctx.rawAcc=[Math.cos(rad(g)),0,Math.sin(rad(g))]
 ctx.rawAcc[1]=Math.sin(rad(cross))
 ctx.rawGyro=[speed,0,0]
 for(let i=0;i<n;i++){ctx.last+=10;ctx.trackHX()}
 return get('restAngleHX')
}
assert.equal(hold(2.14,.03),null)
assert.equal(hold(33.04,32.99),null)
assert(get('liftHX')!==null)
assert.equal(hold(14.8,14.81),null)
assert.equal(hold(3,2,7),null)
for(const [d,g] of [[2.14,.03],[1.78,.05],[1.07,.05],[.62,.05],[.45,.02],[.35,.02],[.24,.05]]){
 const corrected=hold(d,g,.41,0,100)
 assert(Number.isFinite(corrected)&&Math.abs(corrected-g)<.001)
 console.log('IMU',d,'signed',corrected)
}
for(const g of [-.47,.47,0]){const value=hold(1.1,g);assert(Number.isFinite(value)&&Math.abs(value-g)<.001)}
assert.equal(hold(.38,0,.4,1.73),null)
assert.equal(hold(1,0,1.5),null)
assert.equal(hold(1,0,3),null)
assert.equal(hold(1,0,.4,0,50),null)
assert.equal(hold(5,0),null)
