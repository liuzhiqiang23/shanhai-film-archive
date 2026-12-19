const fs=require('fs'),path=require('path'),es=require('esbuild');
const src=es.buildSync({entryPoints:['stage.js'],nodePaths:(process.env.NODE_PATH||'').split(path.delimiter),bundle:true,format:'iife',minify:true,write:false}).outputFiles[0].text;
const license=fs.readFileSync(path.resolve(require.resolve('three'),'../../LICENSE'),'utf8');
const page=fs.readFileSync('index.in','utf8').replace('/*CODE*/',()=>src).replace('LICENSE',()=>license);
fs.writeFileSync('Jade-Stage.html',page);
console.log(page.length);
