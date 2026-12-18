from cage import *
from acting import Face as Old
class Face:
    def __init__(self,name,v,i):
        self.name=name
        self.pt,uv=geo(name)
        self.ids=None
        if name=='elder':
            n=len(v)
            old=Old(name,v,i)
            v=old.v
            i=old.i[old.i<len(v)]
            self.ids=slice(n,len(v))
            t=np.tile(np.repeat(np.linspace(0,1,15),6),740)
            spread=np.repeat(np.random.default_rng(289).uniform(0,1,740),90)
            v[n:,0]-=.009+.012*(1.-t)**4*spread
            v[n:,1]+=.007*(1.-t)**4-.014*t*spread
            v[n:,2]*=1.195-.292*t+.078*np.sin(5*t+spread*6.)
            v[n:,6:9]*=(.66+.29*spread+.157*t)[:,None]
            v[n:,1]-=.002
            self.beard=v[n:,:3].copy()
        else:i=i[142*160*6:]
        head=v[:,13]==2
        if self.ids is not None:head[self.ids]=False
        hood=head & (~np.isin(v[:,9],[4,34]))
        v[hood,:3]=(v[hood,:3]-U*1.64)*A([.91,.88,.833])+U*1.634
        hat=head & ~hood
        v[hat,1]-=.014*smooth((v[hat,1]-1.54)/.17)
        v[hat,2]*=.885
        v[hat,0]*=.949
        throat=(v[:,9]==33)&(v[:,1]>1.34)&(v[:,13]!=2)
        v[throat,0]*=.805;v[throat,2]*=.77
        v[throat,6:9]*=.9
        collar=np.isin(v[:,9],[32,36])&(v[:,13]==1)&(v[:,1]>1.422)
        b=smooth((v[collar,1]-1.422)/.081)
        v[collar,0]-=b*(.021+.029*smooth(abs(v[collar,2])/.094))
        v[collar,2]*=1.-.214*b
        if name=='child':
            v[throat,2]*=.835
            v[throat,0]*=.864
        self.rows=13
        self.nape=17
        shape=[sub.shape[0],self.nape*37,self.rows*11,self.rows*9,self.rows*9]
        at=np.cumsum([len(v)]+shape)
        self.buffer=np.concatenate([v,np.tile(v[0],(sum(shape),1))])
        idx=[faces,grid_ix(self.nape,37),grid_ix(self.rows,11),grid_ix(self.rows,9),grid_ix(self.rows,9)]
        self.i=np.concatenate([i]+[q.ravel()+o for q,o in zip(idx,at)]).astype('u4')
        face,cranium,mouth,left,right=[self.buffer[a:b] for a,b in zip(at,at[1:])]
        self.face=face
        face[:,10:12]=sub@uv
        x,y,z=(sub@self.pt).T
        face[:,12]=smooth((x-.026)/.04)*smooth((1.685-y)/.016)*smooth((y-1.51)/.027)
        tone={'hero':'ba7752','child':'db976f','woman':'e2a582','elder':'c08a66','farmer':'b37651'}[name]
        face[:,6:9]=hexrgb(tone)
        cranium[:,9]=33
        cranium[:,6:9]=hexrgb(tone)
        self.cr=cranium.reshape(self.nape,37,16)
        self.u=np.linspace(0,1,self.nape,dtype='f')[:,None]
        self.shell=mouth.reshape(self.rows,11,16)
        self.eyes=[g.reshape(self.rows,9,16) for g in [left,right]]
        self.t=np.linspace(0,1,self.rows,dtype='f')[:,None]
        self.shell[:,:,9]=46
        self.shell[:,:,10]=np.linspace(-1,1,11)
        self.shell[:,:,11]=self.t
        left[:,9]=right[:,9]=51
        self.at=int(at[0])
        self.pivot=U*1.634
        self.scale=A([1.,1.,1.024])
        self.shift=A([0.,-.006,0.])
        if name=='child':
            self.scale=A([1.16,1.12,1.16])
            self.shift=A([.003,-.016,0.])
        self.buffer[head.nonzero()[0],:3]=(v[head,:3]-self.pivot)*self.scale+self.pivot+self.shift
        self.pose([0]*4,[0]*4)
    def pose(self,phones,expr,blink=0):
        a,r,teeth,tongue=phones
        gaze,up,grin,brow=expr
        pt=self.pt.copy()
        x,y,z=pt.T
        f=smooth((x-.011)/.062)
        dy=y-y[13];w=abs(z)/abs(z[78])
        corner=np.exp(-((w-1.)/.48)**2-(dy/.016)**2)*f
        lip=np.exp(-(w/.99)**4-(dy/.016)**2)*f
        cheek=np.exp(-((abs(z)-.05)/.021)**2-((y-1.604)/.024)**2)*f
        arch=np.exp(-((abs(z)-.036)/.027)**2-((y-1.654)/.009)**2)*f
        drop=smooth((-dy+.003)/.026)*f
        down=smooth((-dy+.001)/.004)
        high,low=lips
        down[low]=1;down[high]=0
        fall=np.maximum(0,1-w**2)**.79*np.exp(-abs(dy/.018)**1.73)
        fall[78]=fall[308]=0
        gap=a*(.017 if self.name=='child' else .015)
        move=gap*(.67*drop*(1-fall)+fall*(down-.18))
        y-=move
        x-=move*.24
        y+=corner*(.0044*grin-.002*max(r,0)-.0006*a+.00065*grin*np.sign(z))
        x+=lip*(.005*max(r,0)+.00068*a)
        z*=1-(lip+.51*corner)*(.226*max(0,r)+.093*min(0,r))+.05*grin*corner
        y+=cheek*.0034*grin+arch*.0043*(brow if brow>=0 else -brow*np.clip(1.29-abs(z)/.038,-.64,1.))
        x+=cheek*.0017*grin
        t=self.t
        for j,((hi,lo),eye) in enumerate(zip(eyes,self.eyes)):
            closure=min(1.,blink*(1.032 if j else 1.)+.107*max(0,grin))
            seam=.31*pt[hi]+.69*pt[lo]
            pt[hi]+=(seam-pt[hi])*closure
            pt[lo]+=(seam-pt[lo])*closure
            eye[:,:,:3]=pt[lo]+t[:,:,None]*(pt[hi]-pt[lo])
            eye[:,:,0]+=.0012*np.sin(pi*t)*(1-closure)*np.sin(np.linspace(0,pi,9))
            eye[:,:,3:6]=X
            eye[:,:,10]=-(eye[:,:,2]-self.pt[hi[4],2])/.014-gaze*.215+(1 if not j else -1)*(.066 if self.name=="elder" else .14 if self.name=="child" else .163)
            eye[:,:,11]=(eye[:,:,1]-1.635)/.014-up*.155
            eye[:,:,12]=t
        m=self.shell
        m[:,:,:3]=pt[low]+t[:,:,None]*(pt[high]-pt[low])
        m[:,:,0]-=.0034*np.sin(pi*t)*a*np.sin(np.linspace(0,pi,11))
        m[:,:,3:6]=X
        g=self.face
        g[:,:3]=sub@pt
        g[:,3:6]=normals(g[:,:3],faces)
        cr=self.cr
        u=self.u
        ring=pt[edge]
        h=ring[:,1]-1.631
        top=smooth((h+.017)/.072)
        cr[:,:,0]=ring[:,0]*np.cos(pi*u*.5)-.096*np.sin(pi*u*.5)+.018*top*np.sin(pi*u*1.5)*(1-u)
        cr[:,:,1]=1.631+h*np.cos(pi*u*.5)+(.061*top+.018*(1-top))*np.sin(pi*u)
        cr[:,:,2]=ring[:,2]*np.cos(pi*u*.5)*(1+.083*np.sin(pi*u))
        da,db=np.gradient(cr[:,:,:3],axis=(0,1))
        cr[:,:,3:6]=norm(np.cross(db,da))
        cr[0,:,3:6]=g[edge,3:6]
        if self.ids is not None:
            self.buffer[self.ids,:3]=self.beard+self.shift-A([.002*a,.009*a,0])
        self.buffer[self.at:,:3]=(self.buffer[self.at:,:3]-self.pivot)*self.scale+self.pivot+self.shift
        return self.buffer
