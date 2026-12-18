from pathlib import Path
s=Path('test.cjs').read_text(encoding='utf-8-sig')
s=s[:s.index('if(window.closeShot)')]+"""if(window.closeShot){let obj=shot==="flask"?bar:token,p=obj.getWorldPosition(new V());let d=new V(...window.closeShot);cam.position.copy(p).add(d);cam.lookAt(p)}"""+s[s.index('R.render(scene,cam);return'):]
s=s[:s.index('for(let [k,ts]')]+"""for(let [k,ts] of Object.entries({coin:[1.87],flask:[1.29,2.16,3.4,5.85]}))for(let t of ts){
let views=[[0,0,4.7],[-4,.8,1.5],[4,0,1.75],[0,-4,1.5],[0,3,3],[0,0,-4]]
for(let i=0;i<6;i++){await p.evaluate(a=>window.closeShot=a,views[i]);await snap(t,k,k+t+'_'+i+'.jpg')}}
}finally{await b.close()}})()
"""
Path('angles.cjs').write_text(s,encoding='utf8')

