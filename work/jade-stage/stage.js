import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js'
const $=s=>document.querySelector(s),notice=$('#notice'),canvas=$('canvas')
let timer
function msg(s,ms=3300){clearTimeout(timer);notice.textContent=s;notice.hidden=false;if(ms)timer=setTimeout(()=>notice.hidden=true,ms)}
try{start()}catch(err){console.error(err);msg('场景初始化失败，请用支持 WebGL 2 的浏览器打开。',0)}
function start(){
const R=new T.WebGLRenderer({canvas,antialias:true,alpha:false}),S=new T.Scene(),C=new T.PerspectiveCamera(36,1,.03,65),ctrl=new OrbitControls(C,canvas)
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.12;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap
const room=new RoomEnvironment(),gen=new T.PMREMGenerator(R)
S.environment=gen.fromScene(room,.045).texture;S.environmentIntensity=.53;gen.dispose();room.dispose()
S.background=new T.Color(0x071717);S.fog=new T.FogExp2(0x052322,.085)
ctrl.enableDamping=true;ctrl.enablePan=false;ctrl.minPolarAngle=.38;ctrl.maxPolarAngle=Math.PI*.539
let seed=823
const V=T.Vector3,pi=Math.PI,tau=2*pi,{sin,cos}=Math,rand=()=>((seed=seed*16807%2147483647)/2147483647)
function add(parent,o,x=0,y=0,z=0){parent.add(o);o.position.set(x,y,z);return o}
const group=(p,...a)=>add(p,new T.Group(),...a),mat=(color,metalness=.6,roughness=.3,extra={})=>new T.MeshStandardMaterial({color,metalness,roughness,...extra}),lit=(color)=>new T.MeshBasicMaterial({color,toneMapped:false})
function mesh(p,g,m,...a){return add(p,new T.Mesh(g,m),...a)}
const bronze=mat(0xa46b32,.89,.31),gold=mat(0xffcb73,.87,.21),ink=mat(0x142328,.75,.27),jade=mat(0x076450,.68,.23),mint=lit(0x93ffda),ivory=lit(0xffdc92)
function ring(p,r,b,m,y=0){return mesh(p,new T.TorusGeometry(r,b,10,144),m,0,y)}
function band(p,r,h,m,y=0,r2=r){let o=mesh(p,new T.CylinderGeometry(r,r2,h,128),m,0,y);o.receiveShadow=true;return o}
function hoop(p,r,b,m,y){let a=ring(p,r,b,m,y);a.rotation.x=pi/2;return a}
function batch(p,g,m,n,f){let o=add(p,new T.InstancedMesh(g,m,n)),tmp=new T.Object3D()
 for(let i=0;i<n;i++){tmp.position.set(0,0,0);tmp.rotation.set(0,0,0);tmp.scale.setScalar(1);f(tmp,i,tau*i/n);tmp.updateMatrix();o.setMatrixAt(i,tmp.matrix)}
 return o}
function ticks(p,r,n,m,w,h,d){return batch(p,new T.BoxGeometry(),m,n,(o,i,a)=>{o.position.set(sin(a)*r,cos(a)*r,0);o.rotation.z=-a;o.scale.set(w,h*(i%5?.54:1),d)})}
const spot=add(S,new T.DirectionalLight(0xffedca,2.65),3,6,4);spot.castShadow=true
Object.assign(spot.shadow.camera,{left:-2.3,right:2.3,top:2.3,bottom:-2.3,near:.2,far:14});spot.shadow.camera.updateProjectionMatrix()
spot.shadow.mapSize.setScalar(1024);spot.shadow.normalBias=.008
add(S,new T.DirectionalLight(0x48ffce,3.7),-2,3,-4);add(S,new T.HemisphereLight(0xd5fff5,0x8e6e49,.67))
let lamp=add(S,new T.PointLight(0x09ff98,3.4,4),0,1.62,.35)
function tex(n,draw){let c=document.createElement('canvas');c.width=c.height=n;let ctx=c.getContext('2d');draw(ctx,n);let t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t}
const bloom=tex(128,(q,n)=>{let g=q.createRadialGradient(64,64,0,64,64,64);for(let [a,c] of [[0,'#fff'],[.11,'#ffffffae'],[.36,'#ffffff41'],[1,'#ffffff00']])g.addColorStop(a,c);q.fillStyle=g;q.fillRect(0,0,n,n)})
function glow(p,x,y,z,col,size,alpha){let a=add(p,new T.Sprite(new T.SpriteMaterial({map:bloom,color:col,transparent:true,opacity:alpha,blending:T.AdditiveBlending,depthWrite:false})),x,y,z);a.scale.setScalar(size);return a}
const windowMap=tex(1024,(q,n)=>{
q.fillStyle='#071918';q.fillRect(0,0,n,n);q.translate(512,512);q.strokeStyle='#071814';q.lineWidth=4
for(let j=0;j<12;j++)for(let i=0;i<48;i++){
let a=tau/48*i,r=42*j+1;q.save();q.rotate(a);q.fillStyle=['#176951','#1a5148','#0b302c','#408269','#2c6c60','#ae995e'][Math.floor(rand()*5+(j==10&&i%2==0?1:0))]
q.beginPath();q.arc(0,0,r,0,tau/48);q.arc(0,0,r+42,tau/48,0,true);q.closePath();q.fill();q.stroke();q.restore()}
for(let i=0;i<16;i++){q.rotate(tau/16);q.beginPath();q.moveTo(0,56);q.bezierCurveTo(30,145,180,240,0,460);q.bezierCurveTo(-180,240,-30,145,0,56);q.strokeStyle='#081615';q.lineWidth=15;q.stroke();q.strokeStyle='#ab8f53';q.lineWidth=2;q.stroke()}
for(let r of [68,82,370,427,460,495]){q.beginPath();q.arc(0,0,r,0,tau);q.lineWidth=11;q.strokeStyle='#081615';q.stroke();q.lineWidth=2;q.strokeStyle='#b99658';q.stroke()}
})
for(let i=0;i<8;i++){
let p=group(S);p.rotation.y=i*pi/4;let q=group(p,0,2.15,-6.7)
mesh(q,new T.PlaneGeometry(5.66,11),mat(0x091719,.2,.9),0,1,-.15)
mesh(q,new T.CircleGeometry(2.52,88),new T.MeshBasicMaterial({map:windowMap,color:0x71988b}))
ring(q,2.5,.09,bronze);ring(q,2.57,.03,gold)
let pillar=group(p,2.72,0,-6.53)
band(pillar,.36,10,ink,4);for(let h of [.2,.38,.52,3.9,4.1,4.2])band(pillar,.45,.09,bronze,h)
batch(pillar,new T.CylinderGeometry(.05,.05,4,8),bronze,14,(o,i,a)=>o.position.set(.36*sin(a),2,.36*cos(a)))
}
band(S,9,.15,ink,-.44)
for(let [y,r,h,m] of [[-.33,2.52,.14,bronze],[-.24,2.43,.13,ink],[-.17,2.32,.05,gold],[-.1,2.26,.14,ink],[-.015,2.2,.03,bronze],[.008,2.14,.02,ink]])band(S,r,h,m,y)
for(let r of [.38,.41,.96,1.03,1.44,1.52,1.56,1.86,2.09])hoop(S,r,.008,r===1.52?mint:gold,.023)
const marks=group(S,0,.023);marks.rotation.x=-pi/2;ticks(marks,1.71,180,bronze,.014,.24,.012)
const moteG=new T.BufferGeometry(),pos=[]
for(let i=0;i<840;i++)pos.push((rand()-.5)*10,rand()*7-1,(rand()-.5)*9)
moteG.setAttribute('position',new T.Float32BufferAttribute(pos,3))
let dust=add(S,new T.Points(moteG,new T.PointsMaterial({map:bloom,size:.042,color:0xffd788,transparent:true,blending:T.AdditiveBlending,opacity:.9,depthWrite:false})))
const orb=group(S,0,1.61,0),core=group(orb),halos=[]
for(let i=0;i<3;i++){
let r=1.2-.171*i,p=group(orb);halos.push(p)
ring(p,r,.038,i===1?jade:bronze);for(let b of [-1,1])ring(p,r+b*.044,.009,gold)
ticks(p,r,120,gold,.012,.08,.082)
batch(p,new T.OctahedronGeometry(1),i===1?mint:gold,12,(o,j,a)=>{o.position.set(r*sin(a),r*cos(a),0);o.rotation.z=-a;o.scale.set(.045,.1,.066)})
if(i===0){ring(p,r+.106,.005,gold);ticks(p,r+.106,180,bronze,.01,.082,.013)
batch(p,new T.OctahedronGeometry(),jade,8,(o,j,a)=>{o.position.set(r*sin(a),r*cos(a),0);o.rotation.z=-a;o.scale.set(.09,.206,.079)})}
}
const crystal=mat(0x19bc88,.52,.14,{flatShading:true,emissive:0x005131})
const cut=new T.OctahedronGeometry(1,1),stone=mesh(core,cut,crystal);stone.scale.set(.39,.78,.39)
let frame=add(stone,new T.LineSegments(new T.EdgesGeometry(cut),new T.LineBasicMaterial({color:0x9fffd1,transparent:true,opacity:.65})))
let flare=glow(orb,0,0,0,0x00ff99,3,.62)
const petals=[]
for(let i=0;i<10;i++){
let p=group(orb);p.rotation.y=tau*i/10;let q=group(p,.5);petals.push(q)
let b=mesh(q,new T.OctahedronGeometry(),i%2?jade:bronze);b.scale.set(.088,.47,.12)
let a=mesh(q,new T.OctahedronGeometry(),gold,.035,0);a.scale.set(.067,.41,.077)
let c=mesh(q,new T.OctahedronGeometry(),mint,.096,0);c.scale.set(.018,.2,.018)
}
for(let s of [-1,1]){let p=group(core,0,.81*s);p.scale.y=s;band(p,.024,.22,gold,0,.13);band(p,.134,.026,gold,-.115);hoop(p,.153,.008,mint,-.09)}
orb.traverse(o=>{if(o.isMesh)o.castShadow=true})
let subject=null,mixer=null,acts=[],last=null,running=true,automatic=true,mode=0,time=0,next=6,elapsed=0,weight=[1,0,0],switches=0
const bar=$('#modes'),auto=$('#auto'),play=$('#play'),input=$('input'),title=$('h1'),hint=$('#hint')
function playState(v){running=v;play.innerHTML='<svg viewBox="0 0 24 24" fill="currentColor"><path stroke-width="3" d="'+(v?'M8 5v14m8-14v14':'M7 4v16l13-8Z')+'"/></svg>';play.title=v?'暂停':'播放';play.setAttribute('aria-label',play.title)}
function shuffle(v){automatic=v;auto.classList.toggle('on',v);auto.setAttribute('aria-pressed',String(v));next=time+4+rand()*3}
function select(i){
 mode=i;elapsed=0;switches++;next=time+4.2+rand()*3.5
 Array.from(bar.children).forEach((b,k)=>{b.classList.toggle('on',k===i);b.setAttribute('aria-pressed',String(k===i))})
 if(acts.length){let act=acts[i];if(last!==act){if(last)last.fadeOut(.48);act.reset().fadeIn(.48).play();last=act}next=time+Math.min(15,Math.max(4,act.getClip().duration+.3))}
}
function modes(names){
 bar.replaceChildren();auto.hidden=names.length<2;bar.hidden=false
 names.forEach((name,i)=>{const b=document.createElement('button'),s=document.createElement('span');s.textContent=name;b.append(s);bar.append(b);b.onclick=()=>{playState(true);shuffle(false);select(i)}})
 playState(true);shuffle(names.length>1);select(0)
}
play.onclick=()=>playState(!running)
auto.onclick=()=>{shuffle(!automatic);if(automatic){playState(true);advance()}msg(automatic?'已开启随机切换':'已锁定当前动作',1300)}
function advance(){const n=bar.children.length;if(n>1)select((mode+1+Math.floor(rand()*(n-1)))%n)}
modes(['星轨','共振','绽放'])
let dist=6.6,wide=1.55
function resize(reset=false){
 let old=dist;C.aspect=innerWidth/innerHeight;C.updateProjectionMatrix()
 R.setPixelRatio(Math.min(devicePixelRatio,2,Math.sqrt(2300000/innerWidth/innerHeight)));R.setSize(innerWidth,innerHeight)
 dist=Math.max(innerHeight<510?7.15:6.45,wide*3.48/C.aspect)
 ctrl.minDistance=1.65;ctrl.maxDistance=Math.max(10,dist*1.35)
 if(reset){ctrl.target.set(0,1.49,0);C.position.set(0,1.49+dist*.1,dist)}else C.position.sub(ctrl.target).multiplyScalar(dist/old).add(ctrl.target)
 ctrl.update()
}
window.onresize=()=>resize();resize(true);$('#reset').onclick=()=>resize(true)
$('#full').hidden=!document.fullscreenEnabled;$('#full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()
$('#load').onclick=()=>{if(subject){restore();return}input.click()}
function restore(){
 if(mixer)mixer.stopAllAction()
 if(subject){S.remove(subject);subject.traverse(o=>{o.geometry?.dispose();for(let m of [].concat(o.material||[])){for(let t of Object.values(m))if(t?.isTexture)t.dispose();m.dispose()}})}
 mixer=subject=last=null;acts=[];wide=1.55;orb.visible=true;title.textContent='翠曜星仪';$('#load span').textContent='载入模型';hint.textContent='拖动旋转　·　滚轮或双指缩放';modes(['星轨','共振','绽放']);resize(true)
}
input.onchange=async()=>{
 let f=input.files[0];if(!f)return;input.value='';msg('正在本机读取模型…',0)
 try{
 let data=await f.arrayBuffer()
 if(new DataView(data).getUint32(0,true)!==0x46546c67)throw Error()
 const manager=new T.LoadingManager()
 manager.setURLModifier(url=>{if(!/^(blob:|data:)/.test(url))throw Error();return url})
 const gltf=await new GLTFLoader(manager).parseAsync(data,'')
 const model=gltf.scene,box=new T.Box3().setFromObject(model,true),size=box.getSize(new V()),mid=box.getCenter(new V())
 const k=2.88/Math.max(size.x,size.y,size.z);if(!Number.isFinite(k))throw Error()
 subject=group(S);subject.add(model);subject.scale.setScalar(k);subject.position.set(-mid.x*k,.025-box.min.y*k,-mid.z*k)
 subject.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}if(o.isLight)o.visible=false})
 orb.visible=false;title.textContent=f.name.replace(/\.glb$/i,'');$('#load span').textContent='返回星仪';wide=Math.max(1.1,k*size.x*.52)
 mixer=new T.AnimationMixer(model);acts=gltf.animations.filter(c=>c.duration>0).map(c=>mixer.clipAction(c))
 modes(acts.length?acts.map((a,i)=>a.getClip().name||'动作 '+(i+1)):['静态'])
 hint.textContent=acts.length?'本地预览　·　'+acts.length+' 段动作':'本地预览　·　模型未内置动作'
 resize(true);notice.hidden=true
 }catch{restore();msg('未能载入，请选择内嵌资源、未压缩的 GLB 文件。')}
}
let prev=performance.now()
function draw(now){
 const dt=Math.min(.07,(now-prev)/1000);prev=now
 if(running){
 time+=dt;elapsed+=dt;if(automatic&&time>next)advance()
 mixer?.update(dt)
 for(let i=0;i<3;i++)weight[i]+=((i===mode?1:0)-weight[i])*(1-Math.exp(-dt*3.1))
 let t=time,w=weight[1],b=weight[2],pulse=w*(.5+.5*sin(t*4.1))
 orb.position.y=1.61+.053*sin(t*1.55)
 core.rotation.y+=dt*(.45+2*pulse);stone.scale.set(.39+.08*pulse,.78+.1*b,.39+.08*pulse)
 halos.forEach((p,i)=>{p.rotation.set(.28*sin(t*.62)+i*.76+b*(1.46-i*.7),.24*cos(t*.67)+i*.51+w*.91*sin(t*1.3+i)-b*i*.51,t*(i%2?-.34:.19)+i);p.scale.setScalar(1+.052*pulse)})
 petals.forEach((p,i)=>{p.parent.rotation.y-=dt*(.51+w);p.position.set(.485+.19*b+.04*sin(2*t+i),.093*sin(1.6*t+i)+b*(i%2?.36:-.36),0);p.rotation.z=.15*cos(t+i)+b*(i%2?-1:1)*1.02})
 lamp.intensity=subject?.6:3.3+2*pulse;flare.material.opacity=.52+.4*pulse;dust.rotation.y=t*.046;dust.position.y=.32*sin(t*.45)
 }
 ctrl.update();R.render(S,C)
}
canvas.addEventListener('webglcontextlost',()=>msg('图形环境已暂停，请刷新页面。',0));notice.hidden=true;R.setAnimationLoop(draw)
}
