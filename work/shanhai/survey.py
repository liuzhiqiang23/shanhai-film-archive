from sequence import *
from pathlib import Path
import numpy as np,cv2 as c,sys
c.setNumThreads(2)
imgs=[]
for j,(x,*_) in enumerate(shots[:-1]):
 path=Path('parts/%03d.mp4'%x)
 if not path.exists():continue
 cap=c.VideoCapture(str(path));nn=int(cap.get(7));assert nn==(shots[j+1][0]-x)*24,(x,nn)
 for f in [.08,.87]:
  cap.set(1,int(nn*f));ok,a=cap.read();assert ok
  im=c.resize(a,(224,95),interpolation=c.INTER_AREA);c.putText(im,str(x),(2,14),0,.43,(255,255,255));imgs.append(im)
 cap.release()
print('shots checked',len(imgs)//2)
while len(imgs)%6:imgs.append(np.zeros_like(imgs[0]))
for j in range(0,len(imgs),48):
 c.imwrite('scan%d.jpg'%j,np.vstack([np.hstack(imgs[k:k+6]) for k in range(j,min(j+48,len(imgs)),6)]))
