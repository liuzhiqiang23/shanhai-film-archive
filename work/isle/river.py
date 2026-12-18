from temple import *
def flags(p,h,width=1.,c='c02b15'):
    cyl(p,p+U*h,.014*h,'633927',.009*h,8,4)
    oval(p+U*h,(.026*h,.05*h,.026*h),gold,8,8)
    for y in [.47,.52,.93,.962]:
        cyl(p+U*h*y,p+U*h*(y+.018),h*.016,brass,m=7)
    a,b=np.meshgrid(np.linspace(0.,1.,24),np.linspace(0.,1.,17))
    po=p+h*(a[:,:,None]*width*.481*X+(.53+b[:,:,None]*.39)*U)
    grid(po,c,11,a,b)
def flock(p,n,scale=1.,light=False):
    color='f4eee3' if light else '19282d'
    for j in range(n):
        s=rnd(.64,1.09)*scale
        o=p+X*(-j*1.49+rnd(-.51,.37))*scale+U*(rnd(-.33,.48)+abs(3-j)*.16)*scale+Z*(.82*j+rnd(-1.,.82))*scale
        def bird(data,c):
            a=A(data)*s
            put(a+o,U,c,13,a[:,2],0,j)
        def shape(offset,size,c):
            xyz,ix,_,_=ball(10)
            vs=(xyz*size+offset)*s
            put(vs+o,xyz,c,13,0.,0.,j,ix=ix)
        shape((0.,.006,0.),(.372,.078,.078),color)
        shape((.478,.064,0.),(.074,.061,.057),color)
        shape((.327,.039,0.),(.166,.042,.043),color)
        bird([(.532,.028,0.),(.701,.053,0.),(.512,.089,0.)],'9d5118')
        bird([(-.524,-.011,.114),(-.225,.01,0),(-.524,-.011,-.114)],color)
        bird([(-.55,-.018,.055),(-.236,-.013,0),(-.788,-.04,.023)],'273333')
        for sign in (-1,1):
            section=[(0.,.14,-.155,.034),(.21,.19,-.19,.099),(.41,.193,-.21,.124),(.57,.12,-.20,.128),(.71,.046,-.186,.103),(.886,-.153,-.177,.057)]
            for k in range(len(section)-1):
                r,x,y,h=section[k];r2,x2,y2,h2=section[k+1]
                a,b,d,e=(x,h,r*sign),(y,h,r*sign),(y2,h2,r2*sign),(x2,h2,r2*sign)
                bird([a,b,d,d,e,a],color if k<4 else '243139')
                for n in range(3):
                    v0=A(b)+(A(d)-A(b))*n/3.
                    v1=v0+(A(d)-A(b))*.394
                    tip=v0+A([-.069-.067*r,-.021,.052*sign])
                    bird([v0,v1,tip],color if k<3 else '203337')
def petals(pos,rad,n=110,c='ffc0b6',s=.052,kind=18):
    p=A(pos)+M.rng.uniform(-1.,1.,(n,3))*rad
    r=M.rng.uniform(.57,1.38,(n,1))*s
    h=norm(M.rng.normal(size=(n,3)))*r
    d=norm(np.cross(h,M.rng.normal(size=(n,3))))*r*.58
    cards(p,h,d,col(c)*M.rng.uniform(.76,1.23,(n,1)),kind,M.rng.uniform(0.,6.28,n))
def sky_lights(pos,spread,n=98,s=.147):
    for _ in range(n):
        p=pos+A([rnd(-1,1),rnd(-1,1),rnd(-1,1)])*spread
        ss=s*rnd(.47,1.47)
        r=rnd(.52,1.)
        oval(p,[ss,1.44*ss,ss],fade('ff7521',r),16,12)
def vessel(size=1.):
    def pos(x,y,z):return A([x,y,z])*size
    def bar(p,q,r,c,k=12):cyl(p,q,r*size,c,m=7,k=k)
    def plank(p,d,c,k=12):box(p,A(d)*size,c,k)
    for side in [-1,1]:
        g=np.linspace(-1.,1.,33)[:,None]
        for j in range(6):
            a=j/6
            h=-.16+.874*a+.46*g**4
            w=.869*side*(.61+.498*a)*(1.-.716*abs(g)**3.6)
            v=np.column_stack([g*(3.37+.39*a),h,w])*size
            if j>0:grid(np.array([prev,v]),random.choice(['381e1a','613a28','5d3723']),12)
            prev=v
        poles(v,.065*size,'ca8540',12,7)
        for j in range(-4,5):
            bar(pos(j*.719,.51,side*.694),pos(j*.719,.826,side*.694),.031,brass)
        bar(pos(-2.86,.81,side*.695),pos(2.86,.81,side*.695),.036,'ae714e')
        for x in [-1.86,-.95,0,.94,1.86]:
            bar(pos(x,.42,.63*side),pos(x,1.59,.63*side),.053,wood)
    plank(pos(0,.456,0),(6.4,.109,1.199),'a06839')
    for j in [-1,1]:
        bar(pos(j*2.92,.43,0),pos(j*2.92,1.78,0),.046,wood)
        bar(pos(j*2.94,1.76,0),pos(j*3.36,1.76,0),.039,brass)
        oval(pos(j*3.25,1.496,0),pos(.169,.249,.169),'ff872f',15,12)
    for x in [-1.,1.]:
        plank(pos(.26,1.03,x*.57),(3.17,.827,.044),'ffac4b',22)
    plank(pos(.25,1.041,0),(3.,1.,1.043),'582417')
    for i in range(13):
        y=1.58+.51*cos(i/12.*pi-pi/2)
        z=.953*sin(i/12.*pi-pi/2)
        plank(pos(.19,y,z),(4.29,.115,.252),'544335')
        if i%3==0:bar(pos(-2.,y+.03,z),pos(2.37,y+.03,z),.056,'938162')
    for x in [-1.96,-1.06,1.49,2.33]:
        arc=[pos(x,1.61+.55*cos(t),.986*sin(t)) for t in np.linspace(-pi/2,pi/2,14)]
        poles(arc,.047*size,'70452a',12)
    bar(pos(-2.17,1.47,.684),pos(-4.22,-.072,1.17),.048,'b49161')
def wall(y,z,L,h,c='7a7265',castle=True):
    frame(A([0,y+h*.5,z]),2*L,h,1.52,c,1)
    frame(A([0,y+h,z]),2*L+.12,.194,1.89,'494744',1)
    if castle:
        for x in np.arange(-L,L,1.49):
            frame(A([x,y+h+.38,z]),1.035,.698,1.42,'968d7e',1)
def stoneway(z=6.,y=2.45,L=24.):
    for i in range(-6,7):
        x=i*L/6
        yy=y-.0035*x*x
        base=A([x,yy,z])
        for dr in [-1,1]:
            cyl(base+Z*dr*.796-U*3.6,base+Z*dr*.796,.242,'574336',m=6,k=4)
        if i<6:
            p=base+X*L/12
            qy=y-.0035*(x+L/6)**2
            dx=1./6*L
            for zz in [-1,1]:
                a=base+Z*zz*.861
                b=a+X*dx+U*(qy-yy)
                rail(a,b,.69,5,.053,False)
                cyl(a-U*.166,b-U*.166,.197,'8e4d2d',m=7)
                if i%2==0 and zz==1:
                    cyl(a,a+U*1.85,.067,dark,m=6)
                    lamp(a+U*1.97,.212)
            plane(base+Z*.94,base-Z*.94,base-Z*.94+X*dx+U*(qy-yy),base+Z*.94+X*dx+U*(qy-yy),'6d5034',4)
def citadel(ruined=False):
    start(352)
    frame(A([0,.08,-13.]),72,1.96,29,'756651',1)
    for j in range(2):
        frame(A([0,1.21+j*2.07,-14.67]),31.3-j*5.8,2.48,14.2-j*2.57,'9d8d76',1)
    for j in range(24):
        frame(A([0,1.12+.156*j,-2.48-.283*j]),6.1,.275,.54,'cfb68a',1)
    wall(.4,-1.54,34.,2.81)
    frame(A([0,3.63,-1.41]),10.4,.94,3.35,'9b7349',1)
    for i in [-1,1]:
        frame(A([i*3.65,2.817,-.76]),1.35,2.83,1.5,'795341',1)
    frame(A([0,2.04,-.631]),4.57,3.044,.33,'341716',4)
    for j in range(19):
        base=A([(j-9)*.224,1.91,-.4])
        for k in range(5):oval(base+U*.314*k,[.044,.044,.035],brass,8,6)
    if not ruined:
        hall(A([0.,4.01,-1.53]),2.64,1.54,.84,True)
        hall(A([0.,4.73,-13.21]),6.2,1.42,.97,True)
        hall(A([0.,9.53,-13.21]),4.24,1.385,.63,True)
        for dr in [-1.,1.]:
            for j in [0,1]:
                x=dr*(12.+j*10.7)
                hall(A([x,3.27,-2.19]),2.97,1.,.5,True)
                pagoda(A([dr*(15.4+j*12),1.09,-12-j*7]),3.8-j*.6,7-j,.27)
            for n in range(6):
                p=A([(4.9+n*3.1)*dr,3.25,-1.07])
                flags(p,3.75 if n%2==0 else 2.87,.97)
        for j in range(27):
            p=A([rnd(-36,36),1.04,rnd(-27.,-18.)])
            hall(p,rnd(1.65,3.82),rnd(.67,1.46),.21)
        for x in (-21.,-17.8,-8.,7.8,18.,21.):
            tree(A([x,1.1,.23]),rnd(3.34,5.47),('894b22','854522','c2832a'),.146)
        for x in np.linspace(-31.,31.,31):
            lamp(A([x,2.73,.057]),.24)
        stoneway(7.4,2.14,28.)
        for i in [-1.,1.]:
            for j in range(7):
                p=A([i*(4.34+j*2.27),0.,rnd(11.3,14.)])
                h=rnd(5.33,8.54)
                flags(p,h,1.18,random.choice(['931b1a','ac1517','8f3024']))
        flock(A([-7.,12.,.5]),9,.77,True)
    else:
        for j in range(14):
            p=A([rnd(-16.,16.),3.36,rnd(-3.,-1.46)])
            b=rnd(.56,4.31)
            cyl(p,p+U*b+X*rnd(-.51,.43),.24,'3f3025',.18,8,4)
        for j in range(16):
            p=A([rnd(-12.,12.),4.2,rnd(-15.,-8.37)])
            b=rnd(1.,7.56)
            cyl(p,p+U*b+X*rnd(-.83,.96),.515,'40231a',.36,7,4)
            if j%4==0:cyl(p+U*b,p+U*(b-.71)+X*rnd(-4.,4.),.195,dark,m=6)
        for j in range(167):
            p=A([rnd(-28.,28.),2.96,rnd(-2.,-.32)])
            rock(p,(rnd(.22,1.61),rnd(.23,1.45),rnd(.33,1.47)),'64564b',6)
        for j in range(32):
            p=A([rnd(-17.,17.),-.45,rnd(4.3,8.37)])
            cyl(p,p+U*rnd(.72,2.8)+X*rnd(-.94,.61),.245,'392d28',.166,6)
        for i in range(8):
            p=A([rnd(-18.,17.),rnd(.13,.77),rnd(.44,10.)])
            cyl(p,p+X*rnd(1.1,5.88)-U*1.66,.326,'4b2e21',.19,7)
        petals(A([-2.4,5.,3.]),A([19,8.7,12.]),1287,'ff7925',.037,17)
        flock(A([-12.,7.6,2.]),9,1.18)
    return finish()
def port():
    start(305)
    for j in range(5):
        frame(A([0,j*1.37-.05,-j*7.24-4.1]),112,2.51,8.3,'7d7068',1)
        for n in range(15):
            x=(n-7)*7.41+rnd(-1.61,1.61)
            p=A([x,j*1.37+1.,-4.3-j*7.23+rnd(-1.34,1.31)])
            r=rnd(1.7,2.46)
            for q in range(random.choice([1,2,2,3])):
                hall(p,r,rnd(1.02,1.41),.13,False)
                p=p+U*.91*r;r*=.828
    for i,x in enumerate([-31.,-10.,11.,25.,36.]):
        pagoda(A([x,4.6,-16]),rnd(3.,4.44),random.choice([7,8,9]),.53)
    stoneway(3.,2.12,39.)
    for j in range(50):
        lamp(A([rnd(-36.,36.),rnd(2.,4.),-.23]),.219)
    sky_lights(A([0.,10.,-2.]),A([39.,10.,22.]),201,.131)
    vessel(1.19)
    for x,z in [(-5.42,21.7),(9.21,22.8)]:
        p=A([x,0,z])
        cyl(p-U*.5,p+U*5.9,.217,'3e291d',.157,10,4)
        cyl(p+U*3.7,p+U*2.74+X*1.84,.087,'372318',m=7)
        cyl(p+U*3.97,p+U*3.97+X*1.17,.096,wood2,m=6)
        cyl(p+U*3.97+X*1.,p+U*3.24+X*1.,.035,brass,m=5)
        lamp(p+U*3.11+X*1.,.34)
    return finish()
