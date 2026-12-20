import {streets,axisZ} from './traffic.js'
// Streets outside the school share the same centreline data for drawing and setbacks.
const {abs,min,max,hypot,round}=Math
let seed,city,school
const segments=[],buildings=[],canopy=[]
const rnd=()=>((seed=seed*16807%2147483647)/2147483647)

// The planting and the loop path follow the same curved outline.
function garden(t){
 const a=t*Math.PI*2
 return [453+(65+6*Math.sin(3*a))*Math.cos(a),-301+55*Math.sin(a)]
}

export function outerRoads({road,districts,plan}){
 seed=310815;city=districts;school=plan.edge
 segments.length=buildings.length=canopy.length=0
 function street(w,...p){
  const near=p.some(([x,z])=>abs(x)<1050&&abs(z)<900)
  road(p,w,w<4?0xd9cfb9:w<10?0x999993:w<15?0x848a88:0x727d80,near&&w>=12)
  for(let i=1;i<p.length;i++){
   const [x,z]=p[i-1],[X,Z]=p[i],dx=X-x,dz=Z-z,l=hypot(dx,dz)
   segments.push({x:(x+X)/2,z:(z+Z)/2,a:dx/l,b:dz/l,l,w})
  }
 }
 // Smooth the two hiking paths, retaining the exact shared crossing points.
 function walk(...p){
  const curve=[p[0]]
  for(let i=1;i<p.length-1;i++){
   const [x,z]=p[i]
   if(x===-441&&z===-345||x===-567&&z===-84){curve.push(p[i]);continue}
   for(let j=0;j<=4;j++){
    const a=.38*(1-j/4)**2,b=.38*(j/4)**2
    curve.push([x+a*(p[i-1][0]-x)+b*(p[i+1][0]-x),z+a*(p[i-1][1]-z)+b*(p[i+1][1]-z)])
   }
  }
  street(3,...curve,p.at(-1))
 }
 // Foothill bypass, north boundary and southern boulevard.
 street(16,[292,-780],[223,-780],[-151,-605],[-194,-561])
 street(12,[-421,-1350],[-280,-1136],[-213,-969],[-176,-801],[-194,-561],[-226,-436],[-333,-103],[-470,176],[-582,315],[-717,429],[-796,568],[-812,930])
 street(20,[-1650,1050],[-1180,1002],[-812,930],[-417,849],[0,739],[225,680],[292,680],[365,680],[847,628],[1040,615],[1510,591],[1940,632],[2480,780])
 walk([-582,315],[-491,396],[-409,479],[-392,545],[-348,598],[-294,610],[-179,608],[-84,593],[92,599],[164,611],[225,680])
 walk([-194,-561],[-269,-518],[-320,-448],[-441,-345],[-538,-195],[-567,-84],[-566,6],[-628,152],[-717,248],[-762,341],[-717,429])
 walk([-441,-345],[-421,-258],[-395,-205],[-401,-147],[-458,-92],[-567,-84])
 // Short blocks on the east side meet Hongjing Avenue at right angles.
 street(16,[292,-780],[365,-780],[790,-720],[1040,-687],[1500,-681],[1910,-598],[2480,-531])
 street(12,[292,-410],[365,-410],[556,-400],[765,-389],[1040,-365],[1490,-344])
 street(10,[292,-179],[365,-179],[556,-207],[758,-210],[1040,-186])
 street(12,[292,42],[365,42],[556,55],[756,70],[1040,93],[1480,106],[1910,114],[2480,225])
 street(12,[292,383],[365,383],[556,368],[730,299],[900,258],[1040,258],[1495,312])
 street(9,[556,-753],[556,-400],[556,-207],[556,55],[556,368],[556,659])
 street(11,[790,-720],[765,-389],[758,-210],[756,70],[730,299],[804,406],[844,517],[847,628],[855,790],[827,901],[620,1122])
 street(13,[1054,-1350],[1040,-687],[1040,-365],[1040,-186],[1040,93],[1040,258],[1040,615],[1081,1100],[1071,1550],[1128,2024])
 // Pedestrians can follow a continuous spine behind the shops, with
 // short east-west lanes between the rows of residences.
 street(3,[356,-780],[356,680])
 for(const z of [-637,-562,-489,-429,-68,4,122,194,266,338,462,535])
  street(2.8,[356,z],[556,z])
 street(3,...Array.from({length:29},(_,i)=>garden(i/28)))
 street(3,[356,-301],garden(.5),[425,-301])
 street(3,[481,-301],garden(0),[556,-301])
 street(3,[453,-405],garden(.75),[453,-321])
 street(3,[453,-281],garden(.25),[453,-192])
 // Distant neighbourhoods form continuous blocks instead of isolated strips.
 street(14,[-421,-1350],[292,-1330],[1054,-1350],[1482,-1378],[1910,-1260],[2480,-1270])
 street(18,[-1510,-2240],[-790,-2080],[292,-2040],[1330,-2090],[1910,-1940],[2480,-1930])
 street(12,[-790,-2080],[-421,-1350])
 street(14,[-812,930],[-614,1246],[-216,1206],[292,1160],[620,1122],[1081,1100],[1550,1090],[1910,1105],[2480,1190])
 street(14,[-1193,1770],[-462,1690],[292,1580],[1071,1550],[1514,1510],[1910,1530],[2480,1540])
 street(16,[-1200,2160],[-328,2030],[292,2020],[1128,2024],[1550,2020],[1910,2090],[2480,2040])
 street(13,[-614,1246],[-462,1690],[-328,2030])
 street(13,[1330,-2090],[1482,-1378],[1500,-681],[1490,-344],[1480,106],[1495,312],[1510,591],[1550,1090],[1514,1510],[1550,2020])
 street(17,[1910,-1940],[1910,-1260],[1910,-598],[1910,114],[1940,632],[1910,1105],[1910,1530],[1910,2090])
 street(14,[2480,-1930],[2480,-1270],[2480,-531],[2480,225],[2480,780],[2480,1190],[2480,1540],[2480,2040])
}

// Rectangle vs oriented road strip. Include pavements, balconies and planting clearance.
function free(x,z,u,v){
 if(x+u>362&&x-u<552&&streets.some(st=>Math.abs(z-axisZ(st,x))<v+30+.16*u))return false
 if(abs(x-292)<u+17||x-u<355&&x+u>242&&abs(z)<710+v)return false
 for(const s of segments){
  const dx=x-s.x,dz=z-s.z,r=s.w/2+2.5
  if(abs(dx)>u+abs(s.a)*s.l/2+r||abs(dz)>v+abs(s.b)*s.l/2+r)continue
  if(abs(dx*s.b-dz*s.a)<r+abs(s.b)*u+abs(s.a)*v)return false
 }
 for(const b of buildings)if(abs(x-b.x)<u+b.u&&abs(z-b.z)<v+b.v)return false
 return true
}

export function outerCity({tower,towerColors,box,flat,material,cityMat,pool}){
 // A pocket park fills the gap between the shops and housing.
 flat([[361,-396],[547,-388],[547,-215],[362,-189]],-.031,material(0x91ad6d))
 function bed(x,z,y,w,d,c){box(x,y,z,w,.28,d,c)}
 for(let i=0;i<20;i++){
  if(i%5===0)continue
  let [x,z]=garden(i/20)
  const a=Math.atan2(z+301,453-x)+Math.PI/2
  x=453+(x-453)*.79;z=-301+(z+301)*.79
  box(x,.18,z,10,.51,2.4,0x5b824f,a)
  if(i%4)box(x,.49,z,8,.32,1.49,i%3===1?0xc97262:0xe4b75e,a)
 }
 bed(453,-301,.014,57,41,0xcdc9ac)
 bed(453,-301,.18,49,33,0x8eb667)
 bed(453,-301,.21,50,3.4,0xcdc9ac)
 bed(453,-301,.22,3.4,34,0xcdc9ac)
 for(let i of [-1,1])for(let j of [-1,1]){
  bed(453+20*i,-301+9*j,.47,5.6,11,0x739551)
  bed(453+9*i,-301+11*j,.47,12,5.6,0x729551)
  pool(453+22*i,-301+20*j,12,12,.22)
 }
 for(let i=0;i<3;i++)bed(453,-301,.52+.27*i,15-i*2,11-i*2,0xcac2ac)
 for(let i of [-1,1])for(let j of [-1,1])box(453+5*i,3.72,-301+3*j,.54,5.4,.54,0x7f4933)
 bed(453,-301,6.53,16,11,0x825547)
 bed(453,-301,6.8,14,9,0x566268)
 bed(453,-301,7.07,12,7,0x495659)
 function parcel(x,z,w,d,h,c,type){
  const u=w/2+4,v=d/2+4
  if(!free(x,z,u,v))return
  buildings.push({x,z,u,v})
  if(type==='tower'){
   const rich=x>350&&x<630&&abs(z)<700
   tower(x,z,w,h,d,c,rich)
   if(rich){
    box(x,-.018,z,w+6,.046,d+6,0xb4aea0)
    box(x,h+2,z,w*.36,.28,d*.63,0x8c928d)
    for(let s of [-1,1])box(x+s*w*.34,h+.55,z,w*.21,.17,d*.59,0x536e7a)
    pool(x,z+d/2+2,10,7,.04)
   }
  }else{
   box(x,h/2-.2,z,w,h+.4,d,c,0,cityMat)
   box(x,h+.23,z,w+.55,.56,d+.55,0xa6acaa)
   if(type==='office'){
    box(x,h+1.55,z,w*.62,2.3,d*.65,0x899392)
    box(x,h*1.04,z,w*.3,h*.13,d*.48,0x7d8e92,0,cityMat)
    for(let s of [-1,1])box(x+s*w*.43,h*.49,z,w*.12,h*.98,d+1.6,0xd5d5c9)
   }
  }
 }
 const color=()=>towerColors[Math.floor(rnd()*towerColors.length)]
 const lawns=[0x879e73,0x8da475,0x789468].map(c=>material(c))
 for(const [i,p] of city.districts.entries()){
  const X=p.map(q=>q[0]),Z=p.map(q=>q[1]),L=min(...X),R=max(...X),N=min(...Z),S=max(...Z)
  const c=color(),w=round(29+12*rnd()),h0=[51,32,39,43,36,24,29,38,26,34,61,47,53,39,41,44,56,38][i]??35
  flat(p,-.048,lawns[i%3])
  for(let z=N+32;z<S-15;z+=72){
   const row=round(rnd()*4)*3.13
   for(let x=L+w/2+18+17*rnd();x<R-w/2;x+=w+26){
    if(!inside(x-w/2-3,z-13,p)||!inside(x+w/2+3,z-13,p)||!inside(x-w/2-3,z+13,p)||!inside(x+w/2+3,z+13,p))continue
    parcel(x,z,w,18,h0+row+round(rnd()*3)*3.13,c,'tower')
   }
  }
 }
 for(const p of city.campuses){
  const X=p.map(q=>q[0]),Z=p.map(q=>q[1]),w=max(...X)-min(...X),d=max(...Z)-min(...Z)
  if(w>12&&d>9&&w<125&&d<133)parcel((max(...X)+min(...X))/2,(max(...Z)+min(...Z))/2,w*.82,d*.74,14+round(rnd()*5)*3.1,0xc8b6a1)
 }
 // Group neighbourhoods around common courtyards, with taller centres behind.
 for(let x=-1130;x<2650;x+=247)for(let z=-2210;z<2290;z+=213){
  if(x< -610&&z<1130||x<350&&z> -1150&&z<920||x<1060&&x>260&&z> -2070&&z<700)continue
  const a=x+17*rnd(),b=z+41*rnd(),c=color(),high=rnd()<.28,h=high?48+rnd()*46:12+rnd()*22
  for(let i=-1;i<=1;i++)for(let k of [-1,1]){
   if(rnd()<.16)continue
   parcel(a+65*i,b+47*k,high?37:49,high?25:31,h*(.8+.33*rnd()),c,high?'office':'low')
  }
 }
}
function inside(x,z,p){
 let hit=false
 for(let i=0,j=p.length-1;i<p.length;j=i++){
  const [a,b]=p[i],[c,d]=p[j]
  if((b>z)!=(d>z)&&x<(c-a)*(z-b)/(d-b)+a)hit=!hit
 }
 return hit
}
export function outerTrees({tree}){
 function plant(x,z,h){
  if(abs(x-453)<37&&abs(z+301)<28)return
  if(x>-552&&x<350&&z>-777&&z<580){
   for(const i of [-1,1])for(const j of [-1,1])if(inside(x+7*i,z+7*j,school))return
  }
  if(x>225&&x<355&&abs(z)<1110)return
  const r=h*.43
  if(!free(x,z,r,r))return
  for(const p of canopy)if((x-p.x)**2+(z-p.z)**2<(p.r+r+1)**2)return
  canopy.push({x,z,r})
  tree(x,z,h,-.06)
 }
 for(const s of segments){
  const footpath=s.w<4,middle=abs(s.x)<1100&&abs(s.z)<970
  if(!middle&&s.w<14)continue
  const step=footpath?25:middle?23:46
  for(let t=-s.l/2+15;t<s.l/2-8;t+=step){
   const d=s.w/2+(footpath?8:10)
   for(let side of [-1,1]){
    if(!middle&&side===1||rnd()<.19)continue
    plant(s.x+t*s.a+side*d*s.b,s.z+t*s.b-side*d*s.a,7+rnd()*5)
   }
  }
 }
 for(let i=0;i<24;i++){
  const [x,z]=garden(i/24)
  plant(453+(x-453)*1.20,-301+(z+301)*1.22,8+4*rnd())
 }
 // Retain pockets of woodland at the foot of the hill and open meadow between.
 for(let i=0;i<58;i++){
  const x=-681+460*rnd(),z=-1010+1760*rnd()
  if(z>-330&&z<551&&x>-490)continue
  for(let k=0;k<12;k++)plant(x+91*(rnd()-.5),z+77*(rnd()-.5),8+9*rnd())
 }
}
