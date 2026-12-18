import numpy as np,cv2
from pathlib import Path
cv2.setNumThreads(3)
al=cv2.imread("earth-earth_daymap.png")
cloud=cv2.imread("earth-earthclouds.jpg",0)
print(al.shape,cloud.shape,flush=True)
Y,X=np.mgrid[:544,:1280].astype('f')
Path("orbit").mkdir(exist_ok=True)
stars=cv2.imread('space0.png')[:336,110:1390]
for i,N in enumerate([144,96,96]):
 if not i:continue
 cx,cy,r=[(570,1540,1220),(1070,510,398),(630,270,217)][i]
 x=(X-cx)/r;y=(Y-cy)/r;rho=np.hypot(x,y);z=np.sqrt(np.maximum(0,1-rho**2))
 a=[.63,.18,.34][i];b=y*np.cos(a)-z*np.sin(a);c=z*np.cos(a)+y*np.sin(a)
 lon=np.arctan2(x,c).astype('f')/np.float32(2*np.pi)+.78
 lat=np.arcsin(np.clip(b,-1,1)).astype('f')/np.float32(np.pi)+.5
 light=np.clip(.37*z-.68*x-.64*y,0,1)[:,:,None]
 sky=cv2.imread('space%d.png'%i)
 rim=(np.maximum(0,(1-z))**4)[:,:,None]
 for n in range(N):
  u=n/N
  def sample(src,rate):
   h,w=src.shape[:2];return cv2.remap(src,((lon+u*rate)*w).astype('f'),(lat*h).astype('f'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype('f')
  base=sample(al,.017)
  if i<2:base=base*.31+base.mean(2)[:,:,None]*np.array([.48,.64,.8],dtype='f')
  clouds=sample(cloud,.018)[:,:,None]/255
  col=(base*(1-clouds)+clouds*235)*(light**.65+.034)+rim*np.array([189,117,47],dtype='f')*(light+.08)+np.array([11,5,1],dtype='f')
  bg=cv2.resize(stars,(1280,544))
  bg[rho<=1]=col[rho<=1].clip(0,255).astype('uint8')
  if i!=0:
   mask=(rho>1)&(rho<1.8)
   bg[mask]=np.clip(bg[mask].astype('f')+((np.exp(-np.maximum(0,rho-1)*30)[:,:,None])*(.15+light)*np.array([246,156,69]))[mask],0,255)
  cv2.imwrite(f'orbit/{i}_{n:03}.jpg',bg,[1,97])


