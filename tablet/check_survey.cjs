const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert')
const rad=x=>x*Math.PI/180,deg=x=>x*180/Math.PI
const ctx={rad,deg,wrap:x=>(x+540)%360-180,$:()=>({}),num:x=>x==='hxH'?56.5:121,zeroing:null,offset:[0],last:0}
vm.runInNewContext(fs.readFileSync('bok.js','utf8')+fs.readFileSync('bok/report.js','utf8')+';this.s=fieldTestHX',ctx)
for(const tilt of [-12,0,5,10,19,25]){
 const g=d=>[Math.cos(rad(tilt))*Math.sin(rad(d)),Math.sin(rad(tilt)),Math.cos(rad(tilt))*Math.cos(rad(d))]
 const test={ref:g(0),H:56.5,X:121,rows:[12,43,26,6,0,-3].map(imu=>({imu,angle:imu,g:g(imu)}))}
 assert(!ctx.s.fit({...test,rows:test.rows.slice(0,2)}).evaluate)
 const m=ctx.s.fit(test)
 if(tilt>20){assert(!m.evaluate);continue}
 assert(Math.abs(m.tilt-Math.abs(tilt))<.001)
 for(const r of test.rows){
  const t=rad(r.angle),h=121*Math.cos(rad(tilt))*Math.sin(t)+56.5*(1-Math.cos(t))
  assert(Math.abs(m.evaluate(r).h-h)<1e-6)
 }
 let saved
 ctx.localStorage={setItem:(k,v)=>saved=JSON.parse(v)}
 ctx.ref=test.ref;vm.runInNewContext('gravityRef=ref',ctx)
 ctx.s.start()
 for(const r of test.rows){
  Object.assign(ctx,{a:[-r.imu,0,0],rawAcc:r.g})
  for(let i=0;i<300;i++){ctx.last+=10;ctx.rawGyro=[i<10?9:.4,0,0];ctx.s.capture()}
 }
 assert.equal(saved[0].rows.length,6)
 assert.deepEqual(saved[0].rows.map(r=>r.up),[true,true,false,false,false,false])
 console.log('tilt',tilt,'estimate',m.tilt)
}

// Gravity readings taken after stopping. The IMU has a small residual error.
// Reverse at 52° without stopping and end higher than the preceding stop.
let lastReport
ctx.localStorage={setItem:(k,v)=>lastReport=JSON.parse(v)[0]}
ctx.ref=[0,0,1];vm.runInNewContext('gravityRef=ref',ctx)
ctx.s.start()
function feed(imu,g,speed,n){
 Object.assign(ctx,{a:[-imu,0,0],rawGyro:[speed,0,0],rawAcc:[Math.sin(rad(g)),0,Math.cos(rad(g))]})
 for(let i=0;i<n;i++){ctx.last+=10;ctx.s.capture()}
}
for(const angle of [13,25,40]){
 feed(angle,angle+.4,10,5);feed(angle,angle+.4,.4,250)
}
const up=lastReport.rows.at(-1)
assert.equal(up.weight,.5)
assert.equal(lastReport.rows[0].weight,0)
assert(Math.abs(up.combined-(up.spatial+up.h)/2)<1e-6)
feed(52,52,15,10)
assert.equal(ctx.s.adjustment(),0)
feed(45,44.8,7,10);feed(45,44.8,.4,240)
const down=lastReport.rows.at(-1)
assert.equal(down.up,false);assert.equal(down.weight,.65)
assert(Math.abs(down.combined-(.65*down.spatial+.35*down.h))<1e-6)
assert(ctx.s.adjustment()<0)
feed(45,44.8,1.8,180)
assert.equal(ctx.s.adjustment(),0)
feed(30,35,.4,250)
assert.equal(ctx.s.adjustment(),0)
feed(0,0,.4,220)
assert.equal(ctx.s.adjustment(),0)
ctx.s.reset()
assert.equal(ctx.s.label(),'')
console.log('MIX: lift, reversal, vibration, disagreement, zero and reset OK')
// With too few updates to establish a stationary window there is no blend.
ctx.s.start()
for(const angle of [12,25,40]){
 for(let i=0;i<20;i++){
  ctx.last+=200
  Object.assign(ctx,{a:[-angle,0,0],rawGyro:[.4,0,0],rawAcc:[Math.sin(rad(angle)),0,Math.cos(rad(angle))]})
  ctx.s.capture()
 }
}
assert.equal(ctx.s.adjustment(),0)
assert(!ctx.s.label().includes('MIX'))
console.log('Sparse samples: H/X fallback OK')
