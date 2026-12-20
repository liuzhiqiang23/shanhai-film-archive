// Distances in metres, road coordinates shared by geometry, signals and agents.
const {PI,abs,sin,cos,atan2,min,max,hypot,sqrt}=Math
const wrap=(s,l)=>s-l*Math.floor(s/l)
export const streets=[
 // north and south kerb alignments of the two neighbourhood circuits
 {z:-410,end:-400,w:12,label:'花园北街',cross:402},
 {z:-179,end:-207,w:10,label:'公园南街',cross:475},
 {z:42,end:55,w:12,label:'艺文街',cross:405},
 {z:383,end:368,w:12,label:'南苑街',cross:463}
]
export const axisZ=(street,x)=>street.z+(street.end-street.z)*max(0,x-365)/191
export const signals=[[-780,8,22],[-410,6,31],[-179,5,5],[42,6,7],[258,4.5,22],[318,4.5,48],[383,6,23],[680,10,10]].map(([z,r,offset])=>{
 const gate=z===258||z===318
 const cross=gate?z+(z===258?-1:1)*(r+3.61):z
 return {z,r,offset,gate,cross,edge:gate?0:r+3.61}
})
export const stopLine=(j,side)=>j.cross+side*(j.edge+3.42)
const stepTo=(v,target,amount)=>v+max(-amount,min(amount,target-v))
function signal(j,t){
 // A yellow interval and an empty junction separate each pair of movements.
 let f=wrap(t+j.offset,j.gate?60:53)
 j.phase=f
 j.main=f<21?2:f<24?1:0
 j.side=!j.gate&&f>=33&&f<46?(f<43?2:1):0
 j.walk=j.gate&&f>=31&&f<57
}
// Arc length, not the frame counter, drives the pose and wheel motion.
function path(points,straight=false){
 const seg=[]
 let length=0
 for(let i=1;i<points.length;i++){
  let [x,z]=points[i-1],[X,Z]=points[i],d=hypot(X-x,Z-z)
  if(d<1e-6)continue
  seg.push({x,z,s:length,dx:(X-x)/d,dz:(Z-z)/d})
  length+=d
 }
 function sample(s){
  s=wrap(s,length)
  let lo=0,hi=seg.length
  while(lo+1<hi){let mid=(lo+hi)>>1;if(seg[mid].s<=s)lo=mid;else hi=mid}
  let p=seg[lo]
  return [p.x+p.dx*(s-p.s),p.z+p.dz*(s-p.s)]
 }
 function place(p,r){
  const [x,z]=sample(p.s)
  p.x=x;p.z=z
  if(straight){p.a=seg[0].dz>0?0:PI;return}
  const [X,Z]=sample(p.s+r),[u,v]=sample(p.s-r)
  p.a=atan2(X-u,Z-v)
 }
 function closest(x,z){
  let s=0,best=Infinity
  for(let i=0;i<seg.length;i++){
   let p=seg[i],u=x-p.x,v=z-p.z,l=(seg[i+1]?.s??length)-p.s
   let d=max(0,min(l,u*p.dx+v*p.dz)),q=(u-p.dx*d)**2+(v-p.dz*d)**2
   if(q<best){best=q;s=p.s+d}
  }
  return s
 }
 return {length,place,sample,closest,straight}
}
function circuit(points){
 const coords=[],turns=[]
 for(let i=0;i<points.length;i++){
  let [x,z,r=0]=points[i],ends=[points.at(i-1),points[(i+1)%points.length]].map(([u,v])=>{
   let f=r/hypot(u-x,v-z)
   return [(u-x)*f,(v-z)*f]
  })
  const [[a,b],[c,d]]=ends
  if(r)turns.push([x,z,r,Math.sign(a*d-b*c)])
  for(let j=0;j<=(r?60:0);j++){
   let t=j/60,h=(1-t)**2
   coords.push([x+a*h+c*t*t,z+b*h+d*t*t])
  }
 }
 let route=path([...coords,coords[0]])
 route.turns=turns.map(([x,z,r,dir])=>[route.closest(x,z),r,dir])
 return route
}
// Oval walk with continuous tangent at the two returns.
function walk(x,z,X,Z,r){
 let a=atan2(Z-z,X-x),coords=[]
 for(const [u,v,b] of [[X,Z,a],[x,z,a+PI]])for(let i=0;i<=32;i++){
  coords.push([u+r*sin(b+PI*i/32),v-r*cos(b+PI*i/32)])
 }
 return path([...coords,coords[0]])
}
export function simulation(){
 const lights=signals.map(j=>({...j})),cars=[],people=[],lanes=[],crossings=[]
 const junction=z=>lights.find(j=>j.z===z)
 function fleet(path,n,cruise,stops,buses=false){
  const {length:l,closest}=path
  const lane={path,cars:[],limits:stops.map(([x,z,id,phase,clearance,box])=>({s:closest(x,z),j:junction(id),phase,clearance,box})),zebras:[]}
  lanes.push(lane)
  for(let i=0;i<n;i++){
   const bus=buses&&i%6===2,half=bus?5.24:2.34
   let s=wrap((i+.34+.13*sin(i*16.1))*l/n,l)
   for(const line of lane.limits)if(wrap(s-line.s+9,l)<line.clearance+14)s=line.s-half-1.5
   const v={id:cars.length,s,bus,half,width:bus?2.94:2.2,cruise:cruise*(bus?.83:.98+.06*sin(i*13)),v:0,travel:0,steer:0,blink:0,brake:false,held:null,lane}
   lane.cars.push(v);cars.push(v)
  }
  lane.cars.sort((a,b)=>a.s-b.s)
  for(let i=n-2;i>=0;i--){
   let a=lane.cars[i],b=lane.cars[i+1]
   a.s=min(a.s,b.s-a.half-b.half-3)
  }
  for(let i=0;i<n;i++){
   let p=lane.cars[i];p.leader=lane.cars[(i+1)%n]
   path.place(p,1.25)
  }
  return lane
 }
 // Through traffic enters and leaves beyond the navigable portion of the city.
 for(let [x,s,n,speed] of [[283.91,1,43,10],[288.51,1,46,12],[295.49,-1,46,11.4]]){
  const route=path([[x,-2250*s],[x,2250*s]],true)
  const stops=lights.map(j=>[x,stopLine(j,-s),j.z,'main',j.gate?9:31,j.gate?6.6:0])
  fleet(route,n,speed,stops,x<285)
 }
 // Nested opposite flows turn between the avenue, the service road and the east street.
 for(let pair of [0,2]){
  const top=streets[pair],bottom=streets[pair+1],t=top.z,b=bottom.z
  const r=top.w*.218,q=bottom.w*.218
  let outer=circuit([[300.09,t+r,6.85],[365,t+r,7],[553.7,axisZ(top,553.7)+r,6.4],[553.7,axisZ(bottom,553.7)-q,6.4],[365,b-q,7],[300.09,b-q,6.65]])
  let inner=circuit([[315.2,t-r,9.2],[315.2,b+q,9.2],[365,b+q,7],[558.3,axisZ(bottom,558.3)+q,11],[558.3,axisZ(top,558.3)-r,11],[365,t-r,7]])
  // The outer circuit approaching the campus gates observes both lights.
  const stops=[[300.09,stopLine(junction(t),1),t,'main',28],[332,b-q,b,'main',39,21]]
  if(pair)for(let z of [318,258])stops.push([300.09,stopLine(junction(z),1),z,'main',9,6.6])
  const A=fleet(outer,pair?24:17,8.6,stops)
  const B=fleet(inner,pair?17:13,7.7,[[332,t-r,t,'side',33],[315.2,stopLine(junction(b),-1),b,'side',37]])
  for(const road of [top,bottom]){
   let x=road.cross,z=axisZ(road,x)
   let zebra={x,z,road,walkers:[],lanes:[A,B],reserved:false}
   crossings.push(zebra)
   for(const lane of zebra.lanes)lane.zebras.push({s:lane.path.closest(x,z),zebra})
  }
 }
 function addWalker(route,s,h,pace,y,kind,gate=null){
  let p={id:people.length,route,s,pace,y,h,kind,gate,v:pace,dist:0,blend:1,waiting:0}
  people.push(p);route.place(p,.19)
  return p
 }
 // Each cohort follows one closed walk. Headway is measured around the loop, including bends.
 function stream(x,z,X,Z,r,n,y,kind){
  const route=walk(x,z,X,Z,r),group=[]
  for(let i=0;i<n;i++){
   let j=people.length
   let p=addWalker(route,(i+.42+.26*sin(4.17*i))*route.length/n,.935+.123*(.5+.5*sin(j*7.13)),1.26+.074*cos(j*2.89),y,kind)
   group.push(p)
  }
  group.sort((a,b)=>a.s-b.s)
  group.forEach((p,i)=>p.ahead=group[(i+1)%n])
 }
 stream(-199,263.41,184,263.41,1.02,48,.206,'avenue')
 stream(-202,312.11,183,312.11,.88,32,.206,'lawn')
 stream(-277,268,-277,306,1.66,10,.143,'library')
 stream(58,271,58,304,.92,7,.163,'flag')
 stream(70.4,271,70.4,304,.92,7,.163,'flag')
 for(let [x,z,Z] of [[51,-39,71],[77,128,229],[165.8,-163,77],[-162.9,-169,-69]]){
  stream(x,z,x,Z,.63,Math.round((Z-z)/9),.078,'campus')
 }
 for(let [z,Z] of [[-652,-423],[-397,-192],[-165,28],[56,370],[396,641]])stream(328.86,z,328.86,Z,.76,Math.round((Z-z)/12),.19,'shops')
 for(let j of lights)if(j.gate){
  const route=walk(278.7,j.cross,306.2,j.cross,.78)
  for(let i=0;i<2;i++){
   const p=addWalker(route,i*route.length/2,1,1.47,.16,'signal',j)
   p.v=0;p.blend=0
  }
 }
 for(const zb of crossings){
  const {x,z}=zb,route=walk(x,z-10,x,z+10,.86)
  let p=addWalker(route,(x%7)*.35,1,1.32,.141,'yield')
  p.zebra=zb;zb.walkers.push(p)
 }
 // Walking along the rows of shops does not cross either the zebra or the side junctions.
 for(let road of streets)for(let side of [-1,1]){
  let a=road.cross+6,b=542
  if(a>455){a=372;b=road.cross-6}
  stream(a,axisZ(road,a)+side*8.3,b,axisZ(road,b)+side*8.3,.64,13,.16,'street')
 }
 let time=0
 function step(dt,weather=0){
  time+=dt
  for(let j of lights)signal(j,time)
  // Keep the crossing reserved for the full crossing, even if vehicles arrive late.
  for(let zb of crossings){
   let p=zb.walkers[0],u=abs(p.z-zb.z)
   if(u>9.26)zb.reserved=false
   if(u<9.21&&(zb.z-p.z)*cos(p.a)>0&&!zb.reserved){
    zb.reserved=zb.lanes.every(lane=>{
     let s=lane.zebras.find(q=>q.zebra===zb).s
     return lane.cars.every(v=>{
      let d=wrap(s-v.s+12,lane.path.length)-12
      return d< -v.half-2.5||d>v.half+3+v.v*.28+v.v*v.v/6.2
     })
    })
   }
  }
  for(let p of people){
   let limit=100,goal=p.pace*(1+.028*sin(.9*time+p.id*2.3))
   if(p.ahead)limit=wrap(p.ahead.s-p.s,p.route.length)-1.16
   if(p.gate){
    const f=p.gate.phase
    const newLeg=sin(p.a)>0?p.x<279.46:p.x>305.44
    if(newLeg&&!(f>=31&&f<34.25))limit=sin(p.a)>0?279.42-p.x:p.x-305.48
    p.y=.162-.014*min(1,max(0,(p.x-280)*2),max(0,(304.3-p.x)*2))
   }else if(p.zebra){
    let zb=p.zebra
    p.y=.143+.017*min(1,max(0,abs(p.z-zb.z)-zb.road.w/2))
    if(!zb.reserved&&(zb.z-p.z)*cos(p.a)>0)limit=abs(p.z-zb.z)-7.92
   }
   goal=min(goal,sqrt(max(0,3.6*limit)))
   const next=stepTo(p.v,goal,dt*1.92)
   const ds=max(0,min(limit,(p.v+next)*.5*dt))
   p.v=ds<1e-7?0:next;p.dist+=ds;p.s=wrap(p.s+ds,p.route.length)
   p.blend=stepTo(p.blend,min(1,p.v/p.pace*1.3),dt*3.6)
   p.waiting=p.v<.02?p.waiting+dt:0
   p.route.place(p,.21)
  }
  for(const lane of lanes){
   const {path,limits,zebras}=lane,l=path.length
   for(let v of lane.cars){
    let lead=v.leader,gap=wrap(lead.s-v.s,l)-v.half-lead.half-1.85
    let target=v.cruise*[1,.87,.77][weather],hard=gap,reason=null
    // A braking envelope accounts for the speed of the car in front.
    let follow=sqrt(max(0,lead.v**2+5.2*max(0,gap-.96*v.v)))
    if(follow<target){target=follow;reason='queue'}
    function stopAt(d,why){
     let q=sqrt(max(0,5.25*d))
     if(q<target){target=q;reason=why}
     hard=min(hard,d)
    }
    for(let line of limits){
     let d=wrap(line.s-v.s-v.half,l)
     if(d>75)continue
     const state=line.j[line.phase]
     // Reserve room for our rear bumper past the crosswalk or conflicting turn even if the queue stops.
     if(line.box&&gap<d+line.box+v.half*2){
      stopAt(d-.75,'queue')
      continue
     }
     if(v.commit===line)continue
     if(state===1&&d<v.v**2/6+.45&&v.v>1){v.commit=line;continue}
     if(!state||state===1)stopAt(d-.75,'signal')
     else if(gap<d+line.clearance&&lead.v<1.8)stopAt(d-.75,'queue')
    }
    if(v.commit&&wrap(v.s+v.half-v.commit.s,l)<l/2)v.commit=null
    for(let {s,zebra} of zebras)if(zebra.reserved){
     const d=wrap(s-v.s,l)
     if(d<60)stopAt(d-3-v.half,'yield')
    }
    v.blink=0
    for(const [s,r,dir] of path.turns||[]){
     const d=wrap(s-v.s+20,l)-20
     if(r===7)continue
     if(d>=-r&&d<23){
      v.blink=dir
      target=min(target,sqrt(3.95**2+4.2*max(0,d-r)))
     }
    }
    v.held=reason
    const next=stepTo(v.v,target,dt*(v.v>target?3.35:v.bus?1.36:2.05))
    v.brake=next<v.v-.003||next<.18
    v.ds=max(0,min(hard,(next+v.v)*.5*dt));v.speed=v.ds<1e-7?0:next
   }
   for(let v of lane.cars){
    v.v=v.speed;v.s=wrap(v.s+v.ds,l);v.travel+=v.ds
    const heading=v.a
    path.place(v,1.24)
    if(v.ds>.0001)v.steer=stepTo(v.steer,Math.atan(2.72*sin(v.a-heading)/v.ds),dt*1.76)
   }
  }
 }
 for(let j of lights)signal(j,0)
 return {people,cars,lights,crossings,step,get time(){return time}}
}
