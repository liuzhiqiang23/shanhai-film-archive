const fs=require('fs'),{chromium}=require('playwright-core')
let src=fs.readFileSync('hall.js','utf8').replaceAll('\r','').split('R.setAnimationLoop(now=>{')[0]+fs.readFileSync('measure.txt','utf8')+'\n}\nstart().catch(console.error)'
let js=require('../../film-lab/node_modules/esbuild').buildSync({stdin:{contents:src,resolveDir:process.cwd()},bundle:true,write:false}).outputFiles[0].text
let html=fs.readFileSync('../../../outputs/JinChan-Stage.html','utf8').split('</script><script>')[0]+'</script><script>'+js+'</script>'
;(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']})
try{let p=await b.newPage();p.on('pageerror',console.error);p.on('console',m=>console.log(m.text().slice(-300)))
await p.setContent(html);await p.waitForFunction(()=>!!window.measure)
let data=await p.evaluate(([fps,ph])=>window.measure(fps,ph),[+process.argv[2]||12,+process.argv[3]||0])
fs.writeFileSync('wristTest'+process.argv[2]+'-'+(process.argv[3]||0)+'.json',JSON.stringify(data))
for(let [k,r] of Object.entries(data)){console.log(k,r.count);for(let [n,ts] of Object.entries(r.issues))console.log(n,ts.length,ts[0],ts.at(-1))}
}finally{await b.close()}})()

