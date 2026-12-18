const fs=require('fs'),{chromium}=require('playwright-core');
let src=fs.readFileSync('hall.js','utf8').replaceAll('\r','').replace('R.setAnimationLoop(now=>{','window.sample=(t,shot)=>{playing=false;seconds=t%24;active=shot;age=t<31?t-24:t-31;preset(0,true);R.shadowMap.needsUpdate=true;let now=t*1000;').replace('R.render(scene,cam)\n})','R.render(scene,cam);return R.domElement.toDataURL("image/jpeg",.96)}')
let js=require('../film-lab/node_modules/esbuild').buildSync({stdin:{contents:src,resolveDir:process.cwd()},bundle:true,minify:true,write:false}).outputFiles[0].text
let html=fs.readFileSync('../../outputs/JinChan.html','utf8').split('</script><script>')[0]+'</script><script>'+js+'</script>'
;(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']})
try{let p=await b.newPage({viewport:{width:1080,height:900}});p.on('pageerror',console.error);p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(-500))})
await p.setContent(html);await p.waitForFunction(()=>!!window.sample)
async function snap(t,k,path){let url=await p.evaluate(([t,k])=>window.sample(t,k),[t,k]);fs.writeFileSync(path,Buffer.from(url.split(',')[1],'base64'))}
if(!process.argv[2]){for(let t of [1.8,1.62,7.54])await snap(t,1,'view'+t+'.jpg');return}
fs.mkdirSync('motionframes',{recursive:true})
for(let i=0;i<912;i++){await snap(i/24,i<576?'':i<744?'flask':'walk','motionframes/'+String(i).padStart(3,'0')+'.jpg');if(i%24===0)console.log(i,Date.now())}
}finally{await b.close()}})()

