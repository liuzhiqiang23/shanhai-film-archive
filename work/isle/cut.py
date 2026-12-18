from typefilm import times
from model import A,norm
import numpy as np
from math import sin,cos,pi,exp
def setup(t,j):
    u=(t-times[j])/(times[j+1]-times[j])
    u=.78*u+.22*u*u*(3.-2.*u)
    sec=t-times[j]
    skyA=(.052,.357,.665);skyB=(.445,.741,.817)
    direct=(1.47,1.22,.825);ambient=(.146,.236,.321)
    sun=norm(A((.63,.735,.26)));orb=norm(A((-.57,.13,-1.)))
    size=.061;night=0.;heat=0.;weather=.0;flash=0.
    distFog=.000031;wind=1.;haze=.064;ap=1.56
    tag=0;boat=(-50.,0.,0.)
    sz=13.;center=(0.,2.,0.)
    F=None
    if j==0:
        angle=-.18+.64*u
        orb=norm(A([.52,.059,-1.]));size=.026
        d=31.15-3.37*u
        cam=(d*sin(angle),14.9-3.9*u,d*cos(angle))
        aim=(-2.31,3.39+.05*u,.12)
        fov=30.48-1.47*u;ap=1.97
    if j==1:
        tag=1;angle=-.259+.784*u
        d=11.79-2.47*u
        cam=(d*sin(angle),2.58+.887*u,d*cos(angle))
        aim=(-.24,1.75+.18*u,.45)
        fov=32.9-2.13*u;ap=3.1
        heat=.74;wind=.687
        skyA=(.19,.37,.499);skyB=(1.123,.626,.305)
        sun=norm(A([-.88,.45,-.57]));orb=norm(A([-.057,.084,-1]));size=.075
        direct=(2.08,1.14,.509);ambient=(.314,.277,.261)
        distFog=.00048;haze=.38
    if j==2:
        tag=2;heat=.62;ap=2.74
        angle=.25-.313*u
        d=43.04-4.37*u
        cam=(d*sin(angle),12.96+3.55*u,d*cos(angle))
        aim=(.07,6.6,-5.32)
        sz=41.;center=(0.,4.,-7.)
        fov=30.7-1.35*u
        skyA=(.224,.369,.483);skyB=(1.14,.683,.314)
        direct=(1.69,1.013,.434);ambient=(.285,.221,.197)
        sun=norm(A([.883,.498,.17]));orb=norm(A([-.388,.093,-1]))
        distFog=.000056;haze=.276
    if j==3:
        tag=2;weather=.73;wind=1.66
        cam=(-12.56+15.8*u,6.23-.5*u,21.6-2.91*u)
        aim=(.13,6.73,-1.1)
        fov=38.47-2.74*u;sz=32.;center=(0.,4.,-2.)
        skyA=(.038,.069,.123);skyB=(.496,.411,.309)
        direct=(1.71,.653,.193);ambient=(.188,.194,.228)
        sun=norm(A([.731,.49,-.6]));orb=norm(A([.481,.213,-1]))
        size=.087;ap=1.35;distFog=.0001
        heat=.764;flash=.55*exp(-((sec-2.24)/.16)**2)+.43*exp(-((sec-4.28)/.18)**2)
        F=11.+u*9.
    if j==4:
        tag=4;heat=1.;weather=.5;wind=1.363
        cam=(3.24+3.1*u,5.73-3.17*u,18.7+5.38*u)
        aim=(.06,6.28-1.41*u,-1.1)
        fov=35.73-1.41*u;sz=31.;center=(0.,4.,-2.)
        skyA=(.136,.065,.092);skyB=(1.26,.284,.082)
        direct=(1.55,.439,.102);ambient=(.188,.111,.108)
        sun=norm(A([.66,.428,-.632]));orb=norm(A([.06,.24,-1]))
        size=.098;ap=2.53;distFog=.00006;haze=.261
    if j==5:
        tag=5;heat=.71;weather=.39;haze=.37
        cam=(-1.74+2.67*u,3.91+1.5*u,3.63-.99*u)
        aim=(-.29+.426*u,1.03,-.14+.092*u)
        fov=38.58+1.76*u;ap=3.22
        sz=5.;center=(0.,1.,0.)
        skyA=(.01,.06,.092);skyB=(.18,.313,.391)
        direct=(.414,.224,.124);ambient=(.237,.162,.12)
        sun=norm(A([-.84,.15,-.33]));orb=norm(A([-.47,.34,-1]))
        distFog=.000168
    if j==6:
        tag=6;heat=.46;weather=.763;wind=1.965;haze=.298
        cam=(-3.1+6.14*u,2.76-.69*u,9.56+3.84*u)
        aim=(.0,1.126+.746*u,-3.61)
        fov=33.25+4.15*u;ap=1.393
        sz=25.;center=(0.,2.,-6.)
        skyA=(.054,.11,.137);skyB=(.599,.552,.442)
        direct=(1.036,.779,.463);ambient=(.15,.216,.246)
        sun=norm(A([.62,.343,-.82]));orb=norm(A([.079,.176,-1]))
        size=.062;distFog=.0019;F=10.56+2.6*u
    if j==7:
        tag=7;wind=1.35;heat=.43;haze=.171
        cam=(-3.36+5.1*u,2.18+.92*u,10.81+1.48*u)
        aim=(-1.1+1.82*u,1.426-.083*u,.17)
        fov=28.71+2.19*u;ap=2.42
        sz=24.;center=(0.,2.,-5.)
        skyA=(.139,.317,.394);skyB=(1.069,.694,.317)
        direct=(1.54,.971,.401);ambient=(.212,.192,.157)
        sun=norm(A([.71,.588,-.67]));orb=norm(A([.203,.122,-1]))
        size=.049;distFog=.000419;F=9.24+2.46*u
    if j==8:
        tag=8;night=1.;heat=.24
        cam=(-9.1+12.245*u,4.73-2.13*u,34.41+2.82*u)
        boat=(-6.72+13.72*u,0.,14.39)
        aim=(-3.43+7.39*u,4.07-.69*u,9.71)
        fov=35.84+1.76*u;ap=1.63;haze=.082
        sz=48.;center=(0.,4.,-4.23)
        distFog=.000054
        F=19.+u*6.
        orb=norm(A([.067,.241,-1]));size=.049
    if j==9:
        cam=(4.-3.*u,2.2+.95*u,21.+5.*u)
        aim=(-3.41,4.01,0.)
        fov=31.;night=1.;ap=1.78;orb=norm(A([.096,.176,-1]));size=.052
    if night:
        skyA=(.0021,.01,.031);skyB=(.016,.075,.143)
        direct=(.159,.356,.579);ambient=(.044,.069,.137);sun=norm(A((.35,.61,-.72)))
    cam=A(cam);aim=A(aim)
    if F is None:F=float(np.linalg.norm(cam-aim))
    kw=dict(time=float(sec),shot=j,boat=boat,wind=wind,heat=heat,night=night,weather=weather,flash=flash,distFog=distFog,haze=haze,orb=orb,orbsize=size,sun=sun,skyA=skyA,skyB=skyB,dlight=direct,alight=ambient)
    return tag,cam,aim,fov,F,ap,sz,center,kw
