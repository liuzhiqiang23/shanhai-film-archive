import * as T from 'three'
import {scene,camera,pi,park,lite} from './world.js'
import {paths} from './landmarks.js'
import {students} from './actors.js'
import routes from './data/proms.json'

const cast=students(scene,camera),walkers=[],idle=[]
let seed=5907
const rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
const pick=a=>a[Math.floor(rand()*a.length)]
let serial=0
function visitor(span,chat=false){
 return {serial:serial++,chat,span,phase:rand(),pack:rand()<.28,
  bag:pick([0x23303a,0x664435,0x344f54,0x483945,0x374032]),
  shirt:pick([0x456883,0xf6ede1,0xd2a172,0x9d3e29,0x304756,0x3e6559,0x927188,0xbcb6a4,0x333949,0x587687,0xe8d2bd,0xbe7462])}
}
// Separate walking lanes through the two open arches.
for(const side of [-1,1]){
 const a=pi/2+.196,b=side*12
 const point=z=>[-1187.5+b*Math.cos(a)+z*Math.sin(a),-15-b*Math.sin(a)+z*Math.cos(a)]
 paths.push({line:[point(-19),point(36)],span:55,width:4.8,deck:()=>1.77})
}
for(const [line,width,y] of routes){
 const [[x,z],[u,v]]=line
 paths.push({line,span:Math.hypot(u-x,v-z),width,deck:()=>y,trail:true})
}
for(const path of paths){
 if(path.span<15)continue
 const [[x,z],[u,v]]=path.line,dx=(u-x)/path.span,dz=(v-z)/path.span
 const r=Math.min(1.58,path.width*.207),inset=1+r,L=path.span-2*inset,curve=pi*r,loop=2*(L+curve)
 const position=dist=>{
  let s=((dist%loop)+loop)%loop
  const other=s>=L+curve
  if(other)s-=L+curve
  const a=Math.max(0,s-L)/r,sign=other?-1:1
  const k=inset+(other?L:0)+sign*(Math.min(L,s)+r*Math.sin(a)),off=sign*r*Math.cos(a)
  return [x+dx*k+dz*off,z+dz*k-dx*off,k]
 }
 const busy=Math.hypot(x+658,z+295)<24||Math.hypot(x+629,z-134)<17
 const count=Math.min(14,Math.max(1,Math.floor(loop/(busy?8.3:path.trail?19:10.9))))
 const speed=.92+rand()*.49,start=rand()*loop
 const bias=path.trail||path.deck(.5)===1.77||path.width<4?0:.045
 for(let i=0;i<count;i++){
  const person=visitor(path.span)
  person.motion={id:person.serial,blend:1,route:{sample:position}}
  walkers.push({path,person,position,offset:start+(i+.56*rand())*loop/count,h:.905+rand()*.147,speed,bias})
 }
 // Sightseers stay clear of both the traffic lanes and the parapet.
 if(!path.trail&&path.width>=8){
  for(const s of [-1,1]){
   const off=s*(path.width/2-1.01),k=path.span*(s>0?.38:.67)
   idle.push({x:x+dx*k+dz*off,z:z+dz*k-dx*off,y:path.deck(k/path.span)+bias,a:Math.atan2(s*dz,-s*dx),person:visitor(0)})
  }
 }
}
for(const k of [-1,1]){
 const a=pi/2+.196,s=k*6.87
 for(const delta of [-.77,.77]){
  const d=24+delta
  idle.push({x:-1187.5+s*Math.cos(a)+d*Math.sin(a),z:-15-s*Math.sin(a)+d*Math.cos(a),y:1.77,a:Math.atan2(-Math.sign(delta)*Math.sin(a),-Math.sign(delta)*Math.cos(a))+.25*k,person:visitor(0,true)})
 }
}
// A quiet conversation on the grass, outside the willow walking lanes.
for(const side of [-1,1]){
 const person=visitor(0,true)
 Object.assign(person,{pair:true,model:side<0?0:1,shirt:side<0?0xa75442:0x34536a,look:side*.25,tilt:side*.112})
 idle.push({x:-602+side*.598,z:159+side*.382,y:1.6,a:Math.atan2(-side*.84,-side*.54)-side*.29,person})
}
// Far silhouettes use one instanced draw. The same positions and colours are
// shared by the articulated models, including during a switch in detail.
const crowd=new T.InstancedMesh(new T.IcosahedronGeometry(.59,0),new T.MeshLambertMaterial(),3600)
crowd.frustumCulled=false;crowd.instanceMatrix.setUsage(T.DynamicDrawUsage)
scene.add(crowd)
const pose=new T.Object3D(),col=new T.Color()
function distant({x,y,z,a,h,p}){
 if(crowd.count>3590)return
 const c=Math.cos(a),s=Math.sin(a),dist=p.motion?.dist||0
 const step=p.motion?Math.sin(4.93*dist/h):0
 function body(u,v,w,r,H,d,color,bend=0){
  pose.position.set(x+h*(u*c+w*s),y+v*h,z+h*(w*c-u*s))
  pose.scale.set(r*h,H*h,d*h);pose.rotation.set(bend,a,0,'YXZ');pose.updateMatrix()
  crowd.setMatrixAt(crowd.count,pose.matrix);crowd.setColorAt(crowd.count++,col.set(color))
 }
 body(0,1.62,0,.222,.279,.231,0xb4826b)
 body(0,1.705,-.034,.239,.19,.244,0x271f20)
 body(0,1.154,0,.487,.76,.342,p.shirt)
 for(let side of [-1,1]){
  body(.105*side,.468,.117*side*step,.183,.957,.211,0x293343,-side*step*.268)
  body(.222*side,1.142,-.104*side*step,.12,.648,.114,p.shirt,side*step*.293)
 }
}
const forward=new T.Vector3()
export function visitors(t,time,weather){
 const cam=camera.position,limit=lite?204:337,visible=[]
 camera.getWorldDirection(forward)
 cast.begin();crowd.count=0
 if(cam.y<limit){
  function add(x,y,z,a,h,p){
   const dx=x-cam.x,dz=z-cam.z,d=dx*dx+dz*dz+(y-cam.y)**2
   if(d>limit*limit||dx*dx+dz*dz<.27&&Math.abs(cam.y-y-1.2)<1.25||dx*forward.x+dz*forward.z+(y+1-cam.y)*forward.y < -3)return
   visible.push({x,y,z,a,h,p,d})
  }
  for(const {path,person,position,offset,h,speed,bias} of walkers){
   if(Math.abs(path.line[0][0]-cam.x)>limit+path.span||Math.abs(path.line[0][1]-cam.z)>limit+path.span)continue
   const dist=t*speed+offset+.66*Math.sin(t*.29+person.phase*6.28)
   const [x,z,k]=position(dist)
   const [u,v]=position(dist+.117),a=Math.atan2(u-x,v-z)
   Object.assign(person.motion,{s:dist,x,z,dist})
   add(x,path.deck(k/path.span)+bias,z,a,h,person)
  }
  for(const {x,y,z,a,person} of idle)if(weather!==1||person.pair)add(x,y,z,a,person.pair?(person.model===0?.956:1.016):.99,person)
  visible.sort((a,b)=>a.d-b.d)
  for(const item of visible){
   const {x,y,z,a,h,p,d}=item
   if(d>(lite?33:64)**2||!cast.draw(p,x,y,z,a,h,t,time,weather))distant(item)
  }
 }
 crowd.instanceMatrix.needsUpdate=true
 if(crowd.instanceColor)crowd.instanceColor.needsUpdate=true
}
