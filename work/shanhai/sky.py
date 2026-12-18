import numpy as np,cv2
rng=np.random.default_rng(201)
W,H=1500,820
Y,X=np.mgrid[:H,:W].astype('f')
def noise():
 z=sum(cv2.resize(rng.standard_normal((2**i,2**(i+1))).astype('f'),(W,H),interpolation=cv2.INTER_CUBIC)*.77**i for i in range(2,11))
 return (z-z.mean())/z.std()
def color(c):return np.array(c,dtype='f')
def save(n,a):cv2.imwrite(n+'.png',np.clip(a,0,255).astype('uint8')[:,:,::-1])
n=noise();cl=noise()
for i in range(3):
 cx,cy,r=[(670,1780,1300),(1210,600,440),(795,431,311)][i]
 d=np.hypot(X-cx,Y-cy)
 edge=np.maximum(0,d-r)
 space=color([2,6,14])+np.maximum(0,1+cl[:,:,None])**2*color([.81,1.5,2.2])
 for j in range(2400):
  x,y=rng.integers((0,0),(W,H));l=rng.uniform(25,200);cv2.circle(space,(x,y),int(j%40==0),(l,l*.99,l))
 z=np.sqrt(np.maximum(0,1-(d/r)**2))
 light=np.clip(.36*z-.55*(X-cx)/r-.78*(Y-cy)/r,0,1)[:,:,None]
 atm=(np.exp(-edge/29)*.34+.8*np.exp(-edge/5))[:,:,None]
 sea=color([10,56,88] if i==2 else [73,63,58])
 land=color([63,111,83] if i==2 else [151,121,85])
 tex=sea+(land-sea)*np.clip((n[:,:,None]-.08)*5,0,1)+np.maximum(0,cl[:,:,None]+.1)**1.6*49+n[:,:,None]*9
 world=(tex+color([85,150,218])*np.exp(-z[:,:,None]*6))*light**1.3+color([3,9,17])
 rim=color([112,186,255])*atm*(.08+light)
 img=np.where((d<r)[:,:,None],world,space+rim)
 halo=np.exp(-np.hypot(X-(cx-r*.58),Y-(cy-r*.813))/105)[:,:,None]
 save('space'+str(i),img+halo*color([255,197,120]))
save('ash',color([4,11,18])+np.clip(1+n[:,:,None],0,4)*color([4,11,12])+np.exp(-np.hypot(X-740,Y-390)/290)[:,:,None]*color([25,55,53]))
save('fire',color([12,6,15])+np.maximum(0,cl[:,:,None]+.6)**1.3*color([19,6,4])+np.exp(-np.hypot(X-760,Y-372)/285)[:,:,None]*color([212,95,29]))

