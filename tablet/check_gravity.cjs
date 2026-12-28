// Run from tablet/ with node check_gravity.cjs. Archived rotation trial,
// not a ground truth measurement or today's H/X run.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert')
const deg=x=>x*180/Math.PI
const sandbox={deg,$:()=>({})}
vm.runInNewContext(fs.readFileSync('bok.js','utf8'),sandbox)
const vector=sandbox.vectorDistance
const data=fs.readFileSync('../dokumentacja/pomiary/TB216-obrot-Z.csv','utf8').trim().split(/\r?\n/).slice(1)
let base
const pairs=[]
for(const row of data){
 const [x,y,z,g,h,i,r,p]=row.replaceAll(',','.').split(';').slice(2,10).map(Number)
 if(Math.hypot(g,h,i)>2||Math.abs(Math.hypot(x,y,z)-1)>.07)continue
 const a=[x,y,z],roll=r*Math.PI/180,pitch=p*Math.PI/180
 const up=[-Math.sin(pitch),Math.cos(pitch)*Math.sin(roll),Math.cos(pitch)*Math.cos(roll)]
 const xy=deg(Math.atan2(x,y))
 base??={a,up,xy}
 const angle=vector(base.up,up)
 if(angle>15)pairs.push([angle,vector(base.a,a),Math.abs((xy-base.xy+540)%360-180)])
}
const median=j=>{
 const e=pairs.map(r=>Math.abs(r[0]-r[j])).sort((a,b)=>a-b)
 return (e[459]+e[460])/2
}
assert.equal(pairs.length,920)
console.log('N, median 3D, median XY, max tilt sample',pairs.length,median(1),median(2),pairs.sort((a,b)=>b[0]-a[0])[0])
assert(median(1)<.2&&median(2)>18)
