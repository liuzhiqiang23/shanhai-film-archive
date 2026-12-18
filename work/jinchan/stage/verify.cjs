const {chromium}=require('playwright-core');
(async()=>{let b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']});try{
let p=await b.newPage({viewport:{width:1080,height:810}});p.on('pageerror',console.error);p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,600))})
await p.goto(require('url').pathToFileURL(require('path').resolve('../../../outputs/JinChan-Stage.html')).href)
await p.waitForSelector('#loading',{state:'detached',timeout:12000})
let snap=async name=>{await p.waitForTimeout(480);await p.screenshot({path:name+'.jpg',quality:92})}
await snap('hero')
await p.click('#detail');await snap('flask')
await p.mouse.move(550,421);await p.mouse.down();await p.mouse.move(906,415,{steps:7});await p.mouse.up();await snap('reverse')
await p.locator('#position').fill('1.27');await snap('contact')
await p.click('#switch');await snap('coin')
await p.click('#playback');await p.waitForTimeout(440);await p.click('#playback')
console.log(await p.locator('#timeText').innerText());await p.click('#detail');await p.click('[data-act=talk]');await snap('speak');await snap('talk')
await p.click('[data-act=walk]');await snap('step')
await p.setViewportSize({width:390,height:844});await p.click('#detail');await snap('mobile')
}finally{await b.close()}})()
