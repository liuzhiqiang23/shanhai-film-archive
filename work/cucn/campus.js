import {canopyLight,canopyCard,lawnEdges} from './nature.js'
import {campusLens} from './lens.js'
import {surfaces,glazing} from './surfaces.js'
import {neighbourhoods} from './neighbours.js'
import {weatherSystem} from './weather.js'
import {campusRoads} from './routes.js'
import {outerRoads,outerCity,outerTrees} from './exterior.js'
import {avenue} from './avenue.js'
import {campusLife} from './life.js'
import districts from './districts.json'
import skyImg from './maps/sky.webp'
import roadImg from './maps/road.webp'
import brickImg from './maps/brick.webp'
import fieldImg from './maps/grass.webp'
import pathImg from './maps/path.webp'
import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {Reflector} from 'three/addons/objects/Reflector.js'
import plan from './plan.json'
const $=s=>document.querySelector(s), canvas=$('canvas'),loading=$('#loading')
try{main()}catch(e){console.error(e);loading.hidden=false;loading.textContent='场景载入失败，请用支持 WebGL 2 的浏览器打开。'}
function main(){
const {sin,cos,PI,abs,round,min,max,hypot,atan2}=Math,TAU=PI*2,V=T.Vector3
let seed=814414
const rnd=()=>((seed=seed*16807%2147483647)/2147483647),pick=a=>a[Math.floor(rnd()*a.length)],clamp=(x,l,h)=>min(h,max(l,x))
const mobile=matchMedia('(pointer:coarse)').matches||innerWidth<720
const ren=new T.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'}),scene=new T.Scene(),cam=new T.PerspectiveCamera(39,1,.65,8500)
ren.shadowMap.enabled=true;ren.shadowMap.type=T.PCFShadowMap;ren.shadowMap.autoUpdate=false
scene.fog=new T.FogExp2(0xcde3e6,.00025)
const climate=weatherSystem(scene,cam,ren,mobile)
const ctrl=new OrbitControls(cam,canvas);ctrl.enableDamping=true;ctrl.dampingFactor=.12;ctrl.screenSpacePanning=false;ctrl.minDistance=3.8;ctrl.maxDistance=3200;ctrl.minPolarAngle=.025;ctrl.maxPolarAngle=1.569
const sun=new T.DirectionalLight(0xffebce,2.15),sky=new T.HemisphereLight(0xfffaff,0xd2cabb,1.6)
scene.add(sun,sun.target,sky);sun.castShadow=true;sun.shadow.mapSize.setScalar(min(ren.capabilities.maxTextureSize,mobile?2048:4096))
sun.shadow.normalBias=.055;sun.shadow.bias=-.000024;sun.shadow.radius=2.4
function texture(size,fn,h=size){
 const c=document.createElement('canvas');c.width=size;c.height=h;fn(c.getContext('2d'),size,h)
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=min(8,ren.capabilities.getMaxAnisotropy());return t
}
const material=(color,extra={})=>new T.MeshLambertMaterial({color,...extra})
const white=material(0xffffff),glass=material(0xffffff,{emissive:0xffba62,emissiveIntensity:0}),lit=material(0xfff4d2,{emissive:0xffd085,emissiveIntensity:.03}),pond=material(0x54a4a6)
const grassTex=texture(512,(q,n)=>{
 q.fillStyle='#a6be76';q.fillRect(0,0,n,n)
 for(let i=0;i<20000;i++){q.fillStyle=pick(['#395a2122','#ffffb633','#3455291a','#af901721']);let w=1+12*rnd();q.fillRect(n*rnd(),n*rnd(),w,w*.58)}
})
grassTex.wrapS=grassTex.wrapT=T.RepeatWrapping;grassTex.repeat.set(50,50)
const grass=material(0xf9fff4,{map:grassTex})
function mesh(g,m,x=0,y=0,z=0,cast=true){let a=new T.Mesh(g,m);a.position.set(x,y,z);scene.add(a);a.receiveShadow=true;a.castShadow=cast;return a}
const cube=new T.BoxGeometry(),rod=new T.CylinderGeometry(1,1,1,8),globe=new T.IcosahedronGeometry(1,0),lantern=new T.SphereGeometry(1,12,10),crown=new T.DodecahedronGeometry(1,0),batches=new Map()
const temp=new T.Object3D(),tint=new T.Color()
function add(g,m,c,x,y,z,w,h,d,a=0,tilt=0,roll=0){
 if(m===white&&y>.35&&(g===cube||g===rod)&&(c===cream||c===stone||c===trim||c===0xd4ccc1)&&Math.max(w,h,d)>.65)m=limestone
 let key=g.uuid+m.uuid+(g===cube||g===globe||g===leafPanel||g===crown||g===rod?':'+Math.floor(x/320)+':'+Math.floor(z/320):''),b=batches.get(key);if(!b){b={g,m,arr:[],col:[]};batches.set(key,b)}
 temp.position.set(x,y,z);temp.rotation.set(tilt,a,roll,'YXZ');temp.scale.set(w,h,d);temp.updateMatrix();b.arr.push(...temp.matrix.elements)
 tint.set(c);b.col.push(tint.r,tint.g,tint.b)
}
const box=(x,y,z,w,h,d,col,a=0,m=white,tilt=0,roll=0)=>add(cube,m,col,x,y,z,w,h,d,a,tilt,roll)
const pole=(x,y,z,r,h,c)=>add(rod,white,c,x,y,z,r,h,r)
function line(x,z,X,Z,w,y,h,c,m=white){box((x+X)/2,y,(z+Z)/2,hypot(X-x,Z-z)+.04,h,w,c,atan2(z-Z,X-x),m)}
function local(x,z,a=0){return (u,y,v,w,h,d,c,m=white,b=0,tilt=0,roll=0)=>box(x+u*cos(a)+v*sin(a),y,z-u*sin(a)+v*cos(a),w,h,d,c,a+b,m,tilt,roll)}
function loop(x,z,r,n=80,start=0,end=TAU){return Array.from({length:n+1},(_,i)=>[x+r*cos(start+(end-start)*i/n),z+r*sin(start+(end-start)*i/n)])}
function flat(p,y,m){let s=new T.Shape(p.map(([x,z])=>new T.Vector2(x,-z)));let o=mesh(new T.ShapeGeometry(s),m,0,y,0,false);o.rotation.x=-PI/2;return o}
function area(x,z,w,d,c,a=0,y=.14){box(x,y-.09,z,w,.18,d,c,a)}
const foliage=[0x548045,0x648c42,0x6e9847,0x5a8640,0x89a952,0x719755,0x336451,0x467240,0x88a04c,0x8c943e]
const cream=0xffefcf,stone=0xd6c6a7,red=0xbc6145,brick=0xac4f37,slate=0x475662,roofred=0xa74732,trim=0xfff7e3
const track=[],blocks=[],planted=[]
function road(points,w=7,c=0x888f8e,lined=false){
 track.push([points,w,c,lined])
}
const path=(p,w=3)=>road(p,w,0xdccfb8)
// Continuous, mitered strips share their cross-sections at bends. Raised curbs
// and white lines are interrupted at junctions instead of running across them.
function buildStreets(){
 const buffers=[[],[]],colours=[[],[]],tint=new T.Color()
 function strip(p,w,y,c,k){
  tint.set(c)
  const closed=hypot(p[0][0]-p.at(-1)[0],p[0][1]-p.at(-1)[1])<1e-4
  const norms=p.slice(1).map(([x,z],i)=>{
   let u=x-p[i][0],v=z-p[i][1],l=hypot(u,v)||1
   return [-v/l,u/l]
  })
  const verts=p.map(([x,z],i)=>{
   let a=norms[i-1]||(closed?norms.at(-1):norms[0]),b=norms[i]||(closed?norms[0]:norms.at(-1))
   let f=w*.5/max(.78,1+a[0]*b[0]+a[1]*b[1]),u=f*(a[0]+b[0]),v=f*(a[1]+b[1])
   return [[x-u,y,z-v],[x+u,y,z+v]]
  })
  for(let i=1;i<verts.length;i++){
   let [a,b]=verts[i-1],[c,d]=verts[i]
   buffers[k].push(...a,...b,...c,...c,...b,...d)
   for(let j=0;j<6;j++)colours[k].push(tint.r,tint.g,tint.b)
  }
 }
 for(let [p,w,c] of track){
  if(w<=4){strip(p,w+.47,.061,0xc1b5a1,0);strip(p,w,.073,c,0)}
  else {strip(p,w+3.5,.063,0xccc8bc,0);strip(p,w,w===22?.091:w>10?.086:.082,w===22?0x69747b:c,1)}
  for(let i=1;i<p.length;i++){
   let [x,z]=p[i-1],[X,Z]=p[i],u=X-x,v=Z-z
   lanes.push([x,z,u,v,u*u+v*v||1,w/2+(w<=4?.25:1.75),p,w])
  }
 }
 for(let k of [0,1]){
  let g=new T.BufferGeometry()
  g.setAttribute('position',new T.Float32BufferAttribute(buffers[k],3))
  g.setAttribute('color',new T.Float32BufferAttribute(colours[k],3))
  g.computeVertexNormals()
  let src=k?asphalt:paving,m=src.clone()
  m.onBeforeCompile=src.onBeforeCompile;m.customProgramCacheKey=src.customProgramCacheKey;m.vertexColors=true
  mesh(g,m,0,0,0,false)
 }
 function nearTurn(x,z,src,margin){
  for(let [X,Z,u,v,ll,r,p,w] of lanes){
   if(src===p||w<=4)continue
   let t=clamp(((x-X)*u+(z-Z)*v)/ll,0,1)
   if((x-X-u*t)**2+(z-Z-v*t)**2<(r+margin)**2)return true
  }
  return false
 }
 for(let [p,w,c,lined] of track){
  if(!lined||w<6||w===22)continue
  let d=3
  for(let i=1;i<p.length;i++){
   let [x,z]=p[i-1],[u,v]=p[i],l=hypot(u-x,v-z),a=atan2(z-v,u-x),co=cos(a),si=sin(a)
   for(;d<l;d+=8){
    const X=x+d*co,Z=z-d*si
    if((X>307&&X<337&&abs(co)>.98&&Z>-800&&Z<700)||nearTurn(X,Z,p,2))continue
    if(w>=7)box(X,.104,Z,2.85,.017,.139,w>=10?0xffd591:0xecebdc,a)
    if(w>=8&&l>18&&d>4&&d<l-4)for(let k of [-1,1]){
     const dx=(w*.5-.28)*k,px=X+si*dx,pz=Z+co*dx
     if(!nearTurn(px,pz,p,3.65))box(px,.103,pz,7.97,.015,.134,0xe9e6d5,a)
    }
   }
   d-=l
  }
 }
}
function disk(x,z,r,y,c,n=80){mesh(new T.CylinderGeometry(r,r,.24,n),material(c),x,y-.12,z,false)}
function avoid(x,z,w,d,a=0){blocks.push([x,z,w*.5,d*.5,cos(a),sin(a)])}
function inside(x,z,poly){let hit=false;for(let i=0,j=poly.length-1;i<poly.length;j=i++){let [a,b]=poly[i],[c,d]=poly[j];if((b>z)!=(d>z)&&x<(c-a)*(z-b)/(d-b)+a)hit=!hit}return hit}
const lanes=[]
function clear(x,z,pad){
 for(let [X,Z,w,d,c,s] of blocks)if(abs((x-X)*c-(z-Z)*s)<w+pad&&abs((x-X)*s+(z-Z)*c)<d+pad)return false
 for(let [X,Z,u,v,ll,w] of lanes){let t=clamp(((x-X)*u+(z-Z)*v)/ll,0,1);if((x-X-t*u)**2+(z-Z-t*v)**2<(w+pad)**2)return false}
 return !inside(x,z,plan.lake)&&!inside(x,z,plan.lotus)
}
const shadowTex=texture(128,(q,n)=>{let f=q.createRadialGradient(64,64,0,64,64,64);f.addColorStop(0,'#ffffffea');f.addColorStop(.47,'#ffffff96');f.addColorStop(1,'#ffffff00');q.fillStyle=f;q.fillRect(0,0,n,n)})
const shadowMat=new T.MeshBasicMaterial({map:shadowTex,transparent:true,depthWrite:false,color:0x253320,opacity:.42}),shadowPlane=new T.PlaneGeometry()
function ao(x,z,w,d,a=0,y=.12){add(shadowPlane,shadowMat,0xffffff,x,y,z,w,d,1,a,-PI/2)}
const terrain=texture(512,(q,n)=>{
 q.fillStyle='#dedfc1';q.fillRect(0,0,n,n)
 for(let i=0;i<8900;i++){let x=rnd()*n,y=rnd()*n,s=i<380?rnd()*14:1+rnd()*2;q.fillStyle=pick(['#a3956232','#eaffaa52','#c8d59488','#55834f30']);q.beginPath();q.arc(x,y,s,0,TAU);q.fill()}
})
const leafTex=texture(256,(q,n)=>{
 q.fillStyle='#74795c';q.fillRect(0,0,n,n)
 for(let i=0;i<4500;i++){let a=rnd()*n,b=rnd()*n,v=.49+.26*sin(a*.098)*cos(b*.122)+rnd()*.46
 q.fillStyle='rgba('+round(255*v)+','+round(268*v)+','+round(227*v)+',.76)';q.beginPath();q.ellipse(a,b,1+rnd()*6,1+rnd()*4,rnd()*3,0,TAU);q.fill()}
})
const leafy=material(0xffffff,{map:leafTex})

const leafPanel=canopyCard(mobile)
function hedge(x,z,w,d,h=1){
 box(x,h/2,z,w,h,d,0x5c7a36)
 for(let i=0;i<max(w,d);i+=1.12)add(crown,leafy,pick([0x91ad48,0x87ad47,0x92ad55]),x+(w>d?i-w/2:0),h,z+(d>w?i-d/2:0),1,.69,1,i)
}
const materialLoad=new T.LoadingManager()
let settled=false
materialLoad.onLoad=()=>{settled=true;canvas.dataset.materials='ready'}
const loaders=new T.TextureLoader(materialLoad)
function asset(uri){
 let m=loaders.load(uri,()=>{ren.shadowMap.needsUpdate=true;if(pond.userData.reflect)pond.userData.reflect.forceUpdate=true})
 m.colorSpace=T.SRGBColorSpace;m.wrapS=m.wrapT=T.RepeatWrapping;m.anisotropy=min(6,ren.capabilities.getMaxAnisotropy());return m
}
const clouds=asset(skyImg),brickMap=asset(brickImg),roadMap=asset(roadImg),pathMap=asset(pathImg),fieldMap=asset(fieldImg)
const dusk={value:0}
function finish(m,id,code,tex){
 m.customProgramCacheKey=()=>id
 m.onBeforeCompile=sh=>{
  sh.uniforms.detail={value:tex};sh.uniforms.dusk=dusk
  sh.vertexShader='varying vec3 worldP,worldN; varying vec2 pane;\n'+sh.vertexShader.replace('#include <project_vertex>',`
   #include <project_vertex>
   vec4 pt=vec4(transformed,1.);
   vec3 nn=normal;
   #ifdef USE_INSTANCING
    pt=instanceMatrix*pt; nn=mat3(instanceMatrix)*nn;
   #endif
   worldP=(modelMatrix*pt).xyz;worldN=normalize(mat3(modelMatrix)*nn);pane=uv;`)
  sh.fragmentShader='varying vec3 worldP,worldN; varying vec2 pane; uniform sampler2D detail; uniform float dusk;\n'+sh.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n'+code)
 }
 return m
}
const {asphalt,paving,sodMat,masonry,limestone,terra,bark,pavingLight}=surfaces(asset,climate,brickMap,roadMap,pathMap,fieldMap,mobile)
glazing(glass,clouds,dusk,climate,fieldMap)
const paneDark=glazing(material(0xffffff),clouds,dusk,climate,fieldMap)
const cityMat=finish(material(0xffffff),'towers',`
 if(abs(worldN.y)<.4){
 vec2 q=vec2(dot(worldP.xz,vec2(worldN.z,-worldN.x))/3.22,worldP.y/3.13);
 vec2 w=fract(q);
 float lit=fract(sin(dot(floor(q)+floor(worldP.xz*.015),vec2(16.51,35.91)))*264.17);
 float windowMask=step(.19,w.x)*step(w.x,.86)*step(.22,w.y)*step(w.y,.84);
 float detailLevel=1.-smoothstep(450.,1900.,length(worldP-cameraPosition));
 diffuseColor.rgb*=mix(vec3(.69,.716,.747),mix(vec3(.94),vec3(.15,.211,.27)+lit*.095,windowMask),detailLevel);
 diffuseColor.rgb*=1.-.17*step(.88,fract(q.x/4.))*detailLevel;
 diffuseColor.rgb*=1.-.23*step(.96,w.y)*detailLevel;
 totalEmissiveRadiance+=vec3(1.,.61,.29)*windowMask*step(.64,lit)*dusk*.82;
 }`,clouds)
const warmPool=new T.MeshBasicMaterial({map:shadowTex,transparent:true,depthWrite:false,blending:T.AdditiveBlending,color:0xffc782,opacity:0})
function pool(x,z,w=9,d=10,y=.24){add(shadowPlane,warmPool,0xffffff,x,y,z,w*1.36,d*1.5,1,0,-PI/2)}
const branch=bark.clone()
branch.onBeforeCompile=bark.onBeforeCompile;branch.customProgramCacheKey=bark.customProgramCacheKey
const timber=finish(material(0xffffff),'wood',`
 vec2 woodUV=vec2(worldP.z*2.45+worldP.y*2.7,worldP.x*.24);
 float rings=texture2D(detail,woodUV*.98).r;
 float strip=.7+.65*rings+.1*sin(woodUV.x*113.+3.5*rings);
 diffuseColor.rgb*=vec3(1.18,1.32,1.35)*strip;
`,fieldMap)
climate.coat(timber,'surface')
const core=material(0xffffff,{map:leafTex}),sprigs=[]
for(let k=0;k<3;k++){
 const map=texture(mobile?512:768,(q,n)=>{
  q.scale(n/512,n/512)
  function twig(x,y,a,r,w,step){
   let X=x+r*cos(a),Y=y+r*sin(a)
   q.strokeStyle='#4d4135';q.lineWidth=w;q.beginPath();q.moveTo(x,y);q.quadraticCurveTo((x+X)/2+sin(a)*r*.09,(y+Y)/2,X,Y);q.stroke()
   if(step>0)for(let i=-1;i<=1;i++)twig(X,Y,a+i*.72+rnd()*.56-.28,r*(.52+rnd()*.23),w*.61,step-1)
   else{
    let shade=112+112*rnd()
    for(let b=0;b<61;b++){
     let t=rnd()*TAU,s=39*Math.sqrt(rnd()),x=X+s*cos(t),y=Y+s*sin(t)
     let l=round(clamp(shade+85*rnd()+.19*(252-y)-18,36,255))
     q.fillStyle='rgb('+l+','+l+','+round(.8*l)+')'
     const len=2.2+4.2*rnd(),wid=.59+2.27*rnd(),dx=cos(t+.31)*len,dy=sin(t+.31)*len
     const u=-dy/len*wid,v=dx/len*wid
     q.beginPath();q.moveTo(x-dx,y-dy)
     q.quadraticCurveTo(x+u*1.74,y+v*1.74,x+dx,y+dy)
     q.quadraticCurveTo(x-u*1.65,y-v*1.65,x-dx,y-dy);q.fill()
    }
   }
  }
  for(let a=0;a<9;a++)twig(256,268,a*TAU/9,62+rnd()*12,6.4,3)
 })
 const b=material(0xffffff,{map,alphaTest:.42,side:T.DoubleSide})
 canopyLight(b,climate);sprigs.push(b)
}
const roofCache={}
function hip(x,z,w,d,h,a=0,c=roofred,H=min(d*.25,w*.24,5)){
 let k=[w,d,H].join('_'),g=roofCache[k]
 if(!g){
  let W=w/2,D=d/2,m=min(W,D)*.87,P=[[-W,0,D],[W,0,D],[W,0,-D],[-W,0,-D],[-W+m,H,D-m],[W-m,H,D-m],[W-m,H,-D+m],[-W+m,H,-D+m]],p=[],uv=[]
  for(let [i,j,u,v] of [[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]]){
   p.push(...P[i],...P[j],...P[u],...P[i],...P[u],...P[v]);uv.push(0,0,1,0,1,1,0,0,1,1,0,1)
  }
  g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.computeVertexNormals();roofCache[k]=g
 }
 add(g,terra,c,x,h,z,1,1,1,a)
 const A=local(x,z,a);A(0,h-.13,0,w,.29,d,cream);A(0,h+H,0,max(.18,w-min(w,d)*.87),.23,max(.18,d-min(w,d)*.87),c,terra)
}
const windows=[0x37617a,0x467184,0x597c85,0x38586e,0x728d9b,0x48687b]
function block(x,z,w,d,f=4,a=0,kind='hall',col=red){
 const A=local(x,z,a),dorm=kind==='dorm',flatTop=kind==='flat',level=dorm?3.08:4.05,h=f*level+.46
 // The stone apron grounds each facade and catches the end of the entry paths.
 A(0,-.056,0,w+3.62,.19,d+3.62,0xc0b8a8,paving)
 avoid(x,z,w,d,a);ao(x,z,w*1.62+8,d*1.62+8,a,.22);A(0,h/2,0,w,h,d,col,col===cream?limestone:masonry)
 A(0,.46,0,w+.54,.92,d+.54,0x998f80);A(0,h-.91,0,w+.45,1.76,d+.45,cream);A(0,h-1.89,0,w+.61,.16,d+.61,stone)
 if(!dorm)A(0,level*.56,0,w+.28,level*.91,d+.28,stone)
 for(let j=0;j<4;j++){
  const l=j%2?d:w,dep=j%2?w:d,b=a+j*PI/2,B=local(x+sin(b)*dep/2,z+cos(b)*dep/2,b),n=max(1,round(l/(dorm?3.45:4.35))),step=l/n
  for(let i=0;i<n;i++){
   let u=(i+.5)*step-l/2,bal=dorm&&j%2===0&&i%4<2
   if(!dorm&&i%3===0)B(u-step/2+.19,h*.5,.21,.48,h,.56,cream)
   if(bal)B(u-step/2+.09,h*.5,.43,.16,h,.93,trim)
   for(let k=0;k<f;k++){
    let y=level*(k+.5)+.32,door=k===0&&abs(u)<step*.65
    let wt=step*(bal?.9:dorm?.58:.7),ht=door?level*.92:level*(bal?.76:dorm?.49:.65)
    B(u,y,.265,wt,ht,.15,pick(windows),rnd()>.64?glass:paneDark)
    if(!dorm||bal)B(u,y,.357,.079,ht,.08,0x80786a)
    if(!dorm){
     B(u,y+ht*.29,.368,wt,.07,.08,0x869099)
     B(u,y+ht*.505,.251,wt+.21,.117,.52,0xded6be)
     for(let side of [-1,1])B(u+side*wt*.505,y,.272,.1,ht,.29,0xada797)
    }
    if(bal){
     for(let b of [-1,1])B(u+step*.31*b,y-.74,1.38,.063,.95,.074,0xdedbcf)
     B(u,y-.47,1.4,step,.046,.12,0xdbd6c4)
     if(i%2===1){
      B(u+step*.29,y-.89,1,.78,.58,.62,0xc4c4b8)
      B(u+step*.29,y-.84,1.32,.46,.41,.05,slate)
     }
    }
    if(bal){B(u,y-1.12,.77,step,.2,1.5,cream);B(u,y-.55,1.39,step,.55,.12,0x899ba1);B(u,y-.24,1.39,step,.08,.15,trim)}
    else B(u,y-ht*.5,.32,wt+.24,.14,.42,cream)
   }
  }
  if(!dorm)for(let k=1;k<f;k++)B(0,level*k+.15,.19,l+.44,.21,.68,cream)
 }
 if(flatTop){
  A(0,h,0,w+.45,.4,d+.45,stone);A(0,h+.26,0,w-1,.19,d-1,0x9b9990,paving)
  for(let i=0;i<3;i++)A(w*(i*.17-.18),h+.89,1,2.4,1.3,2,0xe4ded1)
 }else hip(x,z,w+1.9,d+1.9,h+.24,a,pick([roofred,0xaf4f3c,0xac4935,0xbb5942]))
 if(dorm)for(let k=-2;k<=2;k++){
  let u=k*w*.192
  for(let s of [-1,1]){
   A(u,h+1.04,s*(d*.5-1.1),4.55,2.28,2.9,cream)
   A(u,h+.9,s*(d*.5+.42),3.85,1.42,.16,slate)
   for(let m of [-1,1])A(u+1.17*m,h+2.19,s*(d*.5-1.22),3.15,.23,3.9,roofred,white,0,0,-m*.62)
   for(let j=0;j<5;j++)A(u,h+2.18+j*.129,s*(d*.5+.24),2.44-j*.43,.13,.28,cream)
   for(let m of [-1,1]){
    A(u+2.26*m,h*.47,s*(d*.5+.72),.47,h*.89,1.44,brick,masonry)
    A(u+1.17*m,h+2.17,s*(d*.5+.79),3.21,.24,.29,cream,white,0,0,-m*.62)
   }
  }}
 return h
}
function sign(str,x,y,z,w,h,a,color='#bb7020',back){
 let map=texture(1024,(q,n,H)=>{if(back){q.fillStyle=back;q.fillRect(0,0,n,H)}q.fillStyle=color;q.font='bold '+min(H*.81,n/(str.length+1))+'px "STKaiti","KaiTi","SimSun",serif';q.textAlign='center';q.textBaseline='middle';q.fillText(str,n/2,H*.52,n*.94)},max(80,round(1024*h/w)))
 let o=mesh(new T.PlaneGeometry(w,h),material(0xffffff,{map,transparent:true,alphaTest:.25}),x,y,z,false);o.rotation.y=a
}
function portico(x,z,a,w,h){
 const A=local(x,z,a)
 A(0,h/2,-1,w,h,2,slate,paneDark)
 for(let i=-4;i<=4;i++)A(i*w*.11,h*.5,.1,.18,h,.35,stone)
 for(let i=1;i<7;i++)A(0,i*h/7,.08,w,.2,.4,stone)
 for(let u of [-.455,-.34,.34,.455]){
  let X=x+u*w*cos(a)+sin(a)*4,Z=z-u*w*sin(a)+cos(a)*4
  pole(X,h/2,Z,w*.027,h,trim)
  for(let Y of [.8,h-1.2])A(w*u,Y,4,w*.079,1.6,w*.08,cream)
 }
 for(let i=0;i<10;i++)A(0,i*.13,6-i*.65,w+5-i*.33,.21,6,stone)
 A(0,h,2,w+2,1.4,7.5,trim)
 for(let s of [-1,1]){A(0,h+s*.72,2,w+2.5,.18,7.92,stone)}
 for(let i=-4;i<=4;i++)A(i*w*.106,2,.83,.049,1,.11,0xcaba95)
 for(let u of [-.455,-.34,.34,.455])for(let k=0;k<4;k++){
  let X=x+u*w*cos(a)+sin(a)*4,Z=z-u*w*sin(a)+cos(a)*4
  for(let Y of [1.44+.14*k,h-1.4-.13*k])pole(X,Y,Z,w*(.037-k*.002),.126,cream)
 }
 let geom=new T.BufferGeometry();geom.setAttribute('position',new T.Float32BufferAttribute([-(w+1)/2,0,0,(w+1)/2,0,0,0,w*.26,0],3));geom.computeVertexNormals()
 mesh(geom,material(cream,{side:T.DoubleSide}),x+5.4*sin(a),h+.62,z+5.4*cos(a)).rotation.y=a
 for(let s of [-1,1])A(s*w*.261,h+w*.13+.65,2,w*.61,.65,8,trim,white,0,0,-s*.47)
 if(x!==64)A(0,h+w*.107,5.52,w*.055,w*.14,.16,slate)
 for(let s of [-1,1])for(let i=0;i<8;i++){A(s*w*.255,h+.93+i*.39,5.68,(8-i)*w*.05,.12,.18,stone)}
 for(let i=-4;i<=4;i++){A(i*w*.106,3.22,.46,w*.098,5.1,.48,0x405965,glass);A(i*w*.106,3.26,.74,.12,5.12,.08,stone)}
 A(0,6.3,1.7,w*.61,.42,3.8,cream)
}


// The landscape uses a local frame parallel to the main lawn.
const base=mesh(new T.PlaneGeometry(22000,22000),finish(material(0x869865),"fields",`
 float patches=texture2D(detail,worldP.xz/615.).r;
 diffuseColor.rgb*=(.18+1.8*texture2D(detail,worldP.xz/32.).rrr+texture2D(detail,worldP.zx/183.).rrr+patches*.88);
 diffuseColor.rgb*=mix(vec3(.67,.89,.8),vec3(1.11,1.,.85),smoothstep(.12,.4,patches));`,fieldMap),0,-.08,0,false);base.rotation.x=-PI/2
const turfMat=sodMat.clone()
turfMat.color.setHex(0x96b775);turfMat.customProgramCacheKey=sodMat.customProgramCacheKey;turfMat.onBeforeCompile=sodMat.onBeforeCompile
flat(plan.edge,0,turfMat)
campusRoads({road,path,loop})
road([[292,-2300],[292,2300]],22,0x69747b)
outerRoads({road,plan,districts})
let lake=null
// Wave coordinates are fixed to the lake, so the ripples do not slide with the camera.
const reflShader={...Reflector.ReflectorShader,uniforms:{...Reflector.ReflectorShader.uniforms,phase:{value:0},breeze:{value:fieldMap},weathering:{value:0},sunDir:{value:new V()}}}
reflShader.vertexShader='varying vec3 pondPos;\n'+reflShader.vertexShader.replace('void main() {','void main() { pondPos=(modelMatrix*vec4(position,1.)).xyz;')
reflShader.fragmentShader=`
 varying vec3 pondPos;
 uniform float phase,weathering;
 uniform sampler2D breeze;
 uniform vec3 sunDir;
 `+reflShader.fragmentShader.replace('vec4 base = texture2DProj( tDiffuse, vUv );',`
 vec2 coord=vUv.xy/vUv.w;
 vec3 view=normalize(cameraPosition-pondPos);
 vec2 here=pondPos.xz;
 float t=phase*.67;
 float swell=texture2D(breeze,here*.029+vec2(.019*t,.006*t)).g*38.;
 vec2 macro=vec2(sin(here.y*4.14+here.x*.63-t+swell),cos(here.x*2.53+here.y*2.72+t+swell));
 vec2 fine=(texture2D(breeze,here*vec2(.067,.24)+vec2(.014,-.031)*t).rg-vec2(.12,.093))*12.;
 fine+=(texture2D(breeze,here.yx*vec2(.29,.092)+vec2(.046,.013)*t).gr-vec2(.093,.12))*8.;
 float roll=sin(8.5*here.y+macro.x+macro.y+2.*t);
 vec2 slopes=(.014*macro+.048*fine+vec2(.014,.02)*roll)*(1.+weathering*.62);
 float d=length(pondPos-cameraPosition);
 vec3 wave=normalize(vec3(slopes.x,1.,slopes.y));
 float f=pow(1.-clamp(dot(view,wave),.0,1.),3.);
 vec2 distortion=slopes*(.18-.108*smoothstep(10.,95.,d));
 vec3 reflection=texture2D(tDiffuse,clamp(coord+distortion,.002,.998)).rgb;
 vec3 depth=color*vec3(.49,.79,.82)*(.78+.039*macro.x+.12*fine.y);
 float spec=pow(max(0.,dot(wave,normalize(sunDir+view))),245.)*(1.-.92*weathering);
 vec3 water=mix(depth,reflection,.285+.476*f)+vec3(1.,.91,.67)*spec*1.71;
 `).replace('blendOverlay( base.rgb, color )','water')
for(let p of [plan.lake,plan.lotus]){
 path(p,2.5);const plane=flat(p,.19,pond)
 if(p===plan.lake && ren.extensions.has('EXT_color_buffer_float')){
  lake=new Reflector(plane.geometry,{textureWidth:mobile?384:768,textureHeight:mobile?384:768,shader:reflShader,multisample:0,color:0x47858a,clipBias:.0001})
  lake.material.uniforms.breeze.value=fieldMap
  lake.rotation.x=-PI/2;lake.position.y=.215;scene.add(lake);pond.userData.reflect=lake
  const calc=lake.onBeforeRender
  let last=new V(0,0,0),q=new T.Quaternion()
  lake.onBeforeRender=function(r,s,c){
   if(this.forceUpdate||now-(this.prev||-1)>(mobile?.072:.032)&&(!last.equals(c.position)||!q.equals(c.quaternion)||current===17)){this.prev=now;last.copy(c.position);q.copy(c.quaternion);calc.call(this,r,s,c)}
  }
 }
}
const lawnMat=sodMat
function sod(x,z,w,d,c,y){box(x,y-.09,z,w,.18,d,c,0,lawnMat)}
area(-10,288,417,57,0x8eb85d,0,.1)
for(let x=-216;x<193;x+=11)sod(x+5,288,11.04,56.6,((x+216)/11)%2?0xa3c970:0x9ec46a,.128)
area(-82,288,7.5,60,0xd3cdc2,0,.16)
// The two footpaths divide around an elongated oval on the lawn axis.
box(64,.071,288,18,.178,65,0xe1dfd8,0,paving)
sod(64,288,8,30,0x98c15c,.19)
for(let s of [-1,1]){
 disk(64,288+s*15,4,.188,0x89b35d)
 const p=loop(64,288+s*15,4,28,s>0?0:PI,s>0?PI:TAU)
 for(let i=1;i<p.length;i++)line(...p[i-1],...p[i],.21,.222,.123,0xbdbdb3)
 box(64+4*s,.222,288,.21,.123,30,0xbdbdb3)
}
box(64,.33,288,4.2,.38,4.2,0xb5aa9c)
box(64,.69,288,3.54,.44,3.54,0x893b2b)
pole(64,10.69,288,.115,19.7,0xdfded7)
add(lantern,white,0xc8ab5f,64,20.67,288,.21,.21,.21)
const flag=new T.PlaneGeometry(3.75,2.5,30,8),fp=flag.attributes.position
for(let i=0;i<fp.count;i++){
 let u=fp.getX(i)+1.875
 fp.setXYZ(i,u,fp.getY(i)-.09*u,.105*u*sin(2.5*u+.38*fp.getY(i)))
}
flag.computeVertexNormals()
const stars=texture(384,(ctx,n,h)=>{
 ctx.fillStyle='#cf1524';ctx.fillRect(0,0,n,h);ctx.fillStyle='#ffde00'
 for(let [x,y,r] of [[5,5,3],[10,2,1],[12,4,1],[12,7,1],[10,9,1]]){
 ctx.beginPath()
 for(let k=0;k<10;k++){
 let a=(r===3?-PI/2:atan2(5-y,5-x))+k*PI/5,R=r*(k%2?.382:1)
 ctx.lineTo((x+R*cos(a))*n/30,(y+R*sin(a))*h/20)
 }ctx.closePath();ctx.fill()
 }
},256)
mesh(flag,material(0xffffff,{side:T.DoubleSide,map:stars}),64,19.1,288).rotation.y=-.54
avoid(-10,288,412,64)
box(-264,.05,287,57,.18,69,0xeee4d6,0,paving);box(-301,.05,287,32,.18,56,0xede4db,0,paving)

// Gate 1. Individual grey granite panels and raised bronze lettering.
box(258,.018,288,22,.18,54,0x858888,0,asphalt)
sod(238,288,17,32,0x98b85f,.185)
for(let x of [247.2,263.4]){
 box(x,.138,288,.12,.024,48.6,trim)
 for(let i=-9;i<=9;i++)box(x+2.67,.136,288+i*2.7,5.34,.03,.105,trim)
 for(let i=-9;i<9;i++)box(x+(x>255?4.62:.72),.158,289.35+i*2.7,.185,.131,1.53,0xf0d694)
}
sod(273.5,288,9,50,0x91ae55,.187)
box(278.04,.129,288,.25,.27,50,0x999895)
box(238,1.57,288,.78,2.91,19.8,0x635f60)
for(let k=-5;k<=5;k++)box(238,1.61,288+k*1.8,1.05,2.84,1.78,[0xa19c95,0xa7a29c,0x9e9b96][(k+6)%3],0,paving)
for(let i=0;i<6;i++){
 let z=288+(2.5-i)*2.81
 sign('南京传媒学院'[i],238.547,1.52,z-.045,2.04,2.04,PI/2,'#513b36')
 sign('南京传媒学院'[i],238.602,1.58,z,2.04,2.04,PI/2,'#b27a4e')
 box(239.32,.266,z,.34,.22,.48,0x4c524e)
 pool(239.1,z,3.2,3.01)
}
box(215,1.97,274,7,3.94,7,cream)
hip(215,274,9.4,9.4,4.18,0,0xa53f2a,1.94)
box(215,4,274,9.27,.33,9.27,trim)
for(let s of [-1,1]){
 for(let k=-2;k<=2;k++){
  box(215+3.52*s,2.38,274+k*1.24,.2,2.24,1.13,0x637882,0,paneDark)
  box(215+k*1.24,2.38,274+3.52*s,1.13,2.24,.2,0x637882,0,paneDark)
 }
 for(let j of [-1,1])box(215+3.69*s,1.95,274+3.69*j,.51,3.9,.51,cream)
}
for(let i=0;i<19;i++){
 box(218,.85,279.4+i*.88,.13,1.55,.08,0x949b9c)
 for(let r of [-1,1])box(218,.89,279.8+i*.88,.075,1.48,.07,0xb9c2c4,0,white,.61*r)
}
box(218,1.62,287.57,.14,.12,16.77,trim)
avoid(244,288,82,56)
for(let k of [-1,1]){
 hedge(226,288+k*19,12,1.55,.95)
 hedge(239,288+k*19,11,1.55,.95)
 hedge(242,288+k*39,14,1.7,.88)
}
hedge(193,288,2,16,.82)
for(let i=0;i<7;i++)box(216,.76,280+2.56*i,.27,1.52,.28,slate)
for(let z of [-179.5,-409.7]){
 box(266,-.034,z,25,.17,20,0xc8bdad,0,paving)
 box(266,1.8,z-9.02,4.2,3.6,4.62,cream);hip(266,z-9.02,5.5,5.8,3.71)
 for(let i of [-1,1]){
  hedge(265,z+13*i,18.6,2.1,1)
  box(268.18,2.21,z-9.02+i,.26,1.79,1.83,slate)
  box(268.2,2.81,z+(z< -300?5.1:4.3)*i,.16,4.82,.16,trim)
  box(268.2,.78,z+(z< -300?5.1:4.3)*i,.43,1.56,.39,red)
 }
 avoid(266,z,31,28)
}
for(let z of [266.34,309.28])for(let x=-209;x<207;x+=22){
 if(abs(x-64)<11||abs(x+82)<6||abs(x-37)<7||[-197,-161,-119,-48,4,91,137,170].some(k=>abs(x-k)<3))continue
 pool(x,z,13,14);pole(x,2.7,z,.12,5.4,0x344748);pole(x,.57,z,.32,1.14,slate)
 for(let t=0;t<5;t++){
  let a=t*PI/2,X=x+(t?.69*cos(a):0),Z=z+(t?.69*sin(a):0)
  if(t){line(x,z,X,Z,.087,4.27,.11,0x293839);pole(X,4.49,Z,.07,.54,0x283238)}
  pole(X,t?4.74:5.48,Z,.18,.15,0x283238)
  add(lantern,lit,0xfff0c4,X,t?5.09:5.86,Z,.32,.35,.32)
 }
}

// Library, open court, glazed bridge, stepped classical entrance.
for(let z of [232,338]){
 block(-388,z,32,57,5,0,'hall',brick)
 block(-355,z+(z<280?-16:16),34,26,4)
}
block(-356,286,98,32,4,0,'flat',brick)
block(-394,286,16,54,4,0,'hall',brick)
// Library east elevation, from the lawn. u is horizontal and v faces the viewer.
{
 const F=local(-305,287,PI/2),sand=0xd4ccc1,clay=0xb85749
 // The main hall has a recessed glass center flanked by continuous vertical bays.
 F(0,10.65,-3.8,63,21.3,8,clay,masonry)
 F(0,2.46,.34,62,4.92,.74,sand)
 F(0,20.85,.43,64,1.1,1,cream)
 for(let s of [-1,1]){
  for(let j=0;j<3;j++){
   let u=s*(17.7+j*4.46)
   F(u,2.36,.79,3.29,3.59,.22,0x80909b,glass)
   for(let k=0;k<3;k++){
    let y=7.42+5.01*k
    F(u,y,.38,3.31,4.86,.33,0x86a7b9,paneDark)
    F(u,y-2.19,.57,3.39,.45,.27,slate)
    F(u,y,.64,.078,4.92,.08,sand)
   }
  }
  // Vertical stair piers and the two round columns of the portico.
  F(s*10.62,12,2.44,5.83,24,5.2,clay,masonry)
  F(s*10.62,3.24,5.16,6.22,6.48,.68,sand)
  F(s*10.5,13.9,5.08,2.32,14.81,.2,0x6a8193,paneDark)
  for(let k=0;k<8;k++)F(s*10.5,6.6+2*k,5.24,2.32,.11,.19,slate)
  for(let k=0;k<4;k++)F(s*10.5,1.16+k*1.36,5.51,6.1,.047,.04,0xa19b93)
  F(s*10.48,3.73,5.56,2.15,4.11,.28,0x829cab,glass)
  let z=287-s*5.01
  pole(-300.85,12.89,z,.84,16.61,cream)
  for(let i=0;i<5;i++){
   pole(-300.85,5.18+.15*i,z,1.14-i*.065,.16,sand)
   pole(-300.85,20.52+.17*i,z,.87+i*.09,.18,sand)
  }
  for(let j=0;j<14;j++)pole(-300.85+.81*cos(j*TAU/14),12.98,z+.81*sin(j*TAU/14),.055,14.96,trim)
  F(s*5.01,21.14,4.15,2.46,.31,2.47,cream)
 }
 F(0,12,1.31,15.52,23,1.52,0x99bcce,glass)
 for(let i=-5;i<=5;i++)F(i*1.43,13.16,2.14,.072,16.31,.12,0x637788)
 for(let k=0;k<10;k++)F(0,5.13+1.78*k,2.16,15.51,.075,.12,0x637788)
 F(0,22.29,3.69,15.5,2.12,3.29,0x777f90)
 for(let k=0;k<3;k++)sign('图书馆'[k],-302.73,18.84-3.53*k,287,2.55,2.55,PI/2,'#b0202a')
 F(0,6.61,2.53,7.42,3.53,1,0xb0c0bc)
 for(let i=-2;i<=2;i++){
  F(i*1.4,6.69,3.11,1.31,3.23,.18,0x5c849c,paneDark)
  F(i*1.4+.47,6.4,3.23,.067,.74,.065,cream)
 }
 F(0,24,1,28.6,1.12,11,cream)
 for(let i=-20;i<=20;i++)F(i*.67,23.39,6.14,.36,.41,.63,sand)
 const triangle=new T.Shape()
 triangle.moveTo(-14,0);triangle.lineTo(14,0);triangle.lineTo(0,8.25);triangle.closePath()
 const g=new T.ExtrudeGeometry(triangle,{depth:11,bevelEnabled:false})
 mesh(g,material(0xe7ddd1),-310,24.38,287).rotation.y=PI/2
 for(let s of [-1,1])for(let k=0;k<2;k++)F(7*s,28.47-k*.58,1.03,16.72,k?.18:.46,11.96-k*.58,k?sand:trim,white,0,0,-s*.531)
 F(0,28.22,6.045,2.21,5.32,.12,0x7592aa,paneDark)
 for(let j=0;j<4;j++)F(0,25.67+1.31*j,6.12,2.27,.1,.12,slate)
 F(0,2.48,4.83,17,4.96,4.34,sand)
 for(let i=0;i<27;i++){
  const v=7.22+i*.46,h=4.96-.18*i
  F(0,h*.5,v,16.56,h,.47,0xb4b1ab,paving)
  F(0,h,v+.2,16.54,.044,.073,0xd3cdc1)
  if(i%3===0)for(let s of [-1,1]){
   F(8.19*s,h*.5+.35,v+.46,1.49,h+.7,1.39,brick,masonry)
   F(8.19*s,h+.74,v+.46,1.64,.12,1.41,cream)
  }
 }
 for(let s of [-1,1]){
  const z=287+s*50
  // Set the outer bays forward, with a pale stone ground storey.
  F(s*51,10.54,-14,45,21.08,41,brick,masonry)
  F(s*51,2.46,6.6,45,4.92,1.14,sand)
  F(s*51,19.35,6.6,45,3.49,1.19,cream)
  hip(-319,z+s,43,47,21.2,0,0xb54a35,5.48)
  for(let j=-4;j<=4;j++){
   const u=s*51+j*4.87
   for(let k=0;k<5;k++){
    let y=[2.49,7.01,11.28,15.53,19.35][k],h=[3.4,3.97,3.97,3.97,2.46][k]
    F(u,y,7.21,3.44,h,.26,0x638292,k%2?glass:paneDark)
    F(u,y,7.39,.087,h,.092,0xb5babc)
    F(u,y+h*.27,7.38,3.44,.083,.084,0xb5babc)
    F(u,y-h*.5,7.36,3.68,.12,.42,cream)
   }
   if(j%3===0)F(u-2.41,11.28,6.9,1,12.7,1.47,clay,masonry)
  }
  for(let i of [4.92,17.74,21.06])F(s*51,i,6.92,45.51,.29,1.92,cream)
  for(let x of [-318,-334])for(let k=0;k<4;k++)box(x,3+k*4.62,z+s*23.54,10,3.13,.25,0x516b7c,0,paneDark)
  for(let i=0;i<6;i++)tree(-290,287+s*(28+i*7.74),5.5+i%3,0,true)
 }
}
for(let z of [250,319])for(let i=0;i<9;i++){box(-356,17,z-7+i*1.8,30,.22,.22,cream)}
for(let z of [252,318])box(-356,16.73,z,30,.24,15,0x86b6bf)
disk(-355,212,22,17.5,cream);mesh(new T.CylinderGeometry(19,21,17,48),material(0x638696),-355,8.6,212)
for(let i=0;i<28;i++)pole(-355+20*cos(i*TAU/28),8.7,212+20*sin(i*TAU/28),.32,17,cream)
avoid(-355,283,113,187);avoid(-267,285,74,67)
// Laboratory and the administration courtyard.
for(let x of [-43,15])block(x,178,19,92,5)
block(-14,141,43,22,5,0,'flat')
block(-14,207,43,14,4)
// Stepped glazed entrances connect the south doors to the pedestrian spine.
for(let x of [-43,-14,15]){
 const rear=x===-14?213:223
 box(x,2.85,(rear+228)/2,13.4,5.7,228-rear,0xa85541,0,masonry)
 box(x,5.67,(rear+229)/2,14.6,.52,229-rear,cream)
 box(x,4.13,228.5,13.8,.29,2.34,stone)
 for(let i=-3;i<=3;i++){
  box(x+i*1.55,2.14,228.1,1.49,3.8,.25,0x638698,0,paneDark)
  box(x+i*1.55,3.32,228.25,1.55,.073,.085,cream)
 }
 for(let side of [-1,1])box(x+side*5.94,2.14,229,.68,4.1,.68,cream)
 box(x,.064,228.8,13,.19,1.56,stone)
 avoid(x,(rear+230)/2,14.7,230-rear)
}
block(111,182,20,65,4);block(140,204,52,20,4);block(166,207,16,26,4)
portico(141,213,0,14,14)

// The curved white colonnade connects the two wings, with a second lower pediment.
for(let s of [-1,1]){
 const x=64+69*s
 block(x,384,17,99,4)
 block(x+s*23,344,35,18,4)
 block(x+s*23,410,38,16,4)
 for(let z of [358,384,408])block(x+s*39,z,14,20,3,0,'flat',cream)
 for(let i=0;i<=12;i++){
  let t=i*PI/24,X=64+s*61*sin(t),Z=334+34*cos(t)
  if(i<2)continue
  for(let j of [-1,1]){
   let u=X+j*1.58*s*sin(t),v=Z+j*1.58*cos(t)
   pole(u,4.54,v,.52,8.95,cream)
   for(let h of [.58,8.61])pole(u,h,v,.72,.52,trim)
  }
  let a=t-PI/24,U=64+s*61*sin(a),V=334+34*cos(a)
  for(let y of [8.96,9.48,9.81])line(X,Z,U,V,y===9.48?4.83:5.19,y,y===9.48?.61:.25,cream)
 }
}
block(64,388,98,28,5,0,'hall',brick)
portico(64,372,PI,26,20.98)
portico(64,365,PI,17,8.84)
add(rod,white,0x99988b,64,24.35,366.48,1.34,.22,1.34,0,PI/2)
add(lantern,white,0xf9f4df,64,24.35,366.29,1.13,1.13,.12)
box(64,24.74,366.1,.069,.85,.12,slate)
box(64.27,24.35,366.08,.61,.068,.12,slate)
for(let s of [-1,1])for(let k=0;k<8;k++){
 let x=64+s*(14.2+k*4.54)
 box(x,10.42,373.03,1.27,12.59,1.48,brick,0,masonry)
 box(x,16.88,373.03,1.51,.43,1.62,cream)
 box(x,4.24,373.03,1.51,.46,1.62,cream)
}
box(64,.036,347,127,.176,38,0xd6cfc5,0,paving)
for(let side of [-1,1]){
 sod(64+side*32,344,44,17,0x9bbc60,.163)
 for(let k=0;k<5;k++)box(64+side*32,.146,333+k*5.16,44,.014,.074,0xb4b4b3)
}
for(let i=0;i<18;i++)box(64,.157,330+i*2.03,17,.026,.047,0x9a9b99)
for(let i=-4;i<=4;i++)box(64+i*2,.155,347,.045,.021,35,0x9a9b99)
box(64,.043,339.8,17,.19,30,0xe8e5dc,0,paving)
block(64,430,27,27,3,0,'flat',cream)
for(let [x,z,w,d,a] of [[-140,388,66,19,.16],[-134,440,67,18,.16],[-169,417,16,57,.16],[-105,410,15,57,.16],[-208,386,22,74,.26],[-6,473,89,18,0],[-6,519,89,18,0],[-44,496,15,35,0],[32,496,15,35,0],[120,475,103,20,0],[120,523,103,18,0],[77,498,17,36,0],[164,498,17,36,0]])block(x,z,w,d,5,a,'hall',z>450?0xe6ccae:brick)
avoid(66,383,226,112)
// The circular performing arts complex and bell tower.
const cx=63,cz=-183
disk(cx,cz,89,.09,0xc7c6af);disk(cx,cz,80,.17,0x859e68);disk(cx,cz,47,.24,0xcabda4);avoid(cx,cz,169,170)
for(let i=0;i<48;i++){
 let a=i*TAU/48,A=local(cx,cz,a),h=(i%24<7||i%24>17)?14.6:16.5
 if(abs(i-24)<=2)continue
 if(i%12===0||i===1||i===47){for(let y of [5,10])A(0,y,61,10,.5,7,cream);continue}
 A(0,h/2,61,8.9,h,23,i%12<3?0xb96648:stone)
 A(0,h+.27,61,10.1,.61,24,cream);A(0,h+.67,61,9.75,.22,20,0x929897)
 for(let r of [49,73]){
  for(let k=0;k<3;k++){
   A(0,2.7+4.55*k,r,r===49?6.55:9.45,3.27,.46,0x425f69,glass)
   A(0,.9+4.55*k,r,r===49?7.1:10.1,.45,1.7,cream)
   for(let t of [-1,0,1])A(t*(r===49?1.5:2.3),2.7+4.55*k,r,.17,3.3,.83,stone)
  }
  let seg=r===49?6.47:9.63
  for(let y of [5.53,10.07,h+.65]){
   for(let j=-2;j<=2;j++)A(j*seg*.21,y+.45,r+(r===49?-.69:.69),.062,.92,.071,slate)
   for(let j=1;j<=2;j++)A(0,y+j*.42,r+(r===49?-.69:.69),seg,.062,.068,slate)
  }
  for(let j of [0,1,2]){A(1.76,1.31+j*4.55,r-.01,1.04,.72,1.42,cream)
    A(1.76,1.31+j*4.55,r+(r===49?-.74:.74),.63,.5,.09,0x778484)}
  A(0,h/2,r,r===49?.58:1.34,h,1.14,i%6?cream:red)
 }
}
// Fan-shaped bleachers, alternating enamel benches and radial aisles.
const seats=[0x9b5345,0xa28b4d,0x637e79,0x935044,0xb59759,0x70817b,0xa65c3c,0x557780]
for(let i=0;i<23;i++){
 let radius=19.6+1.24*i,y=.53+i*.53
 let p=loop(cx,cz,radius,64,PI*1.03,PI*1.97)
 for(let j=1;j<p.length;j++){
  let [x,z]=p[j-1],[X,Z]=p[j]
  line(x,z,X,Z,1.36,y-.41,.98,0xb4a594)
  if((j-1)%8===0||i===9)line(x,z,X,Z,1.38,y+.08,.14,0xd4c7b8)
  else{
   const c=seats[(Math.floor((j-1)/8)+(i>9?2:0))%8]
   line(x,z,X,Z,.56,y+.245,.27,c)
   if(i%2===0&&j%2===0){
    let offset=atan2(z-Z,X-x)
    box((x+X)/2,y+.2,(z+Z)/2,.098,.39,.66,0x514843,offset)
   }
   line(x,z,X,Z,.21,y+.382,.078,0xd3a168)
  }
 }
}
for(let i=0;i<=8;i++){
 let a=PI*(1.03+.94*i/8),b=local(cx,cz,PI/2-a)
 for(let j of [0,11]){
  for(let k=0;k<4;k++)b(.32,1.04+(j+k*2)*.53,19.6+(j+k*2)*1.24,.068,1.07,.068,slate)
  b(.32,1.56+(j+3)*.53,19.6+(j+3)*1.24,.074,.079,8.19,slate,white,0,-.404)
 }
}
disk(cx,cz,18.95,.87,0xd3c6b4)
for(let r of [16.4,18.23]){
 let p=loop(cx,cz,r)
 for(let j=1;j<p.length;j++)line(...p[j-1],...p[j],.28,.877,.038,0x8c8279)
}
for(let j=-3;j<=3;j++){
 let a=j*.37
 pole(cx+16.1*sin(a),5.13,cz+16.1*cos(a),.56,8.61,cream)
 pole(cx+16.1*sin(a),9.51,cz+16.1*cos(a),.68,.23,stone)
}
// Circular opening goes through the brick wall at the head of the terraces.
{
 let wall=new T.Shape()
 wall.moveTo(-17,0);wall.lineTo(17,0);wall.lineTo(17,23);wall.lineTo(-17,23);wall.closePath()
 let hole=new T.Path();hole.absarc(0,17.87,3.69,0,TAU,true);wall.holes.push(hole)
 const geom=new T.ExtrudeGeometry(wall,{depth:1.42,curveSegments:32,bevelEnabled:false})
 add(geom,masonry,0xb65a39,cx,0,cz-48.5,1,1,1)
 for(let s of [-1,1]){
  for(let j=0;j<5;j++){
   box(cx+s*(7.22+j*1.47),18.43,cz-47,.88,3.36,.23,0x523b34)
   box(cx+s*(7.22+j*1.47),21.25,cz-47,.88,.87,.24,0xffe3bb)
  }
  box(cx+22*s,9.45,cz-43.6,12,18.9,1.56,red,s*-.43,masonry)
  for(let j=-3;j<=3;j++){
   const B=local(cx+22*s,cz-43.6,-s*.43)
   B(1.42*j,16.2,.89,.83,.84,.25,0x593428)
  }
 }
 let rim=new T.TorusGeometry(3.69,.14,7,64)
 add(rim,white,0xcf916f,cx,17.87,cz-47.07,1,1,1)
 for(let i=0;i<5;i++)box(cx,12.6+i*.39,cz-47,34,.12,.46,0xb87250)
}

for(let i of [-1,1]){
 box(cx+3.5*i,26.6,cz+20,3.85,53.2,6,trim)
 box(cx+4.5*i,25,cz+20,2,50,9,cream)
 box(cx+2.39*i,54,cz+20,1.33,6,2.21,trim)
 for(let k=0;k<6;k++)box(cx+3.9*i,50.22+k*.51,cz+20,3.16-k*.45,.55,6-k*.49,trim)
 for(let k=0;k<12;k++){
  let y=2+4.2*k
  box(cx+3.74*i,y,cz+15.44,.11,4.2,.17,stone)
  box(cx+3.74*i,y,cz+24.56,.11,4.2,.17,stone)
 }
}

for(let i=0;i<13;i++){
 if(i>=10)continue
 let y=1.9+i*4.06
 box(cx,y,cz+20,4,.42,5.9,stone)
 for(let s of [-1,1]){
 for(let j=-1;j<=1;j++)box(cx+j*1.26,y+.65,cz+2.93*s+20,.059,1,.074,slate)
 for(let j=0;j<4;j++)box(cx,y+.47+j*.24,cz+2.93*s+20,3.12,.065,.07,slate)
 }
}
for(let i of [54,55.12])box(cx,i,cz+20,4.2,.16,.26,slate)
pole(cx,43.1,cz+20,.19,5,slate);pole(cx,40.21,cz+20,1.33,.34,0xba8c47)
mesh(new T.CylinderGeometry(.79,1.31,2.81,20),material(0x397064),cx,41.67,cz+20)
for(let j=0;j<3;j++)for(let k=-1;k<=1;k++){
 let y=44.37+j*2.17
 add(rod,white,0x486656,cx+1.03*k,y,cz+19.16,.39,.91,.39)
 pole(cx+1.03*k,y-.47,cz+19.16,.49,.16,0x527363)
}
for(let i=0;i<4;i++)box(cx,43.72+i*2.17,cz+19.3,4.22,.22,2.18,slate)
for(let a of [-1.57,1.57])for(let n=0;n<8;n++){let A=local(cx,cz,a);A(0,.28+n*.22,87-n*1.16,19,.52,1.4,cream)}
// Residences, restaurants and northern apartment blocks.
const pairs=[[204,54,60],[204,-15,59],[205,-82,61],[204,-148,60],[206,-246,55],[205,-315,57],[204,-372,58],[116,-354,61],[112,-306,65],[-118,46,53],[-118,-24,54],[-6,48,76],[2,-25,63],[-199,46,58],[-199,-24,59],[-105,-212,74],[-99,-282,68]]
function pair(x,z,w,a=0,n=6,cl=brick){
 avoid(x,z,w,40.1,a)
 for(let s of [-1,1])block(x+s*13.65*sin(a),z+s*13.65*cos(a),w,12.8,n,a,'dorm',cl)
 const A=local(x,z,a)
 A(0,4,0,6,8,17,stone)
 A(0,8.2,0,6.44,.4,16,cream)
 // Follow the apartment court to the two sidewalks at either end.
 for(let side of [-1,1]){
  A(side*3.08,3.41,0,.23,6.12,9.31,0x4c6770,paneDark)
  for(let j=-4;j<=4;j++)A(side*3.24,3.42,j*1.09,.094,6.15,.071,stone)
  A(side*4.14,3.18,0,2.43,.29,6,cream)
  A(side*(w*.25+1.6),-.033,0,w*.5-3.1,.162,5.92,0xc7bfae,paving)
  for(let k of [-1,1]){
   A(side*w*.3,.15,4.61*k,w*.259,.3,2.3,0xc6bca9,paving)
   A(side*w*.3,.45,4.61*k,w*.259-.41,.61,1.95,0x658049,leafy)
   A(side*w*.44,1.32,3.55*k,.124,2.61,.124,slate)
   A(side*w*.44,2.68,3.55*k,.36,.45,.36,trim,lit)
  }
 }
}
for(let p of pairs)pair(...p)
for(let [x,z,w,f] of [[65,-594,62,6],[136,-625,50,7],[202,-656,49,7],[98,-526,57,5],[128,-464,52,7]])pair(x,z,w,.436,f,z>-500?0xe3cdb3:red)
block(203,-605,49,16,4,.436)
block(206,-503,65,40,3,.435,'flat',0xbda489);block(221,-552,34,21,3,.435,'flat')
block(117,-37,41,32,3,0,'flat');block(117,12,40,38,3);block(117,53,40,36,3)
for(let z of [12,53]){
 box(117,16.7,z,6.38,2.59,14.28,0x719397,0,glass)
 for(let j=-3;j<=3;j++)box(117,18.03,z+j*2.29,6.67,.19,.14,cream)
 for(let i of [-1,1])box(117+i*3.12,17.35,z,.18,1.66,14.32,cream)
 box(96,2.3,z,2.56,4.6,13,slate)
 box(94.4,4.5,z,6,.41,14.9,cream)
 for(let u=-3;u<=3;u++)box(94.65,2.1,z+u*1.94,1.92,4.2,.13,stone)
 for(let i of [-1,1])pole(91.86,2.22,z+i*6.72,.31,4.44,cream)
 for(let j=0;j<5;j++)box(90+j,.13+j*.13,z,2.2,.24,14.5,stone)
 avoid(93,z,8,14)
}
// Sports surfaces.
const A=local(-4,-471,.438)
function stadium(){
 const a=.438,pt=(u,v)=>[-4+u*cos(a)+v*sin(a),-471-u*sin(a)+v*cos(a)]
 function shape(r){return [...loop(0,39,r,44,0,PI),...loop(0,-39,r,44,PI,TAU)].map(p=>pt(...p))}
 flat(shape(46),.16,material(0xbf533d));flat(shape(36),.185,material(0x559754))
 for(let r=36;r<=46;r+=1.25){let p=shape(r);p.push(p[0]);for(let i=1;i<p.length;i++)line(...p[i-1],...p[i],.16,.204,.03,trim)}
 for(let i=0;i<14;i++)A(0,.202,i*7.5-48.75,65,.018,7.5,i%2?0x569d5d:0x509151)
 for(let s of [-1,1]){
  A(s*32,.238,0,.22,.02,105,trim);A(0,.23,s*52.5,64,.02,.25,trim);A(0,.23,s*36,40,.02,.25,trim)
  for(let m of [-1,1]){A(m*20,.23,s*44,.23,.02,16.5,trim);A(m*3.66,1.45,s*52.5,.19,2.5,.19,trim)}
  A(0,2.71,s*52.5,7.5,.21,.21,trim)
 }
 A(0,.24,0,64,.02,.25,trim)
 let p=loop(-4,-471,9.15,36);for(let i=1;i<p.length;i++)line(...p[i-1],...p[i],.22,.23,.02,trim)
 for(let i=0;i<10;i++)A(-47-i,.65+i*.43,0,1.2,.93,47,i%2?0x7d989d:cream)
 A(-54,9,0,18,.51,49,trim);for(let i=-3;i<=3;i++)A(-60,4.5,7*i,.3,9,.3,slate)
 avoid(-4,-471,122,178,a)
}
stadium()
function court(x,z,type=false){
 const w=16,d=30;area(x,z,w,d,type?0x548885:0x537d77);avoid(x,z,w,d)
 const B=local(x,z)
 for(let s of [-1,1]){
 B(s*7.5,.17,0,.13,.04,28,trim);B(0,.17,s*14,15,.04,.13,trim)
 if(!type){B(0,.17,s*11.4,4.9,.04,5.1,0xbe7858);B(0,1.85,s*14,.18,3.66,.18,slate);B(0,3.6,s*13.2,1.8,1.1,.19,trim);B(0,3.24,s*12.8,.63,.09,.55,0xd35323)}
 }
 B(0,.17,0,15,.04,.12,trim)
 if(!type)for(let s of [-1,1]){
 let p=loop(x,z+s*12.4,6.65,24,s===1?PI:0,s===1?TAU:PI)
 for(let i=1;i<p.length;i++)line(...p[i-1],...p[i],.11,.193,.022,trim)
 let c=loop(x,z+s*8.9,1.91,18)
 for(let i=1;i<c.length;i++)line(...c[i-1],...c[i],.12,.2,.018,trim)
 for(let j of [-1,1])B(j*2.4,.19,s*11.4,.11,.024,5,trim)
}
if(type)B(0,1.1,0,15,1.9,.1,0x596667)
 else{let p=loop(x,z,1.82,16);for(let i=1;i<p.length;i++)line(...p[i-1],...p[i],.12,.18,.03,trim)}
}
for(let x of [-190,-172,-138,-120,-102,-84,-66])for(let z of [-152,-120,-88])court(x,z)
for(let x of [-5,14,33])court(x,-307,true)


// Planting and ground relief
// Brick thresholds at residential courts, matched to the nearest public walk.
for(let [x,z,w] of pairs){
 let targets=x>180?[161,249]:x>80?[70,161]:x<-170?[-249,-158]:x< -80?(z< -180?[-158,-49]:[-158,z<0?-36:-85]):[-36,56]
 for(let k of [-1,1]){
  let a=x+k*w/2,b=targets[k>0?1:0]
  if(x===-118&&z<0&&k>0)b=-49
  if(z===-282&&k<0)b=-167
  if(x===-6&&k<0)b=-67
  if(k*(b-a)>1){
   path([[a,z],[b,z]],3)
  }
 }
}
for(const m of [white,cityMat,grass,base.material])climate.coat(m,'surface')
for(const m of [leafy,core,...sprigs])climate.coat(m,'leaf')
buildStreets()
function plant(x,z,h,spacing=8){
 if(hypot(x-64,z-99)<15||hypot(x+81,z-99)<12||x>258||!inside(x,z,plan.edge)||!clear(x,z,Math.max(2.1,.32*h)))return
 if(planted.some(([u,v])=>(u-x)**2+(v-z)**2<spacing*spacing))return
 tree(x,z,h,0,true)
}

function tree(x,z,h=6+rnd()*5,y=0,rich=false,shade){
 if(x<270&&x>-500&&abs(z)<760)planted.push([x,z])
 let r=h*(.29+rnd()*.114),c=shade??pick(foliage),a=rnd()*PI
 add(rod,bark,0x785f48,x,y+h*.291,z,h*.018,h*.582,h*.018)
 add(globe,core,c,x,y+h*.68,z,r*.61,h*.201,r*.61,a)
 if(y===0&&rich)for(let k=0;k<4;k++)add(rod,white,0x635240,x+sin(a+k*PI/2)*.17,.197,z+cos(a+k*PI/2)*.17,.094,.58,.096,a+k*PI/2,-.68)
 if(!rich){
  for(let i=0;i<3;i++)add(leafPanel,sprigs[i],c,x,y+h*.663,z,r*2.87,h*1.05,1,a+i*1.047,.31*i)
  return
 }
 for(let i=0;i<6;i++){
  let b=a+TAU*i/6,v=.93+.34*rnd(),X=x+.55*r*sin(b),Z=z+.55*r*cos(b),Y=y+h*(.606+.128*rnd())
  add(rod,branch,0x725c47,x+.238*r*sin(b),y+h*.459,z+.238*r*cos(b),.084,h*.412,.084,b,.411)
  add(leafPanel,sprigs[i%3],c,X,Y,Z,v*r*1.95,v*r*1.92,1,b+.76,.27+rnd()*.9)
  add(leafPanel,sprigs[(i+1)%3],c,X,Y,Z,v*r*1.86,v*r*1.81,1,b-.71,-.32)
 }
 for(let j=0;j<4;j++)add(leafPanel,sprigs[j%3],c,x,y+h*.829,z,2.31*r,2.22*r,1,a+j*.83,.28*j)
 if(y===0)ao(x,z,r*3.7,r*3.7,0,.146)
}
// Preserve open views across courtyards. Trees follow long, uninterrupted frontages.
for(let [pts,w] of track){
 if(w<7||w>10)continue
 for(let i=1;i<pts.length;i++){
  let [x,z]=pts[i-1],[X,Z]=pts[i],l=hypot(X-x,Z-z)
  if(l<32)continue
  for(let s of [-1,1]){
   let step=15.5,offset=w/2+5.6
   for(let j=10;j<l-8;j+=step){
    let u=x+(j*(X-x)-s*offset*(Z-z))/l,v=z+(j*(Z-z)+s*offset*(X-x))/l
    if(u>255||v>233&&v<340&&u>-298||abs(u-64)<28&&v>310&&v<356)continue
    plant(u,v,6.5+rnd()*2.1,11)
   }
  }
 }
}
for(let z of [244,332])for(let x=-199;x<=192;x+=14)if(abs(x+82)>10&&abs(x-64)>25)plant(x,z,7.8+rnd())
for(let [x,z] of [[-362,463],[-296,508],[-258,479],[-335,415],[-447,313],[-463,265],[-347,111],[-301,46],[-275,-58],[-191,-347],[-132,-406],[-88,-528],[-15,-573],[208,367],[240,489],[29,136],[-203,170],[-197,254],[228,143]]){
 for(let i=0;i<32;i++){
  let a=rnd()*TAU,r=10+47*rnd()
  plant(x+r*cos(a),z+r*sin(a),6+rnd()*5,10)
 }
}
// Low flower beds leave the sightlines across both roundabouts open.
function flowers(x,z,w,d,h,c){
 box(x,.132,z,w,.26,d,0xb4aea0,0,paving)
 box(x,h*.49,z,w-.26,h,d-.26,0x5a7b4c,0,leafy)
 const n=round(w*d*1.48)
 for(let k=0;k<n;k++){
  const X=x+(rnd()-.5)*(w-.72),Z=z+(rnd()-.5)*(d-.72)
  add(crown,leafy,k%7<3?0x86aa4e:c,X,h+rnd()*.21,Z,.43,.32,.46,k)
 }
}
for(let [x,r] of [[-81,5.67],[64,8.68]]){
 disk(x,99,r,.266,0xc6bbad)
 disk(x,99,r-.36,.285,0x577e4a)
 for(let j=0;j<6;j++){
  for(let k=0;k<28;k++){
   const a=TAU*(j+k/31)/6,v=r-.82-.12*(k%6),X=x+v*cos(a),Z=99+v*sin(a)
   add(crown,leafy,j%2?0xf0b454:0xd96557,X,.51,Z,.42,.31,.46,a)
   add(crown,leafy,0x769536,X-.8*cos(a),.61,Z-.8*sin(a),.57,.49,.58,a)
  }
 }
 disk(x,99,r*.43,.56,0x889480)
 disk(x,99,r*.4,.61,0x709079)
 // Folded bronze ribbons in the centre of the islands.
 for(let j=0;j<3;j++)for(let i=0;i<35;i++){
  const t=i/34,a=j*TAU/3+2.3*t,v=r*(.24-.16*sin(t*PI))
  box(x+cos(a)*v,.89+r*.87*t,99+sin(a)*v,1.29-.62*t,.44,.185,i<30?0x937048:0xdca866,-a,white,0,.35)
 }
 for(let k=0;k<4;k++)pool(x+.4*r*cos(k*PI/2),99+.4*r*sin(k*PI/2),7,7,.63)
}
for(let [x,z,w,d] of [[64,21,4,106],[64,178,4,117],[-7,99,106,3.4],[146,99,110,3.42],[-171,99,118,3.4]]){
 let vertical=d>w,count=Math.floor(max(w,d)/18)
 for(let i=0;i<count;i++){
  let offset=(i-(count-1)/2)*18
  let X=x+(vertical?0:offset),Z=z+(vertical?offset:0)
  if(vertical?[15,53,76,122].some(t=>abs(t-Z)<8):[41,87,98,146,-127,-37].some(t=>abs(t-X)<8))continue
  flowers(X,Z,vertical?2.2:9,vertical?9:2.2,.39,i%3?0xdb835e:0xe0b450)
  if(i%2===0){
   pole(X,2.85,Z,.09,5.68,slate)
   add(lantern,lit,0xffedc2,X,5.78,Z,.31,.415,.31)
   pool(X,Z,12,12)
  }
 }
}
// Planting follows the garden paths and entry courts, not the roadway itself.
for(let [x,z] of [[128,228],[154,228],[-30,232],[1,232],[37,226],[110,126],[145,124],[214,145],[204,179],[-185,194],[-124,119],[-183,374],[-284,416],[-287,456],[-136,-359],[-123,-389],[213,353],[239,347],[254,229],[251,184],[-67,-232],[-162,-191],[92,-236],[38,68],[41,34],[83,65],[81,29]]){
 if(!clear(x,z,4.2)||planted.some(([u,v])=>hypot(u-x,v-z)<6))continue
 const shade=pick([0xe7a28f,0xf1c6b6,0xcc897c,0xabc665,0x76a567])
 tree(x,z,6.56+rnd(),0,true,shade)
}
for(let x of [119,162,-30,1]){
 let z=x>0?228:232
 if(clear(x,z,4.7))flowers(x,z,8.1,2,.62,0xdd8776)
}
for(let [x,z] of [[-127,109],[-37,88],[146,87],[-107,240],[-43,242],[15,244],[141,244]]){
 for(let i=-3;i<=3;i++){
  const wide=z>200
  box(x+i*.84,.112,wide?254:z+(z<100?4:-5),.396,.024,wide?8.4:5.4,0xe9e6d5)
 }
}
for(let x of [161,-158])for(let z of [-115,-48,19,79]){
 for(let i=-3;i<=3;i++)box(x,.112,z+i*.81,6.48,.024,.41,0xede9dd)
}
// Roundabout crossings span both half-roads and meet at clear refuge strips.
for(let [x,z,w,d] of [[41,99,5.74,10],[87,99,5.74,10],[64,76,12,5.74],[64,122,12,5.74]]){
 box(x,-.017,z,w,.172,d,0xcec7b7,0,paving)
}
for(let x of [41,87])for(let z of [92,106])for(let j=-3;j<=3;j++)box(x+j*.78,.104,z,.42,.022,5.35,0xeee9d9)
for(let x of [56,72])for(let z of [76,122])for(let j=-3;j<=3;j++)box(x,.104,z+j*.78,5.35,.022,.42,0xeee9d9)
for(let x of [56,72])for(let z of [-43,-31,32,58,138,166,191,220]){
 const sign=x<64?-1:1,X=x+sign*3.8
 box(X,.71,z,.18,1.42,.18,slate)
 pole(X,2.78,z,.061,5.51,slate)
 box(X-.37*sign,5.51,z,.92,.116,.179,slate)
 box(X-.69*sign,5.424,z,.5,.065,.24,trim,0,lit)
 pool(X,z,8,11)
}
// Lotus leaves float inside the shore polygon.
for(let i=0;i<142;i++){
 let x=142+rnd()*61,z=136+rnd()*43
 if(!inside(x,z,plan.lotus))continue
 add(rod,white,pick([0x9dba67,0x7caa53,0x51895d]),x,.235,z,.57,.064,.62,rnd()*3,.076)
 if(i%4===0)add(lantern,white,0xffab9a,x,.413,z,.19,.22,.19)
}

// Fangshan is a table hill. Keep an open horizon towards the city.
{
 const g=new T.PlaneGeometry(3150,2800,160,135),p=g.attributes.position,co=[]
 for(let i=0;i<p.count;i++){
  const x=p.getX(i),z=-p.getY(i),d=hypot(x/1090,z/1030)+.041*sin(x/128)*sin(z/112)+.031*cos((x-z)/103)
  let k=clamp((1.16-d)*1.39,0,1),disp=sin(x/43+z/68)+cos(z/59)+.51*sin(x/13)*cos(z/15)
  let h=-6+202*k*k*(3-2*k)+disp*k*4+14*sin(z/207)*k
  p.setZ(i,h);let l=.79+disp*.081+.11*rnd();co.push(.066*l,.164*l,.071*l)
  if(h>1&&rnd()>.43)add(crown,leafy,0x528143,x+districts.hill[0]+21*sin(i*37),h,z+districts.hill[1]+18*sin(i*17),29,10,28,x)
 }
 g.setAttribute('color',new T.Float32BufferAttribute(co,3));g.computeVertexNormals()
 let o=mesh(g,material(0xffffff,{vertexColors:true}),... [districts.hill[0],0,districts.hill[1]],false);o.rotation.x=-PI/2;climate.coat(o.material,'surface')
}

const towerColors=[0xe5d8c6,0xc2bcb3,0xaca9a0,0xd5cbbe,0xb0b5b4,0xc4b19d]
function tower(x,z,w,h,d,c,rich){
 box(x,h*.5-.57,z,w,h+1,d,c,0,cityMat)
 for(let j of [-1,1])box(x+j*w*.33,h*.493,z,w*.164,h*1.019,d+2.08,0xd1cabc,0,cityMat)
 box(x,h,z,w+1.2,.87,d+1.3,0xb1b5b4)
 box(x,h+1.59,z,w*.34,3.1,d*.57,0xbab9b3)
 if(rich){
  for(let side of [-1,1]){
   box(x+side*(w*.5-.3),h*.48,z+4,3.8,h*.97,d*.3,0x887b70,0,cityMat)
   box(x+side*w*.24,h*.5,z,4.4,h,d+3,0xb6ac9f,0,cityMat)
   for(let k=3;k<h-2;k+=6.26)box(x+side*w*.24,k,z,5.33,.19,d+3.67,0xe4dcce)
  }
  box(x,1.93,z,w+2.4,4.2,d+2.3,0x766d63,0,cityMat)
  ao(x,z,w*2.2,d*2.3,0,-.01)
 }
}
outerCity({tower,towerColors,box,flat,material:c=>{const m=material(c);climate.coat(m,'surface');return m},cityMat,pool})
outerTrees({tree})
avenue({add,box,pole,line,tree,sign,pool,ao,asphalt,paving,masonry,cityMat,paneDark,glass,lit,white,leafy,crown,lantern,trim,cream,slate})

neighbourhoods({box,add,local,tree,sign,pool,ao,pole,white,paving,glass,paneDark,masonry,lit,crown,leafy,cream,hip,lantern})
const ripples=[]
for(let i=0;i<165;i++){
 let x=-186+96*rnd(),z=132+106*rnd();if(!inside(x,z,plan.lake))continue
 ripples.push([x,z,rnd()*7])
}
for(let i=0;i<505;i++){
 let x=139+65*rnd(),z=131+49*rnd()
 if(inside(x,z,plan.lotus))ripples.push([x,z,rnd()*7])
}
const glint=new T.InstancedMesh(cube,new T.MeshBasicMaterial({color:0xe9f3f1,transparent:true,opacity:.29}),ripples.length);scene.add(glint)

for(let i=0;i<24;i++){
 let a=i*TAU/24
 let x=64+sin(a)*20,z=-183+cos(a)*20
 box(x,.91,z,.26,.05,1.45,stone,a)
}
// Tree-lined promenade beside the lawn
for(let z of [263.45,312]){
 box(-7,.153,z,405,.098,4.62,0xc4c2bc,0,paving)
 for(let i of [-1,1])box(-7,.17,z+i*2.37,405,.13,.16,0xaaa89d)
}
for(let x of [-197,-161,-119,-48,4,37,91,137,170]){
 box(x,.133,267.16,3.51,.079,2.96,cream,0,paving)
 for(let k=0;k<6;k++)box(x,.569,266.82+k*.099,2.78,.069,.09,0x864b2b,0,timber)
 for(let k=0;k<4;k++)box(x,.738+k*.11,267.41+k*.024,2.78,.093,.062,0x995533,0,timber)
 for(let s of [-1,1]){
  box(x+s*1.142,.386,267.06,.076,.435,.49,0x283437)
  box(x+s*1.142,.804,267.56,.068,.647,.057,0x283437)
 }
 pole(x+2.33,.59,267,.315,.93,slate);pole(x+2.33,1.08,267,.35,.11,0x283639)
}
for(let z of [260.63,315.31])for(let x=-205;x<192;x+=9){
 if(abs(x-64)<(z>300?19:10)||abs(x+82)<9||abs(x-188)<5||abs(x-178)<3)continue
 tree(x,z,9.42+2.3*rnd(),0,true)
 box(x,.202,z,2.28,.149,.72,0x6f6a50)
 box(x,.293,z,1.96,.051,.64,0x605443)
 if(z<300)for(let j=0;j<8;j++)add(crown,leafy,pick(foliage),x-1+j/3.7,.41,z,.31,.248,.32,rnd()*2,.13)
}

for(let i=0;i<850;i++){
 let x=-206+rnd()*397,z=265.97+rnd()*.27
 if(abs(x-64)<10||abs(x+82)<4)continue
 add(globe,leafy,pick(foliage),x,.182,z,.12,.083,.125,rnd()*3,.18)
}

for(let x of [-82,57.5,70.5,188])for(let j=-3;j<=3;j++){
 for(let z of [254,322])box(x+j*.84,.182,z,.44,.037,8.62,0xeae7d9)
}
for(let i=0;i<4;i++){
 let x=-286-i*3
 for(let z of [255,319])pool(x,z,9,14)
}
for(let x of [-288,-268,-248])for(let z of [259,317]){
 box(x,.44,z,9,.73,2.88,stone,0,paving)
 hedge(x,z,8.6,2.45,1.53)
 tree(x,z,10,.91,true)
}
for(let s of [-1,1]){
 let z=288+s*16.04
 for(let x=-306;x<-296;x+=2.6)pool(x,z,12,11)
}
// Lettering on the grass at the gate end.
for(let i=0;i<56;i++){
 const a=PI*(i+.5)/56
 add(crown,leafy,0x547532,188-5.25*sin(a),.56,288+13*cos(a),.79,.55,.81,a)
}
sign('CUCN',187.55,1.32,288,12.22,2.64,PI/2,'#733637')
for(let x of [-202,178])for(let z of [259.5,316.32]){
 pole(x,1.29,z,.064,2.55,slate)
 box(x,2.21,z,.11,.57,2.37,0x205a58)
 sign('图 书 馆   ↑',x+.072,2.21,z,2.12,.46,PI/2,'#ffffff')
}
// Plaza paving, entrance, waterfront planting and rooftop details.

for(let s of [-1,1]){
 for(let k=0;k<44;k++){
  let x=220+k*.54,z=288+s*18.35
  add(crown,leafy,k%11>6?0xcf8462:0x985056,x,1.03+.09*sin(k),z,.38,.31,.42,k)
 }
 for(let k=0;k<4;k++)box(216,1.11,288+s*(3+k*1.75),.123,.164,1.75,k%2?trim:0xe44539)

 pole(211,1.4,288+s*16,.085,2.8,slate)
 box(211,2.32,288+s*16,.17,1.23,2.4,0x225983)
 for(let i=0;i<3;i++)box(211.1,2.02+i*.31,288+s*16,.07,.07,1.6,trim)
 if(s===1)for(let z of [245,330]){
  for(let i=0;i<16;i++)if(abs(-206+26*i-64)>33&&abs(-206+26*i+82)>14&&[-227,-175,-107,-43,-14,15,141].every(x=>abs(-206+26*i-x)>10))hedge(-206+26*i,z,16,.63,.6)
 }
}
for(let i=-8;i<=8;i++)box(-263,.146,287+i*3.5,53,.01,.04,0xafa697)
for(let i=-7;i<=7;i++)box(-263+i*3.5,.146,287,.04,.01,60,0xafa697)
for(let z of [148,208]){
 box(-53,11.9,z,4.38,23.8,9.42,brick,0,masonry)
 for(let i=0;i<6;i++){
  box(-55.2,2.03+3.92*i,z,.78,3.47,4.3,0x5b7987,0,paneDark)
  for(let j=-1;j<=1;j++)box(-55.64,2.03+3.92*i,z+1.15*j,.14,3.48,.079,0xbcbcc0)
 }
 for(let i of [-1,1])box(-55.41,11.9,z+2.39*i,.42,23.8,.46,cream)
 hip(-52,z,10,12,24,0,roofred,2.2)
}
for(let i=-4;i<=4;i++){
 let z=178+i*5.9
 box(-50.5,21.7,z,3.2,2.31,4.1,cream)
 box(-52.17,21.75,z,.28,1.45,3.2,slate)
 box(-50.76,22.98,z,4.08,.32,4.63,roofred)
}
for(let [x,z] of [[-105,150],[-87.88,219],[-169,151],[-191,211]]){
 tree(x,z,10.6,0,true)
 for(let i=0;i<95;i++){
  let a=rnd()*TAU,r=3.65+2*rnd(),h=2+4.6*rnd()
  add(globe,leafy,pick([0x82a63e,0x679536,0x63853b]),x+r*cos(a),8.5-h*.5,z+r*sin(a),.27+rnd()*.28,h*.6,.39,a,.043)
 }
}
for(let i=0;i<900;i++){
 let u=rnd(),x=-133+24*u+rnd()*3,z=133+25*u-6*sin(PI*u)+rnd()*2.6
 if(inside(x,z,plan.lake))add(rod,white,pick([0x949254,0x6a822f,0x4a6637]),x,.82,z,.068,.9+rnd()*1.54,.077,6*rnd(),rnd()*.52)
}
// Low revetment and irregular patches of reeds following the surveyed shoreline.
for(let i=1;i<plan.lake.length;i++){
 const [x,z]=plan.lake[i-1],[u,v]=plan.lake[i]
 line(x,z,u,v,.43,.24,.26,0x999388)
 if(![2,5,6,10,11,13,15,16].includes(i))continue
 const n=round(13*hypot(u-x,v-z))
 for(let j=0;j<n;j++){
  const t=j/n
  if(sin(t*15+i*9)<.18)continue
  let X=x+t*(u-x)+(rnd()-.5)*1.78,Z=z+t*(v-z)+(rnd()-.5)*1.78
  let h=.39+rnd()*.81
  add(rod,white,pick([0x9f974e,0x758348,0x66753b]),X,.21+h*.5,Z,.029,h,.029,6*rnd(),rnd()*.54)
 }
}

for(let {g,m,arr,col} of batches.values()){
 const a=new T.InstancedMesh(g,m,col.length/3);a.instanceMatrix.array.set(arr);a.instanceColor=new T.InstancedBufferAttribute(new Float32Array(col),3)
 a.castShadow=m!==shadowMat&&m!==lit&&(!sprigs.includes(m)||!mobile&&m===sprigs[0])&&m!==warmPool;a.receiveShadow=m!==shadowMat&&m!==warmPool;scene.add(a)
}
batches.clear()
const skyMat=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{bottom:{value:new T.Color()},top:{value:new T.Color()},clouds:{value:clouds},dusk,rain:climate.rain,snow:climate.snow},vertexShader:'varying vec3 v;void main(){v=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 v; uniform vec3 top,bottom;uniform sampler2D clouds;uniform float dusk,rain,snow;
void main(){
 vec3 n=normalize(v);
 vec2 uv=vec2(atan(n.z,n.x)/6.283+.5,.5+asin(clamp(n.y,-1.,1.))*.318);
 vec3 cloud=textureLod(clouds,uv,0.).rgb;
 float k=smoothstep(-.07,.23,n.y);
 vec3 base=mix(bottom,top,smoothstep(-.035,.46,n.y));
 vec3 color=mix(base,cloud*vec3(.84,1.02,1.19),k*.91*(1.-dusk));
 float gold=dusk*(1.-dusk)*4.;
 float scattering=max(dot(n,normalize(vec3(.864,mix(1.17,.491,gold),mix(-.837,-.617,gold)))),0.);
 color+=vec3(1.,.85,.58)*(.45*pow(scattering,9.)+2.7*pow(scattering,210.)+7.*smoothstep(.9998,.99997,scattering))*(1.-dusk);
 color+=vec3(1.,.615,.413)*smoothstep(.61,1.,dot(n,normalize(vec3(.9,.16,-.44))))*dusk*(1.-dusk)*2.9;
 vec3 overcast=mix(bottom,top,smoothstep(.0,.63,n.y))*(.69+.34*cloud.r);
 color=mix(color,overcast,max(rain,snow)*.94);
 gl_FragColor=vec4(color,1.);
 #include <colorspace_fragment>
}`})

let dome=mesh(new T.SphereGeometry(8000,36,18),skyMat,0,0,0,false)
const grove=lawnEdges(scene,cam,climate,mobile)
const live=campusLife(scene,cam,shadowMat,cube,180506,clouds,dusk,climate)
const views=[
 ['全景',-38,8,-48,0,1.07,.84,0],
 ['大草坪',-78,4,288,281,1.56,.202,3],
 ['图书馆',-305,13,287,100,1.473,.052,34],
 ['一号门',238,3.05,288,39,1.575,.039,6],
 ['教学区',64,11,368,102,2.969,.041,32],
 ['A4 湖',-100,9,192,119,-1.99,.16,2],
 ['活动中心',63,10.68,-211,38,.043,.217,26],
 ['钟塔',63,23,-163,131,3.033,.249,61],
 ['体育场',-4,3,-471,267,1.02,.79,6],
 ['实验楼',-14,10,178,151,-.84,.48,30],
 ['行政楼',139,8,190,132,.82,.48,26],
 ['生活区',-90,10,-19,263,.42,.51,28],
 ['北区',137,11,-549,264,-.51,.54,32],
 ['球场',-121,4,-124,192,-.75,.62,5],
 ['餐厅',117,8,26,134,-1.26,.326,23],
 ['林荫道',27,1.79,263.64,21,1.57,.027,3],
 ['长椅',36,1.1,266.96,7.45,-2.88,.135,2],
 ['湖畔',-126,.8,222,15,.46,.164,2],
 ['弘景大道',292,6,194,119,.19,.217,14],
 ['街景',283,2.37,205,33,.099,.079,7],
 ['城市远景',-79,9,-56,1660,-.83,.405,7],
 ['校园路网',-31,0,-63,1250,1.57,1.48,4],
 ['花园环岛',61,3.6,91,94,.395,.435,6],
 ['街心公园',439,3,-292,214,-1.02,.695,8],
 ['路口信号',304,2.55,44,42,.64,.408,5],
 ['礼让斑马线',405,1.48,44.72,24,1.26,.155,3],
 ['校门过街',294,1.73,249.89,27,-.32,.199,3],
 ['花园北街',424,4,-407,76,-1.565,.152,8],
 ['公园南街',468,3,-194,57,1.72,.129,8],
 ['艺文街',437,2.1,47,46,-1.72,.075,5],
 ['南苑街',463,3,375,66,1.68,.125,5],
 ['红砖长阶',-299,15.4,277,55,2.35,.031,26]]
const icons={
 clear:'M6 17a4 4 0 1 1 .7-7.94 5.6 5.6 0 0 1 10.8 1.64A3.2 3.2 0 1 1 18 17Z',
 rain:'M5 15a4.2 4.2 0 1 1 1-8 6 6 0 0 1 11.4 1 3.7 3.7 0 0 1 1.6 7M10 13l-2 6m6-3-2 6m6-9-2 6',
 snow:'M12 2v20M3 7l18 10M3 17 21 7M9 4l3 3 3-3M9 20l3-3 3 3M4 11l3-2-1-4m0 14 1-4-3-2m16 0-3 2 1 4m0-14-1 4 3 2',
 play:'M7 4v16l13-8Z',stop:'M8 5v14M16 5v14',day:'M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5M18 18l1.5 1.5M5 19l1.5-1.5M18 6l1.5-1.5M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0',sunset:'M2 17h20M5 21h14M6 16a6 6 0 0 1 12 0M12 3v4M3 7l2 2M21 7l-2 2',moon:'M21 14A9 9 0 0 1 10 3 9 9 0 1 0 21 14Z',
 home:'M3 10l9-7 9 7v11H3ZM9 21v-8h6v8',plus:'M4 12h16M12 4v16',minus:'M4 12h16',
 pin:'M19 10c0 5-7 12-7 12S5 15 5 10a7 7 0 1 1 14 0M14.5 10a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0',
 full:'M4 9V4h5m6 0h5v5m0 6v5h-5m-6 0H4v-5',info:'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M12 11v5m0-9v.3'}
const icon=k=>'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+icons[k]+'"/></svg>'
function btn(parent,title,html,cb,cls=''){let b=document.createElement('button');b.innerHTML=html;b.className=cls;b.title=title;b.setAttribute('aria-label',title);b.onclick=cb;$(parent).append(b);return b}
const tool=(t,k,cb)=>btn('#tools',t,icon(k),cb,'square')
const options=new URLSearchParams(location.search)
const selected=views.findIndex(v=>v[0]===options.get('view')||options.get('view')===String(views.indexOf(v)))
let current=selected<0?15:selected,tour=false,light=0,tween=null,now=0,next=0,pins=true,direction=new V(),dragged=false
function shadow(){
 const n=ctrl.target,r=cam.position.distanceTo(n),s=min(1120,max(54,r*.84))
 sun.target.position.copy(n);sun.position.copy(n).add(direction)
 sun.shadow.normalBias=max(.041,s*2.2/sun.shadow.mapSize.x);sun.shadow.bias=-max(.000009,sun.shadow.normalBias*.00036)
 Object.assign(sun.shadow.camera,{left:-s,right:s,top:s,bottom:-s,near:.5,far:4200});sun.shadow.camera.updateProjectionMatrix()
 ren.shadowMap.needsUpdate=true
}
const times=[['白昼','day',0xffefd5,2.75,0xd7edff,1.24,0xd5e5e7,0x70b3e3,0xd3cabc,0x447b75],['落日','sunset',0xffaf67,2.87,0xf3cecf,1.13,0xfad5ba,0x8c9fc7,0xac9394,0xb99672],['夜景','moon',0x9fbbef,.69,0x95ace2,.59,0x253e67,0x060e28,0x403e67,0x22526a]]
const conditions=[['晴空','clear'],['雨天','rain'],['雪天','snow']]
let weather=max(0,conditions.findIndex(c=>c[1]===options.get('weather')))
conditions.forEach(([name,k],i)=>btn('#weather',name,icon(k)+'<span>'+name+'</span>',()=>{weather=i;setLight(light)}))
function setLight(i){
 if(lake)lake.forceUpdate=true;light=i;dusk.value=[0,.44,1][i];warmPool.opacity=[0,.112,.194][i];let [,,sc,si,hc,hi,fc,tc,gc,wat]=times[i]
 direction.set(864,[1170,491,1020][i],[-837,-617,258][i]).normalize().multiplyScalar(1900)
 if(lake){lake.material.uniforms.sunDir.value.copy(direction).normalize();lake.material.uniforms.weathering.value=weather===1?1:weather===2?.38:0}
 sun.color.set(sc);sun.intensity=si;sky.color.set(hc);sky.groundColor.set(gc);sky.intensity=hi
 scene.fog.color.set(fc);dome.material.uniforms.bottom.value.set(fc);dome.material.uniforms.top.value.set(tc)
 glass.emissiveIntensity=[0,.24,.92][i];lit.emissiveIntensity=[.02,1.5,3][i];pond.color.set(wat);glint.material.opacity=[.19,.13,.045][i]
 Array.from($('#time').children).forEach((b,j)=>{b.classList.toggle('on',i===j);b.setAttribute('aria-pressed',i===j)})
  canvas.dataset.weather=conditions[weather][1]
  Array.from($('#weather').children).forEach((b,j)=>{b.classList.toggle('on',weather===j);b.setAttribute('aria-pressed',weather===j)})
  if(weather){
   const rain=weather===1
   sun.intensity*=rain?.35:.52
   sky.intensity*=rain?.91:1.04
   sky.color.lerp(new T.Color(0xc9d7e9),.39)
   sun.shadow.intensity=rain?.42:.53
   scene.fog.color.set((rain?[0x96acb7,0xbc9e92,0x263853]:[0xdae5ea,0xe5c5ae,0x364766])[i])
   dome.material.uniforms.bottom.value.copy(scene.fog.color)
   dome.material.uniforms.top.value.set((rain?[0x475d70,0x61596a,0x0c1929]:[0x8cabc4,0xcb9989,0x1a2945])[i])
   if(i===0){glass.emissiveIntensity=.14;lit.emissiveIntensity=.7;warmPool.opacity=.081}
  }else sun.shadow.intensity=1
  pavingLight.copy(dome.material.uniforms.bottom.value).multiplyScalar([.81,.52,.29][i])
  shadow()
}
times.forEach(([name,k],i)=>btn('#time',name,icon(k)+'<span>'+name+'</span>',()=>setLight(i)))

function pose(i){
 let [,x,y,z,r,a,e]=views[i],asp=cam.aspect
 if(i===0||i===21){
  a=asp<.91?.19:asp<1.24?.62:1.18;e=asp<.91?1.03:.84
  if(i===21){a=asp<1.1?0:PI/2;e=1.54}
  let edge=i===21?[...plan.edge,[342,-410],[342,383],[342,-745],[342,558]]:plan.edge
  let points=edge.map(([u,v])=>new V(u,10,v)),right=new V(cos(a),0,-sin(a)),up=new V(-sin(a)*sin(e),cos(e),-cos(a)*sin(e)),back=new V(sin(a)*cos(e),sin(e),cos(a)*cos(e))
  const vals=v=>points.map(p=>v.dot(p)),mid=v=>(min(...vals(v))+max(...vals(v)))/2
  let U=mid(right),B=mid(up)
  x=U*cos(a)-B*sin(a)/sin(e);z=-U*sin(a)-B*cos(a)/sin(e);y=0
  r=0
  for(let p of points){p.sub(new V(x,0,z));r=max(r,p.dot(back)+max(abs(p.dot(right))/(.91*asp),abs(p.dot(up))/(innerHeight<540?.74:.81))/Math.tan(cam.fov*PI/360))}
  r*=i===21?1.083:.96
 }else{
  const portrait=[3,5,7,15,16,17,18,19].includes(i)
  r*=max(1,min(portrait?1.3:2.2,.84/asp))
  if(i>=24&&asp<.85){r=views[i][4]*1.24;e+=.062;if(i===24){a=.39;x=300.35;z=45;r=59}
   if(i===25)a=1.42
   if(i===26){a=-.16;x=297.7;r=36}
   if(i===27)r=64
   if(i===29){a=-1.632;r=46;e=.16}}
  if(i===31&&asp<.85){r=67;a=2.06;z=284.3;y=15.6;e=.052}
  if(i===4&&asp<1){r=109;a=2.963;e=.139}
  if(i===6)r=asp<.75?40:38
  if(i===3&&asp<.83){r=78;e=.073;z=286.75}
  if(i===2&&asp<.83){r=131;a=1.561;e=.031}
  if(asp<.7&&i===5)e=.22; if(i===20)r=min(2850,r);if(i===19&&asp<.77){a=.061;r=33;e=.115}if(i===15&&asp<.77){a=1.688;r=21;e=.048;z=266.14}
 }
 return {v:new V(x,y,z),r,a,e}
}
function put({v,r,a,e}){ctrl.target.copy(v);cam.position.copy(v).add(new V(sin(a)*cos(e),sin(e),cos(a)*cos(e)).multiplyScalar(r));cam.lookAt(v);cam.updateMatrixWorld()}
function get(){let d=cam.position.clone().sub(ctrl.target);return {v:ctrl.target.clone(),r:d.length(),a:atan2(d.x,d.z),e:Math.asin(clamp(d.y/d.length(),-1,1))}}
function move(i,instant=false){
 current=i;dragged=false;let b=pose(i),a=get()
 if(instant){tween=null;put(b);ctrl.update();shadow();canvas.dataset.view=views[i][0]}
 else{canvas.dataset.view="";b.a=a.a+atan2(sin(b.a-a.a),cos(b.a-a.a));tween={a,b,street:current>=24||a.v.x>310,start:now,dur:tour?3.1:1.65}}
 places.forEach((el,j)=>{el.classList.toggle('on',i===j);el.setAttribute('aria-pressed',i===j)})
 let el=places[i],l=$('#places');l.scrollTo({left:el.offsetLeft-l.offsetLeft-l.clientWidth/2+el.clientWidth/2,behavior:instant?'instant':'smooth'})
 next=now+7.5;$('#status').hidden=!tour;$('#status').textContent='巡游中　·　'+views[i][0]
}
function toggle(v){
 tour=v;let b=$('#tour');b.classList.toggle('on',v);b.innerHTML=icon(v?'stop':'play')+(v?'停止巡游':'自动巡游');$('#status').hidden=!v
 if(v)move(order[(order.indexOf(current)+1)%order.length])
}
function choose(i){toggle(false);move(i)}
const order=[0,15,16,17,21,22,18,24,25,26,19,29,30,27,28,23,20,3,1,2,31,5,6,7,4,9,10,11,8,12,13,14],places=[]
for(let i of order){let s=views[i][0];places[i]=btn('#places',s,s,()=>choose(i));places[i].dataset.id=i}
$('#places').addEventListener('wheel',ev=>{if(abs(ev.deltaY)>abs(ev.deltaX)){ev.preventDefault();$('#places').scrollLeft+=ev.deltaY}},{passive:false})
const badges=[2,6,8,4,5,3,12,11,10,9,1,13,14,7].map(i=>[i,btn('#pins',views[i][0],views[i][0],()=>choose(i),'pin')])
function label(){
 let rects=[],thin=innerWidth<700,zoom=ctrl.target.distanceTo(cam.position)
 for(let [i,b] of badges){
  const [name,x,,z,,,,h]=views[i],p=new V(x,h,z).project(cam)
  const X=(1+p.x)*innerWidth*.5,Y=(1-p.y)*innerHeight*.5-(innerHeight<530?26:35),w=22+name.length*13
  let hide=!pins||thin&&current!==0&&!dragged||p.z>1||p.z<0||X<w/2+5||X>innerWidth-w/2-9||Y<(innerHeight<520?66:104)||Y>innerHeight-99||i===current&&zoom<400||(current===20||current===21)&&!dragged||zoom>750&&(![2,4,5,6,8,12,11,3].includes(i)||thin&&[3,11].includes(i))||zoom<200||zoom>700&&thin&&i===5||X>innerWidth-94&&abs(Y-innerHeight*.5)<174||rects.some(([u,v,k])=>abs(X-u)<(w+k)*.5+12&&abs(Y-v)<46)
  b.hidden=hide;if(hide)continue
  rects.push([X,Y,w]);b.style.transform='translate('+round(X)+'px,'+round(Y)+'px) translate(-50%,-50%)';b.classList.toggle('on',i===current)
 }
}
function manual(){if(tour)toggle(false);tween=null;dragged=true}
ctrl.addEventListener('start',manual)
let timeout
ctrl.addEventListener('end',()=>{clearTimeout(timeout);timeout=setTimeout(shadow,240)})
function zoom(f){manual();let g=get();g.r=clamp(g.r*f,3.8,3200);put(g);shadow()}
tool('返回全景','home',()=>choose(0))
tool('放大','plus',()=>zoom(.68));tool('缩小','minus',()=>zoom(1.47))
let mark=tool('地标名称','pin',()=>{pins=!pins;mark.classList.toggle('on',pins);mark.setAttribute('aria-pressed',pins)});mark.classList.add('on')
if(document.fullscreenEnabled)tool('全屏','full',()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen())
tool('操作与资料','info',()=>$('dialog').showModal())
$('#outer').href=URL.createObjectURL(new Blob([JSON.stringify(districts)],{type:'application/json'}))
$('#data').href=URL.createObjectURL(new Blob([JSON.stringify(plan)],{type:'application/json'}))
$('#tour').onclick=()=>toggle(!tour);toggle(false)
function resize(){
 cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();ren.setPixelRatio(min(devicePixelRatio,mobile?1.75:2,Math.sqrt(2450000/innerWidth/innerHeight)));ren.setSize(innerWidth,innerHeight)
 if(!dragged)move(current,true);else shadow()
}
cam.position.set(200,800,1000);setLight(['day','sunset','night'].includes(options.get('time'))?['day','sunset','night'].indexOf(options.get('time')):0);resize();window.addEventListener('resize',resize)
const renderFrame=campusLens(ren,cam,scene,canvas,mobile,dusk,climate)
let prev=performance.now()
function draw(t){
 let dt=min(.24,(t-prev)*.001);prev=t;now+=dt
 if(tour&&now>=next)move(order[(order.indexOf(current)+1)%order.length])
 if(tween){
  let {a,b,start,dur}=tween,u=min(1,(now-start)/dur),s=u*u*(3-2*u),lift=sin(PI*s)*min(340,a.v.distanceTo(b.v)*.45+(tween.street?42:0))
  put({v:a.v.clone().lerp(b.v,s),a:a.a+(b.a-a.a)*s,r:a.r+(b.r-a.r)*s+lift,e:a.e+(b.e-a.e)*s+lift*.00064})
  if(u===1){tween=null;ctrl.update();shadow();canvas.dataset.view=views[current][0]}
 }else{
  if(tour&&current<15) {let g=get();g.a+=dt*.045;put(g)}
  ctrl.update()
  const q=ctrl.target,dx=clamp(q.x,-550,675)-q.x,dz=clamp(q.z,-755,585)-q.z
  if(dx||dz){q.x+=dx;q.z+=dz;cam.position.x+=dx;cam.position.z+=dz}
 }
 if(lake){lake.visible=cam.position.distanceTo(new V(-137,0,175))<395;lake.material.uniforms.phase.value=now;lake.material.uniforms.color.value.copy(pond.color)}
 scene.fog.density=[.000786,.003,.0024][weather]/(1+cam.position.y*(weather?.006:.00143));cam.near=max(.18,min(19,cam.position.y*.025));cam.updateProjectionMatrix()
 dome.position.copy(cam.position)
 grove();live(now,light,weather)
 climate.update(now,weather,lake)
 ripples.forEach(([x,z,p],i)=>{temp.position.set(x,.24,z+sin(now+p)*.37);temp.rotation.set(0,.14,0);temp.scale.set(.162+.15*sin(now*1.5+p),.004,.026);temp.updateMatrix();glint.setMatrixAt(i,temp.matrix)})
 glint.instanceMatrix.needsUpdate=true
 renderFrame();label();loading.hidden=settled
}
canvas.addEventListener('webglcontextlost',()=>{loading.textContent='图形环境暂停，请刷新页面';loading.hidden=false;ren.setAnimationLoop(null)})
ren.setAnimationLoop(draw)
}
