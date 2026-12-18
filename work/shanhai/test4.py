import cv2 as c, numpy as np
def img(k,t):
 path=('retake4/' if k in (65,69,75,83) else 'parts4/')+f'{k:03d}.mp4'
 v=c.VideoCapture(path);v.set(1,int(v.get(7)*t));a=v.read()[1];v.release()
 return c.resize(a,(480,204),interpolation=3)
c.imwrite('chk4.jpg',np.vstack([np.hstack([img(k,t) for t in [.06,.46,.88]]) for k in [65,69,75,83,103,188,194]]))
