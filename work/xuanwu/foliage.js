import * as T from 'three'
import {canopy,cell} from './botany.js'
import {park,scene,pi,tau,lite,clock,mat,bark,snow,group,beam,batch,V} from './world.js'
let seed=59219
const rand=()=>((seed=Math.imul(seed,16807)>>>0)/4294967296)
export const detailed=([x,z])=>
 Math.hypot(x+637,z+925)<84||Math.hypot(x+680,z+299)<90||
 Math.hypot(x+622,z+545)<94||Math.hypot(x+1187,z+16)<76||
 Math.hypot(x+670,z+152)<45||Math.hypot(x+561,z+422)<42||
 Math.hypot(x+842,z+6)<105||Math.hypot(x+208,z+612)<107||
 Math.hypot(x+611,z-141)<84||Math.hypot(x+667,z+228)<60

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
 if(kind===5)return tendrils()
 const cv=document.createElement('canvas')
 cv.width=cv.height=512
 const c=cv.getContext('2d')
 const palette=[['#163c2e','#37572a','#5e873c','#9fae4c','#cbd976'],
 ['#365125','#64782e','#8fa13c','#afc354','#c5d96b'],
 ['#a45463','#cb7a8c','#efabbc','#ffd7da','#ffefe8'],
 ['#112f27','#25402d','#3f6738','#598845','#78a04e'],
 ['#645021','#856426','#b89846','#d9b857','#ebd17b']][kind]
 const bloom=kind===2
 c.lineCap='round'
 const twigs=[]
 for(let j=0;j<62;j++){
  const a=rand()*tau,r=Math.sqrt(rand()),x=256+(195+rand()*26)*r*Math.cos(a),y=256+(140+rand()*48)*r*Math.sin(a)
  twigs.push([x,y])
  c.strokeStyle=bloom?'#74474a':'#4c482b'
  c.lineWidth=1.6+rand()*3;c.beginPath();c.moveTo(256,345)
  c.quadraticCurveTo(256+(x-256)*.38,y+62,x,y);c.stroke()
 }
 for(const [x,y] of twigs.sort((a,b)=>b[1]-a[1])){
  for(let j=0;j<84;j++){
   const a=rand()*tau,r=Math.sqrt(rand())*(21+rand()*46),dx=r*Math.cos(a),dy=r*Math.sin(a)
   const level=Math.floor(2+(256-y)*.006-dy*.04+rand()*2-.65)
   c.fillStyle=palette[Math.min(4,Math.max(0,level))]
   c.beginPath();c.ellipse(x+dx,y+dy,bloom?3.6+rand()*4:4+rand()*8,2+rand()*3,a,0,tau);c.fill()
   if(bloom&&j%4===0){
    for(let k=0;k<5;k++){
     let t=tau*k/5
     c.beginPath();c.ellipse(x+dx+4*Math.cos(t),y+dy+4*Math.sin(t),4,2.85,t,0,tau);c.fill()
    }
    c.fillStyle='#d18262';c.fillRect(x+dx,y+dy,2,2)
   }
  }
 }
 const tex=new T.CanvasTexture(cv)
 tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=4
 return tex
}
// Independent willow sprays. Gravity keeps the tips below the branch even
// on a sloping bough. The stems sway more strongly toward their free ends.
function tendrils(){
 const cv=document.createElement('canvas')
 cv.width=384;cv.height=768
 const c=cv.getContext('2d')
 for(let i=0;i<22;i++){
  const x=42+rand()*292,len=274+rand()*478,phase=rand()*tau
  let u=x,v=0
  for(let j=0;j<len;j+=6){
   const p=x+Math.sin(j*.019+phase)*7+20*Math.sin(j*.006+phase)
   c.strokeStyle='#525022';c.lineWidth=1.46
   c.beginPath();c.moveTo(u,v);c.lineTo(p,j);c.stroke()
   u=p;v=j
   if(rand()>.14){
    c.fillStyle=['#40582a','#76943b','#8da73f','#b3bd54','#d1cd74'][Math.floor(rand()*4+(j>len*.72?1:0))]
    c.beginPath();c.ellipse(p+rand()*4,j,1.4+rand()*1.51,6+rand()*8,(rand()-.5)*1.62,0,tau);c.fill()
   }
  }
 }
 const tex=new T.CanvasTexture(cv)
 tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=4
 return tex
}
export function foliageLight(m,far=false,hanging=false,real=false,bloom=false){
 m.alphaToCoverage=!lite
 m.customProgramCacheKey=()=> 'tree'+far+hanging+real+bloom
 m.onBeforeCompile=shader=>{
  shader.uniforms.breeze=clock;shader.uniforms.ice=snow
  shader.vertexShader='uniform float breeze; varying float tip;\n'+shader.vertexShader.replace('#include <begin_vertex>',`
   #include <begin_vertex>
   vec3 tree=instanceMatrix[3].xyz;
   float phase=tree.x*.25+tree.z*.17;
   float amp=sin(breeze*1.56+phase)+.38*sin(2.83*breeze+phase*2.2+uv.y*4.);
   tip=${real?'fract(uv.y*4.)':'uv.y'};
   transformed.x+=amp*${hanging?'(.053*pow(1.-uv.y,1.9))':far?'.012*uv.y*uv.y':'(.019*uv.y+.003)'};
  `)
  shader.fragmentShader='uniform float ice; varying float tip;\n'+shader.fragmentShader.replace('#include <map_fragment>',`
   #include <map_fragment>
   ${real?`float lightness=dot(diffuseColor.rgb,vec3(.33,.55,.12));
   diffuseColor.rgb*=vec3(1.33,1.38,1.20);
   ${bloom?`float bright=smoothstep(.009,.155,lightness);
   vec3 cherry=mix(vec3(.46,.134,.163),vec3(1.,.755,.724),bright);
   diffuseColor.rgb=mix(diffuseColor.rgb,cherry*(.87+lightness*.69),smoothstep(.006,.046,lightness));`:''}`:''}
   diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.82,.884,.92),ice*smoothstep(.028,.25,diffuseColor.g)*smoothstep(.12,.78,tip+.23));
  `).replace('#include <opaque_fragment>',`
   // Preserve the canopy's local shading across adjacent intersecting sprays.
   vec3 skyLeaf=diffuseColor.rgb*hemisphereLights[0].skyColor;
   outgoingLight=mix(outgoingLight,skyLeaf*(.175+.24*tip),${far?'.62':'.31'});
   outgoingLight+=skyLeaf*(.04+.093*tip);
   ${real?'outgoingLight+=diffuseColor.rgb*directionalLights[0].color*(.024+.052*tip)*(.65+.35*max(0.,-dot(normal,directionalLights[0].direction)));':''}
   #include <opaque_fragment>
  `)
 }
}
export function woodland(shrubs,pines){
 const parts=[[],[],[],[],[],[]],limbs=[]
 const taper=new T.CylinderGeometry(.266,.5,1,lite?5:8,1,true)
 // Bent limbs share a tapered mesh. Roll each around its own axis so
 // adjacent branches don't trace identical arcs.
 const limbsBent=[],joints=[],curve=new T.CylinderGeometry(.247,.5,1,lite?5:8,lite?3:5,true)
 const v=curve.attributes.position
 for(let i=0;i<v.count;i++){
  const t=v.getY(i)+.5,theta=t*pi,s=Math.sin(theta)
  const flare=1+.23*(1-t)**6
  v.setXYZ(i,v.getX(i)*flare+s*.29,v.getY(i),v.getZ(i)*flare+.104*Math.sin(2*theta))
 }
 curve.computeVertexNormals()
 const pose=new T.Object3D(),up=new V(0,1,0)
 function limb(a,b,d){
  const p=new V(...a),q=new V(...b)
  pose.position.copy(p).lerp(q,.5)
  pose.scale.set(d,p.distanceTo(q)*1.09,d)
  pose.quaternion.setFromUnitVectors(up,q.sub(p).normalize())
  const bent=d>(lite?.204:.115)
  if(bent)pose.rotateY(4.7*p.x+3.4*p.y+2.5*p.z)
  pose.updateMatrix();(bent?limbsBent:limbs).push(pose.matrix.clone())
 }
 for(const tree of park.trees){
  if(!detailed(tree))continue
  const [x,z,hh,k]=tree,h=hh*.108,y=1.56
  const spread=(k===3?.28:k===2?.57:k===1?.49:.46)*(.86+rand()*.43)
  const pt=(a,r,b)=>[x+h*r*Math.sin(a),y+h*b,z+h*r*Math.cos(a)]
  const base=pt(0,0,-.014),fork=pt(x,.019+rand()*.04,.18+rand()*.104),tip=pt(z,.039,.76)
  limb(base,fork,h*.062);limb(fork,tip,h*.035)
  pose.position.set(...fork);pose.scale.set(h*.021,h*.038,h*.021)
  pose.quaternion.setFromUnitVectors(up,new V(...tip).sub(new V(...base)).normalize())
  pose.updateMatrix();joints.push(pose.matrix.clone())
  if(!lite)for(let root=0;root<5;root++){
   const a=x+1.2566*root
   limb(base.map((f,j)=>f+(fork[j]-f)*.215),pt(a,.061+.025*Math.cos(a*3),-.01),h*.034)
  }
  const n=lite?7:11
  for(let i=0;i<n;i++){
   const a=i*2.39996+x+.62*rand(),j=i/n,r=(.64+.38*rand())*spread*(1-j**1.69)
   const b=(k===1?.5:.384)+.41*j+.144*rand()
   const start=fork.map((f,k)=>f+(tip[k]-f)*j*.71)
   const bend=pt(a-.13-rand()*.31,r*.61,b-.088-rand()*.132),end=pt(a,r,b)
   const d=h*(.011+.014*(1-j))
   if(!lite&&i<6){
    const knee=start.map((v,k)=>v+(bend[k]-v)*.45)
    knee[0]+=h*.024*Math.cos(a);knee[2]-=h*.024*Math.sin(a)
    knee[1]+=h*(.014+.031*Math.sin(a*3.82))
    limb(start,knee,d*1.17);limb(knee,bend,d*.79)
   }else limb(start,bend,d)
   limb(bend,end,h*.012)
   const sz=h*(.266+.217*rand())
   const tint=.54+.41*j+rand()*.24
   for(let t=0;t<2;t++)parts[k].push([...end,sz*1.2,sz*(k===3?.55:.93),a+t*1.64,t?-.96:-.39,tint])
   if(!lite){
    const spur=pt(a+.39,r*1.14,b-.05+rand()*.116)
    limb(bend,spur,h*.007)
    parts[k].push([...spur,sz*.8,sz*.57,a-.87,rand()-.85,tint+.14])
   }
   if(k===1&&i<10){
    for(let t=0;t<(lite?2:4);t++){
     const length=h*(.23+rand()*.328)
     const [u,v,w]=pt(a+rand()*.48-.24,r+rand()*.126,b+.04)
     parts[5].push([u,v-length*.5,w,h*(.109+rand()*.13),length,a+rand()*1.8,0,.87+.32*rand()])
    }
   }
  }
 }
 for(const [shape,items] of [[taper,limbs],[curve,limbsBent],[new T.SphereGeometry(1,8,6),joints]]){
  const wood=new T.InstancedMesh(shape,bark,items.length)
  items.forEach((matrix,i)=>wood.setMatrixAt(i,matrix))
  wood.castShadow=wood.receiveShadow=true
  scene.add(wood)
 }
 for(const [x,y,z,w,h,d,a] of shrubs){
  for(let j=0;j<2;j++)parts[0].push([x,y,z,w*1.44,1.53*h,a+j*1.54,-.43+rand()*.62])
 }
 for(const [x,y,z,w,h,d,a] of pines){
  for(let j=0;j<3;j++)parts[3].push([x,y,z,w*1.55,h*1.37,a+j*1.07,-.28-.24*j])
 }
 const geo=bowed(lite?2:3)
 parts.forEach((items,kind)=>{
  if(!items.length)return
  const real=kind!==5&&kind!==3
  const m=mat(0xffffff,real?canopy:leaves(kind));m.alphaTest=real?.237:.32
  foliageLight(m,false,kind===5,real,kind===2)
  const geom=kind===5?new T.PlaneGeometry(1,1,1,5):real?cell(geo.clone(),kind===1?2:kind===2?0:1,3):geo
  const pack=new T.InstancedMesh(geom,m,items.length)
  items.forEach(([x,y,z,w,h,a,b,shade=1],i)=>{
   pose.position.set(x,y,z);pose.rotation.set(b,a,kind===5?(rand()-.5)*.102:rand()*.72-.36,'YXZ')
   pose.scale.set(w*(real?1.275:1),h*(real?1.17:1),w);pose.updateMatrix();pack.setMatrixAt(i,pose.matrix)
   pack.setColorAt(i,new T.Color().setScalar(shade*(.89+rand()*.32)))
  })
  pack.receiveShadow=true;pack.castShadow=!lite
  scene.add(pack)
 })
}
