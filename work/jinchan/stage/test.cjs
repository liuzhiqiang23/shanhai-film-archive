const fs=require('fs'),{chromium}=require('playwright-core');
let src=fs.readFileSync('hall.js','utf8').replaceAll('\r','').replace('R.setAnimationLoop(now=>{','window.sample=(t,shot)=>{playing=false;seconds=t;active=shot;age=t;preset(0,true);playing=true;last=t*1000-42;;R.shadowMap.needsUpdate=true;let now=t*1000;').replace('R.render(scene,cam)\n})','root.updateMatrixWorld(true);if(window.closeShot){let obj=shot==="flask"?bar:token,p=obj.getWorldPosition(new V());cam.position.copy(p).add(new V(window.closeShot,1,4.9));cam.lookAt(p)}R.render(scene,cam);return R.domElement.toDataURL("image/jpeg",.96)}')
let js=require('../../film-lab/node_modules/esbuild').buildSync({stdin:{contents:src,resolveDir:process.cwd()},bundle:true,minify:true,write:false}).outputFiles[0].text
let html=fs.readFileSync('../../../outputs/JinChan-Stage.html','utf8').split('</script><script>')[0]+'</script><script>'+js+'</script>'
;(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']})
try{let p=await b.newPage({viewport:{width:660,height:560}});p.on('pageerror',console.error);p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(-500))})
await p.setContent(html);await p.waitForFunction(()=>!!window.sample)
async function snap(t,k,path){let url=await p.evaluate(([t,k])=>window.sample(t,k),[t,k]);fs.writeFileSync(path,Buffer.from(url.split(',')[1],'base64'))}
for(let [k,ts] of Object.entries({'':[.1,14.2],coin:[2],flask:[1.35,2.15,3.4],walk:[1.35]}))for(let t of ts)await snap(t,k,k+t+'.jpg')
for(let x of [-2,2]){await p.evaluate(a=>window.closeShot=a,x);await snap(2,'coin','m'+x+'.jpg');await snap(3.4,'flask','f'+x+'.jpg')}
}finally{await b.close()}})()
