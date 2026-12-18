import numpy as np,cv2 as c
from math import *
from pathlib import Path
R=np.random.default_rng(541)
P=Path('assets')
def save(n):
 a=np.vstack(mesh).astype('f')
 a.tofile(P/(n+'.bin'))
 mesh.clear()
def box(pt,sz,i,theta=0,rot=0):
 v=(np.array([[x,y,z] for x in [-1,1] for y in [-1,1] for z in [-1,1]])*.5*sz)
 M=np.array([[cos(theta),-sin(theta),0],[sin(theta),cos(theta),0],[0,0,1]])@np.array([[1,0,0],[0,cos(rot),-sin(rot)],[0,sin(rot),cos(rot)]])
 for a,b,d,e in [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(1,5,7,3),(0,2,6,4)]:
  x=v[[a,b,d,a,d,e]]@M.T
  n=np.cross(x[1]-x[0],x[2]-x[0]);n/=np.linalg.norm(n)
  mesh.append(np.hstack([pt+x,np.tile([*n,(i+.5)/10,.5],(6,1))]))
mesh=[]
colors=[[15,24,27],[34,45,47],[66,78,77],[164,108,49],[231,176,82],[40,249,225],[255,96,29],[112,30,15],[185,173,149],[73,104,96]]
c.imwrite('assets/metal.png',np.array([colors],np.uint8)[:,:,::-1])
box([0,0,0],[.46,.36,.83],1)
for z in [-.44,-.4,.36,.4,.445]:
 box([0,0,z],[.51,.42,.03],3 if z==.4 or z==-.4 else 2)
for sign in [-1,1]:
 box([sign*.178,0,.478],[.075,.16,.06],4)
 for a in [-1,1]:
  box([sign*.22,a*.17,0],[.064,.066,.78],2)
  box([sign*.22,a*.17,.22],[.068,.069,.01],4)
 for j in range(21):
  box([sign*.233,0,-.326+j*.031],[.021,.29,.016],3 if j%4==0 else 0)
 for j in range(7):box([sign*.145,-.19,-.32+.038*j],[.048,.026,.012],2)
 box([sign*.17,-.19,.171],[.016,.018,.328],3)
box([0,-.188,0],[.17,.025,.71],0)
for j in range(18):box([0,-.21,-.306+.036*j],[.117,.02,.025],5 if j<4 else 1)
for sign in [-1,1]:
 for k in range(12):box([.147*sign,-.198,.034+k*.023],[.043,.015,.004],8 if k%4 else 4)
save('Cell')
for j in range(43):
 y=j*.38-7
 for i in range(-3,4):
  box([i*.37,y,-.055+R.uniform(-.006,.004)],[.365,.376,.108],int(R.choice([0,1,2,9],p=[.1,.52,.32,.06])))
 for sign in [-1,1]:
  x=1.25*sign
  box([x,y,.025],[.146,.375,.075],3 if j%4==0 else 1)
  if j%3==0:
   for z,w,h,a in [(.08,.18,.15,2),(.24,.108,.31,1),(.42,.14,.056,3),(.49,.091,.086,4),(.54,.055,.008,5)]:box([x,y,z],[w,w,h],a)
  if j%7==3:
   for z,w,h,a in [(.08,.43,.15,0),(.19,.36,.071,3),(1.59,.238,2.82,7),(2.88,.33,.12,3),(3,.44,.15,7),(3.11,.59,.07,3)]:box([x*1.19,y,z],[w,w,h],a)
   box([x*1.19,y-.121,1.55],[.018,.004,2.53],4)
   box([x*.74,y,2.66],[.016,.02,.54],3);box([x*.74,y,2.31],[.126,.126,.23],6)
   for z in [2.18,2.44]:box([x*.74,y,z],[.17,.17,.032],3)
 if j%7==3:
  for z,w,h,a in [(2.92,3.84,.11,7),(3.13,4.06,.12,2),(3.22,4.21,.038,4)]:box([0,y,z],[w,.41,h],a)
  for sign in [-1,1]:
   for k in range(21):box([sign*(1.7+k*.031),y,3.18+.001*k*k],[.044,.45,.053],3 if k%7==0 else 1)
save('Gate')
for j in range(6):
 r=.41+.028*j
 for k in range(96):
  a=k*pi/48
  box([r*cos(a),r*sin(a),-.022*j],[.056,r*pi/48+.0001,.022],3 if j in [1,4] else 1,a)
for k in range(96):
 a=k*pi/48;box([.338*cos(a),.338*sin(a),0],[.051 if k%8==0 else .018,.004,.01],5 if k%8==0 else 4,a)
 for r in [.126,.28,.38]:box([r*cos(a),r*sin(a),.002],[.004,r*pi/48+.0001,.008],5 if r==.126 else 3,a)
for k in range(8):
 a=k*pi/4
 for j in range(3):
  r=.214+.018*j
  box([r*cos(a),r*sin(a),.006],[.011,.095,.012],4,a)
  if (k>>j)&1:box([r*cos(a),r*sin(a),.013],[.012,.019,.003],1,a)
box([0,0,-.021],[.72,.72,.04],0);save('Altar')
for n in ['ChineseDragon','Phoenix','StoneGolem','Imperial','Gate','Cell','Altar']:
 a=np.fromfile(P/(n+'.bin'),'f').reshape(-1,8)
 u,ix=np.unique(a.view('V32').ravel(),return_inverse=True)
 u.tofile(P/(n+'.v'));ix.astype('u4').tofile(P/(n+'.i'));print(n,len(u),flush=True)
W,H=4096,2048
def noise(h,w):
 a=sum(c.resize(R.standard_normal((2**k,2**(k+1))).astype('f'),(w,h),interpolation=c.INTER_CUBIC)*(.74**k) for k in range(2,11));return (a-a.mean())/a.std()
c.imwrite('assets/noise.png',np.clip(126+noise(1024,2048)*46,0,255).astype('uint8'))
for j in range(5):
 x=np.arange(W,dtype='f')/W;y=np.arange(1024,dtype='f')[:,None]
 ridge=sum(c.resize(R.normal(size=(1,2**k)).astype('f'),(W,1),interpolation=c.INTER_CUBIC)*(.66**(k-3)) for k in range(3,12))
 ht=530+ridge*77-245*(np.abs(x-.5)*2)**.5
 ht+=np.abs(np.cos(10*x+j))**.6*105
 for k in range(28):
  center=R.random();wid=R.uniform(.009,.048)
  ht-=R.uniform(40,310)*np.exp(-((x-center)/wid)**4)
 m=noise(1024,W)
 h=ht-y+9*m
 col=np.clip(130+18*m+(h[:,4:]-h[:,:-4]).mean()*.2+np.clip(c.Sobel(h,c.CV_32F,1,0),-30,30)*1.25,20,232)
 col[h>0]=0;c.imwrite('assets/ridge%d.png'%j,col.astype('uint8'))

