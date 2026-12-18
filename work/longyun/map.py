import numpy as np,cv2 as cv
p=np.load('../shanhai/assets/ChineseDragon.npy')
print(p.shape,p.min(0),p.max(0))
im=np.zeros((1880,1260,3),np.uint8)
for k in range(2):
 x=(p[:,1]*1160+630).astype(int);y=(470+940*k-p[:,2-2*k]*1160).astype(int)
 im[y,x]=[200,222,234]
 for i in range(-10,11):
  a=630+i*58;cv.line(im,(a,k*940),(a,k*940+939),(84,42,15))
  cv.putText(im,str(i*5),(a,938+k*940),0,.46,(202,180,150))
 for j in range(-8,9):
  a=470-j*58+940*k;cv.line(im,(0,a),(1259,a),(84,42,15));cv.putText(im,str(j*5),(10,a-2),0,.45,(202,180,150))
cv.imwrite('grid.png',im)
import moderngl as gl
print(gl.create_context(standalone=True).info['GL_RENDERER'])



