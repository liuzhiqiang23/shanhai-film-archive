import sys
sys.path.insert(0,'../natural')
import sets as L
from model import *
def temple(o,s,layers):
    def pt(x,y,z):return o+A([x,y,z])*s
    def block(x,y,z,a,b,d,c,k=0):box(pt(x,y,z),A([a,b,d])*s,c,k)
    def bar(a,b,r,c):cyl(pt(*a),pt(*b),s*r,c,m=6)
    for i in range(layers):
        y=i*1.07;r=1.-i*.087
        block(0,y,0,r*2,.14,r*2,'4a3d36')
        block(0,y+.41,0,r*1.02,.76,r*1.02,'873628')
        block(0,y+.43,0,r*1.045,.45,r*1.045,'ff983c',44)
        for a in range(4):
            def pos(x,b,d):return [(x,b,d),(d,b,-x),(-x,b,-d),(-d,b,x)][a]
            for j in range(8):
                x=r*(j/4-1)
                bar(pos(x,y,r),pos(x,y+.25,r),.018,'af3822')
                bar(pos(x*.53,y,.54*r),pos(x*.53,y+.83,.54*r),.022,'372323')
            bar(pos(-r,y+.25,r),pos(r,y+.25,r),.027,'c16033')
            bar(pos(.76*r,y,.76*r),pos(.76*r,y+.89,.76*r),.067,'923623')
            def tip(t,z):
                return pt(*pos(t*z*r,y+.74+.52*(1.-z/1.4)**2+.22*t**6*(z/1.4)**3,z*r))
            grid(A([[tip(t,z) for t in np.linspace(-1,1,31)] for z in np.linspace(.005,1.4,9)]),'243444',45,up=True)
            for j in range(28):
                t=j/14-1
                cyl(tip(t,1.4),tip(t+1/14,1.4),s*.032,'c39658',m=5)
                cyl(tip(t,1.4),tip(t,.78),s*.012,'475151',m=5)
            oval(tip(-1,1.32)-U*s*.217,A([.062,.113,.062])*s,'ff6128',44,8)
            cyl(tip(-1,1.32),tip(-1,1.32)-U*s*.4,.012*s,'cb7632')
    bar((0,y+1.17,0),(0,y+1.94,0),.04,'dcac57')
    for j in range(4):oval(pt(0,y+1.24+j*.123,0),A([.16-.023*j,.06,.16-.023*j])*s,'cc9942',0,8)
for variant in range(3):
 start(611+variant)
 for sign in [-1,1]:
    hill=sign==(-1 if variant==1 else 1)
    x=sign*(8.8 if hill else 7.6);z=-5 if hill else -1.
    if variant==2:x*=1.23
    for i in range(64):
        a=rnd(0,6.28);k=rnd(.04,1.)
        p=A([x+3.34*k*cos(a),-.14,z+k*2.23*sin(a)])
        h=(2.17 if hill else 1.21)*(1-k**1.85)+.36
        rock(p,[rnd(.48,1.24),h,rnd(.5,1.1)],random.choice(['546767','586759','877962','475762']),10)
        p[1]=h*.83-.147
        bush(p,rnd(.23,.51),('294332','627743','59734b'),57)
        tuft(p,.31,'94a051',19)
        if i%8==0 and k>.42:tree(p,rnd(.71,1.77),('1d463b','34563d','69824c'),.16,sign,pine=True)
    if hill:
        temple(A([x,1.85,z]),1.09,3 if variant==0 else 2)
        tree(A([x+sign*2,.56,z+.8]),4.27,('244339','294f39','69824c'),.48,-sign,True)
    else:
        L.peach([x+sign*.26,1.02,z],4.2,1.08)
        tree(A([x-sign*.99,.55,z+.35]),2.94,('233831','34604c','6e9065'),.37,sign,True)
    for i in range(14):
        a=rnd(0,6.28);r=rnd(.14,.52)
        rock(A([x+4*cos(a),-.07,z+2.84*sin(a)]),[r*1.2,r,r],'526664',9)
    for j in range(13):
        p=A([sign*rnd(2.82,5.46),.005,rnd(.79,3.21)])
        lotus(p,rnd(.31,.62),j%3==0)
    for j in range(10):
        p=A([sign*rnd(5.5,15.),-.14,rnd(-19,-13)])
        h=rnd(.78,2.51)
        rock(p,[2.1,h,2.41],'435750',10)
        tree(p+U*h*.77,rnd(1.3,2.7),('274643','354e49','566b53'),.14,-sign,True)
    if variant!=2:
        for j in range(12):
            p=A([sign*(4.2+j*.093),-.085,3.91+rnd(-.24,.23)])
            rock(p,[.35,.58,.32],'202e28',9);tuft(p+U*.47,.36,'747c48',31)
        if not hill: L.peach([sign*5.04,.12,3.29],4.36,1.20)
 L.petals([0,2.45,-.45],[9.,2.5,4.],137,'ffb7b1',.032,38)
 L.flock(A([-3.4,4.7,-6]),6,.25,True)
 v,i=finish();print(variant,v.shape,i.shape,flush=True)
 v.astype('f').tofile(f'assets/shore{variant}.v');i.astype('u4').tofile(f'assets/shore{variant}.i')


