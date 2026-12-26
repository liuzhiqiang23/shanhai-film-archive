import * as T from 'three'
import {park,scene,mesh,mat,turf,pavement,stone,Surface,eachLine,pi,tau,rand,pick,night,snow,clock,lite,group,batch,block,glow,lerp} from './world.js'
import {detailed,bowed} from './foliage.js'
const ground=new Surface(),shore=new Surface(),walk=new Surface(),lanes=new Surface()
ground.cap([[-7400,-7400],[7400,-7400],[7400,7400],[-7400,7400]],[park.rings[0]],1.6)
park.rings.slice(1).forEach(r=>ground.cap(r,[],1.6))
ground.draw(turf).receiveShadow=true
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
// A gradient of lighted and dark windows, independent of facade size.
const city=new Surface(),roofs=new Surface(),fittings=group(scene),facades=[]
let units=0
function building(pts,h,local){
 const y=1.61+h
 roofs.cap(pts,[],y,.1)
 const style=local?.035:((++units*17.737)%1)
 if(h>26&&pts.length===4){
  const x=pts.reduce((a,p)=>a+p[0],0)/4,z=pts.reduce((a,p)=>a+p[1],0)/4
  const w=Math.min(...pts.map(([u,v])=>Math.hypot(x-u,z-v)))*.42
  if(w>3&&style>.34)block(fittings,0x718186,x,y+1.31,z,w,2.62,w*.79)
  if(h>68&&style>.7)block(fittings,0x636d72,x,y+5,z,.46,10,.46)
 }
 eachLine(pts.concat([pts[0]]),(x,z,u,v,l)=>{
  facades.push(style,style,style,style)
  city.quad([x,1.5,z],[u,1.5,v],[u,y,v],[x,y,z],Math.max(1,Math.round(l/3)),Math.max(1,Math.round(h/3.5)))
 })
}
for(const [p,h,local] of park.buildings)building(p,h,local)
for(let i=0;i<2420;i++){
 const a=rand()*tau,r=2250+rand()*2800,x=r*Math.cos(a),z=r*Math.sin(a)
 if(x>1410&&z>-1800||z<-1680&&x>1000||x*x+z*z<2320*2320)continue
 const w=18+rand()*35,d=16+rand()*25
 building([[x,z],[x+w,z],[x+w,z+d],[x,z+d]],14+rand()**2*137)
}
batch(fittings)
const windows=mat(0xffffff)
windows.onBeforeCompile=s=>{
 s.uniforms.dark=night
 s.vertexShader='attribute float style;varying float hue;varying vec2 cell; varying vec3 wp;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\ncell=uv;wp=position;hue=style;')
 s.fragmentShader='uniform float dark;varying float hue;varying vec2 cell;varying vec3 wp;\n'+s.fragmentShader.replace('#include <color_fragment>',`
 vec2 f=fract(cell);
 float distanceFade=smoothstep(.28,1.24,length(fwidth(cell)));
 vec3 k=vec3(floor(cell),floor(hue*244.));
 float light=fract(sin(dot(k,vec3(51.3,17.2,94.7)))*452.23);
 float shade=fract(hue*7.377);
 float glass=step(.59,hue);
 vec2 frame=mix(vec2(.14+.08*shade,.17),vec2(.026,.055),glass);
 float pane=step(frame.x,min(f.x,1.-f.x))*step(frame.y,min(f.y,1.-f.y));
 pane*=1.-.38*(1.-step(.017,abs(f.x-.5)));
 pane=mix(pane,.43+.36*glass,distanceFade);
 float edge=(1.-step(.075,f.y))*(1.-distanceFade);
 vec3 ray=normalize(wp-cameraPosition);
 float skyTint=smoothstep(-.1,.23,ray.y+sin(ray.x*38.+ray.z*17.)*.04);
 float trim=1.-step(.08,fract(cell.y*.25));
 diffuseColor.rgb=mix(vec3(.22,.28,.31),vec3(.79,.71,.61),shade)*(.89-edge*.36-trim*.127);
 vec3 tint=mix(vec3(.059,.107,.13),vec3(.23,.36,.42),shade);
 tint=mix(tint,vec3(.5,.52,.5),.54*skyTint)*(.81+.36*light);
 diffuseColor.rgb=mix(diffuseColor.rgb,tint,pane);
 float lamp=mix(step(.55,light),.36,distanceFade);
 vec3 interior=dark*pane*lamp*(.72+.28*shade)*mix(vec3(.25,.46,.72),vec3(1.,.53,.18),light)*(.71-.25*distanceFade);
 `).replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\n totalEmissiveRadiance+=interior;')
}
city.draw(windows).geometry.setAttribute('style',new T.Float32BufferAttribute(facades,1));roofs.draw(mat(0x8e9293))
// East and south foothills. Several octaves preserve an irregular skyline.
for(const [cx,cz,rx,rz,h] of [[4900,620,3300,1960,450],[3260,1260,1700,1220,199],[650,1280,370,360,58],[-870,1130,420,380,56],[-405,1020,159,122,29],[1300,-3150,2400,1050,182]]){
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
 const colors=[['#163931','#285031','#477036','#7e9a42','#b3c460'],['#304629','#516929','#7e9835','#a3b74b','#d8d872'],['#8c4c59','#c76b82','#ed99ac','#ffd2d7','#fff3ea'],['#112c2a','#163e32','#205043','#396948','#648d58'],['#713e18','#a8541c','#ca8027','#e5ab39','#f3cd6a']][kind]
 ctx.strokeStyle='#44392c';ctx.lineCap='round'
 function line(ax,ay,bx,by,width){
  ctx.lineWidth=width;ctx.beginPath();ctx.moveTo(ax,ay);ctx.lineTo(bx,by);ctx.stroke()
 }
 line(256,512,251,206,16);line(257,511,250,393,21)
 const clusters=[]
 for(let j=0;j<36;j++){
  let y=64+rand()*247,r=pine?y*.48:Math.sqrt(1-((y-189)/147)**2)*172
  let x=253+(rand()*2-1)*r
  let ax=249+(x-249)*.54,ay=y+53+rand()*44
  line(252,Math.min(409,y+165),ax,ay,3+rand()*6);line(ax,ay,x,y,3)
  clusters.push([x,y])
 }
 clusters.sort((a,b)=>b[1]-a[1])
 for(let [x,y] of clusters){
  const R=25+rand()*34
  for(let b=0;b<24;b++){
   const a=rand()*tau,r=R*Math.sqrt(rand()),u=x+r*Math.cos(a),v=y+r*Math.sin(a)*.73
   if(willow&&b%2===0){
    const len=56+rand()*157
    for(let l=0;l<len;l+=3){
     ctx.fillStyle=colors[1+Math.floor(rand()*3)]
     ctx.fillRect(u+l*.032+Math.sin(l*.047)*3,v+l,1+rand()*3,8)
    }
   }
   for(let k=0;k<52;k++){
    const angle=rand()*tau,m=rand()*22,dx=m*Math.cos(angle),dy=m*Math.sin(angle)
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
for(let kind=0;kind<5;kind++){
 const items=park.trees.filter((t,i)=>t[3]===kind&&!detailed(t)&&(!lite||i%2===0||Math.abs(t[0]+619)<105))
 const material=mat(0xffffff,treeCard(kind))
 material.alphaTest=.36
 material.onBeforeCompile=s=>{
  s.uniforms.clock=clock;s.uniforms.ice=snow
  s.vertexShader='uniform float clock;\n'+s.vertexShader.replace('#include <begin_vertex>',`
   #include <begin_vertex>
   transformed.x+=sin(clock*1.33+instanceMatrix[3].x+uv.y*3.)*uv.y*.014;
  `)
  s.fragmentShader='uniform float ice;\n'+s.fragmentShader.replace('#include <map_fragment>',`
   #include <map_fragment>
   diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.88,.93,1.),ice*smoothstep(.04,.22,diffuseColor.g));
  `)
 }
 const trees=new T.InstancedMesh(bowed(lite?1:3),material,items.length*(lite?2:3))
 let i=0
 for(const [x,z,hh] of items){
  const h=hh*.113,w=h*(kind===3?.59:1.04)
  matrix.position.set(x+1,1.735,z-.85);matrix.rotation.set(-pi/2,0,0);matrix.scale.set(w*1.2,w,1)
  matrix.updateMatrix();shadows.setMatrixAt(count++,matrix.matrix)
  const ang=rand()*pi
  for(let j=0;j<(lite?2:3);j++){
   matrix.position.set(x,1.6+h*.495,z)
   matrix.rotation.set(j%2?.135:-.135,ang+j*pi/(lite?2:3),0)
   matrix.scale.set(w,h,w);matrix.updateMatrix()
   trees.setMatrixAt(i,matrix.matrix)
   trees.setColorAt(i++,new T.Color().setScalar(.75+rand()*.63))
  }
 }
 trees.castShadow=!lite
 scene.add(trees)
}
shadows.count=count
