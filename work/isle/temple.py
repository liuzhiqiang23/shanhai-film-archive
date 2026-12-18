from model import *
import model as M
wood='983824';dark='4b241e';wood2='632520';gold='e2a551';tile='354454';metal='92b0ae';stone='c2b69a';brass='ad763d'
def frame(p,w,h,d,c,k=0):box(p,(w,h,d),c,k)
def lamp(p,s=.28,k=7):
    oval(p,(s,.133*s*10,s),'ff7b2d',k,12)
    for i in [-1,1]:
        cyl(p+i*U*s*1.14,p+i*U*s*1.41,.59*s,'46241b',m=9)
        cyl(p+i*U*s*1.18,p+i*U*s*1.26,.64*s,gold,m=10)
    cyl(p-U*s*1.3,p-U*s*2.34,.057*s,'e92d1a',.156*s,6)
def rail(p,q,h,n,r,full=True):
    c=wood
    for t in ([.17,.54,.9] if full else [.23,.91]):
        cyl(p+U*h*t,q+U*h*t,r*.74,c,m=6)
    for i in range(n+1):
        a=p+(q-p)*(i/n)
        cyl(a,a+U*h,r,c,m=7)
        if i%3==0 and full:oval(a+U*h,(1.47*r,1.78*r,1.47*r),gold,m=6)
def roof(p,r,h,elong=0,detail=1,c=tile,n=4,pinnacle=True):
    p=A(p)
    for j in range(n):
        a=polar(TAU*j/n+pi/2)
        d=polar(TAU*j/n)
        span=elong if j%2==0 else 0
        back=elong if j%2==1 else 0
        count=23 if detail>.5 else 9
        N=13 if detail>.5 else 6
        def pt(t,z):
            return p+a*((r*t+back)*cos(pi/4) if n==4 else r*t*cos(pi/n))+d*(r*t*sin(pi/n)+span*cos(pi/4))*z+U*h*((1-t)**2.28+.036*t+(.334 if n==6 else .272)*t**2.9*abs(z)**3.42)
        def array(t,z):
            return p+a*((r*t+back)*cos(pi/4) if n==4 else r*t*cos(pi/n))+d*(r*t*sin(pi/n)+span*cos(pi/4))*z+U*h*((1-t)**2.28+.036*t+(.334 if n==6 else .272)*t**2.9*abs(z)**3.42)
        z,t=np.meshgrid(np.linspace(-1.,1.,count,dtype='f'),np.linspace(.002,1.,N,dtype='f'))
        v=array(t[:,:,None],z[:,:,None])
        grid(v,c,5,z*(r+span)*5.5,t*max(12,int(h*6.4)),up=True)
        line=v[-1]
        if detail>.4:
            rim=(v[-1]-h*U*.076)
            grid(np.array([line,rim]),dark,4)
            grid(np.array([rim,line-U*h*.09]),gold,8)
            grid(v-.092*h*U,wood2,4)
            for u in np.linspace(-.962,.962,13 if detail>.9 else 8):
                path=array(np.linspace(.037,1.,7)[:,None],u)
                poles(path,r*.0055,fade(metal,.69),m=4)
            for u in np.linspace(-1.,1.,9):
                cyl(pt(.58,u)-U*h*.196,pt(.986,u)-U*h*.085,r*.014,wood,m=5)
        else:
            grid(np.array([line,line-U*h*.076]),wood2,4)
        if n==4:
            for e in [1,-1] if j%2==0 else []:
                path=array(np.linspace(.005,1.,N)[:,None],e)+.019*r*U
                poles(path,.018*r,fade(metal,.78),m=6)
                b=path[-1];a0=norm(b-path[-2])
                cyl(b-a0*.04*r,b+a0*.079*r+U*h*.117,.032*r,metal,.005*r,6)
                if detail>.45:
                    poles(path+U*.049*h,.005*r,gold,8,m=4)
                    for q in [.79,.872,.958]:
                        b=pt(q,e)+U*h*.041
                        cyl(b,b+U*.071*h,.013*r,brass,.008*r,6)
        else:
            e=1 if abs(d[2]+a[0])<.05 else -1
            path=array(np.linspace(.006,1.,N)[:,None],e)+.019*r*U
            poles(path,.022*r,metal,m=7)
            b=path[-1];a0=norm(b-path[-2])
            cyl(b-a0*.04*r,b+a0*.104*r+U*h*.129,.035*r,metal,.003*r,7)
            poles(path+U*.057*h,.006*r,gold,8,m=5)
            for q in [.79,.878,.948]:
                b=pt(q,e)+U*h*.041
                cyl(b,b+U*.086*h,.014*r,brass,.006*r,6)
    if elong>0:
        x=elong*cos(pi/4)*X
        for j in (-1,1):
            a=p+U*h+j*x
            cyl(a,a+j*X*r*.083+U*h*.156,.049*r,metal,.012*r)
        cyl(p+U*h-x,p+U*h+x,.047*r,metal,m=7)
        cyl(p+U*h*1.057-x,p+U*h*1.057+x,.009*r,gold,m=6,k=8)
    elif pinnacle:
        top=p+U*h
        cyl(top,top+U*h*.409,.048*r,metal,.004*r,8)
        for f,sz in [(0,.084),(.09,.041),(.149,.039),(.27,.025)]:
            oval(top+U*h*f,A([sz,sz,sz])*r,brass if f==0 else gold,8,10)
def pavilion(p,r=3.2):
    p=A(p)
    for H,R,colour in [(.17,.72,'75695b'),(.29,.68,'a59476'),(.41,.716,'cabb98'),(.49,.69,'ad9f86')]:
        poly=[p+U*H+polar(i*pi/3)*R*r for i in range(6)]
        for i in range(6):plane(poly[i]-U*.162,poly[i-1]-U*.162,poly[i-1],poly[i],colour,1)
        for i in range(6):put((poly[i],poly[i-1],p+U*H),U,colour,1)
    ps=[p+U*.49+polar(i*pi/3)*r*.642 for i in range(6)]
    h=.776*r
    for i,b in enumerate(ps):
        prev=ps[i-1]
        cyl(b,b+U*h,r*.035,wood,r*.031,m=14,k=4)
        for t,l,sz,c in [(0,.06,.046,'706a62'),(.055,.028,.041,brass),(.78,.022,.036,gold),(.814,.051,.042,wood2),(.943,.09,.052,wood2)]:
            cyl(b+U*h*t,b+U*h*(t+l),r*sz,c,m=12)
        if i not in [2,5]:rail(prev,b,r*.234,7,r*.013)
        top=b+U*h; old=prev+U*h
        for f,cr,rr in [(0.,wood2,.041),(-.138,wood,.022),(-.108,gold,.007)]:
            cyl(old+U*h*f,top+U*h*f,r*rr,cr,m=8)
        for j in range(1,11):
            b0=old+(top-old)*j/11.
            cyl(b0-U*h*.13,b0,r*.0086,wood,m=5)
        for q in [.15,.85]:
            s=old+(top-old)*q
            e=old if q<.5 else top
            cyl(s-U*h*.132,e-U*h*.27,r*.021,wood,m=6)
        for size,y,c in [(.121,.018,wood),(.082,.056,gold),(.163,.093,wood2)]:
            box(top+U*h*y,(r*size,r*.032,r*size),c,4,i*pi/3)
        b0=top+polar(i*pi/3)*r*.215
        cyl(top-U*.091,b0+U*.27,r*.033,wood,m=7)
        cyl(b0+U*h*.11,b0-U*h*.154,.017,wood2)
        lamp(b0-U*h*.196,r*.052)
    roof(p+U*(h+.49),r*1.14,r*.681,n=6)
    lamp(p+U*(h+.05),.28)
def hall(p,r,el=1.,detail=.2,pal=False,lit=True):
    x,z=r*(.553+el*.69),r*.535
    a=.285*r if pal else .065*r
    for j in range(2 if pal else 1):
        frame(p+U*(.5*a+j*.061*r),2.52*x-j*.27*r,a,2.52*z-j*.28*r,('a29681' if pal else '675750'),1)
    floor=p+U*a
    h=r*(.586 if pal else .645)
    frame(floor+U*h*.494,x*1.85,h,z*1.84,wood2 if pal else 'd6c8ad',4)
    for dr in [1,-1]:
        for v in [-1,1] if detail>.55 else [1]:
            frame(floor+X*x*dr+U*h*.5+Z*z*v,r*.05,h,r*.05,wood,4)
        if lit:frame(floor+X*(x*.93)*dr+U*h*.541,r*.012,h*.46,z*1.61,'ffd284',10)
    for dr in [1,-1] if detail>.55 else [1]:
        start=floor+Z*z*dr
        if lit:frame(start+U*h*.537-Z*z*.07*dr,x*1.79,h*.51,r*.017,'ffc778',10)
        for i in range(7 if detail>.4 else 3):
            u=(i/3-1) if detail>.4 else (i-1)
            cyl(start+X*x*u,start+X*x*u+U*h,.032*r,wood if pal else dark,m=7)
        for t,c in [(.05,wood2),(.823,wood),(.93,brass)]:
            frame(start+U*h*t,2.1*x,r*.059,r*.08,c,4)
        if detail>.4:
            for k in (-1,1):
                lamp(start+X*x*k*.86+Z*dr*.157*r+U*h*.709,r*.067)
    roof(floor+U*h,r,.52*r,el*r,detail,c='544637' if pal else '39454a')
def pagoda(p,r,num=5,detail=.1):
    for i in range(num):
        h=r*(.926 if i==0 else .585)
        frame(p+U*h*.5,r*1.09,h,r*1.09,'8e3424',4)
        for j in range(4):
            a=polar(pi*.5*j);d=np.cross(a,U)
            base=p+r*.551*a
            box(base+U*h*.57,(r*.02,h*.456,r*.948),'ffac57',10,j*pi*.5)
            for n in [-1,0,1]:cyl(base+d*r*.49*n,base+d*r*.49*n+U*h,r*.028,dark,m=6)
            cyl(base+U*h-d*r*.579,base+U*h+d*r*.579,r*.042,wood,m=5)
            if detail>.49:rail(base+U*h*.096-d*r*.62,base+U*h*.096+d*r*.62,.178*r,6,r*.013,False)
        roof(p+U*h,r*1.216,r*(.48 if i!=num-1 else .884),detail=detail,pinnacle=i==num-1)
        p=p+U*h;r*=.885

