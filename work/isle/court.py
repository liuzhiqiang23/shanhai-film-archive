from river import *
def vessel_bronze(p,s):
    patina='457367';shade='27493e'; gilt='d7a258'
    def vec(x,y,z):return p+s*A([x,y,z])
    for i in range(3):
        u=polar(i*TAU/3+pi/2)
        a=p+u*.379*s
        cyl(a+U*s*.61,a+u*.116*s,.102*s,shade,.066*s,12,4)
        for j in range(2):
            o=a+u*(.096-.057*j)*s+U*(.082+.31*j)*s
            cyl(o,o+.039*s*U,.079*s,gilt,m=13,k=8)
    for h,r,top,r2,c in [(.394,.33,.50,.580,shade),(.504,.583,.683,.682,patina),(.68,.68,1.03,.732,shade),(1.03,.732,1.113,.794,patina),(1.11,.788,1.205,.77,shade),(1.2,.78,1.242,.671,gilt),(1.24,.677,1.057,.586,shade)]:
        cyl(vec(0,h,0),vec(0,top,0),s*r,c,s*r2,48,4)
    for f,r in [(.553,.617),(.674,.692),(.72,.705),(1.006,.747),(1.038,.753),(1.113,.795)]:
        cyl(vec(0,f,0),vec(0,f+.023,0),r*s,gilt,m=48,k=8)
    for j in range(16):
        d=polar(j*TAU/16);b=np.cross(d,U)
        o=p+d*.712*s+U*.876*s
        for m in range(2):
            a=m*.05
            q=[o+s*(b*(.118-a)*cos(j*pi/2)+U*(.128-a)*sin(j*pi/2)) for j in range(5)]
            poles(q,.011*s,gilt,8,m=5)
        oval(o,[.031*s]*3,gilt,8,6)
    for sign in [-1.,1.]:
        a=vec(sign*.672,1.18,-.23)
        b=a+Z*.46*s
        for v in [a,b]:
            box(v+U*.208*s,A([.112,.506,.089])*s,shade,4)
            box(v+U*.372*s,A([.123,.037,.101])*s,gilt,8)
        box((a+b)*.5+U*.412*s,A([.119,.103,.544])*s,patina,4)
        box((a+b)*.5+U*.454*s,A([.128,.021,.547])*s,gilt,8)
def monarch(p,s,king=True):
    def v(x,y,z):return p+A([x,y,z])*s
    def ov(a,b,c,k=0):oval(a,A(b)*s,c,k,14)
    body='262833' if king else '832618'
    scarlet='a3321c' if king else '642619'
    gold='ebb45e' if king else 'bd8339'
    def gown(top,btm,w1,w2,d1,d2,c,k=24):
        a,b=np.meshgrid(np.linspace(0,TAU,73),np.linspace(0,1,12))
        co=np.cos(a);si=np.sin(a)
        f=1.+(1.-b)*.061*np.sin(a*17+.29*b)
        x=(w2+(w1-w2)*b)*co*f
        z=(d2+(d1-d2)*b)*si*f+.118*(1.-b)**2
        y=btm+(top-btm)*b
        grid(p+s*A(np.stack((x,y,z),axis=-1)),c,k,a/TAU,1.-b)
    gown(1.25,.026,.167,.49,.16,.333,body)
    gown(.163,.105,.465,.487,.316,.336,gold,8)
    gown(.107,.033,.49,.51,.335,.35,scarlet,0)
    gown(1.557,.74,.282,.289,.146,.211,body)
    ov(v(0,1.506,0),(.298,.112,.159),body)
    for sign in [-1.,1.]:
        ov(v(sign*.248,1.482,0.),(.164,.127,.147),body)
        for k in range(3):
            ov(v(sign*(.28+.018*k),1.478-.044*k,.0),(.136,.048,.161),gold if k==1 else scarlet,8)
    for z in [-1,1]:
        a=v(z*.255,1.505,0);b=v(z*.344,1.094,-.171);d=v(z*.199,1.16,-.413)
        cyl(a,b,.128*s,body,.199*s,13,24)
        ov(b,(.195,.187,.196),body)
        cyl(b,d,.203*s,body,.227*s,13,24)
        cyl(d,d-.067*s*Z,.234*s,scarlet,.235*s,14)
        cyl(d,d-.019*s*Z,.241*s,gold,m=14,k=8)
        ov(v(z*.323,.884,-.167),(.179,.383,.183),body)
        cyl(v(z*.275,1.376,.112),v(z*.272,.598,.011),.031*s,gold,.019*s,7,8)
        for i in range(4):ov(v(z*.272,.53-.043*i,.013),(.027,.042,.027),gold,8)
    gown(1.098,1.008,.304,.311,.224,.23,scarlet,0)
    for y in [1.01,1.084]:
        gown(y+.018,y,.317,.318,.24,.24,gold,8)
    for sig in [-1,1]:
        for k in range(2):
            strip=[]
            for z in np.linspace(.0,1.,33):
                base=v(sig*(.103+.115*z+.029*sin(z*7.14)),1.056-.94*z,.254+.114*z)
                strip.append([base+X*s*f for f in [-.04,.04]])
            if k==0:grid(A(strip),'8b1c14',4)
            else:poles([a[0] for a in strip],s*.006,gold,8,m=5)
    for y,r,c in [(1.536,.168,scarlet),(1.58,.15,gold),(1.604,.11,'c78f66')]:
        cyl(v(0,y,0),v(0,y+.09,0),r*s,c,m=18)
    ov(v(0,1.78,-.022),(.138,.19,.15),'d89870')
    ov(v(0,1.807,.028),(.146,.166,.139),'17141a')
    if king:
        cyl(v(0,1.89,0),v(0,2.072,0),.156*s,'261d1a',.122*s,m=21)
        cyl(v(0,1.94,0),v(0,1.977,0),.153*s,gold,m=19,k=8)
        box(v(0,2.084,0),A([.469,.05,.594])*s,'251618',0)
        box(v(0,2.059,0),A([.47,.014,.594])*s,gold,8)
        for i in range(10):
            for z in [-1,1]:
                a=v(-.205+.0454*i,2.05,z*.267)
                cyl(a,a-U*s*.274,s*.0041,brass,m=4)
                for j in range(6):oval(a-U*(j*.048+.043)*s,A([.012,.018,.012])*s,random.choice(['dbba64','d1cd9a','ac8541']),8,6)
        for tr in [.099,.118,.127]:
            pts=[v(cos(a)*tr,1.331+sin(a)*tr,.219) for a in np.linspace(0,TAU,33)]
            poles(pts,.008*s,gold,8,m=5)
        for k in range(7):
            pts=[v(cos(k*.898+a*.117)*(.051+.046*cos(a)),1.331+sin(k*.898+a*.117)*(.051+.046*cos(a)),.22) for a in np.linspace(0,6.28,28)]
            poles(pts,.005*s,gold,8,m=5)
    else:
        cyl(v(0,1.89,0),v(0,2.043,0),.147*s,'241b1b',.092*s,13)
        cyl(v(-.21,1.97,0),v(.21,1.97,0),.014*s,gold,m=6)
def ritual():
    start(138)
    frame(A([0,-.366,3.]),21.,.82,16.6,'967c57',26)
    for j in range(3):frame(A([0,.06+j*.117,1.]),6.68-.4*j,.18,3.42-.33*j,'afa282',26)
    for i in range(-9,10):
        p=A([i*1.05,0.,-3.39])
        cyl(p,p+U*.847,.077,'ab9571',m=9)
        oval(p+U*.85,(.11,.143,.111),'aa9a85',1,8)
    for y in [.22,.62]:
        cyl(A([-9.81,y,-3.39]),A([9.81,y,-3.39]),.079,'c4b199',m=7)
    for x in [-1,1]:
        flags(A([x*5.67,0.,-2.83]),4.68,.88)
        flags(A([x*4.85,0.,1.]),3.66,.89)
        for k in [-1,1]:monarch(A([x*(3.8+k*.62),0.,2.84+k*.41]),.891,False)
        pagoda(A([x*15.,-4.,-34.]),4.9,7)
        for j in range(4):hall(A([x*(6.91+9.*j),-1.,-21.]),3.57,1.07,.29)
    for x in [-6.,6.]:
        cyl(A([x,-3.,-6.]),A([x,5.3,-6.]),.438,'88332a',.38,m=21,k=4)
        for z in [.34,3.96,4.53]:cyl(A([x,z,-6.]),A([x,z+.18,-6.]),.481,brass,m=21)
    monarch(A([.624,.402,.851]),1.38)
    vessel_bronze(A([-1.15,.402,.62]),1.346)
    petals(A([-.26,2.72,-.19]),A([9.,4.,6.]),220,'ffb85a',.024,17)
    flock(A([-3.,4.66,-8.41]),10,.48)
    return finish()
