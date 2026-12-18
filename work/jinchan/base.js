import * as T from '../film-lab/node_modules/three/build/three.module.js'
import {OrbitControls} from '../film-lab/node_modules/three/examples/jsm/controls/OrbitControls.js'
const $=s=>document.querySelector(s), msg=$('#loading')
async function start(){
const R=new T.WebGLRenderer({antialias:true,powerPreference:'high-performance'}), scene=new T.Scene(), cam=new T.PerspectiveCamera(39,1,.06,100)
document.body.prepend(R.domElement)
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.06
scene.background=new T.Color(0x09191c);scene.fog=new T.FogExp2(0x09191c,.014)
let ctrl=new OrbitControls(cam,R.domElement),V=T.Vector3,pi=Math.PI,tau=pi*2
ctrl.enableDamping=true;ctrl.minDistance=2;ctrl.maxDistance=29;ctrl.maxPolarAngle=1.56;ctrl.autoRotateSpeed=1.7
function put(o,x=0,y=0,z=0){scene.add(o);o.position.set(x,y,z);return o}
function mat(color,metalness=.1,roughness=.58){return new T.MeshStandardMaterial({color,metalness,roughness,side:T.DoubleSide})}
const gold=mat(0xb98641,.57,.34),stone=mat(0x112323),wood=mat(0x431f1b),black=mat(0x10191c),lit=new T.MeshBasicMaterial({color:0xffbd59}),lamp=new T.MeshBasicMaterial({color:0xff6121})
function mesh(g,m,...p){return put(new T.Mesh(g,m),...p)}
function cyl(r,h,m,x,y,z,n=64){return mesh(new T.CylinderGeometry(r,r,h,n),m,x,y,z)}
function ring(r,w,y,m){mesh(new T.TorusGeometry(r,w,6,128),m,0,y,0).rotation.x=pi/2}
function glowTexture(){
 let c=document.createElement('canvas');c.width=c.height=128;let ctx=c.getContext('2d'),g=ctx.createRadialGradient(64,64,0,64,64,64)
 for(let [p,a] of [[0,1],[.18,.52],[.5,.15],[1,0]])g.addColorStop(p,'rgba(255,255,255,'+a+')')
 ctx.fillStyle=g;ctx.fillRect(0,0,128,128);return new T.CanvasTexture(c)
}
let glow=glowTexture()
function shade(x,z,w,d,alpha){
 let o=mesh(new T.PlaneGeometry(w,d),new T.MeshBasicMaterial({map:glow,color:0,transparent:true,opacity:alpha,depthWrite:false}),x,.021,z);o.rotation.x=-pi/2
}
cyl(46,.35,black,0,-1.33,0,96)
for(let [r,h,y,m] of [[7.65,.34,-1,stone],[7.15,.3,-.69,black],[6.65,.61,-.303,stone],[6.1,.02,0,black]])cyl(r,h,m,0,y,0,128)
for(let r of [5.46,5.52,6.07,6.51])ring(r,.023,.026,gold)
for(let [r,y] of [[7.63,-.89],[7.14,-.58],[6.65,-.12],[6.65,-.43]])ring(r,.046,y,gold)
shade(0,0,12,9,.87);for(let s of [-1,1])shade(1.86*s,1,5,4,1)
for(let i=0;i<64;i++){
 let u=i*tau/64
 mesh(new T.BoxGeometry(.061,.025,i%4?.16:.42),i%4?gold:lit,5.8*Math.sin(u),.022,5.8*Math.cos(u)).rotation.y=u
}
let startHall=scene.children.length;for(let i=0;i<16;i++){
 let u=(i+.5)*tau/16,x=Math.sin(u)*19,z=Math.cos(u)*19
 cyl(.69,24,wood,x,10,z,24)
 for(let y of [0,.6,1.1,9.5,10,11.8,12.3])cyl(.82,.16,gold,x,y,z,24)
 let a=u-pi/16,X=16*Math.sin(a),Z=16*Math.cos(a),y=6.7+2*Math.cos(3*a)
 cyl(.031,16, gold,X,y+8,Z,8)
 mesh(new T.SphereGeometry(.62,16,12),lamp,X,y,Z).scale.y=1.52
 for(let k of [-1,1])cyl(.42,.15,gold,X,y+k*.8,Z,16)
 cyl(.058,1.45,lamp,X,y-1.53,Z,8)
 let sprite=put(new T.Sprite(new T.SpriteMaterial({map:glow,color:0xff7223,blending:T.AdditiveBlending,depthWrite:false,opacity:.65})),X,y,Z);sprite.scale.setScalar(5.8)
}
let decor=scene.children.slice(startHall),startRoof=scene.children.length;for(let r of [18,19.4,20.3])ring(r,.65,12.7,wood)
for(let r of [14,15,16,17,18])ring(r,.09,13,gold)
let roof=scene.children.slice(startRoof);let coins=new T.InstancedMesh(new T.CylinderGeometry(.28,.28,.067,20),gold,620),dummy=new T.Object3D()
for(let i=0;i<620;i++){
 let u=i*2.4,r=8+Math.random()*4
 dummy.position.set(r*Math.cos(u),-1.09+Math.random()*.07,r*Math.sin(u));dummy.rotation.set(Math.random()*.25,u,Math.random()*.25);dummy.updateMatrix();coins.setMatrixAt(i,dummy.matrix)
}
put(coins)
// Inlaid medallion and painted lacquer screens
function design(draw){
 let c=document.createElement('canvas');c.width=c.height=1024
 draw(c.getContext('2d'));let map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;return map
}
let paper=design(c=>{
 let g=c.createLinearGradient(0,0,0,1024);g.addColorStop(0,'#651e12');g.addColorStop(.48,'#ffbc49');g.addColorStop(1,'#651e12');c.fillStyle=g;c.fillRect(0,0,1024,1024)
 c.fillStyle='#5c120e88';for(let j=0;j<1024;j+=32)c.fillRect(0,j,1024,5)
 for(let j=0;j<1024;j+=64)c.fillRect(j,0,6,1024)
})
lamp.map=paper;lamp.color.set(0xffdfbe);lamp.toneMapped=false
let lattice=design(c=>{
 c.fillStyle='#101d20';c.fillRect(0,0,1024,1024)
 c.strokeStyle='#64402a';c.lineWidth=11
 for(let x=0;x<=1024;x+=128)for(let y=0;y<=1024;y+=128){
  c.strokeRect(x-45,y-45,90,90);c.strokeRect(x-31,y-31,62,62)
  c.beginPath();c.moveTo(x,y+45);c.lineTo(x,y+83);c.moveTo(x+45,y);c.lineTo(x+83,y);c.stroke()
 }
 c.lineWidth=26;c.strokeStyle='#986233';c.strokeRect(10,10,1004,1004)
})
let panel=new T.MeshStandardMaterial({map:lattice,side:T.DoubleSide,roughness:.62})
for(let j=0;j<32;j++){
 let a=j*tau/32
 for(let h of [2.5,9.8]){
 let o=mesh(new T.PlaneGeometry(4.67,7.3),panel,23.4*Math.sin(a),h,23.4*Math.cos(a));o.rotation.y=a;decor.push(o)}
}
let relief=design(c=>{
 c.translate(512,512)
 c.strokeStyle='#bd8d4c';c.lineWidth=2
 for(let i=0;i<24;i++){
  c.rotate(pi/12);c.beginPath();c.moveTo(0,88);c.bezierCurveTo(0,310,-115,305,0,485);c.bezierCurveTo(115,305,0,310,0,88);c.stroke()
  c.beginPath();c.arc(0,386,29,0,tau);c.stroke();c.strokeRect(-12,374,24,24)
  c.beginPath();c.arc(0,336,9,0,tau);c.stroke()
 }
})
let inlay=mesh(new T.PlaneGeometry(11.3,11.3),new T.MeshBasicMaterial({transparent:true,opacity:.58,map:relief,depthWrite:false}),0,.014,0);inlay.rotation.x=-pi/2
let disk=new T.Shape();disk.absarc(0,0,.286,0,tau,false);let hole=new T.Path();hole.moveTo(-.078,-.078);hole.lineTo(-.078,.078);hole.lineTo(.078,.078);hole.lineTo(.078,-.078);hole.closePath();disk.holes.push(hole)
let coinG=new T.ExtrudeGeometry(disk,{depth:.037,bevelSegments:1,bevelThickness:.009,bevelSize:.009,curveSegments:10});coinG.rotateX(-pi/2)
coins.geometry=coinG
let stacks=put(new T.InstancedMesh(coinG,gold,720))
for(let j=0;j<720;j++){
 let k=Math.floor(j/15),a=k*2.4,r=8.5+2.87*randFix(k)
 dummy.position.set(r*Math.cos(a),-1.135+j%15*.057,r*Math.sin(a));dummy.rotation.set(0,j*1.37,0);dummy.updateMatrix();stacks.setMatrixAt(j,dummy.matrix)
}
function randFix(k){return Math.abs(Math.cos(23*k))}


let motes=new T.BufferGeometry();motes.setAttribute('position',new T.Float32BufferAttribute(Array.from({length:2100},(_,i)=>(Math.random()-(i%3===1?0:.5))*(i%3===1?15:30)),3))
let dust=put(new T.Points(motes,new T.PointsMaterial({color:0xffcb75,map:glow,transparent:true,depthWrite:false,size:.104,blending:T.AdditiveBlending})))
let hemi=put(new T.HemisphereLight(0xffefde,0x927567,1.04)),key=put(new T.DirectionalLight(0xffe9cc,2.12),-6,10,7)
put(new T.DirectionalLight(0x84deff,1.77),6,7,-8);put(new T.DirectionalLight(0xffa864,1.2),-5,6,-6)
put(new T.PointLight(0xffe6cf,44,22),2,9,7)
let buf=await new Response(new Blob([Uint8Array.from(atob(blob64),c=>c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
let pos=0,parts=[],clay=mat(0xbeb5a7,0,.71)
let palette={暗:0x241314,蜜蜡:0xe1b983,山赤:0x98503d,绛:0xa34537,琥珀:0xe99519,漆:0x10070a,靛:0x202848,桑葚:0x452c47,麻:0xd7c7ae,朱绳:0x912337,古铜:0x875035,鎏金:0xf5b853,碧:0x1ea791,甲:0xb87c5b}
let clock={value:0},playing=true,seconds=0
const moveGLSL=`
uniform float phase;
void idlePose(inout vec3 v){
 float a=phase;
 float breath=sin(3.*a-.34*sin(a))*.78+.22*sin(6.*a-.45);
 float turn=.072*sin(a)+.037*sin(2.*a-.4);
 float nod=.036*sin(2.*a+.4)-.022*breath;
 float upper=smoothstep(2.4,7.35,v.y);
 float head=smoothstep(6.93,8.34,v.y)*(1.-smoothstep(1.58,2.28,abs(v.x)));
 float belly=smoothstep(3.69,4.98,v.y)*(1.-smoothstep(5.8,7.1,v.y));
 float throat=smoothstep(6.54,7.34,v.y)*(1.-smoothstep(7.75,8.38,v.y))*smoothstep(1.23,2.25,v.z);
 float gulp=pow(max(0.,cos(a-3.95)),48.);
 float arm=smoothstep(2.9,3.64,abs(v.x))*(1.-smoothstep(2.,6.9,v.y));
 float whisker=0.;
 #ifdef BARBEL
 whisker=smoothstep(2.14,2.33,v.z)*smoothstep(.65,.95,abs(v.x))*(1.-smoothstep(5.58,8.41,v.y));
 head=max(head,smoothstep(2.13,2.33,v.z)*smoothstep(5.4,6.7,v.y));
 #endif
 v.x+=arm*(sign(v.x)*.044*breath+.055*sin(a-.42));
 v.z+=arm*.073*sin(2.*a+sign(v.x))+.115*belly*breath*smoothstep(.4,1.96,v.z)+throat*(.076*breath+.17*gulp);
 v.y+=.092*upper*breath-.045*throat*gulp+arm*.043*breath;
 v.x+=.084*upper*sin(a-.3);
 vec3 q=v-vec3(0.,7.2,.25);
 v+=head*vec3(turn*q.z,-nod*q.z,nod*q.y-turn*q.x);
 v.x+=whisker*(.092*sin(4.*a-v.y*.82)+.105*cos(a));
 v.z+=whisker*.086*sin(3.*a-v.y);
 #ifdef IRIS
 v.x+=.028*tanh(4.*sin(a+.57));
 v.y+=.011*sin(2.*a);
 #endif
}
`
let seed=83,rand=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
let size=512,pixels=new Uint8Array(size*size*4)
for(let i=0;i<size*size;i++){
 const x=i%size,y=i>>9
 pixels[i*4]=rand()*255;pixels[i*4+1]=rand()*255
 pixels[i*4+2]=128+115*Math.sin(x*Math.PI/4)*Math.cos(y*Math.PI/4)
 pixels[i*4+3]=255
}
let grain=new T.DataTexture(pixels,size,size)
grain.wrapS=grain.wrapT=T.RepeatWrapping;grain.magFilter=T.LinearFilter;grain.minFilter=T.LinearMipmapLinearFilter;grain.generateMipmaps=true;grain.needsUpdate=true
const textureGLSL=`
varying vec3 place;
varying vec3 restN;
uniform sampler2D surfaceGrain;
vec3 tex(vec3 p){
 vec3 w=pow(abs(normalize(restN)),vec3(4.));
 w/=max(.001,dot(w,vec3(1.)));
 return texture2D(surfaceGrain,p.zy).rgb*w.x+texture2D(surfaceGrain,p.xz).rgb*w.y+texture2D(surfaceGrain,p.xy).rgb*w.z;
}
`
const finishGLSL=`
 vec3 p=place;
 float big=tex(p*.009).r-.5;
 float mid=tex(p*.034).g-.5;
 vec3 fine=tex(p*.155);
 float grainV=fine.r-.5;
 float heightV=.0;
 #if defined(SKIN)
 float freckle=smoothstep(.21,.41,mid+.23*big+.22*grainV);
 float pore=smoothstep(.66,.95,fine.g);
 diffuseColor.rgb*=1.+.39*big+.29*mid+.22*grainV-.36*freckle-.20*pore;
 diffuseColor.rgb+=vec3(.13,.063,.024)*smoothstep(.31,.49,big+mid*.26);
 heightV=.0038*grainV-.002*pore+.009*mid+.016*big;
 #elif defined(CLOTH)
 float threadV=tex(p*.25).b-.5;
 diffuseColor.rgb*=.99+.28*big+.31*mid+.44*grainV+.58*threadV;
 heightV=.006*threadV+.004*grainV+.004*mid;
 #elif defined(BRASS)
 float age=smoothstep(.19,.5,mid+big*.59+.2*grainV);
 float scratch=smoothstep(.27,.47,tex(p*vec3(.013,.36,.27)).r-.5);
 diffuseColor.rgb=mix(diffuseColor.rgb*(.92+.24*big+.31*mid+.26*grainV),vec3(.055,.11,.076),age*.72)+.092*scratch;
 heightV=.002*grainV-.003*age-.001*scratch;
 #elif defined(AMBER)
 vec2 q=vec2(abs(p.x)-.94,p.y-9.19);
 float theta=atan(q.y,q.x);
 float rays=texture2D(surfaceGrain,vec2(theta*.061, length(q)*.031)).r;
 diffuseColor.rgb*=(.52+.9*rays)*(1.-.81*smoothstep(.14,.207,length(q)));
 heightV=.0007*rays;
 #endif
`
function style(m,type){
 m.customProgramCacheKey=()=>type+(m===stone||m===black||m===wood?'fixed':'')
 m.onBeforeCompile=s=>{
  s.uniforms.phase=clock;s.uniforms.surfaceGrain={value:grain}
  let flags=type.split(' ').map(x=>'#define '+x+'\n').join('')
  s.vertexShader=flags+(m===stone||m===black||m===wood?'void idlePose(inout vec3 v){}\n':moveGLSL)+'varying vec3 place; varying vec3 restN;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nplace=position;restN=normal;idlePose(transformed);')
  s.fragmentShader=flags+textureGLSL+s.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n'+finishGLSL).replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
 vec3 dx=dFdx(-vViewPosition),dy=dFdy(-vViewPosition);
 vec3 r1=cross(dy,normal),r2=cross(normal,dx);
 float det=dot(dx,r1);
 normal=normalize(normal-sign(det)*(dFdx(heightV)*r1+dFdy(heightV)*r2)/max(abs(det),.0000001));`)
 }
 return m
}
function register(o,name){
 const type=({'山赤':'SKIN','蜜蜡':'SKIN','绛':'SKIN BARBEL','琥珀':'AMBER IRIS','漆':'IRIS','桑葚':'CLOTH','麻':'CLOTH','朱绳':'CLOTH','靛':'CLOTH','鎏金':'BRASS','古铜':'BRASS'})[name]||'PLAIN_MAT'
 o.userData.base=style(o.material,type)
 const depth=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking})
 depth.customProgramCacheKey=()=>type
 depth.onBeforeCompile=s=>{
 s.uniforms.phase=clock
 s.vertexShader=type.split(' ').map(x=>'#define '+x+'\n').join('')+moveGLSL+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nidlePose(transformed);')
 }
 o.customDepthMaterial=depth
 o.userData.plaster=style(clay.clone(),'PLAIN_MAT'+(name==='绛'?' BARBEL':''))
 parts.push(o)
}
let lids=[]
for(let side of [-1,1])for(let up of [-1,1]){
 let g=new T.PlaneGeometry(1,1,40,12),o=mesh(g,mat(0x9e4937,.04,.5));o.frustumCulled=false
 register(o,'山赤')
 lids.push(blink=>{
  let a=g.attributes.position
  for(let j=0;j<=12;j++)for(let i=0;i<=40;i++){
   let u=pi*(i/40-.5),edge=up===1?.79-.93*blink:-.78+.676*blink,v=edge+(up*1.94-edge)*j/12
   a.setXYZ(j*41+i,side*.94+.33*Math.sin(u),9.19+.294*Math.cos(u)*Math.sin(v),1.765+.308*Math.cos(u)*Math.cos(v))
  }
  a.needsUpdate=true;g.computeVertexNormals()
 })
}
function animate(dt){
 if(playing)seconds=(seconds+dt)%12
 clock.value=seconds*tau/12
 let blink=0
 for(let t of [1.8,5.67,6.12,10.45]){
  let q=(seconds-t)/(seconds<t?.102:.19)
  blink=Math.max(blink,Math.exp(-q*q*2.5))
 }
 for(let update of lids)update(blink)
}
$('#idle').onclick=e=>{playing=!playing;e.currentTarget.textContent=playing?'暂停待机':'继续待机';e.currentTarget.classList.toggle('on',!playing)}


for(let [name,n,l] of meta){
 let verts=Float32Array.from(new Int16Array(buf,pos,3*n),x=>x/3000);pos+=6*n
 let index=new Uint32Array(buf.slice(pos,pos+l*4));pos+=l*4
 for(let i=1;i<l;i++)index[i]+=index[i-1]
 let g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(verts,3));g.setIndex(new T.BufferAttribute(index,1));g.computeVertexNormals()
 let shiny=['鎏金','古铜','碧','琥珀','漆'].includes(name)
 let m=mat(palette[name],['鎏金','古铜'].includes(name)?.57:.027,shiny?.26:.61)
 register(mesh(g,m),name)
}
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-10,right:10,top:13,bottom:-8,near:.1,far:38});key.shadow.camera.updateProjectionMatrix();key.shadow.normalBias=.027;key.shadow.bias=-.0001
parts.forEach(o=>{o.castShadow=true;o.receiveShadow=true});scene.children.forEach(o=>{if(o.isMesh&&o.position.y<=0)o.receiveShadow=true})
R.shadowMap.autoUpdate=false;R.shadowMap.needsUpdate=true;
style(stone,'BRASS');style(black,'BRASS');style(wood,'BRASS');let nav=[...document.querySelectorAll('nav button')],motion=null,mode=0
function select(i){nav.forEach((b,k)=>b.classList.toggle('on',i===k));mode=i}
function stop(){motion=null;ctrl.autoRotate=false;$('#spin').classList.remove('on')}
function go(target,end,instant=false){
 stop();if(instant){cam.position.copy(end);ctrl.target.copy(target);ctrl.update();return}
 motion={from:cam.position.clone().sub(ctrl.target),to:end.clone().sub(target),old:ctrl.target.clone(),target,time:performance.now()}
}
function preset(i,instant=false){
 select(i);let [x,y,z,a,r,h]=[[0,4.27,0,-.32,20.7,2.7],[0,8.43,1.35,.26,6,.8],[0,3.26,2,0,5.9,.23],[0,4.3,-.8,3.49,14,1.85],[0,4,0,-.51,24.6,9]][i]
 r*=Math.max(1,.93/cam.aspect);ctrl.maxDistance=Math.max(29,25*Math.max(1,.93/cam.aspect))
 go(new V(x,y,z),new V(x+Math.sin(a)*r,y+h,z+r*Math.cos(a)),instant)
}
function resize(){cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();R.setPixelRatio(Math.min(devicePixelRatio,1.5));R.setSize(innerWidth,innerHeight);if(mode>=0)preset(mode,true)}
window.onresize=resize;resize()
nav.forEach((b,i)=>b.onclick=()=>preset(i))
ctrl.addEventListener('start',()=>{stop();select(-1)})
$('#spin').onclick=e=>{motion=null;ctrl.autoRotate=e.currentTarget.classList.toggle('on')}
$('#clay').onclick=e=>{let on=e.currentTarget.classList.toggle('on');parts.forEach(o=>o.material=on?o.userData.plaster:o.userData.base)}
$('#light').onclick=e=>{let on=e.currentTarget.classList.toggle('on');hemi.intensity=on?2.6:1.04;key.color.set(on?0xc6eaff:0xffe9cc);key.position.x=on?5:-6;R.shadowMap.needsUpdate=true}
$('#full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()
document.onfullscreenchange=()=>$('#full').textContent=document.fullscreenElement?'退出全屏':'全屏'
R.domElement.ondblclick=e=>{let ray=new T.Raycaster();ray.setFromCamera(new T.Vector2(2*e.clientX/innerWidth-1,1-2*e.clientY/innerHeight),cam);let hit=ray.intersectObjects(parts)[0];if(hit)go(hit.point,hit.point.clone().addScaledVector(ray.ray.direction,-4.5))}
window.onkeydown=e=>{if(e.key==='Home'||e.key==='r')preset(0)}
msg.remove()
let shadowTime=0,last=performance.now()
R.setAnimationLoop(now=>{
 if(motion){let {from,to,old,target,time}=motion,k=Math.min(1,(now-time)/850);k=k*k*(3-2*k)
 let a=new T.Spherical().setFromVector3(from),b=new T.Spherical().setFromVector3(to)
 ctrl.target.lerpVectors(old,target,k)
 cam.position.setFromSphericalCoords(a.radius+k*(b.radius-a.radius),a.phi+k*(b.phi-a.phi),a.theta+k*Math.atan2(Math.sin(b.theta-a.theta),Math.cos(b.theta-a.theta))).add(ctrl.target)
 if(k>=1)motion=null}
 animate(Math.max(0,(now-last)/1000));if(playing&&now-shadowTime>75){R.shadowMap.needsUpdate=true;shadowTime=now}dust.rotation.y=now*.000034;dust.position.y=Math.sin(now*.0004)*.55;ctrl.update(Math.max(0,(now-last)/1000));last=now;for(let o of decor)o.visible=o.position.x*cam.position.x+o.position.z*cam.position.z<60;for(let o of roof)o.visible=cam.position.y<12;R.render(scene,cam)
})
}
start().catch(e=>{msg.textContent='无法开启三维场景，请使用支持 WebGL 2 的新版浏览器。';console.error(e)})
