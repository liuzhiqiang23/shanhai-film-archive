const fs=require('fs'),read=n=>fs.readFileSync(n,'utf8')
const js=require('../../film-lab/node_modules/esbuild').buildSync({entryPoints:['hall.js'],bundle:true,minify:true,write:false}).outputFiles[0].text
fs.writeFileSync('../../../outputs/JinChan-Stage.html',read('template.html').replace('__VOICE__',fs.readFileSync('river.mp3').toString('base64')).replace('__ENV__',read('env.json')).replace('__META__',read('meta.json')).replace('__DATA__',fs.readFileSync('model.gz').toString('base64')).replace('__JS__',()=>js))

