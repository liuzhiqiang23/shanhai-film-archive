const {chromium}=require('playwright-core'),assert=require('assert'),fs=require('fs')
const fixture=(animated)=>{
const geo=new (require('three').TetrahedronGeometry)(1),pos=geo.attributes.position.array
const bin=Buffer.concat([Buffer.from(pos.buffer),Buffer.from(new Float32Array([0,.8,1.6,0,0,0,0,.25,0,0,0,0,1,1,1,.72,1,.72,1,1,1]).buffer)])
const json={asset:{version:'2.0'},scene:0,scenes:[{nodes:[0]}],nodes:[{mesh:0}],meshes:[{primitives:[{attributes:{POSITION:0}}]}],buffers:[{byteLength:bin.length}],bufferViews:[{buffer:0,byteLength:pos.byteLength},{buffer:0,byteOffset:pos.byteLength,byteLength:84}],accessors:[{bufferView:0,componentType:5126,count:pos.length/3,type:'VEC3',min:[-1,-1,-1],max:[1,1,1]},{bufferView:1,componentType:5126,count:3,type:'SCALAR',min:[0],max:[1.6]},...[12,48].map(byteOffset=>({bufferView:1,byteOffset,componentType:5126,count:3,type:'VEC3'}))]}
if(animated)json.animations=['translation','scale'].map((path,i)=>({name:path,channels:[{sampler:0,target:{node:0,path}}],samplers:[{input:1,output:i+2}]}))
let j=Buffer.from(JSON.stringify(json));j=Buffer.concat([j,Buffer.alloc((4-j.length%4)%4,32)])
return Buffer.concat([Buffer.from(new Uint32Array([0x46546c67,2,28+j.length+bin.length,j.length,0x4e4f534a]).buffer),j,Buffer.from(new Uint32Array([bin.length,0x004e4942]).buffer),bin])}
;(async()=>{
const b=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']})
try{
const p=await b.newPage({viewport:{width:1080,height:785},hasTouch:true})
p.setDefaultTimeout(27000)
const errors=[]
p.on('pageerror',e=>{console.error(e);errors.push(e.message)})
p.on('console',m=>{if(m.type()==='error')errors.push(m.text());console.log(m.text().slice(0,200))})
await p.goto(require('url').pathToFileURL(require('path').resolve('Jade-Stage.html')).href)
const snap=async n=>{await p.waitForTimeout(450);await p.screenshot({path:n+'.jpg',quality:93})}
await snap('stage');await p.tap('#modes button:nth-child(3)');await p.tap('#play');assert.equal(await p.title(),'翠曜星仪 · 三维场景预览')
await p.setViewportSize({width:390,height:844});await snap('phone')
await p.tap('#play');await p.tap('#auto')
for(let animated of [true,false]){
await p.setInputFiles('input',{name:'test.glb',mimeType:'model/gltf-binary',buffer:fixture(animated)})
await p.waitForFunction(()=>document.querySelector('h1').innerText==='test')
console.log(await p.innerText('#hint'),await p.innerText('#modes'))
assert.equal(await p.locator('#modes button').count(),animated?2:1)
if(animated){
await p.waitForFunction(()=>document.querySelector('#modes .on').innerText==='scale',null,{timeout:65000})
console.log('random animation changed')
await p.tap('#modes button:first-child');await p.tap('#reset')
}
await p.tap('#load')}
await p.setViewportSize({width:844,height:390});await snap('side')
console.log('errors',errors);assert.equal(errors.length,0)
}finally{await b.close()}
})()
