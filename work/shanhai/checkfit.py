import cv2 as cv,numpy as np,glob
imgs=[]
for name in ['stride3/022','stride3/087','stride3/136','pilot3/045','pilot3/257','pilot3/376']:
 x=cv.imread(name+'.png',-1)
 if x is None:continue
 x=cv.resize(x,(700,298),interpolation=3)
 imgs.append((x[:,:,:3]*(x[:,:,3:]/255)+95*(1-x[:,:,3:]/255)).astype('u1'))
cv.imwrite('fit.jpg',np.vstack([np.hstack(imgs[i:i+2]) for i in range(0,len(imgs)-1,2)]))
