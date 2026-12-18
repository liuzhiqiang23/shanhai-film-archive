from body import *
I=np.eye(3,dtype='f')
def ry(a):
    c=cos(a);s=sin(a)
    return A([[c,0,-s],[0,1,0],[s,0,c]])
def rz(a):
    c=cos(a);s=sin(a)
    return A([[c,s,0],[-s,c,0],[0,0,1]])
def matrix(R,p,o):
    T=np.eye(4,dtype='f')
    T[:3,:3]=R;T[:3,3]=p-R@o
    return T
def axis(p,q):
    v=norm(q-p);z=norm(np.cross(v,X))
    x=norm(np.cross(-v,z))
    return A([x,-v,z]).T
def spin(p,q):
    v=norm(q-p);x=norm(np.cross(Z,v))
    return A([x,-v,np.cross(v,x)]).T
def solve(T,i,p,q,guide,R,l1,l2):
    v=norm(q-p)
    u=norm(guide-v*(v@guide))
    d=max(.01,float(np.linalg.norm(q-p)))
    a=d*.5+(l1*l1-l2*l2)/(2*d)
    e=p+v*a+u*sqrt(max(.00008,l1*l1-a*a))
    for k,(a,b,ln) in enumerate([(p,e,l1),(e,q,l2)]):
        rot=spin(a,b)
        rot[:,1]*=np.linalg.norm(a-b)/ln
        T[i+k]=matrix(rot,a,J[i+k])
    T[i+2]=matrix(R,q,J[i+2])
def easy(a,b,t):
    u=min(1.,max(0.,(t-a)/(b-a)))
    return u*u*(3.-2.*u)
def footpath(k,run):
    # World-space heel and toe pivots. Swing arc uses Hermite interpolation
    # so the velocity of the foot matches the ground at contact.
    contact=.365 if run else .56
    stride=1.744 if run else 1.054
    speed=stride
    x0=.267 if not run else .286
    if k<contact:
        x=x0-speed*k
        lift=.49*easy(contact-.152,contact,k)
        angle=lift-.157*(1.-easy(0.,.103,k))
        height=0.
    else:
        m=(k-contact)/(1.-contact)
        x=(x0-speed*contact)+stride*(m*m*(3.-2.*m)-(1.-contact)*m)
        angle=.49+.271*sin(m*pi*2.0)*(1.-m)-.647*easy(.13,.923,m)
        height=(.164 if run else .055)*sin(pi*m)**1.66*(1.+.354*cos(pi*m))
    R=rz(angle)
    pivot=A([.174 if angle>=0 else -.078,-.087,0.])
    offset=pivot-R@pivot
    return A([x,height+.089,0])+offset,R
def pose(role,action,t):
    T=np.tile(np.eye(4,dtype='f'),(17,1,1))
    walk=action in ('walk','run','carry')
    run=action=='run'
    row=action in ('row','gaze')
    farm=role=='farmer'
    ph=TAU*t/(.74 if run else 1.24)
    tilt=.042+.014*sin(2.73*t);turn=.0
    H=hip.copy()
    headYaw=.14*sin(2*t);headPitch=.044*cos(2*t)
    roll=.009*sin(t*2.3)
    breath=.5*sin(t*1.85+.67)+.28*sin(t*1.44)
    if walk:
        H-=U*((.083 if run else .039)+(.032 if run else .016)*cos(2*ph-(1.83 if run else .44)))
        H+=Z*(.022*sin(ph-.11)) + X*(.006*sin(2*ph-.59))
        roll=.024*sin(ph-.4)+.009*cos(2.61*t)
        H[1]+=.0046*sin(ph+.25)
        turn=-.116*cos(ph-.26)
        tilt=(.217 if run else .062)+.016*sin(2*ph-.79)
        headYaw=.17+.473*easy(2.28,3.58,t)-.082*sin(2.7*t) if run else .072*sin(t*1.48)+.038-.23*exp(-((t-2.17)/.65)**2)+.21*exp(-((t-4.54)/.81)**2)
        headPitch=.012+.062*sin(t*.88)+.011*cos(2*ph) if not run else -.088+.021*cos(ph*2.)
    if row:
        q=t*TAU/2.62
        pull=cos(q+.106*sin(q-.38));deep=sin(q+.106*sin(q-.38))
        intensity=1 if action=='row' else .16
        tilt=.087+.159*cos(q-.19)*intensity+.018*deep
        turn=.132+.156*cos(q+.113)*intensity
        H+=A([.047*pull*intensity,-.065-.013*intensity*pull,.032])
        headYaw=.085+.12*sin(t*1.9) if action=='row' else -.075+.696*easy(1.06,2.82,t)-.21*easy(4.04,5.6,t)
        headPitch=-.016+.074*cos(q-.46) if action=='row' else -.054+.162*exp(-((t-1.41)/.64)**2)-.071*easy(2.,3.52,t)
        top=A([.36+.163*pull*intensity,1.415-.119*deep*intensity,.033+.027*pull])
        ofs=norm(A([.314*pull*intensity-.15,-.86,.55-.231*deep*intensity]))
        R=axis(top,top+ofs)
        T[15]=matrix(R,top,J[15])
    if farm:
        q=TAU*t/2.13
        tilt=.657+.31*cos(q-.46)
        H+=A([-.086,-.101-.034*cos(q),.01])
        turn=-.18
        headPitch=.72+.18*cos(q)
        headYaw=.22*sin(q+.85)
        top=A([.437+.173*cos(q),1.08-.141*sin(q)-.073*cos(q),-.104])
        ofs=norm(A([.41+.26*cos(q),-.88,.25]))
        R=axis(top,top+ofs);T[15]=matrix(R,top,J[15])
    if action in ['greet','bow','rest']:
        headYaw=.096+.157*cos(1.51*t)
        if action=='rest':headYaw=.046+.57*sin(t*.82);headPitch=-.17-.086*cos(t*1.1)
        if action=='bow':
            tilt=.051+.382*exp(-((t-2.09)/.795)**2);headPitch=.068+.304*exp(-((t-2.07)/.714)**2)
        if action=='greet':
            headPitch=.081*sin(t*4.4)*exp(-((t-2)/1.62)**2)
            tilt=.1+.092*cos(t*2.34)
        H-=U*.023
    tilt+=.011*breath
    B=ry(turn)@rz(tilt)
    T[0]=matrix(ry(-turn*.46),H,hip)
    T[1]=matrix(B,H,hip)
    cr,sr=cos(roll),sin(roll)
    lean=A([[1,0,0],[0,cr,-sr],[0,sr,cr]])
    T[2]=matrix(ry(headYaw)@rz(headPitch+.008*breath)@lean,H+B@(neck-hip)+U*.004*breath,neck)
    for j,s in enumerate([-1,1]):
        i=3+j*6
        if walk:
            k=(ph/TAU+.5*j)%1.
            q,foot=footpath(k,run)
            q[2]=(.082 if run else .094)*s
            rot=ry(.082*s)@foot
        else:
            q=A([(-.175 if row or farm else .042)*s,.089,(.177 if row or farm else .128)*s])
            rot=ry(.136*s)
        solve(T,i,H+ry(-turn*.46)@(J[i]-hip),q,X+Z*.189*s,rot,.389,.389)
        sh=H+B@(J[i+3]-hip);Rhand=I
        if row or farm:
            w=top+ofs*(0. if j==0 else (.531 if row else .412))
            Rhand=R@ry(.63*s)
        elif action=='carry' and s==1:
            w=sh+A([.091+.088*cos(ph-.19),-.597,.138])
            T[15]=matrix(rz(-.126*cos(ph-.69)),w,J[15])
        elif run and s==1:
            w=sh+A([.528,-.104+.071*cos(ph),.055])
            Rhand=rz(-.37-.058*cos(ph));T[15]=matrix(Rhand,w,J[15])
            T[16]=matrix(Rhand@rz(t*9.6),w+Rhand@A([0,.54,.109]),J[16])
        elif action=='greet' and s==-1:
            w=A([.354,.934,-.208]);T[15]=matrix(I,w,J[15])
        elif action=='greet':
            a=.5-.5*cos(pi*min(1,max(0,(t-.42)/1.04)))-.5+.5*cos(pi*min(1,max(0,(t-3.31)/1.27)))
            w=sh+A([.149+.281*a,-.526+.649*a+.034*a*sin(4.6*t),.078+.137*a+.055*a*sin(4.38*t)])
            Rhand=ry(-.78*a)@rz(-a*(2.61+.16*sin(4.43*t)))
        elif action=='bow':
            w=sh+B@A([.35,-.245,.018*s])+Z*(-.152*s)
            Rhand=rz(-1.27)
        else:
            h=(.448 if run else .303)*s*cos(ph-.245)+.024*sin(2*ph+.31) if walk else .073*sin(2*t+s)
            w=sh+A([(.206 if run else .04)+.579*sin(h),(-.433 if run else -.617)*cos(h),(.057+.014*sin(ph+.35))*s])
            Rhand=rz(-.85*h-(1.3 if run else .129)-.041*sin(ph-.91))@ry(-.155*s)
        solve(T,i+3,sh,w,A([-.6,-.79,s*.57]),Rhand,.318,.328)
    if role=='hero' and not row:T[15]=matrix(I*.0001,hip,J[15])
    return T

