import {signals,stopLine,streets} from './traffic.js'
// Street section in local metres. The west pavement serves the campus gates;
// the parallel lane and east pavement belong to the commercial blocks.
export function avenue({add,box,pole,line,tree,sign,pool,ao,asphalt,paving,masonry,cityMat,paneDark,glass,lit,white,leafy,crown,lantern,trim,cream,slate}){
 const {abs,PI,max,min,round}=Math
 const east=signals.filter(j=>!j.gate).map(j=>[j.z,j.r])
 const west=[[-780,8],[-409.7,4.5],[-179.5,3.6],[258,3.6],[318,3.6],[680,10]]
 const junctions=[[-2040,9],[-1330,7],...east,[258,4.5],[318,4.5],[1160,7],[1580,7],[2020,8]]
 const stops=[207,352],bays=stops.map(z=>[z,12])
 const open=(z,cuts,margin)=>cuts.every(([mid,r])=>abs(z-mid)>r+margin)
 function spans(lo,hi,cuts,margin,fn){
  const sorted=cuts.map(([z,r])=>[z-r-margin,z+r+margin]).sort((a,b)=>a[0]-b[0])
  for(const [a,b] of sorted){
   if(a>lo+.04&&lo<hi)fn(lo,min(a,hi))
   lo=max(lo,b)
  }
  if(lo<hi-.04)fn(lo,hi)
 }
 // Solid curbs bridge the difference between the campus and city ground levels.
 const slab=(x,X,z,Z,y,c,m)=>box((X+x)/2,(y-.13)/2,(z+Z)/2,X-x,y+.13,Z-z,c,0,m)
 const grey=0xbcb7ad,paint=0xf2eee1,steel=0x344953,ochre=0xeab750
 for(const [x,X,cuts] of [[277.9,281,[...west,...bays]],[303,307.5,east]]){
  spans(-1060,1060,cuts,.22,(a,b)=>slab(x,X,a,b,.16,grey,paving))
 }
 for(const [x,cuts] of [[278.9,west],[305.1,east]])for(const [z,r] of cuts){
  for(let v=-r+.75;v<r;v+=1.05)box(x,.15,z+v,3.14,.021,.45,paint)
 }
 // The median, lane dashes and edge lines all yield at intersections.
 spans(-1050,1050,junctions,7,(a,b)=>{
  slab(290.88,293.12,a,b,.31,0xb4a892,paving)
  box(292,.462,(a+b)/2,1.84,.4,b-a-.24,0x598049,0,leafy)
  for(let v=a+.96;v<b-.77;v+=1.53){
   const bloom=(v-a)%27<6
   add(crown,leafy,bloom?0xb55740:0x85a546,292,.67,v,.98,bloom?.31:.23,.99,v)
   if(bloom&&abs(v-177)<173)for(let i=0;i<10;i++){
    const r=.26+.5*(i%5)/4,theta=i*2.4+v
    add(crown,white,i%3?0xdd7045:0xffbc7c,292+r*Math.sin(theta),.67+.26*Math.sqrt(1-r*r),v+r*Math.cos(theta),.088,.08,.088,i)
   }
  }
 })
 for(const [a,b] of [[-2300,-1050],[1050,2300]])spans(a,b,junctions,4,(lo,hi)=>{
  for(const x of [291.8,292.2])box(x,.105,(lo+hi)/2,.16,.02,hi-lo,ochre)
 })
 for(const s of [-1,1]){
  const cuts=s===1?east:[...west,...bays]
  spans(-1050,1050,cuts,.4,(a,b)=>box(292+s*10.6,.108,(a+b)/2,.15,.021,b-a,paint))
  for(let z=-2248;z<2250;z+=6)if(open(z,junctions,7))
   box(292+5.86*s,.108,z,.15,.025,3,paint)
  for(let z=-1048;z<1050;z+=34){
   if(!open(z,cuts,4)||!open(z,junctions,12))continue
   const x=292+11.61*s
   pole(x,5.47,z,.112,10.94,steel);pole(x,.52,z,.25,1.04,slate)
   box(x-1.51*s,10.87,z,3.26,.137,.19,slate)
   box(x-3.16*s,10.8,z,1.38,.22,.52,steel)
   box(x-3.16*s,10.66,z,1.29,.085,.48,trim,0,lit)
   pool(x-4*s,z,14,20)
  }
 }
 // Signal lamp positions and stop lines are shared with the traffic controller.
 for(const j of signals){
  for(const s of [-1,1]){
   const v=j.cross+s*j.edge,x=292+s*11.71,mast=v+2.75*s
   if(!j.gate||s===1)for(let k=-10;k<=10;k++)box(292+k,.136,v,.5,.024,4.12,paint)
   box(292+s*5.92,.143,stopLine(j,s),9.38,.025,.38,paint)
   pole(x,3.46,mast,.121,6.92,steel)
   box(x-s*3.15,6.81,mast,6.43,.17,.152,steel)
   box(x-s*5.62,6.34,mast,1.86,.74,.33,0x192328)
   box(x-s*5.62,6.74,mast,.14,.18,.17,steel)
   if(j.gate){
    pole(292+s*13.18,1.53,v+s*1.99,.067,3.06,steel)
    box(292+s*13.18,2.61,v+s*1.99,.26,.97,.55,0x203639)
   }
   for(const d of [3.49,8.09]){
    const a=292+d*s,b=v+s*11
    if(s>0&&d>7&&(j.z===42||j.z===-410)){
     box(a,.129,b+1,.39,.023,3,paint)
     box(a+1,.129,b-.5,2.38,.023,.39,paint)
     for(let n of [-1,1])line(a+2.55,b-.5,a+1.31,b-.5+n*.75,.36,.13,.021,paint)
    }else{
     box(a,.129,b+s*.55,.39,.023,3.91,paint)
     for(const n of [-1,1])line(a,b-2.31*s,a+n*.82,b+.02*s,.39,.13,.021,paint)
    }
   }
  }
 }
 for(const [i,street] of streets.entries()){
  const z=street.z-street.w*.218,post=street.z-street.w/2-.96
  pole(334,2.72,post,.108,5.44,steel)
  box(334,5.32,(z+post)/2,.12,.16,z-post+.3,steel)
  box(334,4.9,z,.34,.71,1.84,0x1b2b30)
  box(332,.13,z,.32,.022,street.w/2-.62,paint)
  if(i%2){
   pole(312.5,2.72,street.z-13,.098,5.44,steel)
   box(313.85,5.32,street.z-13,2.92,.16,.12,steel)
   box(315.2,4.92,street.z-13,1.83,.66,.35,0x1b2b30)
   box(315.2,.154,stopLine(signals.find(j=>j.z===street.z),-1),3.28,.021,.29,paint)
  }
 }
 // The parked bus runs along x=280.85. Leave its door side clear of the curb.
 for(const z of stops){
  slab(279.39,282.4,z-12,z+12,.109,0x737a7b,asphalt)
  slab(274.2,279.39,z-12,z+12,.238,0xc7bba5,paving)
  slab(266,274.2,z-2,z+2,.163,grey,paving)
  for(const s of [-1,1]){
   box(280.89,.133,z+s*9.64,3.01,.026,.145,ochre)
   line(282.32,z+9.61*s,281.36,z+11.99*s,.12,.133,.032,ochre)
  }
  box(282.32,.134,z,.129,.028,19.3,ochre)
  box(279.06,.253,z,.34,.022,23.74,ochre)
  box(276.84,3.62,z,4.78,.23,16.46,steel)
  box(278.88,3.48,z,.15,.12,16.28,trim,0,lit)
  for(let i=-2;i<=2;i++){
   if(i) pole(275.17,1.86,z+i*3.61,.098,3.37,steel)
   if(i===-2||i===1)box(275.1,1.84,z+i*3.61+1.81,.13,2.73,3.41,0x70979c,0,paneDark)
   box(276.87,3.36,z+i*3.61,4.45,.28,.13,steel)
  }
  for(const s of [-1,1]){
   box(276,.728,z+s*3.53,.66,.114,3.27,0xa96541)
   for(const v of [2.15,4.92])box(276,.516,z+v*s,.43,.42,.14,steel)
  }
  box(279.14,3.22,z,.19,.72,16.46,0x1f655f)
  sign('南京传媒学院',279.25,3.21,z,6.17,.66,PI/2,'#fcf9ea')
  box(276.78,3.24,z+8.21,4.86,.77,.16,0x1f655f)
  sign('弘景大道',276.78,3.24,z+8.306,3.54,.67,0,'#fcf9ea')
  box(276.22,2.01,z-5.83,.12,2.15,2.43,0x22665d)
  sign('公交站',276.304,2.61,z-5.83,1.94,.6,PI/2,'#fdf5e8')
  for(let i=0;i<5;i++)box(276.3,2.13-i*.19,z-5.83,.042,.067,1.83,cream)
  pool(278,z,8,19,.29)
 }
 // Keep the crosswalks open through both verges and across the service lane.
 const crossings=[...east.flatMap(([z,r])=>[[z-r-3.61,2.2],[z+r+3.61,2.2]]),[249.89,2.2],[326.11,2.2]]
 spans(-780,680,east,.11,(a,b)=>{
  slab(307.5,313.42,a,b,.167,grey,paving)
  slab(313.42,320.58,a,b,.116,0x8c8b82,asphalt)
  slab(320.58,352.4,a,b,.185,0xc9c4b3,paving)
  slab(326.88,327.32,a,b,.198,0xd5ae64,paving)
  for(let z=a+5;z<b-3;z+=6)if(open(z,crossings,1.8))box(317,.135,z,.14,.02,2.9,paint)
 })
 for(const [z] of crossings)if(z>-780&&z<680){
  for(let x=314;x<=320;x++)box(x,.152,z,.49,.024,3.86,paint)
 }
 for(const [z,r] of east)if(z>=-780&&z<=680){
  for(let v=-r+.47;v<r;v+=1.06)box(328.9,.137,z+v,3.75,.02,.49,paint)
 }
 function planter(x,z,w,d,h,bloom){
  box(x,h/2,z,w,h,d,0xaca48f)
  box(x,h,z,w-.28,.24,d-.28,0x527047,0,leafy)
  const count=round(d/1.5)
  for(let i=0;i<count;i++){
   const v=z+d*((i+.5)/count-.5)
   add(crown,leafy,i%3===1?0x8ca558:0x608142,x,h+.26,v,w*.435,.52,1.08,i*.48)
   if(bloom)add(crown,leafy,bloom,x-.23*w,h+.62,v,.57,.22,.77,i*.21)
  }
 }
 const westClear=[...west,...bays,...crossings,[288,29],[-410,14],[-179,14]]
 for(let z=-1023;z<1030;z+=23)if(open(z,westClear,10)){
  tree(271,z,8.6+1.5*Math.sin(z*5),0,true)
  planter(275.5,z,2.47,13,.39,z%2?0xca6451:0)
 }
 for(let z=-758;z<675;z+=26)if(open(z,[...east,...crossings],9)){
  planter(310.5,z,3.52,15,.44,z%3?0xd49a45:0)
  if(z%3)tree(310.51,z,7.8+Math.cos(z),.6,true)
 }
 for(let z=-750;z<668;z+=28)if(open(z,[...east,...crossings],7)){
  planter(323.21,z,3.11,8,.51,z%3?0:0xda6853)
  const v=z+4.88
  pole(323.21,2.51,v,.092,4.83,steel)
  box(323.21,4.88,v,.57,.62,.57,trim,0,lit)
  box(323.21,5.23,v,.76,.14,.76,slate)
  pool(324,v,10,13)
  box(325.23,.68,z,.63,.11,3.18,0xad754c)
  box(324.96,.91,z,.1,.38,3.18,0xad754c)
  for(const s of [-1,1])box(325.18,.42,z+1.31*s,.41,.44,.11,steel)
 }
 // Short terraces, recessed patios and mixed-height shopfronts.
 const paintwork=[0x31635f,0xb55643,0xb59159,0x405c74,0x926249,0x577265]
 const walls=[0xf3e5c9,0xbf775a,0xd0c7b6,0xe5dac9,0xb46d50,0xe4e5da]
 const names=['山麓书房','茶舍','花铺','咖啡','印相馆','面包坊','果蔬','画室']
 let unit=0,shop=0
 spans(-668,658,east,11,(a,b)=>{
  const count=max(1,round((b-a)/42)),step=(b-a)/count
  for(let i=0;i<count;i++,unit++){
   const w=step-[6,10,4,14][unit%4],z=a+step*(i+.5)
   // Link each opening between shops to the residential walk behind it.
   if(i)slab(352.4,355.65,a+step*i-1.52,a+step*i+1.52,.103,grey,paving)
   const x=335.5+[.4,3,1.3,5,1][unit%5],d=351-x,h=[11.9,8.7,8.7,15.1,11.9][unit%5]
   const face=walls[unit%walls.length],brick=unit%3===1
   box(x+d/2,h/2,z,d,h,w,face,0,cityMat)
   box(x-.04,h*.5,z,.62,h,w+.22,face,0,brick?masonry:white)
   for(let y=4.91;y<h;y+=3.2)box(x-.43,y,z,.65,.21,w+.5,unit%2?cream:slate)
   box(x+d/2,h+.1,z,d+.8,.48,w+.75,0xf2e8d6)
   box(x+d/2,h+.38,z,d-.97,.19,w-1.69,0x8b938b)
   box(x+d*.65,h+1.12,z-w*.22,3.72,1.45,6.21,0xbcb5a2)
   box(x+d*.65,h+1.88,z-w*.22,4.03,.18,6.49,cream)
   ao(x+d/2,z,d*2.1,w*1.5,0,.206)
   const n=round(w/6.7),pitch=w/n
   for(let k=0;k<n;k++,shop++){
    const v=z-w/2+pitch*(k+.5),accent=paintwork[(shop+unit)%paintwork.length]
    box(x-.41,2.05,v,.18,3.77,pitch-.56,0x59778a,0,shop%4?glass:paneDark)
    for(let s of [-1,1])box(x-.54,1.99,v+s*1.01,.091,3.59,.087,steel)
    box(x-1.18,4.35,v,2.12,.71,pitch-.08,accent)
    for(let y=6.56,j=0;y<h-.98;y+=3.2,j++)for(const s of [-1,1])
     box(x-.395,y,v+s*pitch/4,.15,2.14,pitch*.388,0x638191,0,(shop+s+j)%3?paneDark:glass)
    if(shop%3===1)for(let j=-3;j<=3;j++)
     box(x-1.24,4.76,v+j*pitch/7,1.97,.09,pitch/7-.03,j%2?cream:accent)
    box(x-2.23,4.01,v,.108,.085,pitch-.22,trim,0,lit)
    if(shop%3===1)pool(x-3.2,v,9,12)
    if(k===0&&v>40&&v<380)sign(names[unit%8],x-2.265,4.35,v,4.45,.67,-PI/2,'#fff6dc')
    if(unit%3===0)box(x-.44,h/2+2.4,v-pitch/2,.37,h-4.61,.32,cream)
    if(shop%2&&v>10&&v<390){
     box(x-.53,2.69,v,.084,.114,2.14,steel)
     box(x-.59,1.33,v,.073,2.31,.07,steel)
     box(x-.74,1.3,v-.126,.064,.69,.056,ochre)
     planter(x-.93,v+pitch*.36,.94,1.32,.87,0xc06a55)
    }
   }
   if(unit%4===3){
    for(let j of [-1,1]){
     const v=z+4.18*j
     pole(333.19,1.46,v,.069,2.63,steel)
     add(lantern,white,j<0?0xb85742:0xe4be81,333.19,2.68,v,2,.36,2)
     pole(333.19,.92,v,.74,.1,0x9b603d)
     for(let s of [-1,1]){
      box(333.19,.66,v+1.21*s,.73,.14,.63,0xbc8452)
      pole(333.19,.41,v+1.21*s,.12,.47,steel)
     }
    }
   }
  }
 })
}
