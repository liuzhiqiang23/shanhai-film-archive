import * as T from 'three'
import rockMap from './maps/road.webp'
import {texture,scene,camera,park,rand,lite,eachLine,group,block,batch,glow,mat,mesh,pi,tau,pick,lerp,V} from './world.js'
// Bank plantings follow each island edge and leave the bridge approaches open.
import './meadow.js'
import {woodland,detailed} from './foliage.js'
const rocks=[],shrubs=[],reeds=[],pine=[]
const spans=park.bridges.flatMap(([line])=>[line[0],line.at(-1)])
const lamp=group(scene)
const shadowMat=new T.MeshBasicMaterial({color:0x151813,transparent:true,opacity:.31,depthWrite:false})
for(const ring of park.rings){
 let length=0
 eachLine(ring,(x,z,u,v,L,a)=>{
  const near=detailed([x,z])||detailed([u,v])
  for(let k=0;k<L;k+=near?1.14:(lite?7:3.7)){
   const px=lerp(x,u,k/L),pz=lerp(z,v,k/L)
   if(spans.some(([sx,sz])=>Math.hypot(px-sx,pz-sz)<7))continue
   if(near||rand()<.63){
    const s=.62+rand()*1.21,vary=Math.sin(px*.29+pz*.18)+Math.cos(pz*.78+px*.11)*.43
    rocks.push([px,.33+vary*.17,pz,s*1.64,s,s*1.14,a])
    if(near)for(let j=0;j<2;j++){
     const f=.21+rand()*.61
     rocks.push([px+rand()*2.1-1.05,.11,pz+rand()*2.1-1.05,f*1.35,f,f,a+rand()])
    }
    if(vary+.7*rand()>.44)shrubs.push([px,1.59,pz,s*1.61,s*(.36+rand()*.63),s,a])
    if(near&&vary<-.35)for(let j=0;j<7;j++)reeds.push([px+rand()-.5,1.43,pz+rand()-.5,.032,.71+rand()*1.47,.052,a])
   }
   if(Math.floor((length+k)/43)!==Math.floor((length+k+(near?1.14:lite?7:3.7))/43)){
    block(lamp,0x66534a,px,1.95,pz,.38,1.19,.38)
    block(lamp,glow,px,2.48,pz,.31,.34,.42)
    block(lamp,0x554438,px,2.69,pz,.48,.11,.48)
   }
  }
  length+=L
 })
}
for(const [x,z,h,k] of park.trees){
 if(detailed([x,z])||k===2||rand()<.23){
  const r=h*(.009+rand()*.015)
  shrubs.push([x+.72,1.88,z+.5,r,.7+rand()*.93,r*.86,rand()*tau])
 }
}
for(let i=0;i<1600;i++){
 const a=tau*rand(),r=Math.sqrt(rand())
 const x=-405+Math.cos(a)*r*156,z=1020+Math.sin(a)*r*121
 if(z<947||r<.11)continue
 pine.push([x,28*(1-r)**1.18+4,z,4+rand()*8,6+rand()*8,6+rand()*4,a])
}
function instanced(items,colors,shape,m=mat(0xffffff)){
 const g=new T.InstancedMesh(shape,m,items.length)
 const obj=new T.Object3D()
 items.forEach(([x,y,z,w,h,d,a],i)=>{
  obj.position.set(x,y,z);obj.scale.set(w,h,d)
  obj.rotation.set(rand()*.19,a,(rand()-.5)*.76);obj.updateMatrix()
  g.setMatrixAt(i,obj.matrix);g.setColorAt(i,new T.Color(pick(colors)))
 })
 g.receiveShadow=true
 scene.add(g)
}
const boulder=new T.IcosahedronGeometry(.74,lite?0:1),pos=boulder.attributes.position
for(let i=0;i<pos.count;i++){
 const x=pos.getX(i),y=pos.getY(i),z=pos.getZ(i)
 const s=1+.19*Math.sin(8*x+2*y)*Math.cos(5*y+3*z)+.093*Math.sin(11*z+6*x)
 pos.setXYZ(i,x*s,y*s,z*s)
}
boulder.computeVertexNormals()
const rock=mat(0xffffff),mineral=texture(rockMap)
rock.onBeforeCompile=s=>{
 s.uniforms.mineral={value:mineral}
 s.vertexShader='varying vec3 wp;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nwp=(instanceMatrix*vec4(position,1.)).xyz;')
 s.fragmentShader='uniform sampler2D mineral;varying vec3 wp;\n'+s.fragmentShader.replace('#include <color_fragment>',`
 #include <color_fragment>
 vec2 uvStone=vec2(wp.x+.59*wp.z,wp.y+.16*wp.x-.41*wp.z);
 float pores=texture2D(mineral,uvStone*.67).g;
 float grain=texture2D(mineral,uvStone*.165).g;
 float fleck=clamp(pores*6.8,.0,1.);
 diffuseColor.rgb*=clamp(.51+grain*4.3+pores*1.5,.57,1.33);
 float lichen=sin(wp.x*12.+sin(wp.z*19.))*.2+sin(wp.z*23.+wp.y*19.)*.15+fleck*.2;
 diffuseColor.rgb*=.91+.35*lichen;
 float band=sin(9.*wp.y+4.*sin(3.*wp.x)+cos(7.*wp.z)+.7*fleck);
 diffuseColor.rgb*=.83+.34*fleck+.113*band;
 diffuseColor.rgb*=.46+.54*smoothstep(.11,.63,wp.y+band*.087);
 diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.082,.13,.043),.63*smoothstep(.54,1.32,wp.y+.36*band+.33*lichen+grain*1.15));
 `)
}
instanced(rocks,[0x888274,0x797e77,0x716c63,0x9e9684],boulder,rock)
woodland(shrubs,pine)
instanced(reeds,[0x808440,0x598350,0xa19941],new T.ConeGeometry(.55,1,4))
batch(lamp)
for(const [x,z,r] of [[-636,-908,10],[-561,-422,7],[-670,-152,8],[-58,-654,9],[-219,220,8]]){
 const shade=mesh(scene,new T.CircleGeometry(r,32),shadowMat,x+1,1.75,z-.6)
 shade.rotation.x=-pi/2
}
