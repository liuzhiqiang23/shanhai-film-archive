from motion import *
from scipy.interpolate import PchipInterpolator
from lines import starts
# seconds from onset; opening, rounded / spread, teeth, tongue height
score={
'child':[(-.12,0,0,0,0),(-.028,.23,-.62,.89,.03),(.082,.76,-.53,.76,0),(.163,.32,-.63,.83,.05),(.249,.64,-.51,.78,0),(.375,.39,-.26,.42,0),(.463,.035,0,0,0),(.584,0,0,0,0),(.663,.24,-.1,.53,1),(.72,.98,-.23,.75,.2),(.807,.37,-.61,.67,0),(.867,.18,.04,.35,0),(.948,.66,.05,.43,0),(1.026,.23,.19,.7,.26),(1.096,.55,.01,.6,.04),(1.19,.29,-.18,.72,1),(1.274,1,-.43,.8,.25),(1.383,.81,-.34,.65,0),(1.481,.27,-.25,.42,0),(1.58,0,0,0,0)],
'hero':[(-.12,0,0,0,0),(-.011,.26,-.09,.56,.99),(.063,.77,.04,.53,.14),(.135,.46,.71,.23,0),(.195,.21,.1,.68,.23),(.253,.38,-.05,.5,.21),(.302,.156,-.53,.91,.2),(.369,.84,-.34,.64,.07),(.435,.52,-.13,.38,0),(.53,.02,0,0,0),(.605,0,.15,0,0),(.699,.29,.97,.01,0),(.757,.56,.63,.13,0),(.817,.3,.39,.02,0),(.862,0,.18,0,0),(.912,0,-.12,0,0),(.977,.265,-.93,.81,0),(1.051,.33,-.8,.73,.22),(1.101,.21,.26,.36,1),(1.173,.347,1,.035,0),(1.232,.23,.7,.21,.12),(1.282,.24,.09,.41,.88),(1.346,.45,.01,.34,.17),(1.453,0,0,0,0)],
'elder':[(-.1,0,0,0,0),(-.01,.23,-.21,.55,.95),(.06,.91,-.18,.69,.1),(.143,.57,-.55,.62,0),(.222,.206,-.39,.33,0),(.317,0,0,0,0),(.494,.025,.14,0,0),(.597,.32,.89,.08,0),(.665,.43,.65,.19,0),(.75,.229,-.68,.73,.03),(.808,.151,-.64,.89,.24),(.919,.899,-.28,.71,.03),(.999,.57,-.22,.58,0),(1.113,.053,.0,.0,.0),(1.206,0,0,0,0),(1.339,.169,.24,.85,.41),(1.423,.207,.14,.86,.12),(1.493,.14,.217,.75,0),(1.554,.764,.18,.39,0),(1.649,.279,.968,.09,0),(1.733,.22,.36,.71,.42),(1.848,.666,.01,.55,.04),(1.943,.133,-.04,.99,0),(1.998,.138,-.06,.98,0),(2.074,.86,-.26,.67,.1),(2.153,.52,-.22,.49,.16),(2.215,.175,-.19,.34,.71),(2.308,0,0,0,0)]}
curves={k:PchipInterpolator(np.array(x)[:,0]+starts[i],np.array(x)[:,1:],extrapolate=False) for (k,x),i in zip(score.items(),[14,21,22])}
def performance(t,key,bones):
    def beat(at,w):return exp(-((t-at)/w)**2)
    def look(at):return easy(at-.055,at+.058,t)
    if key=='child':
        blink=beat(73.204,.065)+beat(74.064,.061)+beat(75.297,.06)
        grin=.36+.42*beat(73.77,.38)+.56*beat(74.82,.38)
        brow=.12+.88*beat(73.62,.26)+.52*beat(74.37,.29)
        gaze=-.15+.43*look(73.21)-.33*look(74.14)
        up=.34+.17*look(74.13)
        yaw=.141*easy(72.64,73.46,t)+.065*beat(74.792,.41)
        pitch=-.063*beat(73.55,.26)+.079*beat(74.09,.28)-.062*beat(74.74,.36)
        roll=-.088*beat(73.65,.55)+.045*beat(74.92,.37)
    if key=='hero':
        blink=beat(76.555,.061)+beat(77.83,.069)
        grin=-.78+.14*beat(76.15,.36)+.54*easy(77.49,78.18,t)
        brow=-.4-.53*beat(76.13,.34)-.52*beat(76.98,.3)
        gaze=-.31+.27*look(76.46)-.46*look(77.24)
        up=-.1-.49*look(76.51)+.89*look(77.25)
        yaw=-.024-.111*beat(76.72,.48)
        pitch=-.24*beat(77.29,.556)+.028*beat(76.17,.11)
        roll=.046*beat(76.09,.327)-.065*beat(77.37,.47)
    if key=='elder':
        blink=beat(77.92,.072)+beat(78.768,.063)+beat(80.827,.074)
        grin=.18+.54*beat(78.49,.48)+.42*beat(79.22,.4)+.75*easy(80.12,80.71,t)
        brow=.81*beat(78.36,.32)+.42*beat(79.07,.31)+.32*beat(80.27,.4)
        gaze=.56-.41*look(78.753)+.37*look(79.43)-.12*look(80.55)
        up=-.16+.27*look(78.88)-.25*look(80.64)
        yaw=-.338-.114*beat(79.78,.73)
        pitch=.069*beat(78.48,.19)-.052*beat(78.964,.28)+.097*beat(80.36,.24)-.043*beat(80.81,.32)
        roll=-.064*beat(78.99,.598)+.048*beat(80.48,.44)
    R=A([[1,0,0],[0,cos(roll),-sin(roll)],[0,sin(roll),cos(roll)]])
    bones=bones.copy()
    if key=='child':
        anchor=bones[15,:3,3]
        pivot=matrix(rz(.48*easy(72.43,73.24,t)+.036*sin(5*t)),anchor,anchor)
        bones[15:17]=pivot@bones[15:17]
    bones[2]=bones[2]@matrix(ry(yaw)@rz(pitch)@R,neck,neck)
    # Integrate coarticulation over the shutter window, preserving consonant closures.
    q=np.nan_to_num(curves[key](t+np.array([-.032,0.,.026])))
    arr=q[0]*.21+q[1]*.58+q[2]*.21
    if q[1,0]<.029:arr[0]=q[1,0]
    if key=='elder':
        grin*=.77
        arr[0]*=.90
    if key=='child':arr[0]*=.91
    if key=='hero':
        up+=.06*sin(7*t)
        grin*=1.09
        arr[0]*=1.09
    blink=min(1.,blink*1.12)
    gaze+=.034*sin(8.7*t)+.021*sin(13.1*t)
    return bones,blink,(gaze,up,grin,brow),arr

# Split the face grid on the actual lip contour in each character's UV map.
# Extend the lips into the oral cavity with concentric edge loops.
class Face:
    def __init__(self,name,v,i):
        self.name=name
        if name=='elder':
            # Taper individual strands from chin to tip, with a softer silvery undercoat.
            ids=np.where((v[:,9]==35)&(v[:,1]<1.548)&(v[:,0]>.06))[0]
            assert len(ids)==3240
            keep=~((i.reshape(-1,3)>=ids[0])&(i.reshape(-1,3)<=ids[-1])).any(axis=1)
            i=i.reshape(-1,3)[keep].ravel()
            rng=np.random.default_rng(147)
            count=740
            r=np.linspace(0.,1.,15,dtype='f')[None,:,None]
            theta=np.linspace(0,2*pi,6,dtype='f')[None,None,:]
            def ran():return rng.random((count,1,1)).astype('f')
            width=ran()*2.-1.
            depth=ran()
            z=.046*width
            length=(.058+ran()*.047)*(1-.46*abs(width)**1.6)
            y=1.544+.019*abs(width)**2-.014*ran()-r*length
            thick=(.00044+.00089*ran())*(1.-r**1.45)
            x=.095-.019*width**2+.017*depth+.013*np.sin(3.82*r)-.012*r*r
            x=x+.0015*np.sin(9*r+ran()*6.)+thick*np.cos(theta)
            z=z*(1-.34*r)+.002*np.sin(7*r+ran()*6)+thick*np.sin(theta)
            hair=np.tile(v[ids[0]],(count,15,6,1))
            hair[:,:,:,0]=x;hair[:,:,:,1]=y;hair[:,:,:,2]=z
            hair[:,:,:,3]=np.cos(theta);hair[:,:,:,4]=.12;hair[:,:,:,5]=np.sin(theta)
            tone=.48+.38*ran()+.135*depth+.072*r
            hair[:,:,:,6:9]=tone[:,:,:,None]*A([.99,.894,.833])
            ix=grid_ix(15,6).ravel()[None,:]+np.arange(count,dtype='u4')[:,None]*90+np.uint32(len(v))
            i=np.concatenate([i,ix.ravel()])
            v=np.vstack([v,hair.reshape(-1,16)])
        if name=='child':
            throat=(v[:,9]==33)&(v[:,1]>1.34)&(v[:,13]!=2)
            v[throat,0]*=.78
            v[throat,2]*=.72
            v[throat,6:9]*=.884
        self.v=v.copy()
        self.whiskers=name=='elder'
        self.jaw={'hero':.017,'child':.022,'elder':.0165}[name]
        self.g=v[:143*161].reshape(143,161,16).copy()
        g=self.g
        y=g[:,:,1]
        z=g[:,:,2]
        ox,oy,cx,cy,wide,high,w,h,scale={
         'child':(366,329,368,523,103,26,255,316,1),
         'hero':(627,493,632,884,155,20,386,648,1),
         'elder':(1826,246,1833,484,118,21,267,426,.967)}[name]
        self.rad=scale*.092*wide/w
        self.z0=scale*.092*(ox-cx)/w
        self.y0=1.64-scale*.133*(cy-oy)/h
        n=int(np.argmin(abs(y[:,80]-self.y0)))
        self.n=n
        l=np.minimum(abs((z-self.z0)/self.rad),1.07)
        target=self.y0+l**1.68*high*.133*scale/h
        front=np.clip((g[:,:,0]-.021)/.051,0,1)
        delta=(target[n]-y[n])[None,:]*np.exp(-((y-y[n:n+1])/.019)**2)*front
        g[:,:,11]-=delta*(h/(scale*.133*(1254 if name=='hero' else 724)))
        y+=delta
        self.shell=np.insert(g,n,g[n],axis=0)
        self.base=self.shell[:,:,:3].copy()
        x,y,z=self.base.transpose(2,0,1)
        l=abs((z-self.z0)/self.rad)
        f=np.clip((x-.022)/.047,0,1)
        dy=y-y[n:n+1]
        self.aperture=np.maximum(0,1-l**2)**.81*f
        self.tight=f*np.exp(-((dy/.016)**2+(l/1.06)**4))
        self.corner=f*np.exp(-((dy/.02)**2+((l-1.)/.53)**2))
        self.cheek=f*np.exp(-(((y-1.606)/.028)**2+((abs(z)-.057)/.024)**2))
        self.arc=f*np.exp(-(((y-1.664)/.013)**2+((abs(z)-.038)/.034)**2))
        self.orbit=f*np.exp(-(((y-1.628)/.008)**2+((abs(z)-.039)/.021)**2))
        self.nose=f*np.exp(-(((y-1.587)/.01)**2+((abs(z)-.017)/.012)**2))
        self.sides=f*np.exp(-(((y-1.569)/.032)**2+((abs(z)-.043)/.029)**2))
        self.drop=np.clip((1.58-y)/.042,0.,1.)*np.clip((x+.036)/.133,0,1)
        self.down=np.exp(-abs(dy/.024)**1.55)*self.aperture
        self.down[n+1:]=0
        self.drop[:n+1]*=1-np.exp(-abs(dy[:n+1]/.024)**1.55)
        self.drop[n+1:]=0
        self.lift=self.aperture*np.exp(-abs(dy/.011)**1.67)
        self.lift[:n+1]=0
        self.seal=f*np.exp(-((dy/.015)**2+(l/1.3)**4))
        self.along=z-self.z0
        self.u=self.along[n]/self.rad
        # Keep the same clothing, rig and props
        self.start=len(v)
        shape=self.shell.shape
        offset=self.start+shape[0]*shape[1]
        loops=13
        self.inner=np.tile(g[n:n+1],(loops,1,1))
        self.frac=np.linspace(0,1,loops,dtype='f')[:,None]
        self.inner[:,:,9]=46
        self.inner[:,:,10]=self.u
        self.inner[:,:,11]=self.frac
        self.inner[:,:,12]=0
        ix=grid_ix(144,161).reshape(143,160,6)
        ix=np.delete(ix,n,axis=0).ravel()+np.uint32(self.start)
        ix2=grid_ix(loops,161).reshape(loops-1,160,6)[:,64:96].ravel()+np.uint32(offset)
        self.i=np.concatenate([i[142*160*6:],ix,ix2])
        self.buffer=np.concatenate([self.v,self.shell.reshape(-1,16),self.inner.reshape(-1,16)])
        if self.whiskers:
            ids=np.where((v[:,9]==35)&(v[:,1]<1.548)&(v[:,0]>.06))[0]
            self.ids=ids
            self.hair=v[ids,:3].copy()
    def pose(self,params,muscles):
        gaze,up,grin,brow=muscles
        a,r,teeth,tongue=params
        g=self.shell
        g[:,:,:3]=self.base
        x,y,z=g[:,:,:3].transpose(2,0,1)
        amount=a*self.jaw
        taper=np.maximum(0.,1.-max(r,0.)*1.44*np.minimum(1.,(self.along/self.rad)**2))
        move=amount*(.79*self.down*taper+.59*self.drop)
        x-=move*(.19+.18*a)
        z+=.0018*self.drop*(.51*grin-.48*a)
        y+=self.orbit*(.0025*grin+.0011*brow)
        z+=self.nose*(.00117*a+.00146*grin)*np.sign(self.along)
        x-=self.sides*(.00186*a+.00114*r)
        y+=self.sides*.00164*grin
        x+=self.lift*(.00128*max(0.,r)+.0008*a)
        y+=self.corner*.0013*np.sign(self.along)*(grin-.29*brow)
        y-=move
        y+=amount*.21*self.lift*taper
        y+=self.corner*(.0051*grin-.0057*max(r,0.)-.001*a)
        x+=self.tight*(.0066*max(0.,r)+.00115*a)
        z-=self.along*(self.seal*(.315*max(0.,r)+.101*min(r,0.))-.057*grin*self.corner)
        x+=self.cheek*.0025*grin
        y+=self.cheek*.0035*grin
        y+=self.arc*(.0059*abs(brow))*(1 if brow>0 else np.clip(1.34-abs(self.along)/.038,-.55,1))
        y+=self.arc*self.along*.019*brow
        n=self.n
        for slice_ in (g[:n+1],g[n+1:]):
            va,vb=np.gradient(slice_[:,:,:3],axis=(0,1))
            slice_[:,:,3:6]=norm(np.cross(va,vb))
        d=self.frac
        m=self.inner
        m[:,:,:3]=(1-d[:,:,None])*g[n,:,:3]+d[:,:,None]*g[n+1,:,:3]
        m[:,:,0]-=(.0045+.004*a)*np.minimum(1.,np.sin(pi*d)*2.66)
        m[:,:,3:6]=A([1.,0.,0.])
        if self.whiskers:
            hair=self.hair.copy()
            hair[:,1]-=amount*.535
            hair[:,0]-=amount*.128+.0018*grin
            self.buffer[self.ids,:3]=hair
        self.buffer[self.start:]=np.vstack([g.reshape(-1,16),m.reshape(-1,16)])
        return self.buffer

