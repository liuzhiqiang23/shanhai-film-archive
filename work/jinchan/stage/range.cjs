const fs=require('fs'),{chromium}=require('playwright-core')
let src=fs.readFileSync(process.argv[2]||'hall.js','utf8').replaceAll('\r','').split('R.setAnimationLoop(now=>{')[0]+`
window.probe=()=>{
let worst=[]
for(let [act,n] of Object.entries({'':24,coin:4.6,flask:7,walk:6.8,talk:8})){
 let hi=[0,0],ats=[],log=[];active=act;playing=false
 for(let j=0;j<n*12;j++){
 seconds=j/12;age=seconds;perform(0);root.updateMatrixWorld(true)
 for(let s of [-1,1]){
 let {hand,fore}=rig[s],axis=hand.worldToLocal(fore.getWorldPosition(new V())).normalize()
 let a=Math.round(Math.acos(axis.y)*180/pi)
 if(a>hi[(s+1)/2]){hi[(s+1)/2]=a;ats[(s+1)/2]=age}
 if(s===-1&&act==='flask'&&j%3===0)log.push(a)
 }}
 worst.push([act,hi,ats,log])
}return worst}
}
start().catch(console.error)`
let js=require('../../film-lab/node_modules/esbuild').buildSync({stdin:{contents:src,resolveDir:process.cwd()},bundle:true,write:false}).outputFiles[0].text
let html=fs.readFileSync('../../../outputs/JinChan-Stage.html','utf8').split('</script><script>')[0]+'</script><script>'+js+'</script>'
;(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']});try{let p=await b.newPage();p.on('pageerror',console.error);await p.setContent(html);await p.waitForFunction(()=>!!window.probe);console.log(JSON.stringify(await p.evaluate(()=>window.probe())))}finally{await b.close()}})()
