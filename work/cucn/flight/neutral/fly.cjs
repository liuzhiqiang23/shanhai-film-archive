// Run from the campus source directory. Capture actual canvas frames at fixed time steps.
const fs=require('fs'),path=require('path'),url=require('url'),es=require('esbuild'),{chromium}=require('playwright-core')
const shots=require('./shots.json'),fps=30,preview=process.argv[2]==='preview',dir='temp/neutral/'
fs.mkdirSync(dir,{recursive:true})
const injected=`
window.stage=(s,u,dt,init)=>{
 const [name,seconds,w,l,a,b]=s
 skyMat.uniforms.hero.value=name==='湖畔日落'?1:name==='城市远景'?.8:0
 skyMat.uniforms.glide.value=u
 function poseAt(k){
  const [x,y,z,r,h,e]=a.map((v,i)=>v+(b[i]-v)*k)
  put({v:new V(x,y,z),r,a:h,e})
 }
 if(init){weather=w;poseAt(.5);setLight(l)}
 poseAt(u-.047*Math.sin(2*PI*u))
 draw(prev+dt*1000)
 if(ren.getContext().isContextLost())throw Error('WebGL lost')
 return canvas
}
draw(prev)
`
const src=fs.readFileSync('campus.js','utf8').replace('ren.setAnimationLoop(draw)',injected)
.replace('if(lake){lake.visible=cam.position.distanceTo(new V(-137,0,175))<395','if(lake){lake.visible=cam.position.distanceTo(new V(-137,0,175))<1250')
.replace('uniforms:{bottom:', 'uniforms:{hero:{value:0},glide:{value:0},bottom:')
.replace('uniform vec3 top,bottom;', 'uniform float hero,glide; uniform vec3 top,bottom;')
.replace(' vec3 overcast=',`
 float sol=dot(n,normalize(vec3(.9,.105+hero*(.068-.109*glide),-.44)));
 color+=gold*vec3(1.,.49,.135)*(.85*pow(max(sol,0.),80.)+1.3*pow(max(sol,0.),930.)+9.*smoothstep(.99974,.99980,sol));
 if(hero>0.){
   float glow=pow(max(sol,0.),16.);
   color=mix(color,vec3(1.04,.383,.114)+vec3(.85,.30,.06)*pow(max(sol,0.),156.),glow*hero*.85);
   color+=hero*vec3(11.,4.,.98)*smoothstep(.99946,.99951,sol);
 }
 vec3 overcast=`)
const clean=src.replace("function sign(str,x,y,z,w,h,a,color='#bb7020',back){","$& if(x===279.25 || x===238.547 || x===238.602 || x===187.55)return;")
if(clean===src)throw Error('Check signs')
const code=es.buildSync({stdin:{contents:clean,resolveDir:process.cwd()},nodePaths:(process.env.NODE_PATH||'').split(path.delimiter),loader:{'.webp':'dataurl','.glb':'dataurl'},bundle:true,format:'iife',minify:true,write:false}).outputFiles[0].text
fs.writeFileSync(dir+'fly.html',fs.readFileSync('page.in','utf8').replace('/*APP*/',()=>code))
;(async()=>{
 const b=await chromium.launch({channel:'chrome',args:['--disable-background-timer-throttling','--force_high_performance_gpu']})
 try{
 const width=preview?960:1920,height=width*9/16,p=await b.newPage({viewport:{width,height}})
 const errors=[]
 p.on('pageerror',e=>errors.push(String(e)))
 p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,480))})
 await p.addInitScript(()=>{let s=55672;Math.random=()=>((s=s*16807%2147483647)/2147483647)})
 await p.goto(url.pathToFileURL(path.resolve(dir+'fly.html')).href+'?quality=high')
 await p.waitForFunction(()=>typeof stage==='function'&&document.querySelector('canvas').dataset.actors==='ready')
 await p.waitForTimeout(400)
 console.log(await p.evaluate(()=>{let c=document.querySelector('canvas'),g=c.getContext('webgl2');return [c.width,c.height,c.dataset.quality,g.getParameter(g.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL)]}))
 let fd
 await p.exposeFunction('savePacket',data=>fs.writeSync(fd,Buffer.from(data,'base64')))
 let take=process.argv.slice(3).map(Number)
 for(let [i,shot] of shots.entries()){
  if(take.length&&!take.includes(i))continue
  let start=Date.now()
  const name=dir+'shot'+i
  await p.evaluate(s=>{stage(s,0,0,true);stage(s,0,0,false)},shot)
  if(preview){
   for(let j=0;j<5;j++){
    let img=await p.evaluate(([s,u])=>stage(s,u,1/30,false).toDataURL('image/jpeg',.92).split(',')[1],[shot,j/4])
    fs.writeFileSync(name+'-'+j+'.jpg',Buffer.from(img,'base64'))
   }
  }else{
   fd=fs.openSync(name+'.part','w')
   try{
   await p.evaluate(async({shot,width,height,fps})=>{
    const config={codec:'avc1.64002a',width,height,bitrate:38000000,framerate:fps,avc:{format:'annexb'},latencyMode:'realtime'}
    if(!(await VideoEncoder.isConfigSupported(config)).supported)throw Error('AVC unavailable')
    let pending=[],count=0,err
    const encoder=new VideoEncoder({output:chunk=>{
     const a=new Uint8Array(chunk.byteLength);chunk.copyTo(a);let raw=''
     for(let j=0;j<a.length;j+=16384)raw+=String.fromCharCode(...a.subarray(j,j+16384))
     pending.push(savePacket(btoa(raw)));count++
    },error:e=>{err=e}})
    encoder.configure(config)
    const frames=shot[1]*fps
    for(let k=0;k<frames;k++){
     if(err)throw err
     const canvas=stage(shot,k/(frames-1),1/fps,false)
     const vf=new VideoFrame(canvas,{timestamp:Math.round(k*1e6/fps)})
     encoder.encode(vf,{keyFrame:k%(fps*2)===0});vf.close()
     if(encoder.encodeQueueSize>4)await new Promise(ok=>encoder.addEventListener('dequeue',ok,{once:true}))
     if(pending.length>=12)await Promise.all(pending.splice(0))
    }
    await encoder.flush();await Promise.all(pending);encoder.close()
    if(count!==frames)throw Error('Dropped frames '+count+'/'+frames)
   },{shot,width,height,fps})
   }finally{fs.closeSync(fd)}
   fs.renameSync(name+'.part',name+'.h264')
  }
  if(errors.length)throw Error(errors.join().slice(0,800))
  console.log(i,shot[0],(Date.now()-start)/1000)
 }
 }finally{await b.close()}
})()