import numpy as np,cv2 as cv
rows=[]
for n in ['ChineseDragon','Phoenix','StoneGolem','Imperial']:
 p=np.load('assets/'+n+'.npy')
 lst=[]
 for d in [0,1]:
  a=np.zeros((460,460,3),np.uint8);x,y=((p[:,[d,2]]*[400,-400]+230).astype(int)).T
  a[y,x]=[255,195,90]
  for i in range(30,431,40):
   cv.line(a,(i,0),(i,459),(64,64,64));cv.line(a,(0,i),(459,i),(64,64,64));cv.putText(a,str((i-230)//40),(i,22),0,.5,(255,255,255))
  lst.append(a)
 rows.append(np.hstack(lst))
 for i in range(3 if n!='Imperial' else 1):
  print(n,i,cv.resize(cv.imread('assets/'+n+str(i)+'.png'),(1,1),interpolation=cv.INTER_AREA))
cv.imwrite('points.jpg',np.vstack(rows[:3]))
