import cv2 as cv,numpy as np,glob
imgs=[]
for name in ['strideX/022','strideX/087','strideX/136','pilotY/045','pilotY/257','pilotY/376']:
 x=cv.imread(name+'.png',-1)
 if x is None:continue
 x=cv.resize(x,(700,298),interpolation=3)
 imgs.append((x[:,:,:3]*(x[:,:,3:]/255)+95*(1-x[:,:,3:]/255)).astype('u1'))
cv.imwrite('fitY.jpg',np.vstack([np.hstack(imgs[i:i+2]) for i in range(0,len(imgs)-1,2)]))


