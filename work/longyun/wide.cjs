const T = require('../film-lab/node_modules/three'),fs=require('fs');
const views=JSON.parse(fs.readFileSync('camera.json','utf8'));
let seed=271;
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
const v=a=>new T.Vector3(...a);
const motes=Array.from({length:2600},()=>[new T.Vector3(rand()*6-1.6,rand()*12-9,rand()*3.6-.78),rand(),rand()*6.28]);
const bell=(f,c,r)=>Math.cos(Math.min(1,Math.abs(f-c)/r)*Math.PI/2)**2; const frames=views.map(([eye,target,r,u],i)=>{
 const cam=new T.PerspectiveCamera(360/Math.PI*Math.atan(816/1920*18/46*(1+.22*bell(i,64,33)+.17*bell(i,102,32)+.174*bell(i,125,26))),1920/816,.01,100)
 cam.position.copy(v(eye));cam.up.copy(v(u));cam.lookAt(v(target));cam.updateMatrixWorld()
 const result=[],dist=v(eye).distanceTo(v(target)),t=i/24
 for(const [p,s,h] of motes){
 const a=p.clone().add(new T.Vector3(t*.033, .082*t,.046*Math.sin(t+h)))
 const z=-a.clone().applyMatrix4(cam.matrixWorldInverse).z
 if(z<.3||z>dist-.12)continue
 const b=a.project(cam)
 if(Math.abs(b.x)>1.05||Math.abs(b.y)>1.05)continue
 const intensity=Math.min(1,(z-.3)*2,(dist-.12-z)*2)*(.56+.43*Math.cos(h+2.8*t))*(.4+.6*s)
 result.push([(b.x+1)*960,(1-b.y)*408,Math.min(5,(1.05+1.4*s)/z),intensity])
 }
 return result
})
fs.writeFileSync('air2.json',JSON.stringify(frames))

