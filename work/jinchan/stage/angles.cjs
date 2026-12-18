const fs=require('fs'),{chromium}=require('playwright-core');
let src=fs.readFileSync('hall.js','utf8').replaceAll('\r','').replace('R.setAnimationLoop(now=>{','window.sample=(t,shot)=>{playing=false;seconds=t;active=shot;age=t;preset(0,true);playing=true;last=t*1000-42;;R.shadowMap.needsUpdate=true;let now=t*1000;').replace('R.render(scene,cam)\n})','root.updateMatrixWorld(true);if(window.closeShot){let obj=shot==="flask"?bar:token,p=obj.getWorldPosition(new V());let d=new V(...window.closeShot);cam.position.copy(p).add(d);cam.lookAt(p)}R.render(scene,cam);return R.domElement.toDataURL("image/jpeg",.96)}')
let js=require('../../film-lab/node_modules/esbuild').buildSync({stdin:{contents:src,resolveDir:process.cwd()},bundle:true,minify:true,write:false}).outputFiles[0].text
let html=fs.readFileSync('../../../outputs/JinChan-Stage.html','utf8').split('</script><script>')[0]+'</script><script>'+js+'</script>'
;(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']})
try{let p=await b.newPage({viewport:{width:660,height:560}});p.on('pageerror',console.error);p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(-500))})
await p.setContent(html);await p.waitForFunction(()=>!!window.sample)
async function snap(t,k,path){let url=await p.evaluate(([t,k])=>window.sample(t,k),[t,k]);fs.writeFileSync(path,Buffer.from(url.split(',')[1],'base64'))}
for(let [k,ts] of Object.entries({coin:[1.87],flask:[1.29,2.16,3.4,5.85]}))for(let t of ts){
let views=[[0,0,4.7],[-4,.8,1.5],[4,0,1.75],[0,-4,1.5],[0,3,3],[0,0,-4]]
for(let i=0;i<6;i++){await p.evaluate(a=>window.closeShot=a,views[i]);await snap(t,k,k+t+'_'+i+'.jpg')}}
}finally{await b.close()}})()
