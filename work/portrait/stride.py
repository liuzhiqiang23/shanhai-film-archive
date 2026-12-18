from film import *
from motion import *
import film
fn=film.setup
def stage(t,j):
    z=list(fn(62.,11))
    x=.85*t
    z[1]=A([x+.12,.88,4.53]);z[2]=A([x+.02,.88,.0]);z[3]=26;z[4]=4.53
    z[9][-1]=('hero',matrix(I,X*x,X*0),'walk',t)
    return z
film.setup=stage
for i in range(12):
    t=round(i*3.1)/30
    render(t,11,images[0]);save(images[0],'w%d.jpg'%i)
for name,scale,speed in [('walk',1,.85),('carry',.936,.7956),('run',.654,1.54135)]:
    mats=np.load(name+'.npy')
    err=[]
    for j in [0,1]:
        for i in range(240):
            k=(i/30/(.74 if name=='run' else 1.24)+j*.5)%1
            if .11<k<(.145 if name=='run' else .365):
                foot=j*6+5
                d=(mats[i+1,foot]-mats[i,foot])@np.r_[J[foot],1]
                err.append(np.linalg.norm(d[:3]*scale+X*speed/30))
    print(name,max(err)*1000,'mm',len(err))
