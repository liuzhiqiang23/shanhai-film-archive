from pathlib import Path
x=Path('edit.py').read_text(encoding='utf-8-sig')
x=x.replace("read('gorge',i-","read('detail',i-").replace("read('face',n)","read('portrait',n)").replace("a=tint(a,[.89,.84,.88])","a=tint(a,[.98,.91,.91])").replace("def read(name,k):return cv.imread(f'{name}/{k:03}.png',-1)", """def read(name,k):
 path=Path(f'{name}/{k:03}.png')
 if name in ('portrait','detail'):
  import time
  for _ in range(180):
   if path.exists() and time.time()-path.stat().st_mtime>.4:break
   time.sleep(2)
 a=cv.imread(str(path),-1)
 if a is None:raise ValueError(path)
 return a""").replace('../../outputs/Shanhai-65s.mp4','Shanhai-master.mp4')
Path('master.py').write_text(x,encoding='utf-8')

