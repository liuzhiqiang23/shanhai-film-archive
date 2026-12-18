from cage import *
from bind import bind
from scipy.spatial import cKDTree
def groom(self):
    rng=np.random.default_rng(271+len(self.name))
    old=self.name=='elder';kid=self.name=='child'
    self.attachments=[]
    v=[self.buffer];ind=[self.i]
    at=len(self.buffer)
    def ribbons(lines,width,normal,c,roots=None):
        nonlocal at
        count,steps=lines.shape[:2]
        t=np.linspace(0,1,steps,dtype='f')[None,:,None]
        base=np.tile(self.face[0],(count,steps,2,1))
        tangent=norm(np.gradient(lines,axis=1))
        side=norm(np.cross(tangent,normal))
        n=norm(np.cross(side,tangent)+.46*normal)
        edge=(width*(1-t**1.2)+.000017)*side
        base[:,:,0,:3]=lines-edge
        base[:,:,1,:3]=lines+edge
        base[:,:,0,3:6]=norm(n-.34*side)
        base[:,:,1,3:6]=norm(n+.34*side)
        base[:,:,:,6:9]=(c*(.74+.35*t))[:,:,None,:]
        base[:,:,:,9]=53
        base[:,:,:,10]=t
        base[:,:,:,11]=rng.random((count,1,1))
        base[:,:,:,12]=float(roots is None)
        idx=grid_ix(steps,2).ravel()[None,:]+np.arange(count,dtype='u4')[:,None]*np.uint32(steps*2)+np.uint32(at)
        ind.append(idx.ravel())
        v.append(base.reshape(-1,16))
        if roots is not None:
            self.attachments.append((at,at+count*steps*2,roots,base[:,:,:,:3].copy(),self.face[roots,:3].copy()))
        at+=count*steps*2
    # Directionally combed locks grow over the cap and taper toward the topknot.
    h=self.buffer[self.buffer[:,9]==35][:91*29,:3].reshape(29,91,3)
    count=1792
    def ran():return rng.random((count,1,1)).astype('f')
    t=np.linspace(0,1,14,dtype='f')[None,:,None]
    a=(ran()-.5)*TAU
    lat=np.arcsin((.093-.156*np.sin(a*.5)**2-.073*np.sin(a)**6)/.159)
    f=ran()
    q=lat-(.01+.045*f+.023*np.sin(7*a))+(1.51-lat)*t*(.59+.47*ran())
    phi=a+(.21*np.sin(a)+.063*np.sin(5*a)+.035*ran())*t+.028*np.sin(q*8+1.5*a)*np.sin(pi*t)
    N=np.concatenate([np.cos(q)*np.cos(phi),np.sin(q),np.cos(q)*np.sin(phi)],axis=2)
    pos=(N*A([.125,.158,.108])-X*.012)*A([.91,.88,.833])
    pos+=N*(.00032+.0028*ran()+(.0016+.003*ran())*np.sin(t*pi))
    pos=(pos+U*1.634-self.pivot)*self.scale+self.pivot+self.shift
    color=hexrgb('cec6b9' if old else '382723' if not kid else '302025')*(.49+.78*ran())
    ribbons(pos,.00017+.00054*ran(),N,color)
    # Root fibers on actual facial triangles. Attach to the nearest surface sample for jaw and brow motion.
    surface=self.face[:,:3]
    tree=cKDTree(surface[:,1:])
    def sample(y,z):
        _,q=tree.query(np.stack([y.ravel(),z.ravel()],axis=1),k=4)
        i=q[:,0]
        return i,surface[i,None,:],self.face[i,None,3:6]
    count=128 if kid else 235
    t=np.linspace(0,1,5,dtype='f')[None,:,None]
    z=(.012+ran()*.042)*np.where(ran()<.5,1,-1)
    y=self.pivot[1]+self.shift[1]+(.014+.007*np.sin((abs(z)-.012)*67)+.004*(ran()-.5))*self.scale[1]
    i,pos,n=sample(y,z)
    pos=pos+(.00018+.00036*ran())*n+U*(ran()-.5)*.003
    path=pos+t*(Z*np.sign(z)*(.003+.004*ran())+U*(.001+ran()*.003)+n*.00034)+.0011*n*np.sin(t*pi)
    ribbons(path,.000105+.000185*ran(),n,hexrgb('ae9888' if old else ('805640' if kid else '41251c'))*(.51+.7*ran()),i)
    if self.name in ['hero','elder','farmer']:
        for beard in [True,False]:
            count=(1440 if old else 1190) if beard else (422 if old else 300)
            t=np.linspace(0,1,8 if old else 4,dtype='f')[None,:,None]
            z=(ran()-.5)*(.115 if beard else .059)
            mid=self.face[13,1]
            if beard:
                low=self.face[152,1]+.003+(.024*(z/.054)**2)
                y=low+ran()*(mid-.011-low)
            else:
                y=mid+.007+.0062*ran()-.004*(abs(z)/.029)**2
            i,pos,n=sample(y,z)
            pos=pos+Z*(ran()-.5)*.0024+U*(ran()-.5)*.0023
            pos+=n*(.00026+.00032*ran())
            if beard:
                d=(.005+.018*ran())*np.maximum(.22,1-(z/.056)**2)*(.63+.77*(mid-y)/.05) if old else .00074+.0017*ran()
                path=pos+t*(n*(.0016 if old else .0007)-U*d)
                path+=X*((.007 if old else .0007)*np.sin(2.75*t)*ran())
                path+=Z*((.001 if not old else .0019)*np.sin(6*t+ran()*4.)*t-t*t*z*(.25 if old else .017))
            else:
                side=np.sign(z)
                path=pos+t*(.0011*n+Z*side*(.002+ran()*.005)-U*(.0012+.0028*ran()+.003*old))
                path+=X*(.0016*np.sin(pi*t))
            widths=(.00011+.00024*ran()) if old else (.000081+.000116*ran())
            color=hexrgb('e0d7c7' if old else '422922')*(.675+.32*ran())
            if not old:
                color=.51*color+.49*self.face[i,None,6:9]
            else:
                color=.73*color+.27*self.face[i,None,6:9]
            ribbons(path,widths,n,color,i)
    self.buffer=np.vstack(v).astype('f')
    self.i=np.concatenate(ind).astype('u4')
    bind(self)
def groom_pose(self):
    for start,end,roots,base,rest in self.attachments:
        delta=self.face[roots,:3]-rest
        self.buffer[start:end,:3]=(base+delta[:,None,None,:]).reshape(-1,3)
