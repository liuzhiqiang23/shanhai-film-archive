const {chromium}=require('playwright');
const fs=require('node:fs');
(async()=>{
const browser=await chromium.launch({channel:'msedge',headless:true});
try{
const page=await browser.newPage({viewport:{width:1000,height:600}});
page.on('pageerror',e=>console.log('Page error',e.message.slice(0,620)));
page.on('console',m=>{if(m.type()==='error') console.log('ERROR',m.text().slice(0,720))});
await page.setContent(fs.readFileSync('lake.html','utf8'));
await page.waitForFunction(()=>document.title.includes('就绪')||document.title==='加载失败',{},{timeout:25000});
console.log(await page.title(),await page.locator('#note').innerText());
if((await page.title())==='加载失败')return;
await page.screenshot({path:'daytest.png'});
await page.mouse.move(710,209);await page.mouse.down();await page.mouse.move(550,276,{steps:3});await page.mouse.up();
await page.mouse.wheel(0,-60);
await page.getByRole('button',{name:'入夜'}).click();
await page.getByRole('button',{name:'听词'}).click();
await page.waitForFunction(()=>document.querySelector('audio').currentTime>2.2);
console.log('audio',await page.locator('audio').evaluate(e=>[e.duration,e.currentTime,e.paused]));
console.log(await page.locator('#dock').innerText());
await page.screenshot({path:'nighttest.png'});
await page.getByRole('button',{name:'环游'}).click();
await page.getByRole('button',{name:'暂停'}).click();
await page.getByRole('button',{name:'停下'}).click();
await page.getByRole('button',{name:'复位'}).click();
await page.setViewportSize({width:390,height:824});await page.waitForTimeout(1000);await page.screenshot({path:'phone.png'});
console.log('Reset',await page.locator('#dock').innerText());
}finally{await browser.close()}
})().catch(e=>{console.error(e.message);process.exitCode=1})
