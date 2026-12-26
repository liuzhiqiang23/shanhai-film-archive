import * as T from 'three'
import {park,scene,mesh,mat,turf,pavement,stone,Surface,eachLine,pi,tau,rand,pick,night,snow,clock,lite,group,batch,block,glow,lerp} from './world.js'
import {canopy,cell} from './botany.js'
import {detailed,bowed,foliageLight} from './foliage.js'
const ground=new Surface(),shore=new Surface(),walk=new Surface(),lanes=new Surface()
ground.cap([[-7400,-7400],[7400,-7400],[7400,7400],[-7400,7400]],[park.rings[0]],1.6)
park.rings.slice(1).forEach(r=>ground.cap(r,[],1.6))
ground.draw(turf).receiveShadow=true
// Understorey and large-scale canopy shadows pick up where the high-resolution
// local shadow map ends, including during aerial views.
function grove(){
 const cv=document.createElement('canvas'),n=lite?1536:3072
 cv.width=cv.height=n
 const ctx=cv.getContext('2d')
 ctx.scale(n/3584,n/3584);ctx.translate(1792,1792)
 ctx.fillStyle='#000';ctx.fillRect(-1792,-1792,3584,3584)
 const stamp=document.createElement('canvas');stamp.width=stamp.height=64
 const g=stamp.getContext('2d'),grad=g.createRadialGradient(32,32,1,32,32,31)
 grad.addColorStop(0,'#ffffffd6');grad.addColorStop(.47,'#ffffff91');grad.addColorStop(1,'#ffffff00')
 g.fillStyle=grad;g.fillRect(0,0,64,64)
 for(const [x,z,hh,k] of park.trees){
  const r=hh*(k===3?.043:.062)
  ctx.drawImage(stamp,x-r,z-r,2*r,2*r)
 }
 const map=new T.CanvasTexture(cv);map.flipY=false
 for(const m of [turf,stone,pavement]){
  const old=m.onBeforeCompile
  m.onBeforeCompile=function(sh,r){
   old.call(this,sh,r)
   Object.assign(sh.uniforms,{groveMap:{value:map},nightShade:night})
   sh.fragmentShader='uniform sampler2D groveMap;uniform float nightShade;\n'+sh.fragmentShader.replace('#include <opaque_fragment>',`
    if(abs(wn.y)>.8&&wp.y<2.5){
     vec2 loc=wp.xz/3584.+.5;
     float root=texture2D(groveMap,loc).r;
     float castShade=texture2D(groveMap,loc+vec2(-.00195,.00126)).r;
     float shade=smoothstep(.0,.89,castShade+grit*.47);
     outgoingLight*=mix(vec3(1.),vec3(1.14,.79,.59),smoothstep(.46,.97,root+grit*.41));
     outgoingLight*=(1.-root*.38)*(1.-shade*.36*(1.-rain*.5-nightShade*.23));
    }
    #include <opaque_fragment>
   `)
  }
 }
}
grove()
for(const ring of park.rings)eachLine(ring,(x,z,u,v,l)=>{
 shore.quad([x,-.2,z],[u,-.2,v],[u,1.63,v],[x,1.63,z],l,1.8)
})
shore.draw(stone)
for(const [line,width] of park.roads){
 const surface=width>=6?lanes:walk
 eachLine(line,(x,z,u,v,l,a)=>{
  const w=width*.5,dx=w*Math.sin(a),dz=w*Math.cos(a),y=1.64+width*.006
  surface.quad([x-dx,y,z-dz],[u-dx,y,v-dz],[u+dx,y,v+dz],[x+dx,y,z+dz],l,width)
 })
}
// Keep paths visible when viewed from hundreds of metres above.
const pathTop=walk.draw(stone),laneTop=lanes.draw(pavement)
pathTop.receiveShadow=laneTop.receiveShadow=true
pavement.polygonOffset=true;pavement.polygonOffsetUnits=-1
import './skyline.js'
import './hills.js'
// Local hills to the north and south.
for(const [cx,cz,rx,rz,h] of [[650,1280,370,360,58],[-870,1130,420,380,56],[-405,1020,159,122,29],[1300,-3150,2400,1050,182]]){
 const g=new T.PlaneGeometry(2*rx,2*rz,98,72)
 g.rotateX(-pi/2)
 const p=g.attributes.position,colors=[]
 for(let i=0;i<p.count;i++){
  let x=p.getX(i)/rx,z=p.getZ(i)/rz,r=Math.sqrt(x*x+z*z)
  let y=h*Math.max(0,1-r)**1.18*(1+.124*Math.sin(x*10+z*8)+.046*Math.sin(x*41-z*26)+.06*rand())
  p.setY(i,y-1)
  const c=new T.Color(pick([0x27473e,0x2e513b,0x3b593d,0x496645])).multiplyScalar(.84+rand()*.36)
  colors.push(c.r,c.g,c.b)
 }
 g.setAttribute('color',new T.Float32BufferAttribute(colors,3));g.computeVertexNormals()
 mesh(scene,g,new T.MeshLambertMaterial({vertexColors:true}),cx,0,cz)
}
// Each tree has a branching crown with shaded clusters and ragged edges.
function treeCard(kind){
 const canvas=document.createElement('canvas');canvas.width=canvas.height=lite?512:1024
 const ctx=canvas.getContext('2d')
 if(!lite)ctx.scale(2,2)
 const willow=kind===1,bloom=kind===2,pine=kind===3
 const colors=[['#163931','#285031','#477036','#7e9a42','#b3c460'],['#304629','#516929','#7e9835','#a3b74b','#d8d872'],['#8c4c59','#c76b82','#ed99ac','#ffd2d7','#fff3ea'],['#112c2a','#163e32','#205043','#396948','#648d58'],['#524117','#866126','#ac8538','#ccae5b','#e3cf7d']][kind]
 ctx.strokeStyle='#44392c';ctx.lineCap='round'
 function line(ax,ay,bx,by,width){
  ctx.lineWidth=width;ctx.beginPath();ctx.moveTo(ax,ay);ctx.lineTo(bx,by);ctx.stroke()
 }
 line(256,512,251,206,16);line(257,511,250,393,21)
 const clusters=[]
 for(let j=0;j<43;j++){
  let y=60+rand()*272,r=pine?y*.52:Math.sqrt(1-((y-197)/159)**2)*187
  let x=253+(rand()*2-1)*r
  let ax=249+(x-249)*.54,ay=y+53+rand()*44
  line(252,Math.min(409,y+165),ax,ay,3+rand()*6);line(ax,ay,x,y,3)
  clusters.push([x,y])
 }
 clusters.sort((a,b)=>b[1]-a[1])
 for(let [x,y] of clusters){
  const R=22+rand()*41
  for(let b=0;b<24;b++){
   const a=rand()*tau,r=R*Math.sqrt(rand()),u=x+r*Math.cos(a),v=y+r*Math.sin(a)*.73
   if(willow&&b%5===0){
    const len=56+rand()*157
    for(let l=0;l<len;l+=3){
     ctx.fillStyle=colors[1+Math.floor(rand()*3)]
     ctx.fillRect(u+l*.032+Math.sin(l*.047)*3,v+l,1+rand()*2,6)
    }
   }
   for(let k=0;k<52;k++){
    const angle=rand()*tau,m=rand()*26,dx=m*Math.cos(angle),dy=m*Math.sin(angle)
    ctx.fillStyle=colors[Math.max(0,Math.min(4,Math.floor(2.1+rand()*1.9-dy*.078-(v-y)*.018-y*.003)))]
    ctx.beginPath();ctx.ellipse(u+dx,v+dy,2+rand()*4,1.2+rand()*2.3,angle,0,tau);ctx.fill()
   }
  }
 }
 const tex=new T.CanvasTexture(canvas);tex.colorSpace=T.SRGBColorSpace
 return tex
}
const matrix=new T.Object3D()
const shadows=new T.InstancedMesh(new T.PlaneGeometry(1,1),new T.ShaderMaterial({
 transparent:true,depthWrite:false,vertexShader:`varying vec2 spot;
 void main(){spot=uv-.5;gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(position,1.);}`,
 fragmentShader:`varying vec2 spot; void main(){gl_FragColor=vec4(.02,.07,.075,.49*(1.-smoothstep(.03,.51,length(spot))));}`
}),park.trees.length)
scene.add(shadows)
let count=0
for(const t of park.trees)if(detailed(t)){
 matrix.position.set(t[0],1.712,t[1]);matrix.rotation.set(-pi/2,0,0);matrix.scale.setScalar(t[2]*.1)
 matrix.updateMatrix();shadows.setMatrixAt(count++,matrix.matrix)
}
const outlying=park.trees.filter((t,i)=>!detailed(t)&&(!lite||i%2===0||Math.abs(t[0]+619)<105))
const crown=new T.Object3D(),shade=new T.Color()
for(let type=0;type<3;type++){
 const items=outlying.filter(([x,z,h,k])=>k!==3&&k!==2&&(k===1?2:Math.abs(Math.round(x+z*17))%3)===type)
 const leaves=mat(0xffffff,canopy)
 leaves.alphaTest=.189;foliageLight(leaves,true,false,true)
 const layers=Array.from({length:lite?2:3},(_,j)=>{
  const pack=new T.InstancedMesh(cell(bowed(lite?1:3),type,j),leaves,items.length)
  pack.castShadow=!lite;scene.add(pack);return pack
 })
 items.forEach(([x,z,hh,k],i)=>{
  const a=(x*3.426+z*1.79)%tau,H=hh*.123*(1+.076*Math.sin(x*.11+z*.23)),w=H*(1.19+.21*Math.sin(x+z)+(type===2?.35:.04))
  const light=(.82+.18*Math.cos(x*.08+z*.032)+.24*rand())
  shade.setRGB((k===4?1.97:k===1?1.25:.95)*light,(k===4?.825:1.07)*light,(k===4?.47:1.05)*light)
  layers.forEach((mesh,j)=>{
   const top=j===2
   crown.position.set(x,1.56+H*(top?.679:.5),z)
   crown.rotation.set(top?-pi/2+.12:j?.051:-.069,a+j*pi/2,top?0:.08*Math.sin(x),'YXZ')
   crown.scale.set(w,top?w:H,w*.77);crown.updateMatrix()
   mesh.setMatrixAt(i,crown.matrix);mesh.setColorAt(i,shade)
  })
  crown.position.set(x+.86,1.726,z-.54);crown.rotation.set(-pi/2,0,a);crown.scale.set(w*1.01,w*.87,1);crown.updateMatrix()
  shadows.setMatrixAt(count++,crown.matrix)
 })
}
for(const kind of [2,3]){
 const items=outlying.filter(t=>t[3]===kind)
 const material=mat(0xffffff,treeCard(kind))
 material.alphaTest=.36
 foliageLight(material,true)
 const trees=new T.InstancedMesh(bowed(lite?1:3),material,items.length*(lite?2:3))
 let i=0
 for(const [x,z,hh] of items){
  const h=hh*.113,w=h*((kind===3?.64:kind===2?1.42:1.19)*(.79+rand()*.43))
  matrix.position.set(x+1,1.735,z-.85);matrix.rotation.set(-pi/2,0,0);matrix.scale.set(w*1.2,w,1)
  matrix.updateMatrix();shadows.setMatrixAt(count++,matrix.matrix)
  const ang=rand()*pi,shade=.64+rand()*.46
  const color=new T.Color().setRGB(shade*(.78+rand()*.4),shade,shade*(.94+rand()*.36))
  for(let j=0;j<(lite?2:3);j++){
   const cap=!lite&&j===2
   matrix.position.set(x,1.6+h*(cap?.684:.495),z)
   matrix.rotation.set(cap?-1.38:(j%2?.09:-.09),ang+j*pi/2,cap?ang:.06*rand(),'YXZ')
   matrix.scale.set(cap?w*.97:w,cap?w*.94:h,w);matrix.updateMatrix()
   trees.setMatrixAt(i,matrix.matrix)
   trees.setColorAt(i++,color)
  }
 }
 trees.castShadow=!lite
 scene.add(trees)
}
shadows.count=count
