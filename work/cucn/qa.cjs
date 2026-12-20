const {chromium}=require('playwright-core'),assert=require('node:assert/strict'),path=require('node:path'),url=require('node:url')
;(async()=>{
 const b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']})
 try{
 let phone=process.argv.includes('phone'),online=process.argv.includes('live'),errors=[]
 const p=await b.newPage({viewport:phone?{width:390,height:844}:{width:1340,height:860},deviceScaleFactor:phone?1.6:1,hasTouch:phone,isMobile:phone})
 p.on('pageerror',e=>{errors.push(String(e));console.log(e.message)})
 p.on('console',m=>{if(m.type()==='error')errors.push(m.text());console.log(m.text().slice(0,160))})
 let r=await p.goto(online?'https://movie.jszzbinfo.cn/cucn/':url.pathToFileURL(path.resolve('CUCN.html')).href,{timeout:60000})
 assert.equal(r.status(),200)
 await p.waitForSelector('#loading',{state:'hidden',timeout:45000})
 let snap=async n=>{await p.screenshot({path:'temp/'+(online?'live-':'')+(phone?'m':'')+n+'.jpg',quality:93,scale:'css',timeout:55000});console.log(n,await p.locator('.pin:visible').allTextContents())}
 assert.equal(await p.locator("canvas").getAttribute("data-materials"),"ready")
 const click=async s=>{let a=p.locator(s);await (phone?a.tap():a.click());await p.waitForTimeout(1350)}
 await p.waitForFunction(()=>document.querySelector('canvas').dataset.actors==='ready',null,{timeout:24000})
 await p.waitForTimeout(500);await snap('arrival')
 assert.equal(await p.locator('#places button').count(),32)
 for(let i of (phone?[24,25,26,27,28,29,30,21,22,23,19,20,0,15,16,17,3,5,2,31,6,7,18]:[24,25,26,27,28,29,30,21,22,23,19,18,20,0,15,16,17,3,5,2,31,6,7,1,4,9,10,11,12,13,14,8,18])){
  await click('#places button[data-id="'+i+'"]')
  await p.waitForFunction(()=>document.querySelector('canvas').dataset.view===document.querySelector('#places .on').innerText)
  await snap(i?'scene'+i:'overview')
 }
 await click('#time button:nth-child(2)');await snap('sunset')
 await click('#time button:nth-child(3)');await snap('night')
 for(let [i,name] of [[2,'rain'],[3,'snow'],[1,'clear']]){
  await click('#weather button:nth-child('+i+')')
  assert.equal(await p.locator('canvas').getAttribute('data-weather'),name)
  await snap(name)
 }
 await click('#tools button:first-child')
 await click('#tools button:nth-child(4)');assert.equal(await p.locator('.pin:visible').count(),0)
 await p.waitForTimeout(1450);await click('#tour');await p.waitForFunction(()=>document.querySelector('#places .on').innerText==='长椅',null,{timeout:80000})
 await click('#tour');if(phone){await p.setViewportSize({width:844,height:390});await snap('landscape')}
 await click('#tools button:last-child');assert(await p.locator('dialog').isVisible())
 console.log('verified',await p.title(),errors);assert.equal(errors.length,0)
 }finally{await b.close()}
})()
