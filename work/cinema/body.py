from model import *
import model as M
eye=A([.0,1.64,0])
hip=A([0,.867,0])
neck=A([.0,1.508,0])
bone=['Hips','Spine','Head']
J=[hip,hip,neck]
for side,l in [(-1,'.L'),(1,'.R')]:
    for name,y,z in [('Leg',.867,.108),('Knee',.478,.108),('Foot',.089,.108),('Arm',1.400,.203),('Elbow',1.082,.203),('Palm',.754,.203)]:
        bone.append(name+l);J.append(A([0,y,z*side]))
bone+=['Tool','Wheel']
J+=[A([0,0,0])]*2
def follow(i,j=None,a=0,b=1):
    global prev,groups
    lo=sum(map(len,M.polys[prev:]))
    if lo==0:return
    f=np.empty((lo,3),'f');f[:,0]=i;f[:,1]=i if j is None else j
    if j is not None:
        pts=np.concatenate(M.polys[prev:])[:,:3]
        f[:,2]=np.clip(((pts[:,1]-a)/(b-a) if not callable(a) else a(pts)),0.,1.)
    else:f[:,2]=0.
    groups.append(f)
    prev=len(M.polys)
def rings(rows,c,k=32,s=0,m=33,p=0.,fold=0.,at=None):
    # Horizontal circular cross sections; sleeves, trouser legs and wrapped garments
    y,r,w,dx=map(lambda x:x[:,None],A(rows).T)
    if fold>.01 and len(rows)>3:
        # More rings at the waist, bent elbows and knee.
        my=np.linspace(0,len(rows)-1,4*len(rows)-3)
        y,r,w,dx=[np.interp(my,np.arange(len(rows)),k[:,0])[:,None] for k in (y,r,w,dx)]
        m=max(m,83)
    ang,q=np.meshgrid(np.linspace(0,TAU,m),(y[:,0]-y.min())/max(.0001,y.max()-y.min()))
    f=1+fold*(.47*np.sin(11*ang+q*3)+.31*np.sin(6*ang-4*q+q*q)+.24*np.sin(17*ang+q*6.2)+.37*np.sin(ang*3+q*22))
    if fold>.01:
        waves=7*ang+1.71*np.sin(ang*2+q*8)+q*5
        tension=ang*3+q*39+.69*np.cos(ang*5+q*8)
        f+=fold*(.38*np.sin(waves)-.22*np.exp(-6*(1-np.cos(waves)))+.244*np.sin(tension)*np.exp(-((q-.36)/.29)**2))
    a=np.stack([p+dx+np.cos(ang)*r*f,y+0*q,s+np.sin(ang)*w*f],-1)
    if at is not None:a=at(a,ang,q)
    grid(a,c,k,ang/TAU,q)
    return a
def line(points,r,c,k=4,m=6,closed=False):
    p=A(points)
    t=norm(np.gradient(p,axis=0))
    n=norm(np.cross(t,X if abs(t[0,0])<.69 else U))
    v=norm(np.cross(t,n))
    co,si,_=cir(m)
    rr=np.full((len(p),1,1),r) if np.isscalar(r) else A(r)[:,None,None]
    q=p[:,None,:]+(n[:,None,:]*co[None,:,:]+v[:,None,:]*si[None,:,:])*rr
    grid(q,c,k)
def hoop(p,r,rw,c,k=4,m=56,ax=U):
    h=Z if abs(ax[2])<.9 else X
    d=norm(np.cross(h,ax));b=np.cross(ax,d)
    co,si,_=cir(m)
    line(p+(d*co+b*si)*r,rw,c,k,6)
def arc(points,r,c,k=32,count=18):
    t=np.linspace(0.,1.,count)[:,None];s=1-t
    p=A(points)
    q=s**3*p[0]+3*s*s*t*p[1]+3*t*t*s*p[2]+t**3*p[3]
    line(q,np.linspace(r[0],r[-1],count),c,k,5)
def hat():
    oak='885228'
    edge='dbad61'
    y=1.704
    # Woven double-layered straw hat
    f=lambda r:y+.142-.51*r+.54*r*r-.013*sin(10*r)
    radius=np.linspace(.015,.349,23)
    rings([(f(r),r,r,0) for r in radius],'d6a45c',34,m=113)
    for j in range(33):
        r=.054+j*.00875
        a=np.linspace(0,TAU,265)
        p=np.stack([r*np.cos(a),f(r)+.0012+.00165*np.sin(44*a+j*pi),r*np.sin(a)],axis=-1)
        line(p,.00115,fade('a26e38',rnd(.68,1.23)),4,5)
    for i in range(88):
        a=TAU*i/88
        r=.35+rnd(-.006,.005)
        pts=[U*(f(b)+.001)+polar(a+.025*sin(b*7))*b for b in np.linspace(.036,r,9)]
        line(pts,.0023 if i%4 else .0036,random.choice(['84522a','ba8943','9c6c33','dbb264']),4,4)
        if i%2==0:line(A(pts)-U*.005,.0028,oak,4,5)
    for r in [.042,.06,.12,.158,.25,.321,.341,.349]:
        hoop(U*(f(r)+.002),r,.003 if r<.33 else .006,edge if r==.341 else oak,4,96)
    oval(U*1.836,(.043,.014,.043),'704327',4,24)
    rings([(1.701,.119,.103,0),(1.734,.099,.094,0),(1.783,.068,.063,0)],'503529',34,m=51)
    hoop(U*1.731,.106,.010,'7c4827',4)
    hoop(U*1.713,.113,.009,'7c4827',4)
    # Strands cross outside the jaw, meeting below the chin.
    for b in [-1,1]:
        path=A([[.024,f(.148)-.003,.146],[.028,1.706,.129],[.033,1.642,.118],
              [.037,1.602,.112],[.043,1.553,.104],[.053,1.522,.094],
              [.062,1.501,.078],[.071,1.492,.064],[.085,1.482,.039],[.096,1.478,.011],[.099,1.478,0]])
        path[:,2]*=b
        line(path,.0037,'47261c',4,9)
        line(path+A([.0026,.0005,.001*b]),.0012,'d4a66b',4,5)
        oval(path[0],[.008,.009,.008],'966033',4,10)
        arc([[.102,1.478,.0],[.137,1.465,.021*b],[.157,1.433,.009*b],[.159,1.419+.013*b,.016*b]],[.0036,.0018],'5f3021',4)
    oval([.103,1.477,0],[.012,.010,.012],'703524',4,20)
    hoop(A([.103,1.477,.0]),.011,.0023,'c68f51',4,21,Z)
def head():
    ischild=role=='child';elder=role=='elder'
    hr='322122' if not elder else 'c7b39d'
    # Parametric head. Local vertical coordinates are expressed relative to the eyes.
    # Densest quadrilateral loops are around nose, eye sockets and mouth.
    a,t=np.meshgrid(np.linspace(-pi,pi,161),np.linspace(-.139,.152,143))
    def curve(p):
        q,r=A(p).T
        f=np.interp(t,q,r)
        for _ in range(4):f[1:-1]=f[1:-1]*.40+f[2:]*.3+f[:-2]*.3
        return f
    w=curve([[-.139,.004],[-.133,.038],[-.111,.067],[-.079,.084],[-.049,.091],[-.021,.096],[.019,.094],[.053,.095],[.091,.085],[.122,.068],[.145,.037],[.152,.003]])
    x=curve([[-.139,.071],[-.13,.094],[-.118,.104],[-.10,.103],[-.084,.108],[-.063,.108],[-.03,.105],[-.012,.102],[.005,.100],[.022,.109],[.044,.107],[.081,.094],[.113,.068],[.147,.032],[.152,.002]])
    back=curve([[-.139,.070],[-.132,.036],[-.10,-.046],[-.057,-.105],[-.01,-.123],[.048,-.126],[.101,-.092],[.14,-.057],[.152,.001]])
    z=np.sin(a)*w
    b=np.cos(a)
    x=back+(x-back)*(b+1)*.5
    az=abs(z)
    g=lambda cy,cz,h,r:np.exp(-((t-cy)/h)**2-((az-cz)/r)**2)
    x+=np.maximum(b,0)*( .016*g(-.022,.056,.026,.029)-.006*g(.005,.039,.016,.025)+.025*g(-.026,0,.047,.013)+.025*g(-.049,0,.011,.014)+.012*g(-.052,.017,.009,.007)-.005*g(-.058,.012,.004,.006)+.006*g(-.074,0,.006,.025)+.007*g(-.084,0,.005,.023)-.003*g(-.079,0,.002,.029)+.006*g(-.11,0,.017,.031)+.005*g(.02,.038,.014,.027))
    # Lid margins, nasolabial slope, philtrum and raised lip volumes.
    front=np.maximum(b,0)**2
    x+=front*(.0038*g(-.001,.04,.0095,.022)+.0021*g(-.011,.041,.004,.023)-.0016*g(.01,.04,.003,.026)
        -.0028*g(-.084,.041,.018,.006)-.0018*g(-.067,0,.008,.004)+.0019*g(-.071,.007,.009,.004)
        -.002*g(-.057,.012,.003,.006)+.0017*g(-.094,.0,.006,.019))
    if ischild:x-=np.maximum(b,0)*.014*g(-.044,0,.026,.016)
    points=np.stack([x,t,z],-1)*(.967 if elder else 1.)+eye
    ox,oy,wtex,htex,sy,tag={'child':(366,329,255,316,724,31),'woman':(1094,282,249,372,724,31),'elder':(1826,246,267,426,724,31)}.get(role,(627,493,386,648,1254,30))
    u=(ox-z*wtex/.092)/(2172 if tag==31 else 1254)
    v=(oy-t*htex/.133)/sy
    mask=np.clip((b-.19)/.34,0.,1.)
    grid(points,skin,tag,u,v,mask.ravel())
    for sign in [-1.,1.]:
        p=eye+A([.0,-.022,.095*sign])
        oval(p,(.021,.037,.017),skin,33,24)
        oval(p+A([.009,0,.011*sign]),(.012,.021,.008),fade(skin,.71),33,18)
        arc([p+A([-.011,-.021,.007*sign]),p+A([-.021,.046,.023*sign]),p+A([.027,.042,.019*sign]),p+A([.013,.003,.009*sign])],[.0048,.002],fade(skin,1.12),33)
    a,b=np.meshgrid(np.linspace(-pi,pi,91),np.linspace(0.,1.,29))
    y0=.093-.156*np.sin(a*.5)**2-.073*np.sin(a)**6
    lat=np.arcsin(y0/.159)*(1-b)+pi/2*b
    h=eye+np.stack([np.cos(lat)*np.cos(a)*.125-.012,np.sin(lat)*.158,np.cos(lat)*np.sin(a)*.108],axis=-1)
    grid(h,hr,35,a/TAU,b)
    for i in range(182):
        a=rnd(-pi,pi);d=polar(a)
        lat=math.asin((.093-.156*sin(a*.5)**2-.073*sin(a)**6+rnd(-.006,.003))/.16)
        vals=np.linspace(lat,1.56,22)
        path=[eye+U*sin(q)*.159+polar(a+.051*sin(q*6))*A([.126,0,.109])*cos(q)-X*.012 for q in vals]
        line(path,np.linspace(.00055,.00186,22),fade(hr,rnd(.67,1.34)),35,4)
    if role in ['elder','woman','child']:
        for sign in ([-1,1] if ischild else [0]):
            base=eye+A([-.049,.127,.077*sign])
            oval(base,[.067,.061,.053],hr,35,28)
            for i in range(8):hoop(base+Z*(i-4)*.007,.059-abs(i-4)*.0015,.004,fade(hr,rnd(.72,1.36)),35,40,Z)
            hoop(base-U*.023,.058,.009,'a23725' if not elder else '505368')
            if not elder:
                oval(base+Z*.047,(.018,.015,.018),'f4a88d',6,16)
                arc([base+Z*.04,base+Z*.031-X*.135,base-X*.11-U*.15,base-U*.29-X*.108],[.011,.005],'a93827',32)
    else:hat()
    if elder:
        for i in range(30):
            z=rnd(-.044,.044)
            arc([[.10-z*z*5,1.546,z],[.111,1.50,z],[.08,1.463,z*.81],[.093,1.443+abs(z)*.94,z*.5]],[.004,.0009],fade('dabfa7',rnd(.63,1.13)),35)
    follow(2)
def clothing():
    fabric,trim,edge,belt,trousers={
      'hero':('285a68','e1bf91','4b897b','813725','354e52'),
      'farmer':('925137','e0b37b','764032','494130','4b4540'),
      'child':('cf3927','ffdd9c','fbab59','702431','683b41'),
      'elder':('647167','dfbe96','786248','443340','464637'),
      'woman':('719a8b','fff0c8','ca6649','8f3033','42675e')}[role]
    cyl([0,1.37,0],[.015,1.60,0],.084,skin,.063,24,33)
    rings([(.88,.145,.171,0),(.96,.122,.161,0),(1.04,.127,.172,0),(1.07,.136,.179,0),(1.12,.145,.18,0),(1.17,.143,.18,0),(1.245,.139,.18,0),(1.32,.151,.19,0),(1.38,.146,.206,0),(1.409,.127,.218,0),(1.438,.099,.19,0),(1.473,.093,.107,0),(1.485,.072,.084,0)],fabric,32,m=81,fold=.059)
    for sig in [-1,1]:
        # Layered crossed collar with decorative stitched piping
        a,t=np.meshgrid(np.linspace(-1,1,11),np.linspace(0.,1.,42))
        y=1.486-t*.406+a*.023*sig
        z=(.073-t*.232)*sig+a*.034
        x=np.interp(y,[1.07,1.27,1.38,1.43,1.485,1.5],[.149,.149,.157,.131,.076,.056])*np.sqrt(1.-np.minimum(.99,(z/.211)**2))+.013-(sig*.009)
        b=np.stack([x,y,z],-1)
        grid(b,trim,32,a,t)
        grid(b[:,3:9,:]+X*.0023,edge,36,(a[:,3:9]+1.)*.5,t[:,3:9])
        line(b[:,0],.003,trim,32);line(b[:,-1],.003,trim,32)
    for p in [0.,.019,.083]:
        rings([(.964+p,.157,.19,0),(.981+p,.16,.197,0)],edge if p else belt,m=57)
    rings([(.958,.154,.188,0),(.98,.155,.191,0),(1.02,.154,.19,0),(1.051,.151,.191,0)],belt,36,m=65,fold=.029)
    oval([.128,1.006,.113],[.044,.053,.053],belt,32,20)
    for s in [-1,1]:
        arc([[.13,1,.106],[.198,.85,.14],[.163,.78,.178],[.143,.68+.063*s,.188+.045*s]],[.018,.009],belt,32)
    hoop(A([.134,.94,-.126]),.032,.007,'77a484',6,32,X)
    follow(1)
    bot=.579 if role not in ('woman','elder') else .368
    for i in range(3):
        y=bot+i*.022
        a=rings([(y,.24,.268,.005),(y+.024,.24,.268,.005)]+([(y+.16,.211,.253,.0),(.883,.179,.24,0),(.955,.168,.211,0),(.974,.149,.184,0)] if i==2 else []),[edge,trim,fabric][i],32 if i==2 else 36,m=81,fold=.07,at=lambda a,b,q:a+U*(.012*np.cos(b*5.)*(1.-q))[:,:,None])
    follow(0,3,lambda p:np.where(p[:,2]<0,np.clip((.93-p[:,1])/.45,0,.66),0))
    f=groups[-1]
    rows=np.concatenate(M.polys)[-len(f):]
    f[rows[:,2]>0,1]=9;f[:,2]=np.clip((.92-rows[:,1])/.48,0,.64)*np.clip(abs(rows[:,2])/.14,0.,1.)
    for j,s in enumerate([-1,1]):
        i=3+j*6
        z=s*.108
        rings([(.22,.068,.061,0),(.28,.082,.08,.01),(.33,.094,.09,0),(.373,.091,.095,0),(.39,.108,.103,0),(.45,.109,.107,0),(.51,.114,.105,0),(.58,.117,.108,0),(.689,.097,.089,0),(.83,.073,.064,0)],trousers,32,z,37,fold=.117)
        follow(i+1,i,.37,.56)
        rings([(.064,.051,.05,0),(.19,.059,.056,0),(.28,.074,.067,0),(.289,.064,.057,0)],'bba17c',32,z)
        for h in range(5):
            y=.097+h*.038
            hoop(A([0,y,z]),.054+h*.0044,.006,'664631',4,30)
        follow(i+1)
        rings([(.004,.119,.052,.046),(.015,.139,.06,.05),(.034,.138,.061,.05),(.036,.131,.061,.05)],'947358',4,z)
        rings([(.029,.141,.062,.05),(.056,.14,.059,.05),(.077,.127,.057,.042),(.098,.097,.054,.018),(.12,.066,.047,.0)],'343033',32,z)
        for h in range(3):cyl([.093+.02*h,.084-h*.004,z-.045],[.093+.02*h,.084-h*.004,z+.045],.005,'ab8458',m=6)
        follow(i+2)
        z=s*.203
        # Smooth wide sleeve falling from the shoulder over the elbow.
        rings([(.9,.072,.073,0),(.957,.086,.078,0),(.981,.094,.081,.006),(1.031,.101,.085,.002),(1.055,.094,.086,-.008),(1.085,.112,.096,-.012),(1.118,.097,.096,-.006),(1.14,.105,.093,0),(1.24,.098,.091,0),(1.335,.105,.088,0),(1.39,.106,.081,0),(1.424,.084,.069,0),(1.439,.056,.042,0),(1.445,.003,.003,0)],fabric,32,z,45,fold=.081)
        follow(i+4,i+3,.977,1.178)
        f=groups[-1]
        shoulder=np.concatenate(M.polys[-1:])[:,1]
        top=shoulder>1.31
        f[top,0]=i+3;f[top,1]=1
        f[top,2]=np.clip((shoulder[top]-1.31)/.165,0,.91)**1.55
        rings([(.77,.042,.041,0),(.83,.052,.052,0),(.936,.067,.064,0),(1.076,.068,.068,0)],skin,33,z)
        for off,h,r,c in [(.88,.023,.08,trim),(.9,.052,.087,edge),(.946,.01,.093,trim)]:
            rings([(off,r,r,0),(off+h,r+.006,r+.006,0)],c,36 if h>.03 else 32,z)
        rings([(.797,.054,.054,0),(.855,.063,.061,0)],belt,4,z)
        follow(i+4)
        p=J[i+5]
        if (role=='elder' and j==1) or (role in ['child','woman'] and j==0):
            oval(p-U*.013,(.021,.062,.048),skin,33,19)
            for d0 in range(4):
                finger=p+Z*((d0-1.5)*.021)+U*(-.047)
                fingertip=finger-U*(.082-.012*abs(d0-1.42))-X*.012
                cyl(finger,fingertip,.012,skin,.008,10,33)
                oval(fingertip,[.008,.008,.008],skin,33,12)
            arc([p,p-U*.025-Z*.074,p-U*.044-Z*.08,p-U*.074-Z*.073],[.017,.011],skin,33)
            follow(i+5)
            continue
        if role=='hero':
            # In walking shots the renderer uncurls the hand by blending to this alternative mesh.
            palm_start=len(M.polys)
            oval(p-U*.037,(.041,.064,.023),skin,47,24)
            for digit in range(4):
                k=(digit-1.5)
                root=p+X*k*.019-U*.075
                d=.079-.013*abs(k-.35)
                tip=root-U*d+X*(.004*k+.007)-Z*s*(.027-.004*k)
                mid=root-U*d*.52-Z*s*.004
                line([root,mid,tip+U*.013+Z*s*.014,tip],[.011,.010,.0089,.0078],skin,47,12)
                oval(tip,[.0079,.008,.0078],skin,47,12)
                oval(tip+U*.005+Z*s*.0062,[.0056,.008,.0021],fade(skin,1.15),47,9)
            arc([p+X*.018-U*.014,p+X*.049-U*.034,p+X*.063-U*.059-Z*s*.02,p+X*.056-U*.086-Z*s*.034],[.016,.010],skin,47)
            follow(i+5)
        grip_start=len(M.polys)
        # Cylindrical grip with all fingers bent around the prop at palm center
        oval(p+Z*.023*s,[.043,.052,.023],skin,33,18)
        for digit in range(4):
            y=(digit-1.5)*.021
            ang=np.linspace(.21,3.65,12);loc=[p+U*y+(sin(a)*X+cos(a)*Z*s)*(.031-.004*a/3.65) for a in ang]
            line(loc,np.linspace(.0126,.009,12),fade(skin,.95+.025*digit),33,9)
            oval(loc[-1],[.009,.009,.009],skin,33,10)
        arc([p+U*.034+Z*s*.02,p-X*.045+U*.046+Z*s*.027,p-X*.034-Z*s*.041+U*.031,p-U*.009-Z*s*.033],[.017,.011],skin,33)
        if role=='hero':
            for part in M.polys[grip_start:]:part[:,9]=48
        follow(i+5)
def model(name):
    global groups,prev,role,skin
    groups=[];prev=0;role=name
    start(332+len(name))
    skin={'hero':'bb7048','child':'f2a478','woman':'e59b6b','elder':'b87246','farmer':'9d5731'}[role]
    head();clothing()
    if role=='hero':
        cyl(U*.189,-U*2.46,.024,'9d6038',.03,20,4)
        for y in [.16,-.05,-.5,-.645,-1.87,-1.91]:
            cyl(U*y,U*(y-.034),.031,'623c2c',m=18,k=4)
        rings([(-1.9,.03,.027,0),(-2.09,.036,.091,0),(-2.56,.023,.123,0),(-2.61,.02,.08,0)],'8c512e',4,m=22)
    if role=='farmer':
        cyl(U*.22,-U*1.27,.022,'a37246',m=14,k=4)
        box([0,-1.247,0],[.061,.056,.593],'653927',4)
        for i in range(9):cyl(A([0,-1.23,i*.069-.276]),A([-.076,-1.361,i*.069-.276]),.013,'5d5b50',m=9)
    if role=='child':
        cyl(-U*.114,U*.566,.013,'b47a3d',m=9,k=4)
        cyl(U*.54,U*.54+Z*.115,.012,'864129',m=9)
    if role=='elder':
        cyl(U*.146,-U*.963,.021,'754326',.016,12,4)
        oval(U*.163,[.041,.04,.03],'885237',4,12)
    if role=='woman':
        p=-U*.259
        rings([(-.456,.125,.102,0),(-.432,.151,.12,0),(-.26,.19,.157,0)],'c28949',34)
        for i in range(9):hoop(p-U*(.023*i),.18-.005*i,.006,'9f7135',4)
        arc([p-X*.175,p-X*.22+U*.344,p+X*.22+U*.344,p+X*.175],[.013,.013],'8e572d',4)
        for i in range(26):
            d=polar(i*2.4)
            oval(p+d*rnd(.0,.137)+U*rnd(0,.034),[.034,.031,.032],random.choice(['ec8a51','9eb34d','ffbd77']),6,10)
    follow(15)
    if role=='child':
        for i in range(4):
            a,b=np.meshgrid(np.linspace(0.,1.,10),np.linspace(0.,1.,16))
            phi=pi/2*i+.98*a+.65*b
            r=.208*(.03+b)*(1.-.55*a)
            p=np.stack([np.cos(phi)*r,np.sin(phi)*r,.077*np.sin(a*pi)*b],-1)
            grid(p,['ec4429','ffb52c','44bec3','f5e2ad'][i],6)
        oval(Z*.039,[.035,.035,.03],'e5502b',6,20)
        follow(16)
    v,ix=finish()
    return np.column_stack([v,np.concatenate(groups)]).astype('f'),ix

