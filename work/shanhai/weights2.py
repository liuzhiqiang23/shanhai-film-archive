import numpy as np,cv2 as cv
from pathlib import Path
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra,connected_components
from scipy.spatial import cKDTree
def ease(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
for name in ['Phoenix','StoneGolem']:
 q=Path('assets/'+name)
 vv=np.fromfile(q.with_suffix('.v'),'f').reshape(-1,8)
 old=np.load(q.with_suffix('.npy'))
 pts,idx=np.unique(vv[:,:3],axis=0,return_inverse=True);idx=idx.ravel()
 X,Y,Z=pts.T
 tri=idx[np.fromfile(q.with_suffix('.i'),'u4')].reshape(-1,3)
 a,b=tri.ravel(),tri[:,[1,2,0]].ravel()
 a,b=np.unique(np.sort(np.stack((a,b),1),1),axis=0).T
 le=np.linalg.norm(pts[a]-pts[b],axis=1)
 mat=coo_matrix((le,(a,b)),(len(X),len(X))).tocsr()
 n,l=connected_components(mat,directed=False)
 print(name,len(pts),n,sorted(np.bincount(l))[-7:])
 if name=='Phoenix':
  def dist(mask):
   return dijkstra(mat,directed=False,indices=np.where(mask)[0],min_only=True)
  wing=dist((abs(X)>.28)&(Z>-.13))
  head=dist((Y<-.132)&(Z>.19)&(abs(X)<.138))
  body=dist((abs(X)<.068)&(Z<.09)|(Z<-.26))
  test=np.isfinite(wing+body+head)
  print('geodesic coverage',test.mean())
  w=np.zeros((len(X),4),'f')
  w[test,0]=ease(.5+(np.minimum(head[test],body[test])-wing[test]+.084)/.21)
  w[test,1]=ease(.5+(np.minimum(wing[test],body[test])-head[test]+.01)/.17)
  if (~test).any():w[~test]=w[test][cKDTree(pts[test]).query(pts[~test])[1]]
  w[:,2]=ease((Y-.07)/.17)*ease((-.06-Z)/.17)
 else:
  orig=np.load('assets/Gbone.npy')[cKDTree(old).query(pts)[1]]
  w=np.stack((orig[:,[13,14,15,21,22,23]].sum(1),orig[:,[14,15,22,23]].sum(1),orig[:,[15,23]].sum(1),orig[:,16:20].sum(1)),axis=1)
  print('raw wrist',np.round(np.percentile(w[(abs(X)>.28)&(Z<-.04)], [0,1,5,50,99],axis=0),2))
  w[:,0]=np.maximum(w[:,0],ease((abs(X)-.173)/.066)*ease((.245-Z)/.084))
  w[:,1]=np.maximum(w[:,1],ease((abs(X)-.17)/.079)*ease((.146-Z)/.107))
  w[:,2]=np.maximum(w[:,2],ease((abs(X)-.19)/.076)*ease((.012-Z)/.061))
  w[:,2]=np.minimum(w[:,2],w[:,1])
  w[:,1]=np.minimum(w[:,1],w[:,0])
  w[:,3]*=1-w[:,0]
  w[:,:3]*=ease((Z[:,None]+.36)/.125)
 # Smooth the joint boundary in mesh space, including split UV seams
 sm=coo_matrix((np.ones(len(a)),(a,b)),shape=mat.shape).tocsr()
 sm=sm+sm.T;total=sm.sum(1).A
 for k in range(13):w=(sm@w+2*w)/(2+total)
 w=ease((w-.055)/.89).astype('f')
 w[idx].tofile(q.with_suffix('.bind'))
 np.save(str(q)+'-bind.npy',w[cKDTree(pts).query(old)[1]])
 pictures=[]
 for axis in [0,1]:
  im=np.zeros((580,580,3),'u1');x,y=((pts[:,[axis,2]]*[550,-550]+290).astype(int)).T
  im[y,x]=np.clip(w[:,:3]*210+43,0,255)
  pictures.append(im)
 cv.imwrite(name+'-weights.png',np.hstack(pictures))
