import {simulation,streets} from './traffic.js'
import {students} from './actors.js'
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js'
import * as T from 'three'
// Dynamic meshes share buffers. Local +Z is the direction of travel.
export function campusLife(scene,cam,soft,cube,seed,clouds,dusk,climate){
 const {sin,cos,PI,abs,sqrt,atan2}=Math,tw=2*PI,rand=()=>((seed=seed*16807%2147483647)/2147483647)
 const pick=a=>a[Math.floor(rand()*a.length)]
 const mat=new T.MeshLambertMaterial(),glow=new T.MeshBasicMaterial(),shade=soft.clone()
 shade.opacity=.8
 const bulb=new T.SphereGeometry(1,10,8),shaft=new T.CylinderGeometry(.82,1,1,9),drum=new T.CylinderGeometry(1,1,1,16),batches=[]
 function group(geom,n,m=mat){
  let o=new T.InstancedMesh(geom,m,n)
  o.frustumCulled=false;o.receiveShadow=m===mat||m.isMeshPhongMaterial===true;o.count=0
  o.instanceMatrix.setUsage(T.DynamicDrawUsage);scene.add(o);batches.push(o);return o
 }
 // Rounded longitudinal sections share a hull, with two cabin profiles.
 function shell(profile,mat){
  const pts=[],indices=[],N=24
  for(let i=0;i<profile.length;i++){
   let [z,w,b,t]=profile[i]
   for(let k=0;k<N;k++){
    const theta=k*tw/N,pow=q=>Math.sign(q)*Math.abs(q)**.44
    const u=pow(cos(theta)),v=pow(sin(theta))
    pts.push(w*u*(1-.06*Math.max(v,0)),b+(v+1)*(t-b)/2,z)
    const j=i*N+k,l=i*N+(k+1)%N
    if(i)indices.push(j-N,l-N,j,l-N,l,j)
   }
  }
  for(let k=2;k<N;k++){
   const n=N*(profile.length-1)
   indices.push(0,k,k-1,n,n+k-1,n+k)
  }
  let g=new T.BufferGeometry()
  g.setAttribute('position',new T.Float32BufferAttribute(pts,3));g.setIndex(indices);g.computeVertexNormals()
  return group(g,260,mat)
 }
 const lacquer=new T.MeshPhongMaterial({shininess:38,specular:0x575c64})
 const glazing=new T.MeshPhongMaterial({shininess:55,specular:0x545b62})
 // Window seals, pillars and the roof follow the actual curvature of the cabin.
 glazing.onBeforeCompile=sh=>{
  sh.vertexShader='varying vec3 bodyPoint;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nbodyPoint=position;')
  sh.fragmentShader='varying vec3 bodyPoint;\n'+sh.fragmentShader.replace('#include <color_fragment>',`
   #include <color_fragment>
   vec3 p=bodyPoint;
   float side=abs(p.x);
   float belt=1.038-.024*p.z;
   float slope=abs(p.z+.29)+1.41*(p.y-1.);
   float pillar=abs(p.z+.21)-.053;
   float flank=min(pillar,min(1.379-slope,1.435-p.y));
   float seal=mix(.0,.065,smoothstep(1.,1.49,p.y));
   float glass=max(min(.738-side-seal,abs(p.z+.293)-.689),min(flank,side-.69));
   float f=min(min(glass,p.y-belt),1.463-p.y);
   vec3 colorGlass=mix(vec3(.018,.031,.041),vec3(.104,.17,.218),smoothstep(1.02,1.49,p.y));
   diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(.013,.017,.019),colorGlass,smoothstep(.018,.034,f)),smoothstep(-.009,.004,f));
   if(pillar<.0&&side>.72&&p.y>belt&&p.y<1.45)diffuseColor.rgb=vec3(.019,.024,.034);
  `)
 }
 // The paint and windows share the sky panorama; the reflection changes when a car turns.
 for(const [m,strength] of [[lacquer,.44],[glazing,.82]]){
  const first=m.onBeforeCompile
  m.customProgramCacheKey=()=>m===glazing?'autoGlass':'autoPaint'
  m.onBeforeCompile=sh=>{
   first.call(m,sh)
   Object.assign(sh.uniforms,{autoSky:{value:clouds},sunset:dusk,shower:climate.rain})
   sh.fragmentShader='uniform sampler2D autoSky; uniform float sunset,shower;\n'+sh.fragmentShader.replace('#include <opaque_fragment>',`
    vec3 I=normalize(vViewPosition);
    vec3 R=inverseTransformDirection(reflect(-I,normal),viewMatrix);
    vec3 sky=texture2D(autoSky,vec2(.5+atan(R.z,R.x)/6.283,.5+.31831*asin(clamp(R.y,-1.,1.)))).rgb;
    float gloss=.185+.415*pow(1.-max(0.,dot(normal,I)),3.);
    vec3 env=mix(vec3(.016,.028,.039),sky*vec3(.73,.84,.94),smoothstep(.08,.3,R.y));
    outgoingLight+=env*gloss*${strength}*(1.-.839*sunset)*(1.-shower*.32);
    #include <opaque_fragment>
   `)
  }
 }
 const hull=shell([[-2.26,.753,.356,.859],[-2.18,.887,.294,.964],[-1.78,.933,.275,1.01],[-1.15,.94,.264,1.036],[.47,.935,.269,.978],[1.43,.93,.275,.945],[1.95,.886,.29,.88],[2.192,.847,.321,.79],[2.268,.678,.375,.717]],lacquer)
 const cabin=shell([[-1.86,.807,.84,1.005],[-1.52,.843,.876,1.22],[-1.17,.849,.887,1.439],[-.87,.851,.89,1.524],[.35,.856,.857,1.505],[.49,.85,.86,1.456],[1.26,.798,.867,.954]],glazing)
 const beams=shade.clone();beams.blending=T.AdditiveBlending;beams.opacity=.48;beams.color.set(0xffe9cc)
 const lights=group(new T.PlaneGeometry(),540,beams)
 const ears=group(new T.ConeGeometry(1,1,8),18)
 const panel=group(new RoundedBoxGeometry(1,1,1,1,.116),1200)
 const ell=group(bulb,8000),rect=group(cube,12500),tube=group(shaft,4000),wheel=group(drum,5600),led=group(cube,3400,glow),lens=group(bulb,240,glow),ao=group(new T.PlaneGeometry(),800,shade)
 const mx=new T.Matrix4(),rot=new T.Quaternion(),axis=new T.Vector3(0,1,0),euler=new T.Euler(),col=new T.Color(),vec=new T.Vector3(),size=new T.Vector3()
 let X,Z,Y,S,C,D,base=new T.Quaternion(),near=false
 function at(x,y,z,a,s=1,range=350){
  let d=(cam.position.x-x)**2+(cam.position.y-y)**2+(cam.position.z-z)**2
  if(d>range*range)return false
  near=d<74*74;X=x;Y=y;Z=z;C=cos(a);D=sin(a);S=s;base.setFromAxisAngle(axis,a);return true
 }
 function stamp(o,x,y,z,w,h,d,c){
  const i=o.count++
  vec.set(X+S*(C*x+D*z),Y+y*S,Z+S*(C*z-D*x))
  mx.compose(vec,rot.premultiply(base),size.set(w*S,h*S,d*S))
  o.setMatrixAt(i,mx);o.setColorAt(i,col.set(c))
 }
 function shape(o,x,y,z,w,h,d,c,rx=0,ry=0,rz=0){
  rot.setFromEuler(euler.set(rx,ry,rz,'YXZ'));stamp(o,x,y,z,w,h,d,c)
 }
 function link(x,y,z,u,v,w,r,c){
  vec.set(u-x,v-y,w-z);let l=vec.length();rot.setFromUnitVectors(axis,vec.normalize())
  stamp(tube,(x+u)/2,(y+v)/2,(z+w)/2,r,l+.012,r,c)
 }
 const ball=(...p)=>shape(ell,...p),box=(...p)=>shape(rect,...p)
 function shadow(x,z,w,d){shape(ao,x,.021,z,w,d,1,0xffffff,-PI/2)}
 const coats=[0xf3ede0,0xb24834,0x264665,0xeead55,0xf7f3e8,0x567969,0x8ba8c7,0x4f465e,0x313641,0xddd3ca,0xefe3c5,0x679cab]
 const people=[],cast=students(scene,cam)
 function person(x,z,angle,span,phase,y=.2,sit=false){
  people.push({serial:people.length,x,z,angle,span,phase,y,sit,h:.92+.15*rand(),pace:1.18+.07*Math.cos(phase),coat:pick(coats),hair:pick([0x281d1b,0x181619,0x41302b]),skin:pick([0xf2be94,0xe3a679,0xd9976a,0xeeb585]),pants:pick([0x27344c,0x303439,0x425579,0x947f68,0x515e6a]),bag:pick([0x53392f,0x263347,0x352d2c,0x9e542c,0x414941,0xe2c59b]),long:rand()<.48,pack:rand()<.72,phone:rand()<.2})
 }
 const sim=simulation()
 for(let p of sim.people){
  person(p.x,p.z,p.a,1,rand(),p.y)
  people.at(-1).motion=p
  people.at(-1).h=p.h
 }
 for(let x of [-197,-161,-119,-48,4,37,91,137,170]){
  person(x-.47,267.1,PI,0,rand(),.172,true)
  if(x!==37)person(x+.5,267.1,PI,0,rand(),.172,true)
 }
 for(let i=0;i<7;i++)person(278.27,199.75+i*1.73,PI/2+.4*sin(i),0,i*.5,.24)
 for(let i=0;i<11;i++)person(-268+(i%3)*2.1,271+3.14*i,i%2?-.77:2.36,0,rand(),.15)
 const parked=[]
 for(let i=0;i<18;i++)if(i%5===0||i%7===1||i===16)parked.push([249.95,265.05+i*2.7,PI/2,colorsFor(i*3),false])
 for(let i of [0,2,3,5,6,9,11,12,15,16,17])parked.push([266.06,265.05+i*2.7,-PI/2,colorsFor(i+2),false])
 parked.push([280.85,206,0,0x408888,true])
 function human(p,t,light,weather){
  let {x,z,angle:a,span:L,phase:k,y,sit,h,pace,coat,hair,skin,pants,bag}=p
  let m=p.motion
  if(m){x=m.x;z=m.z;a=m.a;y=m.y;L=m.blend}
  if(!at(x,y,z,a,h,490))return
  let u=m?tw*(m.dist/(1.38*h)+k):0,wig=sin(t*1.42+k*13)
  let hip=sit?.536/h:.916+(L?-.026*cos(u*2):.005*wig),lean=sit?.085:.025,twist=L?.05*sin(u):wig*.017
  shadow(0,sit?.18:0,.85,1.05)
  if(near&&cast.draw(p,x,y,z,a,h,t,light,weather))return
  if(!near){
   ball(0,hip+.262,lean,.224,.374,.155,coat);ball(0,hip+.69,lean,.121,.154,.12,hair)
   if(!sit)for(let s of [-1,1]){
    const f=.29*s*cos(u)*L
    link(.093*s,hip,0,.099*s,.078,f,.092,pants)
    link(.191*s,hip+.45,0,.239*s,hip-.085,-f*.77,.058,coat)
   }
   return
  }
  ball(0,hip,.01,.174,.147,.132,pants)
  ball(0,hip+.282,lean,.207,.288,.152,coat,lean)
  ball(0,hip+.18,lean,.205,.246,.159,coat,lean)
  ball(0,hip+.036,lean,.197,.093,.158,coat)
  ball(0,hip+.47,lean,.243,.105,.137,coat)
  link(0,hip+.49,lean,0,hip+.64,lean+.017,.061,skin)
  let yaw=.28*sin(t*.74+k*7),headZ=lean+.043
  ball(0,hip+.70,headZ,.103,.134,.109,skin,.09,yaw)
  ball(0,hip+.763,headZ-.021,.112,.102,.117,hair)
  ball(0,hip+.696,headZ-.064,.109,.123,.08,hair)
  ball(0,hip+.657,headZ+.105,.021,.004,.006,0x924d3a)
  if(p.long){ball(0,hip+.596,headZ-.113,.096,.14,.072,hair);ball(0,hip+.527,headZ-.155,.049,.158,.046,hair,.18+.1*sin(u))}
  ball(.104*sin(yaw),hip+.69,headZ+.106*cos(yaw),.015,.022,.018,skin)
  if(p.pack&&!sit){
   ball(0,hip+.32,-.154,.184,.229,.111,bag)
   ball(0,hip+.25,-.224,.151,.111,.062,bag)
   box(0,hip+.313,-.263,.211,.012,.015,0xae9f84)
  }
  for(let s of [-1,1]){
   ball(s*.042+.104*sin(yaw),hip+.72,headZ+.104*cos(yaw)-s*.042*sin(yaw),.009,.006,.006,hair)
   let r=u+(s===1?0:PI),q=(r/tw)%1
   let f=sit?.466:L*(q<.5?.345-1.38*q:-.345*cos(tw*(q-.5)))+(1-L)*.067*s
   let ay=sit?.098:.086+(L&&q>.5?.128*L*sin(tw*(q-.5))**2:0)
   let dx=hip-ay,m=Math.sqrt(dx*dx+f*f),bend=Math.sqrt(Math.max(0,.465**2-m*m/4))
   let ky=sit?hip-.026:(hip+ay)*.5+bend*f/m,kz=sit?.394:.5*f+bend*dx/m
   link(.094*s,hip,0,.113*s,ky,kz,.092,pants)
   link(.113*s,ky,kz,.111*s,ay,f,.078,pants)
   ball(.113*s,ky,kz,.075,.083,.082,pants)
   ball(.111*s,ay-.025,f+.06,.067,.057,.143,0xe7e4da)
   box(.111*s,ay-.058,f+.06,.126,.032,.224,0xbec2bd)
   let hold=sit||p.phone&&s===1,sh=.219*s,ez=hold?.117:L?-.129*cos(r):.019
   let ey=hip+.188+(hold?.033:.024*cos(r*2))
   let wz=hold?.337:L?-.262*cos(r)+.083:.093,wy=hold?hip+(sit?.152:.392):ey-.231+.061*(1-cos(r))
   let wx=hold?s*.097:s*.236
   ball(sh*.922,hip+.444,lean+s*twist,.084,.093,.091,coat)
   ball(.256*s,ey,ez,.062,.068,.06,coat)
   link(sh*.923,hip+.446,lean+s*twist,.256*s,ey,ez,.083,coat)
   link(.256*s,ey,ez,wx,wy,wz,weather===2?.067:.052,weather===2||p.phone?coat:skin)
   ball(wx,wy-.025,wz,.044,.074,.043,skin,.25)
   if(s===1&&hold)box(wx-.019,wy+.038,wz,.084,.154,.013,0x192335,-.44)
   if(p.pack&&!sit){
    link(.136*s,hip+.553,-.079,.135*s,hip+.532,.132,.027,bag);link(.136*s,hip+.553,-.079,.119*s,hip+.428,-.168,.024,bag)
    link(.135*s,hip+.532,.132,.14*s,hip+.222,.164,.022,bag)
    link(.14*s,hip+.222,.164,.181*s,hip+.146,-.108,.019,bag)
   }
  }
 }
 function birds(t){
  // A pair of swans follows the open water, keeping clear of the duck loop.
  for(let i=0;i<2;i++){
   const a=t*.079+i*.41,x=-125+6.6*cos(a),z=215.3+1.68*sin(a)+i*.52
   if(!at(x,.23,z,atan2(-6.6*sin(a),1.68*cos(a)),1.08,215))continue
   let c=i?0x292a33:0xfffcf3,feather=i?0x403e48:0xede8d7
   ball(0,.164,0,.244,.203,.56,c)
   for(let b of [-1,1]){
    for(let j=0;j<4;j++)ball(b*(.146+.014*j),.306-.035*j,-.115-.032*j,.084,.11,.412-.023*j,feather,.22+j*.038)
    for(let j=0;j<5;j++)ball(b*(.268+.119*j),.004,-.43-.28*j,.015,.005,.139,0x96b0a8,0,-b*.39)
   }
   const neck=u=>[.26+.67*u+.034*sin(u*PI),.344+.098*sin(6.5*u+.36)+.1*u+.05*sin(t*1.26+i)*u]
   for(let j=0;j<14;j++){
    let [y,v]=neck(j/14),[Y,V]=neck((j+1)/14),r=.086-.029*sin(j*PI/14)
    link(0,y,v,0,Y,V,r,c);ball(0,y,v,r,r,r,c)
   }
   const [y,v]=neck(1)
   ball(0,y,v,.093,.1,.145,c)
   ball(0,y-.048,v+.179,.048,.039,.107,i?0xd04639:0xe58e39,.28)
   for(let b of [-1,1])ball(.081*b,y+.018,v+.055,.014,.016,.014,0x161518)
  }
  for(let i=0;i<5;i++){
   let a=t*.084+i*.31,r=4+i*.46
   if(!at(-125+r*cos(a),.25,222+4*sin(a)+i*.52,atan2(-r*sin(a),4*cos(a)),.85+i%3*.14,215))continue
   ball(0,.071,0,.145,.112,.291,i%3?0xf9f3df:0x86634e)
   ball(0,.202,.169,.073,.154,.075,0xe9ddc9,.28)
   ball(0,.335,.222,.092,.088,.102,i%3?0xf8f4e1:0x275949)
   ball(0,.306,.338,.055,.025,.081,0xee9c31)
   for(let s of [-1,1]){ball(s*.079,.342,.248,.012,.012,.012,0x171814);ball(s*.11,.118,-.028,.06,.082,.21,0xdbceba)
   for(let k=0;k<3;k++)ball(s*(.154+k*.085),.005,-.33-k*.23,.012,.005,.085,0x89b1a5,0,-s*.38)}
  }
  for(let i=0;i<9;i++){
   let a=t*.59+i*4.2,q=Math.max(0,sin(a))
   if(!at(32+i*1.57+q,.194,266.16+.21*sin(i*41)+cos(a)*.143,i*2+a,.95,118))continue
   shadow(0,0,.35,.48)
   ball(0,.123,0,.074,.095,.156,0x727a80,-.32)
   ball(0,.222+.031*wiggle(a),.11,.059,.07,.056,0x475359)
   for(let b of [-1,1]){ball(b*.048,.235+.031*wiggle(a),.127,.009,.009,.009,0x121415);ball(b*.054,.134,-.021,.032,.054,.126,0x454957,-.26)}
   box(0,.134,-.169,.089,.023,.158,0x3e454e,-.22)
   ball(0,.213+.031*wiggle(a),.182,.02,.016,.046,0xad8851)
   for(let s of [-1,1])link(.028*s,.129,0,.035*s,.014,.024,.009,0x9b5349)
  }
  for(let i=0;i<3;i++){
   let a=t*.23+i,x=36+3.12*cos(a)-i*38,z=265.45+.165*sin(a)
   if(!at(x,.215,z,atan2(-3.12*sin(a),.49*cos(a)),1.1,155))continue
   let f=[0xc46a28,0x4d443c,0xb1a895][i]
   shadow(0,0,.58,.92)
   ball(0,.241,-.008,.097,.106,.246,f)
   ball(0,.252,-.128,.103,.116,.137,f)
   ball(0,.264,.126,.084,.111,.105,f)
   ball(0,.298,.205,.094,.091,.092,f)
   ball(0,.281,.297,.019,.015,.013,0x774842)
   for(let j=0;j<5;j++)for(let s of [-1,1])ball(s*.084,.289,.076-j*.054,.009,.046,.014,i===0?0x9f5123:0x514739,.19)
   ball(0,.281,.279,.06,.042,.045,0xffe9c8)
   for(let s of [-1,1]){
    shape(ears,s*.053,.393,.199,.042,.097,.033,f,.11,0,-.32*s)
    ball(s*.037,.323,.286,.011,.013,.006,0x383823)
    ball(s*.04,.328,.29,.004,.004,.003,0xffeca1)
    for(let j=-1;j<=1;j++)link(s*.041,.277,.286,s*.143,.278+j*.021,.304,.0016,0xf7ecdd)
    ball(s*.042,.329,.291,.012,.014,.01,0x45371e)
    for(let j of [-1,1]){
     let v=t*10.8+PI*(s*j===1?1:0)
     let a=.068*s,g=.029+.048*Math.max(0,sin(v)),pz=j*.143+.066*cos(v),kz=pz-j*.039
     ball(a,.204,j*.135,.047,.095,.071,f)
     link(a,.224,j*.135,a,.119,kz,.034,f);link(a,.119,kz,a,g,pz,.025,f)
     ball(a,g,pz+.009,.031,.025,.044,i===0?0xffe8c1:f)
    }
   }
   for(let j=0;j<7;j++)link(.046*sin(a+j*.5),.264+j*.043,-.192-.16*sin(j*.28),.046*sin(a+(j+1)*.5),.307+j*.043,-.192-.16*sin((j+1)*.28),.023-j*.001,j%2===1&&i===0?0x99542a:f)
  }
 }
 function wiggle(t){return sin(t*7)}
 const colors=[0xf3f1eb,0x21313d,0xc2c9cb,0x354b66,0xa74732,0xd9e5df,0xf5eddc]
 function colorsFor(i){return [0xe6edf0,0x233449,0x7f9a95,0x88382d,0xfaf2e5,0x5f738e,0xc4c7ca][i%7]}
 function car(x,z,a,c,bus,night,v){
  if(!at(x,x>310&&x<321?.125:x<270?.109:.104,z,a,1,1580))return
  let l=bus?10.2:4.51,w=bus?2.53:1.89
  shadow(0,0,w*1.68,l*1.24)
  if(near)shadow(0,0,w*1.39,l*1.03)
  if(bus){
  shape(panel,0,.685,0,w,.806,l,c)
  shape(panel,0,.352,0,w+.016,.151,l-.032,0x30373c)
  if(near)for(let j of [-1,1])box(0,.594,j*l*.5,w*.92,.032,.027,0x86929a)
   shape(panel,0,1.922,0,w,1.77,l,0xe7ebdc);box(0,1.95,0,w+.035,1.4,l+.055,0x294450)
   box(0,1.955,5.154,.043,1.27,.06,0x21272b)
   box(0,.38,5.106,w*.89,.063,.068,0x93afaa)
   for(let m of [-1,1]){box(m*.69,1.55,5.146,.04,.89,.038,0x1e282d,0,0,.99);box(m*1.18,2.59,5.12,.43,.064,.141,0x242d33)}
   for(let i=0;i<4;i++)box(0,.792-.071*i,5.121,1.01,.042,.051,0x112936)
   shape(panel,0,2.93,0,w,.25,l,c);
   for(let m of [-1,1]){
    box(w*.5*m,1.12,0,.052,.176,l,0x4eada6)
    for(let z of [-1.84,3.89]){box(m*(w*.5+.04),1.51,z,.116,2.27,1.52,0x1b2d37);box(m*(w*.5+.109),1.51,z,.055,2.21,.046,0x899499)}
    box(m*(w*.5+.11),2.33,4.77,.143,.47,.26,0x1b2935)
   }
   box(0,2.55,l*.5+.038,1.62,.31,.068,0x171f1e)
   for(let j=-4;j<=4;j++)shape(led,j*.149,2.51,l*.5+.086,.109,.124,.017,0xf4ad40)
   box(0,3.16,.5,1.63,.32,4,0xdddeda)
   for(let j=-4;j<=4;j++)box(0,1.94,j*1.1,w+.07,1.45,.089,0x182b31)
  }else{
   const high=(v?.id??Math.round(z))%3===1
   const H=high?1.094:1
   shape(hull,0,0,0,1,H,1,c)
   shape(cabin,0,0,0,1,H,1,c)
   shape(panel,0,.331,0,1.89,.113,4.23,0x253036)
   shape(panel,0,.596*H,2.253,1.02,.229,.094,0x202729)
   shape(panel,0,.411,2.243,1.44,.12,.067,0x202729)
   shape(panel,0,.39,-2.188,1.603,.094,.123,0x1e2729)
   box(0,.796*H,-2.263,1.18,.026,.02,0x7a1318)
   box(0,.88*H,-2.24,1.19,.021,.023,0x888e90)
   if(near){
    for(let j=0;j<3;j++)box(0,(.536+.049*j)*H,2.302,.857,.011,.015,0x8f979c)
    shape(wheel,0,.672*H,2.31,.053,.019,.053,0xded9d0,PI/2)
    box(0,.817*H,-2.286,.127,.042,.019,0xded9d0)
   }
   for(let side of [-1,1]){
    box(side*.917,.592,.824,.038,.24,.017,0x394750)
    shape(panel,side*.958,1.056*H,.787,.215,.139,.235,c)
    if(near){
     for(let d of [-1.12,-.14])box(side*.933,.874*H,d,.036,.043,.217,0x797d7a)
     box(side*.911,.984*H,-.213,.031,.027,2.61,0x909491)
     box(side*.971,1.053*H,.67,.163,.103,.027,0x35505b)
     box(side*.943,.412,-.008,.043,.044,1.918,0x262c33)
    }
   }
  }
  for(let s of [-1,1]){
   if(night)shape(lights,s*w*.3,.049,l/2+3.82,3.14,10.4,1,0xffffff,-PI/2)
   if(bus)shape(led,s*w*.328,.82,l/2+.018,w*.24,.168,.055,night?0xfffae2:0xb3c2c5)
   else{
    box(s*.641,.713,2.184,.436,.145,.109,0x34424e,0,s*.208)
    shape(led,s*.633,.716,2.24,.372,.079,.042,night?0xfffae2:0xd0dce9,0,s*.208)
    shape(led,s*.701,.669,2.236,.171,.052,.035,night?0xfffae2:0xc5cbd2,0,s*.208)
   }
   shape(led,s*w*.347,.817,-l/2-.008,w*.198,bus?.18:.115,.083,v?.brake?0xff3016:night?0xd52714:0x841e18)
   if(v?.blink===s&&sim.time%1.02<.5)for(let j of [-1,1])shape(led,s*w*.415,.825,j*(l/2+.044),.183,.139,.055,0xffb21d)
   box(0,.46,s*(l/2+.04),.443,.144,.034,0x245789)
   if(near)for(let j=-2;j<=2;j++)box(.065*j,.46,s*(l/2+.062),.025,.065,.006,0xf0ecdd)
   for(let j of [-1,1]){
    let r=bus?.48:.34
    const yaw=j>0&&v?v.steer:0
    shape(wheel,s*w*.485,r,l*.31*j,r,.244,r,0x222326,0,yaw,PI/2)
    const wx=s*(w*.485+.127*cos(yaw)),wz=l*.31*j-s*.127*sin(yaw)
    shape(wheel,wx,r,wz,r*.61,.032,r*.61,0xa8adb0,0,yaw,PI/2)
    if(near){
     for(let k=0;k<3;k++)shape(rect,wx+.021*s,r,wz,.016,.065,r*1.05,0x46505b,(v?v.travel/r:0)+k*PI/3,yaw)
     shape(wheel,wx+.025*s,r,wz,r*.155,.02,r*.155,0xc7c7c7,0,yaw,PI/2)
    }
   }
  }
 }
 function signals(){
  function head(x,y,z,a,state){
   if(!at(x,y,z,a,1,780))return
   for(let i=0;i<3;i++){
    let color=i===state?[0xff230e,0xffac0e,0x1bff81][i]:0x303738
    shape(lens,(i-1)*.552,0,.174,.218,.218,.102,color)
    if(near)box((i-1)*.552,.252,.27,.48,.048,.36,0x192328)
   }
  }
  for(let j of sim.lights){
   for(let s of [-1,1]){
    head(292+s*6.09,6.34,j.cross+s*(j.edge+2.75),s>0?0:PI,j.main)
    if(j.gate&&at(292+s*13.18,2.61,j.cross+s*1.99,-s*PI/2,1,400)){
     for(let i=0;i<2;i++)shape(lens,0,.208-.416*i,.15,.165,.165,.082,Boolean(i)===j.walk?(i?0x1bff81:0xff3418):0x253137)
    }
   }
  }
  streets.forEach(({z,w},i)=>{
   let j=sim.lights.find(l=>l.z===z)
   head(334,4.9,z-w*.218,PI/2,i%2?j.main:j.side)
   if(i%2)head(315.2,4.92,z-13,PI,j.side)
  })
 }
 for(let i=0;i<180;i++)sim.step(1/30)
 let last=0
 const update=(t,light,weather)=>{
  let dt=Math.min(.25,t-last);last=t
  while(dt>1e-8){const ds=Math.min(1/30,dt);sim.step(ds,weather);dt-=ds}
  beams.opacity=light===2?.159:weather===1?.093:.062;for(let o of batches)o.count=0
  signals()
  cast.begin()
  // Reserve detailed rigs for the closest pedestrians, including waiting passengers.
  const close=[]
  for(let p of people){
   let q=p.motion||p
   p.d=(cam.position.x-q.x)**2+(cam.position.z-q.z)**2+(cam.position.y-q.y)**2
   if(p.d<54*54)close.push(p)
   else human(p,t,light,weather)
  }
  close.sort((a,b)=>a.d-b.d)
  for(let p of close)human(p,t,light,weather)
  birds(t)
  for(let v of sim.cars)car(v.x,v.z,v.a,v.bus?0x277970:colors[v.id%7],v.bus,light===2||!!weather,v)
  for(let args of parked)car(...args,false)
  for(let o of batches)if(o.count){
   for(let attribute of [o.instanceMatrix,o.instanceColor]){
    attribute.clearUpdateRanges()
    attribute.addUpdateRange(0,o.count*attribute.itemSize)
    attribute.needsUpdate=true
   }
  }
 }
 update.fixed=()=>[...people.filter(p=>!p.motion).map(p=>['rest',p.x,p.z,.72,.84,p.angle]),...parked.map(([x,z,a,c,b])=>['parked',x,z,b?2.94:2.2,b?10.5:4.68,a])]
 return update
}
