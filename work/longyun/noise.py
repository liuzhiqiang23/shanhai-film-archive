import numpy as np
from scipy.ndimage import zoom
rng=np.random.default_rng(923)
N=128
def field():
 v=np.zeros((N,N,N),'f')
 for i in range(5):
  d=8<<i
  a=rng.standard_normal((d,d,d),dtype='f')
  v+=zoom(a,N/d,order=3,mode='grid-wrap',grid_mode=True)*.53**i
 return np.clip(v*46+128,0,255).astype('u1')
np.stack([field(),field()],axis=3).tofile('mist.vol')
