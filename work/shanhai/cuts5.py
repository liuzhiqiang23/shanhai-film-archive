import cv2 as c,numpy as np
def fr(k,u):
 v=c.VideoCapture('parts5/%03d.mp4'%k);v.set(1,int(v.get(7)*u));a=v.read()[1];v.release()
 return c.resize(a,(480,204),interpolation=3)
c.imwrite('c5.jpg',np.vstack([np.hstack([fr(k,u)for u in (.08,.47,.87)])for k in (118,123,145,155,159,196,198)]))
