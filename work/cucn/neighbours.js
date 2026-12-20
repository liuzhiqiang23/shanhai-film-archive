import {streets,axisZ} from './traffic.js'
import * as T from 'three'

// Local shop fronts are aligned to each street. Leave a continuous, clear
// walking strip between the kerb furniture and the building line.
export function neighbourhoods({box,add,local,tree,sign,pool,ao,pole,white,paving,glass,paneDark,masonry,lit,crown,leafy,cream,hip,lantern}){
 const {PI,sin,cos,abs}=Math,steel=0x2d4347,paint=0xf3edda
 const wheel=new T.TorusGeometry(.32,.032,5,20)
 const facades=[0x9e4e36,0xeee2c9,0xb15c39,0xe7ded0,0x8f9996,0xd79660]
 const colors=[0x35665b,0x823331,0xca7343,0x406274,0xb68343]
 const stores=[['花舍','山岚茶室','松间画坊'],['晨光面包房','林下手作','青禾小馆'],['艺文书局','胶片冲印','放映厅'],['南苑集市','雨巷咖啡','拾光照相馆']]
 const palettes=[0xefaf42,0x30a7a4,0xd66543]
 for(const [id,st] of streets.entries()){
  const slope=(st.end-st.z)/191,a=-Math.atan(slope),c=cos(a),s=sin(a)
  const at=(x,y=0)=>[x+s*y,axisZ(st,x)+c*y]
  const B=(x,h,z,w,d,l,col,mat=white,tilt=0)=>{
   let [u,v]=at(x,z);box(u,h,v,w,d,l,col,a,mat,tilt)
  }
  const {cross:X,w}=st
  for(let k=-5;k<=5;k++)B(X,.128,k*(w-.88)/10,4.02,.025,.49,paint)
  for(let side of [-1,1]){
   B(X-3.09*side,.132,side*w/4,.36,.027,w*.43,paint)
   const y=side*(w/2+13.66)/2
   B(455.6,.034,y,181.9/c,.24,13.66-w/2,0xcec6b7,paving)
   B(455.6,.158,side*9.41,181.9/c,.022,.28,0xd2ad6e)
   for(let x=366;x<545;x+=2.4){
    if(abs(x-X)>3.6)B(x,.144,side*(w/2+.08),2.37/c,.096,.22,0x989991)
    if(abs(x-X)>3&&x%4<2)B(x,.155,y,.018,.008,13.6-w/2,0xa59e90)
   }
   // Painted approach, low concrete beds and shielded lamps
   for(let x=371+(side>0?4:0);x<544;x+=19){
    if(abs(x-X)<7.4||id<=1&&abs(x-453)<9)continue
    let [u,v]=at(x,side*(w/2+.67))
    pole(u,3.96,v,.088,7.63,steel);pole(u,.53,v,.177,.76,steel)
    B(x,7.78,side*(w/2-.35),.143,.16,2.26,steel)
    B(x,7.68,side*(w/2-1.32),.53,.13,1.34,steel)
    B(x,7.59,side*(w/2-1.32),.44,.087,1.19,cream,lit)
    pool(u,v-side*3.2,12,14,.24)
    B(x,4.87,side*(w/2+1.25),.087,1.61,.79,colors[(x+id)%5])
    B(x,5.74,side*(w/2+1.23),.12,.082,1.1,steel)
    B(x,4.03,side*(w/2+1.23),.12,.082,1.1,steel)
    let j=x+3.4
    B(j,.35,side*10.76,4,.43,1.89,0x989387)
    B(j,.568,side*10.76,3.79,.045,1.62,0x695240)
    let [tx,tz]=at(j,side*10.76)
    tree(tx,tz,6.4+1.37*cos(x),.55,true,id===3&&x%2?0xb97f37:undefined)
    for(let k=-4;k<=4;k++){
     let [u,v]=at(j+k*.39,side*10.76)
     add(crown,leafy,k%3?0x657f46:0x8ea453,u,.741,v,.38,.34,.75,a)
     if(k%3)add(crown,white,id%2?0xffc775:0xe89879,u,1.04,v,.15,.12,.39,a)
    }
    if(x%2&&abs(x+6-X)>3)B(x+6,.608,side*10.73,.67,.116,1.78,0xb0714f)
    if(x%2&&abs(x+6-X)>3)for(let k of [-1,1])B(x+6,.377,side*10.73+k*.67,.49,.44,.094,steel)
   }
   const [pu,pv]=at(X+side*3.7,side*(w/2+.76))
   pole(pu,1.9,pv,.066,3.5,steel)
   B(X+side*3.7,3.42,side*(w/2+.76),.09,.9,.88,0x28658b)
   for(let i=-2;i<=2;i++)B(X+side*3.7,3.31+i*.082,side*(w/2+.76),.12,.089,.41-.116*i,paint)
   if(side<0){
    const [u,v]=at(380,-10.73)
    pole(u,1.95,v,.067,3.72,steel)
    B(380,3.48,-10.73,4.18,.93,.126,0x285a71)
    sign(st.label,u+s*.09,3.48,v+c*.09,3.55,.86,a,'#fffdf0')
   }
   // A row of bicycle racks and docked shared bicycles
   const rack=X+(X<430?12:-15)
   for(let k=0;k<5;k++){
    const x=rack+k*1.45,[u,v]=at(x,side*11.85)
    const bike=local(u,v,a+side*1.16),color=palettes[k%3]
    for(let b of [-1,1]){
     add(wheel,white,0x283239,u+b*.53*cos(a+side*1.16),.514,v-b*.53*sin(a+side*1.16),1,1,1,a+side*1.16)
     for(let i=0;i<4;i++)bike(.53*b,.515,0,.599,.013,.014,0xa39f90,white,0,0,i*PI/4)
    }
    bike(-.258,.58,0,.606,.077,.074,color,white,0,0,.21)
    bike(.15,.76,0,.64,.078,.067,color,white,0,0,.52)
    bike(-.107,.849,0,.081,.61,.071,steel,white,0,0,.19)
    bike(.463,.866,0,.068,.738,.072,steel,white,0,0,.16)
    bike(.407,1.216,0,.056,.054,.56,steel);bike(-.163,1.15,0,.295,.076,.176,steel)
    bike(.632,1.023,0,.296,.181,.359,color)
   }
   // Keep the park edge and the northern footpath open.
   if(id===0||id===1&&side<0)continue
   for(let k=0;k<7;k++){
    const x=380+k*24.55,front=13.55+(k%3)*.55,depth=id===2&&side<0?9:12
    const [u,v]=at(x,side*front),angle=a+(side===1?PI:0),F=local(u,v,angle)
    const h=5+3.35*((k+id+(side+1))%3+1),hue=facades[(k+2*id+(side+1))%facades.length]
    const brick=(k+id)%3===0
    F(0,h/2-.044,-depth/2,23.85,h+.096,depth,hue,brick?masonry:white)
    F(0,h+.254,-depth/2,24.27,.52,depth+.54,0xe6e3d7)
    if(id===1||k%4===1){
     const [U,V]=at(x,side*(front+depth/2))
     hip(U,V,24.16,depth+.42,h+.56,a,0x535863,1.96)
    }else{
     F(0,h+.54,-depth/2,23.26,.13,depth-.53,0x747670)
     F(4,h+1.45,-depth*.62,6.28,1.76,depth*.51,0xaaa69c)
     for(let b=0;b<3;b++)F(-7+b*2.2,h+.91,-3,1.52,.63,1.46,0xc6c5bd)
    }
    for(let q=0;q<=3;q++)F(-11.62+q*7.74,2.44,.214,.44,4.66,.55,0x918773)
    for(let n=0;n<3;n++){
     let v0=(n-1)*7.74,accent=colors[(id*4+k+n)%5]
     F(v0,2.023,.031,7.25,3.66,.104,0x638396,n===2?paneDark:glass)
     F(v0,4.41,.32,7.57,.91,.87,accent)
     F(v0,3.98,.823,7.31,.075,.32,cream,lit)
     for(let b of [-1,1]){
      F(v0+b*.94,1.784,.158,.071,3.16,.088,steel)
      F(v0+b*.142,1.42,.232,.05,.733,.064,0xc8995c)
      F(v0+b*2.61,1.78,.144,.044,3.44,.082,steel)
     }
     F(v0,3.32,.145,7.23,.076,.066,steel)
     F(v0,1.743,.159,.057,3.24,.064,steel)
     if((n+k)%3===0){
      F(v0,3.581,1.04,7.25,.134,2.23,accent,white,0,.205)
      F(v0,3.27,2.09,7.32,.27,.122,accent)
      for(let i=-3;i<=3;i++)F(v0+i*1.031,3.613,1.056,.5,.136,2.26,cream,white,0,.205)
      for(let i=-3;i<=3;i++)F(v0+i*1.031,3.279,2.093,.5,.275,.141,cream)
     }
    }
    for(let H=6.62;H<h-.55;H+=3.35){
     F(0,H-1.26,.29,23.82,.189,.85,cream)
     for(let j=-3;j<=3;j++){
      F(j*3.31,H,.082,2.46,2.12,.142,0x78909b,(j+k+id)%3?paneDark:glass)
      F(j*3.31,H,.172,.067,2.16,.092,steel)
      if(k%3===2){
       F(j*3.31,H-.54,.82,2.72,.055,.054,steel)
       for(let b=-2;b<=2;b++)F(j*3.31+b*.62,H-.87,.82,.038,.686,.041,steel)
      }
     }
    }
    if(k%2===1||abs(x-X)<30){
     const [U,V]=at(x,side*(front-.79))
     sign(stores[id][k%3],U,4.41,V,6.84,.87,angle,'#fff3d7')
     pool(U,V-side*2.4,12,8,.21)
    }
    ao(u,v,32,15,a,.177)
   }
  }
 }
}
