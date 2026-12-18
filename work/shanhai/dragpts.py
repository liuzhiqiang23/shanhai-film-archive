import numpy as np,cv2 as cv
p=np.fromfile('assets/ChineseDragon.v','f').reshape(-1,8)[:,:3]
im=np.zeros((840,1050,3),'u1')
for i in [0,1]:
 x,y=((p[:,[1,2 if i==0 else 0]]*[950,-950]+[525,375+242*i]).astype(int)).T
 im[y,x]=[170,200,219]
for i in range(-5,6):
 cv.line(im,(525+i*95,0),(525+i*95,839),(66,66,66))
 cv.putText(im,str(i),(525+i*95,25),0,.55,(20,125,250))
for y in range(-3,4):cv.line(im,(0,375-y*95),(1049,375-y*95),(78,78,55))
cv.imwrite('dragpts.jpg',im)

