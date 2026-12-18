const fs=require('fs'),{chromium}=require('playwright-core')
let src=fs.readFileSync(process.argv[2]||'hall.js','utf8').replaceAll('\r','').split('R.setAnimationLoop(now=>{')[0]+`
window.probe=()=>{
let worst=[],count=0
for(let [act,n] of Object.entries({'':24,coin:4.6,flask:7,walk:6.8,talk:8})){
 let bad=0,low=9,hi=[0,0],ats=[],log=[];active=act;playing=false
 for(let j=0;j<n*8;j++){
 seconds=j/8;age=seconds;perform(0);root.updateMatrixWorld(true)
 for(let s of [-1,1]){
 let {hand,fore}=rig[s],axis=hand.worldToLocal(fore.getWorldPosition(new V())).normalize()
 let a=Math.round(Math.acos(axis.y)*180/pi)
 let g=hand.children[2].geometry,arr=g.attributes.position.array
 for(let j=40;j<100;j++){
 let i=j*121*3,dy=g.attributes.bindPoint.getY(j*121),u=T.MathUtils.clamp((dy+.48)/.96,0,1)
 let dir=new V(0,1,0).lerp(axis,u).normalize()
 for(let k=i;k<i+363;k+=3){
 let dif=(arr[k+363]-arr[k])*dir.x+(arr[k+364]-arr[k+1])*dir.y+(arr[k+365]-arr[k+2])*dir.z
 if(dif<0)bad++;low=Math.min(low,dif);count++
 }}
 if(a>hi[(s+1)/2]){hi[(s+1)/2]=a;ats[(s+1)/2]=age}
 if(s===-1&&act==='flask'&&j%3===0)log.push(a)
 }}
 worst.push([act,hi,bad,low,count])
}return worst}
}
start().catch(console.error)`
let js=require('../../film-lab/node_modules/esbuild').buildSync({stdin:{contents:src,resolveDir:process.cwd()},bundle:true,write:false}).outputFiles[0].text
let html=fs.readFileSync('../../../outputs/JinChan-Stage.html','utf8').split('</script><script>')[0]+'</script><script>'+js+'</script>'
;(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']});try{let p=await b.newPage();p.on('pageerror',console.error);await p.setContent(html);await p.waitForFunction(()=>!!window.probe);console.log(JSON.stringify(await p.evaluate(()=>window.probe())))}finally{await b.close()}})()
