from model import *
from scipy.interpolate import CubicSpline
def shape(p,skin,tag,s,grip,role):
    skin=col(skin)
    elder=role=='elder'
    def tube(points,width,dorsal,compression=1.,nail=False,m=23):
        f=np.linspace(0,1,len(points))
        r=np.linspace(0,1,42 if nail else 27)
        def spline(a):return CubicSpline(f,A(a),bc_type='natural')(r)
        path=spline(points)
        t=norm(np.gradient(path,axis=0))
        if np.ndim(dorsal)==2:dorsal=spline(dorsal)
        u=norm(np.cross(t,dorsal));b=norm(np.cross(u,t))
        a,h=np.meshgrid(np.linspace(-pi,pi,m),r)
        rr=np.maximum(.00008,spline(width)[:,None])
        top=np.cos(a);sides=np.sin(a)
        kn=np.zeros_like(h)
        if nail:
            for at in [.32,.376,.634,.667]:
                kn+=np.exp(-((h-at)/.009)**2)
            rr=rr*(1-.041*kn)
        cross=b[:,None,:]*(compression*top[:,:,None])+u[:,None,:]*sides[:,:,None]
        xyz=path[:,None,:]+rr[:,:,None]*cross
        d,e=np.gradient(xyz,axis=(0,1));N=norm(np.cross(e,d))
        shade=(1-.138*kn-.18*(1-abs(top))**4)*(.91+.093*h)
        color=skin*shade[:,:,None]
        if nail:
            color*=1+np.exp(-((h-.826)/.23)**2)[:,:,None]*A([.065,-.032,.014])
        put(xyz,N.reshape(-1,3),color.reshape(-1,3),tag,a.ravel(),h.ravel(),float(nail),ix=grid_ix(len(r),m))
        if nail:
            # Thin curved nail plate set just over the fingertip.
            tt,xx=np.meshgrid(np.linspace(.724,.957,13),np.linspace(-1,1,13))
            tt-=.019*xx*xx;tt+=.047*xx*xx*(.957-tt)/.233
            az=xx*(.68-.175*((tt-.843)/.128)**2)
            def sample(v):return CubicSpline(r,v)(tt)
            offset=sample(rr[:,0])+.00024
            nailpts=sample(path)+offset[:,:,None]*(compression*np.cos(az)[:,:,None]*sample(b)+np.sin(az)[:,:,None]*sample(u))
            shade=skin*.76+A([.235,.184,.185])
            grid(nailpts,shade,tag,az,tt,2.)
    if grip:
        # Palm rests on the outside of the pole, with a cupped metacarpal arc.
        radius={'child':.013,'elder':.021,'farmer':.021}.get(role,.024)
        outer=Z*s
        oval(p+outer*(radius+.009)-X*.009,[.038,.046,.018],skin,tag,33)
        oval(p+outer*(radius+.004)-X*.02+U*.022,[.029,.029,.019],skin*.968,tag,25)
        for j in range(4):
            h=(1.5-j)*.0203
            tip=[3.49,3.83,3.61,3.23][j]+(.66 if role=='child' else 0.)
            ang=A([-.15,.23,.64,1.12,1.42,1.85,2.16,2.38,2.56,2.72,2.84,2.93,3.03])*tip/3.03
            rad=A([.013,.013,.012,.0115,.0107,.0104,.0096,.0094,.009,.009,.0086,.0066,.0008])*(1-.047*j)
            direction=np.sin(ang[:,None])*X+np.cos(ang[:,None])*outer
            path=p+direction*(radius+rad[:,None]*.86+.001)+U*(h-.002*np.sin(ang[:,None]*.85)-.004*j*np.maximum(ang[:,None]/tip-.6,0))
            path[-2:]+=direction[-2:]*A([[.002],[.007]])
            tube(path,rad,direction,.967,True)
        thumb=A([p+outer*.019-X*.026,p+outer*.006-X*(radius+.017)+U*.024,p-outer*.017-X*(radius+.011)+U*.04,p-outer*(radius+.004)-X*.018+U*.046,p-outer*(radius+.012)+X*.002+U*.038,p-outer*(radius+.013)+X*.024+U*.024,p-outer*(radius+.011)+X*.03+U*.02])
        tube(thumb,[.019,.017,.0148,.0136,.0127,.0104,.001],-outer+U*.46,.9,True)
    else:
        # Palm, knuckles and staggered phalanges. Waving hand has its palm facing the lens.
        out=X if elder or role in ['woman','child'] else Z*s
        along=Z if abs(out[0])>.1 else X
        sizes=[.032,.035,.035,.041,.044,.043,.039,.023,.002]
        depth=[.030,.028,.025,.022,.020,.018,.016,.012,.002]
        path=[p-U*y-out*(.005 if y>.04 else 0.) for y in [-.03,-.018,0,.026,.048,.068,.08,.088,.092]]
        a,u=np.meshgrid(np.linspace(0,TAU,49),np.linspace(0,1,38))
        def interpolate(v):return CubicSpline(np.linspace(0,1,len(sizes)),v)(u)
        xyz=interpolate(path)+(interpolate(sizes)*np.sin(a))[:,:,None]*along+(interpolate(depth)*np.cos(a))[:,:,None]*out
        grid(xyz,skin,tag,a,u)
        thumbside=-1 if elder or role in ['child','woman'] else 1
        A1=along*thumbside
        oval(p-U*.035-out*.014+A1*.015,[.014,.036,.024] if elder else [.023,.034,.014],skin*.971,tag,24)
        q=[p-U*d+A1*z-out*b for d,z,b in [(.012,.016,.009),(.026,.03,.014),(.039,.042,.019),(.053,.055,.022),(.072,.063,.027),(.085,.064,.032),(.089,.063,.033)]]
        tube(q,[.021,.019,.016,.015,.012,.0095,.001],A1,.97,True)
        for j in range(4):
            root=p-U*(.067+.004*(j==3))+A1*((1.5-j)*.0202)-out*.004
            length=[.084,.093,.089,.072][j]
            r=A([0,.09,.18,.29,.38,.49,.59,.65,.71,.79,.89,.96,1])[:,None]
            curve=(.008+.005*j if elder else .023+.006*j)
            q=root-U*length*r+A1*((1.4-j)*(.0076 if elder else .004)*r)-out*(curve*r**2.18+.003*np.sin(r*pi))
            rad=A([.012,.0116,.0106,.0108,.0103,.0098,.0091,.0094,.009,.0088,.00845,.0068,.00063])*(1.-.045*j)
            tube(q,rad,out,.91,True)
            if elder:
                for b in [.17,.26,.33]:
                    d=np.linspace(-.009,.009,10)
                    v=p+A1*((1.5-j)*.0202+d[:,None])-U*(.071+b*length+.0016*np.sin(d[:,None]*200))-out*(.0171+curve*b*b-32*d[:,None]**2)
                    from body import line
                    line(v,.00035,skin*.74,tag,4)
