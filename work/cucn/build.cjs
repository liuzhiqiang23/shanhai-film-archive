const fs=require('fs'),path=require('path'),es=require('esbuild')
const code=es.buildSync({entryPoints:['campus.js'],nodePaths:(process.env.NODE_PATH||'').split(path.delimiter),loader:{'.webp':'dataurl','.glb':'dataurl'},bundle:true,format:'iife',minify:true,write:false}).outputFiles[0].text
const license=fs.readFileSync(path.resolve(require.resolve('three'),'../../LICENSE'),'utf8')
const page=fs.readFileSync('page.in','utf8').replace('/*APP*/',()=>code).replace('LICENSE',()=>license+'\n'+fs.readFileSync('actors/NOTICE.txt','utf8'))
fs.writeFileSync('CUCN.html',page)
console.log(Buffer.byteLength(page))
