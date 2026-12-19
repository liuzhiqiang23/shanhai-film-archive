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
const ctrl=new OrbitControls(cam,canvas);ctrl.enableDamping=true;ctrl.dampingFactor=.12;ctrl.screenSpacePanning=false;ctrl.minDistance=3.8;ctrl.maxDistance=3200;ctrl.minPolarAngle=.025;ctrl.maxPolarAngle=1.569
const sun=new T.DirectionalLight(0xffebce,2.15),sky=new T.HemisphereLight(0xfffaff,0xd2cabb,1.6)
scene.add(sun,sun.target,sky);sun.castShadow=true;sun.shadow.mapSize.setScalar(min(ren.capabilities.maxTextureSize,mobile?2048:4096))
sun.shadow.normalBias=.16;sun.shadow.bias=-.00015;sun.shadow.radius=2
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
const cream=0xffefcf,stone=0xd6c6a7,red=0xbc6145,brick=0xac4f37,slate=0x475662,roofred=0xc64b2b,trim=0xfff7e3
const track=[],blocks=[]
function road(points,w=7,c=0x949a96,lined=false){
 track.push([points,w]);for(let i=1;i<points.length;i++){let [x,z]=points[i-1],[X,Z]=points[i],a=atan2(z-Z,X-x),l=hypot(X-x,Z-z)
 let A=local((x+X)/2,(z+Z)/2,a)
 A(0,-.03,0,l+2.25,.186,w+3.5,0xd4cdbc,paving);A(0,.074,0,l+1.95,.034,w,c,w<4?paving:asphalt)
 if(lined)for(let u=4;u<l-4;u+=8)A(u-l*.5,.094,0,3,.022,.17,0xfff7de)
 }}
const path=(p,w=3)=>road(p,w,0xe0d5bd)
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

const leafPanel=new T.PlaneGeometry()
function hedge(x,z,w,d,h=1){
 box(x,h/2,z,w,h,d,0x5c7a36)
 for(let i=0;i<max(w,d);i+=1.12)add(crown,leafy,pick([0x91ad48,0x87ad47,0x92ad55]),x+(w>d?i-w/2:0),h,z+(d>w?i-d/2:0),1,.69,1,i)
}
const loaders=new T.TextureLoader()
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
const asphalt=finish(material(0xffffff),'street',`
 vec3 d=texture2D(detail,worldP.xz/8.).rgb;
 float dust=texture2D(detail,worldP.zx/41.).r;
 diffuseColor.rgb*=clamp(.19+d*2.8+dust*.9,.18,1.07);`,roadMap)
const paving=finish(material(0xffffff),'pave',`diffuseColor.rgb*=.39+texture2D(detail,worldP.xz/5.).rrr*2.2;`,pathMap)
const sodMat=finish(material(0xffffff),'lawn',`
 float g=texture2D(detail,worldP.xz/12.).r;
 float p=texture2D(detail,worldP.zx/69.).r;
 diffuseColor.rgb*=(.16+2.07*g+p*1.55)*vec3(.89,.93,.87);`,fieldMap)
const masonry=finish(material(0xffffff),'clay',`
 vec3 n=normalize(worldN);
 vec2 st=vec2(dot(worldP.xz,vec2(n.z,-n.x)),worldP.y)/vec2(3.42,2.02);
 vec3 b=texture2D(detail,st).rgb;
 float shade=.69+.31*smoothstep(.0,2.5,worldP.y);
 diffuseColor.rgb*=shade*clamp(vec3(.18)+b.rrr*2.45,.2,1.46);`,brickMap)
function glazing(m){
 return finish(m,'pane',`
  vec3 I=normalize(worldP-cameraPosition),R=reflect(I,normalize(worldN));
  vec3 sky=texture2D(detail,vec2(atan(R.z,R.x)/6.283+.5,.5+asin(clamp(R.y,-1.,1.))*.318)).rgb;
  float edge=smoothstep(.01,.032,min(min(pane.x,1.-pane.x),min(pane.y,1.-pane.y)));
  float frames=smoothstep(.006,.026,min(abs(pane.x-.5),abs(pane.y-.76)));
  float blinds=step(pane.y,.91)*mix(.62,1.,smoothstep(.06,.27,pane.x));
  float fresnel=pow(1.-abs(dot(I,worldN)),3.);
  diffuseColor.rgb=mix(vec3(.117,.128,.13),diffuseColor.rgb*blinds*.49+mix(vec3(.044,.071,.076),sky,smoothstep(-.17,.13,R.y))*(.23+.56*fresnel),edge*frames);
  totalEmissiveRadiance*=edge*frames*blinds*mix(.54,1.,step(.57,pane.y));`,clouds)
}
glazing(glass)
const paneDark=glazing(material(0xffffff))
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
const warmPool=new T.MeshBasicMaterial({map:shadowTex,transparent:true,depthWrite:false,blending:T.AdditiveBlending,color:0xffbe64,opacity:0})
function pool(x,z,w=9,d=10,y=.24){add(shadowPlane,warmPool,0xffffff,x,y,z,w,d,1,0,-PI/2)}
const bark=finish(material(0xffffff),'bark',`
 vec2 t=vec2((worldP.x+worldP.z)*.73,worldP.y*.18);
 diffuseColor.rgb*=.25+3.93*texture2D(detail,t).rrr;
 diffuseColor.rgb*=.76+.22*smoothstep(.01,1.68,worldP.y);`,roadMap)
const core=material(0xffffff,{map:leafTex}),sprigs=[]
for(let k=0;k<3;k++){
 const map=texture(512,(q,n)=>{
  function twig(x,y,a,r,w,step){
   let X=x+r*cos(a),Y=y+r*sin(a)
   q.strokeStyle='#4d4135';q.lineWidth=w;q.beginPath();q.moveTo(x,y);q.quadraticCurveTo((x+X)/2+sin(a)*r*.09,(y+Y)/2,X,Y);q.stroke()
   if(step>0)for(let i=-1;i<=1;i++)twig(X,Y,a+i*.72+rnd()*.56-.28,r*(.52+rnd()*.23),w*.61,step-1)
   else{
    let shade=124+104*rnd()
    for(let b=0;b<61;b++){
     let t=rnd()*TAU,s=34*Math.sqrt(rnd()),x=X+s*cos(t),y=Y+s*sin(t)
     let l=round(clamp(shade+85*rnd()+.19*(252-y)-18,36,255))
     q.fillStyle='rgb('+l+','+l+','+round(.8*l)+')'
     q.beginPath();q.ellipse(x,y,2.8+5*rnd(),1+3.4*rnd(),t+.56,0,TAU);q.fill()
    }
   }
  }
  for(let a=0;a<9;a++)twig(256,268,a*TAU/9,62+rnd()*12,6.4,3)
 })
 const b=material(0xffffff,{map,alphaTest:.23,side:T.DoubleSide})
 sprigs.push(b)
}
const tileTex=texture(256,(q,n)=>{q.fillStyle='#ffffff';q.fillRect(0,0,n,n);for(let i=0;i<32;i++){q.fillStyle=i%2?'#efe2d9':'#ccafa2';q.fillRect(i*8,0,2,n);q.fillStyle='#a4857244';q.fillRect(0,i*8,n,1)}})
tileTex.wrapS=tileTex.wrapT=T.RepeatWrapping;tileTex.repeat.set(3,1)
const terra=material(0xffffff,{map:tileTex,side:T.DoubleSide})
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
 const A=local(x,z,a);A(0,h-.13,0,w,.29,d,cream);A(0,h+H,0,max(.18,w-min(w,d)*.87),.23,max(.18,d-min(w,d)*.87),c)
}
const windows=[0x37617a,0x467184,0x597c85,0x38586e,0x728d9b,0x48687b]
function block(x,z,w,d,f=4,a=0,kind='hall',col=red){
 const A=local(x,z,a),dorm=kind==='dorm',flatTop=kind==='flat',level=dorm?3.08:4.05,h=f*level+.46
 avoid(x,z,w,d,a);ao(x,z,w*1.62+8,d*1.62+8,a,.22);A(0,h/2,0,w,h,d,col,masonry)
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
  A(0,h,0,w+.45,.4,d+.45,stone);A(0,h+.26,0,w-1,.19,d-1,0x9b9990)
  for(let i=0;i<3;i++)A(w*(i*.17-.18),h+.89,1,2.4,1.3,2,0xe4ded1)
 }else hip(x,z,w+1.9,d+1.9,h+.24,a,pick([roofred,0xc85335,0xb24128,0xd05c39]))
 if(dorm)for(let k=-1;k<=1;k++){
  let u=k*w*.294
  for(let s of [-1,1]){
   A(u,h+.8,s*(d*.5-1.1),5,2.15,2.9,cream)
   A(u,h+.9,s*(d*.5+.42),3.85,1.42,.16,slate)
   for(let m of [-1,1])A(u+1.38*m,h+2.38,s*(d*.5-1.22),3.22,.28,3.9,roofred,white,0,0,-m*.43)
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
 A(0,h+w*.107,5.52,w*.055,w*.14,.16,slate)
 for(let s of [-1,1])for(let i=0;i<8;i++){A(s*w*.255,h+.93+i*.39,5.68,(8-i)*w*.05,.12,.18,stone)}
 for(let i=-4;i<=4;i++){A(i*w*.106,3.22,.46,w*.098,5.1,.48,0x405965,glass);A(i*w*.106,3.26,.74,.12,5.12,.08,stone)}
 A(0,6.3,1.7,w*.61,.42,3.8,cream)
}


// The landscape uses a local frame parallel to the main lawn.
const base=mesh(new T.PlaneGeometry(22000,22000),finish(material(0x85975c),"fields",'diffuseColor.rgb*=.24+2.4*texture2D(detail,worldP.xz/32.).rrr+texture2D(detail,worldP.zx/183.).rrr;',fieldMap),0,-1,0,false);base.rotation.x=-PI/2
let turf=flat(plan.edge,0,finish(material(0x98ad66),"ground",'diffuseColor.rgb*=.27+texture2D(detail,worldP.xz/13.).rrr*2.95;',fieldMap))
terrain.wrapS=terrain.wrapT=T.RepeatWrapping
let uv=turf.geometry.attributes.uv
for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)/45,uv.getY(i)/45)

for(let [w,p] of plan.roads)road(p,w,0x959794,w>9)
road([[292,-860],[292,760]],22,0x68777c,true)
road([[-168,-536],[282,-745]],16,0x747f7c,true)
let lake=null
const reflShader={...Reflector.ReflectorShader,uniforms:{...Reflector.ReflectorShader.uniforms,phase:{value:0}}}
reflShader.fragmentShader=Reflector.ReflectorShader.fragmentShader.replace('uniform vec3 color;', 'uniform vec3 color; uniform float phase;').replace('vec4 base = texture2DProj( tDiffuse, vUv );',`
 vec2 coord=vUv.xy/vUv.w;
 float ripple=sin(coord.y*730.+sin(coord.x*144.)*1.4+phase)*.0025+sin(coord.y*1400.+phase*.8)*.0013;
 vec4 base=texture2D(tDiffuse,coord+vec2(.52*ripple,ripple));
 `).replace('blendOverlay( base.rgb, color )','mix(color,base.rgb,0.46)')
for(let p of [plan.lake,plan.lotus]){
 path(p,2.5);const plane=flat(p,.19,pond)
 if(p===plan.lake && ren.extensions.has('EXT_color_buffer_float')){
  lake=new Reflector(plane.geometry,{textureWidth:mobile?384:768,textureHeight:mobile?384:768,shader:reflShader,multisample:0,color:0x47858a,clipBias:.0001})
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
for(let x of [-82,64])area(x,288,6,60,0xf0e2c6,0,.16)
avoid(-10,288,412,64)
box(-264,.05,287,57,.18,69,0xeee4d6,0,paving);box(-301,.05,287,32,.18,56,0xede4db,0,paving);path([[-294,288],[-221,288]],6)
road([[-237,323],[-255,374],[-341,389],[-421,378],[-425,190],[-399,173],[-312,173],[-249,199]],7)
road([[-246,356],[-105,394],[-80,425]],6)
road([[-93,445],[-94,545],[206,543],[239,445]],7)
road([[-247,93],[-275,98],[-285,188]],6)
for(let z of [-351,-279,-213,21])path([[161,z],[248,z]],3)
for(let z of [-247,-181,17])path([[-234,z],[-45,z]],3)
for(let p of [[[207,288],[240,288]],[[243,258],[218,270],[214,287],[220,305],[243,318]],[[243,258],[279,258]],[[243,318],[279,318]]])road(p,9)
box(262,.028,288,33,.18,53,0xbabcbc,0,asphalt);sod(239,288,25,32,0xb1c975,.185)
for(let i=0;i<19;i++)box(259,.165,264+i*2.7,5,.03,.1,trim)
box(238,1.53,288,.87,3.05,18,0xddd2b3,0,paving);box(238,.26,288,1.86,.52,19,0xb7a789)
sign('南 京 传 媒 学 院',238.46,1.72,288,16.6,2.35,PI/2,'#925320')
box(211,2.1,276,5,4.2,5,cream);box(213.6,2.48,276,.24,2,4,slate);hip(211,276,6.6,6.6,4.12)
avoid(244,288,82,56)
for(let k of [-1,1]){
 hedge(214,288+k*23,3,15,1.25);hedge(191,288+k*33,29,2,1.05)
 hedge(227,288+k*37,23,3,1.25)
 for(let i=0;i<12;i++){let x=207+rnd()*34,z=288+k*(41+rnd()*11);tree(x,z,7+rnd()*7,0,true)}
}
hedge(193,288,2,16,.82)
for(let i=0;i<7;i++)box(216,.76,280+2.56*i,.27,1.52,.28,slate)
for(let z of [-179.5,-409.7]){
 area(266,z,29,20,0xa6a29b)
 box(266,1.8,z-6.9,4.2,3.6,4.62,cream);hip(266,z-6.9,5.5,5.8,3.71)
 for(let i of [-1,1]){
  hedge(265,z+12*i,22,2.1,1.25)
  box(268.18,2.21,z-6.9+i,.26,1.79,1.83,slate)
  box(268.2,1.14,z+3.1*i,.14,.16,4.7,trim)
  box(268.2,.78,z+5.4*i,.43,1.56,.39,red)
 }
 avoid(266,z,31,25)
}
for(let z of [257,319])for(let x=-209;x<207;x+=22){
 pole(x,2.7,z,.12,5.4,0x344748);pole(x,.57,z,.32,1.14,slate)
 for(let t of [-1,0,1]){box(x+t*.51,4.67,z,.14,1.1,.13,slate);add(lantern,lit,0xfff6d4,x+t*.51,5.43-abs(t)*.54,z,.41,.46,.41)}
}
for(let z of [289,304,273]){pole(-286,7,z,.09,14,stone);box(-286,13,z-1.5,.14,1.8,3,0xbc3026)}
// Library, open court, glazed bridge, stepped classical entrance.
for(let z of [232,338]){
 block(-325,z,41,59,5,0,'hall',brick);block(-388,z,32,57,5,0,'hall',brick)
 block(-355,z+(z<280?-16:16),34,26,4)
}
block(-356,286,98,32,4,0,'flat',brick)
block(-394,286,16,54,4,0,'hall',brick)
portico(-305,287,PI/2,31,21)
for(let z of [250,319])for(let i=0;i<9;i++){box(-356,17,z-7+i*1.8,30,.22,.22,cream)}
for(let z of [252,318])box(-356,16.73,z,30,.24,15,0x86b6bf)
disk(-355,212,22,17.5,cream);mesh(new T.CylinderGeometry(19,21,17,48),material(0x638696),-355,8.6,212)
for(let i=0;i<28;i++)pole(-355+20*cos(i*TAU/28),8.7,212+20*sin(i*TAU/28),.32,17,cream)
avoid(-355,283,113,187);avoid(-267,285,74,67)
// Laboratory and the administration courtyard.
for(let x of [-43,15])block(x,178,19,92,5)
block(-14,141,43,22,5,0,'flat')
block(-14,207,43,14,4)
for(let x of [-43,-14,15]){box(x,3,226,14,6,5,cream);box(x,2.6,228.6,11,4.8,.25,slate)}
block(111,182,20,65,4);block(140,204,52,20,4);block(166,207,16,26,4)
portico(141,213,0,14,14)
path([[-72,236],[185,236]],4);path([[93,145],[93,236]],3)
// Teaching wings with colonnades, lecture hall and southern courtyards.
for(let s of [-1,1]){
 let x=64+69*s
 block(x,384,17,99,5)
 block(x+s*23,344,35,18,4)
 block(x+s*23,410,38,16,4)
 for(let z of [358,384,408])block(x+s*39,z,14,20,3,0,'flat',cream)
 for(let i=0;i<13;i++)pole(x+s*13,4.6,350+i*5,.45,9.2,cream)
 box(x+s*13,9.22,381,5,.42,67,cream)
 for(let i=0;i<8;i++){let th=i*.135+.28
 pole(64+s*44*cos(th),5,329+44*sin(th),.59,10,cream)
 box(64+s*44*cos(th),10,329+44*sin(th),6.8,.7,4,cream,s*(PI/2-th))}
 block(64+s*33,390,43,22,5,-s*.16)
}
block(64,392,33,41,6);portico(64,371,PI,25,22)
disk(64,333,26,.195,0xd7c8b2)
for(let i=0;i<7;i++){let p=loop(64,330,16+i*1.35,32,.17,PI-.17);for(let j=1;j<p.length;j++)line(...p[j-1],...p[j],1.5,.26+i*.18,.43,cream)}
block(64,430,27,27,3,0,'flat',cream)
path([[64,324],[64,370]],5)
for(let [x,z,w,d,a] of [[-140,388,66,19,.16],[-134,440,67,18,.16],[-169,417,16,57,.16],[-105,410,15,57,.16],[-208,386,22,74,.26],[-6,473,89,18,0],[-6,519,89,18,0],[-44,496,15,35,0],[32,496,15,35,0],[120,475,103,20,0],[120,523,103,18,0],[77,498,17,36,0],[164,498,17,36,0]])block(x,z,w,d,5,a,'hall',z>450?0xe6ccae:brick)
avoid(66,383,226,112)
// The circular performing arts complex and bell tower.
const cx=63,cz=-183
disk(cx,cz,89,.09,0xc7c6af);disk(cx,cz,80,.17,0x9ca96a);disk(cx,cz,47,.24,0xcabda4);avoid(cx,cz,169,170)
for(let i=0;i<48;i++){
 let a=i*TAU/48,A=local(cx,cz,a),h=(i%24<7||i%24>17)?14.6:16.5
 if(i%12===0||i===1||i===47||i===23||i===25){for(let y of [5,10])A(0,y,61,10,.5,7,cream);continue}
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
for(let i=0;i<15;i++){
 let p=loop(cx,cz,20+1.52*i,40,PI*1.06,PI*1.94)
 for(let j=1;j<p.length;j++)line(...p[j-1],...p[j],1.68,.73+i*.47,.68,i%3?0xd39578:cream)
}
disk(cx,cz,18,.87,0xf2d6b2);box(cx,1,cz+11,29,2,13,stone)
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
for(let i=0;i<15;i++){
 let a=PI*(1.11+i*.78/14)
 for(let j=0;j<14;j++)box(cx+cos(a)*(21+j*1.52),1.32+j*.47,cz+sin(a)*(21+j*1.52),1.45,.24,1.17,stone,-a)
}
for(let i=0;i<13;i++){
 if(i===10)continue
 let y=1.9+i*4.06
 box(cx,y,cz+20,4,.42,5.9,stone)
 for(let s of [-1,1]){
 for(let j=-1;j<=1;j++)box(cx+j*1.26,y+.65,cz+2.93*s+20,.059,1,.074,slate)
 for(let j=0;j<4;j++)box(cx,y+.47+j*.24,cz+2.93*s+20,3.12,.065,.07,slate)
 }
}
for(let i of [54,55.12])box(cx,i,cz+20,4.2,.16,.26,slate)
pole(cx,43.1,cz+20,.19,5,slate);pole(cx,40.21,cz+20,1.33,.34,0xba8c47)
mesh(new T.CylinderGeometry(.79,1.31,2.81,20),material(0x80582c),cx,41.67,cz+20)
for(let i=-2;i<=2;i++)pole(cx+i*7,5,cz+30,.76,10,cream)
for(let a of [-1.57,1.57])for(let n=0;n<8;n++){let A=local(cx,cz,a);A(0,.28+n*.22,87-n*1.16,19,.52,1.4,cream)}
// Residences, restaurants and northern apartment blocks.
const pairs=[[204,54,60],[204,-15,59],[205,-82,61],[204,-148,60],[206,-246,55],[205,-315,57],[204,-372,58],[115,-358,66],[112,-301,65],[-118,46,53],[-118,-24,54],[-10,48,80],[2,-25,63],[-199,46,58],[-199,-24,59],[-104,-212,80],[-99,-282,68]]
function pair(x,z,w,a=0,n=6,cl=brick){
 for(let s of [-1,1])block(x+s*13.65*sin(a),z+s*13.65*cos(a),w,12.8,n,a,'dorm',cl)
 box(x,4,z,6,8,17,stone,a)
}
for(let p of pairs)pair(...p)
for(let [x,z,w,f] of [[65,-594,65,6],[136,-625,50,7],[205,-651,51,7],[100,-527,62,5],[128,-464,52,7]])pair(x,z,w,.436,f,z>-500?0xe3cdb3:red)
block(208,-605,53,17,4,.436)
block(206,-503,65,40,3,.435,'flat',0xbda489);block(223,-554,35,23,3,.435,'flat')
block(117,-37,41,34,3,0,'flat');block(117,12,40,38,3);block(117,53,40,36,3)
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
for(let [pts,w] of track)for(let i=1;i<pts.length;i++){let [x,z]=pts[i-1],[X,Z]=pts[i];lanes.push([x,z,X-x,Z-z,(X-x)**2+(Z-z)**2||1,w/2+.85])}

function tree(x,z,h=6+rnd()*5,y=0,rich=false){
 let r=h*(.29+rnd()*.114),c=pick(foliage),a=rnd()*PI
 add(rod,bark,0x785f48,x,y+h*.291,z,h*.018,h*.582,h*.018)
 add(globe,core,c,x,y+h*.68,z,r*.74,h*.238,r*.74,a)
 if(y===0&&rich)for(let k=0;k<4;k++)add(rod,white,0x635240,x+sin(a+k*PI/2)*.17,.197,z+cos(a+k*PI/2)*.17,.094,.58,.096,a+k*PI/2,-.68)
 if(!rich){
  for(let i=0;i<3;i++)add(leafPanel,sprigs[i],c,x,y+h*.663,z,r*2.87,h*1.05,1,a+i*1.047,.31*i)
  return
 }
 for(let i=0;i<6;i++){
  let b=a+TAU*i/6,v=.93+.34*rnd(),X=x+.55*r*sin(b),Z=z+.55*r*cos(b),Y=y+h*(.606+.128*rnd())
  add(rod,white,0x62513e,x+.238*r*sin(b),y+h*.459,z+.238*r*cos(b),.084,h*.412,.084,b,.411)
  add(leafPanel,sprigs[i%3],c,X,Y,Z,v*r*1.95,v*r*1.92,1,b+.76,.27+rnd()*.9)
  add(leafPanel,sprigs[(i+1)%3],c,X,Y,Z,v*r*1.86,v*r*1.81,1,b-.71,-.32)
 }
 for(let j=0;j<4;j++)add(leafPanel,sprigs[j%3],c,x,y+h*.829,z,2.31*r,2.22*r,1,a+j*.83,.28*j)
 if(y===0)ao(x,z,r*3.7,r*3.7,0,.146)
}
for(let [pts,w] of track)for(let i=1;i<pts.length;i++){
 let [x,z]=pts[i-1],[X,Z]=pts[i],l=hypot(X-x,Z-z),a=atan2(Z-z,X-x)
 for(let j=5;j<l;j+=10.4)for(let s of [-1,1]){
  let u=x+j*cos(a)-s*sin(a)*(w/2+4.7),v=z+j*sin(a)+s*cos(a)*(w/2+4.7)
  if(inside(u,v,plan.edge)&&clear(u,v,1.9))tree(u,v,7+rnd()*3,0,true)
 }
}
for(let z of [245,332])for(let x=-201;x<=204;x+=9)if(abs(x+82)>8&&abs(x-64)>16)tree(x,z,7.6+rnd()*1.1,0,true)
for(let i=0;i<3550;i++){
 let x=-446+rnd()*722,z=-701+rnd()*1249
 if(inside(x,z,plan.edge)&&clear(x,z,4.5)&&!(x>255&&z>193&&z<220))tree(x,z,4+rnd()*7,0,true)
}
for(let i=0;i<5000;i++){
 let x=-900+rnd()*875,z=-800+rnd()*1570
 if(inside(x,z,plan.edge)||x>-485&&z>100||x>-234&&z<50)continue
 tree(x,z,8+rnd()*14,-1)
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
 let o=mesh(g,material(0xffffff,{vertexColors:true}),... [districts.hill[0],0,districts.hill[1]],false);o.rotation.x=-PI/2
}
for(let [w,p] of districts.streets)road(p,w,0x949496,w>9)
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
  ao(x,z,w*2.2,d*2.3,0,-.93)
 }
}
for(let p of districts.districts){
 let X=p.map(l=>l[0]),Z=p.map(l=>l[1]),low=min(...X),high=max(...X),south=max(...Z),north=min(...Z)
 let c=pick(towerColors),h0=pick([22,31,41,49,57,65]),w=pick([31,40,47])
 flat(p,-.83,material(0x80936b))
 for(let z=north+29;z<south-17;z+=75)for(let x=low+33;x<high-22;x+=w+35){
  if(![[-1,-1],[1,1],[-1,1],[1,-1]].every(([a,b])=>inside(x+a*w*.51,z+b*10,p)))continue
  tower(x,z,w,h0+round(rnd()*6)*3.13,18,c,hypot(x,z)<870)
  line(x-w*.73,z+21,x+w*.73,z+21,6,-.73,.09,0x9e9f96)
 }
}
for(let p of districts.campuses){
 let X=p.map(l=>l[0]),Z=p.map(l=>l[1])
 let w=max(...X)-min(...X),d=max(...Z)-min(...Z)
 if(w>12&&d>9&&w<125&&d<133)tower((max(...X)+min(...X))*.5,(max(...Z)+min(...Z))*.5,w,14+floor3(),d,0xc8b6a1,false)
}
function floor3(){return Math.floor(rnd()*6)*3.1}
for(let i=0;i<110;i++){
 let x=1170+rnd()*1520,z=-1770+rnd()*3810
 if(z<1050&&x<1870)continue
 let c=pick(towerColors),h=38+floor3()*4
 for(let j=0;j<3;j++)tower(x+j*65,z,42,h,19,c,false)
}
for(let x=-1220;x<1130;x+=135)for(let z of [1600,2030,2350,-2850])tower(x,z+rnd()*47,53,38+5*floor3(),23,pick(towerColors),false)
for(let i=0;i<4900;i++){
 let x=-1820+3900*rnd(),z=-2270+rnd()*4670
 if(x<350&&abs(z)<780||x< -840&&z<420)continue
 tree(x,z,8+13*rnd(),-1)
}
// Hongjing Avenue, crossing, planted median, lamps and stop.
road([[292,-1460],[292,-707]],22,0x69717b,true)
road([[292,681],[292,1456]],22,0x69717b,true)
for(let i=-132;i<132;i++){
 let z=i*5
 for(let s of [-1,1]){
  box(292+5.86*s,.105,z,.145,.03,2.9,0xe9e9dd)
  box(292+10.35*s,.104,z,.151,.029,5.02,trim)
  box(292+12.23*s,.116,z,3.59,.081,5.01,0xd4d3c6,0,paving)
 }
 if([288,-179,-410,322,255].some(a=>abs(z-a)<11))continue
 box(292,.219,z,2.39,.33,5.01,stone)
 box(292,.626,z,2.09,.69,5.02,0x597437,0,leafy);for(let a=-2;a<=2;a++)add(crown,leafy,0x739240,292,.92,z+a,1.16,.39,.85,z+a)
 if(i%3===0)tree(292,z,5.2+rnd(),.72,true)
}
for(let z of [251,326,-169,-418])for(let s=-10;s<=10;s++)box(292+s,.148,z,.52,.049,4.27,trim)
for(let i=-17;i<=17;i++)for(let s of [-1,1]){
 let x=292+11.08*s,z=i*37;if(s<0&&abs(z-372)<12)continue
 pole(x,5.7,z,.117,11.42,0x515c60)
 box(x-1.49*s,11.4,z,3.13,.122,.17,slate)
 box(x-3.16*s,11.32,z,1.39,.21,.55,trim,0,lit)
 pool(x-s*4,z,13,18)
 if(s>0||abs(z-288)>47&&abs(z-207)>24&&abs(z-372)>13)tree(x+s*4.7,z,9+rnd()*4,0,true)
}
for(let z of [207,372]){
 box(281.02,.095,z,3.29,.036,16.45,0x969590,0,asphalt)
 for(let side of [-1,1]){
  box(281.02,.126,z+side*8.23,3.31,.035,.119,0xf9cb66)
  box(281.02+side*1.61,.124,z,.123,.036,16.41,0xf9cb66)
 }
 box(278,.15,z,5.42,.21,19,stone,0,paving)
 box(278,3.61,z,4.6,.21,16,slate)
 box(278,3.42,z,4.59,.14,15.7,cream,0,lit)
 for(let i=-2;i<=2;i++){
  pole(276.5,1.88,z+i*3.46,.097,3.47,slate)
  if(i<2)box(276.45,1.87,z+i*3.46+1.73,.12,2.63,3.24,0x617e87,0,paneDark)
 }
 box(277,.71,z,.65,.16,8.42,0x885539)
 for(let k of [-3.8,0,3.8])box(277,.51,z+k,.43,.52,.14,slate)
 pool(278,z,8,19,.29)
}
// Street frontage and green belts beyond the campus.
const shop=[0x4a685a,0x356773,0x963827,0xf1cd8a,0x1c435e,0xae6440]
for(let z=-648;z<=650;z+=6){
 if([288,-178,-410,326,66,-222,381,-340,0].some(k=>abs(k-z)<14))continue
 box(328,.11,z,42,.141,6.02,0xc4beb1,0,paving)
 if(z%12===0){
  tree(310,z,8.9+rnd()*4,.17,true)
  tree(325,z,7.4+rnd()*3,.17,true)
  box(326,.37,z,2.44,.38,5.38,0xa6977a)
  hedge(326,z,2.22,5.31,.79)
 }
 box(317,.218,z,6.91,.078,6.01,0x8d8e87,0,asphalt)
 box(321,.225,z,.23,.19,6.02,cream)
 box(317,.268,z,.12,.018,2.1,0xefe4ce)
 let c=pick(shop)
 box(341,3.73,z,12,7.67,6,0xc0b8a1,0,cityMat)
 box(334.86,2.1,z,.28,3.43,5.69,0x3e5668,0,rnd()>.33?glass:paneDark)
 box(334.16,4.3,z,1.94,.86,5.91,c)
 box(333.16,4.02,z,.052,.09,5.85,trim,0,lit)
 for(let b of [-1,1])box(334.5,2.01,z+b*1.147,.088,3.78,.089,cream)
 if(z%12===0){pool(333,z,11,9);pole(319,2.3,z,.075,4.55,slate);add(globe,lit,trim,319,4.64,z,.31,.35,.31)}
 if(z%18===0)hedge(312.4,z,1.68,6,1.17)
}
for(let p of districts.districts){
 const xx=p.map(v=>v[0]),zz=p.map(v=>v[1])
 let xmin=min(...xx),zmin=min(...zz),zmax=max(...zz),xmax=max(...xx)
 if(zmin< -1400||zmin>1550||xmin>1440)continue
 for(let x=xmin+8;x<xmax-5;x+=14)for(let z=zmin+5;z<zmax-4;z+=14){
  if(!inside(x,z,p))continue
  if(abs((z-zmin+5)%75-14)<4)continue
  if((z-zmin)%75<14||(z-zmin)%75>55||x-xmin<24||xmax-x<24)tree(x,z,6.3+rnd()*6,-.87)
 }
 for(let z=zmin+14;z<zmax-12;z+=75){
  for(let x=xmin+11;x<xmax-9;x+=16){
   if(!inside(x,z,p))continue
   box(x,-.624,z,16.01,.081,4.85,0x918f81)
   if(xmin<960&&x>340)pool(x,z,9,12,-.56)
  }
 }
}
for(let i=0;i<310;i++){
 let x=-1850+rnd()*4230,z=-2400+rnd()*4870
 if(x>-690&&x<1090&&z>-830&&z<1410||x< -704&&z<700||districts.districts.some(p=>inside(x,z,p)))continue
 let w=28+46*rnd(),d=19+16*rnd(),h=(x>1480||z>1780?34:12)+floor3()
 box(x,h*.5-1,z,w,h,d,pick(towerColors),0,cityMat);box(x,h-.67,z,w+.46,.89,d+.56,0x9b9691)
}
for(let i=0;i<106;i++){
 let a=i*.082,rad=2650+rnd()*880,x=cos(a)*rad,z=sin(a)*rad
 if(x< -1330&&z<260)continue
 for(let j=0;j<3;j++){let h=82+rnd()*74;box(x+52*j,h*.5-1,z,38,h,22,pick(towerColors),0,cityMat)}
}
for(let z=-720;z<668;z+=19){
 if(abs(z-285)<51||abs(z+179)<16||abs(z+410)<20||abs(z-205)<16||abs(z-372)<14)continue
 tree(264,z,10+5*rnd(),0,true)
 hedge(272,z,1.37,17,.74)
}
for(let z of [202,367]){
 box(276.64,2.14,z,.04,1.83,2.38,0x226c62)
 sign('公交站',276.69,2.5,z,2.07,.72,PI/2,'#ffffef')
 for(let i=0;i<5;i++)box(276.68,2.13-i*.148,z,.07,.059,1.82,cream)
}
for(let z of [244,335,-161,-427]){
 for(let x of [281,303]){
  let side=x<292?1:-1
  pole(x,3.29,z,.124,6.5,slate)
  box(x+side*2.85,6.35,z,6.1,.145,.136,slate)
  box(x+side*5.6,5.91,z,1.64,.64,.31,0x222b32)
  for(let j of [-1,0,1])add(lantern,j===1?lit:white,j===1?0x3aff87:0x202d31,x+side*5.6+j*.51,5.89,z,.182,.182,.343)
 }
}

const ripples=[]
for(let i=0;i<165;i++){
 let x=-186+96*rnd(),z=132+106*rnd();if(!inside(x,z,plan.lake))continue
 ripples.push([x,z,rnd()*7])
}
const glint=new T.InstancedMesh(cube,new T.MeshBasicMaterial({color:0xb2dad4,transparent:true,opacity:.44}),ripples.length);scene.add(glint)

for(let i=0;i<24;i++){
 let a=i*TAU/24
 let x=64+sin(a)*20,z=-183+cos(a)*20
 box(x,.91,z,.26,.05,1.45,stone,a)
}
// Tree-lined promenade beside the lawn
for(let z of [263.45,312]){
 box(-7,.153,z,405,.098,4.62,0xeee5d6,0,paving)
 for(let i of [-1,1])box(-7,.17,z+i*2.37,405,.13,.16,0xaaa89d)
}
for(let x of [-197,-161,-119,-48,4,37,91,137,170]){
 box(x,.133,267.16,3.51,.079,2.96,cream,0,paving)
 for(let k=0;k<6;k++)box(x,.569,266.82+k*.099,2.78,.069,.09,0x864b2b)
 for(let k=0;k<4;k++)box(x,.738+k*.11,267.41+k*.024,2.78,.093,.062,0x995533)
 for(let s of [-1,1]){
  box(x+s*1.142,.386,267.06,.076,.435,.49,0x283437)
  box(x+s*1.142,.804,267.56,.068,.647,.057,0x283437)
 }
 pole(x+2.33,.59,267,.315,.93,slate);pole(x+2.33,1.08,267,.35,.11,0x283639)
}
for(let z of [260.25,315.4])for(let x=-205;x<192;x+=9){
 if(abs(x-64)<9||abs(x+82)<9)continue
 tree(x,z,9.42+2.3*rnd(),0,true)
 box(x,.202,z,2.28,.149,1.04,0x6f6a50)
 box(x,.293,z,1.96,.051,.84,0x605443)
 if(z<300)for(let j=0;j<8;j++)add(crown,leafy,pick(foliage),x-1+j/3.7,.41,z,.31,.248,.32,rnd()*2,.13)
}
for(let z of [257,319])for(let x=-209;x<207;x+=22)pool(x,z,14,17)
for(let i=0;i<850;i++){
 let x=-206+rnd()*397,z=265.97+rnd()*.27
 if(abs(x-64)<4||abs(x+82)<4)continue
 add(globe,leafy,pick(foliage),x,.182,z,.12,.083,.125,rnd()*3,.18)
}
for(let z of [249,327])for(let x=-222;x<185;x+=11){
 if(abs(x-64)<11||abs(x+82)<12)continue
 box(x,.131,z,7.47,.067,.16,trim)
}
for(let x of [-82,64,188])for(let j=-3;j<=3;j++){
 for(let z of [254,322])box(x+j*.84,.182,z,.44,.037,8.62,0xeae7d9)
}
for(let i=0;i<4;i++){
 let x=-286-i*3
 for(let z of [255,319])pool(x,z,9,14)
}
for(let x of [-295,-275,-253])for(let z of [252,324]){
 box(x,.44,z,9,.73,2.88,stone,0,paving)
 hedge(x,z,8.6,2.45,1.53)
 tree(x,z,10,.91,true)
}
for(let s of [-1,1]){
 let z=288+s*16.04
 for(let x=-306;x<-296;x+=2.6)pool(x,z,12,11)
}
for(let x of [-202,188])for(let z of [259,316]){
 pole(x,1.29,z,.064,2.55,slate)
 box(x,2.21,z,.11,.57,2.37,0x205a58)
 sign('图 书 馆   ↑',x+.072,2.21,z,2.12,.46,PI/2,'#ffffff')
}
// Plaza paving, entrance, waterfront planting and rooftop details.
for(let u=-4;u<=4;u++)box(238.439,1.69,288+u*1.98,.015,2.6,.036,0xa5906e)
for(let s of [-1,1]){
 for(let k=0;k<6;k++){
  hedge(218+k*4,288+s*(19.8+k*1.68),4.5,1.57,1.09)
  for(let j=0;j<8;j++)add(crown,leafy,0x843c37,216+k*4+j*.5,.65,288+s*(18.92+k*1.68),.46,.5,.5)
 }
 for(let k=0;k<4;k++)box(216,1.11,288+s*(3+k*1.75),.123,.164,1.75,k%2?trim:0xe44539)
 box(213.7,2.68,276+s*1.23,.16,2.36,.08,cream)
 pole(211,1.4,288+s*16,.085,2.8,slate)
 box(211,2.32,288+s*16,.17,1.23,2.4,0x225983)
 for(let i=0;i<3;i++)box(211.1,2.02+i*.31,288+s*16,.07,.07,1.6,trim)
 if(s===1)for(let z of [244,331]){
  for(let i=0;i<16;i++)hedge(-206+26*i,z,21,.63,.6)
 }
}
for(let i=-8;i<=8;i++)box(-263,.146,287+i*3.5,53,.01,.04,0xafa697)
for(let i=-7;i<=7;i++)box(-263+i*3.5,.146,287,.04,.01,60,0xafa697)
for(let z of [148,208]){
 box(-53,11.9,z,4.38,23.8,9.42,brick,0,masonry)
 for(let i=0;i<6;i++)box(-55.52,2.03+3.92*i,z,.78,3.47,4.3,0x4d6e76,paneDark)
 for(let i of [-1,1])box(-55.41,11.9,z+2.39*i,.42,23.8,.46,cream)
 hip(-52,z,10,12,24,0,roofred,2.2)
}
for(let i=-4;i<=4;i++){
 let z=178+i*5.9
 box(-50.5,21.7,z,3.2,2.31,4.1,cream)
 box(-52.17,21.75,z,.28,1.45,3.2,slate)
 box(-50.76,22.98,z,4.08,.32,4.63,roofred)
}
for(let [x,z] of [[-110,163],[-89,213],[-161,144],[-183,212]]){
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
for(let i=0;i<3000;i++){
 let x=-810+rnd()*1450,z=rnd()>.5?585+rnd()*391:-780-rnd()*265
 if(abs(x-292)>17)tree(x,z,7+rnd()*13,-1)
}
for(let i=0;i<1200;i++){
 let x=-569+rnd()*411,z=90+rnd()*476
 if(!inside(x,z,plan.edge))tree(x,z,8+rnd()*13,-1)
}
for(let {g,m,arr,col} of batches.values()){
 const a=new T.InstancedMesh(g,m,col.length/3);a.instanceMatrix.array.set(arr);a.instanceColor=new T.InstancedBufferAttribute(new Float32Array(col),3)
 a.castShadow=m!==shadowMat&&m!==lit&&(!sprigs.includes(m)||!mobile&&m===sprigs[0])&&m!==warmPool;a.receiveShadow=m!==shadowMat&&m!==warmPool;scene.add(a)
}
batches.clear()
const skyMat=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{bottom:{value:new T.Color()},top:{value:new T.Color()},clouds:{value:clouds},dusk},vertexShader:'varying vec3 v;void main(){v=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 v; uniform vec3 top,bottom;uniform sampler2D clouds;uniform float dusk;
void main(){
 vec3 n=normalize(v);
 vec2 uv=vec2(atan(n.z,n.x)/6.283+.5,.5+asin(clamp(n.y,-1.,1.))*.318);
 vec3 cloud=texture2D(clouds,uv).rgb;
 float k=smoothstep(-.07,.23,n.y);
 vec3 base=mix(bottom,top,smoothstep(-.035,.46,n.y));
 vec3 color=mix(base,cloud*vec3(.84,1.02,1.19),k*.91*(1.-dusk));
 color+=vec3(1.,.615,.413)*smoothstep(.61,1.,dot(n,normalize(vec3(.9,.16,-.44))))*dusk*(1.-dusk)*2.9;
 gl_FragColor=vec4(color,1.);
 #include <colorspace_fragment>
}`})

let dome=mesh(new T.SphereGeometry(8000,36,18),skyMat,0,0,0,false)
const live=campusLife(scene,cam,shadowMat,cube,180506)
const views=[
 ['全景',-38,8,-48,0,1.07,.84,0],
 ['大草坪',-94,10,288,325,1.49,.29,3],
 ['图书馆',-345,12,284,152,1.445,.245,29],
 ['一号门',215,6,288,79,1.57,.165,6],
 ['教学区',64,10,375,267,2.82,.49,32],
 ['A4 湖',-100,9,192,119,-1.99,.16,2],
 ['活动中心',63,16,-184,232,.66,.61,34],
 ['钟塔',63,26,-163,111,3.04,.188,61],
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
 ['城市远景',-79,9,-56,1880,-.86,.366,7]]
const icons={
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
 Object.assign(sun.shadow.camera,{left:-s,right:s,top:s,bottom:-s,near:.5,far:4200});sun.shadow.camera.updateProjectionMatrix()
 ren.shadowMap.needsUpdate=true
}
const times=[['晴日','day',0xfff3dd,2.54,0xe1f0ff,1.38,0xd5e5e7,0x70b3e3,0xd3cabc,0x607f67],['落日','sunset',0xffaf67,2.87,0xf3cecf,1.13,0xfad5ba,0x8c9fc7,0xac9394,0xb99672],['夜景','moon',0x9fbbef,.69,0x95ace2,.59,0x253e67,0x060e28,0x403e67,0x22526a]]
function setLight(i){
 if(lake)lake.forceUpdate=true;light=i;dusk.value=[0,.44,1][i];warmPool.opacity=[0,.46,.95][i];let [,,sc,si,hc,hi,fc,tc,gc,wat]=times[i]
 direction.set(770,[1240,491,1020][i],[621,-617,258][i]).normalize().multiplyScalar(1900)
 sun.color.set(sc);sun.intensity=si;sky.color.set(hc);sky.groundColor.set(gc);sky.intensity=hi
 scene.fog.color.set(fc);dome.material.uniforms.bottom.value.set(fc);dome.material.uniforms.top.value.set(tc)
 glass.emissiveIntensity=[0,.24,.92][i];lit.emissiveIntensity=[.02,1.5,3][i];pond.color.set(wat);glint.material.opacity=[.48,.3,.12][i]
 Array.from($('#time').children).forEach((b,j)=>{b.classList.toggle('on',i===j);b.setAttribute('aria-pressed',i===j)})
 shadow()
}
times.forEach(([name,k],i)=>btn('#time',name,icon(k)+'<span>'+name+'</span>',()=>setLight(i)))

function pose(i){
 let [,x,y,z,r,a,e]=views[i],asp=cam.aspect
 if(!i){
  a=asp<.91?.19:asp<1.24?.62:1.18;e=asp<.91?1.03:.84
  let points=plan.edge.map(([u,v])=>new V(u,10,v)),right=new V(cos(a),0,-sin(a)),up=new V(-sin(a)*sin(e),cos(e),-cos(a)*sin(e)),back=new V(sin(a)*cos(e),sin(e),cos(a)*cos(e))
  const vals=v=>points.map(p=>v.dot(p)),mid=v=>(min(...vals(v))+max(...vals(v)))/2
  let U=mid(right),B=mid(up)
  x=U*cos(a)-B*sin(a)/sin(e);z=-U*sin(a)-B*cos(a)/sin(e);y=0
  r=0
  for(let p of points){p.sub(new V(x,0,z));r=max(r,p.dot(back)+max(abs(p.dot(right))/(.91*asp),abs(p.dot(up))/(innerHeight<540?.74:.81))/Math.tan(cam.fov*PI/360))}
  r*=.96
 }else{
  const portrait=[3,5,7,15,16,17,18,19].includes(i)
  r*=max(1,min(portrait?1.3:2.2,.84/asp))
  if(asp<.7&&i===5)e=.22; if(i===20)r=min(2850,r);if(i===19&&asp<.77){a=.061;r=33;e=.115}if(i===15&&asp<.77){a=1.688;r=21;e=.048;z=266.14}
 }
 return {v:new V(x,y,z),r,a,e}
}
function put({v,r,a,e}){ctrl.target.copy(v);cam.position.copy(v).add(new V(sin(a)*cos(e),sin(e),cos(a)*cos(e)).multiplyScalar(r));cam.lookAt(v);cam.updateMatrixWorld()}
function get(){let d=cam.position.clone().sub(ctrl.target);return {v:ctrl.target.clone(),r:d.length(),a:atan2(d.x,d.z),e:Math.asin(clamp(d.y/d.length(),-1,1))}}
function move(i,instant=false){
 current=i;dragged=false;let b=pose(i),a=get()
 if(instant){tween=null;put(b);ctrl.update();shadow();canvas.dataset.view=views[i][0]}
 else{canvas.dataset.view="";b.a=a.a+atan2(sin(b.a-a.a),cos(b.a-a.a));tween={a,b,start:now,dur:tour?3.1:1.65}}
 places.forEach((el,j)=>{el.classList.toggle('on',i===j);el.setAttribute('aria-pressed',i===j)})
 let el=places[i],l=$('#places');l.scrollTo({left:el.offsetLeft-l.offsetLeft-l.clientWidth/2+el.clientWidth/2,behavior:instant?'instant':'smooth'})
 next=now+7.5;$('#status').hidden=!tour;$('#status').textContent='巡游中　·　'+views[i][0]
}
function toggle(v){
 tour=v;let b=$('#tour');b.classList.toggle('on',v);b.innerHTML=icon(v?'stop':'play')+(v?'停止巡游':'自动巡游');$('#status').hidden=!v
 if(v)move(order[(order.indexOf(current)+1)%order.length])
}
function choose(i){toggle(false);move(i)}
const order=[0,15,16,17,18,19,20,3,1,2,5,6,7,4,9,10,11,8,12,13,14],places=[]
for(let i of order){let s=views[i][0];places[i]=btn('#places',s,s,()=>choose(i));places[i].dataset.id=i}
$('#places').addEventListener('wheel',ev=>{if(abs(ev.deltaY)>abs(ev.deltaX)){ev.preventDefault();$('#places').scrollLeft+=ev.deltaY}},{passive:false})
const badges=[2,6,8,4,5,3,12,11,10,9,1,13,14,7].map(i=>[i,btn('#pins',views[i][0],views[i][0],()=>choose(i),'pin')])
function label(){
 let rects=[],thin=innerWidth<700,zoom=ctrl.target.distanceTo(cam.position)
 for(let [i,b] of badges){
  const [name,x,,z,,,,h]=views[i],p=new V(x,h,z).project(cam)
  const X=(1+p.x)*innerWidth*.5,Y=(1-p.y)*innerHeight*.5-(innerHeight<530?26:35),w=22+name.length*13
  let hide=!pins||thin&&current!==0&&!dragged||p.z>1||p.z<0||X<w/2+5||X>innerWidth-w/2-9||Y<(innerHeight<520?66:104)||Y>innerHeight-99||i===current&&zoom<400||current===20&&!dragged||zoom>750&&(![2,4,5,6,8,12,11,3].includes(i)||thin&&[3,11].includes(i))||zoom<200||zoom>700&&thin&&i===5||X>innerWidth-94&&abs(Y-innerHeight*.5)<174||rects.some(([u,v,k])=>abs(X-u)<(w+k)*.5+12&&abs(Y-v)<46)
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
let prev=performance.now()
function draw(t){
 let dt=min(.24,(t-prev)*.001);prev=t;now+=dt
 if(tour&&now>=next)move(order[(order.indexOf(current)+1)%order.length])
 if(tween){
  let {a,b,start,dur}=tween,u=min(1,(now-start)/dur),s=u*u*(3-2*u),lift=sin(PI*s)*min(340,a.v.distanceTo(b.v)*.45)
  put({v:a.v.clone().lerp(b.v,s),a:a.a+(b.a-a.a)*s,r:a.r+(b.r-a.r)*s+lift,e:a.e+(b.e-a.e)*s+lift*.00064})
  if(u===1){tween=null;ctrl.update();shadow();canvas.dataset.view=views[current][0]}
 }else{
  if(tour&&current<15) {let g=get();g.a+=dt*.045;put(g)}
  ctrl.update()
  const q=ctrl.target,dx=clamp(q.x,-550,320)-q.x,dz=clamp(q.z,-755,585)-q.z
  if(dx||dz){q.x+=dx;q.z+=dz;cam.position.x+=dx;cam.position.z+=dz}
 }
 if(lake){lake.visible=cam.position.distanceTo(new V(-137,0,175))<395;lake.material.uniforms.phase.value=now;lake.material.uniforms.color.value.copy(pond.color)}
 scene.fog.density=.00056/(1+cam.position.y*.00143);cam.near=max(.18,min(19,cam.position.y*.025));cam.updateProjectionMatrix()
 dome.position.copy(cam.position)
 live(now,light)
 ripples.forEach(([x,z,p],i)=>{temp.position.set(x,.24,z+sin(now+p)*.37);temp.rotation.set(0,.14,0);temp.scale.set(1.1+sin(now*1.5+p),.02,.16);temp.updateMatrix();glint.setMatrixAt(i,temp.matrix)})
 glint.instanceMatrix.needsUpdate=true
 ren.render(scene,cam);label();loading.hidden=true
}
canvas.addEventListener('webglcontextlost',()=>{loading.textContent='图形环境暂停，请刷新页面';loading.hidden=false;ren.setAnimationLoop(null)})
ren.setAnimationLoop(draw)
}
