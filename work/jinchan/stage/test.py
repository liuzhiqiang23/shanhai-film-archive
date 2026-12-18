from pathlib import Path
p=Path('update.py');p.write_text(p.read_text(encoding='utf-8-sig').replace('../../../film-lab','../../film-lab'),encoding='utf8')
s=Path('show.cjs').read_text(encoding='utf-8-sig').replace('../film-lab','../../film-lab').replace('../../outputs/JinChan.html','../../../outputs/JinChan-Stage.html').replace('width:1080,height:900','width:660,height:560')
s=s.replace('seconds=t%24;active=shot;age=t<31?t-24:t-31;preset(0,true)','seconds=t;active=shot;age=t;preset(0,true);playing=true;last=t*1000-42;').replace('R.render(scene,cam);return',"""root.updateMatrixWorld(true);if(window.closeShot){let obj=shot==="flask"?bar:token,p=obj.getWorldPosition(new V());cam.position.copy(p).add(new V(window.closeShot,1,4.9));cam.lookAt(p)}R.render(scene,cam);return""")
s=s[:s.index('if(!process.argv')]+"""for(let [k,ts] of Object.entries({'':[.1,14.2],coin:[2],flask:[1.35,2.15,3.4],walk:[1.35]}))for(let t of ts)await snap(t,k,k+t+'.jpg')
for(let x of [-2,2]){await p.evaluate(a=>window.closeShot=a,x);await snap(2,'coin','m'+x+'.jpg');await snap(3.4,'flask','f'+x+'.jpg')}
}finally{await b.close()}})()
"""
Path('test.cjs').write_text(s,encoding='utf8')
