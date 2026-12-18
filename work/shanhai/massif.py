import numpy as np,cv2 as cv
W,H=4096,1024
g=np.random.default_rng(523)
x=np.arange(W)
for j in range(5):
 def fb(w,h):return cv.resize(g.standard_normal((h,w),dtype='f'),(W,640),interpolation=cv.INTER_CUBIC)
 z=np.linspace(-1,1,640,dtype='f')[:,None]
 peak=fb(19,3)*.16+fb(9,2)*.065+fb(45,6)*.05
 height=(.59+.28*np.tanh(peak*4.4)-z*z*.69)
 for k in [1,2,4,8,16,32,64]:
    h=fb(57*k,9*k)
    height+=.093*(.61-abs(h))/k**.84
 height=height*650.
 dz,dx=np.gradient(height)
 slope=np.sqrt(1+dx**2+dz**2)
 sh=np.maximum(0,(dx*.68+1.-dz*.43)/slope)
 light=np.exp(-.069*(np.maximum.accumulate(height+x*.75,axis=1)-x*.75-height))
 val=np.clip(45+light*(41+124*sh)+height*.028+g.normal(0,9,height.shape),24,255)
 img=np.zeros((H,W),'u1')
 prev=np.full(W,H,dtype=int)
 for i in range(639,-1,-1):
    cur=np.clip((746-height[i]).astype(int),0,H-1)
    for k in range(20):
        y=cur+k;sel=y<prev
        if not sel.any():break
        img[y[sel],x[sel]]=val[i,sel]
    prev=np.minimum(cur,prev)
 for i in range(0,W,2):
    if g.random()>.68:continue
    y=prev[i];r=int(g.uniform(2,15));v=int(g.uniform(25,62))
    cv.line(img,(i,y),(i,y-r),v)
    for m in range(2,r,2):
        k=int(.31*m*g.uniform(.5,1.4));cv.line(img,(i-k,y-r+m),(i+k,y-r+m-1),v)
 cv.imwrite(f'assets/crag{j}.png',img)
 print(j,flush=True)
