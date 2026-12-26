// Run with Chrome on the target GPU. Benchmarks the interactive page only.
const {chromium}=require('playwright-core'),path=require('node:path'),url=require('node:url'),assert=require('node:assert/strict')
const fs=require('node:fs')
const names={0:'湖上',4:'芳桥',10:'紫峰',14:'花径',15:'柳岸',16:'小叙'}
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',args:['--force_high_performance_gpu']})
 try{
  const hd=process.argv.includes('hd'),live=process.argv.includes('live'),errors=[]
  const page=await browser.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:hd?1:2})
  const run=(live?'live':'local')+(hd?'-hd':'-uhd')
  page.setDefaultTimeout(180000)
  page.on('pageerror',e=>errors.push(e.message))
  page.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,450))})
  const base=live?'https://movie.jszzbinfo.cn/xuanwu/':url.pathToFileURL(path.resolve('index.html')).href
  await page.goto(base+'?quality=high&v=lake4')
  await page.waitForSelector('main canvas[data-actors="ready"]',{state:'attached'})
  await page.waitForSelector('#loading[hidden]',{state:'attached'})
  const info=await page.evaluate(()=>{
   const c=document.querySelector('main canvas'),gl=c.getContext('webgl2')
   const ext=gl.getExtension('WEBGL_debug_renderer_info')
   return {gpu:ext?gl.getParameter(ext.UNMASKED_RENDERER_WEBGL):'unknown',size:[gl.drawingBufferWidth,gl.drawingBufferHeight],...c.dataset}
  })
  console.log(info)
  assert.deepEqual(info.size,hd?[1920,1080]:[3840,2160])
  assert.equal(info.quality,'high');assert.equal(info.reflection,info.size.join('x'))
  assert(!info.gpu.includes('SwiftShader'))
  const ids=process.argv.filter(s=>/^\d+$/.test(s)).map(Number)
  const rows=[]
  for(const id of (ids.length?ids:[0,4,10,14,15,16])){
   if(id)await page.locator('nav button').nth(id).click()
   const time=id===10?2:id===14?0:1
   await page.locator('#time button').nth(time).click()
   await page.waitForTimeout(4100)
   const sample=await page.evaluate(()=>new Promise(resolve=>{
    const times=[]
    function frame(t){
     times.push(t)
     if(t-times[0]<4800||times.length<41)return requestAnimationFrame(frame)
     const dt=times.slice(1).map((s,i)=>s-times[i]).sort((a,b)=>a-b)
     const q=p=>Number(dt[Math.min(dt.length-1,Math.floor(dt.length*p))].toFixed(2))
     resolve({samples:dt.length,avgFPS:Number((1000*dt.length/(t-times[0])).toFixed(1)),medianMS:q(.5),p95MS:q(.95)})
    }
    requestAnimationFrame(frame)
   }))
   rows.push({id,name:names[id],time,...sample});console.log(id,names[id],sample)
   if(process.argv.includes('still')){
    await page.click('#hide');await page.waitForTimeout(200)
    await page.screenshot({path:'../'+run+'-'+id+'.png',scale:'device'})
    await page.click('#clean')
   }
   assert.deepEqual(errors,[])
  }
  fs.writeFileSync('../'+run+'.json',JSON.stringify({info,rows},null,2))
 }finally{await browser.close()}
})()
