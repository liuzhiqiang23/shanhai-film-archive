import numpy as np,cv2 as c,sys
from pathlib import Path
im=[]
for path in sorted(Path(sys.argv[1]).glob('*png')):
 p=c.imread(str(path),-1)
 if p is None:continue
 if p.shape[2]==4:
  alpha=p[:,:,3:]/255.
  p=(p[:,:,:3]*alpha+np.array([172,152,134])*(1-alpha)).astype('u1')
 p=c.resize(p,(380,162),interpolation=c.INTER_AREA)
 c.putText(p,path.stem,(10,19),0,.48,(255,255,255),1,c.LINE_AA);im.append(p)
if im:c.imwrite('show.jpg',np.vstack([np.hstack(im[i:i+4]) for i in range(0,len(im)-3,4)]))
