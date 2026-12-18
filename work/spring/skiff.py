from body import *
def boat():
    start(452)
    oak='59362a'
    for s in [-1,1]:
        h=np.linspace(-1,1,67)
        for k in range(9):
            m=k/8.
            x=h*(2.51+.36*m)
            p=A(np.stack([x,-.176+.549*m+.34*h**4,s*(.346+.287*m)*(1.-.817*h**4)],-1))
            if k:grid(np.stack([q,p]),random.choice(['71452b','734532','643723','835131']),4)
            if k in (5,8,3):line(p,.023 if k==8 else .011,'b5804b' if k==8 else '43291e',4,7)
            q=p
        for i in range(-6,7):
            h=.373*i
            z=s*(.522-.226*(h/2.3)**4)
            end=A([h,.383+.168*(h/2.34)**4,z])
            cyl([h,.054,z*.73],end,.026,oak,m=7,k=4)
            oval(end,[.025,.018,.025],'b3874d',4,9)
        for i in range(8):
            b=i/8.;X0=s*(2.57+b*.294)
            box([X0,.469+b*.227,0],[.065,.06,.166+.013*i],'775033',4)
        for i in range(13):
            v=-1.713+.148*i;z=s*.537
            cyl([v,.247,z],[v,.706,z],.035,'492c23',m=8,k=4)
        line([[x,.605,z] for x in [-1.78,-1.,.183]],.043,'6e4327',4)
    for x in np.arange(-2.58,2.64,.146):
        box([x,.215+.31*(x/2.79)**6,0],[.142,.051,1.03-.78*(x/2.73)**4],fade('99623d',rnd(.74,1.11)),4)
    for x in [-2.33,.38,1.61]:box([x,.278,0],[.14,.067,1.02-.57*(x/2.69)**4],oak,4)
    def p(x,a):return A([x,.588+.929*cos(a),.584*sin(a)])
    for h in range(61):
        a=-1.71+3.42*h/61
        lo=p(-1.81,a);hi=p(.19,a)
        plane(lo,hi,p(.19,a+.057),p(-1.81,a+.057),fade('795737',rnd(.73,1.05)),34)
        line([lo,hi],.006,fade('bc915a',rnd(.52,1.09)),4,4)
    for x in [-1.825,-1.783,-1.33,-.8,-.21,.164,.211]:
        line([p(x,a) for a in np.linspace(-1.73,1.73,38)],.032,oak,4,9)
        line([p(x,a)+A([.0,.022*cos(a),.024*sin(a)]) for a in np.linspace(-1.75,1.75,32)],.009,'c2904d',4)
    for j in range(23):
        a=j*.128-.623
        cyl([-1.77,.35,a*.277],[-1.77,1.44-.09*a,a*.277],.013,'774c31',m=6,k=4)
    for x,z in [(2.023,-.152),(-2.1,.156)]:
        o=A([x,.31,z])
        for t in np.linspace(0,.261,15):hoop(o+U*t,.165+.037*sin(t*15),.011,'b28348',4,33)
        for t in np.linspace(0,TAU,18):
            line([o+U*h+polar(t)*(.161+.037*sin(h*15)) for h in [0,.07,.14,.22,.26]],.012,'855628',4,5)
        oval(o+U*.224,(.15,.01,.15),'362323',4,16)
    for i in range(6):
        hoop(A([1.978,.35+i*.017,.231]),.149+.009*sin(i*3.),.011,'a07950',4,41)
    p=A([.229,1.065,.412])
    cyl(p+U*.24,p+U*.318,.022,oak,m=8,k=4)
    oval(p,[.112,.176,.112],'f98539',7,32)
    for s in [-1,1]:
        cyl(p+U*s*.141,p+U*s*.174,.086,oak,m=18,k=4)
    for y in np.linspace(-.129,.129,11):hoop(p+U*y,.113*sqrt(1.-(y/.177)**2),.003,'c55120',4,25)
    cyl(p-U*.165,p-U*.304,.015,'be381c',m=8)
    return finish()
