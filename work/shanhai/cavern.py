import sys
sys.path.insert(0,'../natural')
from model import *
from scipy.ndimage import map_coordinates
g=np.random.default_rng(537)
N=128
q=np.indices((N,N,N),dtype='f')/N
v=np.zeros((N,)*3,'f')
for f in (4,8,16,32,64,128):v+=map_coordinates(g.standard_normal((f,f,f),dtype='f'),q*f,mode='grid-wrap',order=1)*(.58**np.log2(f/4))
np.uint8(np.clip(128+57*v,0,255)).tofile('assets/sky3.raw')
def save(j):
 v,i=finish();v.astype('f').tofile(f'assets/shore{j}.v');i.astype('u4').tofile(f'assets/shore{j}.i');print(j,len(i))
for j in [3,4,5]:
 start(731+j)
 for side in (-1,1):
  if j==5:
   for z in np.arange(-25.,3.,2.3):
    for x in [4.5,7.3]:
     p=A([side*x,2.3,z])
     box(p,[.68,7.,.72],'243444',45)
     for f in [0,1,2,3]:
      box(p+A([0,f-1.,.4]),[.56,.91,.17],'43545e',45)
      for t in range(5):
       box(p+A([0,f-1.3+t*.09,.50]),[.4,.027,.032],'12232c')
      box(p+A([-.29*side,f-1.,.514]),[.025,.711,.04],'64e4ff' if f==2 else 'd9813d',46)
     box(p+A([.59*side,0,0]),[.22,6,.21],'354351')
    box([0,5.53,z],[9.5,.43,.42],'243444',45)
    box([0,5.27,z],[6.4,.036,.092],'9ce5ff',46)
    box([side*3.59,.14,z],[2.1,.38,2.3],'354553')
    box([side*2.57,.36,z],[.073,.04,2.22],'fcac4c',46)
   continue
  for i in range(63):
   z=rnd(-17.,1.77);x=(7.-z*.26+rnd(-1.95,2.3))*side
   hi=rnd(1.,8.5)
   for k in range(3):
    r=rnd(.52,1.51)
    rock(A([x+k*side*r*.79,hi*.42,z]),[r,hi*.94,r*1.27],random.choice(['354244','393c41','324340','4c4a41']),12)
   if j==3:
    rock(A([x*.87,7.13,z]),[rnd(1.,3.77),rnd(1.7,3.81),2.4],'3a4243',12)
    for m in range(3):
     a=A([x*.77+rnd(-1.,1.),6.,z]);cyl(a,a-U*rnd(.92,2.78),rnd(.06,.28),'464748',.01,7,1)
   elif i%4==0:tree(A([x*.72,0,z]),rnd(2.44,6.6),('10252a','143c35','394634'),.28,-side,True)
  for i in range(88):
   z=rnd(-12.,3.45);x=side*rnd(3.33-z*.32,6.89-z*.25)
   p=A([x,-.097,z]);r=rnd(.17,1.09)
   rock(p,[r*1.34,r,r*1.16],'505b54',11)
   bush(p+U*r*.72,r*.49,('364328','435534','395033'),49)
   tuft(p+U*r*.82,r*.37,'768945',31)
   if i%5==0:
    for k in range(4):
     a=p+U*r*.77+polar(k*1.78)*.137;t=a+U*rnd(.24,.794)+polar(k*1.78)*.14
     cyl(a,t,.072,'478da2',.043,5,47);cyl(t,t+U*.09,.043,'baf2ed',.003,5,47)
  if j==3:
   for i in range(17):
    p=A([side*rnd(3.,6.),6.,rnd(-5.,2.)]);length=rnd(1.75,4.6)
    pts=[p-U*length*v+X*.145*sin(v*7.+i) for v in np.linspace(0,1,15)]
    for a,b in zip(pts,pts[1:]):cyl(a,b,.014,'324334',m=5)
 if j==5:
  for i in range(12):
   box([0,2.,-8.-i],[11.,5.,.37],'0b161f')
   for v in range(40):
    a=v*math.tau/40
    p=A([cos(a),sin(a),0])*2.16+A([0,2.55,-7.71])
    q=A([cos(a+.149),sin(a+.149),0])*2.16+A([0,2.55,-7.71])
    cyl(p,q,.022,'70ccda' if v%5 else 'ef8f41',m=6,k=46)
 save(j)

