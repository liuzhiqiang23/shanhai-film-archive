from half import *
for name in [P,G,D]:
 p=np.fromfile('assets/'+name+'.v','f').reshape(-1,8)[:,:3]
 print(name,p.min(0),p.max(0))
 if name==G:
  wts=np.fromfile('assets/'+name+'.bind','f').reshape(-1,4)
  for fly in [.52,.88]:
   q=p.copy()
   for weight,ang,piv in [(2,-.124*fly,(-.063,-.044)),(1,-(.115+.69*fly),(.008,.142)),(0,-(.078+.64*fly),(0,.322))]:
    a=ang*wts[:,weight]
    x,y=(q[:,1:]-piv).T
    q[:,1:]=np.stack((x*np.cos(a)-y*np.sin(a),x*np.sin(a)+y*np.cos(a)),1)+piv
   palm=q[(wts[:,2]>.8)&(p[:,0]>0)]
   print(fly,palm.min(0),palm.mean(0),palm.max(0))
for t in [16,80,90.5,94,96.8,115,137,198.6]:
 j=max(j for j,s in enumerate(shots) if s[0]<=t)
 im=np.frombuffer(frame(j,int(t*24)),'u1').reshape(T,W,4)
 cv.imwrite('peek%d.jpg'%int(t),im[:,:,[2,1,0]])
