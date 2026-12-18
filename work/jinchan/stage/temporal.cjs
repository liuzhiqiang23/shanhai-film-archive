const fs=require('fs'),{chromium}=require('playwright-core')
;(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']})
try{for(let fn of ['pre-wrist','hall']){
const p=await b.newPage({viewport:{width:680,height:510}})
p.on('pageerror',console.error);p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(-300))})
let src=fs.readFileSync(fn+'.js','utf8').replaceAll('\r','').replace('R.setAnimationLoop(now=>{','window.runFrame=(now)=>{').replace('R.render(scene,cam)\n})','R.render(scene,cam)\n}')
let js=require('../../film-lab/node_modules/esbuild').buildSync({stdin:{contents:src,resolveDir:process.cwd()},bundle:true,write:false}).outputFiles[0].text
let html=fs.readFileSync('../../../outputs/JinChan-Stage.html','utf8').split('</script><script>')[0]+'</script><script>'+js+'</script>'
await p.setContent(html);await p.waitForFunction(()=>!!window.runFrame)
let results=await p.evaluate(()=>{
let c=document.querySelector('canvas'),ctx=document.createElement('canvas');ctx.width=340;ctx.height=255;let q=ctx.getContext('2d',{willReadFrequently:true})
let last,a=[],now=performance.now()
for(let j=0;j<125;j++){
 window.runFrame(now+j*1000/30)
 q.drawImage(c,0,0,340,255);let pix=q.getImageData(0,0,340,255).data
 let total=0,moved=0,large=0
 for(let i=0;i<pix.length;i+=4){let v=(pix[i]+pix[i+1]+pix[i+2])/3;total+=v;if(last){let delta=Math.abs(last[i+1]-pix[i+1]);moved+=delta;if(delta>40)large++}}
 last=pix;a.push([total/86700,moved/86700,large])
}
return a})
fs.writeFileSync(fn+'.stats.json',JSON.stringify(results));let d=results.slice(5);console.log(fn,Math.max(...d.slice(1).map(([v],i)=>Math.abs(v-d[i][0]))),Math.max(...d.map(x=>x[1])),d.slice(0,8))
await p.close()
}}finally{await b.close()}})()
