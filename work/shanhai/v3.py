import sys,os
sys.path.insert(0,os.getcwd())
import movie,film,cv2,numpy as np
import inspect
exec(inspect.getsource(movie.frame).replace('and not poster','and False').replace('opening=1. if poster','opening=0. if True'),movie.__dict__)
movie.lines=[]
movie.diss=[.0001]*22
old=film.setup
def scene(t,j):
 a=list(old(t,j));a[-2]=[]
 return tuple(a)
film.setup=scene
for k,(t,l,r) in enumerate([(48.2,120,1),(24.22,96,1.2),(48.34,1,1),(3.4,1,1),(85.04,1,1)]):
 for i in range(l):
  movie.frame(t+i/24*r,False)
  a=np.frombuffer(movie.out.read(components=4),np.uint8).reshape(1080,1920,4)[::-1, :,2::-1]
  cv2.imwrite('../shanhai/final%d_%03d.jpg'%(k,i),cv2.resize(a,(1280,720)),[1,96])



