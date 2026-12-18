# Canonical topology from Google MediaPipe, Apache-2.0. Coordinate units are metres.
from model import *
from scipy.sparse import csr_matrix
from scipy.interpolate import CubicSpline
raw=Path('canonical.obj').read_text().splitlines()
base=A([l.split()[1:] for l in raw if l.startswith('v ')])
tri=np.array([[int(k.split('/')[0])-1 for k in l.split()[1:]] for l in raw if l.startswith('f ')],dtype='i')
edge=[10,338,297,332,284,251,389,356,454,323,361,288,397,365,379,378,400,377,152,148,176,149,150,136,172,58,132,93,234,127,162,21,54,103,67,109,10]
eyes=[([33,246,161,160,159,158,157,173,133],[33,7,163,144,145,153,154,155,133]),
      ([263,466,388,387,386,385,384,398,362],[263,249,390,373,374,380,381,382,362])]
lips=([78,191,80,81,82,13,312,311,310,415,308],[78,95,88,178,87,14,317,402,318,324,308])
for a,b in eyes+[lips]:
    tri=tri[~np.all(np.isin(tri,a+b),axis=1)]
def loop(f,n):
    from collections import defaultdict
    other=defaultdict(list)
    nbr=[set()for _ in range(n)]
    for a,b,c in f:
        for x,y,z in [(a,b,c),(b,c,a),(c,a,b)]:
            other[min(x,y),max(x,y)].append(z)
            nbr[x].add(y);nbr[y].add(x)
    outer=set()
    new={}
    rows=[];cols=[];vals=[]
    def put(i,j,t):
        rows.append(i);cols.append(j);vals.append(t)
    for k,((a,b),z) in enumerate(other.items(),n):
        new[a,b]=new[b,a]=k
        if len(z)==1:
            outer.update([a,b])
            put(k,a,.5);put(k,b,.5)
        else:
            put(k,a,.375);put(k,b,.375);put(k,z[0],.125);put(k,z[1],.125)
    for i,ns in enumerate(nbr):
        t=0 if i in outer or len(ns)==0 else .314/len(ns)
        put(i,i,1-t*len(ns))
        for j in ns:put(i,j,t)
    faces=[]
    for a,b,c in f:
        x,y,z=new[a,b],new[b,c],new[c,a]
        faces.extend([[a,x,z],[x,b,y],[z,y,c],[x,y,z]])
    return csr_matrix((A(vals),(rows,cols)),shape=(n+len(other),n)),np.array(faces)
s1,f=loop(tri,468)
s2,faces=loop(f,s1.shape[0])
sub=s2@s1
def normals(xyz,f):
    a,b,c=xyz[f].transpose(1,0,2)
    nn=np.cross(b-a,c-a)
    return norm(np.stack([np.bincount(f.ravel(),weights=np.repeat(k,3),minlength=len(xyz)) for k in nn.T],-1))
def smooth(a):return np.clip(a,0.,1.)**2*(3.-2.*np.clip(a,0.,1.))
def geo(name):
    pic='hero' if name=='farmer' else name
    tex=np.load(pic+'pts.npy')[:468].astype('f')
    young=name=='child'
    old=name=='elder'
    ratio=1 if pic=='hero' else 3
    ox,oy=(tex[33,:2]+tex[263,:2])*.5
    sx=(tex[263,0]-tex[33,0])*ratio/8.91
    xx,yy,zz=base.T.copy()
    xx=xx*.66+(tex[:,0]-ox)*ratio/sx*.34
    yy=yy*.69+((oy-tex[:,1])/sx+2.65)*.31
    zz=zz*.82+(.5*(tex[33,2]+tex[263,2])-tex[:,2])/sx*.18+.57
    # Vary jaw taper, cheek volume, eye separation and nose projection.
    wid,hei,depth={'hero':(1.085,1.016,1.045),'child':(1.107,.933,.968),'woman':(1.019,.996,1.),'elder':(1.056,.996,1.065),'farmer':(1.113,1.016,1.02)}[name]
    jaw=np.exp(-((yy+5.1)/3.8)**2)
    xx*=1+(.027 if young else -.047 if name=='woman' else .038 if old else .01)*jaw
    zz+=(.51 if young else -.23 if old else .114)*np.exp(-((yy+.7)/2.62)**2-((abs(xx)-4)/1.7)**2)
    zz+=(-.66 if young else .074)*np.exp(-((yy+.48)/2.1)**2-(xx/1.6)**2)
    pt=np.stack([.044+.01*depth*zz,1.634+.01*hei*(yy-2.63),-.01*wid*xx],-1)
    high,low=lips
    a=np.arange(11)
    seam=(pt[high]+pt[low])*.5
    seam[:,1]=seam[5,1]+(.0031 if old or young else .0002)*((a-5)/5)**2
    pt[high]=pt[low]=seam
    tex[high,:2]=tex[low,:2]=.5*(tex[high,:2]+tex[low,:2])
    for high,low in eyes:
        mid=(pt[high]+pt[low])*.5
        v=np.linspace(-1,1,9)
        w=1-v*v
        mid[:,2]=np.linspace(mid[0,2],mid[-1,2],9)
        mid[:,1]=1.634-.0014*v
        mid[:,0]=np.linspace(mid[0,0],mid[-1,0],9)+.0054*w
        half=(.0051 if young else .0029 if old else .00405)*w**.78
        pt[high]=mid+U*half[:,None]*1.2;pt[low]=mid-U*half[:,None]*.8
    return pt,tex[:,:2]
