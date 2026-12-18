import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
base='../shanhai/assets/ChineseDragon'
v=np.fromfile(base+'.v','f').reshape(-1,8)
print('pos',np.max(abs(v[:,:3]-np.load(base+'.npy'))))
p,ix=np.unique(v[:,:3],axis=0,return_inverse=True)
ix=ix.ravel()
tri=ix[np.fromfile(base+'.i','u4')].reshape(-1,3)
a,b=tri.ravel(),tri[:,[1,2,0]].ravel()
m=coo_matrix((np.ones(len(a)),(a,b)),(len(p),len(p))).tocsr();m=m+m.T
n,l=connected_components(m)
x,y,z=p.T
if __name__=='__main__':
 print(n,len(p))
 for i in np.argsort(-np.bincount(l))[:30]:
  u=p[l==i]*100
  print(i,len(u),u.min(0).round(1),u.max(0).round(1))
