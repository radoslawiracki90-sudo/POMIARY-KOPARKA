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
