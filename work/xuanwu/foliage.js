import * as T from 'three'
import {park,scene,pi,tau,lite,rand,clock,mat,bark,snow,group,beam,batch,V} from './world.js'
export const detailed=([x,z])=>
 Math.hypot(x+637,z+925)<84||Math.hypot(x+680,z+299)<90||
 Math.hypot(x+622,z+545)<94||Math.hypot(x+1187,z+16)<76||
 Math.hypot(x+670,z+152)<45||Math.hypot(x+561,z+422)<42

export function bowed(n){
 const g=new T.PlaneGeometry(1,1,n,n)
 const p=g.attributes.position
 for(let i=0;i<p.count;i++){
  const x=p.getX(i),y=p.getY(i)
  p.setZ(i,.36*(.5-2*x*x-1.1*y*y)+.04*Math.sin(x*13+y*9))
 }
 g.computeVertexNormals()
 return g
}
function leaves(kind){
 const cv=document.createElement('canvas')
 cv.width=cv.height=512
 const c=cv.getContext('2d')
 const palette=[['#163c2e','#37572a','#5e873c','#9fae4c','#cbd976'],
 ['#365125','#64782e','#8fa13c','#afc354','#c5d96b'],
 ['#a45463','#cb7a8c','#efabbc','#ffd7da','#ffefe8'],
 ['#112f27','#25402d','#3f6738','#598845','#78a04e'],
 ['#9a4214','#bd6b23','#e59c28','#fac14a','#ffd76a']][kind]
 const bloom=kind===2
 c.lineCap='round'
 const twigs=[]
 for(let j=0;j<84;j++){
  const a=rand()*tau,r=Math.sqrt(rand()),x=256+196*r*Math.cos(a),y=256+165*r*Math.sin(a)
  twigs.push([x,y])
  c.strokeStyle=bloom?'#74474a':'#4c482b'
  c.lineWidth=1.6+rand()*3;c.beginPath();c.moveTo(256,345)
  c.quadraticCurveTo(256+(x-256)*.38,y+62,x,y);c.stroke()
 }
 for(const [x,y] of twigs.sort((a,b)=>b[1]-a[1])){
  for(let j=0;j<102;j++){
   const a=rand()*tau,r=Math.sqrt(rand())*48,dx=r*Math.cos(a),dy=r*Math.sin(a)
   const level=Math.floor(2+(256-y)*.006-dy*.04+rand()*2-.65)
   c.fillStyle=palette[Math.min(4,Math.max(0,level))]
   c.beginPath();c.ellipse(x+dx,y+dy,bloom?3.6+rand()*4:5+rand()*7,2+rand()*3,a,0,tau);c.fill()
   if(bloom&&j%4===0){
    for(let k=0;k<5;k++){
     let t=tau*k/5
     c.beginPath();c.ellipse(x+dx+4*Math.cos(t),y+dy+4*Math.sin(t),4,2.85,t,0,tau);c.fill()
    }
    c.fillStyle='#d18262';c.fillRect(x+dx,y+dy,2,2)
   }
  }
 }
 if(kind===1)for(let j=0;j<89;j++){
  const x=58+390*rand(),l=rand()*159
  for(let i=0;i<l;i+=4){c.fillStyle=palette[1+Math.floor(rand()*3)];c.fillRect(x+Math.sin(.041*i)*3,336+i,2,11)}
 }
 const tex=new T.CanvasTexture(cv)
 tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=4
 return tex
}
export function woodland(shrubs,pines){
 const parts=[[],[],[],[],[]],wood=group(scene)
 for(const tree of park.trees){
  if(!detailed(tree))continue
  const [x,z,hh,k]=tree,h=hh*.108,y=1.57,spread=k===3?.31:.46
  const pt=(a,r,b)=>[x+h*r*Math.sin(a),y+h*b,z+h*r*Math.cos(a)]
  const base=pt(0,0,-.01),fork=pt(x,.022,.31),tip=pt(z,.045,.73)
  beam(wood,bark,base,fork,h*.048);beam(wood,bark,fork,tip,h*.033)
  const n=lite?7:12
  for(let i=0;i<n;i++){
   const a=i*2.39996+x,j=i/n,r=(.75+.23*rand())*spread*(1-j**1.5)
   const b=.46+.41*j+.08*rand(),bend=pt(a-.26,r*.57,b-.158),end=pt(a,r,b)
   beam(wood,bark,pt(x,.022,.29+j*.34),bend,h*.021)
   beam(wood,bark,bend,end,h*.012)
   const size=h*(.36+.23*rand())
   for(let t=0;t<2;t++)parts[k].push([...end,size,k===1?size*1.28:size*.78,a+t*1.61,t?-.79:-.23])
  }
 }
 batch(wood)
 wood.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true})
 for(const [x,y,z,w,h,d,a] of shrubs){
  for(let j=0;j<2;j++)parts[0].push([x,y,z,w*1.54,1.67*h,a+j*1.54,-.43+rand()*.62])
 }
 for(const [x,y,z,w,h,d,a] of pines){
  for(let j=0;j<3;j++)parts[3].push([x,y,z,w*1.55,h*1.37,a+j*1.07,-.28-.24*j])
 }
 const geo=bowed(lite?2:4),pose=new T.Object3D()
 parts.forEach((items,kind)=>{
  if(!items.length)return
  const m=mat(0xffffff,leaves(kind));m.alphaTest=.32
  m.onBeforeCompile=shader=>{
   shader.uniforms.breeze=clock;shader.uniforms.ice=snow
   shader.vertexShader='uniform float breeze;\n'+shader.vertexShader.replace('#include <begin_vertex>',`
    #include <begin_vertex>
    transformed.x+=sin(breeze*1.57+instanceMatrix[3].x*.66+uv.y*3.)*.016*uv.y;
   `)
   shader.fragmentShader='uniform float ice;\n'+shader.fragmentShader.replace('#include <map_fragment>',`
    #include <map_fragment>
    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.88,.93,1.),ice*smoothstep(.03,.27,diffuseColor.g));
   `)
  }
  const pack=new T.InstancedMesh(geo,m,items.length)
  items.forEach(([x,y,z,w,h,a,b],i)=>{
   pose.position.set(x,y,z);pose.rotation.set(b,a,rand()*.63-.32,'YXZ')
   pose.scale.set(w,h,w);pose.updateMatrix();pack.setMatrixAt(i,pose.matrix)
   pack.setColorAt(i,new T.Color().setScalar(.77+rand()*.58))
  })
  pack.receiveShadow=true;pack.castShadow=!lite
  scene.add(pack)
 })
}