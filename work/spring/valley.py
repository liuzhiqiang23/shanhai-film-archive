from sets import *
def floor(x,z,w,d,color):
    box([x,-.155,z],[w,.308,d],color,26)
def border(a,b,z,d,h):
    grass(a,b,z,z+d,h,round(900*(b-a)*d))
    spray([a,.01,z],[b,.02,z+d],int(51*(b-a)*d),h*1.26,'ffda44',.029)
    spray([a,.01,z],[b,.02,z+d],int(21*(b-a)*d),h*1.18,'fff5d3',.023)
    for x in np.arange(a,b,.336):
        rock(A([x,-.018,rnd(z,z+d)]),[rnd(.041,.29),rnd(.05,.188),.149],'95816a')
def cavern(j):
    edge=5.55 if j==6 else 2.13
    floor(0,0,12.5,11,'928466')
    for s in [-1,1]:
        for x in np.arange(-7.,edge,.731):
            z=rnd(2.28,2.54)*s
            p=A([x,1.36,z])
            rock(p,(1.29,2.3,1.11),'5a544c',17)
            for y in [.05,.49,1.12,2.47]:
                rock(A([x,y,z*.72]),(.653,rnd(.211,.67),rnd(.23,.45)),'615b4e',9)
            bush(A([x,.091,z*.549]),.39,olive,111)
            for i in range(5):
                tuft(A([x+rnd(-.47,.45),.022,z*rnd(.283,.57)]),rnd(.177,.411),'769342',43)
                k=A([x,2.85,z*.45])+X*rnd(-.5,.5)
                d=k-U*rnd(.044,.91)
                cyl(k,d,.009,'51532b')
                foliage((k+d)*.5,(.078,.23,.053),'6c8b38',29,.044)
            if s==1:rock([x,4.05,0],(1.78,1.29,2.9),'47413e',16)
        for i in range(125):
            rock([rnd(-5,6),.0,rnd(.401,1.15)*s],[.075,.026,.046],'756652',6)
        peach([6.03,0,s*2.23],2.81,1.05)
        border(2.,6.1,s*1.25-.513,1.1,.32)
    border(5.56,6.17,-1.,2.,.22)
    petals([4.83,3.,0],[2.,3.,2.5],107,'ffb2ab',.046,38)
    for _ in range(189):
        oval([rnd(-4.,6.),rnd(-2.,2.4),rnd(-1.5,1.5)],[.003]*3,'efcb80',19,5)
def cliff(j):
    if j==8:
        floor(0,2.31,12.,5.17,'aa9159')
        border(-5.,5.,-.275,.419,.157)
        for s in (-1,1):
            x=s*(2.68 if s>0 else 4.39)
            peach([x,-.067,.04],3.23,1.21)
            border(x-1.56,x+1.56,.156,1.26,.358)
            bush(A([x*.72,0,.34]),.639)
        border(-4.,4.,1.47,.52,.41)
    else:
        for x in [-6.,-3.55,4.41,6.62]:
            peach([x,-1.37,-1.7],2.75,1.17)
    petals([-1.1,2.62,-.8],[7,3,3],143,'ffd0bf',.042,38)
    flock(A([-3.45,2.08,-6.71]),5,.477)
def fields(j):
    harvest=j==16
    floor(0,-.69,26,11.61,'78522d' if not harvest else 'ad7136')
    for z in np.arange(-4.96,4.91,.37):
        if abs(z)<.53 or abs(z+3.39)<.43:continue
        for x in np.arange(-9.,9.,.65):
            rock([x,-.02,z],[.443,.118,.139],'795934',8)
        p=grass(-9,9,z-.13,z+.13,.6 if harvest else .206,2514,.052,'cf902e' if harvest else '748523',20)
        if harvest:
            d=norm(M.rng.standard_normal(p.shape)*[.34,.08,.32]+U)*.083
            cards(p+d,d,norm(np.cross(d,Z))*.021,col('ffbd47')*M.rng.uniform(.69,1.34,(len(d),1)),21)
        else:corolla(p[::7],.019,41,'ffda54')
    fence(-10,10,-4.34)
    border(-10,10,-5.19,.78,.69)
    for x in [-5.,3.98,8.9]:
        peach([x,0.,-4.91],4.57,1.,pink if not harvest else ['943c0c','e57020','f9b632'])
    flock(A([-5.,2.42,-8]),4,.42)
def village():
    floor(0,0,26.,8,'bf9b6d')
    for a,b in [(-11.,-.42),(1.36,11.)]:
        fence(a,b,-1.961)
        border(a,b,-2.74,1.25,.476)
        for x in np.arange(a,b,.93):
            foliage(A([x,.21,-2.87]),(.79,.67,.711),random.choice(olive),719,.073)
    for x in [-8.8,-4.92,4.12,8.3]:
        peach([x,.0,-2.75],rnd(3.43,4.92),1.22)
    border(-11.,11.,1.87,.81,.33)
    for x in np.arange(-9.,9.,.3):
        for z in [-1.44,1.734]:tuft(A([x,0,z]),rnd(.08,.23),'8e9334',33)
    for i in range(570):
        p=A([rnd(-9.,9.),.002,rnd(-1.8,1.9)])
        oval(p,(.033,.004,.019),random.choice(pink+['816944','857348']),0,5)
    petals([-1.42,3.,0],[9,3.,2.1],194,'ffbdb0',.034,38)
def macro():
    def flower(o,n,r):
        right=norm(np.cross(n,U));up=norm(np.cross(n,right))
        oval(o,(r*.221,)*3,'e07157',0,18)
        for i in range(5):
            a=i*TAU/5+rnd(-.14,.07)
            dx=right*cos(a)+up*sin(a);dy=norm(np.cross(n,dx))
            t,v=np.meshgrid(np.linspace(.007,1.,31),np.linspace(-1,1,27))
            w=np.maximum(.001,1.-(t*2-1)**2)**.44*t**.34*.636
            d=t*(1.-.085*np.exp(-(v*6)**2)*t**6)
            h=.57*t-.29*t*t+.127*w*v*v+.017*np.sin(12*v)*t**3
            xyz=o+r*(d[...,None]*dx+(w*v)[...,None]*dy+h[...,None]*n)
            grid(xyz,'ffbfbc',44,t,v)
        for i in range(38):
            a=i*2.4;d=right*cos(a)+up*sin(a)
            end=o+r*(n*rnd(.26,.55)+d*rnd(.057,.33))
            line([o,o+n*r*.22+d*r*.053,end],.0065*r,'fff4b8',0,6)
            oval(end,(.026*r,.032*r,.022*r),'ffad24',0,9)
    for k in range(6):
        p=A([-.69,.49,.0]) if k==0 else A([rnd(-1.31,.93),rnd(-.21,1.52),rnd(-1.53,-.55)])
        path=[p]
        for i in range(8):
            q=path[-1]+A([.157,rnd(-.016,.151),rnd(-.063,.063)])
            if k==0 and i==4:q=A([.023,.785,.0])
            path.append(q)
            n=norm(Z*rnd(.41,1.1)+X*rnd(-.86,.86)+U*rnd(-.46,.57))
            cyl(q,q+n*.071,.013,"693b24",.006,9,4)
            flower(q+n*.071,n,rnd(.069,.154) if i!=4 else .219)
            for a in range(1):
                d=norm(polar(rnd(0,6.28))+U*rnd(-.44,.63))*.099
                cards(A([q+d]),A([d]),A([norm(np.cross(d,Z))*.037]),A([col(random.choice(olive))]))
        line(path,np.linspace(.021,.004,9),'503227',4,12)
    petals([-1.,2.2,-.38],[2.,2.2,1.02],222,'ffbcb5',.023,38)
if __name__=='__main__':
    for j in map(int,sys.argv[1:]):
        start(j+152)
        if j in (6,7):cavern(j)
        elif j in (8,9):cliff(j)
        elif j in (10,16):fields(j)
        elif j==11:village()
        elif j==15:macro()
        else:
            banks(j)
            if j==5:
                for s in [-1,1]:
                    for y in np.arange(.02,2.85,.277):
                        p=A([3.332+rnd(-.16,.18),y,(.83-.23*(y-1.26)**2*.35)*s])
                        rock(p,(.658,rnd(.26,.53),.278+rnd(.0,.15)),'5d5143',14)
                        foliage(p-X*.53,[.25,.18,.32],'657731',99,.057)
                for i in range(9):
                    z=rnd(-.84,.84)
                    rock([3.31,2.793,z],(.638,rnd(.214,.435),.36),'434843',11)
                for z in np.arange(-.73,.92,.18):
                    p=A([2.94,2.64,z])
                    q=p-U*rnd(.31,.762)
                    line([p,(p+q)*.5+X*.051,q],.008,'4d5932')
                    foliage((p+q)*.5,[.083,.266,.059],'8c9b37',52,.054)
                box([6.11,1.54,0],[.07,3.11,4.32],'ffe4a9',45)
                for i in range(210):
                    oval([rnd(2.05,4.12),rnd(-1.12,2.18),rnd(-.88,.94)],[.009]*3,'ffca76',19,5)
        v,i=finish()
        np.savez('mesh%d.npz'%j,v=v,i=i)
        print(j,len(v),flush=True)
