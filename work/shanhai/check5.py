import cv2 as cv,numpy as np,sys
dest=sys.argv[1] if len(sys.argv)>1 else 'V4'
v=cv.VideoCapture('../../outputs/Shanhai-'+dest+'-Story.mp4')
ts=[35.8,37.5,94.3,96,119,119.47,120,120.7,121.45,123.7,126,128.3,131.5,146,149,155.5,161,168.7,170,172,188,194.5,196,198.5]
def fr(t):
 v.set(1,round(t*24));a=v.read()[1]
 if t<123 or 168<t<173:
  x=1140 if 94<=t<98 else 805
  a=a[30:700,x-454:x+454]
 else:a=a[:,410:1510]
 return cv.resize(a,(345,255),interpolation=3)
cv.imwrite('check'+dest+'.jpg',np.vstack([np.hstack([fr(t) for t in ts[i:i+4]]) for i in range(0,len(ts),4)]))
