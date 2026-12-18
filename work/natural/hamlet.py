from valley import *
from body import rings,hoop,line
def cottage(x,y,z,w,wall):
    # Timber posts, limewashed infill, pierced windows, tiled roof and corbeled eaves.
    wood='603c2c'
    for s in [-1,1]:
        for row in range(18):
            b=row/18.
            box([x+s*(w-.175),y+2.45+1.302*b**1.55,z-1.83],[.22,.153,4.29*(1-b)],wall,50)
        for i in range(3):
            xx=x+s*w*(.19+i*.306)
            box([xx,y+1.3,z-1.76],[w*.32,2.48,3.48],wall,50)
            box([xx,y+.32,z],[w*.32,.532,.173],'777061',1)
            if i==1:
                box([xx,y+1.399,z+.027],[.99,1.18,.081],wood,4)
                box([xx,y+1.399,z+.079],[.827,.992,.029],'393435')
                for k in range(-4,5):
                    box([xx+k*.092,y+1.39,z+.11],[.026,1.062,.024],wood,4)
                for k in [-1,0,1]:
                    box([xx,y+1.44+k*.27,z+.117],[.891,.036,.04],wood,4)
            px=x+s*w*(.346+i*.304)
            cyl([px,y,z+.29],[px,y+2.58,z+.29],.086,wood,.069,12,4)
            box([px,y+2.33,z+.1],[.17,.141,1.131],wood,4)
        box([x+s*.338,y+.978,z+.125],[.663,1.97,.053],'68442e' if s>0 else '38271c',4)
        for k in range(5):box([x+s*(.07+k*.131),y+1,z+.154],[.007,1.939,.013],'38271c',4)
    box([x,y+2.267,z+.27],[w*2.13,.196,.15],wood,4)
    for k in range(3):box([x,y+.034+k*.086,z+.648-.19*k],[1.84-.087*k,.099,1.055-.24*k],'867862',1)
    for side in [1,-1]:
        def pt(b,u):
            return A([x+u*(w+.56),y+2.42+1.34*b**1.52+.24*abs(u)**7*(1-b),z-1.83+side*(2.615*(1-b))])
        for i in range(11):
            row=i/11.
            for k in range(-16,16):
                a=k/16.
                b=(k+1)/16.
                plane(pt(row,a),pt(row,b),pt(row+.093,b),pt(row+.093,a),fade('484849',rnd(.76,1.15)),4)
        for u in np.linspace(-1,1,69):
            line([pt(t,u)+U*.024 for t in np.linspace(0,1,10)],.039,fade('625d55',rnd(.71,1.079)),4)
        line([pt(0,u) for u in np.linspace(-1,1,33)],.066,wood,4)
    box([x,y+3.805,z-1.83],[2*w+1.26,.143,.148],'413936',4)
    for i in range(19):
        p=A([x+rnd(-w,w),y+.05,z+rnd(.34,1.738)])
        rock(p,[.34,.092,.218],'75684b',6)
def village_dressing():
    floor(0,-7.71,28,9.48,'857649')
    cottage(-5.89,-.15,-8.41,2.73,'c6bba2')
    cottage(5.58,-.17,-9.07,2.659,'d2c6ae')
    for s in [-1,1]:
        a=s*2.42
        for x in np.arange(-.89,.96,.184):
            for y in [.128,.327,.512]:
                if y>.4 and rnd(0,1)<.22:continue
                p=A([a+x,y,-4.06+rnd(-.106,.11)])
                cyl(p-Z*.788,p,.103,'54341c',m=9,k=4)
                cyl(p,p+Z*.009,.081,'b88958',m=9,k=4)
        for i in range(7):
            p=A([s*rnd(2.3,6.7),.265,rnd(-6.97,-4.8)])
            bush(p,rnd(.4,.63),olive,230)
        for i in range(2):
            stem=A([s*(1.37+.48*i),0,-3.746])
            rings([(h,r,r,0) for h,r in [(0,.12),(.145,.189),(.265,.191),(.34,.112),(.365,.099),(.389,.116)]],['483730','75644b'][i],4,stem[2],45,stem[0])
            hoop(stem+U*.39,.111,.012,'997351',4,54)
        for x in np.arange(-8.71,8.84,.21):
            p=A([x,.001,s*rnd(.87,1.44)])
            rock(p,[rnd(.049,.11),.014,rnd(.037,.131)],'77654b',6)
    for side in [-1.,1.]:
        for i in range(6):
            bush(A([side*(i*.381+.32),.082,-8.81+rnd(-.5,.23)]),rnd(.36,.78),olive,169)
    for i in range(9):
        x=rnd(-.49,.52)
        rock([x,-.033,-3.2-i*.569],[rnd(.573,.894),.072,.371],'988366',9)
    for x in [2.296,4.926]:
        cyl([x,0,-5.948],[x,1.98,-5.858],.032,'92663c',m=9,k=4)
    line([[x,1.72+.089*(x-3.6)**2,-5.876] for x in np.linspace(2.296,4.926,21)],.008,'654632')
    for i,c in enumerate(['566772','cfbc90','995445']):
        x=2.554+i*.708
        u,v=np.meshgrid(np.linspace(0,1,21),np.linspace(0,1,16))
        a=x+.508*u
        pts=np.stack([a,1.72+.089*(a-3.6)**2-v*(.77+.148*i),-5.87+.063*np.sin(10*u+2*v)+.17*v*v],axis=-1)
        grid(pts,c,49,u,v)
start(518)
village_dressing()
v,i=finish()
d=np.load('../spring/mesh11.npz')
np.savez('mesh11.npz',v=np.vstack([d['v'],v]),i=np.concatenate([d['i'].ravel(),i.ravel()+len(d['v'])]))
print('village vertices',len(v))
