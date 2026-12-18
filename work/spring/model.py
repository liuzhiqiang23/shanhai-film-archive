import numpy as np,sys,random,math
from functools import lru_cache
from math import pi,cos,sin,exp,sqrt
from pathlib import Path
TAU=math.tau
A=lambda a: np.asarray(a,dtype=np.float32)
U=A((0,1,0)); X=A((1,0,0)); Z=A((0,0,1))
def norm(a):return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1.e-9)
@lru_cache(None)
def hexrgb(s):return A(bytes.fromhex(s) and list(bytes.fromhex(s)))/255
def col(c):return hexrgb(c) if isinstance(c,str) else A(c)
def fade(c,f):return col(c)*f
def rnd(a=0.,b=1.):return random.uniform(a,b)
def polar(a):return A((cos(a),0.,sin(a)))
def seed(i):
    global rng
    random.seed(i);rng=np.random.default_rng(i)
def put(points,n,c,k=0,u=0.,v=0.,w=0.,ix=None):
    global total
    p=A(points).reshape(-1,3)
    count=len(p)
    data=np.empty((count,13),'f')
    data[:,:3]=p;data[:,3:6]=n;data[:,6:9]=col(c)
    data[:,9]=k;data[:,10]=u;data[:,11]=v;data[:,12]=w
    if ix is None:ix=np.arange(count,dtype=np.uint32)
    polys.append(data);indices.append(ix.ravel()+np.uint32(total));total+=count
@lru_cache(None)
def grid_ix(n,m):
    ix=np.arange(n*m,dtype=np.uint32).reshape(n,m)[:-1,:-1].reshape(-1,1)
    return ix+np.array([0,m,1,1,m,m+1],np.uint32)
def grid(p,c,k=0,u=0,v=0,w=0,up=False):
    n,m,_=p.shape
    a,b=np.gradient(p,axis=(0,1))
    no=norm(np.cross(a,b))
    if up and no[n//2,m//2,1]<0:no=-no
    put(p,no.reshape(-1,3),c,k,np.ravel(u),np.ravel(v),w,ix=grid_ix(n,m))
quadix=np.array([0,1,2,2,3,0],np.uint32)
def plane(a,b,d,e,c,k=0):
    put((a,b,d,e),norm(np.cross(b-a,e-a)),c,k,(0,1,1,0),(0,0,1,1),ix=quadix)
bx=A([[-1,-1,-1],[-1,1,-1],[1,1,-1],[1,-1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1],[-1,1,-1],[-1,1,1],[1,1,1],[1,1,-1],[-1,-1,-1],[1,-1,-1],[1,-1,1],[-1,-1,1],[1,-1,-1],[1,1,-1],[1,1,1],[1,-1,1],[-1,-1,-1],[-1,-1,1],[-1,1,1],[-1,1,-1]])*.5
bn=np.repeat(A([[0,0,-1],[0,0,1],[0,1,0],[0,-1,0],[1,0,0],[-1,0,0]]),4,axis=0)
bi=(np.arange(6,dtype=np.uint32)*4)[:,None]+quadix
def box(p,scale,c,k=0,rot=0.):
    xyz=bx*A(scale);n=bn
    if rot:
        r=A([[cos(rot),0,sin(rot)],[0,1,0],[-sin(rot),0,cos(rot)]])
        xyz=xyz@r;n=bn@r
    put(xyz+p,n,c,k,np.tile([0,1,1,0],6),np.tile([0,0,1,1],6),ix=bi)
@lru_cache(None)
def cir(m):
    a=np.linspace(0,TAU,m+1,dtype='f')[:,None]
    return np.cos(a),np.sin(a),grid_ix(2,m+1)
def cyl(p,q,r,c,s=None,m=8,k=0):
    p,q=A(p),A(q);v=norm(q-p)
    a=norm(np.cross(v,Z if abs(v[2])<.86 else U))
    b=np.cross(a,v);co,si,ix=cir(m)
    n=co*a+si*b
    if s is None:s=r
    put(np.concatenate([p+n*r,q+n*s]),np.tile(n,(2,1)),c,k,ix=ix)
def poles(points,r,c,k=0,m=6):
    for i in range(len(points)-1):cyl(points[i],points[i+1],r,c,m=m,k=k)
@lru_cache(None)
def ball(m):
    a,b=np.meshgrid(np.linspace(0,TAU,m+1),np.linspace(-pi/2,pi/2,m//2+2))
    p=np.stack([np.cos(b)*np.cos(a),np.sin(b),np.cos(b)*np.sin(a)],axis=-1)
    return A(p.reshape(-1,3)),grid_ix(*a.shape),a.ravel()/TAU,b.ravel()/pi+.5
def oval(p,r,c,k=0,m=10,rock=False):
    b,ix,u,v=ball(m)
    if rock:
        f=rng.uniform(.84,1.17,(len(b),1))
        f[np.arange(m,len(f),m+1)]=f[np.arange(0,len(f),m+1)]
        f[:m+1]=1;f[-m-1:]=1
        b=np.sign(b)*np.abs(b)**.73*f
        b[:,0]+=.24*b[:,1]
    put(b*r+p,norm(b/A(r)),c,k,u,v,ix=ix)
def rock(p,r,c='79817b',m=10):oval(p,r,fade(c,rnd(.66,1.16)),1,m,True)
def cards(p,h,d,c,k=2,w=0):
    N=len(p)
    dh=d+h;dh2=h-d
    points=np.stack([p-dh,p-dh2,p+dh,p+dh2],axis=1)
    no=norm(np.cross(d,h))
    if k==2:no=norm(no*np.sign(no[:,1:2])+U*.4)
    nn=np.repeat(no[:,None,:],4,1)+.36*norm(points-p[:,None,:])
    i=np.arange(N,dtype='u4')[:,None]*4+quadix
    put(points,nn.reshape(-1,3),np.repeat(c,4,0),k,np.tile((0,1,1,0),N),np.tile((0,0,1,1),N),w if np.isscalar(w) else np.repeat(w,4),ix=i)
def foliage(p,r,c,n,s=.12,k=2):
    rr=rng.normal(size=(n,3))
    org=norm(rr)*rng.random((n,1))**.5
    centres=org*A(r)+A(p)
    sz=rng.uniform(.5,1.36,(n,1))*s
    h=norm(rng.normal(size=(n,3))*A([1,.55,1]))*sz
    d=norm(np.cross(h,rng.normal(size=(n,3))))*sz*rng.uniform(.39,.85,(n,1))
    color=col(c)*rng.uniform(.73,1.30,(n,1))*(.90+.34*org[:,1:2])
    cards(centres,h,d,color,k,rng.uniform(0.,6.28,n))
def tuft(p,r,c,n=25,k=3):
    pos=p+rng.uniform(-1,1,(n,3))*A([r*.46,.022,r*.46])
    dirs=rng.normal(size=(n,3));dirs[:,1]=0
    h=(U+dirs*.38)*rng.uniform(.2,.52,(n,1))*r
    d=norm(np.cross(h,U))*r*rng.uniform(.023,.072,(n,1))
    cards(pos+h,h,d,col(c)*rng.uniform(.67,1.28,(n,1)),k,rng.uniform(0.,6.28,n))
def tree(p,h,colors=('586f28','829947','aec355'),detail=1,bend=-1.,pine=False):
    p=A(p)
    bark='49312a' if not pine else '3f3631'
    def branch(start,vec,rad,level):
        axis=norm(vec)
        t1=start+vec*.41+polar(rnd(0,6.28))*rad*.71
        t2=start+vec*.73+polar(rnd(0,6.28))*rad*.617
        end=start+vec
        cyl(start,t1,rad,bark,rad*.81,m=8 if level>1 else 5,k=4)
        cyl(t1,t2,rad*.84,bark,rad*.68,m=6,k=4)
        cyl(t2,end,rad*.71,bark,rad*.37,m=6,k=4)
        if level==0:
            size=h*rnd(.139,.227)*(1.2 if pine else 1)
            c=random.choice(colors)
            foliage(end,(size,size*(.27 if pine else .57),size*.82),c,max(12,int(238*detail)),h*(.018 if detail>=.7 else .029))
            if detail>.7:foliage(end+U*size*.39,(size*.8,size*.28,size*.64),random.choice(colors),94,h*.0145)
            return
        a=rnd(0,6.28)
        for j in range(3 if level<2 else 4):
            start2=[end,t1,t2,t2][j]
            if level>1:
                phi=(j*.52+.03)*pi+.21*rnd(-1,1)
                delta=polar(phi)*rnd(.21,.32)+U*rnd(.18,.36)
            else:
                phi=a+TAU/3*j+rnd(-.44,.44)
                delta=(polar(phi)*rnd(.125,.198)+U*rnd(.045,.19)+axis*.098)
            if pine:delta[1]*=.6
            branch(start2,delta*h,rad*rnd(.42,.62),level-1)
    base=p+U*h*.099
    a=base+A([.055*bend,.172,-.018])*h;b=base+A([-.036*bend,.329,-.02])*h
    cyl(p,a,h*.068,bark,h*.042,10,4)
    cyl(a,b,h*.046,bark,h*.037,10,4)
    for j in range(7):cyl(base+U*h*.10,p+polar(j*.89)*h*.154,h*.037,bark,h*.007,6,4)
    for j in range(3 if detail>.19 else 2):
        d=polar(j*2.1+.35)*.218+X*.145*bend+U*rnd(.175,.33)
        branch([b,a,b][j],d*h,h*.03,2 if detail>.37 else 1)
def bush(p,r,cs=('516626','93a841','779137'),n=110):
    foliage(p,(r,r*.76,r*.91),random.choice(cs),n,r*.27)
def lotus(p,s,flower=True):
    x,y,z=p
    for i in range(5):
        a=rnd(0,6.28);d=rnd(.25,.87)*s
        r=rnd(.16,.338)*s
        base=p+d*polar(a)+U*rnd(.012,.068)*s
        ang=np.linspace(a+.12,a+TAU-.13,17)
        dp=A(np.column_stack([np.cos(ang),.125+.066*np.sin(ang*3),np.sin(ang)]))
        leaf=base+np.array([.0,.67,1.])[:,None,None]*dp[None,:,:]*r
        leaf[1,:,1]-=.06*r
        grid(leaf,fade(random.choice(['548640','70983a','629246','446b49']),rnd(.63,1.19)),6,up=True)
    if not flower:return
    tip=p+U*.39*s
    cyl(p,tip,.012*s,'719533',m=5)
    oval(tip+U*.052*s,A([.07,.05,.07])*s,'ffc441',0,8)
    for i in range(15):
        a=polar(i*2.4);d=np.cross(a,U)
        f=i/15.
        rt=.16-.137*f
        points=A([tip+np.array([a*(rt*q)+d*t*.061*max(.032,sin(pi*q))**.7+U*(q*q*.097+q*(.036+f*.14)+.009*abs(t)) for t in [-1.,0.,1.]])*s for q in [0.,.31,.72,1.]])
        grid(points,fade('ff9bb7' if i<9 else 'ffe4d1',rnd(.84,1.16)),6,up=True)
def finish():
    v=np.concatenate(polys)
    i=np.concatenate(indices)
    polys.clear();indices.clear()
    return v,i
def start(j):
    global polys,indices,total
    seed(j);polys=[];indices=[];total=0

