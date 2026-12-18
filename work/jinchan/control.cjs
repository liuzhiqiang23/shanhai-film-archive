const {chromium}=require('playwright-core');
(async()=>{let browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']});try{
let p=await browser.newPage({viewport:{width:960,height:660}});p.on('pageerror',console.error);p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,500))})
await p.goto(require('url').pathToFileURL(require('path').resolve('../../outputs/JinChan.html')).href)
await p.waitForSelector('#loading',{state:'detached',timeout:12000})

for(let selector of ['#idle','#light','#spin','#spin','#idle']){
 await p.locator(selector).click()
 console.log(selector,await p.locator(selector).innerText(),await p.locator(selector).getAttribute('class'))
}
await p.mouse.move(466,352);await p.mouse.down();await p.mouse.move(638,358,{steps:9});await p.mouse.up();await p.mouse.wheel(0,-290);await p.waitForTimeout(760);await p.screenshot({path:'view8.jpg'})
}finally{await browser.close()}})()
