import * as T from '../../film-lab/node_modules/three/build/three.module.js'
import {OrbitControls} from '../../film-lab/node_modules/three/examples/jsm/controls/OrbitControls.js'
const $=s=>document.querySelector(s), msg=$('#loading')
async function start(){
const R=new T.WebGLRenderer({antialias:true,powerPreference:'high-performance'}), scene=new T.Scene(), cam=new T.PerspectiveCamera(39,1,.18,90)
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
let flaskCopies=[],pos=0,parts=[],clay=mat(0xbeb5a7,0,.71)
let palette={暗:0x241314,蜜蜡:0xe1b983,山赤:0x98503d,绛:0xa34537,琥珀:0xe99519,漆:0x10070a,靛:0x202848,桑葚:0x452c47,麻:0xd7c7ae,朱绳:0x912337,古铜:0x875035,鎏金:0xf5b853,碧:0x1ea791,甲:0xb87c5b}
let clock={value:0},playing=true,seconds=0
const moveGLSL=`
uniform vec4 mood;uniform float phase;uniform vec4 act;uniform vec2 look;
void idlePose(inout vec3 v){
 float a=phase;
 float lip=smoothstep(1.5,2.18,v.z)*smoothstep(7.94,8.32,v.y)*(1.-smoothstep(8.62,8.86,v.y));
 float centerLip=1.-smoothstep(.23,1.61,abs(v.x));
 v.x+=lip*v.x*(.138*mood.z-.11*mood.y);
 v.z+=lip*(.164*mood.y+.051*mood.x)*centerLip;
 v.y+=lip*(mood.z*.062*(1.-centerLip)+.044*mood.x*centerLip);
 float brow=smoothstep(9.17,9.46,v.y)*smoothstep(.75,1.48,v.z);
 v.y+=brow*(mood.w*.178+.033*sin(a*3.+v.x));
 v.y-=smoothstep(1.79,2.22,v.z)*smoothstep(6.93,7.7,v.y)*(1.-smoothstep(8.1,8.36,v.y))*.074*mood.x;
 float breath=sin(3.*a-.34*sin(a))*.78+.22*sin(6.*a-.45);
 float turn=act.z+.072*sin(a)+.037*sin(2.*a-.4);
 float nod=act.y+.036*sin(2.*a+.4)-.022*breath;
 float upper=smoothstep(2.4,7.35,v.y);
 float head=smoothstep(6.93,8.34,v.y)*(1.-smoothstep(1.58,2.28,abs(v.x)));
 float belly=smoothstep(3.69,4.98,v.y)*(1.-smoothstep(5.8,7.1,v.y));
 float throat=smoothstep(6.54,7.34,v.y)*(1.-smoothstep(7.75,8.38,v.y))*smoothstep(1.23,2.25,v.z);
 float gulp=pow(max(0.,cos(a-3.95)),48.);
 float arm=0.;
 float whisker=0.;
 #ifdef BARBEL
 whisker=smoothstep(2.14,2.33,v.z)*smoothstep(.56,.81,abs(v.x))*(1.-smoothstep(5.58,8.41,v.y));
 head=max(head,smoothstep(2.13,2.33,v.z)*smoothstep(4.7,5.52,v.y));
 #endif
 v.z+=act.x*(.32*throat+.19*belly*smoothstep(.7,1.95,v.z));v.x+=act.x*.052*throat*v.x;v.x+=arm*(sign(v.x)*.044*breath+.055*sin(a-.42));
 v.z+=arm*.073*sin(2.*a+sign(v.x))+.115*belly*breath*smoothstep(.4,1.96,v.z)+throat*(.076*breath+.17*gulp);
 v.y+=.092*upper*breath-.045*throat*gulp+arm*.043*breath;
 v.x+=.084*upper*sin(a-.3);
 vec3 q=v-vec3(0.,7.2,.25);
 v+=head*vec3(turn*q.z,-nod*q.z,nod*q.y-turn*q.x);
 v.x+=whisker*(.092*sin(4.*a-v.y*.82)+.105*cos(a));
 v.z+=whisker*.086*sin(3.*a-v.y);
 #ifdef IRIS
 v.x+=.047*look.x+.024*tanh(4.*sin(a+.57));
 v.y+=.034*look.y+.011*sin(2.*a);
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
 vec3 fine=tex(p*.094);
 float grainV=fine.r-.5;
 float heightV=.0;
 #if defined(SKIN)
 float freckle=smoothstep(.21,.41,mid+.23*big+.22*grainV);
 float pore=smoothstep(.66,.95,fine.g);
 diffuseColor.rgb*=1.+.39*big+.29*mid+.22*grainV-.36*freckle-.20*pore;
 diffuseColor.rgb+=vec3(.13,.063,.024)*smoothstep(.31,.49,big+mid*.26);
 heightV=.0038*grainV-.002*pore+.009*mid+.016*big;
 #ifdef HAND
 float y=p.y+.018*sin(11.*p.x)+.013*sin(17.*p.z)+.002*mid;
 float crease=0.;
 for(int i=0;i<3;i++){
  float v=float(i);
  crease+=exp(-pow(abs((y+.55+v*.036+.048*cos(p.x*8.))*160.),2.));
  crease+=exp(-pow(abs((y+1.13+v*.038+.041*sin(p.x*9.))*180.),2.));
 }
 diffuseColor.rgb*=1.-.18*crease+.14*big+.07*grainV;
 heightV+=.001*grainV-.0038*crease;
 #endif
 #elif defined(CLOTH)
 float threadV=tex(p*.145).b-.5;
 diffuseColor.rgb*=.99+.28*big+.31*mid+.44*grainV+.58*threadV;
 heightV=.006*threadV+.004*grainV+.004*mid;
 #elif defined(BRASS)
 float age=smoothstep(.19,.5,mid+big*.59+.2*grainV);
 float scratch=smoothstep(.27,.47,tex(p*vec3(.012,.14,.11)).r-.5);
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
 m.customProgramCacheKey=()=>type+(m===stone||m===black||m===wood||m===wristSkin?'fixed':'')
 m.onBeforeCompile=s=>{
  s.uniforms.mood=face;s.uniforms.act=signals;s.uniforms.look=gaze;s.uniforms.phase=clock;s.uniforms.surfaceGrain={value:grain}
  let flags=type.split(' ').map(x=>'#define '+x+'\n').join('')
  s.vertexShader=flags+(type.includes('BRIDGE')?'attribute vec3 bindPoint;\n':'')+(type.includes('BRIDGE')||m===stone||m===black||m===wood||m===wristSkin?'void idlePose(inout vec3 v){}\n':moveGLSL)+'varying vec3 place; varying vec3 restN;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nplace=position;restN=normal;idlePose(transformed);')
  if(type.includes('BRIDGE'))s.vertexShader=s.vertexShader.replace('place=position;','place=bindPoint;')
  s.fragmentShader=flags+textureGLSL+s.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n'+finishGLSL).replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
 vec3 dx=dFdx(-vViewPosition),dy=dFdy(-vViewPosition);
 vec3 r1=cross(dy,normal),r2=cross(normal,dx);
 float det=dot(dx,r1);
 heightV*=.52;
 vec3 perturb=sign(det)*(dFdx(heightV)*r1+dFdy(heightV)*r2)/max(abs(det),.0000001);
 normal=normalize(normal-perturb/max(1.,length(perturb)*3.4));`)
 }
 return m
}
function register(o,name){
 const type=({'山赤':'SKIN','蜜蜡':'SKIN','绛':'SKIN BARBEL','琥珀':'AMBER IRIS','漆':'IRIS','桑葚':'CLOTH','麻':'CLOTH','朱绳':'CLOTH','靛':'CLOTH','鎏金':'BRASS','古铜':'BRASS'})[name]||'PLAIN_MAT'
 o.userData.base=style(o.material,type)
 const depth=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking})
 depth.customProgramCacheKey=()=>type
 depth.onBeforeCompile=s=>{
 s.uniforms.mood=face;s.uniforms.act=signals;s.uniforms.look=gaze;s.uniforms.phase=clock
 s.vertexShader=type.split(' ').map(x=>'#define '+x+'\n').join('')+moveGLSL+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nidlePose(transformed);')
 }
 o.customDepthMaterial=depth
 o.userData.plaster=style(clay.clone(),'PLAIN_MAT'+(name==='绛'?' BARBEL':''))
 parts.push(o)
}
const bones=[]
function bone(name,parent,x,y,z){
 const b=new T.Bone();b.name=name;b.position.set(x,y,z);b.userData.origin=b.position.clone()
 if(parent){b.position.sub(parent.userData.origin);parent.add(b)}else scene.add(b)
 b.userData.rest=b.position.clone();b.idx=bones.length;bones.push(b);return b
}
const root=bone('重心',null,0,0,0),hip=bone('骨盆',root,0,2.6,0),chest=bone('胸椎',hip,0,4.2,0)
let jaw=bone('下颌',chest,0,8.38,.72),bottle=bone('酒葫芦',hip,-1.889,2.58,-1.691)
let rig={}
for(let s of [-1,1]){
 let upper=bone('肩'+s,chest,s*2.53,6.9,0),fore=bone('肘'+s,upper,s*3.91,4.61,.12),hand=bone('腕'+s,fore,s*4.09,3,.52)
 let thumb=bone('拇指'+s,hand,s*3.76,2.71,.89),digits=bone('指根'+s,hand,s*4.14,2.24,.69)
 let thigh=bone('大腿'+s,hip,s*1.54,2.75,0),shin=bone('膝'+s,thigh,s*1.73,1.36,0),foot=bone('踝'+s,shin,s*1.73,.47,0)
 rig[s]={upper,fore,hand,thumb,digits,thigh,shin,foot}
}
root.updateMatrixWorld(true)
const skeleton=new T.Skeleton(bones)
const smooth=(a,b,x)=>{let v=Math.min(1,Math.max(0,(x-a)/(b-a)));return v*v*(3-2*v)}
function skin(g,m,tags){
 let attr=g.attributes.position,n=attr.count,ids=new Uint16Array(n*4),weights=new Float32Array(n*4),i=0
 for(let [name,count] of tags){
 let end=i+count
 if(name==='流苏袍'||name==='袖')fabricPatch(g,i,end,name)
 for(;i<end;i++){
  let xx=attr.getX(i),x=Math.abs(xx),y=attr.getY(i),z=attr.getZ(i),side=xx<0?-1:1
  let {upper,fore,hand,thumb,digits,thigh,shin,foot}=rig[side]
  let a=hip,b=chest,w=smooth(3.7,6,y)
  if(name==='lid'){a=b=chest}else if(name==='瓶'){a=b=bottle}
  else if(name==='下唇'||name==='须'){a=b=jaw}
  else if(name==='阔口'&&m.color.getHex()===0x241314){a=chest;b=jaw;w=.52}
  else if(name==='喉囊'){w=1;a=chest;b=jaw;w=.56*smooth(7.28,8.38,y)}
  else if(name==='三趾'||(name==='疣'&&y<1.85&&x<3)){
   a=foot;b=shin;w=smooth(.45,1.22,y)
  }else if(name==='绔'){a=thigh;b=hip;w=smooth(1.22,3.13,y)}
  else if(name==='袖'||name==='臂掌'||name==='甲'||(name==='疣'&&x>3)){
   if(y>5.4){a=upper;b=chest;w=smooth(5.55,7.51,y)*smooth(3.74,2.15,x)}
   else if(y>3.52){a=fore;b=upper;w=smooth(3.96,5.42,y)}
   else if(y>2.7){a=hand;b=fore;w=smooth(2.69,3.52,y)}
   else{a=hand;b=x<3.66?thumb:digits;w=smooth(x<3.66?2.74:2.45,1.83,y)}
  }
  ids[4*i]=a.idx;ids[4*i+1]=b.idx;weights[4*i]=1-w;weights[4*i+1]=w
 }}
 g.setAttribute('skinIndex',new T.Uint16BufferAttribute(ids,4));g.setAttribute('skinWeight',new T.Float32BufferAttribute(weights,4))
 let o=put(new T.SkinnedMesh(g,m));o.bindMode=T.DetachedBindMode;o.bind(skeleton,new T.Matrix4());o.frustumCulled=false;return o
}
const wrists=[],surfaceParts=[],fingers=[],wristSkin=mat(0xb7664e,.02,.57),horn=mat(0x9b5d45,.03,.47)
function attach(parent,g,m,x=0,y=0,z=0){
 const o=new T.Mesh(g,m);parent.add(o);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true
 o.userData.base=m;o.userData.plaster=clay;surfaceParts.push(o);return o
}
const sphere=new T.SphereGeometry(1,32,22)
function oval(p,m,x,y,z,a,b,c){let o=attach(p,sphere,m,x,y,z);o.scale.set(a,b,c);return o}
for(const side of [-1,1]){
 let hand=rig[side].hand
 // continuous dorsal surface, thenar pad and carpal folds
 const warts=Array.from({length:72},()=>[rand()*tau,rand()*.82+.145,.012+.044*rand()**3])
 const rows=[[-.921,.001,.001,.014],[-.85,.38,.223,.027],[-.72,.585,.341,.04],[-.56,.654,.437,.035],[-.34,.67,.486,.018],[-.08,.63,.544,0],[.13,.62,.589,0],[.34,.662,.657,0],[.62,.775,.735,0],[.96,.868,.82,0],[1.25,.895,.849,0],[1.52,.887,.832,0],[1.78,.822,.796,0],[1.97,.772,.76,0],[2.18,.675,.672,0],[2.37,.436,.431,0],[2.48,.001,.001,0]]
 const shape=new T.PlaneGeometry(1,1,120,192),attrP=shape.attributes.position
 const bumps=Array.from({length:154},()=>[rand()*tau,.29+rand()*1.79,.022+.102*rand()**4])

 function blendRow(t,k){
   let f=t*(rows.length-1),i=Math.min(rows.length-2,Math.floor(f)),r=f-i
   let a=rows[Math.max(0,i-1)][k],b=rows[i][k],c=rows[i+1][k],d=rows[Math.min(rows.length-1,i+2)][k]
   return b+.5*r*(c-a+r*(2*a-5*b+4*c-d+r*(3*(b-c)+d-a)))
 }
 for(let j=0;j<=192;j++)for(let i=0;i<=120;i++){
  let t=j/192,u=tau*i/120,y=blendRow(t,0),x=blendRow(t,1)*Math.sin(u),z=blendRow(t,2)*Math.cos(u)+blendRow(t,3)
  let back=Math.max(0,Math.cos(u)),lump=0
  if(y>.12)for(let [a,b,r] of bumps){
   let du=.79*Math.atan2(Math.sin(u-a),Math.cos(u-a)),dv=y-b
   lump+=r*.65*Math.exp(-(du*du+dv*dv)/(r*r*.76))*smooth(.14,.29,y)
  }
  for(let [a,b,r] of warts){
   let du=.59*Math.atan2(Math.sin(u-a),Math.cos(u-a)),dv=(t-b)*1.45
   lump+=r*.59*Math.exp(-(du*du+dv*dv)/(r*r*.68))
  }
  for(let q of [-.39,0,.39]){
   let r=x-q*(1-.19*(y+.56))
   z+=back*(.061*Math.exp(-r*r*49-(y+.582)**2*67)+.029*Math.exp(-r*r*92-(y+.34)**2*7))
  }
  for(let h of [.055,.106,.18])lump-=.014*Math.exp(-(((y-h+.042*Math.sin(3*u)+.009*Math.sin(11*u))*82)**2))
  let pad=Math.exp(-((x*side+.43)**2*12+(y+.39)**2*14))
  attrP.setXYZ(j*121+i,x+Math.sin(u)*lump-side*.094*pad,y,z+Math.cos(u)*lump-.049*pad)
 }
  const rest=attrP.array.slice()
 shape.setAttribute('bindPoint',new T.BufferAttribute(rest,3))
 const armSkin=wristSkin.clone()
 style(armSkin,'SKIN HAND BRIDGE')
 const continuous=attach(hand,shape,armSkin)
 continuous.frustumCulled=false
 let posed=attrP.array
 let upAxis=new V(0,1,0),rot=new T.Quaternion(),center=new V()
 wrists.push(()=>{
  const {fore,upper}=rig[side]
  let elbow=hand.worldToLocal(fore.getWorldPosition(new V()))
  let axis=elbow.clone().normalize()
  let a=hand.worldToLocal(upper.getWorldPosition(new V())).sub(elbow).normalize()
  
  for(let j=0;j<=192;j++){
   let start=j*121*3,y=rest[start+1]
   if(y<-.48)continue
   let v=T.MathUtils.clamp((y+.48)/.96,0,1)
   let p=.48*v*v
   center.copy(axis).multiplyScalar(p+Math.max(0,y-.48))
   center.y-=.48*(1-v)*(1-v)
   if(y>1.24)center.addScaledVector(a,(y-1.24)*.41).addScaledVector(axis,-.24*(y-1.24))
   let direction=upAxis.clone().lerp(axis,v).normalize()
   rot.setFromUnitVectors(upAxis,direction)
   let right=new V(1,0,0).applyQuaternion(rot),front=new V(0,0,1).applyQuaternion(rot)
   for(let k=start;k<start+363;k+=3){
    let x=rest[k],z=rest[k+2]
    posed[k]=center.x+right.x*x+front.x*z
    posed[k+1]=center.y+right.y*x+front.y*z
    posed[k+2]=center.z+right.z*x+front.z*z
   }
  }
  attrP.needsUpdate=true;shape.computeVertexNormals()
  let norm=shape.attributes.normal
  for(let j=0;j<=192;j++){
   let i=j*121,n=new V().fromBufferAttribute(norm,i).add(new V().fromBufferAttribute(norm,i+120)).normalize()
   norm.setXYZ(i,n.x,n.y,n.z);norm.setXYZ(i+120,n.x,n.y,n.z)
  }
 })


 const thumbPad=oval(hand,wristSkin,-side*.41,-.385,-.055,.286,.394,.319)
 thumbPad.rotation.z=-side*.49

 for(let k=0;k<4;k++){
  let g=new T.PlaneGeometry(1,1,28,64),o=attach(hand,g,wristSkin)
  let plate=new T.SphereGeometry(1,32,22),pv=plate.attributes.position
  const square=v=>Math.sign(v)*Math.pow(Math.abs(v),.69)
  for(let j=0;j<pv.count;j++){
   let x=square(pv.getX(j)),y=square(pv.getY(j)),z=pv.getZ(j)
   pv.setXYZ(j,.105*x*(1-.07*y),.128*y,.023*z-.031*x*x-.019*y*y+.002*Math.sin(33*x))
  }
  plate.computeVertexNormals()
  let nail=attach(hand,plate,horn)
  o.frustumCulled=false
  let x=(k-1)*.391,thumb=k===3,L=[1.62,1.73,1.52,1.28][k]
  let loose=thumb?[[-.39,-.21,-.03],[-.59,-.45,.018],[-.723,-.72,.117],[-.834,-1,.178],[-.88,-1.21,.226]]:
    [[x,-.39,.025],[x*1.025,-.78,.113],[x*1.039,-1.068,.098],[x*1.04,-L+.212,.012],[x*.978,-L,-.098]]
  let closed=thumb?[[-.38,-.19,-.17],[-.528,-.48,-.337],[-.50,-.72,-.376],[-.382,-.928,-.354],[-.274,-1.092,-.301]]:
    [[x,-.423,.12],[x,-.79,.32],[x,-1.138,.341],[x,-1.383,.154],[x,-1.369,-.118]]
  let pinch=thumb?[[-.399,-.215,-.02],[-.59,-.542,.109],[-.743,-.768,.209],[-.757,-1.036,.257],[-.718,-1.292,.27]]:
    k===0?[[-.35,-.396,.1],[-.334,-.677,.121],[-.29,-.905,.217],[-.289,-1.12,.251],[-.322,-1.305,.27]]:
    [[x,-.396,.1],[x,-.763,.17],[x,-1.02,.06],[x,-1.23,-.167],[x,-1.23,-.426]]
  let pts=loose.map(a=>new V(...a)),curve=new T.CatmullRomCurve3(pts)
  const attr=g.attributes.position
  fingers.push((grip,coin,time,approach)=>{
   for(let j=0;j<5;j++){
    let v=pts[j].set(...loose[j])
    if(side<0){
     let spread=thumb?[[-.38,-.19,-.17],[-.48,-.48,-.34],[-.46,-.73,-.45],[-.38,-.98,-.475],[-.29,-1.2,-.47]]:[[x,-.4,.09],[x,-.7,.32],[x,-.97,.46],[x,-1.22,.51],[x,-1.475,.49]]
     v.lerp(new V(...spread[j]),smooth(.0,.42,approach))
    }
    v.z-=(side<0?1-smooth(0,.52,approach):1)*(.042+.058*Math.sin(time*1.88+k*.39+side))*j*j/16
    v.lerp(new V(...closed[j]),grip).lerp(new V(...pinch[j]),coin);v.x*=side
   }
   let across=new V(side,0,0)
   for(let j=0;j<=64;j++){
    let u=j/64,t=Math.min(1,u/.84),p=curve.getPoint(t),d=curve.getTangent(t)
    across.addScaledVector(d,-across.dot(d)).normalize()
    let other=new V().crossVectors(d,across).normalize()
    let rad=(thumb?.234:.211)-t*(thumb?.073:.055)+.008*Math.cos(t*8*pi)
    rad+=.012*Math.exp(-(((t-.49)*13)**2))+.006*Math.exp(-(((t-.76)*24)**2))
    for(let c of [.37,.417,.61,.656,.71])rad-=.0085*Math.exp(-(((t-c)*76)**2))
    rad*=.08+.92*smooth(0,.176,u);if(j===51){
      let outward=other.clone().multiplyScalar(side)
      if(thumb)outward.copy(across).negate()
      if(k===0&&side===1)outward.lerp(across,coin*.79).normalize()
      nail.position.copy(p).addScaledVector(outward,rad-.009)
      nail.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(new V().crossVectors(d,outward),d,outward))
    }
    if(u>.84){let a=(u-.84)*pi/.32;p.addScaledVector(d,rad*Math.sin(a));rad*=Math.cos(a)}
    for(let i=0;i<=28;i++){
     let angle=i*pi/14
     let corr=1+.016*Math.sin(3*angle+u*11)+.009*Math.sin(7*angle-13*u)
     let r=p.clone().addScaledVector(across,Math.cos(angle)*rad*corr*.97).addScaledVector(other,Math.sin(angle)*rad*corr)
     if(grip>=0&&side===-1){
      let dist=Math.hypot(r.y+1.065,r.z)
      if(dist<.146){let a=Math.atan2(r.z,r.y+1.065);r.y=-1.065+.146*Math.cos(a);r.z=.146*Math.sin(a)}
     }
     if(coin>.001&&side===1&&Math.hypot(r.y+1.553,r.z-.27)<.445){
       r.x=thumb?Math.min(-.565,r.x):Math.max(-.475,r.x)
     }
     attr.setXYZ(j*29+i,r.x,r.y,r.z)
    }
   }
   attr.needsUpdate=true;g.computeVertexNormals()
  })
 }
}
style(wristSkin,"SKIN HAND")
let token=new T.Group();rig[1].hand.add(token)
token.position.set(-.52,-1.553,.27);token.rotation.y=pi/2
let metal=attach(token,coinG,gold,0,0,-.025);metal.rotation.x=pi/2;metal.scale.setScalar(1.38)
for(let z of [-.032,.032])attach(token,new T.TorusGeometry(.381,.012,8,52),gold,0,0,z)
const bar=new T.Group();scene.add(bar)
attach(bar,new T.CylinderGeometry(.133,.133,1.46,36),mat(0x572316),0,0,0).rotation.z=pi/2
for(let s of [-1,1]){
 attach(bar,new T.CylinderGeometry(.16,.16,.104,24),gold,.694*s,0,0).rotation.z=pi/2
 let arch=new T.CatmullRomCurve3([new V(.709*s,0,0),new V(.733*s,-.42,0),new V(.55*s,-.739,0),new V(.22*s,-.843,0)])
 attach(bar,new T.TubeGeometry(arch,28,.039,10,false),gold)
}
attach(bar,new T.CylinderGeometry(.284,.246,.14,28),gold,0,-.865,0)
const hook=new T.CatmullRomCurve3([new V(-1.83,.87,-1.73),new V(-2.29,.78,-1.879),new V(-2.39,.25,-1.87),new V(-2.408,.055,-1.81),new V(-2.443,.076,-1.61)])
attach(hip,new T.TubeGeometry(hook,36,.055,10,false),gold)
const grab=new V(0,-1.065,0),rack=new V(-3.22,2.79,-1.82)
function setGrip(get,lift,hold,t){
 let {upper,fore,hand}=rig[-1]
 let target=hip.localToWorld(rack.clone().sub(hip.userData.origin))
 let swing=Math.sin(pi*lift)
 target.x+=.24*lift-1.76*swing
 target.z+=4.96*lift
 target.y+=1.38*lift+.113*swing
 let wrist=target.clone().sub(grab)
 let free=hand.getWorldPosition(new V()),rise=smooth(0,.33,get),reach=smooth(.15,.78,get),down=smooth(.71,1,get)
 let high=wrist.clone();high.y+=1.04
 let arc=free.clone();arc.y+=(high.y-free.y)*rise
 arc.x-=.37*rise
 wrist.copy(arc.lerp(high,reach));wrist.y-=down*1.04
 if(get>0){
   let shoulder=upper.getWorldPosition(new V()),direction=wrist.clone().sub(shoulder)
   let l1=fore.position.length(),l2=hand.position.length(),distance=Math.min(direction.length(),l1+l2-.001)
   direction.normalize()
   let len=(distance*distance+l1*l1-l2*l2)/(2*distance)
   let pole=new V(-1.05,1.16,-.49)
   pole.addScaledVector(direction,-direction.dot(pole)).normalize()
   let elbow=shoulder.clone().addScaledVector(direction,len).addScaledVector(pole,Math.sqrt(Math.max(0,l1*l1-len*len)))
   function point(b,local,end){
     let dir=b.parent.worldToLocal(end.clone()).sub(b.position).normalize()
     b.quaternion.slerp(new T.Quaternion().setFromUnitVectors(local.clone().normalize(),dir),smooth(.0,.37,get))
     b.updateWorldMatrix(true,true)
   }
   point(upper,fore.position,elbow);point(fore,hand.position,wrist)
   hand.quaternion.slerp(fore.getWorldQuaternion(new T.Quaternion()).invert(),smooth(0,.32,get))
   hand.updateWorldMatrix(true,true)
 }
 bar.position.copy(target).lerp(hand.localToWorld(grab.clone()),hold)
 bottle.position.copy(hip.worldToLocal(bar.position.clone().add(new V(0,-1.305,0))))
 bottle.rotation.set(0,0,0)
}


const face={value:new T.Vector4()}
const syllables=[
// start, vowel, end, openness, rounding, width
[.216,.366,.511,.77,.04,.31],[.487,.618,.825,.52,.82,-.27],
[1.24,1.38,1.51,.94,.06,.08],[1.48,1.614,1.751,.48,0,.66],
[2.51,2.62,2.78,.28,0,.83],[2.76,2.913,3.104,.41,0,.57],
[3.53,3.64,3.77,.55,.32,.05],[3.72,3.86,3.986,.43,.84,-.21],[3.97,4.13,4.28,.61,.08,.54],[4.26,4.41,4.56,.28,0,.78],
[4.876,5.043,5.241,.85,0,.08],[5.21,5.36,5.47,.41,.39,0],[5.44,5.536,5.65,.3,.03,.74],[5.62,5.763,5.91,.7,.33,.16],[5.89,6.088,6.29,.84,.23,.07]]
function diction(dt,time,isTalking,volume,effort){
 let open=0,round=0,wide=0
 if(isTalking)for(let [a,b,c,h,r,w] of syllables){
  let f=smooth(a-.055,b,time)*smooth(c+.081,b,time)
  open+=f*h;round+=f*r;wide+=f*w
 }
 const closed=isTalking?smooth(1.14,1.196,time)*smooth(1.29,1.233,time):0
 const target=new T.Vector4((.73*open+.27*volume)*(1-closed),round,wide-.28*closed,effort+.31*open)
 if(playing)face.value.lerp(target,1-Math.exp(-dt*28))
 return face.value.x
}
// Structural and bending springs on a circular hem proxy, damped cuff followers
const fabric=[]
function fabricPatch(g,start,end,kind){
 let a=g.attributes.position,base=a.array.slice(start*3,end*3)
 let n=kind==='流苏袍'?40:16,offset=new Float32Array(n),speed=offset.slice(),acc=offset.slice()
 let side=base[0]>0?1:-1,hem=kind==='流苏袍',lastPos=null,lastV=new V()
 let map=[]
 for(let i=0;i<base.length;i+=3){
  let x=base[i],y=base[i+1],z=base[i+2],u=((Math.atan2(hem?x:x-side*3.76,z)/tau+1)%1)*n
  let w=hem?smooth(3.04,1.34,y):smooth(6.6,4.72,y-.56*side*(x-side*3.7))
  if(w>.001)map.push([i,Math.floor(u),u%1,w])
 }
 fabric.push((dt)=>{
  if(!playing||dt<.00001)return
  dt=Math.min(.06,dt)
  let p=(hem?hip:rig[side].fore).getWorldPosition(new V())
  let vel=p.clone().sub(lastPos||p).divideScalar(dt),force=vel.clone().sub(lastV).divideScalar(dt).clampLength(0,21)
  lastV=vel;lastPos=p
  let sub=Math.ceil(dt*120),h=dt/sub
  for(let k=0;k<sub;k++){
   for(let j=0;j<n;j++){
    let ang=j*tau/n,c=Math.cos(ang),s=Math.sin(ang)
    let lap=offset[(j+n-1)%n]+offset[(j+1)%n]-2*offset[j]
    let bend=offset[(j+n-2)%n]+offset[(j+2)%n]-2*offset[j]
    let inertia=-.84*(force.x*s+force.z*c)-force.y*.18
    let leg=hem?Math.max(0,c)*Math.max(0,rig[s<0?-1:1].foot.getWorldPosition(new V()).z-p.z)*19:0
    acc[j]=inertia+leg+lap*155+bend*21-(hem?65:93)*offset[j]-8*speed[j]-(hem?1.1:2)
   }
   for(let j=0;j<n;j++){speed[j]+=acc[j]*h;offset[j]=T.MathUtils.clamp(offset[j]+speed[j]*h,hem?-.076:-.06,hem?.23:.118)}
  }
  for(let [i,j,u,w] of map){
   let d=(offset[j]*(1-u)+offset[(j+1)%n]*u)*w,ang=tau*(j+u)/n
   a.setXYZ(start+i/3,base[i]+d*Math.sin(ang),base[i+1]+.34*d,base[i+2]+d*Math.cos(ang))
  }
  a.needsUpdate=true
 })
}

const signals={value:new T.Vector4()},gaze={value:new T.Vector2()},pointer=new T.Vector2()
let pointerAt=-1e5,press=null,active='',age=0,level=0
let voice=new Audio('data:audio/mpeg;base64,'+speech64)
const note=$('#note'),actBtns=[...document.querySelectorAll('[data-act]')]
function run(action){
 if(focus){if(action==='coin'||action==='flask'){inspectGrip(action);return}exitDetail()}
 if(active==='flask'&&age>.05&&age<6.95){
   queued=action;note.textContent='放回葫芦后继续';if(!playing)$('#idle').click();return
 }
 voice.pause();voice.currentTime=0;active=action;age=0
 if(!playing)$('#idle').click()
 if(action==='talk')voice.play().catch(()=>note.textContent='小友，慢些。你听，这铜钱里，藏着一条河。')
 if(['walk','flask'].includes(action))preset(0)
 if(action==='coin'||action==='puff')preset(0)
 if(action==='talk')preset(1)
 actBtns.forEach(o=>o.classList.toggle('on',action===o.dataset.act))
}
actBtns.forEach(o=>o.onclick=()=>run(o.dataset.act))
let queued='',clickDelay
R.domElement.addEventListener('pointermove',e=>{
 pointer.set(e.clientX/innerWidth*2-1,1-2*e.clientY/innerHeight);pointerAt=performance.now()
})
R.domElement.addEventListener('pointerdown',e=>{press=[e.clientX,e.clientY]})
R.domElement.addEventListener('pointerup',e=>{
 if(focus||!press||e.button!==0||Math.hypot(e.clientX-press[0],e.clientY-press[1])>5)return
 clearTimeout(clickDelay)
 clickDelay=setTimeout(()=>{
 let ray=new T.Raycaster();ray.setFromCamera(new T.Vector2(e.clientX/innerWidth*2-1,1-2*e.clientY/innerHeight),cam)
 let h=ray.intersectObjects(parts,false)[0];if(!h)return
 let {x,y,z}=h.point
 if(z<-.83&&x<-.9&&y<3.48)run('flask')
 else if(y>8.2)run('talk')
 else if(y>7.13&&Math.abs(x)>1.79||y>1.8&&y<4.47&&Math.abs(x)<1.79)run('coin')
 else if(y<6.72&&y>4.23&&Math.abs(x)<2.25)run('puff')
 },250)
})
R.domElement.addEventListener('dblclick',()=>clearTimeout(clickDelay))
function perform(dt){
 if(playing)age+=dt
 if(focus&&age>=+slider.max){age=+slider.max;if(playing)$("#idle").click()}
 const durations={coin:4.6,puff:3.8,walk:6.8,flask:7,talk:7.38}
 if(active&&age>=durations[active]){
  active='';actBtns.forEach(o=>o.classList.remove('on'));note.textContent=''
 }
 if(!active&&queued){let next=queued;queued='';run(next)}
 let t=seconds,sin=Math.sin,cos=Math.cos
 const wave=(x,a,b,c,d)=>smooth(a,b,x)*smooth(d,c,x)
 let blend=active?smooth(0,.44,age)*smooth(durations[active],durations[active]-.55,age):0
 let idle=1-blend
 let inspect=idle*wave(t,5.1,6.38,7.86,9.53)+(active==='coin'?wave(age,0,1.27,3,4.44):0)
 token.visible=inspect>.11;token.scale.setScalar(smooth(.11,.44,inspect))
 token.rotation.set(0,pi/2,0)
 let greet=idle*wave(t,12.2,13.67,15.58,17.27)
 let stretch=idle*wave(t,18.21,19.95,20.4,22.68)
 let puff=active==='puff'?wave(age,.13,1.31,2.04,3.35):0
 let flask=active==='flask',get=flask?wave(age,.02,1.08,5.95,6.98):0,hold=flask?wave(age,1.085,1.42,5.57,5.93):0
 let lift=flask?wave(age,1.45,3,4.18,5.54):0
 let walk=active==='walk',wt=walk?age:0
 let talk=active==='talk',utter=talk?voice.currentTime:0
 let volume=talk?(envelope[Math.floor(utter*50)]||0)/255:0
 level=diction(dt,utter,talk,volume,.39*greet-.21*inspect+.35*puff+.21*lift)
 note.textContent=talk?(utter<2.49?'小友，慢些。':utter<3.49?'你听，':'这铜钱里，藏着一条河。'):''
 let w=t*pi/12
 let watch=playing&&performance.now()-pointerAt<2300&&cam.position.z>1.8
 if(playing)gaze.value.lerp(watch?pointer:new T.Vector2(),1-Math.exp(-dt*5))
 let angle=1
 signals.value.set(puff,inspect*.29+get*(.13+.08*lift)+.031*talk*sin(utter*4.9)+.046*level,-.19*get+.11*greet+.14*inspect+.07*gaze.value.x*angle,level)
 jaw.rotation.x=.165*level+.018*inspect
 let slide=0,bob=0,swing=0
 let strides={}
 for(let s of [-1,1]){
  let z=0,h=0
  for(let i=0;i<8;i++){
   if((i%2?1:-1)!==s)continue
   let local=wt-.24-i*.74-(i>=4?.33:0)
   let q=smooth(.055,.692,local),v=sin(pi*q)
   slide-=s*.29*wave(local,-.24,.18,.37,.81)
   z+=[.63,1.26,1.26,.63,-.63,-1.26,-1.26,-.63][i]*smooth(0,1,q)
   h+=v*.241;bob+=.07*v;swing+=s*v*(i>3?-1:1)
  }
  strides[s]={z,h}
 }
 root.position.z=(strides[-1].z+strides[1].z)*.5
 let sway=(.135*sin(2*w)+.068*sin(5*w))*(1-blend)+slide+.055*get
 hip.position.x=sway;hip.position.y=2.6-.082*inspect-.067*get+bob+.08*stretch
 chest.rotation.z=-.037*sin(2*w)+.052*get-.046*greet+.027*swing
 chest.rotation.x=.055*inspect-.054*stretch+.032*get+.02*level
 chest.rotation.y=-.115*get+.071*greet+.048*swing+.032*sin(3*w)
 for(let s of [-1,1]){
  let {upper,fore,hand,thumb,digits,thigh,shin,foot}=rig[s]
  let {h,z}=strides[s],reach=z-root.position.z
  thigh.rotation.x=-.38*reach-1.19*h;shin.rotation.x=1.43*h+.21*reach;foot.rotation.x=-thigh.rotation.x-shin.rotation.x+.28*h*Math.sign(reach)
  shin.position.copy(shin.userData.rest);shin.position.x=-sway*.65
  foot.position.copy(foot.userData.rest)
  hip.updateWorldMatrix(true,true)
  foot.position.copy(shin.worldToLocal(new V(1.73*s,.47+h,z)))
  let offer=s===1?greet:0,fetch=s===-1?get:0,raise=s===-1?lift:0
  let fold=s===1?inspect*.95:inspect*.34
  let speak=talk&&s===1?wave(age,.55,2,4.4,6.9):0
  upper.rotation.set(-.083-.115*sin(3*w+s*.75)-.25*fold-.28*offer+.33*reach*s*s+.22*fetch-.71*raise-.22*speak,
     s*(.045*sin(2*w)+-.32*fold+.38*offer+.26*speak)+.02*fetch+.42*raise,
     s*(.064+.053*cos(3*w+s)+.28*stretch+.14*puff+.115*offer-.09*fetch-.27*fold+.24*sin(pi*raise)))
  fore.rotation.set(-.171-.106*cos(3*w+s)-1.18*fold-1.21*offer+.79*fetch-1.94*raise-.8*speak-.35*stretch,0,
   s*(-.048-.06*cos(4*w)-.32*fold-.22*offer-.15*speak-.55*fetch+.45*raise))
  hand.rotation.set(.105*sin(4*w+s)+.28*fold-.64*offer+.25*offer*cos(13*w)+.35*raise,-.86*fold,s*(.105*sin(4*w)+.27*offer*sin(14*w)-.15*fold))
  digits.rotation.z=-s*(.13+.15*sin(5*w+s)+.26*fold+.33*(s<0?hold:0))
  thumb.rotation.z=s*(.10+.08*cos(6*w)+.18*(s<0?hold:0))
 }
 root.updateMatrixWorld(true)
 setGrip(get,lift,hold,t)
 for(let fn of wrists)fn()
 for(let fn of fingers)fn(hold,smooth(.03,.43,inspect),t,get)
 for(let fn of fabric)fn(dt)
}
let lids=[]
for(let side of [-1,1])for(let up of [-1,1]){
 let g=new T.PlaneGeometry(1,1,40,12),o=skin(g,mat(0x9e4937,.04,.5),[['lid',g.attributes.position.count]]);o.frustumCulled=false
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
 if(playing)seconds=(seconds+dt)%24
 perform(dt)
 clock.value=seconds*tau/12
 let blink=0
 for(let t of [1.8,5.67,6.12,10.45,13.12,16.93,19.5,22.74]){
  let q=(seconds-t)/(seconds<t?.102:.19)
  blink=Math.max(blink,Math.exp(-q*q*2.5))
 }
 for(let update of lids)update(blink)
}
$('#idle').onclick=e=>{playing=!playing;if(active==='talk'){if(playing)voice.play().catch(()=>{});else voice.pause()};e.currentTarget.textContent=playing?'暂停待机':'继续待机';e.currentTarget.classList.toggle('on',!playing)}


for(let [name,n,l,tags] of meta){
 let verts=Float32Array.from(new Int16Array(buf,pos,3*n),x=>x/3000);pos+=6*n
 let index=new Uint32Array(buf.slice(pos,pos+l*4));pos+=l*4
 for(let i=1;i<l;i++)index[i]+=index[i-1]
 let mask=new Uint8Array(n),ii=0
 for(let [label,count] of tags){
  for(let j=ii;j<ii+count;j++){
   let y=verts[3*j+1]
   if((label==='臂掌'||label==='疣')&&Math.abs(verts[3*j])>3&&y>2.91&&y<3.52){
    let q=.66*smooth(3.41,2.96,y),x=verts[3*j],z=verts[3*j+2]
    verts[3*j]=x+(Math.sign(x)*4.09-x)*q;verts[3*j+2]=z+(.52-z)*q
   }
   if(label==='甲'||label==='臂掌'||(label==='疣'&&Math.abs(verts[j*3])>3&&y<5.83))mask[j]=1
  }
  ii+=count
 }
 let nidx=0
 for(let j=0;j<index.length;j+=3)if(!mask[index[j]]&&!mask[index[j+1]]&&!mask[index[j+2]]){
  index[nidx++]=index[j];index[nidx++]=index[j+1];index[nidx++]=index[j+2]
 }
 if(!nidx)continue
 index=index.slice(0,nidx)
 let g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(verts,3));g.setIndex(new T.BufferAttribute(index,1));g.computeVertexNormals()
 let shiny=['鎏金','古铜','碧','琥珀','漆'].includes(name)
 let m=mat(palette[name],['鎏金','古铜'].includes(name)?.57:.027,shiny?.36:.64)
 const sk=skin(g,m,tags)
 register(sk,name)
 if(tags.some(t=>t[0]==='瓶')){
  let geo=new T.BufferGeometry()
  for(let a of Object.keys(g.attributes))geo.setAttribute(a,g.attributes[a])
  geo.setIndex(Array.from(index).filter(i=>g.attributes.skinIndex.getX(i)===bottle.idx))
  let obj=put(new T.SkinnedMesh(geo,m));obj.bindMode=T.DetachedBindMode;obj.bind(skeleton,new T.Matrix4());obj.frustumCulled=false;obj.visible=false
  obj.userData=sk.userData;flaskCopies.push(obj)
 }
}
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-10,right:10,top:13,bottom:-8,near:.1,far:38});key.shadow.camera.updateProjectionMatrix();key.shadow.normalBias=.035;key.shadow.bias=-.00024;key.shadow.radius=2
parts.forEach(o=>{o.castShadow=true;o.receiveShadow=true});scene.children.forEach(o=>{if(o.isMesh&&o.position.y<=0)o.receiveShadow=true})
R.shadowMap.autoUpdate=true;R.shadowMap.needsUpdate=true;
style(stone,'BRASS');style(black,'BRASS');style(wood,'BRASS');let nav=[...document.querySelectorAll('nav button')],motion=null,mode=0
function select(i){nav.forEach((b,k)=>b.classList.toggle('on',i===k));mode=i}
function stop(){motion=null;ctrl.autoRotate=false;$('#spin').classList.remove('on')}
function go(target,end,instant=false){
 stop();if(instant){cam.position.copy(end);ctrl.target.copy(target);ctrl.update();return}
 motion={from:cam.position.clone().sub(ctrl.target),to:end.clone().sub(target),old:ctrl.target.clone(),target,time:performance.now()}
}
function preset(i,instant=false){
 if(focus)exitDetail()
 select(i);let [x,y,z,a,r,h]=[[0,4.27,0,-.32,20.7,2.7],[0,8.43,1.35,.26,6,.8],[0,3.26,2,0,5.9,.23],[0,4.3,-.8,3.49,14,1.85],[0,4,0,-.51,24.6,9]][i]
 r*=Math.max(1,.93/cam.aspect);ctrl.maxDistance=Math.max(29,25*Math.max(1,.93/cam.aspect))
 go(new V(x,y,z),new V(x+Math.sin(a)*r,y+h,z+r*Math.cos(a)),instant)
}
function resize(){cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();R.setPixelRatio(Math.max(1,Math.min(1.55,Math.max(devicePixelRatio,1.25),1840/innerWidth)));R.setSize(innerWidth,innerHeight);if(mode>=0)preset(mode,true)}
let focus='',keepVisible=new Map(),savedCamera=null
const slider=$('#position'),detail=$('#detail'),timeText=$('#timeText')
function exitDetail(){
 if(!focus)return
 focus=''
 for(let [o,visible] of keepVisible)o.visible=visible
 keepVisible.clear()
 for(let o of flaskCopies)o.visible=false
 ctrl.maxPolarAngle=1.56;ctrl.minDistance=2;ctrl.enablePan=true
 $('#review').hidden=true;document.body.classList.remove('macro')
 detail.textContent='手部细看';detail.classList.remove('on')
 R.shadowMap.needsUpdate=true
 stop();active='';queued='';age=0
 if(!playing)$('#idle').click()
 preset(0,true);actBtns.forEach(o=>o.classList.remove('on'))
}
function inspectGrip(kind){
 if(focus)exitDetail()
 voice.pause();stop();select(-1);queued='';active=kind;focus=kind
 const flask=kind==='flask'
 age=flask?3.38:1.91
 if(playing)$('#idle').click()
 slider.max=flask?6.99:4.59;slider.value=age;$('#review').hidden=false
 document.body.classList.add('macro')
 detail.classList.add('on');detail.textContent='返回全身'
 actBtns.forEach(o=>o.classList.toggle('on',o.dataset.act===kind))
 for(let o of [...scene.children,...surfaceParts]){
   if(o.isLight||o===root||o===bar||o.parent===bar||o.parent===token||o.parent===rig[flask?-1:1].hand||o===token)continue
   if(!keepVisible.has(o))keepVisible.set(o,o.visible)
   o.visible=false
 }
 keepVisible.set(bar,bar.visible);bar.visible=flask
 for(let o of flaskCopies)o.visible=flask
 ctrl.maxPolarAngle=pi-.01;ctrl.minDistance=1.1;ctrl.enablePan=false
 animate(0);root.updateMatrixWorld(true)
 ctrl.target.copy(detailPoint())
 cam.position.copy(ctrl.target).add((flask?new V(-4.01,.81,5.83):new V(.52,.75,4.42)).multiplyScalar(Math.max(1,.78/cam.aspect)))
 ctrl.update();R.shadowMap.needsUpdate=true
}
function detailPoint(){
 if(focus==='flask')return bar.position.clone().add(new V(0,-.86,0))
 return token.getWorldPosition(new V()).lerp(rig[1].hand.getWorldPosition(new V()),.33)
}
function follow(){
 root.updateMatrixWorld(true)
 let target=detailPoint()
 cam.position.add(target.clone().sub(ctrl.target));ctrl.target.copy(target)
 slider.value=age;timeText.textContent=age.toFixed(2)+' 秒'
}
detail.onclick=()=>focus?exitDetail():inspectGrip(active==='coin'?'coin':'flask')
slider.oninput=()=>{if(playing)$('#idle').click();age=+slider.value;R.shadowMap.needsUpdate=true}
$('#switch').onclick=()=>inspectGrip(focus==='flask'?'coin':'flask')
$('#playback').onclick=()=>{if(age>=+slider.max-.02)age=0;$('#idle').click()}


window.onresize=resize;resize()
nav.forEach((b,i)=>b.onclick=()=>preset(i))
ctrl.addEventListener('start',()=>{stop();select(-1)})
$('#spin').onclick=e=>{motion=null;ctrl.autoRotate=e.currentTarget.classList.toggle('on')}
$('#clay').onclick=e=>{let on=e.currentTarget.classList.toggle('on');parts.concat(surfaceParts,flaskCopies).forEach(o=>o.material=on?o.userData.plaster:o.userData.base)}
$('#light').onclick=e=>{let on=e.currentTarget.classList.toggle('on');hemi.intensity=on?2.6:1.04;key.color.set(on?0xc6eaff:0xffe9cc);key.position.x=on?5:-6;R.shadowMap.needsUpdate=true}
$('#full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()
document.onfullscreenchange=()=>$('#full').textContent=document.fullscreenElement?'退出全屏':'全屏'
R.domElement.ondblclick=e=>{if(focus)return;let ray=new T.Raycaster();ray.setFromCamera(new T.Vector2(2*e.clientX/innerWidth-1,1-2*e.clientY/innerHeight),cam);let hit=ray.intersectObjects(parts)[0];if(hit)go(hit.point,hit.point.clone().addScaledVector(ray.ray.direction,-4.5))}
window.onkeydown=e=>{if(e.key==='Home'||e.key==='r')preset(0)}
msg.remove()
let last=performance.now()
R.setAnimationLoop(now=>{
 if(motion){let {from,to,old,target,time}=motion,k=Math.min(1,(now-time)/850);k=k*k*(3-2*k)
 let a=new T.Spherical().setFromVector3(from),b=new T.Spherical().setFromVector3(to)
 ctrl.target.lerpVectors(old,target,k)
 cam.position.setFromSphericalCoords(a.radius+k*(b.radius-a.radius),a.phi+k*(b.phi-a.phi),a.theta+k*Math.atan2(Math.sin(b.theta-a.theta),Math.cos(b.theta-a.theta))).add(ctrl.target)
 if(k>=1)motion=null}
 animate(Math.min(.16,Math.max(0,(now-last)/1000)));if(focus)follow();dust.rotation.y=now*.000034;dust.position.y=Math.sin(now*.0004)*.55;ctrl.update(Math.max(0,(now-last)/1000));last=now;for(let o of decor)o.visible=!focus&&o.position.x*cam.position.x+o.position.z*cam.position.z<60;for(let o of roof)o.visible=!focus&&cam.position.y<12;R.render(scene,cam)
})
}
start().catch(e=>{msg.textContent='无法开启三维场景，请使用支持 WebGL 2 的新版浏览器。';console.error(e)})

