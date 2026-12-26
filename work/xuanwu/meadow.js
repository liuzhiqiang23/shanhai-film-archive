import * as T from 'three'
import {scene,park,tau,clock,lite,snow,mat,group,batch,block,eachLine,lerp,glow,cyl,beam} from './world.js'
import {understory} from './botany.js'
import {detailed} from './foliage.js'
let seed=8192
const random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
// Test the water polygon, including islands, before placing verge props.
const water=new Path2D(),g=document.createElement('canvas').getContext('2d')
for(const ring of park.rings){
 water.moveTo(...ring[0])
 for(const pt of ring)water.lineTo(...pt)
 water.closePath()
}
const roadGrid=new Map()
function nearby(x,z){return Math.floor(x/16)*1024+Math.floor(z/16)}
for(const [l,w] of [...park.roads,...park.bridges])eachLine(l,(x,z,u,v,L)=>{
 for(let i=Math.floor((Math.min(x,u)-9)/16);i<=Math.floor((Math.max(x,u)+9)/16);i++)
  for(let j=Math.floor((Math.min(z,v)-9)/16);j<=Math.floor((Math.max(z,v)+9)/16);j++){
   const key=i*1024+j
   if(!roadGrid.has(key))roadGrid.set(key,[])
   roadGrid.get(key).push([x,z,(u-x)/L,(v-z)/L,L,w])
  }
})
function clear(x,z,margin){
 for(const [ax,az,dx,dz,L,w] of roadGrid.get(nearby(x,z))||[]){
  const k=Math.max(0,Math.min(L,(x-ax)*dx+(z-az)*dz))
  if((ax+k*dx-x)**2+(az+k*dz-z)**2<(w*.5+margin)**2)return false
 }
 return true
}
// Clumps of arching leaves, dark at the base. Use real ribbons close to the
// promenade and do not spend fragment shading on distant blades.
function tufts(items,reed){
 const p=[],color=[],indices=[]
 for(let i=0;i<(lite?7:15);i++){
  const a=i*2.399+.18*random(),len=.39+random()*.78
  const dx=Math.cos(a),dz=Math.sin(a),r=random()*.27,lean=.12+random()*.49
  const widths=[.028,.031,.003],start=p.length/3
  for(let j=0;j<3;j++){
   const t=j*.5,w=widths[j],k=r+lean*t*t
   for(const s of [-1,1]){
    p.push(dx*k+s*w*dz,len*t*(1.25-.34*t*t),dz*k-s*w*dx)
    const light=[.19,.68,1.09][j]*[.84,1.14][s>0?0:1]
    color.push(light,light,light*.81)
   }
   if(j){let n=start+j*2;indices.push(n-2,n-1,n,n-1,n+1,n)}
  }
 }
 const g=new T.BufferGeometry()
 g.setAttribute('position',new T.Float32BufferAttribute(p,3))
 g.setAttribute('color',new T.Float32BufferAttribute(color,3))
 g.setIndex(indices);g.computeVertexNormals()
 const m=mat(0xffffff);m.vertexColors=true
 m.onBeforeCompile=sh=>{
  sh.uniforms.t=clock;sh.uniforms.ice=snow
  sh.fragmentShader=sh.fragmentShader.replace('#include <opaque_fragment>',`
   // Soft two-sided transmission through the blades.
   outgoingLight+=hemisphereLights[0].skyColor*(diffuseColor.rgb*.36+vec3(.014,.022,.006));
   #include <opaque_fragment>
  `)
  sh.vertexShader='uniform float t,ice;\n'+sh.vertexShader.replace('#include <begin_vertex>',`
   #include <begin_vertex>
   vec3 base=instanceMatrix[3].xyz;
   float farAway=smoothstep(85.,172.,distance(base,cameraPosition));
   transformed.x+=position.y*position.y*(.104*sin(t*2.1+dot(base.xz,vec2(.61,.85)))+.056);
   transformed.y*=1.-.78*ice;
   transformed*=1.-farAway;
  `)
 }
 const o=new T.InstancedMesh(g,m,items.length),pose=new T.Object3D()
 items.forEach(([x,y,z,h],i)=>{
  const w=h*(reed?.34:1.32)
  pose.position.set(x,y,z);pose.rotation.y=random()*tau
  pose.scale.set(w,h,w);pose.updateMatrix()
  o.setMatrixAt(i,pose.matrix)
  o.setColorAt(i,new T.Color([0x719334,0x638441,0x45612e,0x99a94e,0x778c37][Math.floor(random()*5)]))
 })
 scene.add(o);o.receiveShadow=true
}
const grass=[],rushes=[],petals=[]
for(const tree of park.trees){
 if(!detailed(tree))continue
 const [x,z]=tree
 for(let j=0;j<(lite?5:13);j++){
  const u=x+random()*4-2,v=z+random()*4-2
  if(!g.isPointInPath(water,u,v,'evenodd')&&clear(u,v,.23))grass.push([u,1.57,v,.18+random()*.53])
 }
}
const furniture=group(scene)
for(const [line,w] of park.roads){
 if(w>5)continue
 let distance=0,next=9+random()*27
 eachLine(line,(x,z,u,v,L,a)=>{
  if(!detailed([x,z])&&!detailed([u,v]))return
  // The forecourt has its own paving above the mapped walks.
  if(Math.hypot(x+1187.5,z+15)<68||Math.hypot(u+1187.5,v+15)<68)return
  const point=(s,r)=>[lerp(x,u,s/L)+Math.sin(a)*r,lerp(z,v,s/L)+Math.cos(a)*r]
  const cherry=park.trees.some(([tx,tz,h,k])=>k===2&&Math.hypot(tx-(x+u)*.5,tz-(z+v)*.5)<L*.45+9)
  const y=1.64+w*.006
  for(const sign of [-1,1]){
   const n=Math.ceil(L/1.3)
   for(let i=0;i<n;i++){
    const [px,pz]=point((i+.5)*L/n,sign*(w/2-.037))
    if(clear(px+sign*Math.sin(a)*.36,pz+sign*Math.cos(a)*.36,.04))
     block(furniture,i%3===1?0x897c69:0x978b76,px,y-.024,pz,L/n-.016,.114,.14,a)
   }
   if(cherry&&L<85){
    for(let i=0;i<L*(lite?3:11);i++){
     const [px,pz]=point(random()*L,sign*(w*.5-.12-random()**3*(w*.46-.12)))
     petals.push([px,y+.004+random()*.004,pz])
    }
   }
  }
  for(const sign of [-1,1])for(let s=random();s<L;s+=lite?.69:.27){
   const [px,pz]=point(s,sign*(w/2+.22+random()*.55))
   if(!g.isPointInPath(water,px,pz,'evenodd')&&clear(px,pz,.14)&&random()>.17)grass.push([px,1.57,pz,.16+random()*.34])
  }
  if(distance+L>next&&L>5){
   const at=Math.max(1.7,Math.min(next-distance,L-1.7)),[px,pz]=point(at,w*.5+1.17)
   next=distance+at+29+random()*47
   if(!g.isPointInPath(water,px,pz,'evenodd')&&clear(px,pz,.87)&&!park.trees.some(([tx,tz])=>(tx-px)**2+(tz-pz)**2<2.3)){
    const g=group(furniture,px,1.59,pz,a)
    for(let j=0;j<5;j++)block(g,0x915d33,0,.45,j*.102-.2,1.87,.05,.088)
    for(let j=0;j<3;j++)block(g,0x976138,0,.61+j*.118,.23+j*.021,1.87,.093,.051)
    for(let k of [-1,1]){
     const x=k*.71
     for(let s of [-1,1])block(g,0x303b3c,x,.21,s*.157,.077,.45,.071)
     block(g,0x303b3c,x,.4,0,.078,.06,.54)
     beam(g,0x303b3c,[x,.41,.205],[x,.92,.319],.06)
    }
   }
  }
  distance+=L
 })
}
for(const ring of park.rings)eachLine(ring,(x,z,u,v,L)=>{
 if(!detailed([x,z])&&!detailed([u,v]))return
 for(let s=0;s<L;s+=lite?.85:.38){
  const a=lerp(x,u,s/L),b=lerp(z,v,s/L)
  if(Math.sin(a*.42+b*.24)+.34*Math.sin(b*.77)<.1||!clear(a,b,1.35))continue
  for(let i=0;i<3;i++)rushes.push([a+random()*1.14-.57,1.37,b+random()*1.14-.57,.38+random()*1.01])
 }
})
// Real multi-leaf plants restrict their footprints to clear verge pockets.
const groundCover=[]
let local=746
const vary=()=>((local=Math.imul(local,1664525)+1013904223>>>0)/4294967296)
for(const [cx,cz,R] of [[-660,-284,24],[-614,145,28],[-641,-919,21],[-674,-307,16],[-598,-526,16],[-642,-551,18]]){
 for(let n=0;n<69;n++){
  const a=vary()*tau,r=R*Math.sqrt(vary()),x=cx+Math.cos(a)*r,z=cz+Math.sin(a)*r
  if(!clear(x,z,.8)||g.isPointInPath(water,x,z,'evenodd')||Math.hypot(x+636,z+908)<7.8)continue
  if(n%3===0)groundCover.push([x,z,.45+.59*vary(),vary()*tau,0,+(vary()>.5)])
  for(let b=0;b<2;b++){
   const u=x+vary()-.5,v=z+vary()-.5
   if(clear(u,v,.22)&&!g.isPointInPath(water,u,v,'evenodd'))groundCover.push([u,v,.19+.29*vary(),vary()*tau,1,+(vary()>.5)])
  }
 }
}
// Fine grass and border plants break up the open turf along the willow walk.
for(let i=0;i<(lite?760:2600);i++){
 const x=-602+26*(vary()-.5),z=159+17*(vary()-.5)
 const drift=Math.sin(.73*x+.84*z)+Math.cos(x*2.13-z*1.8)*.52
 if(g.isPointInPath(water,x,z,'evenodd')||!clear(x,z,.29)||Math.hypot(x+602,z-159)<.91)continue
 if(drift>.94&&i%12===0&&Math.hypot(x+602,z-159)>3.7)groundCover.push([x,z,.24+.34*vary(),vary()*tau,i%24?1:0,+(vary()>.5)])
 grass.push([x,1.59,z,.04+(.056+drift*.033)*vary()])
}
understory(groundCover.filter(([x,z])=>Math.hypot(x+602,z-159)>2.6))
tufts(grass,false);tufts(rushes,true)
const pink=mat(0xffffff)
pink.onBeforeCompile=sh=>{
 sh.uniforms.ice=snow
 sh.vertexShader='uniform float ice;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n transformed*=1.-ice;')
}
const fall=new T.InstancedMesh(new T.CircleGeometry(1,5),pink,petals.length)
const bud=new T.Object3D()
petals.forEach(([x,y,z],i)=>{
 bud.position.set(x,y,z);bud.rotation.set(-Math.PI/2,.1,random()*tau)
 const r=.009+random()*.023
 bud.scale.set(r,r*.68,r);bud.updateMatrix()
 fall.setMatrixAt(i,bud.matrix)
 fall.setColorAt(i,new T.Color([0xedbcbc,0xf5ddd4,0xe896a6,0xd48481][i%4]))
})
fall.receiveShadow=true;scene.add(fall)
batch(furniture)
furniture.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true})
