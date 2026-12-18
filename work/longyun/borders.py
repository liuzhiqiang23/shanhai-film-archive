import cv2 as c,numpy as np
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def check(p):
 a=c.imread(str(p),-1)[:,:,3]
 return c.resize(a,(240,102),interpolation=c.INTER_AREA),[np.sum(a[:,0]>100),np.sum(a[:,-1]>100),np.sum(a[0,:]>100),np.sum(a[-1,:]>100)]
with ThreadPoolExecutor(3) as pool:
 frames,borders=zip(*pool.map(check,[Path('wider' if 32<=n<=150 else 'layers')/f'{n:03}.png' for n in range(288)]))
d=np.abs(np.diff(np.array(frames,dtype='f'),axis=0)).mean((1,2))
print('frame count',len(frames),'mean deltas',np.percentile(d,[0,25,50,75,100]),np.argmax(d))
for j in range(4):
 idx=np.where(np.array(borders)[:,j]>0)[0];print(j,idx)
print('peak discontinuities',np.argsort(-abs(np.diff(d)))[:10],np.max(abs(np.diff(d))))

