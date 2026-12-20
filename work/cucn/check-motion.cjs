// Deterministic replay of the same simulation as the browser, including weather changes.
const {collect,rect,overlap}=require('./check-roads.cjs'),assert=require('node:assert/strict')
const {simulation}=require('./traffic.js')
const {floor,cos,sin,abs,max,min}=Math
const duration=Number(process.argv[2]||360)
const key=(x,z)=>floor(x/12)+floor(z/12)*10000
const fixed=new Map(),seen=new Set(),totals={red:0,yield:0,turn:0,cross:0},counts={}
function fail(t,kind,w,u){
 const id=kind+' '+(w.half?'car':'student')+' '+w.id+' '+(u.id??u.type)
 if(seen.has(id))return
 seen.add(id);counts[kind]=(counts[kind]||0)+1
 if(seen.size<16)console.log(t.toFixed(1),id,w.x.toFixed(2),w.z.toFixed(2),u.x.toFixed(2),u.z.toFixed(2))
}
function addGrid(o){
 for(let i=floor((o.x-o.dx-6)/12);i<=floor((o.x+o.dx+6)/12);i++)
  for(let j=floor((o.z-o.dz-6)/12);j<=floor((o.z+o.dz+6)/12);j++){
   const k=i+10000*j
   if(!fixed.has(k))fixed.set(k,[])
   fixed.get(k).push(o)
  }
}
async function test(){
 const sim=simulation(),dt=1/30
 if(!process.argv.includes('--traffic')){
  let data=await collect()
  for(let [type,x,z,w,d,a] of [...data.blocks,...data.boxes,...data.trunks,...data.hedges,...data.fixtures,...(data.rest||[])]){
   const shape=rect(x,z,w,d,a)
   if(Math.max(shape.dx,shape.dz)<1000)addGrid({...shape,type})
  }
  console.log('Indexed fixed objects and resting traffic',data.rest?.length)
 }
 let slowest=0,stopped=0
 const all=[...sim.people,...sim.cars]
 for(let k=0;k<duration*30;k++){
  const t=k*dt
  sim.step(dt,process.argv.includes("--snow")?2:process.argv.includes("--dry")?0:process.argv.includes("--rain")?1:floor(t/47)%3)
  const dynamic=new Map()
  for(let c of sim.cars){
   c.wait=c.v<.02?(c.wait||0)+dt:0
   if(c.wait>slowest){slowest=c.wait;stopped=c.id}
   if(!c.v&&c.held==='signal')totals.red++
   if(!c.v&&c.held==='yield')totals.yield++
   if(abs(c.steer)>.22&&c.v>.5)totals.turn++
   for(let {s,zebra} of c.lane.zebras){if(zebra.reserved&&abs(s-c.s)<c.half+2.3)fail(t,'zebra',c,zebra)}
   for(let line of c.lane.limits){
    if(line.j.walk&&c.x>280&&c.x<304&&abs(c.z-line.j.cross)<c.half+2)fail(t,'blocked-crosswalk',c,{x:c.x,z:line.j.cross,type:line.j.z})
    let d=(c.s+c.half-line.s+c.lane.path.length)%c.lane.path.length
    if(d<c.ds-1e-6&&!line.j[line.phase])fail(t,'red-run',c,{x:line.s,z:line.j.z,type:line.phase})
   }
  }
  for(let p of sim.people)if(p.gate&&abs(p.x-292)<11){
   if(!p.gate.walk)fail(t,'walk-red',p,{x:p.x,z:p.z,type:'crossing'})
   totals.cross++
  }
  for(let v of all){
   let vehicle=!!v.half
   let o=rect(v.x,v.z,vehicle?v.width:.68,vehicle?2*v.half:.92,v.a)
   let bucket=key(v.x,v.z)
   for(let u of fixed.get(bucket)||[])if(overlap(o,u))fail(t,'fixed-'+u.type,v,u)
   for(let i=-1;i<2;i++)for(let j=-1;j<2;j++){
    const group=dynamic.get(bucket+i+j*10000)
    if(group)for(let u of group)if(overlap(o,u.box))fail(t,vehicle?u.half?'car-car':'car-human':'human-human',v,u)
   }
   if(!dynamic.has(bucket))dynamic.set(bucket,[])
   v.box=o;dynamic.get(bucket).push(v)
  }
 }
 const travel=min(...sim.cars.map(v=>v.travel))
 console.log({duration,steps:duration*30,vehicles:sim.cars.length,walkers:sim.people.length,totals,travel,slowest,stopped,counts})
 assert.equal(seen.size,0)
 assert(Object.values(totals).every(x=>x>0))
 if(duration>=180)assert(travel>80&&slowest<100)
}
test().catch(e=>{console.error(e.message);process.exitCode=1})
