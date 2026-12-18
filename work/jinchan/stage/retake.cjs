const fs=require('fs'),{chromium}=require('playwright-core');
let src=fs.readFileSync('hall.js','utf8').replaceAll('\r','').replace('utter=talk?voice.currentTime:0','utter=talk?window.lineTime:0').split('R.setAnimationLoop(now=>{')[0]+fs.readFileSync('capture.txt','utf8')+'\n}\nstart().catch(console.error)'
let js=require('../../film-lab/node_modules/esbuild').buildSync({stdin:{contents:src,resolveDir:process.cwd()},bundle:true,minify:true,write:false}).outputFiles[0].text
let html=fs.readFileSync('../../../outputs/JinChan-Stage.html','utf8').split('</script><script>')[0]+'</script><script>'+js+'</script>'
;(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']})
try{let p=await b.newPage({viewport:{width:1080,height:900}});p.on('pageerror',console.error);p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(-500))})
await p.setContent(html);await p.waitForFunction(()=>!!window.sample)
async function snap(t,k,path){let url=await p.evaluate(([t,k])=>window.sample(t,k),[t,k]);fs.writeFileSync(path,Buffer.from(url.split(',')[1],'base64'))}
fs.mkdirSync('movie',{recursive:true})
for(let i=648;i<697;i++){await snap(i/24,'take','movie/'+String(i).padStart(3,'0')+'.jpg');if(i%72===0)console.log(i)}
}finally{await b.close()}})()

