const fs=require('fs'),{chromium}=require('playwright-core');
let src=fs.readFileSync('hall.js','utf8').replaceAll('\r','').replace('R.setAnimationLoop(now=>{','window.sample=(t,shot)=>{playing=false;seconds=t;active=shot;age=t;level=shot==="talk"?.95:0;preset(shot==="talk"?1:0,true);R.shadowMap.needsUpdate=true;let now=t*1000;').replace('R.render(scene,cam)\n})','R.render(scene,cam);return R.domElement.toDataURL("image/jpeg",.96)}')
src=src.replace("bottle.position.copy","if(flask) console.error(age,JSON.stringify(grip));bottle.position.copy");let js=require('../film-lab/node_modules/esbuild').buildSync({stdin:{contents:src,resolveDir:process.cwd()},bundle:true,minify:true,write:false}).outputFiles[0].text
let html=fs.readFileSync('../../outputs/JinChan.html','utf8').split('</script><script>')[0]+'</script><script>'+js+'</script>'
;(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']})
try{let p=await b.newPage({viewport:{width:540,height:480}});p.on('pageerror',console.error);p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(-500))})
await p.setContent(html);await p.waitForFunction(()=>!!window.sample)
async function snap(t,k,path){let url=await p.evaluate(([t,k])=>window.sample(t,k),[t,k]);fs.writeFileSync(path,Buffer.from(url.split(',')[1],'base64'))}
for(let [k,ts] of Object.entries({'':[.1,6.8,14.4,20],'flask':[1.4,2.1,3.4,5.55],'walk':[.66,1.44,2.23],'talk':[2]}))for(let t of ts)await snap(t,k,'c'+k+t+'.jpg')
}finally{await b.close()}})()

