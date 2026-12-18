from chronicle import *
def villager(x,z,y,s,a,bend,cloth):
    base=A([x,y,z])
    d=polar(a);b=np.cross(d,U)
    def p(x,y,z):return base+(x*d+y*U+z*b)*s
    def arm(v,w,r,r2,c):cyl(v,w,r*s,c,r2*s,12,4)
    def blob(v,r,c):oval(v,A(r)*s,c,4,14)
    skin='aa6039'
    hips=p(0,.868,0)
    for i in [-1,1]:
        m=p(.134*i,.421,i*.12)
        q=p(.218*i,.066,i*.13)
        arm(hips+b*.113*i*s,m,.115,.128,'48342a')
        arm(m,q,.101,.058,'4b3325');blob(m,[.108,.116,.108],'4e3d30')
        blob(q+d*.033,[.084,.062,.124],'4c341c')
    chest=p(.532*sin(bend),.871+.526*cos(bend),0)
    arm(hips,chest,.181,.213,cloth)
    blob(chest,[.216,.149,.201],cloth)
    rear=p(.128*sin(bend),.893+.096*cos(bend),0)
    arm(rear,rear+(chest-hips)*.115,.208,.202,'472f20')
    blob(hips,[.207,.183,.208],cloth)
    face=chest+(d*(.072+.18*sin(bend*.7))+U*.242)*s
    arm(chest,face,.095,.087,skin)
    blob(face,[.134,.173,.122],skin)
    blob(face-d*.036*s+U*.032*s,[.138,.173,.138],'292321')
    blob(face+d*.127*s-U*.013*s,[.033,.031,.021],skin)
    top=face+U*s*.134
    delta=norm(U+d*.24*bend)
    arm(top,top+delta*s*.214,.427,.047,'bf893a')
    arm(top-U*s*.025,top,.427,.427,'865632')
    for k in range(28):
        tip=top+norm(polar(k*TAU/28.)-delta*delta.dot(polar(k*TAU/28.)))*s*.423
        arm(tip,top+delta*s*.212,.005,.003,'dfb264')
    hands=chest+(d*.294-U*.426)*s
    for i in [-1.,1.]:
        sh=chest+b*(i*.178*s)
        el=sh+(d*.062-U*.314)*s
        tip=hands+b*i*s*.055
        blob(sh,[.126,.117,.12],cloth)
        arm(sh,el,.113,.133,cloth);arm(el,el+U*.031*s,.136,.138,'93857a')
        arm(el,tip,.072,.048,skin)
        blob(tip,[.063,.055,.067],skin)
        for finger in range(4):
            a1=tip+d*(finger-1.5)*.024*s
            arm(a1,a1-b*i*.047*s-U*.045*s,.013,.01,skin)
    for j in range(31):
        dd=norm(b*rnd(-1,1)+d*rnd(-1,1)+U*rnd(-.16,.18))
        end=hands+(U*rnd(.41,.57)+dd*rnd(.08,.28))*s
        arm(hands+dd*.113*s-U*s*.44,end,.011,.007,'edac42')
        arm(end,end+dd*.093*s-U*.12*s,.021,.031,'e8ac49')
def harvest():
    start(450)
    def g(x,z):return .162*np.sin(.27*x-.33*z)+.234*np.cos(.41*x+.196*z)-.041*z
    xx,zz=np.meshgrid(np.linspace(-51,51,191),np.linspace(-55.,16.,154))
    grid(A(np.stack((xx,g(xx,zz)-.08,zz),axis=-1)),'af6324',1,up=True)
    for j in range(3):
        n=[23400,15400,7724][j]
        sx=[10.,19.,29.][j]
        x=M.rng.uniform(-sx,sx,(n,1))
        z=M.rng.uniform([-3.,-12.,-23.][j],[8.92,-3.,-12.][j],(n,1))
        y=g(x,z)
        sz=M.rng.uniform(.51,.97,(n,1))
        path=np.abs(x-1.61*np.sin(z*.25)-.714)
        sz*=np.where(path<1.,.29,1.)
        roots=np.hstack((x,y,z))
        wind=M.rng.uniform(-.167,.167,(n,3));wind[:,1]=0.
        h=(U+wind)*sz*.5
        cross=norm(np.cross(h,U))*M.rng.uniform(.017,.039,(n,1))
        tr=(M.rng.uniform(.61,1.15,(n,1))+.112*np.sin(x*2.71+z*.45))
        color=col('d79b26')*tr
        cards(roots+h,h,cross,color,20)
        mid=roots+2*h
        offset=(U*.082+X*.106+wind*.42)*sz
        cards(mid+offset,offset,(-X*.89+U)*M.rng.uniform(.013,.029,(n,1)),col('ffbf48')*tr,21)
        if j==0:
            cards(roots+h*1.18+wind,h*.63+wind*1.4,cross*.71,col('c38c33')*tr,20)
    for k,(x,z,s,ang,f,c) in enumerate([(-1.57,2.3,1.11,-.674,.648,'2c4853'),(2.918,-.49,1.063,-2.39,.953,'884027'),(-5.2,-4.33,1.074,-.24,.462,'4e3931'),(1.83,-6.38,.895,-.76,.42,'796445')]):
        villager(x,z,g(x,z),s,ang,f,c)
    for j in range(2):
        for k in range(10):
            x=k*6.51-31.+rnd(-.81,.91);z=rnd(-21.,-16.)-j*7.71
            y=g(x,z)+.104
            hall(A([x,y,z]),rnd(2.22,3.45),rnd(.75,1.33),.26,False,False)
            if k%2==0:tree(A([x+3.4,y-.14,z+4.23]),rnd(3.74,6.81),['85501b','c18322','de7524'],.22)
    tree(A([7.24,.13,.64]),6.35,['a95c23','d89428','b15519'],.69)
    tree(A([-8.93,.1,.47]),5.44,['8a5e17','d19028','d36a1d'],.62)
    flock(A([-4.73,4.84,-6.31]),9,.762)
    petals(A([-5.,3.71,-.42]),A([12.,4.84,9.]),233,'ffc155',.056)
    return finish()
