import * as T from 'three'
import {scene,mesh,ball,cyl,group,batch,tau,pi,lite,rand,clock,snow} from './world.js'
// Sculpt radial ribs in each floating pad and curl the petal tip back.
function surface(nx,ny,point){
 const pos=[],col=[],idx=[]
 for(let i=0;i<=ny;i++)for(let j=0;j<=nx;j++){
  const [x,y,z,r,g,b]=point(i/ny,j/nx)
  pos.push(x,y,z);col.push(r,g,b)
  const n=i*(nx+1)+j
  if(i&&j)idx.push(n,n-1,n-nx-1,n-nx-1,n-1,n-nx-2)
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(pos,3))
 geo.setAttribute('color',new T.Float32BufferAttribute(col,3))
 geo.setIndex(idx);geo.computeVertexNormals()
 return geo
}
const leaf=surface(lite?32:64,5,(r,t)=>{
 const a=t*tau*.96,d=1+.046*Math.sin(7*a)+.031*Math.sin(11*a),rib=Math.cos(16*tau*t)
 const edge=r*r*rimHeight(a)
 const light=.7+.27*r+.25*Math.max(0,rib)**4
 return [r*d*Math.cos(a),.14*r+edge-.018*r*rib,r*d*Math.sin(a),light,light,light*.84]
})
function rimHeight(a){return .057*Math.sin(a*4)+.037*Math.cos(a*9)}
const petal=surface(6,8,(t,u)=>{
 const tip=1-t,side=2*u-1
 const x=.053*side*Math.sin(pi*(t**.85))**.72,y=t*.246
 const z=.067*Math.sin(pi*t)+.068*t**3-.022*side*side
 return [x,y,z,1-.29*tip,.12+.63*tip**.74,.21+.49*tip]
})
const pond=group(scene),mats=[0x478c52,0x82a646,0x528c5b,0x397c51,0xffffff].map(color=>{
 const m=new T.MeshLambertMaterial({color,side:T.DoubleSide,vertexColors:true,emissive:color===0xffffff?0x462030:0x091907})
 m.onBeforeCompile=s=>{
  s.uniforms.clock=clock;s.uniforms.winter=snow
  s.vertexShader='uniform float clock;\n'+s.vertexShader.replace('#include <begin_vertex>',`
    #include <begin_vertex>
    transformed.y+=.02*sin(instanceMatrix[3].x*2.+clock*1.7+position.x);
  `)
  s.fragmentShader='uniform float winter;\n'+s.fragmentShader.replace('#include <color_fragment>',`
    #include <color_fragment>
    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.83,.92,.94),.79*winter);
  `)
 }
 return m
})
for(let j=0;j<455;j++){
 const x=-647+rand()*37,z=-944+rand()*7+(x<-635?(x+635)*.51:0)
 const y=.054+rand()*.14,r=.18+rand()*.23
 const pad=mesh(pond,leaf,mats[j%4],x,y,z)
 pad.scale.set(r,r,r*(.83+rand()*.19))
 pad.rotation.set(.13*rand(),rand()*tau,.27*rand()-.13,'YXZ')
 if(j%8===0){
  const h=.4+rand()*.46
  cyl(pond,0x4e7830,x,h*.5,z,.018,h)
  ball(pond,0xffc640,x,h+.083,z,.095,.127,.095)
  const open=.38+rand()*.75
  for(let k=0;k<17;k++){
   const a=k*2.4
   const p=mesh(pond,petal,mats[4],x+.021*Math.sin(a),h,z+.021*Math.cos(a))
   p.rotation.set(k*.073*open,a,0,'YXZ')
   p.scale.setScalar(.76+k*.014)
  }
 }
}
batch(pond)
pond.traverse(o=>{if(o.isMesh)o.receiveShadow=true})
export function season(weather){pond.visible=weather!==2}
