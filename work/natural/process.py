import skiff,model as geom,film
from motion import *
from film import cv2,perspective,Image,Path
from typefilm import ImageFont,ImageDraw,ImageFilter,kai,ink,song
from functools import lru_cache
# Capture index boundaries in the procedural construction order.
def parts():
    skiff.finish=lambda:None
    skiff.boat()
    assert np.array_equal(np.concatenate(geom.indices),np.load('skiff.npz')['i'])
    return np.cumsum([0]+[len(x) for x in geom.indices])
steps=parts()
def end_index(t):
    n=np.interp(t+9,[0,.65,1.67,2.13,2.86,3.32,3.97,4.5],[1,20,118,159,281,316,len(steps)-1,len(steps)-1])
    return int(steps[int(n)])
def prefix(t,z):
    kw=z[8];kw['weather']=1.;kw['studio']=1.;kw['fullBoat']=0.
    kw['sun']=norm(A([.41,.8,.62]))
    if t< -4.5:
        u=(t+9)/4.5
        a=1.11-u*1.69
        pos=A([.0,.0,.0])
        z[9]=[('skiff',matrix(I,pos,pos),None,0)]
        z[1]=A([sin(a)*7.74,4.61-2.39*u,cos(a)*7.74])
        z[2]=A([-.64,.373+.34*u,.05])
        z[3]=32.
        kw['limit']=end_index(t)
    else:
        u=(t+4.5)/4.5
        act=.333333+t+4.5
        r=matrix(ry(.11+.66*u),A([0,0,0]),A([0,0,0]))
        z[9]=[('hero',r,'walk',act)]
        z[1]=A([.36,1.1+.159*u,4.48-.34*u])
        z[2]=A([-.34,.897,.0])
        z[3]=30.8
    z[4]=np.linalg.norm(z[1]-z[2]);z[5]=.37;z[7]=z[2]
    return z
@lru_cache(None)
def label(n):
    img=Image.new('RGBA',(1920,1080))
    d=ImageDraw.Draw(img)
    def glyph(x,y,c,font,sz,col):
        f=ImageFont.truetype(str(font),sz)
        l,a,r,b=d.textbbox((0,0),c,font=f)
        d.text((x-(l+r)/2,y-(a+b)/2),c,font=f,fill=col)
    title,subtitle=['造舟','行走','映水','写形','入画'][n],['乌篷船逐件建模','渔人骨骼与步态','舟身材质与江面倒影','斗笠编纹与衣饰上色','桃林布景与光影渲染'][n]
    for j,c in enumerate(title):glyph(176,221+136*j,c,ink,143,'#fff0d1')
    d.rounded_rectangle((150,452,202,544),5,fill='#ae3723')
    d.rounded_rectangle((153,455,199,541),4,outline='#ffe2aa',width=2)
    for j,c in enumerate('花絮'):glyph(176,475+45*j,c,kai,39,'#fff8dc')
    for j,c in enumerate(subtitle):glyph(301,186+50*j,c,song,41,'#fae9c4')
    sh=Image.new('RGBA',img.size,(9,22,24,0))
    sh.putalpha(img.getchannel('A').filter(ImageFilter.GaussianBlur(9)).point(lambda v:min(255,3*v)))
    sh.alpha_composite(img)
    return film.tex(np.asarray(sh))
walk=np.load('walk.npy')
def pose_overlay(z,t):
    key,r,act,offset=z[9][0]
    mat=perspective(*z[1:4])[0]
    bones=walk[round(offset*30)]
    def screen(i,p):
        q=mat@r@bones[i]@A([*p,1])
        return np.rint((q[:2]/q[3]*A([1,-1])+1)*A([960,540])).astype('i')
    pts=[screen(i,p) for i,p in enumerate(J[:15])]
    pts[1]=screen(1,hip+.323*U)
    end=[screen(2,neck+U*.14),screen(5,J[5]+X*.146),screen(11,J[11]+X*.146),screen(8,J[8]-U*.105),screen(14,J[14]-U*.105)]
    pts+=end
    im=np.zeros((1080,1920,4),'u1')
    for chain in [[0,3,4,5,16],[2,6,7,8,18],[0,1,2,15],[2,12,13,14,19],[0,9,10,11,17]]:
        for a,b in zip(chain,chain[1:]):
            p,q=pts[a],pts[b]
            center=p*.72+q*.28
            mid=(q-p)[::-1]*A([1,-1])*.083
            mid/=max(1.,np.linalg.norm(mid)/13)
            poly=np.int32([p,center+mid,q,center-mid])
            cv2.polylines(im,[poly],True,(26,48,55,212),6,cv2.LINE_AA)
            cv2.fillConvexPoly(im,poly,(214,131,44,190),cv2.LINE_AA)
            cv2.polylines(im,[poly],True,(255,233,157,255),2,cv2.LINE_AA)
    for pt in pts:
        for sz,c in [(11,(29,54,60,240)),(8,(255,239,189,255)),(4,(236,113,43,255))]:
            cv2.circle(im,pt,sz,c,-1,cv2.LINE_AA)
    return im

