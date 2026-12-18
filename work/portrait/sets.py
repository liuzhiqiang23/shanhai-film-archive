from body import *
import time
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

pink=['e27781','f79192','ffb5a2','ffcbba','e27578','feceb9','fff0dd']
olive=['304d2c','5e7c38','97a93c','9baf41','678730']
def peach(p,s,rich=1.,cs=pink):
    p=A(p)
    bark='49312a'
    def twig(p,d,r,level):
        g=norm(np.cross(d,Z))
        segs=A([p,p+d*.22+g*r*1.46,p+d*.49-g*r,p+d*.72+polar(rnd(-3,3))*r*1.81,p+d])
        line(segs,np.linspace(r,r*.524,5),bark,4,7 if level>1 else 5)
        if level==0:
            a=s*rnd(.122,.187)
            n=int(57*rich)
            foliage(p+d,(a,a*.723,a),random.choice(cs),n,s*.023 if rich>1. else s*.036,37)
            foliage(p+d*.49,(a*.7,a*.43,a*.65),random.choice(cs),n//2,s*.026 if rich>1. else s*.033,37)
            if rich>=1.:foliage(p+d*.41,(a*.73,a*.47,a*.67),random.choice(olive),24,s*.018)
            return
        for j in range(3):
            delta=(d*.39+U*s*rnd(.071,.181)+polar(j*2.08+rnd(-.62,.82))*s*(.082+.078*level))
            twig(segs[4-j],delta,r*.57,level-1)
    for j in range(4):
        twig(p,polar(j*1.56+rnd(-.2,.39))*s*rnd(.105,.323)+U*s*rnd(.28,.58),s*.036,2 if rich>=.67 else 1)
    for i in range(5):cyl(p+U*.21*s,p+polar(i*1.26)*s*.17,.061*s,bark,.013*s,7,4)
def spray(p0,p1,n,r,c,s=.016,k=41):
    p=M.rng.uniform(0,1,(n,3))*(A(p1)-A(p0))+A(p0)
    a=p[:,0:1];p[:,1]+=.044*np.sin(p[:,2]*1.26+a[:,0])
    height=M.rng.uniform(.23,1.,(n,1))*r
    axis=U+M.rng.standard_normal((n,3))*[.27,.07,.29]
    d=norm(np.cross(axis,Z))*s*.057
    h=axis*height*.5
    cards(p+h,h,d,col('8a992f')*M.rng.uniform(.6,1.12,(n,1)),3)
    corolla(p+2*h,s,k,c)
def corolla(pts,s,k,c):
    n=len(pts);a=M.rng.uniform(0.,6.28,(n,1))
    d=np.column_stack([np.cos(a),np.sin(a),.33*np.sin(a*4.)])*s*M.rng.uniform(.6,1.6,(n,1))
    h=norm(np.cross(d,M.rng.standard_normal((n,3))))*np.linalg.norm(d,axis=1,keepdims=True)
    cards(pts,h,d,col(c)*M.rng.uniform(.73,1.3,(n,1)),k,M.rng.uniform(0.,6.28,n))
def grass(x0,x1,z0,z1,h,n,y=0.,c='879033',k=3):
    pts=M.rng.uniform((x0,y-.027,z0),(x1,y+.011,z1),(n,3))
    dh=norm(M.rng.standard_normal((n,3))*[.238,.104,.24]+U)*M.rng.uniform(.16,.65,(n,1))*h
    w=norm(np.cross(dh,U))*M.rng.uniform(.017,.061,(n,1))*h
    cards(pts+dh,dh,w,col(c)*M.rng.uniform(.611,1.42,(n,1)),k,M.rng.uniform(0.,6.28,n))
    return pts+2*dh
def fence(xmin,xmax,z,h=.617):
    for x in np.arange(xmin,xmax,.377):
        tilt=rnd(-.11,.11)
        cyl([x,-.02,z],[x+tilt,h*rnd(.89,1.22),z+.011],.031,'755434',.023,7,4)
        for y in [.165,.435]:
            cyl([x-.026,y,z+.032],[x+.395,y+.009,z+.034],.022,'ad7845',m=7,k=4)
            oval([x+tilt*y/.61,y,z+.04],[.021,.033,.026],'54381c',4,7)
def banks(j):
    # Landmarks beside the river
    if j in (0,21,18):
        snow=j==18
        for sign in [-1,1]:
            pos=A([sign*(8 if not snow else 6),-.44,-6.91])
            for _ in range(14):
                p=pos+X*rnd(-3,3)+Z*rnd(-1.2,1.2)
                rock(p,A([rnd(.5,1.64),rnd(.51,1.34),rnd(.61,1.39)]),'546358',10)
                if snow:oval(p+U*.762,[1.08,.434,.99],'e3dbd0',0,9,True)
                else:tuft(p+U*.61,.542,'81953d',41)
            tree(pos,4.76 if j==21 else 3.73,('f4f3ed','d6dfe9') if snow else ('263d29','426142','526e36'),.45,sign,True)
        if j==0:
            petals([-2.8,2.41,.12],[5.,2.41,2.58],59,'ff9e9c',.055,38)
            flock(A([3.44,3.281,-1.]),6,.63,True)
            for x in [-10.,-9.,-8.,7.,8.,9.,10.]:lotus(A([x,.0,rnd(4.22,6.43)]),1.23,False)
        if snow:petals([.0,3.76,.0],[13.,4.2,7.34],1475,'e2e1de',.036,40)
        if j==21:flock(A([-.42,4.,-4.44]),7,.617,False)
    if j==1:
        flock(A([-.53,2.99,-5.3]),6,.494,True)
    if j in (4,5):
        petals([-.963,3.52,.128],[8.,4.,4.22],402,'ffaca9',.052,38)
        for x in np.arange(-10.,12.,2.31):
            z=rnd(-5.21,-3.68)
            for k in range(7):
                p=A([x+rnd(-1.73,1.52),-.324,z+rnd(-.888,1.091)])
                rock(p,(rnd(.59,1.63),rnd(.49,1.07),rnd(.49,1.23)),'867c67')
                bush(p+U*.533,.447,olive,121)
                tuft(p+U*.61,.38,'749031',62)
            peach(A([x,.26,z]),rnd(2.66,4.51),1.)
            lotus(A([x,.0,z+.9]),.671,False)
        for n in range(45):
            x=rnd(-8,8)
            if abs(x)<1.93:continue
            p=A([x,.017,rnd(1.61,3.7)])
            lotus(p,rnd(.36,.79),False)
        if j==4:
            peach(A([-7.12,-.19,3.39]),3.63,1.71)
            peach(A([5.963,-.23,3.89]),4.36,1.43)
        if j==5:
            for z in np.arange(-8.,7.,1.2):
                d=abs(z)
                if d<1.12:continue
                p=A([4.61+rnd(-.43,.27),-.4,z])
                rock(p,(rnd(1.,1.71),rnd(4.74,7.29),1.17),'716961',16)
                bush(p+U*1.76+X*(-1.32),.798)
                for k in range(4):rock(p+X*rnd(-1.61,-.46)+Z*rnd(-.51,.54),(.887,1.17,.87),'776653')
            rock(A([4.69,5.4,.0]),(1.63,2.88,3.91),'64594c',23)
            for h in np.arange(-.91,1.02,.22):
                end=A([4.1,2.89,h])
                line([end,end-U*rnd(.37,.93)+X*.127],.017,'647734',4)
                foliage(end-U*.19,[.133,.42,.095],'739338',53,.087)
            peach([2.74,.47,2.81],3.116,1.07)
            box([4.1,.19,0],[2.037,.432,2.692],'7b725f',1)
    if j in (19,20,21):
        for k in range(67):
            p=A([rnd(-7,8),rnd(.27,4.32),rnd(-6,2.81)])
            oval(p,[.012,.014,.012],'ffbc5a',19,6)
def canyon(j):
    winter=j==17
    def center(z):return 3.96*np.sin(z*.105)
    def breadth(z):return 4.54+.69*np.sin(z*.31)+.329*np.cos(z*.56)
    def terrain(d,z):
        v=d-breadth(z)
        return (v*.43+np.maximum(v,0)*(.23*np.sin(z*.235)+.146*np.sin(z*.617+d*.43)+.19)+.174*np.sin(z*1.97+d*1.72)+.181*np.cos(d*3.7-z*.4))
    for s in [-1,1]:
        d,z=np.meshgrid(np.linspace(2.93,43.,119),np.linspace(-73.,41.,341))
        p=A(np.stack([center(z)+s*d,terrain(d,z),z],-1))
        grid(p,'dbe2e3' if winter else '6c7330',26,up=True)
        for i in range(223):
            z=rnd(-58.,33.)
            d=breadth(z)+rnd(-.76,.45);p=A([center(z)+s*d,-.068,z]);r=rnd(.19,.834)
            rock(p,(r*.74,r*.75,r),'534946',7)
            if winter:oval(p+U*.324*r,(r*.67,r*.63,r*.93),'e4e6ee',6,7,True)
            else:bush(p+U*.34*r,.441*r,olive,18)
        # Densely clustered canopies in the valley, height-graded treeline
        for j0 in range(307):
            z=rnd(-59.,34.)
            d=4.94+19.*random.random()**1.58
            p=A([center(z)+s*d,terrain(d,z)-.11,z])
            h=rnd(1.73,5.72)
            if winter:
                cyl(p,p+U*h,.104,'3e392f',.018,5,4)
                for k in range(7):
                    ax=TAU*np.arange(9)/9.+k*2.417+rnd(-1.,1.)
                    d=A(np.column_stack([np.cos(ax),np.zeros(9),np.sin(ax)]))
                    size=M.rng.uniform(.72,1.22,(9,1))*h*(.25-.027*k)
                    b=p+U*h*(.187+.125*k)
                    tip=b+(d-U*.32)*size
                    edge=norm(np.cross(d,U))*size*.342
                    mid=(b+tip)*.5+U*size*.12
                    p0=np.stack([mid-edge,mid+edge,tip,mid-edge,mid+edge,b+0*d],1)
                    put(p0,U,'264045')
                    for zz in range(2):
                        p1=mid+(tip-mid)*zz*.57+U*h*.009
                        cards(p1,d*size*.654-U*.044*h,edge*1.16,col('dbe6ec')*M.rng.uniform(.761,1.34,(9,1)),42)
            else:
                cyl(p,p+U*.72*h,.101,'51402c',.024,5,4)
                hue=random.choice(pink if random.random()<.79 else olive)
                top=p+U*h*.75
                for k in range(3):
                    tip=top+polar(k*2.1)*(h*.212)+U*rnd(-.171,.151)*h
                    r=h*rnd(.175,.277)
                    cyl(p+U*.393*h,tip,.061,'4d3221',.024,4,4)
                    foliage(tip,(r,r*.96,r),hue,84,h*.081,43)
                    foliage(tip+U*r*.37,(r*.91,r*.81,r*.81),fade(hue,1.07),33,h*.055,43)
        if not winter:
            for i in range(21):
                z=rnd(-29.,21.);d=breadth(z)+rnd(.293,.793)
                peach([center(z)+s*d,terrain(d,z),z],rnd(2.27,3.42),.54)
    if winter:petals([0,14,-8],[26,14,33],2197,'eaeff9',.063,40)
    else:petals([0,4,-8],[7,4.42,34],1250,'ffc7c4',.079,38)
    for i in range(37):
        z=rnd(-43.,21.)
        p=A([center(z)+rnd(-2.86,2.86),-.13,z])
        r=rnd(.137,.736)
        rock(p,(r,r*.898,r*1.32),'736b60',9)
        if winter:oval(p+U*.347*r,[r*.867,r*.8,r*1.34],'dedfe4',0,8,True)

