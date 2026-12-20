// Offline geometry audit. Inject probes in memory only, before the scene is animated.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict')
const {chromium}=require('playwright-core'),es=require('esbuild')
const read=file=>fs.readFileSync(path.join(__dirname,file),'utf8')
async function collect(){
 let src=read('campus.js')
 function hook(name,statement){
  const rx=new RegExp('function\\s+'+name+'\\s*\\([^{}]*\\)\\s*\\{','g')
  assert.equal(src.match(rx)?.length,1,'Missing hook '+name)
  src=src.replace(rx,m=>m+'\n'+statement+'\n')
 }
 hook('main','const audit={fixtures:[],bands:[],roads:[],blocks:[],trees:[],hedges:[],boxes:[],asphalt:[],trunks:[]};')
 hook('road','audit.roads.push([points,w]);')
 hook('block','audit.blocks.push(["block",x,z,w,d,a]);')
 hook('tower','audit.blocks.push(["tower",x,z,w,d,0]);')
 hook('tree','audit.trees.push([x,z,h]);')
 hook('hedge','audit.hedges.push(["hedge",x,z,w,d,0]);')
 hook('add',[
  'if(g===rod&&m===bark) audit.trunks.push(["tree",x,z,2*w,2*d,0]);',
  'if(g===rod&&m!==bark&&y-h/2<.65&&y+h/2>1.25&&w>.04&&!tilt&&!roll) audit.fixtures.push(["post",x,z,2*w,2*d,a]);',
  'if(g===cube&&m===leafy&&y<1&&w>.35&&h>.19&&d>.35&&!tilt&&!roll) audit.fixtures.push(["planter",x,z,w,d,a]);',
  'if(g===cube&&y-h/2<.65&&y+h/2>1.25&&Math.max(w,d)>.1&&Math.max(w,d)<=1.5&&!tilt&&!roll)',
  ' audit.fixtures.push(["bollard",x,z,w,d,a]);',
  'if(g===cube&&m===asphalt) audit.asphalt.push([x,z,w,d,a]);',
  'if(g===cube&&y-h/2<.65&&y+h/2>1.65&&Math.max(w,d)>1.5&&!tilt&&!roll)',
  ' audit.boxes.push(["wall",x,z,w,d,a]);'
 ].join('\n'))
 // A bend has mitered ends. Capture the actual rendered triangles, including
 // the optional paving layer when --curbs is requested.
 const join=/for\s*\(let i=1;i<verts\.length;i\+\+\)/
 if(src.includes('function buildStreets(')){
  assert(join.test(src),'Missing street vertices')
  src=src.replace(join,'audit.bands.push(verts);\n$&')
 }
 const end=/const\s+views\s*=\s*\[/
 assert(end.test(src))
 src=src.replace(end,'audit.rest=live.fixed();window.__audit=audit;return;\n$&')
 const code=es.buildSync({
  stdin:{contents:src,resolveDir:__dirname},bundle:true,write:false,format:'iife',minify:true,
  loader:{'.webp':'dataurl','.glb':'dataurl'},nodePaths:(process.env.NODE_PATH||'').split(path.delimiter)
 }).outputFiles[0].text
 const b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']})
 try{
  const p=await b.newPage({offline:true})
  await p.setContent(read('page.in').replace('/*APP*/',()=>code))
  const result=await p.evaluate(()=>window.__audit)
  assert(result?.roads.length&&result.blocks.length&&result.trunks.length&&result.hedges.length,'Empty scene audit')
  return result
 }finally{await b.close()}
}

const {abs,sin,cos,hypot,atan2}=Math
const edge=require('./plan.json').edge
function onCampus(x,z){
 let hit=false
 for(let i=1;i<edge.length;i++){
  const [a,b]=edge[i-1],[c,d]=edge[i]
  if((b>z)!=(d>z)&&x<a+(c-a)*(z-b)/(d-b))hit=!hit
 }
 return hit
}
// Three.js positive Y rotation maps local X to (cos a, -sin a) in plan view.
function rect(x,z,w,d,a){
 assert([x,z,w,d,a].every(Number.isFinite)&&w>0&&d>0,'Invalid ground shape')
 const c=cos(a),s=sin(a),u=w/2,v=d/2
 return {x,z,u,v,c,s,dx:abs(c)*u+abs(s)*v,dz:abs(s)*u+abs(c)*v}
}
function triangleHit(A,p,q,r){
 function axis(x,z){
  const d=(u)=>(u[0]-A.x)*x+(u[2]-A.z)*z
  const a=d(p),b=d(q),c=d(r)
  const limit=abs(x*A.c-z*A.s)*A.u+abs(x*A.s+z*A.c)*A.v-1e-5
  return Math.min(a,b,c)<limit&&Math.max(a,b,c)>-limit
 }
 return axis(A.c,-A.s)&&axis(A.s,A.c)&&axis(p[2]-q[2],q[0]-p[0])&&
        axis(q[2]-r[2],r[0]-q[0])&&axis(r[2]-p[2],p[0]-r[0])
}
function overlap(A,B){
 const x=B.x-A.x,z=B.z-A.z
 if(abs(x)>=A.dx+B.dx||abs(z)>=A.dz+B.dz)return false
 if(B.verts){
  const [p,q,r,s]=B.verts
  return triangleHit(A,p,q,r)||triangleHit(A,r,q,s)
 }
 const c=abs(A.c*B.c+A.s*B.s),s=abs(A.c*B.s-A.s*B.c)
 return abs(x*A.c-z*A.s)<A.u+c*B.u+s*B.v-1e-5&&
        abs(x*A.s+z*A.c)<A.v+s*B.u+c*B.v-1e-5&&
        abs(x*B.c-z*B.s)<B.u+c*A.u+s*A.v-1e-5&&
        abs(x*B.s+z*B.c)<B.v+s*A.u+c*A.v-1e-5
}
// Require a single connected set both for vehicles and for the combined network.
// Two routes meet at a crossing or when an endpoint lands on the other surface.
function connectivity(roads){
 const group=roads.map((_,i)=>i)
 function side([x,z],[X,Z],[u,v]){return (X-x)*(v-z)-(Z-z)*(u-x)}
 function touches([x,z],[u,v],[a,b],w){
  const dx=a-u,dz=b-v
  const t=Math.max(0,Math.min(1,((x-u)*dx+(z-v)*dz)/(dx*dx+dz*dz||1)))
  return (x-u-t*dx)**2+(z-v-t*dz)**2<=(w/2)**2
 }
 function meet([p,w],[q,v]){
  for(let i=1;i<p.length;i++)for(let j=1;j<q.length;j++){
   const a=p[i-1],b=p[i],c=q[j-1],d=q[j]
   if(side(a,b,c)*side(a,b,d)<0&&side(c,d,a)*side(c,d,b)<0)return true
   if(touches(a,c,d,v)||touches(b,c,d,v)||touches(c,a,b,w)||touches(d,a,b,w))return true
  }
  return false
 }
 for(let i=1;i<roads.length;i++)for(let j=0;j<i;j++){
  if(group[i]===group[j]||!meet(roads[i],roads[j]))continue
  const old=group[i]
  for(let k=0;k<group.length;k++)if(group[k]===old)group[k]=group[j]
 }
 return {routes:roads.length,components:new Set(group).size}
}

function inspect(data){
 const segments=[],key=(x,z)=>[x.toFixed(3),z.toFixed(3)].join(',')
 const pavement=new Map(data.asphalt.map(r=>[key(r[0],r[1]),r]))
 const bands=data.bands
 if(bands.length)assert.equal(bands.length,data.roads.length*2,'Unexpected number of strips')
 const curbs=process.argv.includes('--curbs')
 for(const [index,[points,w]] of data.roads.entries())for(let i=1;i<points.length;i++){
  const [x,z]=points[i-1],[X,Z]=points[i],u=(x+X)/2,v=(z+Z)/2,len=hypot(X-x,Z-z)
  if(!len)continue
  let shape=rect(u,v,len,w,atan2(z-Z,X-x))
  function face(layer){
   const strip=bands[2*index+layer],surface={...shape}
   assert.equal(strip.length,points.length)
   surface.verts=[...strip[i-1],...strip[i]]
   surface.dx=Math.max(...surface.verts.map(p=>abs(p[0]-u)))
   surface.dz=Math.max(...surface.verts.map(p=>abs(p[2]-v)))
   return surface
  }
  const paving=curbs&&bands.length?face(0):null
  if(bands.length)shape=face(1)
  const k=key(u,v),patch=pavement.get(k)
  if(!bands.length&&patch&&abs(len-patch[2])<3&&abs(w-patch[3])<.2){
   shape=rect(...patch)
   pavement.delete(k)
  }
  segments.push({shape,paving,kind:w<=4?'path':'road',ends:[x,z,X,Z,w]})
 }
 for(const p of pavement.values())segments.push({shape:rect(...p),kind:'asphalt',ends:p})
 const obstacles=[...data.blocks,...data.trunks,...data.hedges]
 // Deduplicate the main shell, retaining projecting ground-floor components.
 const shells=new Set(data.blocks.map(o=>o.slice(1).join(',')))
 for(const box of data.boxes)if(!shells.has(box.slice(1).join(',')))obstacles.push(box)
 const walls=obstacles.length-data.blocks.length-data.trunks.length-data.hedges.length
 obstacles.push(...data.fixtures)
 const counts={},hits=[]
 for(const [type,x,z,w,d,a] of obstacles){
  const obj=rect(x,z,w,d,a)
  // Street furniture belongs on the pavement. Keep the travel surface clear.
  const fixture=type==='post'||type==='bollard'||type==='planter'
  for(const {shape,paving,kind,ends} of segments){
   if(!overlap(obj,paving&&!fixture?paving:shape))continue
   // Planted median in the boulevard. Cross-streets are checked separately.
   if((type==='tree'||type==='hedge'||type==='planter')&&abs(x-292)+obj.dx<=1.2&&abs(shape.x-292)<.1&&abs(shape.c)<.001)continue
   const zone=onCampus(x,z)?'campus':'outer',group=zone+' '+kind+' '+type
   counts[group]=(counts[group]||0)+1
   hits.push({zone,kind,type,object:[x,z,w,d,a],surface:ends})
   break // Each object is counted once, even if it touches multiple segments.
  }
 }
 return {segments:segments.length,buildings:data.blocks.length,walls,fixtures:data.fixtures.length,trees:data.trunks.length,hedges:data.hedges.length,counts,hits}
}
module.exports={collect,rect,overlap}
if(require.main===module)collect().then(data=>{
 if(process.argv.includes('--dump'))return console.log(JSON.stringify(data))
 const {hits,...summary}=inspect(data)
 summary.motor=connectivity(data.roads.filter(([,w])=>w>4))
 summary.allRoutes=connectivity(data.roads)
 if(process.argv.includes('--json')) console.log(JSON.stringify({...summary,hits}))
 else{
  console.log(summary)
  for(const hit of hits.slice(0,process.argv.includes('--all')?hits.length:20))
   console.log(hit.zone,hit.type,hit.object.map(v=>+v.toFixed(2)),hit.kind,hit.surface.map(v=>+v.toFixed(2)))
  console.log('Overlapping objects',hits.length)
 }
 if(hits.length||summary.motor.components!==1||summary.allRoutes.components!==1)process.exitCode=1
}).catch(e=>{console.error(e.message);process.exitCode=2})
