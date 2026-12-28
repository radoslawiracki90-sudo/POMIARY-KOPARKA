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
