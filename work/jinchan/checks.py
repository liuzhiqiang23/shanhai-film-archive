from pathlib import Path
s=Path('sample.cjs').read_text(encoding='utf-8-sig').replace('seconds=t;preset(shot,true)','seconds=t;active=shot;age=t;level=shot==="talk"?.95:0;preset(shot==="talk"?1:0,true)').replace('width:960,height:720','width:540,height:480')
s=s[:s.index('if(!process.argv')]+"""for(let [k,ts] of Object.entries({'':[.1,6.8,14.4,20],'flask':[1.4,2.1,3.4,5.55],'walk':[.66,1.44,2.23],'talk':[2]}))for(let t of ts)await snap(t,k,'c'+k+t+'.jpg')
}finally{await b.close()}})()
"""
Path('checks.cjs').write_text(s,encoding='utf8')
