from court import *
def archive():
    start(761)
    box(A([0.,.78,0.]),(7.9,.37,4.23),'512614',4)
    for j in range(13):box(A([0.,.966,(j-6)*.324]),(7.873,.057,.317),fade('643420',rnd(.75,1.19)),4)
    for i in [-1.,1.]:
        box(A([3.84*i,1.006,0]),(.091,.03,4.174),brass,8)
        box(A([0.,1.006,2.*i]),(7.76,.03,.067),brass,8)
    x,y=np.meshgrid(np.linspace(-1.,1.,100),np.linspace(-1.,1.,7))
    sheet=A(np.stack([x*1.836,1.046+.126*abs(x)**14+.013*np.sin(x*7.),y*1.21],axis=-1))
    grid(sheet,'f7d799',23,.5*x+.5,.5*y+.5,up=True)
    for sign in [-1.,1.]:
        p=A([sign*1.895,1.18,0])
        cyl(p-1.53*Z,p+1.53*Z,.072,dark,m=31,k=4)
        cyl(p-1.211*Z,p+1.211*Z,.18,'caa364',m=36,k=4)
        for t in [-1.,1.]:
            q=p+1.21*t*Z
            cyl(q,q+t*.012*Z,.181,'cb9761',.01,31)
            cyl(q+t*.023*Z,q+t*.116*Z,.092,brass,m=22)
            cyl(q+t*.118*Z,q+t*.196*Z,.103,dark,m=22)
            cyl(q+t*.173*Z,q+t*.196*Z,.109,gold,m=22,k=8)
    p=A([2.628,1.0,.438])
    oval(p,(.469,.149,.682),'262328',4,29)
    oval(p+U*.09,(.394,.086,.531),'191419',4,24)
    a=A([.027,1.09,1.654]);b=A([2.86,1.332,1.024])
    d=norm(b-a)
    cyl(a,b,.045,'a1582c',m=15,k=4)
    cyl(a,a-d*.279,.066,wood2,m=18,k=4)
    for i in [.01,.205]:cyl(a-i*d,a-(i+.036)*d,.069,gold,m=18,k=8)
    cyl(a-d*.282,a-d*.435,.047,'ddc59e',.073,17)
    cyl(a-d*.435,a-d*.673,.073,'242324',.001,17)
    for pt in [[-2.685,1.,-.32],[-2.364,1.,-1.37],[2.472,1.,-1.532]]:
        p=A(pt);h=rnd(.504,.882)
        for y,r,t,r1 in [(0.,.28,.061,.25),(.061,.22,.11,.164),(.11,.079,h,.065),(h,.12,h+.119,.27),(h+.118,.272,h+.15,.24)]:cyl(p+U*y,p+U*t,r,'9b6131',r1,24,8)
        peak=p+U*(h+.15)
        cyl(peak,peak+U*.34,.112,'be3920',.1,24,4)
        cyl(peak+U*.341,peak+U*.403,.011,'201910',m=8)
        oval(peak+U*.447,[.059,.096,.056],'ff983b',25,12)
        cyl(peak+U*.469,peak+U*.661+X*.041,.054,'ff8f2c',.001,m=12,k=25)
    for x in [-3.13,3.13]:
        cyl(A([x,.0,-2.56]),A([x,4.5,-2.56]),.181,wood,m=17,k=4)
        for j in range(13):cyl(A([x+j*.167*np.sign(x),1.28,-2.56]),A([x+j*.167*np.sign(x),3.86,-2.56]),.027,wood,m=5)
    for x in np.arange(-4.,4.,.437):
        p=A([x,0.,-2.84])
        cyl(p,p+U*1.125,.061,wood2,m=7)
    cyl(A([-4.,1.14,-2.84]),A([4.,1.14,-2.84]),.064,wood,m=6)
    petals(A([-.62,2.13,-1.68]),A([4.,2.92,3.45]),95,'ff9923',.012,17)
    return finish()
def grave():
    start(219)
    def land(x,z):return -.055+.67*np.sin(x*.29+z*.209)+.42*np.cos(x*.48-z*.288)-z*.092
    xx,zz=np.meshgrid(np.linspace(-47.,47.,188),np.linspace(-52.,16.,143))
    grid(A(np.stack((xx,land(xx,zz)-.051,zz),axis=-1)),'63522e',1,up=True)
    mounds=[(-2.84,1.11,1.52),(1.83,-2.24,1.46),(6.62,-.29,1.453),(-7.07,-2.36,1.24)]
    for i in range(103):
        x=rnd(-30.,30.);z=rnd(-41.,-6.82)
        mounds.append((x,z,rnd(.58,1.43)))
    for j,(x,z,s) in enumerate(mounds):
        p=A([x,land(x,z),z])
        oval(p,[s*1.41,.87*s,s*1.151],fade('77603c',rnd(.67,.99)),1,13,True)
        o=p+Z*s*1.146
        for y,b,h,d in [(.04,.795,.23,.45),(.233,.58,.144,.31),(.833,.447,1.269,.239),(1.462,.49,.105,.277)]:
            box(o+U*s*y,(b*s,h*s,d*s),'766b5b',1)
        box(o+U*s*.919+Z*s*.125,A([.273,.825,.028])*s,'504836',1)
        for y in range(5):
            box(o+U*s*(.657+y*.123)+Z*s*.142,A([.039,.082,.019])*s,'a99262',1)
        if j<20:
            for _ in range(17):
                q=polar(rnd(0.,TAU))*s*rnd(.39,1.117)
                tuft(p+q+U*(.68*s-.339*np.dot(q,q)),rnd(.221,.63),'c09d50',23)
    for k in range(267):
        x=rnd(-17.,17.);z=rnd(-16.,9.)
        p=A([x,land(x,z),z])
        tuft(p,rnd(.39,.92),random.choice(['c39244','9c7644','bf8e4d']),int(rnd(10,38)))
    def barren(p,v,r,n):
        c='3e3029'
        q=p+v
        cyl(p,q,r,c,.67*r,m=6,k=4)
        if n:
            for j in range(3 if n==3 else 2):
                d=norm(norm(v)+polar(rnd(.0,TAU))*rnd(.31,1.26)+U*rnd(-.25,.64))
                barren(q,d*np.linalg.norm(v)*rnd(.544,.817),r*.63,n-1)
    for x,z,h in [(6.95,1.27,2.14),(-7.15,3.68,2.36),(-8.29,-6.41,2.43),(-15.,-4.,2.21),(1.43,-14.68,2.54),(14.33,-8.27,2.19)]:
        p=A([x,land(x,z)-.24,z])
        barren(p,A([-.13,h,.34]),.27,6)
        barren(p,A([1.2,h*.83,-.73]),.124,5)
    flock(A([-6.,6.1,-7.42]),14,.929)
    petals(A([-3.,3.83,.11]),A([12.,4.1,7.]),163,'bf8747',.058)
    return finish()
def names():
    from PIL import Image,ImageFont,ImageDraw
    im=Image.new('RGBA',(1700,1110));d=ImageDraw.Draw(im)
    for j in [21,36,92,104]:d.rectangle((j,j,1699-j,1109-j),outline='#6c4524',width=3 if j!=36 else 7)
    font=ImageFont.truetype('C:/Windows/Fonts/STXINGKA.TTF',124)
    small=ImageFont.truetype('C:/Windows/Fonts/STKAITI.TTF',97)
    for j,(label,t) in enumerate([('唐','尧'),('虞','舜'),('夏','禹'),('商','汤'),('周','文王'),('周','武王'),('齐','桓公'),('晋','文公'),('楚','庄王')]):
        x=1516-j*166
        for n,a in enumerate(t):
            d.text((x,483+n*152),a,fill='#2f1c19',font=font,anchor='mm')
        d.text((x,244),label,fill='#85381f',font=small,anchor='mm')
        if j<8:d.line((x-84,126,x-84,980),fill='#926f4f',width=2)
    im.save('record.png')
if __name__=='__main__':names()
