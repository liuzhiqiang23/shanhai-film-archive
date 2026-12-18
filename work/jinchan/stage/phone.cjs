const {chromium}=require('playwright-core');
(async()=>{
const b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']})
try{
const p=await b.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true,deviceScaleFactor:2})
const errors=[]
p.on('pageerror',e=>errors.push(e.message))
p.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,200))})
let url=process.argv[2]||require('url').pathToFileURL(require('path').resolve('../../../outputs/JinChan-Mobile.html')).href
let r=await p.goto(url,{timeout:90000})
console.log(r.status(),await p.title())
await p.waitForSelector('#loading',{state:'detached',timeout:25000})
const snap=async name=>{await p.waitForTimeout(550);await p.screenshot({path:name+'.jpg',quality:91,scale:'css'})}
if(process.argv[2]==='poster'){return}
await snap('phone')
await p.tap('#detail'); await snap('phone-hand')
await p.tap('#switch');await p.locator('#position').fill('1.8')
await p.setViewportSize({width:844,height:390});await snap('phone-side')
await p.tap('#detail');await snap('phone-wide')
await p.setViewportSize({width:360,height:740});await p.tap('[data-act=talk]');await p.waitForTimeout(1100);await snap('phone-talk')
console.log('errors',errors)
}finally{await b.close()}
})()
