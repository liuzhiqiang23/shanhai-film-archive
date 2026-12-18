from cage import *
def sculpt_eyes(name,pt):
    for hi,lo in eyes:
        mid=(pt[hi]+pt[lo])*.5
        # inner and outer corners stay fixed while the upper arch peaks slightly inwards
        v=np.linspace(-1,1,9)
        w=(1-v*v)**.80
        mid[:,1]=1.634-.00102*v-.00058*v**2+.00026*np.sin(3*v)
        mid[:,0]+=w*.00145
        half={'child':.00458,'elder':.00325}.get(name,.00388)
        pt[hi]=mid+U*(half*w*(1.14+.118*v))[:,None]
        pt[lo]=mid-U*(half*w*(.838-.19*v))[:,None]
    return pt
def make_eyes(self):
    self.lids=[]
    inds=[self.i];buf=[self.buffer]
    off=len(self.buffer)
    for j in range(2):
        for upper in (True,False):
            g=np.tile(self.buffer[self.at],(8,41,1))
            g[:,:,9]=52
            g[:,:,10]=np.linspace(-1,1,41)[None,:]
            g[:,:,11]=np.linspace(0,1,8)[:,None]
            g[:,:,12]=int(upper)
            self.lids.append(g)
            buf.append(g.reshape(-1,16));inds.append(grid_ix(8,41).ravel()+np.uint32(off))
            off+=8*41
    self.i=np.concatenate(inds)
    self.surface_end=len(self.buffer)
    self.buffer=np.vstack(buf)
    self.lids=self.buffer[self.surface_end:].reshape(4,8,41,16)
    self.face=self.buffer[self.at:self.at+sub.shape[0]]
    self.distance=3.
def lid(self,j,pt,hi,lo,eye,closure,gaze,up):
    sign=1-2*j
    t=self.t
    zmid=self.pt[hi[4],2]
    seq=np.linspace(0,8,41)
    def interp(ids):
        return np.stack([np.interp(seq,np.arange(9),q) for q in pt[ids].T],1)
    top=interp(hi);bottom=interp(lo)
    u=np.linspace(-1,1,41)[None,:]
    w=1-u*u
    globe=eye[:,:,:3]
    globe[:]=bottom+t[:,:,None]*(top-bottom)
    globe[:,:,0]+=.00126*np.sin(pi*t)*w*(1-closure)
    # Corneal cap and a projected iris disk with binocular convergence.
    h=gaze+sign*(math.atan(.032/max(self.distance,.5))-.156)
    dx=.0122*sin(h);dy=.0122*sin(up)
    dz=-(globe[:,:,2]-zmid)
    height=globe[:,:,1]-1.63476
    eye[:,:,10]=(dz-dx)/(.0145*cos(h))
    eye[:,:,11]=(height-dy)/(.014*cos(up))
    eye[:,:,12]=t
    rr=eye[:,:,10]**2+eye[:,:,11]**2
    globe[:,:,0]+=.00064*np.exp(-rr*5.4)*np.sin(pi*t)*(1-closure)
    eye[:,:,3:6]=norm(np.stack([.014+0*dz,height,-dz],-1))
    for k,p in enumerate((top,bottom)):
        g=self.lids[j*2+k]
        a=g[:,:,11];x=g[:,:,10]
        breadth=(.0035 if not k else .00218)*(1.-x*x)**.57
        g[:,:,:3]=p
        g[:,:,0]+=(.00039+.0015*np.sin(pi*a)-.00128*a*a)*w
        g[:,:,1]+=(1 if not k else -1)*a*breadth
        g[:,:,3:6]=norm(X+U*((a-.43)*(.84 if not k else -.65))[:,:,None]+Z*sign*(-.52*x+.18)[:,:,None])
        g[:,:,6:9]=hexrgb({'child':'cd906b','elder':'aa7054','hero':'955635'}.get(self.name,'bd805f'))
