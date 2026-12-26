import * as T from 'three'
import {scene,camera,group,batch,block,ball,beam,cyl,mesh,mat,glow,pi,tau,rand,lerp,park,lite,V,Surface} from './world.js'
import {paths} from './landmarks.js'
import {students} from './actors.js'
export function barge(t){
 const a=.022*t
 return [-680+22*Math.cos(a),-971+9*Math.sin(a)]
}
const wood=0x5b3425,brass=0xd49c4b,red=0xa33921,blue=0x2e5058
const boat=group(scene)
const hull=new Surface()
for(let i=0;i<22;i++){
 const t=i/11-1,u=(i+1)/11-1
 const point=(f,s,h)=>[f*6,.07+f**4*.67+h,s*(.26+1.33*(1-f**4))*(.76+.32*h)]
 for(let s of [-1,1]){
  hull.quad(point(t,s,-.19),point(u,s,-.19),point(u,s,.8),point(t,s,.8))
  beam(boat,brass,point(t,s,.84),point(u,s,.84),.11)
  for(const k of [.18,.47,.72])beam(boat,k===.47?red:0x997248,point(t,s,k),point(u,s,k),.043)
 }
 hull.quad(point(t,-1,.78),point(u,-1,.78),point(u,1,.78),point(t,1,.78))
}
hull.draw(mat(wood),boat)
for(let s of [-1,1]){
 for(let i=-3;i<=3;i++){
  const x=i*1.19
  cyl(boat,red,x,1.88,s*1.07,.15,2.22)
  if(i!==3){
   block(boat,red,x+.6,1.2,s*1.09,1.2,.48,.11)
   block(boat,brass,x+.6,1.48,s*1.09,1.2,.07,.13)
   block(boat,wood,x+.6,2.71,s*1.07,1.21,.23,.11)
   for(let k=1;k<=4;k++)block(boat,0xc68440,x+k*.24,2.47,s*1.09,.04,.33,.05)
  }
 }
 for(let i of [-3,3]){
  ball(boat,glow,i*1.28,2.46,s*1.21,.44,.63,.44)
  cyl(boat,glow,i*1.28,2.16,s*1.21,.15,.12)
 }
}
for(let s of [-1,1]){
 for(let i=-7;i<=7;i++){
  beam(boat,wood,[i*.548,2.79,s*1.04],[i*.548,2.96,s*1.58],.085)
 }
 for(let i of [-3,3]){
  for(let j=0;j<8;j++){
   const a=j*pi*.25
   cyl(boat,red,i*1.28+.188*Math.sin(a),2.46,s*1.21+.188*Math.cos(a),.025,.38)
  }
  cyl(boat,red,i*1.28,1.94,s*1.21,.056,.33)
 }
 for(let i of [-1,1]){
  block(boat,wood,i*4.27,1.24,s*.89,1.14,.075,.1)
  for(let k=0;k<4;k++)block(boat,brass,i*(3.76+k*.35),1.08,s*.89,.07,.35,.07)
 }
}
for(let k=-7;k<=7;k++){
 const z=k*.225
 block(boat,blue,0,3.43-z*z*.185,z,8.55,.13,.24)
 for(let s of [-1,1])beam(boat,blue,[s*4.18,3.43-z*z*.185,z],[s*4.74,3.67-z*z*.138,z],.19)
}
for(let k=-7;k<=7;k++)for(let s of [-1,1]){
 const z=k*.22
 ball(boat,brass,s*4.74,3.67-z*z*.138,z,.117,.12,.12)
}
for(let s of [-1,1])for(let j=-3;j<=3;j++){
 block(boat,brass,j*1.19,.99,s*1.155,.89,.046,.04)
}
block(boat,brass,0,3.59,0,9.3,.16,.16)
for(let i=-2;i<=2;i++)block(boat,0x85472b,i*1.2,1.09,0,.44,.54,1.93)
const foam=document.createElement('canvas')
foam.width=512;foam.height=48
const ink=foam.getContext('2d')
for(let j=0;j<8700;j++){
 const x=rand(),y=rand()
 ink.fillStyle='rgba(222,246,239,'+(.44*Math.sin(x*pi)*Math.sin(y*pi))+')'
 ink.fillRect(512*x,48*y+Math.sin(16*x)*4,1+rand()*14,rand()*3)
}
const whitecaps=new T.CanvasTexture(foam)
for(let side of [-1,1])for(let j=0;j<3;j++){
 const trail=mesh(boat,new T.PlaneGeometry(7.4+j*2,.68+j*.27),new T.MeshBasicMaterial({map:whitecaps,depthWrite:false,transparent:true,opacity:.175-j*.046}))
 trail.position.set(-5.1-j*1.6,.036,side*(2.05+j*.48))
 trail.rotation.order='YXZ';trail.rotation.x=-pi/2;trail.rotation.y=side*.22
}
batch(boat)
const routes=[
 [-680,-971,22,9,.022],[-541,-1060,113,68,.016],[-982,-930,116,251,.006],[-41,-1056,149,81,.011],
 [-952,196,103,92,.012],[-597,306,85,56,.014],[350,260,91,245,.008],[566,604,167,125,.011],
 [189,-264,174,62,.008],[-303,-270,76,102,.014],[772,785,80,46,.012],[-723,-1326,98,81,.009]
]
const fleet=routes.map((r,i)=>{
 const g=i?boat.clone():boat
 if(i)scene.add(g)
 g.scale.setScalar(i?.86+rand()*.57:1)
 return g
})
const flock=[]
const birdMat=new T.MeshLambertMaterial({color:0xfff8dc,side:T.DoubleSide})
for(let i=0;i<(lite?12:24);i++){
 const g=group(scene)
 ball(g,0xf9f6e9,0,0,0,.76,.23,.22)
 ball(g,0xf9f6e9,.34,.06,0,.26,.24,.23)
 block(g,0xd79643,.52,.053,0,.21,.044,.075)
 let wings=[]
 for(let s of [-1,1]){
  const w=group(g)
  const surf=new Surface()
  surf.quad([-.19,0,0],[.15,0,0],[.17,.13,.53*s],[-.14,.12,.61*s])
  surf.quad([-.14,.12,.61*s],[.17,.13,.53*s],[-.31,-.02,1.04*s],[-.37,-.04,.98*s])
  surf.draw(birdMat,w);wings.push(w)
 }
 flock.push({g,wings})
}
import {season} from './lotus.js'
const people=students(scene,camera)
const walkers=[]
// Closed walking circuits avoid teleporting and keep opposite lanes apart.
for(const side of [-1,1]){
 const a=Math.PI/2+.196,b=side*12
 const point=z=>[-1187.5+b*Math.cos(a)+z*Math.sin(a),-15-b*Math.sin(a)+z*Math.cos(a)]
 paths.push({line:[point(-19),point(36)],span:55,width:4.8,deck:()=>1.72})
}
for(const path of paths){
 if(path.span<15)continue
 const [[x,z],[u,v]]=path.line,dx=(u-x)/path.span,dz=(v-z)/path.span
 const r=Math.min(1.55,path.width*.21),inset=1+r,L=path.span-2*inset,curve=pi*r,loop=2*(L+curve)
 const position=dist=>{
  let s=((dist%loop)+loop)%loop
  const other=s>=L+curve
  if(other)s-=L+curve
  const a=Math.max(0,s-L)/r,sign=other?-1:1
  const k=inset+(other?L:0)+sign*(Math.min(L,s)+r*Math.sin(a)),off=sign*r*Math.cos(a)
  return [x+dx*k+dz*off,z+dz*k-dx*off,k]
 }
 const count=Math.min(12,Math.floor(loop/9.5)),start=rand()*loop
 for(let i=0;i<count;i++){
  const serial=walkers.length
  const person={phase:rand(),pack:rand()>.54,span:path.span,bag:0x785549,serial,
   motion:{id:serial,blend:1,route:{sample:position}}}
  walkers.push({path,person,position,offset:start+i*loop/count+rand()*.41,h:.93+rand()*.11})
 }
}
export function life(t,time,weather){
 season(weather)
 fleet.forEach((g,i)=>{
  const [x,z,w,d,v]=routes[i],a=i*2.1+t*v
  g.position.set(x+w*Math.cos(a),Math.sin(t*1.3+i)*.052,z+d*Math.sin(a))
  g.rotation.order='YXZ'
  g.rotation.y=Math.atan2(-d*Math.cos(a),-w*Math.sin(a))
  g.rotation.z=.012*Math.sin(t*.94+i)
 })
 flock.forEach(({g,wings},i)=>{
  const a=t*(i<8?.18:.069)+i*.28
  const r=(i<8?31:94)+i*1.6
  g.position.set((i<8?-633:-802)+Math.cos(a)*r,5+i*.7+1.13*Math.sin(2*a),(i<8?-953:210)+Math.sin(a)*r)
  g.rotation.y=-a-pi/2
  wings[0].rotation.x=.18+Math.sin(9*t+i)*(.26+.32*Math.sin(1.4*t+i));wings[1].rotation.x=-wings[0].rotation.x
 })
 people.begin()
 for(const {path,person,position,offset,h} of walkers){
  const dist=t*1.16+offset
  const [x,z,k]=position(dist)
  if(Math.abs(camera.position.x-x)>79||Math.abs(camera.position.z-z)>79)continue
  const [u,v]=position(dist+.145),a=Math.atan2(u-x,v-z)
  Object.assign(person.motion,{s:dist,x,z,dist})
  people.draw(person,x,.055+path.deck(k/path.span),z,a,h,t,time,weather)
 }
}
