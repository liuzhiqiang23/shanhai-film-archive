import numpy as np,cv2 as cv
from scipy.sparse import coo_matrix
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline
pts,ind=np.unique(np.fromfile('assets/ChineseDragon.v','f').reshape(-1,8)[:,:3],axis=0,return_inverse=True)
ind=ind.ravel();tri=ind[np.fromfile('assets/ChineseDragon.i','u4')].reshape(-1,3)
a,b=tri.ravel(),tri[:,[1,2,0]].ravel()
x,y,z=pts.T
m=coo_matrix((np.ones(len(a)),(a,b)),(len(x),len(x))).tocsr();m=m+m.T
c=np.array([[-.24,.151],[-.22,.05],[-.279,-.09],[-.269,-.204],[-.169,-.223],[-.07,-.154],[.044,-.045],[.132,-.044],[.236,-.168],[.326,-.235],[.418,-.163],[.395,-.081],[.33,.023],[.351,.094],[.443,.158]])
p=CubicSpline(np.arange(len(c)),c)(np.linspace(0,len(c)-1,500))
arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
path=np.column_stack([np.zeros(33)]+[np.interp(np.linspace(0,arc[-1],33),arc,j) for j in p.T])
ds,idx=cKDTree(p).query(pts[:,1:]);q=arc[idx]/arc[-1]
head=(y<-.08)&(z>.05)
q[head]=0
q[(y<-.285)&(z<-.045)]=.23
q[(y>.23)&(z<-.13)&(abs(x)>.108)]=.675
fixed=q.copy()
den=m.sum(1).A1
for i in range(136):q=(m@q+q*1.3+fixed*.032)/(den+1.332)
w=np.zeros((len(x),4),'f');w[:,0]=q*31.999
w[ind].tofile('assets/ChineseDragon.bind')
np.save('assets/spinelink.npy',path)
im=np.zeros((530,680,3),'u1')
u,v=((pts[:,1:]*[630,-630]+[340,260]).astype(int)).T
im[v,u]=cv.applyColorMap((q*255).astype('u1'),cv.COLORMAP_TURBO)[:,0,:]
cv.imwrite('spline.jpg',im)

