import cv2 as cv, numpy as np
from pathlib import Path
cv.setNumThreads(2)
v=cv.VideoCapture('../../outputs/Shanhai-V5-Story.mp4')
def frame(t,w):
 v.set(1,round(t*24))
 ok,f=v.read();assert ok
 return cv.resize(f,(w,round(w*.425)),interpolation=cv.INTER_AREA)
def sheet(ts,w,count,path):
 a=[frame(t,w) for t in ts]
 cv.imwrite(path,np.vstack([np.hstack(a[j:j+count]) for j in range(0,len(a),count)]),[1,93])
sheet([2,6,11,14,19,24,28,33,37,45,51,55,59,63,67,72,77,81,83.85,87,92,96,105,115,120,126,133,137,143,159,166,170,175,185,192,198],440,4,'auditfinal5.jpg')
sheet([2,19,24,37,54,67,83.84,105,120.01,137,148,157,166,192,197,198.97],720,2,'../../outputs/Shanhai-V5-frames.jpg')
v.release()
