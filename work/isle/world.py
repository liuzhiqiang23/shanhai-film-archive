from harvest import *
MOSS=['587633','405829','627b2c','9baf48','667637']
PINK=['ffb4b7','ffdae0','ff8698','ee8495','ed647f']
def isle():
    start(7594)
    n=126
    a,b=np.meshgrid(np.linspace(0,TAU,n),np.linspace(0,1,33))
    rr=b*(1+.053*np.cos(a*7)+.055*np.cos(a*11+1))
    x=rr*7.58*np.cos(a);z=rr*5.6*np.sin(a)
    y=2.12-.36*b-1.89*b**2.73+.34*b*np.cos(5*a)-.47*b*np.cos(2*a)+b*.114*np.sin(x*5.81+z*4.61)
    y=np.where((z>.96)&(np.abs(x-1.068)<1.32),np.minimum(y,2.106-(z-1.1)*.514-.28),y)
    grid(A(np.stack([x,y,z],-1)),'617333',1,up=True)
    for i in range(170):
        a=rnd(0,TAU);w=rnd(.74,1.05)
        x=cos(a)*w*7.14;z=sin(a)*w*5.4
        r=rnd(.24,1.11)
        h=max(.01,2.2-w**3*2.28)
        if z>1.22 and abs(x-z*.073-.9)<1.66:continue
        s=1.+max(0.,-x/6.7)*.44
        rock((x,h-.29,z),(r*s,r*rnd(.53,1.27)*s,r),random.choice(['a29688','839088','657172','9a9185','626e64']),8)
        if rnd()<.53:bush(A([x,h+r*.76,z]),r*rnd(.59,.99),MOSS,101)
    for i in range(35):
        a=rnd(.19,2.83);d=rnd(7.2,9.1);r=rnd(.093,.62)
        rock((d*cos(a),-.088,d*sin(a)*.766),(r,r*.55,r*1.1),'838779',7)
    for j in range(15):
        p=A([1.17-.0141*j,2.32-.158*j,1.44+.291*j])
        box(p,(1.61,.236,.436),random.choice(['a5907b','cfbc94','e1cda6','bea888']),1,rnd(-.02,.03))
        for sign in (-1,1):
            if j%3==0:
                rock(p+X*sign*.89,(.21,.21,.27),'857a6e')
    for a in [-1.,1.]:
        for k in range(10):
            p=A([1.16+a*1.36,1.84-.158*k,1.93+.29*k])
            rock(p,(.72,.37,.514))
            bush(p+U*.166,.414,MOSS,75)
            tuft(p+U*.27,.54,'a7be48')
    rock((-.42,1.21,-1.3),(3.67,1.01,2.64),'807872')
    for j in range(12):
        a=TAU*j/12
        p=A([-.47,1.63,-.75])+polar(a)*2.77
        if j in [1,2,3]:continue
        rock(p,(1.19,.69,.91))
        bush(p+U*.427,rnd(.5,.96),MOSS,121)
    pavilion(A([.53,2.09,-.48]),3.03)
    tree(A([-3.11,2.02,-1.18]),6.02,('358143','68a03d','759e39','245c35','619331'),1.18,-.92)
    tree(A([3.76,1.39,-1.67]),3.11,PINK,.54,.57)
    tree(A([-4.76,.83,1.35]),1.94,PINK,.6,-1.2)
    for j in range(125):
        x=rnd(-6.5,6.5);z=rnd(-4.52,4.4)
        b=((x/7.58)**2+(z/5.6)**2)**.5
        if b>1.02 or b<.51 or (abs(x-1.1)<1.13 and z>0):continue
        a=math.atan2(z/5.6,x/7.58)
        h=2.12-.36*b-1.89*b**2.73+.34*b*np.cos(5*a)-.47*b*np.cos(2*a)
        p=A([x,h,z])
        tuft(p,rnd(.27,.87),random.choice(MOSS),39)
        if j%4==0:foliage(p+.392*U,(.36,.11,.36),random.choice(PINK),27,.046)
    for i in range(128):
        a=rnd(-.57,3.96);r=rnd(1.,1.354)
        pt=A([cos(a)*r*7.75,0,sin(a)*r*5.81])
        if abs(pt[0]-1)<1.:continue
        lotus(pt,rnd(.41,1.19),i%4==0)
    for i in range(27):
        lotus(A([rnd(-6.,5.),0,rnd(9.,11.7)]),rnd(.74,1.5),i%3==0)
    flock(A([-8.,5.17,5.4]),7,.642,True)
    petals(A([-4.,5.,4.]),A([11,4.9,7.21]),213,'ff96a3',.058)
    return finish()
def make(k):
    if k==0:return isle()
    if k==1:return ritual()
    if k==2:return citadel()
    if k==4:return citadel(True)
    if k==5:return archive()
    if k==6:return grave()
    if k==7:return harvest()
    if k==8:return port()
if __name__=='__main__':
    for tag in sys.argv[1:]:
        v,i=make(int(tag))
        print(tag,v.shape,i.shape,i.max(),np.isfinite(v).all(),flush=True)
        np.savez('mesh'+tag+'.npz',v=v,i=i)
        del v,i

