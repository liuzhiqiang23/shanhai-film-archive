import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {camera,renderer,clock,park,params,lite,V,clamp,lerp,pi} from './world.js'
import {atmosphere,render,resize} from './atmosphere.js'
import './land.js'
import {cullPlants} from './botany.js'
import './garden.js'
import {life,barge} from './life.js'
import {soundscape} from './sound.js'
const $=q=>document.querySelector(q)
const views=[
 ['湖上','金陵晚照','一湖烟水，半城春色',[570,203,-370],[-505,7,96]],
 ['玄武门','玄武门','三道拱门，向湖而开',[-1131,6.1,-26],[-1187,13,-15]],
 ['环洲','环洲烟柳','长堤分水，柳色入城',[-859,67,114],[-843,2,-164]],
 ['樱洲','樱洲花海','走过樱桥，春深似海',[-688,5.3,-313],[-654,3.4,-292]],
 ['芳桥','芳桥过客','一步一景，水接梁洲',[-582,8,-518],[-624,3,-540]],
 ['梁洲','梁洲 · 闻鸡亭','亭前一池荷，远处一声钟',[-654,4,-964],[-636,7,-908]],
 ['荷塘','曲水听荷','风动荷叶，水映飞檐',[-633,1.9,-950],[-636,4.55,-916]],
 ['翠洲','翠洲云树','沿着水上栈道，去听林间鸟鸣',[-276,23,-510],[-150,4,-621]],
 ['菱洲','菱洲山岚','越过长堤，遥望钟山',[-385,63,233],[451,56,231]],
 ['台城','台城塔影','城墙尽处，鸡鸣寺在树梢',[-274,44,765],[-409,37,1017]],
 ['紫峰','湖西天际','看金陵城的灯，一盏盏亮起',[-522,11,263],[-1573,116,1015]],
 ['北湖','北湖归舟','列车到站，游船归岸',[-508,28,-1466],[-348,17,-1765]],
 ['全景','五洲全景','从空中看，湖与城相拥',[76,2980,1600],[0,0,-125]],
 ['画舫','画舫听风','随一叶舟，看梁洲从水上经过',[-667,4.48,-988],[-658,1.56,-971]],
 ['花径','樱洲 · 花径','穿过树影，去樱桥看水',[-662.21,3.35,-271.86],[-660.42,3.65,-296.7]],
 ['柳岸','环洲 · 柳岸','沿湖散步，柳枝在风里轻摇',[-593.65,3.27,155.02],[-628.11,3.58,136.8]],
 ['小叙','湖畔 · 小叙','柳下闲谈，身后是湖光城影',[-601.19,3.16,157.05],[-602,2.92,159]]
]
const controls=new OrbitControls(camera,renderer.domElement)
controls.maxPolarAngle=pi*.56
controls.minDistance=2;controls.maxDistance=6050;controls.screenSpacePanning=false
controls.enableDamping=true;controls.dampingFactor=.12
const nav=$('nav')
let time=['day','sunset','night'].indexOf(params.get('time'))
if(time<0)time=1
let weather=Math.max(0,['clear','rain','snow'].indexOf(params.get('weather')))
let current=clamp(parseInt(params.get('view'))||0,0,views.length-1),flight,tour=false,elapsed=0
function sky(){
 for(const [id,v] of [['#time',time],['#weather',weather]])Array.from($(id).children).forEach((b,i)=>{
  b.setAttribute('aria-pressed',i===v)
  b.onclick=()=>{if(id==='#time')time=i;else weather=i;sky()}
 })
 atmosphere(time,weather);soundscape(time,weather)
}
const change=$('#quality')
change.textContent=lite?'切高清':'切流畅'
change.onclick=()=>{
 const u=new URL(location.href)
 u.searchParams.set('quality',lite?'high':'lite')
 u.searchParams.set('view',current)
 u.searchParams.set('time',['day','sunset','night'][time])
 u.searchParams.set('weather',['clear','rain','snow'][weather])
 location.assign(u.href)
}
const canvas=$('#map canvas'),ctx=canvas.getContext('2d')
const project=([x,y,z])=>[330+x*.184,428+z*.184]
const pins=[]
function drawMap(){
 ctx.clearRect(0,0,660,740)
 ctx.beginPath()
 for(const ring of park.rings){
  ring.forEach(([x,z],i)=>ctx[i?'lineTo':'moveTo'](...project([x,0,z])))
  ctx.closePath()
 }
 ctx.fillStyle='#659caa';ctx.fill('evenodd')
 ctx.font='25px serif';ctx.textAlign='center'
 views.forEach(([name,,,eye,p],i)=>{
  if(i===12)return
  const [x,z]=project(i===8?[-219,0,220]:p)
  const [tx,ty]=[[415,378],[69,433],[123,365],[226,476],[147,316],[155,229],[266,217],[378,266],[370,490],[250,641],[67,584],[270,66],null,[106,190],[280,420],[177,520],[278,550]][i]
  pins[i]=[tx,ty,x,z]
  ctx.strokeStyle='#fcf1c5aa';ctx.lineWidth=1.7
  ctx.beginPath();ctx.moveTo(x,z);ctx.lineTo(tx,ty+(ty>z?-24:10));ctx.stroke()
  ctx.fillStyle=current===i?'#ffbe60':'#fff4d8'
  ctx.beginPath();ctx.arc(x,z,8,0,7);ctx.fill()
  ctx.fillText(name,tx,ty)
 })
}
canvas.onclick=e=>{
 const b=canvas.getBoundingClientRect()
 let best=Infinity,id=0
 views.forEach((v,i)=>{
  if(!pins[i])return
  const [tx,ty,x,z]=pins[i],mx=e.offsetX*660/b.width,my=e.offsetY*740/b.height
  const d=Math.min(Math.hypot(x-mx,z-my),Math.hypot(tx-mx,ty-8-my))
  if(d<best){id=i;best=d}
 })
 select(id)
}
$('#locate').onclick=()=>{$('#map').hidden=!$('#map').hidden;drawMap()}
let tracking=false
const shift=new V(),focus=new V()
function stop(){
 tracking=false
 tour=false;flight=null
 $('#tour').textContent='▶ 巡游';$('#tour').setAttribute('aria-pressed',false)
}
function select(i,initial=false,auto=false){
 if(!auto)stop()
 current=i;elapsed=0;tracking=i===13
 const [,title,verse,p,q]=views[i]
 const end=new V(...p),target=new V(...q)
 if(tracking){
  const [x,z]=barge(clock.value)
  shift.set(x+658,0,z+971)
  end.add(shift);target.add(shift)
 }
 if(innerWidth<innerHeight&&i===6){
  end.set(-632,2.3,-953);target.set(-636,5.61,-916)
 }
 if(innerWidth<innerHeight&&i===16)end.sub(target).multiplyScalar(1.93).add(target)
 if(innerWidth<innerHeight&&i===5)end.set(-647,4.25,-957)
 if(innerWidth<innerHeight&&i<14&&i!==6&&i!==5)end.sub(target).multiplyScalar(i===12?1.7:i===1?1.46:i===4?1.65:1.3).add(target)
 $('h1').textContent=title;$('#verse').textContent=verse
 $('#map').hidden=true
 Array.from(nav.children).forEach((b,j)=>b.setAttribute('aria-pressed',i===j))
 const b=nav.children[i]
 nav.scrollTo({left:b.offsetLeft-nav.offsetLeft-(nav.clientWidth-b.clientWidth)/2,behavior:initial?'instant':'smooth'})
 controls.enableDamping=false;controls.update();controls.enableDamping=true
 if(initial){
  camera.position.copy(end);controls.target.copy(target)
 }else{
  const a=camera.position.clone(),b=controls.target.clone(),dist=a.distanceTo(end)
  flight={a,b,end,target,dur:auto?5.3:1.7,height:Math.min(340,dist*.27),t:0}
 }
}
views.forEach(([name],i)=>{
 const b=document.createElement('button');b.textContent=name;b.onclick=()=>select(i);nav.append(b)
})
nav.onwheel=e=>{nav.scrollLeft+=e.deltaY}
controls.addEventListener('start',stop)
$('#tour').onclick=()=>{
 if(tour)return stop()
 tour=true;elapsed=7.5
 $('#tour').textContent='Ⅱ 暂停';$('#tour').setAttribute('aria-pressed',true)
}
function hideUI(hidden){
 $('#ui').hidden=hidden;$('#clean').hidden=!hidden
}
$('#hide').onclick=()=>hideUI(true)
$('#clean').onclick=()=>hideUI(false)
addEventListener('keydown',e=>{if(e.key==='Escape'){hideUI(false);stop()}})
addEventListener('resize',resize)
resize();select(current,true);sky()
let last=performance.now(),frames=0
function tick(now){
 const dt=clamp((now-last)/1000,0,.24)
 last=now;clock.value+=dt;elapsed+=dt
 if(tracking){
  const [x,z]=barge(clock.value)
  focus.set(x+658,0,z+971)
  const delta=focus.clone().sub(shift)
  shift.copy(focus)
  if(flight){flight.end.add(delta);flight.target.add(delta)}
  else{camera.position.add(delta);controls.target.add(delta)}
 }
 if(flight){
  const f=flight
  f.t=Math.min(1,f.t+dt/f.dur)
  const k=f.t*f.t*(3-2*f.t),lift=f.height*Math.sin(k*pi)
  camera.position.lerpVectors(f.a,f.end,k);camera.position.y+=lift
  controls.target.lerpVectors(f.b,f.target,k)
  if(f.t>=1)flight=null
 }else if(tour){
  if(elapsed>12)select((current+1)%views.length,false,true)
  else{
   const d=camera.position.sub(controls.target)
   d.applyAxisAngle(new V(0,1,0),dt*.018).multiplyScalar(1-.006*dt)
   camera.position.add(controls.target)
  }
 }
 controls.target.y=clamp(controls.target.y,0,510)
 controls.target.x=clamp(controls.target.x,-2040,1900)
 controls.target.z=clamp(controls.target.z,-2050,1550)
 controls.update()
 if(camera.position.y<1.15){
  camera.position.y=1.15
  camera.lookAt(controls.target)
 }
 camera.near=clamp(camera.position.y*.037,.11,180);camera.updateProjectionMatrix()
 cullPlants(camera.position)
 life(clock.value,time,weather)
 render()
 if(++frames===2)$('#loading').hidden=true
 requestAnimationFrame(tick)
}
requestAnimationFrame(tick)
