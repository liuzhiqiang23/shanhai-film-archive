from pathlib import Path
s=Path('test.cjs').read_text(encoding='utf8')
s=s[:s.index('let src=')]+"""let src=fs.readFileSync('hall.js','utf8').replaceAll('\\r','').replace('utter=talk?voice.currentTime:0','utter=talk?window.lineTime:0').split('R.setAnimationLoop(now=>{')[0]+fs.readFileSync('capture.txt','utf8')+'\\n}\\nstart().catch(console.error)'
"""+s[s.index('let js='):]
s=s.replace('width:660,height:560','width:1080,height:900')
s=s[:s.index('for(let [k,ts]')]+"""fs.mkdirSync('movie',{recursive:true})
for(let i=0;i<30*24;i++){await snap(i/24,'take','movie/'+String(i).padStart(3,'0')+'.jpg');if(i%72===0)console.log(i)}
}finally{await b.close()}})()
"""
Path('capture.cjs').write_text(s,encoding='utf8')

