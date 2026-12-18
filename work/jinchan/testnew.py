from pathlib import Path
s=Path('qa.cjs').read_text(encoding='utf-8-sig')
s=s[:s.index('for(let [i')]+"""
for(let [i,k] of ['coin','puff','walk','flask','talk'].entries()){
 await p.locator('[data-act='+k+']').click()
 await p.waitForTimeout([1700,1420,1540,3350,1540][i])
 console.log(k,await p.locator('[data-act='+k+']').getAttribute('class'),await p.locator('#note').innerText())
 await p.screenshot({path:'view'+(11+i)+'.jpg'})
}
await p.locator('#idle').click();await p.locator('#idle').click()
await p.setViewportSize({width:390,height:844});await p.getByText('全景',{exact:true}).click();await p.waitForTimeout(1200);await p.screenshot({path:'view17.jpg'})
"""+s[s.index('}finally'):]
Path('testnew.cjs').write_text(s,encoding='utf8')
s=Path('sample.cjs').read_text(encoding='utf8').replace('seconds=t;preset(shot,true)','seconds=t%24;active=shot;age=t<31?t-24:t-31;preset(0,true)').replace('width:960,height:720','width:1080,height:900').replace('i<288','i<912').replace('i<98||i>=223?0:1',"""i<576?'':i<744?'flask':'walk'""").replace("'take","'motionframes")
Path('show.cjs').write_text(s,encoding='utf8')
