import * as T from 'three'
import {park,scene,group,batch,block,ball,beam,cyl,mat,mesh,Surface,stone,limestone,masonry,tile,wallTexture,glow,eachLine,pi,tau,lerp,rand,lite} from './world.js'
const red=0x9e3022,wood=0x593830,ochre=0xc37d39,gold=0xe2af63,slate=0x34424a,ivory=0xd6c9ac
const lantern=new T.MeshBasicMaterial({color:0xff8e42})
lantern.name='eave-lantern'
const town=group(scene)
function label(parent,text,x,y,z,w,h,color='#e5c37a'){
 const c=document.createElement('canvas');c.width=768;c.height=192
 const a=c.getContext('2d');a.fillStyle=color
 a.font='bold 155px KaiTi, STKaiti, serif';a.textAlign='center';a.textBaseline='middle';a.fillText(text,384,102,746)
 const tex=new T.CanvasTexture(c);tex.colorSpace=T.SRGBColorSpace
 mesh(parent,new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:tex,transparent:true}),x,y,z)
}
// Curved hip rafters. Ridges rise toward the corners and meet at the finial.
function roof(parent,y,r,h,n=6,top=.07){
 const surface=new Surface(),step=tau/n
 function point(i,f,t){
  const k=i*step+pi/n,b=k+step
  const s=r*lerp(1,top,t)
  return [s*lerp(Math.sin(k),Math.sin(b),f),y+h*(t**1.62+.27*Math.abs(2*f-1)**3*(1-t)**2),s*lerp(Math.cos(k),Math.cos(b),f)]
 }
 for(let i=0;i<n;i++){
  for(let j=0;j<12;j++){
   const f=j/12,g=(j+1)/12
   beam(parent,slate,point(i,f,0),point(i,g,0),.21)
   for(let k=0;k<6;k++){
    const t=k/6,u=(k+1)/6
    surface.quad(point(i,f,t),point(i,g,t),point(i,g,u),point(i,f,u),.55,.74)
    if(!j)beam(parent,0x66757a,point(i,0,t),point(i,0,u),.17)
   }
  }
  const [x,b,z]=point(i,0,0)
  beam(parent,slate,[x,b,z],[x*1.055,b+.38,z*1.055],.18)
 }
 surface.draw(tile,parent)
}
function pavilion(x,z,scale=1,turn=0,base=1.6){
 const g=group(town,x,base,z,turn)
 g.scale.setScalar(scale)
 for(let i=0;i<3;i++)cyl(g,i===2?ivory:0x8b8a7e,0,.12+i*.23,0,10-i*.5,.24)
 for(let i=0;i<6;i++){
  const a=i*pi/3+pi/6,u=3.6*Math.sin(a),v=3.6*Math.cos(a)
  cyl(g,red,u,2.65,v,.32,4.15)
  cyl(g,0x91877a,u,.86,v,.55,.47)
  for(let j=0;j<3;j++)block(g,j===1?gold:wood,u,4.22+j*.17,v,.61+j*.17,.16,.58+j*.19,a)
  const f=group(g,0,0,0,i*pi/3)
  block(f,red,0,4.58,3.12,3.81,.44,.35)
  block(f,gold,0,4.53,3.33,3.54,.053,.025)
  for(let s of [-1,1])beam(f,red,[s*1.72,3.48,3.11],[s*.71,4.46,3.11],.16)
  if(i%3){
   block(f,wood,0,1.13,3.2,3.61,.14,.59)
   block(f,red,0,1.69,3.42,3.61,.13,.15)
   for(let k=-3;k<=3;k++)block(f,red,k*.45,1.39,3.37,.08,.61,.09)
  }
  cyl(g,wood,u*1.19,4.72,v*1.19,.035,1)
  ball(g,0xd54522,u*1.19,4.07,v*1.19,.56,.73,.56)
  cyl(g,glow,u*1.19,3.72,v*1.19,.24,.12)
  cyl(g,red,u*1.19,3.49,v*1.19,.065,.38)
 }
 roof(g,4.78,5.63,2.86)
 cyl(g,gold,0,7.75,0,.31,.82);ball(g,gold,0,8.16,0,.42,.5,.42)
}
// Four-sided double eaves. Interlocking brackets follow both floors.
function squarePavilion(x,z,a,size){
 const g=group(town,x,1.6,z,a)
 g.scale.setScalar(size)
 for(let i=0;i<4;i++)block(g,limestone,0,.12+i*.2,0,11.2-i*.5,.22,11.2-i*.5)
 for(let i=0;i<4;i++){
  const f=group(g,0,0,0,i*pi/2)
  for(const [r,y,d] of [[3.69,.8,4.92],[2.81,7.24,2.32]]){
   const top=y+d
   cyl(f,red,r,y+d/2,r,.39,d)
   cyl(f,0x98897a,r,y+.21,r,.64,.43)
   for(const t of [.43,.57,d-1.05,d-.96])cyl(f,gold,r,y+t,r,.41,.055)
   block(f,red,0,top-.38,r,2*r+.36,.58,.46)
   for(const k of [-1,1]){
    block(f,ochre,0,top-.38+.22*k,r+.238,2*r,.055,.038)
    beam(f,wood,[k*r,top-1.5,r],[k*(r-1.35),top-.38,r],.24)
    for(let j=0;j<3;j++)block(f,j===1?0x305954:red,k*r,top-.6+.23*j,r,.65+j*.43,.2,.68+j*.51)
    for(let j=0;j<5;j++)beam(f,wood,[k*(r-.67*j),top-.13,r],[k*(r-.67*j)*1.4,top+.18,r*1.48],.14)
   }
   for(let j=-9;j<=9;j++)block(f,0x1e4846,j*r/10,top-.35,r+.27,.095,.25,.056)
  }
  for(const k of [-1,1]){
   const w=i%2?1.78:1.12,c=3.67-w
   block(f,wood,k*c,1.24,3.72,2*w,.17,.54)
   for(let j=0;j<=6;j++)block(f,red,k*(3.63-2*w*j/6),1.55,3.9,.11,.91,.1)
   for(const y of [1.47,1.87,2.04])block(f,red,k*c,y,3.9,w*2,.11,.13)
  }
  block(f,0x372821,0,8.12,2.72,5.6,2.1,.18)
  for(let k=-8;k<=8;k++)block(f,red,k*.303,8.16,2.84,.09,1.37,.11)
  for(let j=-1;j<=1;j++)block(f,red,0,8.16+j*.57,2.85,5.36,.12,.12)
  cyl(f,wood,4.35,5.72,4.35,.05,1.44)
  ball(f,lantern,4.35,4.57,4.35,.64,.92,.64)
  for(const y of [4.16,4.99])cyl(f,gold,4.35,y,4.35,.35,.15)
  cyl(f,red,4.35,3.91,4.35,.094,.46)
  block(f,wood,0,4.91,3.98,2.62,.87,.13)
  label(f,size===1?'闻 鸡 亭':'藏 春 亭',0,4.94,4.06,2.24,.67)
 }
 roof(g,5.85,8.2,2.4,4,.48)
 roof(g,9.53,6.18,3.44,4)
 cyl(g,ochre,0,13.21,0,.39,.91)
 for(let k=0;k<3;k++)ball(g,gold,0,13.1+.35*k,0,.84-.21*k,.45,.84-.21*k)
}
squarePavilion(-636,-908,.34,1)
squarePavilion(-670,-152,.23,.82)
pavilion(-560,-424,1.13)
pavilion(-58,-654,1.3)
pavilion(-219,220,1.25)
pavilion(627,1054,2,0,49)
function pagoda(x,z,ground){
 const g=group(town,x,ground,z)
 cyl(g,stone,0,.6,0,17,1.3)
 for(let i=0;i<7;i++){
  const y=i*5.64+1.24,r=6.35-i*.43
  for(let j=0;j<8;j++){
   const f=group(g,0,y,0,j*pi/4)
   const w=.83*r
   block(f,0xe6ab58,0,2.72,r-.24,w+.02,5.5,.5)
   block(f,red,-w*.49,2.65,r,.33,5.3,.43)
   block(f,wood,0,2.35,r+.09,w*.6,3.44,.18)
   for(let k=-2;k<=2;k++)block(f,k===0?glow:ochre,k*w*.1,2.53,r+.2,w*.057,2.8,.07)
   block(f,red,0,.15,r+.31,w*1.24,.22,1.7)
   block(f,wood,0,1.08,r+1.09,w*1.23,.12,.11)
   for(let k=-4;k<=4;k++)block(f,red,k*w*.143,.57,r+1.09,.11,1,.11)
  }
  roof(g,y+4.24,r+3.05,i===6?4.29:2,8,i===6?.07:.58)
 }
 cyl(g,gold,0,47,0,.54,9)
 for(let k=0;k<8;k++)ball(g,gold,0,44+k*.76,0,2.15-k*.19,.74,2.15-k*.19)
}
pagoda(-405,1020,28)
for(let [x,z,y] of [[-458,1002,21],[-390,983,19],[-441,1058,15],[-362,1038,17],[-555,-777,1.6]]){
 const g=group(town,x,y,z,.24)
 block(g,0xca8a3a,0,-3,0,20,22,16)
 for(let side of [-1,1])for(let i=-4;i<=4;i++){
  block(g,red,i*2.2,4,side*8.2,.29,8,.4)
  block(g,wood,i*2.2,4,side*8.09,1.82,6,.1)
  block(g,glow,i*2.2,5,side*8.17,1.36,2,.1)
 }
 for(let j=-4;j<=4;j++)block(g,red,2.28*j,4,8.16,.45,8,.6)
 g.scale.x=1.3
 roof(g,8,15.3,5,4,.1)
}
const wall=new Surface(),wallTop=new Surface()
for(const line of park.walls)eachLine(line,(x,z,u,v,len,a)=>{
 const dx=5*Math.sin(a),dz=5*Math.cos(a)
 if(x===-1187.5)return
 let trimStart=x===-1184.7?2:0,trimEnd=u===-1187.5?16:0
 if(trimStart+trimEnd>=len)return
 x+=trimStart*Math.cos(a);z-=trimStart*Math.sin(a)
 u-=trimEnd*Math.cos(a);v+=trimEnd*Math.sin(a)
 const L=len-trimStart-trimEnd
 for(let s of [-1,1]){
  const p=x+dx*s,q=z+dz*s,b=u+dx*s,c=v+dz*s
  wall.quad([p,0,q],[b,0,c],[b,15.6,c],[p,15.6,q],L,15)
  if(s===1)for(let i=0;i<L;i+=3.25)block(town,0x555754,p+i*Math.cos(a),16.12,q-i*Math.sin(a),2,1.1,.77,a)
 }
 wallTop.quad([x-dx,15.6,z-dz],[u-dx,15.6,v-dz],[u+dx,15.6,v+dz],[x+dx,15.6,z+dz],L,10)
})
wall.draw(masonry);wallTop.draw(stone)
// Triple vaulted Xuanwu Gate, facing the causeway to Huanzhou.
const gate=group(town,-1187.5,1.6,-15,pi/2+.196)
const gateGeo=new Surface()
for(let i=-1;i<=1;i++){
 const cx=i*12,r=i===0?4:3.4,h=i===0?5.4:4.45
 for(let side of [-1,1]){
  const z=side*6
  for(let s of [-1,1])gateGeo.quad([cx+s*r,0,z],[cx+s*6,0,z],[cx+s*6,14,z],[cx+s*r,14,z],6-r,14)
  for(let k=0;k<24;k++){
   const a=k*pi/24,b=(k+1)*pi/24,x=cx+Math.cos(a)*r,y=h+r*Math.sin(a),u=cx+Math.cos(b)*r,v=h+r*Math.sin(b)
   gateGeo.quad([x,y,z],[u,v,z],[u,14,z],[x,14,z],Math.abs(x-u),14-y)
   beam(gate,0xbcb4a3,[x,y,z],[u,v,z],.59)
   if(!side||k%2===0)beam(gate,0x847665,[x,y,z],[x+(x-cx)*.084,y+(y-h)*.084,z],.093)
   if(side===1)gateGeo.quad([x,y,-6],[x,y,6],[u,v,6],[u,v,-6],12,.48)
  }
 }
 for(let s of [-1,1]){
  block(gate,0x504c47,cx+s*(r+.13),h*.5,0,.27,h,12)
  block(gate,0xa7a193,cx+s*r,h*.5,6,.5,h,.5)
 }
}
for(let i=0;i<gateGeo.points.length;i+=3){
 if(Math.abs(gateGeo.points[i+2])===6){
  gateGeo.tex[i/3*2]=gateGeo.points[i];gateGeo.tex[i/3*2+1]=gateGeo.points[i+1]
 }
}
gateGeo.draw(masonry,gate)
for(let bay=-1;bay<=1;bay++){
 const x=bay*12,h=bay?4.45:5.4,r=bay?3.4:4
 block(gate,wood,x,h,5.37,r*2,.35,.33)
 for(let k=0;k<=18;k++){
  const a=pi*k/18
  beam(gate,wood,[x,h,5.33],[x+r*Math.cos(a),h+r*Math.sin(a),5.33],.092)
 }
}
for(let s of [-1,1]){
 block(gate,0x79241b,s*2,2.74,5.15,3.96,5.46,.43)
 for(let i=0;i<8;i++){
  block(gate,0x91392b,s*(.24+.49*i),2.74,5.38,.466,5.34,.052)
  for(let j=0;j<9;j++)ball(gate,ochre,s*(.24+.49*i),.55+.54*j,5.44,.114,.114,.08)
 }
 ball(gate,gold,s*.49,2.32,5.45,.36,.4,.13)
 block(gate,limestone,0,14.02,s*5.54,38,.72,1)
 block(gate,red,0,17.93,s*4.1,37,.42,.56)
 block(gate,ochre,0,15.55,s*5.82,37,.12,.11)
 for(let j=-18;j<=18;j++)block(gate,ivory,j,14.94,5.82*s,.112,1.16,.115)
 for(let k=-7;k<=7;k++){
  const x=k*2.54
  cyl(gate,red,x,16.05,s*4.33,.33,4.1)
  block(gate,wood,x,17.75,s*4.31,.99,.42,.94)
  for(let j=1;j<7;j++)if(k<7)block(gate,0x693328,x+j*.36,16.18,s*3.93,.085,3.26,.13)
 }
 for(let j=0;j<3;j++)block(gate,red,0,15+j*1.07,s*3.99,36,.16,.14)
 const f=group(gate,s*10.18,0,0)
 block(f,wood,0,20,0,6.6,3.9,6.6)
 for(let k=0;k<4;k++){
  const t=group(f,0,0,0,k*pi/2)
  block(t,red,0,21.51,3.4,7.6,.57,.58)
  for(let i=-4;i<=4;i++)block(t,i%4?ochre:red,.82*i,20.9,3.41,.15,1.6,.23)
 }
 roof(f,21.63,7.54,3.07,4,.12)
 cyl(f,gold,0,25,0,.46,.89)
}
block(gate,0x322b28,0,15.94,0,36.25,4.13,7.75)
const galer=group(gate,0,0,0)
galer.scale.x=3.01
roof(galer,18.15,9.65,2.7,4,.12)
block(gate,0x36302a,0,11.77,6.07,6.68,2.14,.25)
label(gate,'玄 武 门',0,11.75,6.21,6.12,1.82)
const plaza=new Surface()
plaza.quad([-17,.17,-25],[17,.17,-25],[17,.17,42],[-17,.17,42],34,67)
plaza.draw(stone,gate)
for(const side of [-1,1]){
 for(let k=0;k<=5;k++){
  const x=side*15,z=9+k*6
  block(gate,0x77756c,x,.44,z,1.44,.64,1.44)
  cyl(gate,wood,x,2.7,z,.18,4.4)
  block(gate,glow,x,4.66,z,.59,1.22,.59)
  block(gate,slate,x,5.31,z,.93,.13,.93)
  for(let i of [-1,1])for(let j of [-1,1])block(gate,wood,x+i*.3,4.7,z+j*.3,.064,1.28,.064)
 }
}

const tower=group(town,-1635,1.6,1074,.47)
for(let [x,z,w,d,h] of [[0,0,55,56,319],[19,6,36,41,358],[-21,-15,31,51,249]]){
 block(tower,0x344959,x,h/2,z,w,h,d)
 for(let y=6;y<h;y+=4)block(tower,y%16===2?0x607c8a:0x486372,x,y,z,w+.7,1,d+.7)
 for(let i=-2;i<=2;i++)block(tower,0x9caaa9,x+w*.2*i,h*.5,z+d/2,.63,h,.72)
}
cyl(tower,0x556572,14,398,5,3,104)
ball(tower,glow,14,450,5,3,3,3)
const station=group(town,-338,1.6,-1776,-.523)
block(station,0x375369,0,15,0,280,30,74)
for(let i=-20;i<=20;i++){
 const x=i*6.94
 block(station,ivory,x,15,39,.96,30,4)
 for(let j=0;j<4&&i<20;j++)block(station,0x7b929a,x+1.73*j,15,37.3,.14,29,.46)
 if(i%2===0)for(let s of [-1,1])beam(station,ivory,[x,10,40],[x+s*5.9,29,48],.76)
}
for(let i=0;i<8;i++)block(station,0x8c9fa6,0,2+i*3.5,37.4,280,.31,.39)
for(let i=-2;i<=2;i++)block(station,0xaab9c3,i*56,31.3-Math.abs(i)*.54,0,56.1,2.82,99)
block(station,0x84979d,0,9.6,45,284,1.2,23)
label(station,'南 京 站',0,37.1,49.6,41,10.2,'#ed3428')
export const paths=[]
for(const [line,width,name] of park.bridges){
 const plank=name==='栈道',span=Math.hypot(line.at(-1)[0]-line[0][0],line.at(-1)[1]-line[0][1])
 const fang=name==='芳桥',widthDeck=plank?3.7:fang?9:span>152?12:width
 const rise=plank||line.length>2?0:Math.min(2.4,span*.046)
 const deck=t=>1.73+4*rise*t*(1-t)
 if(line.length===2)paths.push({line,deck,span,width:widthDeck})
 eachLine(line,(x,z,u,v,len,a)=>{
  const g=group(town,x,0,z,a)
  const n=Math.ceil(len/2.4),l=len/n
  const stones=new Surface()
  for(let i=0;i<n;i++){
   const y=deck(i/n),next=deck((i+1)/n),mid=(y+next)/2
   const part=block(g,plank?wood:0xc3bdad,(i+.5)*l,mid-.41,0,l+.09,.82,widthDeck)
   part.rotation.z=Math.atan2(next-y,l)
   if(!plank){
    const w=widthDeck/2
    stones.quad([i*l,y+.045,-w],[(i+1)*l,next+.045,-w],[(i+1)*l,next+.045,w],[i*l,y+.045,w],l,widthDeck)
    block(g,0x8e8476,i*l,y+.053,0,.022,.013,widthDeck)
   }
   if(!fang&&i%4===0)block(g,0x827c71,i*l,y*.49,0,1.09,y-.15,widthDeck*.91)
   for(const s of [-1,1]){
    const b=s*(widthDeck/2-.16),color=plank?wood:ivory
    block(g,color,i*l,y+.51,b,.25,1.19,.25)
    ball(g,color,i*l,y+1.19,b,.32,.33,.32)
    for(let k of [.36,.99]){
     const rail=block(g,color,(i+.5)*l,mid+k,b,l+.04,.14,.15)
     rail.rotation.z=part.rotation.z
    }
    if(!plank){
     for(let j=1;j<4;j++)block(g,color,(i+j*.25)*l,lerp(y,next,j*.25)+.7,b,.103,.66,.11)
     block(g,color,i*l,y+1.05,b,.35,.085,.35)
    }
    if(i%6===0&&!plank&&!fang){
     cyl(g,wood,i*l,y+1.85,b,.12,2.18)
     block(g,glow,i*l,y+2.94,b,.42,.65,.42)
     block(g,slate,i*l,y+3.31,b,.63,.13,.63)
     block(g,wood,i*l,y+2.58,b,.49,.08,.49)
     for(let j of [-1,1])for(let k of [-1,1])block(g,wood,i*l+j*.21,y+2.94,b+k*.21,.044,.66,.044)
     ball(g,gold,i*l,y+3.43,b,.13,.19,.13)
    }
   }
  }
  if(fang){
   const arch=t=>-.42+3.37*(1-(2*t-1)**2)
   const offset=6,L=len-2*offset
   for(const end of [0,len])block(g,limestone,end?len-3:3,.57,0,6,2,widthDeck-.16)
   for(let j=0;j<48;j++){
    const x=offset+L*j/48,u=x+L/48,h=arch(j/48),v=arch((j+1)/48)
    const rim=block(g,ivory,(x+u)/2,(h+v)/2,0,Math.hypot(u-x,v-h)+.04,.52,widthDeck-.33)
    rim.rotation.z=Math.atan2(v-h,u-x)
    if(j%3===0)for(let s of [-1,1]){
     const d=deck(x/len)-h-.73
     block(g,ivory,x,h+d*.5,s*(widthDeck*.5-.46),.56,d,.53)
    }
   }
  }
  if(stones.points.length)stones.draw(stone,g)
 })
}
batch(town)
town.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true})
