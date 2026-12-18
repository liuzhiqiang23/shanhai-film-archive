const {chromium}=require('playwright-core');
(async()=>{let browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']});try{
let p=await browser.newPage({viewport:{width:960,height:660}});p.on('pageerror',console.error);p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,500))})
await p.goto(require('url').pathToFileURL(require('path').resolve('../../outputs/JinChan.html')).href)
await p.waitForSelector('#loading',{state:'detached',timeout:12000})
for(let [i,s] of ['','面部','腰扣','背饰','灰模对照','远观','全景'].entries()){
if(s)await p.getByText(s,{exact:true}).click()
if(i===6){await p.locator('#clay').click();await p.setViewportSize({width:390,height:820})}
await p.waitForTimeout(1350);await p.screenshot({path:'view'+i+'.jpg'});console.log(i)}
}finally{await browser.close()}})()
