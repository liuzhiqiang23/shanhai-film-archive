from mesh import *
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline
from scipy.sparse.csgraph import dijkstra
from scipy.ndimage import gaussian_filter1d
path=np.load('../shanhai/assets/spinelink.npy')
P=CubicSpline(np.arange(33),path)(np.linspace(0,32,641))
q=cKDTree(P).query(p)[1]/20
den=m.sum(1).A1
def blur(v,steps,stick=.02):
 orig=v.copy()
 for j in range(steps):v=(m@v+v+orig*stick)/(den+1+stick)
 return v
def smooth(a):
 a=np.clip(a,0,1);return a*a*(3-2*a)
# Distances on the welded surface avoid transferring skin weights between neighbouring toes and ribs.
r,c=m.nonzero();g=coo_matrix((np.linalg.norm(p[r]-p[c],axis=1),(r,c)),shape=m.shape).tocsr()
def dist(points):
 return dijkstra(g,indices=cKDTree(p).query(np.asarray(points))[1],min_only=True,directed=False)
q[(y<-.08)&(z>.044)]=0
q[(y>.27)&(z>.1)]=np.maximum(q[(y>.27)&(z>.1)],30)
q=blur(q,135,.052)
extras=[]
for side in [-1,1]:
 for hind in (False,True):
  if not hind:
   tip=(side*.156,-.463,-.081);basept=(side*.081,-.25,-.177);idx=7
   elbow=(side*.14,-.29,-.196)
   if side<0:
    seeds=(y<-.393)&(z<0);tip=(-.044,-.451,-.096);elbow=(-.125,-.298,-.16)
   else:
    seeds=(y<0)&(z<-.316);tip=(.085,-.274,-.35);elbow=(.139,-.152,-.245)
  else:
   tip=(side*.143,.154,-.358);basept=(side*.071,.259,-.213);idx=21
   elbow=(side*.124,.27,-.266)
   seeds=(side*x>.097)&(z<-.287)&(y>.05)
  D=dijkstra(g,indices=np.flatnonzero(seeds),min_only=True,directed=False)
  w=blur(smooth((.132-D)/.102),65)
  fore=blur(smooth((.067-D)/.066),62)
  q=q*(1-w)+w*idx
  extras.append((w,fore,idx,basept,elbow,tip))
# Smooth cubic B spline skinning along the chain.
u=np.clip(q-.5,0,31)
u[(y<-.095)&(z>.061)]=0
u=blur(u,35,.14)
w=np.zeros((len(u),40),'f')
for i in range(32):
 d=abs(i-u)
 w[:,i]=np.where(d<1,(4-6*d*d+3*d**3)/6,np.maximum(0,2-d)**3/6)
w[:,1]*=smooth(u/.6)
w/=w.sum(1)[:,None]
for j,(amt,end,*_) in enumerate(extras):
 w[:,:32]*=1-amt[:,None]
 w[:,32+2*j]=amt*(1-end)
 w[:,33+2*j]=amt*end
w[w<.002]=0;w/=w.sum(1)[:,None]
print(w.sum(0).astype(int))
np.save('weights.npy',w[cKDTree(p).query(np.load(base+'.npy'))[1]])
np.save('legs.npy',np.array([e[3:] for e in extras]))


