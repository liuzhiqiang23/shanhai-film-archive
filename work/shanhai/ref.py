import cv2,numpy as np
for name,k,base in [('ChineseDragon',148,'valley/060.png'),('Phoenix',0,'fire.png')]:
 im=cv2.imread(base);im=cv2.resize(im,(1280,720))
 im=cv2.GaussianBlur(im,(0,0),3)
 if k:im=cv2.convertScaleAbs(im,alpha=.61,beta=4)
 a=cv2.imread(name+'B/%03d.png'%k,-1)
 a=cv2.copyMakeBorder(a,88,88,0,0,cv2.BORDER_CONSTANT)
 alpha=a[:,:,3:]/255
 im=im*(1-alpha)+a[:,:,:3]*alpha
 cv2.imwrite(name+'Ref.jpg',im.astype('uint8'),[1,98])
 cv2.imwrite(name+'small.jpg',cv2.resize(im,(480,270)).astype('uint8'))

