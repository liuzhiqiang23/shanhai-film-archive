const {chromium}=require('playwright-core');
(async()=>{let browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']});try{
let p=await browser.newPage({viewport:{width:960,height:660}});p.on('pageerror',console.error);p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,500))})
await p.goto(require('url').pathToFileURL(require('path').resolve('../../outputs/JinChan.html')).href)
await p.waitForSelector('#loading',{state:'detached',timeout:12000})


await p.mouse.move(522,278)
await p.mouse.click(522,278)
await p.waitForTimeout(950)
console.log('belly',await p.locator('section .on').allInnerTexts())
await p.mouse.click(522,401)
await p.waitForTimeout(1100)
console.log('coin',await p.locator('section .on').allInnerTexts())
await p.mouse.click(528,135)
await p.waitForTimeout(1700)
console.log('head',await p.locator('section .on').allInnerTexts(),await p.locator('#note').innerText())
}finally{await browser.close()}})()
