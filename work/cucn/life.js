import {students} from './actors.js'
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js'
import * as T from 'three'
// Dynamic meshes share buffers. Local +Z is the direction of travel.
export function campusLife(scene,cam,soft,cube,seed){
 const {sin,cos,PI,abs,sqrt,atan2}=Math,tw=2*PI,rand=()=>((seed=seed*16807%2147483647)/2147483647)
 const pick=a=>a[Math.floor(rand()*a.length)]
 const mat=new T.MeshLambertMaterial(),glow=new T.MeshBasicMaterial(),shade=soft.clone()
 shade.opacity=.8
 const bulb=new T.SphereGeometry(1,10,8),shaft=new T.CylinderGeometry(.82,1,1,9),drum=new T.CylinderGeometry(1,1,1,16),batches=[]
 function group(geom,n,m=mat){
  let o=new T.InstancedMesh(geom,m,n)
  o.frustumCulled=false;o.receiveShadow=m===mat;o.count=0
  o.instanceMatrix.setUsage(T.DynamicDrawUsage);scene.add(o);batches.push(o);return o
 }
 const beams=shade.clone();beams.blending=T.AdditiveBlending;beams.opacity=.48;beams.color.set(0xffe2a9)
 const lights=group(new T.PlaneGeometry(),320,beams)
 const ears=group(new T.ConeGeometry(1,1,8),18)
 const panel=group(new RoundedBoxGeometry(1,1,1,1,.116),620)
 const ell=group(bulb,8000),rect=group(cube,5000),tube=group(shaft,4000),wheel=group(drum,2200),led=group(cube,1800,glow),ao=group(new T.PlaneGeometry(),800,shade)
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
 for(let i=0;i<17;i++){
  let x=180-i*23
  person(x,262.25,-PI/2,370,i*.17)
  if(i%3!==0)person(x+.24,263.19,-PI/2,370,i*.17)
  person(x-6,264.66,PI/2,370,i*.23)
 }
 for(let x of [-197,-161,-119,-48,4,37,91,137,170]){
  person(x-.41,267.1,PI,0,rand()*4,.16,true)
  if(x!==37)person(x+.45,267.1,PI,0,rand()*4,.16,true)
 }
 for(let i=0;i<16;i++){
  person(-279+rand()*29,262+i*2.3,rand()*tw,0,rand()*6,.18)
  person(-191+i*24,311+rand()*2,i%2?PI/2:-PI/2,388,rand()*4,.16)
  person(i%2?57.5:70.5,260+i*3.4+rand()*.83,i%2?0:PI,55,rand()*3,.18)
  person(i%2?165.05:165.8,-163+i*11,i%2?0:PI,236,rand()*5,.1)
  person(i%2?-162.05:-162.82,-168+i*11,i%2?0:PI,232,rand()*5,.1)
 }
 for(let i=0;i<10;i++)person(-12+rand()*21,-181+rand()*15,rand()*tw,0,rand()*5,.21)
 for(let i=0;i<36;i++)person(328.25+1.21*(i%2),-616+i*35,i%2?0:PI,1240,rand()*3,.19)
 for(let i=0;i<7;i++)person(279.11,199.74+i*1.73,PI/2+.4*sin(i),0,i*.5,.27)
 for(let i=0;i<14;i++){
  const k=i%2
  person(50.58+k*.75,-42+i*8.19,k?PI:0,112,i*.29,.068)
  person(77.41-k*.74,125+i*7.14,k?0:PI,101,i*.25,.068)
 }
 function human(p,t,light){
  let {x,z,angle:a,span:L,phase:k,y,sit,h,pace,coat,hair,skin,pants,bag}=p
  let dist=L?t*pace:0
  x+=dist*sin(a);z+=dist*cos(a)
  if(L&&abs(sin(a))>.9)x=((x+L*.5+6)%L+L)%L-L*.5-6
  if(L&&abs(sin(a))<.1){let b=L===112?-43:L===101?129:L===55?260:L===1240?-620:-167;z=((z-b)%L+L)%L+b}
  if(L===1240&&[-410,-179,42,383].some(c=>abs(z-c)<6))y=.15
  if(!at(x,y,z,a,h))return
  let u=L?tw*(t*pace/(1.38*h)+k):0,wig=sin(t*1.42+k*13)
  let hip=sit?.536/h:.916+(L?-.026*cos(u*2):.005*wig),lean=sit?.085:.025,twist=L?.05*sin(u):wig*.017
  shadow(0,sit?.18:0,.85,1.05)
  if(near&&cast.draw(p,x,y,z,a,h,t,light))return
  if(!near){ball(0,hip+.295,lean,.213,.356,.145,coat);ball(0,hip+.69,lean,.114,.156,.119,hair);if(!sit)box(0,.44,0,.251,.88,.195,pants);return}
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
   let f=sit?.466:L?(q<.5?.345-1.38*q:-.345*cos(tw*(q-.5))):.067*s
   let ay=sit?.098:.086+(L&&q>.5?.128*sin(tw*(q-.5))**2:0)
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
   link(.256*s,ey,ez,wx,wy,wz,.052,p.phone?coat:skin)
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
 function car(x,z,a,c,bus,night){
  if(!at(x,x>310?.117:x<270?.109:.104,z,a,1,2300))return
  let l=bus?10.2:4.51,w=bus?2.53:1.89
  shadow(0,0,w*1.68,l*1.24)
  shape(panel,0,.685,0,w,.806,l,c)
  shape(panel,0,.352,0,w+.016,.151,l-.032,0x30373c)
  if(near)for(let j of [-1,1])box(0,.594,j*l*.5,w*.92,.032,.027,0x86929a)
  if(bus){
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
   shape(panel,0,1.248,-.15,1.71,.6,2.13,0x34505e)
   shape(panel,0,1.55,-.15,1.66,.11,2.19,c)
   for(let s of [-1,1]){
    box(0,1.283,-.15+s*1.361,1.69,.116,.87,0x486571,s*.68)
    box(s*.858,1.293,-.144,.067,.54,.126,0x1b252a)
    box(s*.996,1.1,.831,.186,.113,.251,c)
   }
   box(0,.62,2.263,.96,.32,.047,0x192632)
   box(0,.372,2.274,w*.93,.055,.056,0xa2a1a1)
   box(0,.79,-2.267,w*.94,.036,.042,0x7f1a17)
   for(let j of [-1,1])for(let v of [-1,1]){
    box(.84*j,1.282,-.15+v*1.36,.076,.139,.87,c,v*.68)
    box(.95*j,.921,.76*v,.021,.047,.232,0x7e858a)
   }
  }
  for(let s of [-1,1]){
   if(night)shape(lights,s*w*.3,.049,l/2+2.48,2.6,7.1,1,0xffffff,-PI/2)
   shape(led,s*w*.328,.82,l/2+.018,w*.24,.168,.055,night?0xfffae2:0xb3c2c5)
   shape(led,s*w*.361,.84,-l/2-.018,w*.21,.18,.052,0xe53721)
   box(0,.46,s*(l/2+.052),.414,.134,.024,0x246593)
   for(let j of [-1,1]){
    let r=bus?.48:.34
    shape(wheel,s*w*.485,r,l*.31*j,r,.244,r,0x222326,0,0,PI/2)
    shape(wheel,s*(w*.485+.127),r,l*.31*j,r*.61,.032,r*.61,0xa8adb0,0,0,PI/2)
   }
  }
 }
 return (t,light)=>{
  beams.opacity=light===2?.52:.18;for(let o of batches)o.count=0
  cast.begin();for(let p of people)human(p,t,light)
  birds(t)
  for(let i=0;i<84;i++){
   let s=i%2?1:-1
   const outer=i%4>=2,slot=Math.floor(i/4),bus=outer&&slot%5===1
   const z=s*((slot*72+(outer?34:0)+sin(i*3.86)*13+t*(outer?10.4:13.2))%1512-756)
   car(292-s*(outer?8.09:3.49),z,s>0?0:PI,bus?0x277970:colors[i%7],bus,light)
  }
  for(let i=0;i<20;i++){
   const s=i%2?1:-1,z=s*((Math.floor(i/2)*140+sin(i)*32+t*6.7)%1400-700)-50
   car(317-s*1.8,z,s>0?0:PI,colors[(i+2)%7],false,light)
  }
  for(let i=0;i<18;i++)if(i%5===0||i%7===1||i===16)car(249.95,265.05+i*2.7,PI/2,colors[(i*3)%7],false,light)
  for(let i of [0,2,3,5,6,9,11,12,15,16,17])car(266.06,265.05+i*2.7,-PI/2,colors[(i+2)%7],false,light)
  car(280.85,206,0,0x408888,true,light)
  for(let o of batches)if(o.count){
   for(let attribute of [o.instanceMatrix,o.instanceColor]){
    attribute.clearUpdateRanges()
    attribute.addUpdateRange(0,o.count*attribute.itemSize)
    attribute.needsUpdate=true
   }
  }
 }
}
