const {chromium}=require('playwright-core');
(async()=>{let browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']});try{
let p=await browser.newPage({viewport:{width:960,height:660}});p.on('pageerror',console.error);p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,500))})
await p.goto(require('url').pathToFileURL(require('path').resolve('../../outputs/JinChan.html')).href)
await p.waitForSelector('#loading',{state:'detached',timeout:12000})

for(let [i,k] of ['coin','puff','walk','flask','talk'].entries()){
 await p.locator('[data-act='+k+']').click()
 await p.waitForTimeout([1700,1420,1540,3350,1540][i])
 console.log(k,await p.locator('[data-act='+k+']').getAttribute('class'),await p.locator('#note').innerText())
 await p.screenshot({path:'view'+(11+i)+'.jpg'})
}
await p.locator('#idle').click();await p.locator('#idle').click()
await p.setViewportSize({width:390,height:844});await p.getByText('全景',{exact:true}).click();await p.waitForTimeout(1200);await p.screenshot({path:'view17.jpg'})
}finally{await browser.close()}})()
