from motion import *
times=[0.,6.9,12.6,17.85,23.84,29.98,35.58,40.43,44.35,48.,53.55,57.33,65.633333333,70.69,75.71,81.31,85.97,91.84,96.,100.06,105.89,111.63,120.]
diss=[0,.51,.05,.58,.15,.46,.37,.15,.94,.13,.63,.17,.002,.14,.035,.54,1.34,.87,.92,.93,.94,1.07]
def setup(t,j):
    h=t-times[j];u=h/(times[j+1]-times[j]);u=.75*u+.25*u*u*(3.-2.*u)
    b=sin(pi*u);v=u-.5;clock=h+.57
    night=j>=19
    autumn=j==16
    snow=j in (17,18)
    tag=j
    dt=.00041
    cast=[];sz=5
    def actor(name,x,y,z,s,rot,act,f=clock):
        cast.append((name,matrix(ry(rot)*s,A([x,y,z]),A([0.,0.,0.])),act,f))
    def addboat(pos,ang,act='row',f=clock):
        nonlocal boat
        boat=A(pos)+U*(.023*sin(t*2.22))
        r=ry(ang)@rz(.009*cos(t*2.11)+.007*sin(t*3.097))
        ct=matrix(r,boat,A([0.,0.,0.]))
        cast.append(('skiff',ct,None,0))
        cast.append(('hero',ct@matrix(I,A([.884,.246,0]),A([0.,0.,0.])),act,f))
    boat=A([-200.,0.,0.])
    ap=1.25;focus=None;wind=.55;season=0.
    pan=[.54,.835,.817,1.224];bg=0
    river=j in (0,1,2,3,4,5,17,18,19,20,21)
    if j==10:
        u=h/6.37;u=.75*u+.25*u*u*(3.-2.*u)
    if j==11:
        start=1804/30
        if t>=start:
            h=.27+(t-start)*5.24/5.5
        else:h=2.38+t-times[11]
        u=h/5.99;u=.75*u+.25*u*u*(3.-2.*u)
        clock=h+.57;b=sin(pi*u)
    if j==0:
        x=-3.35+6.7*u
        addboat([x,0,0],-.11)
        cam=[-4.9+4.62*u,2.15-.71*u,20.-5.23*u];aim=[-2.66+3.21*u,2.54-.7*u,0]
        fov=31.;pan=[.478+.121*u,.838,.82-u*.033,1.42]
        sz=17;dt=.000127
    if j==1:
        x=4.94*v;addboat([x,0.,0.],0)
        cam=[x-2.28+4.45*u,1.02+.52*u+.13*b,6.24-.86*u];aim=[x+.32+.39*u,.986+.027*b,.24]
        fov=26.87;ap=3.2;pan=[.37+.295*u,.83,.623,1.12]
    if j==2:
        x=3.32*v;addboat([x,0,0],0,'gaze')
        cam=[x+2.79-.372*u,1.783+.166*u,1.02+.25*u];aim=[x+1.09,1.741+.017*u,.077];fov=18.2
        ap=14;focus=np.linalg.norm(A(cam)-[x+1.036,1.81,.037])
        pan=[.705-.146*u,.824,.37,.94];sz=1.92
    if j in (3,17):
        bg=4 if snow else 1
        z=22.-37.*u
        x=3.96*sin(z*.105)
        y=23.-14.8*u if not snow else 15.+4*u
        cam=[x-2.32*b,y,z];aim=[4.3*sin((z-12)*.105)+1.82*b,0.,z-10.-2.61*u]
        fov=46.;pan=[.49,.85,.89,1.32];wind=.72;sz=42;dt=.000034
    if j==4:
        bg=1
        x=v*5.51;addboat([x,0,0],-.14,'row')
        cam=[x-4.9+3.24*u,2.541-1.63*u,7.24-1.32*u];aim=[x+.29,1.055+.11*u,.0];fov=27.2
        pan=[.358+.241*u,.844,.681,1.03];sz=12.;ap=3.32
    if j==5:
        bg=1
        x=-1.74+2.06*u;addboat([x,.0,.02],-.07,'gaze')
        cam=[x-6.43,2.11+.869*u,4.32-1.32*u];aim=[x+1.73,1.56,.034]
        fov=32;pan=[.52+.23*u,.836,.51,.731];sz=12.;ap=1.85
    if j==6:
        x=-1.93+.85*h
        actor('hero',x,0.,0,1,0.,'walk')
        cam=[x-3.11-.37*u,1.01+.17*u,.594+.199*b];aim=[x+.345,1.019,0.]
        bg=2;fov=41.;pan=[.47+.08*u,.474,.633,.857];sz=5;ap=3.62
    if j==7:
        x=.942+.85*h
        actor('hero',x,0.,0,1,0.,'walk',clock-.11)
        cam=[x-2.89,.829+.634*u,-.36+.69*u];aim=[x+1.131,1.052+.31*u,.0]
        bg=2;fov=41.;pan=[.512,.482,.665,.857];sz=5.4;ap=4.62
    if j==8:
        actor('hero',.0,0.,.42,1,-1.4,'rest')
        cam=[-.91-2.56*u,1.38+.69*u,3.26+.411*u];aim=[.606+.39*u,1.17-.111*u,-.13]
        bg=2;pan=[.494+.053*u,.482,.677+.029*u,.942];ap=1.136;sz=7;fov=33.
    if j==9:
        cam=[-4.6+9.41*u,2.39+2.34*u,5.6-4.73*u];aim=[-1.+2.35*u,1.83,-6.19]
        bg=2;pan=[.451+.106*u,.522-.021*u,.68,.958];fov=36.;ap=.29;sz=15
    if j in (10,16):
        bg=2;tag=10 if j==10 else 16
        season=1. if autumn else .0
        actor('farmer',-.43,0.,0.,1.,.29,'tend')
        actor('woman',-.83+.782*h,0.,-3.39,.92,0.,'carry')
        actor('farmer',3.7,.0,-2.91,.89,2.33,'tend',.89+h)
        if j==10:
            cam=[1.55-2.287*u,1.29-.69*u,3.72-.79*u];aim=[.091,.938-.04*u,0.];fov=31.7;ap=5.8
            pan=[.548-.11*u,.49,.459,.648]
        else:
            cam=[-4.988+3.628*u,.673+1.54*u,5.236+2.38*u];aim=[.51,1.09,-.38];fov=26;ap=3.1
            pan=[.542+.091*u,.49,.541,.69]
            wind=.857
    if j in (11,12,13,14):
        bg=3;tag=11
        if j==11:
            x=-2.41+.7956*h
            actor('woman',x,0.,0.,.936,0.,'carry')
            cam=[x+2.2-.95*u,1.27+.245*b,3.77-.694*u];aim=[x+.29,1.04+.103*u,0.];fov=25.8;ap=5.1
            pan=[.568+.204*u,.52,.405,.559]
            if t>=start:
                w=(t-start)/5.5
                x=.85*(t-start-2.75)
                cast[-1]=('hero',matrix(I,X*x,X*0),'walk',t-start+.266667)
                focus=np.linalg.norm(A([x+1.66-2.07*w,1.016+.17*sin(w*3.14),4.56-.116*w])-A([x+.27,.899,.0]))
                centerOld=aim
                cam=[x+1.66-2.07*w,1.016+.17*sin(w*3.14),4.56-.116*w]
                aim=[x+.27,.899,.0];fov=26.97;ap=4.2
        if j==12:
            actor('woman',1.8+.799*h,.0,-.983,.94,.0,'carry')
            actor('elder',-.98,.0,-.2,.991,.471,'greet')
            actor('child',-4.12+1.45176*h,0.,1.01,.616,0.,'run')
            cam=[-3.6+3.12*u,1.4+.61*b,6.24+.6*u];aim=[-.94+1.29*u,.916,.0];fov=30;ap=1.7
            pan=[.386+.166*u,.493,.683,.953];sz=9
        if j==13:
            x=-3.85+1.54135*h
            actor('child',x,0.,.446,.654,0.,'run')
            cam=[x+.53+1.16*u,.941-.354*u,.446+2.699+.21*u];aim=[x+.226,.784,.512];fov=25;ap=8.69
            pan=[.319+.372*u,.548,.375,.53]
            if t>73.13:
                v=(t-73.13)/2.09
                cam=[x+.984-.226*v,1.064+.097*v,2.112+.02*v]
                # Dampen vertical camera bob while holding the child's eyeline.
                lift=-.021*cos(2*TAU*clock/.74-1.83)
                aim=[x+.313,.964+.64*lift,.477]
                fov=17.35;ap=10.4
                pan=[.488+.164*v,.538,.257,.379]
            if t>=75.233:
                return setup(t,14)
        if j==14:
            actor('elder',-.865,0.,.0,.957,.66,'greet')
            actor('hero',.908,0.,.365,.997,2.919,'bow')
            cam=[-.393-1.53*u,1.34+.184*u,5.33-.267*b];aim=[-.058,.975+.252*u,.116];fov=26.13;ap=6.01
            pan=[.536-.136*u,.54,.437,.621]
            if t<75.71:
                clock=t-75.14
                cast[0]=(*cast[0][:3],clock)
                cast[1]=(*cast[1][:3],clock)
            if t>=75.90:
                m=(t-75.9)/2.11
                nod=exp(-((clock-2.18)/.86)**2)
                cam=[-.94+.22*m,1.552-.08*m,1.312+.099*m]
                aim=[.825-.288*nod,1.514-.094*nod,.377];fov=18.23;ap=13.6
                pan=[.601-.067*m,.52,.27,.38]
            if t>=78.067:
                m=(t-78.067)/3.24
                cam=[1.47-.236*m,1.542-.067*m,1.423+.22*m];aim=[-.633,1.457,.132];fov=16.4;ap=13.1
                pan=[.38+.057*m,.535,.31,.441]
    if j==15:
        bg=2
        cam=[-1.04+1.96*u,.474+.573*u,1.726-.407*u];aim=[.074,.784+.097*u,0.]
        pan=[.5+.168*u,.568,.47,.646];fov=24;ap=15;sz=2.4
    if j==18:
        bg=4;cam=[-3.24+5.29*u,1.6-.963*u,9.35-2.61*u];aim=[.5,1.51,-4.6]
        fov=32;pan=[.494+.128*u,.797,.801,1.36];ap=1.07;wind=.45;sz=14.
    if j==19:
        x=-2.16+.708*h
        bg=5;cam=[x-4.52+2.681*u,2.76-.916*u,6.14-.68*u];aim=[x+.559,1.386,.0]
        addboat([x,.0,0],.0,'row')
        fov=29;pan=[.41+.167*u,.787,.571,1.02];ap=2.7;sz=8.
    if j==20:
        x=3.38*v;bg=5;addboat([x,.0,0],0,'gaze')
        cam=[x+3.592,1.464+.491*u,1.735-.651*u];aim=[x+.999,1.65,.0];fov=20.6
        ap=11.6;pan=[.564-.187*u,.787,.428,.997];sz=2.71
    if j==21:
        x=-3.83+6.65*u
        bg=5;addboat([x,.0,0],.0,'row',h*.87+.31)
        cam=[-4.65+.84*u,1.367+2.95*u,10.78+15.4*u];aim=[x+.11-3.13*u,2.32+3.61*u,.0]
        fov=32;pan=[.583-.069*u,.787,.744+.119*u,1.394];ap=.81;sz=17.;dt=.000088
    cast.insert(0,('mesh%d'%tag,np.eye(4,dtype='f'),None,0))
    sun=norm(A([.69,.732,-.86]));dlight=A([2.54,1.914,1.29]);alight=A([.512,.649,.743])
    if j in (6,7):
        sun=norm(A([1.08,.33,.17]));dlight=A([3.94,3.35,2.4]);alight=A([.147,.241,.27])
    if j in (1,2,4,11,13,14):sun=norm(A([1.,.54,-.354]))
    if j==14:
        sun=norm(A([.68,.65,-.68] if t>=78.067 else [.52,.38,-.67]))
        alight=A([.65,.714,.756]);dlight=A([2.17,1.65,1.055])
    if j==13:sun=norm(A([.68,.84,-.75]))
    if autumn:alight=A([.67,.525,.37]);dlight=A([3.1,1.59,.675]);sun=norm(A([1.,.36,-.68]))
    if night:alight=A([.069,.139,.243]);dlight=A([.417,.57,.838]);sun=norm(A([.48,.984,-.72]))
    if snow:alight=A([.525,.537,.7]);dlight=A([1.31,1.,1.01])
    aim=A(aim);cam=A(cam)
    kw=dict(shot=j,time=clock,sun=sun,alight=alight,dlight=dlight,boat=boat,wind=wind,weather=float(not river),skyB=A([.083,.129,.214] if night else [.743,.821,.824]),distFog=dt,haze=.107,heat=season*.68,night=float(night),orb=norm(A([.293,.221,-1.])),pan=tuple(pan),season=season)
    return tag,cam,aim,fov,float(np.linalg.norm(cam-aim) if focus is None else focus),ap,sz,A(centerOld) if j==11 and t>=start else aim,kw,cast,bg

